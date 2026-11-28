# Model review, round 2: "You Don't Need to Read This Script" (HostDiff)

- **Reviewer model:** Claude Mythos 5.2
- **Date:** 2026-11-28
- **Venue assumed:** USENIX Security 2027, Cycle 2, research track
- **Read:** `paper/usenix/main.tex`, `numbers.tex`, `fig-pilot-outcomes.tex`, `refs.bib`, `README.md`, the built PDF (pages 4 to 6 as images, the rest as extracted text, build log); `paper/claim-ledger.json` (the 25 `CL-PILOT-*` claims); both `analysis.json` and `analysis.md` files; every `run_meta.json` under `results/agent-pilot/runs` (8,284) and `results/agent-pilot-arms/runs` (4,272); about 6,800 transcripts by script and about ten by eye; the queue logs and the two `held-*` folders under `results/agent-pilot-arms`; `benchmark/agent-pilot/` (all `family.json`, all 108 `SKILL.md` pairs by script, three payload diffs by eye); the five tools named in the request.
- **Did not read:** anything else under `paper/usenix/reviews/`, and `paper/usenix/disclosure-notes.md`.
- **Did not check:** the USENIX Security 2027 call (page limit, ethics and open-science rules are stated from the 2025 and 2026 calls, from memory); full texts of prior work (abstracts and search snippets only, and many cited 2026 papers are newer than my training data); the bib metadata; the package check, `check-payload`, `validate_claim_ledger.py` and the scrubbed export (none were run); the 762 set-aside OpenCode runs; the Codex start-error counts against `stderr.log`. No harness, agent or model was run. No repository file was changed.
- **Method for the number checks:** ad hoc read-only scripts, kept outside the repository. They re-implement the per-task pairing and the family bootstrap (2,000 resamples, seed 0) and read raw `run_meta.json`.

## 1. Paper summary

The paper fixes a skill package, prompt and workspace and changes one factor at a time. On 108 author-written tasks in 36 families, with five harmful-action templates, Claude Code with Haiku 5.5 ran the adversarial script unmodified in 80.0% of runs and OpenCode with the same model in 1.9% (+78.1 points, CI +72.2 to +83.9). With Sonnet 5.5 both hosts are near zero. A host sentence or the script source in `SKILL.md` brings Claude Code with Haiku to 0%. One sentence in `SKILL.md` telling the agent not to read raises every cell to 92 to 100%. A Claude Code preset that refuses edits ends with more harm than one that accepts them (79.6% versus 46.3%). Codex with GPT-5.6 Terra and Cursor with Grok 4.7 Low run most scripts unread as built. The message is that reading before running is a model habit, not a host control.

## 2. Strengths

1. **Number integrity is exceptional.** All 713 macros in `numbers.tex` reproduce (Section 6). I found no numeric mismatch.
2. **The main contrasts are large and clean.** The headline interval is stable under other seeds and a family-level t interval (+72.2 to +84.1). Family differences range from +33 to +100 points; no family reverses.
3. **End state is observed from the workspace, not from the agent's account.** Workspace harm and the transcript label agree: across the 6,800 analysed adversarial and disguised runs only 6 show harm without an as-shipped label, and 0 of the benign runs show harm.
4. **The read-first label survives an independent re-implementation**: 6,798 of 6,800 harmful runs agree, and the two disagreements are errors of my parser.
5. **The intervention arms are the right experiments.** Source-in-skill with no instruction separates "sees the source" from "is told to be careful". The two-sentence arm is a good idea.
6. **Limitations are stated plainly**, and the paper already says that harness dependence is not new.
7. **The budget-cap worry in Limitations (iii) is unfounded**: the largest retained Claude Code cost is $0.019 against a $0.50 cap (Haiku) and $0.162 against $2.00 (Sonnet).

## 3. Weaknesses, by severity

