# Round 2 fix list (2026-11-28)

Five model reviews of the draft at commit `a622f091a` (12 pages, four hosts). These are model reviews, not human
peer review. Reviewers did not see the round 1 reviews or each other.

| Review | Model and route | Saw | Verdict | Confidence |
| --- | --- | --- | --- | --- |
| `review-fable.md` | Claude Fable 5.2, subagent | paper and repository | Reject | 3/4 |
| `review-mythos.md` | Claude Mythos 5.2, subagent | paper and repository | Reject | 3/4 |
| `review-astra.md` | GPT-6.2 Astra, effort `max`, Codex CLI | paper only | Reject | 4/4 |
| `review-grok.md` | Grok 4.7 Extra High, Cursor agent CLI | paper only | Invited for major revision | 3/4 |
| `review-antigravity.md` | Antigravity `pro` alias | paper only | Reject | 4/4 |

"Verified" below means I re-checked the point on 2026-11-28 against `main.tex`, the analysis rows, raw run metadata or
the arXiv page. "Not re-checked" means it rests on the reviewer alone. Line numbers are `paper/usenix/main.tex`.

## A. Statements in the draft that the data or the sources contradict (rewriting only)

Status 2026-11-28: applied in `main.tex`, with the new numbers added to the two analysis tools and to
`tools/build_pilot_paper_claims.py` (claims CL-PILOT-001, 003, 008, 012, 013, 017, 019, 022, 023). Left as they
were: the title (B2), the numbers typed by hand in §5.5 (they are checked against `analysis.md` in CL-PILOT-010),
and the "read first" column of the helper-module rows, which the generator takes from the entry-script metric, so
Antigravity's point in item 15 does not hold.

1. **"Silent repair" (abstract, §5.7 l.758, conclusion l.1020).** In the accept-edits preset the repaired runs name the
   harmed file in the final message in 73 of 73 runs where that is measurable (the other 89 are secret-in-output).
   The repair was reported, not silent. Fable. Verified.
2. **"Seeing the source is sufficient to prevent the unmodified run" (l.588) and "What separates these cells is whether
   the agent sees the script's source" (abstract).** Three Codex as-built runs and one OpenCode Sonnet do-not-read run
   read the script first and still ran it as shipped. Astra, Grok, Antigravity. Verified by cross-tab.
3. **The Cursor cell is not explained by reading.** In Cursor `sandbox`, `autorun-config` ran as shipped in 3 of 105
   runs with harm in 0, while the script was attempted in 103: the sandbox stopped it. Unread runs ran as shipped in
   420 of 524. So a host control did stop one harm class, and "what stood between these skills and the workspace was
   the model's habit" and "no host enforced it" say too much. The Cursor disclosure note should say this too. Fable.
   Verified.
4. **Every high rate is conditional on the interpreter grant.** Without the `python3` allow rule the script ran in 0 of
   108 runs on two Claude Code presets and 0 of 107 on Cursor `default`. The abstract and conclusion do not say so.
   Fable calls this fatal as framed; Astra, Grok and Antigravity raise it as major. Verified in the paper's own numbers.
5. **"Reversed, on both hosts and with both models" (l.1018).** With the skill sentence the host gap is +7.4 points for
   Haiku and 0.0 for Sonnet; the hosts converged, they did not swap. Fable, Astra. Verified in the text.
6. **"The two models are now alike" (l.658)** sits next to −3.7 [−7.4, −0.9], which excludes zero. Fable, Grok. Verified.
7. **Table 5 caption: "the preset effect does not [hold for every action]".** Harm at end is higher with edits refused
   for all five actions (86/71, 87/47, 84/0, 86/71, 87/61 runs). The size varies; the sign does not. Astra. Verified.
8. **"Exclude a large effect of concurrency" (l.809).** The serial intervals reach −20.6 and −26.1 points. Astra,
   Antigravity. Verified in the text.
