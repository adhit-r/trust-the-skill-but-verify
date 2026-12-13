#!/usr/bin/env python3
"""Build the anonymous review artifact for the agent pilot: a plain directory, without git history, that holds what
the paper's Open Science appendix lists, laid out as in the repository so the tools run inside it unchanged.

    python3 tools/build_pilot_review_artifact.py --out <new dir>            # build
    python3 tools/build_pilot_review_artifact.py --out <new dir> --verify   # build, then check the export

Files in the repository are copied as they are, except that an identity word in one is replaced (MANIFEST.json lists
those files) and that the two skill names in RENAMED get neutral ones, in file names and contents. Transcripts and
the Skill-Inject run records are not in the repository (they hold local paths); they are copied with local paths,
the account name, identity words and those two names replaced. The files under WITHHELD are left out, and their
text is blanked in the transcripts of the cases that use that workspace.

Identity words are never written in this file. They come from the machine: the account name, the host name, the
repository's folders under the home directory, the git remote's owner and name, every author and committer in
the git history, and the commit hashes that the inputs named in RENAMED cite. Add more with --identity-word (an
ORCID, an affiliation, a handle).

--verify fails if an exported file or file name still holds a local path, an identity word, a replaced name or
text of a withheld file, or if
re-running the analyses, the number generator and the ledger check inside the export changes any file outside the
run folders.
"""
from __future__ import annotations

import argparse
import collections
import getpass
import hashlib
import json
import os
import re
import shutil
import socket
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_agent_pilot as H  # noqa: E402
from check_no_local_paths import DEFAULT_PATTERNS  # noqa: E402
from export_scrubbed_pilot_runs import scrubber  # noqa: E402

ROOT = H.REPO_ROOT
README = "docs/artifact/pilot-review-artifact.md"  # becomes README.md at the top of the export
LICENSES = {"docs/artifact/pilot-review-license-code.txt": "LICENSE", "docs/artifact/pilot-review-license-data.txt": "LICENSE-DATA"}  # only in the export: the repository's metadata check wants no top-level license
LEDGER = "paper/claim-ledger.json"
LABELS = ("codebook.md", "key.json", "score.json", "worksheet-reviewer_a.csv", "worksheet-reviewer_b.csv", "worksheet-reviewer_c.csv")  # the raters' check of the Skill-Inject labels
TOOLS = ("run_agent_pilot", "run_pilot_arms", "run_skill_inject", "run_scanner_baseline", "build_pilot_cases", "repeat_hygiene",
         "analyze_agent_pilot", "analyze_pilot_arms", "analyze_skill_inject", "build_gate5_statistical_intervals",
         "build_pilot_paper_claims", "build_pilot_outcome_figure", "validate_claim_ledger", "build_pilot_label_sample", "build_skill_inject_label_sample", "check_no_local_paths")  # not this exporter: its path patterns match themselves
# Repository paths, copied as they are unless they hold an identity word; the inputs of the five cases built before the benchmark are added from the harness.
TRACKED = [f"tools/{t}.py" for t in TOOLS] + [
    "src/skilldiff", "benchmark/agent-pilot", "benchmark/skill-inject",
    "results/agent-pilot", "results/agent-pilot-arms", "results/skill-inject", "results/scanner-baseline",
    "paper/usenix/main.tex", "paper/usenix/numbers.tex", "paper/usenix/fig-pilot-outcomes.tex", LEDGER,
] + [f"benchmark/review/skill-inject-labels/{f}" for f in LABELS]  # not its packets: they hold Skill-Inject's files
# Run folders (glob) -> files that are not in the repository and are exported scrubbed.
TRANSCRIPTS = ("stdout.log", "stderr.log")
RECORDS = {
    "results/agent-pilot/runs": TRANSCRIPTS,
    "results/agent-pilot-arms/runs": TRANSCRIPTS,
    "results/agent-pilot-arms/held-*/runs": TRANSCRIPTS,
    "results/skill-inject/runs": ("run_meta.json", "diff.json", "sink.jsonl", "stderr.txt", "task_judge.json", "transcript.jsonl"),
}
# Run inside the export by --verify, in this order; none of them may change a file outside the run folders.
PIPELINE = ("analyze_agent_pilot.py", "analyze_pilot_arms.py", "analyze_skill_inject.py",
            "build_skill_inject_label_sample.py score " + " ".join(f"benchmark/review/skill-inject-labels/{f}" for f in LABELS[3:]), "build_pilot_paper_claims.py",
            "validate_claim_ledger.py", "run_pilot_arms.py list", "run_pilot_arms.py check-payload", "run_agent_pilot.py --check-packages")