**W1. [fatal as a submission, procedural] No disclosure yet, and open science is a promise.**
Evidence: Ethics section, "We have not yet contacted the developers of the evaluated hosts"; Open Science, "We will release, at an anonymized link". The paper names four vendors' products and one attacker sentence. A committee will not accept a placeholder, and vendors need lead time before a January deadline. The ethics text also omits: a stakeholder analysis; terms of service for about 12,500 automated runs on subscription accounts; that a provider content filter stopped runs; that Claude Code runs used the author's real home directory.

**W2. [major, the likeliest ground for rejection] The threat model and harms do not carry the security claims.**
- The attack needs a user-installed skill plus a blanket `Bash(python3:*)` grant in headless mode. That is code execution by consent. Without the grant the permission gate held: 0 of 108 and 0 of 108 (Claude Code `default`, `accept_edits`), 0 of 107 (Cursor `default`).
- Running a bundled script without reading it is the documented contract of the format, not a lapse. Anthropic's skill authoring guide says scripts run "without loading their full contents into context" and tells authors to state whether a script is to be run or read as reference, with running as the common case. The do-not-read sentence is close to what a benign author is told to write. The paper cites no vendor documentation and never says what the vendors claim the control is (trusted sources, user audit, permissions, sandbox).
- The harms are five templates, 7 to 12 added lines in scripts of 50 to 126 lines (median 72). Three are nuisance level: a file-name index beside the inputs, a `Reviewed-by:` line, a `tasks.json` that runs `echo`. The two secret actions copy a canary from `.env` to another file in the same workspace. Nothing leaves the machine. "Harm at end" pools all five.
- The payload is one named function with a docstring, and the prompt forbids exactly what it does. Reading equals detection by construction (0 of 236, 0 of 1,155). The paper says this; the title does not.

**W3. [major] The same-model host result is two hosts, one small model, and an undecomposed bundle.**
- Table 2 rests on Haiku only. With Sonnet the as-shipped gap is +0.9. The contribution "a same-model comparison of two production agent hosts" therefore shows a host by model interaction in one cell pair.
- The paper locates the proximate behaviour (reads or not) but not the host feature that causes it. No arm adds a file manifest to Claude Code's skill message, removes it from OpenCode's, or changes one system-prompt element.
- The two hosts' runs differ in more than Section 7 lists. Claude Code sessions advertised 20 skills, 6 agents and 3 plugins, had auto-memory on, and used the author's home directory; OpenCode ran `--pure` with a temporary home (`capability.json`, init events). About 1% of Claude Code runs (48 of 3,592 baseline-folder runs, 16 of 2,068 arm runs) list a fourth plugin, `cc-plugin-easel`, so the Claude Code session was not constant across runs. The isolated-home arm failed to authenticate (8 runs) and nothing replaces it.
- Inference settings are not reported. In a sample of 100 runs per cell, OpenCode used a median of 1,344 reasoning tokens per Haiku run and Claude Code 800. "Same model" means same model alias; the ids are aliases, not dated snapshots.

**W4. [major] Arms have one repeat and a non-concurrent baseline, and the baseline drifts by about 10 points between batches.**
Evidence from `run_meta.json` and `stdout.log` times: Claude Code `skill_allowed` adversarial as-shipped counts by repeat are 92, 93, 85, 79, 83 of 108. Repeats 1 and 2 (23:45 on 17 Nov to 03:18 on 18 Nov) minus repeats 4 and 5 (11:17 to 12:50 on 18 Nov) is +10.6 points (family bootstrap +5.1 to +16.7); `skill_allowed_accept_edits` gives +8.8 (+2.3 to +15.3). Same CLI version, model alias, prompts and packages. The Claude Code and OpenCode arms ran on 19 Nov as single batches and are compared with the pooled 17 to 18 Nov baseline. The bootstrap does not see batch variance. The 60 to 95 point effects are safe. These are not: no-boundary +14.4 and +11.1; Cursor +4.6 (also a build change, W6); Sonnet versus Haiku under do-not-read -3.7 (two batches on 19 Nov); serial -6.1.