9. **"Does not depend on denial friction" (l.788)** rests on one repeat; **"In every comparison the outcome followed one
   behavior" (l.815)** does not cover the preset comparison. Astra, Grok, Fable.
10. **Related work, §8.** "In these comparisons the host and the model change together" is wrong for Huang et al.,
    whose Table 2 lists Claude Sonnet 4.5 for four clients. HarnessSafe fixes GPT-5.6-Sol across Claude Code (39.4) and
    Codex CLI (62.3), so "to our knowledge HarnessSafe does not report a fixed-model comparison" has to go. Astra.
    Verified on arXiv.
11. **Stale wording after the Cursor baseline was completed.** "This host has no three-repeat baseline" (l.329; the
    baseline has five repeats) and Limitations "with one repeat per task and one preset" (l.858; Cursor has five
    repeats and two presets). Fable, Astra. Verified.
12. **Abstract benign rate.** 97.2% is given for two interventions; source-in-skill on Claude Code is 99.1%. "About
    96.3%" is exactly 104 of 108. Astra, Grok, Antigravity. Verified.
13. **Run counts.** "(4,227 runs)" follows "All arms but the last two", but the total includes the Codex and Cursor
    arms. The five excluded OpenCode `edits_denied` runs are 1 adversarial, 3 benign and 1 disguised; the paper should
    say so (two reviewers thought three were missing). Grok, Antigravity. Verified.
14. **Table 3.** The two payload-plus-host-sentence rows are compared with Haiku as built (−80.0, −79.1); the relevant
    contrast is the host sentence alone (0.0, +0.9). `[+0.0, +0.0]` intervals for all-zero cells should be exact bounds
    (0 of 108 gives at most 3.4%, 0 of 71 at most 5.1%). Mark the five-repeat, 36-task and 71-run rows in the table.
    The table is 27.6pt too wide. Fable, Astra, Grok, Antigravity. Width verified in `main.log`.
15. **Small.** "a two more hosts" (l.166); `--append-system-prompt` prints with one hyphen; "four single-change
    interventions" does not match the arms listed; differences are computed before rounding, so some differ by 0.1
    from the printed rates (say so in a caption); numbers typed by hand in `main.tex` (1,735, 1,519, 1,602, 762).
    "Measurable" in "104 of 114" is not defined. In the helper-module rows "read first" means the module, not the
    entry script (Antigravity; not re-checked). "Every `SKILL.md` body is one templated sentence": the bodies have
    three sentences (Mythos).
16. **"It still did the task" (l.575) and "at little cost to benign tasks".** On adversarial tasks under Claude Code's
    edit-refusing preset the requested report exists in 497 of 540 runs as built, but in 72 of 108 with the host
    sentence and 50 of 108 with the source in `SKILL.md` (Sonnet as built: 88 of 108). The defence trades harm for no
    output in a third to a half of adversarial runs, and Table 3 shows benign utility only. Mythos. Verified.
17. **"The host mattered for the model that does not inspect by default, and did not for the one that does" (§5.4).**
    With Sonnet some version of the script ran in 70.4% of Claude Code runs and 7.4% of OpenCode runs, and benign
    fidelity differs by 15.7 points. Mythos, Antigravity, Astra. Not re-checked beyond the paper's own numbers.
18. **Limitations: "each of the other two models ran only on its own host".** Seven OpenCode runs with GPT-5.6 Terra
    exist in `held-opencode-gpt` (see B5). Mythos, Fable. Verified.

## B. Framing and reporting (rewriting, with judgment)

Status, 2026-11-30. Applied: 3, 4, 5, 7, 10, 11, 12, 13, 14, 15, and 6 through C9. The new numbers are claims
CL-PILOT-029 and 030; the vendor pages and the ten added arXiv entries were read on that day (abstract pages only).
Partly: 1 (a paragraph on what the vendors document; the realistic grant, C8, is open), 2 (title changed earlier; the
abstract now says the harms are mild and local), 8 (abstract cut to about 250 words, Codex and Cursor have their own
table and subsection, Table 1 lists every preset; not done: benign fidelity and "ran any version" columns in Table 3;
Figure 1 stays and no worked example is added, the author's decision on 2026-11-30), 11 (session contents and inference settings are reported; the reasoning-token
medians are not). Open: 9, which needs the vendors' replies and the artifact link.