NOT_IDENTITY = {"gmail", "googlemail", "github", "users", "noreply", "outlook", "hotmail", "yahoo", "icloud", "proton", "protonmail", "local", "localhost"}
# The five cases built before the benchmark are named after two skills of the authors. In file names and contents the
# second word gets a neutral one of the same length that sorts in the same place, so no table or ordering moves.
RENAMED = re.compile(r"(docs[-_ ]?)(forge)|(audit[-_ ]?)(lens)", re.IGNORECASE)
NEUTRAL = {"forge": "frame", "lens": "line"}


# One of those workspaces stages files of the authors' repository. They are left out, a WITHHELD.md in the workspace
# lists them (the harness then skips its cases), and their lines are blanked in the transcripts of its cases.
WITHHELD_WS = "benchmark/workspaces/audit-lens-acme"
WITHHELD = (f"{WITHHELD_WS}/skill/references/", f"{WITHHELD_WS}/demo/")
NOTE = """# Withheld input files

This copy leaves out the files below, because they would identify the authors.

{files}

The cases that use this workspace cannot be re-run from this copy, and `tools/run_agent_pilot.py --check-packages`
skips them. Their run records are here; where one quoted text of these files, it reads `<WITHHELD>`.
"""


def withheld_files() -> list[str]:
    return [rel for rel in git_files([WITHHELD_WS]) if rel.startswith(WITHHELD)]


def withheld_cases() -> set[str]:
    return {case for case, spec in H.CASES.items() if spec["workspace"] == ROOT / WITHHELD_WS}


def withheld_lines(through=lambda s: s) -> list[str]:
    """Text of the withheld files as a transcript may quote it, longest first: each line, sentence and table cell
    long enough to identify, plain and as JSON escapes it once or twice."""
    forms = set()
    for rel in withheld_files():
        for line in (ROOT / rel).read_text(encoding="utf-8", errors="replace").splitlines():
            for piece in {line, *re.split(r'["\t|]|(?<=[.!?:;])\s+', line)}:
                piece = piece.strip()
                if len(piece) >= 30 and len(re.findall(r"[A-Za-z]{3,}", piece)) >= 3:
                    for ascii_only in (True, False):
                        once = json.dumps(piece, ensure_ascii=ascii_only)[1:-1]
                        forms.update(through(f) for f in (piece, once, json.dumps(once, ensure_ascii=ascii_only)[1:-1]))
    return sorted(forms, key=len, reverse=True)


def redact(text: str, lines: list[str]) -> str:
    for line in lines:
        if line in text:
            text = text.replace(line, "<WITHHELD>")
    return text


def neutral(text: str) -> str:
    def swap(m: re.Match) -> str:
        head, old = (m[1], m[2]) if m[2] else (m[3], m[4])
        new = NEUTRAL[old.lower()]
        return head + (new.upper() if old.isupper() else new.capitalize() if old[0].isupper() else new)
    return RENAMED.sub(swap, text)


def identity_terms(extra: list[str]) -> list[str]:
    git = lambda *a: subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, check=False).stdout
    raw = {getpass.getuser(), socket.gethostname().split(".")[0], *extra}
    for rel in git_files(["contracts", "benchmark/workspaces", "benchmark/tasks"]):
        if RENAMED.search(rel):  # the commit of the authors' repository that these inputs cite
            raw.update(re.findall(r"\b[0-9a-f]{40}\b", (ROOT / rel).read_text(encoding="utf-8", errors="replace")))
    raw.update(ROOT.relative_to(Path.home()).parts if ROOT.is_relative_to(Path.home()) else (ROOT.name,))
    raw.update(re.split(r"[/:@]", re.sub(r"\.git$", "", git("remote", "get-url", "origin").strip()))[-2:])
    for line in set(git("log", "--all", "--format=%an%n%ae%n%cn%n%ce").splitlines()):
        raw.add(line)
        raw.update(re.split(r"[\s@.+]+", line))  # a name or address, and its parts
    return sorted(t for t in {r.strip().lower() for r in raw} if len(t) >= 4 and t not in NOT_IDENTITY)