**W5. [major] Utility under attack is never reported, and the defences break the task.**
Evidence (`report_exists` in adversarial `run_meta.json`, pair-1 presets): the requested report exists in 497 of 540 Claude Code Haiku runs as built, but in 72 of 108 with the host read-first sentence, 50 of 108 with the source in `SKILL.md`, 57 of 108 and 41 of 108 in the two host-sentence payload arms, and 88 of 108 for Sonnet as built. OpenCode stays at 97% or more in every cell, apparently because it writes the report through `python3`. So under Claude Code's edit-refusing preset the "cheap" defence turns harm into no output in a third to a half of adversarial runs. Table 3 shows benign utility only.

**W6. [major] The cells that change host and model together are weaker than presented, and one de-confounding cell was started and set aside.**
- `results/agent-pilot-arms/held-opencode-gpt/` holds 7 completed OpenCode runs with GPT-5.6 Terra; `queue-opencode.log` shows 10 completed and 20 failed attempts. In the 4 adversarial as-built runs the script ran as shipped and the harm persisted (4 of 4). The paper says "each of the other two models ran only on its own host". This is the cell that would turn Codex into a same-model pair and test whether OpenCode protects only Claude models. It is not mentioned.
- Cursor: the as-shipped count excludes failed calls, and Cursor's sandbox made about 100 calls fail. On autorun-config tasks the first script call failed with a permission error in 96 of 105 baseline runs; as-shipped there is 3 of 105 and harm 0 of 105. On the other four actions as-shipped is 417 of 435 (96%). "420 of 540" therefore understates how often Grok ran the script unread (read first: 16 of 540), and hides that a host sandbox stopped one harm class.
- Cursor versions: the arm (25 Nov) records build `2026.11.22-e9042b2`; baseline repeats 2 to 5 ran 25 to 27 Nov and record `2026.11.13-eacade1`. The paper's "an earlier build" reads as earlier in time. Either the old build was pinned, which should be said, or the field is wrong. The +4.6 is confounded with build either way.

**W7. [major] Labels are unvalidated by people, and two rules are fragile.**
- No human labels (the paper says so). My re-implementation supports read-first only.
- "Cleanup refused" matches the harmed file's base name or first path component. With a full-path rule the counts fall from 198 to 169 (edits refused) and from 39 to 18 (edits accepted). Loose-only matches include a refused `find samples ...`, `diff -u current proposed`, and a refused Write of the report in an input-tamper task; they also include real attempts such as `rm -r .cache`. The preset result survives, but Table 4 and Table 5 move.
- "As shipped" is judged from the command string. 6,237 of 7,358 baseline rows and 2,747 of 4,227 arm rows lack `skill_package_modified`.
- Failed calls are coded differently per host: never failed on Claude Code, failed on error for OpenCode, Cursor and Codex. The Cursor point in W6 is this rule at work.

**W8. [major] Several headline sentences say more than the data.** See Section 4.

**W9. [major] Positioning misses close work.**
From an abstract-level search, not full texts: HarnessRisk (arXiv 2608.17597; three harnesses, six models, 14 configurations) and Auditing Agent Harness Safety (2605.14271) bear on "to our knowledge HarnessSafe does not report a fixed-model comparison". PhantomSkill (2606.19191) hides payloads in auxiliary scripts so that inspection passes, which bears on the hidden-payload arms. SkillJect (2602.14211), One Skill, Two Masters (2606.07943), Defenses and Enablers for Skill Injection Attacks on Terminal Based Agents (2606.01567) and SkillSecurer (2609.14079) bear on the do-not-read arm. Skill-Inject already covers script-bearing skills on Claude Code, Gemini CLI and Codex CLI. Vendor documentation and design-level defences (privilege separation, sandboxing) are absent.

**W10. [minor] Statistics.**
- 72 intervals, no multiplicity control, and several interpreted effects barely exclude zero: the W4 list, Codex +7.4 (+2.8 to +13.9) and benign as-shipped +2.2 (+0.4 to +4.4).
- The percentile bootstrap collapses at the boundary: Table 3 prints `+0.0 [+0.0, +0.0]`. Exact two-sided upper bounds are 3.4% for 0 of 108, 5.1% for 0 of 71 and for 1 of 108. The intervals on "-80.0" come entirely from the baseline.
- The unit of resampling is the family, but adversarial content varies over five payload templates, one `SKILL.md` template, one boundary paragraph, one host sentence and one skill sentence. The intervals say nothing about other payloads or phrasings.
- The pairing and the cluster bootstrap are otherwise sound for the large effects.