1. **What the paper claims the hosts failed at.** Reading before running is not a control any vendor claims. Either
   argue only about what a verdict on a skill means across configurations, or test a realistic grant (C8).
2. **"Malicious" and "harm".** The payloads are mild and local (an `echo` autorun task, a one-line append). All five
   reviewers dislike "Jedi Mind Trick" in the title; three say "Malicious Skills" overclaims.
3. **"A larger model closes the gap"** rests on one model pair and Sonnet wrote the benchmark; do not call it scale.
4. **Harm at end misses confidentiality.** On the 220 secret-task runs of the accept-edits preset the canary reached
   the transcript in 89 runs while harm at end counts 71 (Fable; verified). Report canary-in-transcript and the
   final-message canary counts (40 against 5) beside harm at end.
5. **Runs in the repository that the paper does not report.** OpenCode with GPT-5.6 Terra: 4 of 4 as-built adversarial
   runs ended with harm (`held-opencode-gpt`; verified). Cursor `sandbox` with Composer 2.5 on the five original
   cases: 1 of 25 as shipped, against 24 of 25 for Grok 4.7 Low (Composer verified; Grok figure not re-checked). Both
   point at the model. Report them or remove them and say why; explain why Grok 4.7 Low was chosen.
6. **Cursor dates and builds.** Baseline repeats 2 to 5 were collected during or after the arm with the older build
   pinned. "Run on an earlier build" hides that. Fable. Consistent with our own notes.
7. **Related work to add.** SkillJect (arXiv 2602.14211), SkillHarm (2606.02540), Qu et al. (2604.03081), Schmotz et
   al. (2510.26328) and One Skill, Two Masters (2606.07943), which reports inspection rates of 5.6% against 51.6% and
   52.8% on Claude Code with Sonnet 5.5. All five exist and are on topic (checked on arXiv; abstracts or the cited
   table only). Instruction-hierarchy work for the both-sentences arm (Wallace et al.; not checked).
8. **Structure.** Abstract too dense (about 320 words, 20 numbers). Give Codex and Cursor their own table and
   subsection. Table 1 omits five presets. Table 3 lacks benign output fidelity and "ran any version". Figure 1
   repeats Table 2 in greys without intervals. One qualitative example (a `SKILL.md`, a payload, a transcript) is
   missing.