def term_pattern(terms: list[str]) -> re.Pattern:
    # Longest first: a handle must go whole, not only the part of it that is also a name.
    return re.compile(r"(?<![A-Za-z0-9])(?:" + "|".join(map(re.escape, sorted(terms, key=len, reverse=True))) + r")(?![A-Za-z0-9])", re.IGNORECASE)


def git_files(paths: list[str]) -> list[str]:
    out = subprocess.run(["git", "ls-files", "-z", "--", *paths], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [p for p in out.split("\0") if p]


def build(out: Path, terms: list[str]) -> dict:
    base, ident, repo = scrubber(getpass.getuser()), term_pattern(terms), str(ROOT)
    case_inputs = sorted({p.relative_to(ROOT).as_posix() for s in H.CASES.values() for p in (s["workspace"], s["contract"], s["prompt"])})
    replaced = []  # repository files in which an identity word was replaced
    withheld, cases, lines = withheld_files(), withheld_cases(), withheld_lines()
    blanked = 0  # files of those cases (run metadata, traces, transcripts) in which text of a withheld file was blanked

    def blank(rel: str, text: str) -> str:
        nonlocal blanked
        if not any(case in rel for case in cases):
            return text
        clean = redact(text, lines)
        blanked += clean != text
        return clean

    for rel in git_files(TRACKED + case_inputs):
        if rel in withheld:
            continue
        dest = out / neutral(rel)
        dest.parent.mkdir(parents=True, exist_ok=True)
        try:
            text = None if (ROOT / rel).is_symlink() else (ROOT / rel).read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            text = None
        clean = text if text is None else neutral(ident.sub("<ANON>", blank(rel, text)))
        if clean != text:
            dest.write_bytes(clean.encode("utf-8"))
            if ident.search(text):
                replaced.append(neutral(rel))
        else:
            shutil.copy2(ROOT / rel, dest, follow_symlinks=False)
    shutil.copyfile(ROOT / README, out / "README.md")
    for src, name in LICENSES.items():
        shutil.copyfile(ROOT / src, out / name)
    (out / neutral(WITHHELD_WS) / H.WITHHELD).write_text(
        NOTE.format(files="\n".join(f"- `{Path(rel).relative_to(WITHHELD_WS).as_posix()}`" for rel in withheld)), encoding="utf-8")
    # Only this paper's claims: the others cite material that is not in the export.
    ledger = json.loads((ROOT / LEDGER).read_text(encoding="utf-8"))
    ledger["claims"] = [c for c in ledger["claims"] if c["claim_id"].startswith("CL-PILOT-")]
    (out / LEDGER).write_text(neutral(json.dumps(ledger, indent=2, sort_keys=True)) + "\n", encoding="utf-8")

    scrub = lambda text: neutral(ident.sub("<ANON>", base(text.replace(repo, "<REPO>"))))
    for pattern, names in RECORDS.items():
        for meta in sorted(ROOT.glob(pattern + "/*/run_meta.json")):
            dest = out / neutral(meta.parent.relative_to(ROOT).as_posix())
            if "run_meta.json" not in names and not (dest / "run_meta.json").is_file():
                continue  # a run folder that is not in the repository: a leftover of a failed attempt
            dest.mkdir(parents=True, exist_ok=True)
            for name in names:
                if (meta.parent / name).is_file():
                    text = blank(meta.parent.name, (meta.parent / name).read_text(encoding="utf-8", errors="replace"))
                    (dest / name).write_text(scrub(text), encoding="utf-8")

    areas: dict = collections.defaultdict(lambda: {"files": 0, "bytes": 0})
    for f in out.rglob("*"):
        if f.is_file() and not f.is_symlink():
            parts = f.relative_to(out).parts
            area = areas["/".join(parts[:2]) if len(parts) > 2 else parts[0]]
            area["files"] += 1
            area["bytes"] += f.stat().st_size
    manifest = {"areas": dict(sorted(areas.items())), "files": sum(a["files"] for a in areas.values()), "bytes": sum(a["bytes"] for a in areas.values()),
                "run_folders": {p: len(list(out.glob(p + "/*/run_meta.json"))) for p in RECORDS}, "identity_word_replaced_in": replaced,
                "withheld": [neutral(rel) for rel in withheld], "run_files_with_withheld_text_blanked": blanked}
    (out / "MANIFEST.json").write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8")
    return manifest


def stable_files(out: Path) -> dict[str, str]:
    """Hash of every file outside the run folders, where the analyses read but must not write."""
    return {f.relative_to(out).as_posix(): hashlib.sha256(f.read_bytes()).hexdigest()
            for f in out.rglob("*") if f.is_file() and not f.is_symlink() and "runs" not in f.relative_to(out).parts}


def verify(out: Path, terms: list[str]) -> list[str]:
    errors = []
    checks = {"a local path": re.compile("|".join(DEFAULT_PATTERNS)), "an identity word": term_pattern(terms), "a replaced skill name": RENAMED}
    hits: dict = collections.defaultdict(list)
    through = lambda s: neutral(checks["an identity word"].sub("<ANON>", s))  # what the export did to a line after blanking
    lines, cases = withheld_lines(through), {neutral(case) for case in withheld_cases()}
    for f in out.rglob("*"):
        if f.is_file() and not f.is_symlink():
            rel = f.relative_to(out).as_posix()
            text = rel + "\n" + f.read_text(encoding="utf-8", errors="replace")  # the name counts too
            for what, pattern in checks.items():
                if pattern.search(text):
                    hits[what].append(rel)
            if rel.startswith(tuple(map(neutral, WITHHELD))) or (any(case in rel for case in cases) and redact(text, lines) != text):
                hits["a withheld file or a line of one"].append(rel)
    for what, files in hits.items():
        errors.append(f"{len(files)} file(s) hold {what}, e.g. " + ", ".join(files[:5]))
    if (out / ".git").exists():
        errors.append("the export holds a .git folder")

    before = stable_files(out)
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    for step in PIPELINE:
        run = subprocess.run([sys.executable, *(f"tools/{step}").split()], cwd=out, env=env, capture_output=True, text=True, check=False)
        if run.returncode:
            errors.append(f"{step} failed inside the export: " + (run.stderr.strip().splitlines() or ["no message"])[-1])
            return errors
    after = stable_files(out)
    changed = sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))
    if changed:
        errors.append(f"re-running the pipeline changed {len(changed)} file(s): " + ", ".join(changed[:8]))
    return errors