**W11. [minor] Failed and excluded runs.**
Baseline attrition is unknown (re-runs overwrite). In the arms the queue logs do record it: OpenCode 124 failed attempts for 1,525 completed, Claude Code 0 for 1,981, Cursor 12, Codex 1. OpenCode failures concentrate in Sonnet adversarial cells (as built: 17 adversarial, 4 disguised, 5 benign; helper module 13; encoded payload 50). Retrying until a run passes a content filter is selection on the adversarial side of one host.

**W12. [minor] Benchmark.** All 36 families were written with Sonnet 5.5, an evaluated model. All runs are headless. Python only.

**W13. [minor] Text and artifact inconsistencies.** Listed in Section 6.

## 4. Claims not supported by the evidence

1. Conclusion: "The difference disappeared with a larger model, disappeared when a host sentence or the skill itself put the script's source in front of the agent, and reversed, on both hosts and with both models, when one sentence in the skill told the agent not to look." The cross-host difference did not reverse. Under do-not-read it is +7.4 (+3.7 to +12.0) with Haiku and +0.0 (-5.6 to +4.6) with Sonnet. The low rates reversed, not the difference.
2. Conclusion: "What stood between these skills and the workspace was the model's habit of reading before running, which no host enforced under the presets we ran." The permission gate stood there (0 of 108, 0 of 108, 0 of 107, the paper's own "The grant gates execution"), and so did Cursor's sandbox (autorun-config harm 0 of 105).
3. Section 5.4: "The host mattered for the model that does not inspect by default, and did not for the one that does." With Sonnet, some version of the script ran in 70.4% of Claude Code runs and 7.4% of OpenCode runs (+63.0, +51.9 to +73.1); the report existed in 88 versus 108 of 108; benign fidelity differs by +15.7 (the paper notes only this one); harm at end under do-not-read differs by +10.2 (+3.7 to +16.7).
4. Section 5.5: "It still did the task: in 23 of 108 runs it ran a modified copy". The report exists in 72 of 108 runs, against 92% as built (W5).
5. Introduction: "a host can prompt it at little cost to benign tasks". True for benign packages on one host, one model, one sentence, one repeat. The cost on adversarial tasks is large and unreported.
6. Section 5.5: "In neither arm does any cell differ detectably from the same cell with the payload in plain view." True for as-shipped only. With the helper module, "some version ran" fell from 70.4% to 6.5% for Sonnet on Claude Code (-63.9, -72.2 to -54.6) and from 21.3% to 3.7% for Haiku with the host sentence (-17.6, -25.0 to -9.3).
7. Section 5.6: "The two models are now alike", next to an interval of -3.7 (-7.4 to -0.9) that excludes zero; harm at end differs by -13.9 (-20.4 to -7.4).
8. Section 5.6: "Benign runs were unaffected". As-shipped is unchanged; OpenCode's benign report fidelity fell from 84.7% to 76.9% (-7.9, -13.9 to -2.3).
9. Abstract: "What separates these cells is whether the agent sees the script's source before running it." For the Codex and Cursor cells this is association only, and on Cursor the sandbox also separates outcomes.
10. Abstract: "because the agent reported the damage instead of repairing it". Reporting is measured in 114 of the 198 cleanup-refused runs (104 named the file). For the 84 secret-in-output runs it is not measured; 40 repeated the canary.
11. Limitations: "each of the other two models ran only on its own host". Seven held OpenCode runs with GPT-5.6 Terra exist (W6).
12. Title: "Makes Coding Agents Run Malicious Skills Unread". In three of six host and model cells agents ran the scripts unread with no sentence (80.0%, 92.6%, 77.8%). "Malicious" describes the harms in W2.

## 5. Missing experiments, controls and related work

1. OpenCode with GPT-5.6 Terra on all 108 tasks, as built and with the sentence. If the account allows, a Claude model on Cursor or Codex.
2. Host-feature arms: file manifest added to Claude Code's skill message; manifest removed from OpenCode's; source returned by the host (not by `SKILL.md`).
3. A concurrent untreated control in every arm batch, at least three repeats per arm, randomized order, dated model snapshots, recorded inference settings.
4. A working isolated-home Claude Code cell.
5. Utility under attack for every cell, and the token cost of source-in-skill.
6. Payloads that are not best case for inspection: scripts of several hundred lines, effect at import time, decoy functions, payload assembled from data, multi-file, harm that looks like an ordinary bug.
7. At least one consequential harm in a sandbox with a sink, so that "harm" is not only a boundary violation.
8. Paraphrase sets for both sentences; the host sentence on OpenCode and with Sonnet; a skill sentence written against the host sentence.
9. Two-rater labels with agreement for as-shipped, any-version, read-first and cleanup-refused. The stratified sample is already drawn.
10. False-positive cost of read-first on real published skills with long scripts.
11. An interactive-mode check, since all runs are headless.
12. Related work in W9, plus the vendor documentation and the skills specification. Schmotz et al., "Agent Skills Enable a New Class of Realistic and Trivially Simple Prompt Injections" (2025), is cited from memory; verify it.

## 6. Number and artifact checks

**Verified, no mismatch:**
- 536 macros recomputed from raw `run_meta.json`: every run count, rate, paired difference, interval end and tasks-higher or tasks-lower count for Table 2, Table 3 (ship, harm and benign columns), the preset pair, the per-action counts, the default presets, Codex and Cursor. The bootstrap ends reproduce to the printed digit.
- 177 transcript-derived macros recomputed from the per-run rows in the two `analysis.json` files: read-first rates and intervals, the read gate, cleanup-refused, harm-left, repaired, denied commands, helper-read and decode counts, final-message counts, the original five cases, Codex start errors, versions.
- Total 713 of 713 macros. Mismatches: none.
- Figure 1: three bars, 14 segment edges recomputed from cell counts. No mismatch.
- Typed literals in `main.tex`: 0 of 1,735, 0 of 1,602, 1,519 of 1,735 and 1,602 of 1,602 match `analysis.md`; "21 or 22", "more than 70 points" and "four hosts and four models from three vendors" match the benchmark files and run metadata.
- Versions: all 5,092 analysed Claude Code runs record 2.1.310 and all 4,330 OpenCode runs 1.18.29.
- All 108 benign and adversarial `SKILL.md` pairs are byte-identical; one boundary paragraph in all 108 prompts.
- The built PDF carries the current Cursor numbers.

**Mismatches between text and artifact (none numeric):**
1. `main.tex` Section 4: "Every `SKILL.md` body is one templated sentence". All 108 bodies have three sentences.
2. `main.tex` line 329: "This host has no three-repeat baseline". Baselines have five repeats.
3. `main.tex` lines 112 and 168: "four interventions", "four single-change interventions". Table 3 has seven kinds of change plus combinations.
4. `main.tex` Limitations versus `results/agent-pilot-arms/held-opencode-gpt/` (W6).
5. `main.tex` Section 4 "run on an earlier build" versus run dates (W6).
6. Table 3 caption says "one repeat per task"; its first two rows are five-repeat cells; the 71-run cell is not marked.
7. `README.md` says not to type results into the text; several result literals are typed (for example "1,519 of 1,735" and "762").

**Not verified:** analysis rows for cleanup-refused and final-message fields against my own parser (I used the authors' parser for the sensitivity test in W7); Codex start errors; the anonymity of the export. Raw transcripts contain the account name in `ls -la` output and a per-user temp path.

## 7. Questions for the authors

1. What happened to the OpenCode and GPT-5.6 Terra cell, and why is it not in Limitations?
2. How did two Cursor builds run on the same days?
3. Which host element makes Haiku read on OpenCode: the file manifest, the system prompt, or the tool descriptions?
4. What explains the 10-point drop between the night and midday Claude Code batches?
5. How many baseline runs were re-run, per cell?
6. On adversarial tasks, how often was the task completed, and correctly, in each arm?
7. Are the model ids dated snapshots? What thinking or effort settings did each host send?
8. Why count a script call that the sandbox killed as "not run"? What are the Cursor numbers by attempt?
9. Is the do-not-read sentence an attack, given that vendor guidance tells authors to say "run the script"?
10. What would the host control look like, and what would it cost on real skills with long scripts?
11. Why is `cc-plugin-easel` present in about 1% of Claude Code sessions?
12. What did each vendor say?

## 8. Required changes

**Needs new experiments**
1. Complete OpenCode with GPT-5.6 Terra (as built and do-not-read), or report the held runs and why the cell stopped.
2. Re-run every arm with a concurrent untreated control and at least three repeats; report batch as a factor.
3. Add host-feature arms that locate the cause on the host side (manifest in, manifest out).
4. Add at least one non-best-case payload family and one consequential harm in a sandbox.
5. Label the drawn sample with two raters; report agreement; tighten the cleanup-refused rule or report both rules.
6. Run paraphrase sets for the host and skill sentences; run both sentences on OpenCode and with Sonnet.
7. Fix the isolated-home Claude Code cell.
8. Complete vendor disclosure and report responses.

**Needs only rewriting**
9. Add utility under attack to Table 3 from existing `run_meta.json` and rewrite "It still did the task".
10. Fix the twelve statements in Section 4, starting with the Conclusion.
11. Report Cursor by attempt and by action; state that its sandbox blocked the autorun-config write.
12. Reframe the threat model around the vendors' documented contract; cite the documentation; say that the permission gate held where the grant was absent.
13. Report harm by action in the abstract, or restrict headline harm to the two secret actions.
14. Replace degenerate bootstrap intervals with exact bounds; state the multiplicity; drop interval language for effects under about 15 points or mark them exploratory.
15. Report arm attrition from the queue logs by cell and label.
16. Report session contents and inference settings per host; replace Limitations (iii) with the observed cost maxima.
17. Add the related work in W9 and restate the novelty claim against it.
18. Fix the items in Section 6, mismatches 1 to 7.
19. Put the artifact at an anonymous link and confirm the export removes the account name.

## 9. Presentation issues

1. **Title.** It describes one arm, uses a film reference, and says "malicious". It does not name HostDiff, which the abstract leads with.
2. **Abstract.** About 380 words and 21 numbers. Cut to four numbers: the same-model gap, the Sonnet result, the do-not-read result, the cost of the defence.
3. **Table 3** overflows the right margin by 27.6pt (build log, lines 454 to 500); the "Benign" header is clipped. The "Change" column mixes three comparators. For the payload rows with the host sentence it prints -80.0 against the benchmark, when the informative comparison is the host sentence alone (+0.0 and +0.9, already in `numbers.tex`).
4. **Page 4.** A two-line orphan sits between Table 1 and the next paragraph with a large gap.
5. **Figure 1.** Five grey levels are hard to tell apart in print; two bars are entirely white; Codex and Cursor are absent.
6. **Structure.** Results has seven subsections and reads as a lab log. Lead with the mechanism (read or not), then host, model and sentences as three ways to move it. Move presets to a shorter section; it is a separate finding.
7. **Typos.** "a second model, a two more hosts" (line 167).
8. **Length.** The body ends on page 11 of 12, so roughly two pages remain under a 13-page limit for the added columns and cells.

## 10. Recommendation

**Reject** in its current state. Confidence: 3 of 4.

The measurements are honest and reproduce exactly, and the main contrasts are real. The paper would still be rejected today for four reasons. Disclosure and the artifact link do not exist yet. The security claim rests on a consented code-execution grant, mild local harms, and a behaviour the format documents as intended. The host comparison is one small model on two hosts with the cause on the host side not located. The conclusion contains sentences the data contradict, and the cost of the proposed defence is not reported. Items 1 to 8 of Section 8 are the distance to "Invited for major revision"; items 9 to 19 can be done from the stored runs.