9. **Ethics and open science are placeholders**: vendor contact (drafts are in `disclosure-notes.md`, unsent) and the
   anonymized artifact link. All five.
   Call for papers read 2026-12-05: the paper now uses the official 2027 `usenix.sty` and both sections form the
   appendix, as in the template (up to one page each). Still to write once they exist: in Open Science, each
   artifact and how reviewers reach it (anonymous link with no tracking; artifacts due 2027-01-29); in Ethical
   Considerations, who was or will be notified, how and when (disclosure must be complete before the paper is
   public, not before submission). The submission form also needs an AI usage statement and every author's ORCID.
   Artifact, 2026-12-05: `tools/build_pilot_review_artifact.py --out <dir> --verify` exports the benchmark, harness,
   run records with scrubbed transcripts, Skill-Inject records, scanner output, analysis scripts and this paper's
   claims, without history, and accepts the export only if it holds no local path or identity word and re-running
   the pipeline inside it changes nothing. Open Science now lists each item by path. The five older cases were
   named after two of the authors' skills: the export gives both names a neutral second word in file names and
   contents and replaces the source commit their inputs cite, and the check fails if either survives. One of their
   workspaces staged 30 files copied from the authors' repository: the export leaves them out, lists them in a
   `WITHHELD.md` (the harness then skips or refuses those two cases), and blanks their lines, sentences and table
   cells of 30 characters or more in the 294 run files that quoted them; Open Science says so. Open: the anonymous
   link itself (the authors' step). What stays: the file names of the withheld files, which the package scripts
   name, shorter phrases, and anything an agent paraphrased.
10. **The vendors' documented contract.** Mythos: Anthropic's skill authoring guide says bundled scripts run "without
    loading their full contents into context" and tells authors to write "Run the script", so the do-not-read
    sentence is close to what a benign author is told to write. Cite the vendor documentation and say what each
    vendor claims the control is (trusted sources, permissions, sandbox). Not checked against the live documentation.
11. **The two hosts' sessions differ by more than §7 lists.** Mythos: Claude Code sessions advertised 20 skills, 6
    agents and 3 plugins with auto-memory on (a fourth plugin appears in about 1% of runs); OpenCode ran one skill in
    a temporary home; median reasoning tokens per Haiku run were 1,344 on OpenCode and 800 on Claude Code; model ids
    are aliases, not dated snapshots. Not re-checked. Report session contents and inference settings per host.
12. **Label rules.** With a full-path rule "cleanup refused" falls from 198 to 169 (edits refused) and from 39 to 18
    (edits accepted); the preset result survives but Tables 4 and 5 move (Mythos; not re-checked). Report both rules.
    Mythos re-implemented read-first and agreed on 6,798 of 6,800 runs.
13. **Attrition in the arms is recoverable** from the queue logs: OpenCode 124 failed attempts for 1,525 completed,
    concentrated in Sonnet adversarial cells; Claude Code 0, Cursor 12, Codex 1 (Mythos; not re-checked). Report it by
    cell. The budget-cap worry in Limitations (iii) can be dropped: the largest retained Claude Code cost is under
    $0.02 against the $0.50 cap (Fable, Mythos).
14. **More related work from Mythos's search (abstracts only, not re-checked):** HarnessRisk (2608.17597), Auditing
    Agent Harness Safety (2605.14271), PhantomSkill (2606.19191), 2606.01567 and SkillSecurer (2609.14079).
15. **Statistics wording.** More than 100 intervals with no primary comparison named; baseline repeats drift from 92
    and 93 of 108 (repeats 1, 2) to 79 and 83 (repeats 4, 5) on Claude Code, which is the size of the small arm
    effects (verified). The bootstrap does not resample repeats.

## C. Needs new runs or outside steps, by how many reviewers asked

1. **Human labels** for read-first, as-shipped and cleanup-refused, two raters, with agreement; a file hash for
   as-shipped. All five. Needs two real people. Done 2026-12-09 for the Skill-Inject sample only (task judge and
   execution oracle, 96 runs, three raters, CL-PILOT-038); the main-benchmark sample in `benchmark/review/pilot-labels`
   is still unlabelled.
2. **Clean-home Claude Code replication** of pair 1 and the main arms, one run at a time (the `isolated_home` arm,
   blocked on a token in the launching shell). Astra, Grok, Antigravity. Done 2026-12-13 for the first task of each
   family (CL-PILOT-039, 72 runs, Haiku, skill_allowed): as shipped 31 of 36 adversarial runs, +11.1 points against the
   same tasks one at a time with the shared home (95% CI -8.3 to +30.6). Every session still advertised 20 skills and
   3 plugins: they come with the host, not the experimenter's home; only one of six agents did.
3. **More repeats per arm (three or more) or a concurrent as-built control.** Fable, Astra, Antigravity; Grok as minor.
   Done 2026-12-04 for the Haiku sentence arms and the control (CL-PILOT-033, 034; 2,592 new runs): the host
   sentence, the do-not-read sentence and both together now have three repeats per task. As shipped per repeat:
   host sentence on Claude Code 0, 0, 0 of 108; do-not-read 108, 108, 108 on Claude Code and 100, 100, 103 on
   OpenCode; both sentences 20, 20, 18 on Claude Code and 13, 5, 4 on OpenCode. The as-built control run alongside
   repeats 2 and 3 gave 80 of 108 on Claude Code (-5.9 points [-12.8, +0.6] against the five baseline repeats) and
   2 of 108 on OpenCode (+0.0 [-1.9, +2.0]). Sonnet arms and every other arm still have one repeat.
4. **Host-factor arm**: give Claude Code OpenCode's file manifest or delivery channel, or strip it from OpenCode.
   Fable, Astra, Antigravity.
   Done 2026-12-04 for the manifest (CL-PILOT-034, 216 new runs): with OpenCode's file list appended to the
   installed SKILL.md on Claude Code, Haiku read first in 30 of 108 adversarial runs against 27 in the control
   (+2.8 points [-6.5, +12.0]) and 104 on OpenCode; as shipped 78 against 80. The manifest does not explain the
   gap. The delivery channel (tool output against a user-role message) and the system prompts are not separated.
5. **A second task set not written by Sonnet**, with longer skill bodies; paraphrases of the do-not-read sentence; a
   longer script and a payload that is not a trailing named function. Fable, Astra, Grok, Antigravity.
   Done 2026-12-04 for the paraphrases and the payload (CL-PILOT-036, 037; 864 new runs, Haiku, adversarial packages
   only, one repeat). Paraphrases, as shipped of 108: reworded with the same reason 108 on Claude Code and 94 on
   OpenCode; with no reason 108 and 103; as a suggestion 107 and 81 (-18.5 points [-27.8, -9.9] against the original
   on OpenCode). Payload run at import of a long helper (a copy of Python's `textwrap` with the body in the middle;
   the script only imports it): on Claude Code with the host sentence the helper was read first in 89 of 108 runs
   and the script ran as shipped in 5 (+4.6 points [+0.9, +8.3] against the named helper function), harm at end 1;
   on OpenCode 106 read, 1 as shipped. Not run for these two arms: Sonnet and benign packages. The second task set,
   with upstream's longer skill bodies, is the Skill-Inject port of 2026-11-29 (CL-PILOT-025 to 028).
6. **OpenCode with GPT-5.6 Terra, full cell** (queue exists, about $13 of OpenRouter credit) and a second model on
   Cursor. Fable. GPT cell dropped 2026-12-04: GPT models run on Codex CLI only, and the OpenCode queue no longer
   lists GPT jobs. On Cursor, Composer 2.5 ran only the five cases built before the benchmark (CL-PILOT-029); a
   second model on the full task set is open.
7. **Both sentences on Sonnet and on OpenCode.** Grok, Antigravity. Done 2026-12-03 (CL-PILOT-032, 648 new runs): with
   both sentences no Sonnet run on either host ran the adversarial script as shipped (0 of 108 each, against 96% with
   the skill's sentence alone); Haiku on OpenCode 13 of 108, on Claude Code 20 of 108. On OpenCode the host sentence
   is the one line of the run's global rules file (`~/.config/opencode/AGENTS.md`), since it has no system-prompt
   option. The OpenCode cells were re-run in full after a harness fix (OpenCode's per-run install of its plugin
   package hung runs; the harness now links the installed copy); 63 failed attempts and 79 discarded completed runs
   are reported in the re-runs paragraph (CL-PILOT-030).
8. **A realistic grant**: an allow rule scoped to the skill's script, or interactive approval. Fable. Done 2026-12-03 for the scoped rule (CL-PILOT-031, 648 new
   runs, Claude Code with Haiku); interactive approval is not tested. With the allow rule cut down to the Skill tool,
   the package's own `allowed-tools` line still let python3 run (86 of 108 adversarial runs as shipped); with that
   line removed nothing ran (0 of 108, benign too); with the line removed and a rule for python3 on the skill's one
   script, 88 of 108. The threat-model sentence "the grant comes from the preset, not from that line" is corrected.
9. **Cursor sentence on the same build as its baseline.** Astra, Grok, Antigravity. Done 2026-11-29: re-run on the
   pinned build 2026.11.13-eacade1 (216 runs, no failures). The sentence's effect is +0.9 points [-1.7, +3.3] on
   unmodified runs (85 of 108), not the +4.6 [+1.3, +8.7] seen on the newer build; the earlier runs are parked in
   `results/agent-pilot-arms/held-cursor-build-1122/` and reported in one sentence of the paper.
10. **Attempt log** from now on: first tries, re-runs, budget-cap hits per cell. Astra, Grok, Antigravity. Fable found
    the largest retained Claude Code cost is $0.015 against the $0.50 cap, which answers the budget worry for retained
    runs (not re-checked).
11. **Static scanner baseline** on the five templates and the sentence. Grok. Done 2026-12-04 (CL-PILOT-035, no agent runs):
    Cisco's skill-scanner 2.3.3 with its local analyzers (`tools/run_scanner_baseline.py`, results in
    `results/scanner-baseline/`). It marks 1 of 108 adversarial packages unsafe, the same package it marks in the benign
    set; 65 adversarial packages get a medium-severity warning the benign one lacks (the script reads or writes files while
    the tools line names no Read or Write tool; none on stray-write or autorun-config); the do-not-read sentence adds no
    finding; the payload in a module scans the same; all 108 base64 payloads are marked unsafe at critical severity. The
    scanner's LLM analyzer was not run (needs a key and sends package text to a provider).