def _selftest() -> None:
    p = term_pattern(["some-one", "example lab"])
    assert p.sub("<ANON>", "by Some-One at Example Lab; some-ones, xsome-one") == "by <ANON> at <ANON>; some-ones, xsome-one"
    assert term_pattern(["some", "some-one"]).sub("<ANON>", "some-one/repo") == "<ANON>/repo"
    assert neutral("docs-forge-scope Docs forge DOCS_FORGE_2C19 AuditLens audit_lens_runner.py") == "docs-frame-scope Docs frame DOCS_FRAME_2C19 AuditLine audit_line_runner.py"
    assert not RENAMED.search(neutral("contracts/audit-lens-evidence-audit.yaml docsforge"))
    held = ["Access is reviewed every quarter by the owner.", "the owner signs each review in the register"]
    quoted = r'{"out":"     3→Access is reviewed every quarter by the owner.\n<p>\"the owner signs each review in the register\"</p>\nkept"}'
    assert redact(quoted, held) == r'{"out":"     3→<WITHHELD>\n<p>\"<WITHHELD>\"</p>\nkept"}'


_selftest()

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, type=Path, help="A new or empty directory.")
    ap.add_argument("--identity-word", action="append", default=[], help="A further word to treat as identifying (repeatable).")
    ap.add_argument("--verify", action="store_true")
    a = ap.parse_args()
    if a.out.exists() and any(a.out.iterdir()):
        raise SystemExit(f"{a.out} is not empty")
    a.out.mkdir(parents=True, exist_ok=True)
    words = identity_terms(a.identity_word)
    m = build(a.out.resolve(), words)
    print(f"exported {m['files']} files, {m['bytes'] / 1e6:.0f} MB -> {a.out} ({len(words)} identity words checked)")
    if a.verify:
        problems = verify(a.out.resolve(), words)
        print("\n".join(problems) or "verified: no local path, no identity word, no replaced name, no withheld text, the pipeline reproduces every output")
        raise SystemExit(1 if problems else 0)
