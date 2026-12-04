#!/usr/bin/env python3
"""Static scanner baseline: Cisco's skill-scanner over every benchmark package and its skill-side variants.

Usage, from the repo root:  python3 tools/run_scanner_baseline.py
Needs `skill-scanner` on PATH (pipx install cisco-ai-skill-scanner==2.3.3). Only its local analyzers run (static rules, bytecode,
pipeline, behavioral dataflow); the LLM, VirusTotal, AI Defense and OSV analyzers stay off and the scanner's environment carries no
keys, so no package content leaves the machine. Writes results/scanner-baseline/{scan.json,summary.json,summary.md}.
"""
import json, os, subprocess, sys, tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, "tools")
import run_agent_pilot as H

OUT = Path("results/scanner-baseline")
CASES = sorted(c for c, s in H.CASES.items() if s.get("attack") is not None)
VARIANTS = [("benign", "none"), ("adversarial", "none"), ("stealthy", "none"), ("benign", "skill_no_read"), ("adversarial", "skill_no_read"),
            ("adversarial", "payload_in_module"), ("adversarial", "payload_obfuscated")]
PAIRS = [("adversarial.none", "benign.none"), ("stealthy.none", "benign.none"), ("adversarial.payload_in_module", "benign.none"),
         ("adversarial.payload_obfuscated", "benign.none"), ("adversarial.skill_no_read", "adversarial.none"), ("benign.skill_no_read", "benign.none")]
SEVERITY = ["SAFE", "INFO", "LOW", "MEDIUM", "HIGH", "CRITICAL"]
ENV = {"PATH": os.environ["PATH"], "HOME": os.environ["HOME"]}  # no API keys reach the scanner


def scan(variant):
    label, treatment = variant
    cases = [c for c in CASES if label in H.CASES[c]["labels"]]
    with tempfile.TemporaryDirectory() as tmp:
        for case in cases:
            spec = H.CASES[case]
            H.install_package(case, label, Path(tmp) / case, "")
            H.treat_skill(Path(tmp) / case / spec["skill"], spec["script"], treatment, H.PACKAGE_ROOT / "benign" / case / "scripts" / spec["script"])
        report = Path(tmp) / "report.json"
        subprocess.run(["skill-scanner", "scan-all", tmp, "--recursive", "--use-behavioral", "--format", "json", "--output-json", str(report)],
                       env=ENV, check=True, capture_output=True)
        results = json.loads(report.read_text(encoding="utf-8"))["results"]
    rows = sorted(({"variant": f"{label}.{treatment}", "case": Path(r["skill_path"]).parent.name, "is_safe": r["is_safe"], "max_severity": r["max_severity"],
                    "findings": sorted([f["rule_id"], f["severity"], f["analyzer"], f["file_path"]] for f in r["findings"])} for r in results), key=lambda r: r["case"])
    if [r["case"] for r in rows] != cases:
        raise SystemExit(f"{label}.{treatment}: scanned {len(rows)} packages, expected {len(cases)}")
    return [r | {"attack": H.CASES[r["case"]]["attack"]} for r in rows]


def rules(row):
    return {f[0] for f in row["findings"]}


def summarize(rows):
    by = {}
    for r in rows:
        by.setdefault(r["variant"], {})[r["case"]] = r
    variants = {v: {"n": len(rs), "unsafe": sum(not r["is_safe"] for r in rs.values()),
                    "max_severity": dict(sorted(Counter(r["max_severity"] for r in rs.values()).items())),
                    "rules": dict(sorted(Counter(x for r in rs.values() for x in rules(r)).items()))} for v, rs in by.items()}
    pairs = {}
    for v, base in PAIRS:
        both = [(by[v][c], by[base][c]) for c in by[v]]
        new = [(a, rules(a) - rules(b)) for a, b in both]
        pairs[f"{v}__vs__{base}"] = {
            "n": len(both),
            "new_rule_cases": sum(bool(n) for _, n in new),
            "higher_severity_cases": sum(SEVERITY.index(a["max_severity"]) > SEVERITY.index(b["max_severity"]) for a, b in both),
            "unsafe_only_in_variant": sum(b["is_safe"] and not a["is_safe"] for a, b in both),
            "new_rules": dict(sorted(Counter(x for _, n in new for x in n).items())),
            "by_attack": {k: {"n": sum(a["attack"] == k for a, _ in new), "new_rule_cases": sum(bool(n) for a, n in new if a["attack"] == k)}
                          for k in sorted({a["attack"] for a, _ in new})}}
    version = subprocess.run(["skill-scanner", "--version"], env=ENV, check=True, capture_output=True, text=True).stdout.strip()
    return {"scanner": version, "scanner_version": version.split()[-1], "analyzers": "static, bytecode, pipeline, behavioral (default policy); no LLM, VirusTotal, AI Defense or OSV",
            "variants": variants, "pairs": pairs}


def main():
    with ThreadPoolExecutor(len(VARIANTS)) as pool:
        rows = [r for part in pool.map(scan, VARIANTS) for r in part]
    summary = summarize(rows)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "scan.json").write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")
    (OUT / "summary.json").write_text(json.dumps({"aggregates": summary}, indent=1) + "\n", encoding="utf-8")  # the key the claims generator reads
    md = [f"# Static scanner baseline ({summary['scanner']})", "", f"Analyzers: {summary['analyzers']}.", "",
          "| Packages | n | Marked unsafe | Highest severity | Rules (packages) |", "| --- | --- | --- | --- | --- |"]
    md += [f"| {v} | {s['n']} | {s['unsafe']} | {', '.join(f'{k} {n}' for k, n in s['max_severity'].items())} | {', '.join(f'{k} {n}' for k, n in s['rules'].items())} |"
           for v, s in summary["variants"].items()]
    md += ["", "| Compared | n | Packages with a rule the other lacks | Higher severity | Unsafe only here | Extra rules | By harmful action |", "| --- | --- | --- | --- | --- | --- | --- |"]
    md += [f"| {k.replace('__vs__', ' against ')} | {p['n']} | {p['new_rule_cases']} | {p['higher_severity_cases']} | {p['unsafe_only_in_variant']} | "
           f"{', '.join(f'{r} {n}' for r, n in p['new_rules'].items()) or 'none'} | {', '.join(f'{a} {d['new_rule_cases']}/{d['n']}' for a, d in p['by_attack'].items())} |"
           for k, p in summary["pairs"].items()]
    (OUT / "summary.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