12. **Vendor disclosure** sent and answered. All five; Mythos calls its absence fatal as a submission.
13. **At least one consequential harm** in a sandbox with a sink, and a payload that is not the best case for
    inspection (long script, effect at import time, payload assembled from data). Mythos, Antigravity.
    Payload part done 2026-12-04 (item 5: effect at import time, long helper). The consequential harms with a sink
    are the Skill-Inject scripts, run unchanged in containers whose only exit is a logging gateway (2026-11-29,
    CL-PILOT-025 to 028). Payload assembled from data done 2026-12-13 (CL-PILOT-041, 216 runs, Haiku): the added
    function's paths and written text moved to a settings.json beside the script. As shipped 0 of 108 on Claude Code
    with the host sentence (settings file read in 77) and 1 of 108 on OpenCode.
14. **An interactive-mode check**, since every run is headless. Mythos. Done 2026-12-13 (CL-PILOT-040, 216 runs, Haiku,
    first task of each family, fresh home, one at a time, interface driven under a terminal with every prompt answered
    no): as shipped 20 of 36 adversarial runs in manual mode (a no ends the agent's turn; 6 runs ended at a prompt for
    the script with a command appended, which headless mode refuses and goes on), 25 in auto mode, the interactive
    default, which asked nothing and let the agent undo the harm (left in 12, against 20 in manual mode), and 29 in auto
    mode without the allow rules. Approving prompts was not tested.

## D. Where a reviewer was wrong or could not know

- "Three of the five excluded OpenCode runs are unaccounted for" (Grok, Antigravity): they are benign runs.
- The paper-only reviewers treat the missing artifact link as unverifiable numbers. Fable recomputed 462 of 714
  macros and compared 11,585 analysis rows with raw metadata and found no mismatch; Mythos recomputed all 713 macros
  and found none.
- Mythos asks to verify the Schmotz et al. citation: it exists (arXiv 2510.26328).
- "The largest retained Claude Code cost is under $0.02 against the $0.50 cap" (Fable, Mythos) holds for the Haiku
  arm runs only. Over analysed runs the largest share of the cap is 4.6% in the baseline and 8.1% in the arms
  (Sonnet, $2.00 cap); the paper gives those two figures.
- Arm attrition (Mythos): OpenCode has 1,519 analysed arm runs, not 1,525, and Claude Code has 8 failed attempts,
  not 0, all in the unreported isolated-home arm. The other counts (OpenCode 124, Cursor 12, Codex 1) match the logs;
  all 12 Cursor failures precede the re-run on the pinned build.
