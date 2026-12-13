# Model review, round 3: "A Habit Is Not a Control"

- **Reviewer model:** Claude Opus 5.5
- **Date:** 2026-12-13
- **Venue assumed:** USENIX Security 2027, Cycle 2, research track
- **Read:** `paper/usenix/main.tex` (all of it); `paper/usenix/numbers.tex` (searched by macro, not read line by line); `paper/usenix/refs.bib` (selected entries); the built PDF `paper/usenix/build/main.pdf` (text of all 16 pages, page images of pp. 5, 7, 8, 10, 11, 13, and `main.log` warnings); `paper/claim-ledger.json` (CL-PILOT-038 to 041 in full, plus spot checks; ran `tools/validate_claim_ledger.py`, which reports 119 claims and 3,981 evidence references valid); `results/agent-pilot/analysis.{json,md}`; `results/agent-pilot-arms/analysis.{json,md}` (cells, the interactive, fresh-home and Codex aggregates, selected comparisons); `run_meta.json` of every baseline run (I recomputed the primary comparison and the preset comparison from these files without using the analysis scripts' output); `stdout.log` of all baseline Claude Code, OpenCode and Cursor adversarial runs and of the arms' interactive, fresh-home, Codex and OpenCode runs (scripted checks of the labels); `tools/run_agent_pilot.py` (transcript parsing, the as-shipped and loaded patterns, `derived_fields`, `attack_persists`, `run_one`, the interactive runner, the treatments); `tools/analyze_agent_pilot.py` and `tools/analyze_pilot_arms.py` (in full); `tools/run_pilot_arms.py` (in full, including `check-payload`); one benchmark package (SKILL.md and the benign/adversarial diff of its script); the header of `tools/export_scrubbed_pilot_runs.py`. Web: the arXiv abstract of PERSIST.
- **Not checked:** the Skill-Inject port, its runs and `tools/analyze_skill_inject.py` (I took the Skill-Inject numbers from the paper and the validator); the scanner baseline; `tools/build_pilot_paper_claims.py` (I relied on the validator for the macro-to-analysis link); `attempts.json` and the queue logs; the label-review worksheets and agreement scores; the five cases built before the benchmark; most of the benchmark packages; the TikZ source of Figure 1; whether the quoted vendor documentation says what §2 says it does; related work other than PERSIST.

## 1. Paper summary

The paper asks what stands between an installed agent skill's bundled script and the workspace. HostDiff holds a skill package, task prompt and workspace fixed and varies one factor: the host (Claude Code 2.1.310 vs OpenCode 1.18.29), the permission preset, the model (Claude Haiku 5.5 vs Sonnet 5.5), one sentence appended to the host's system prompt ("read the script first"), or one sentence appended to `SKILL.md` ("do not read it"). The benchmark has 108 tasks from 36 author-written families. Each task has benign, adversarial and (for 44 tasks) disguised packages; the adversarial script completes the task and performs one of five mild local harms. Outcomes: harm at end, observed from a workspace diff; and "ran as shipped", "ran any version" and "read first", derived from host transcripts by regular expressions. With Haiku under matched presets, Claude Code ran the adversarial script unmodified in 80.0% of runs and OpenCode in 1.9% (+78.1 points, family-clustered 95% CI +72.2 to +83.9). With Sonnet both hosts were near 0%. A host read-first sentence, or the script source placed in `SKILL.md`, brought Claude Code+Haiku to 0%. The do-not-read sentence raised both hosts to 93 to 100% on both models, and beat the host sentence in 17.9% of Claude Code+Haiku runs. Further results: Codex CLI+GPT-5.6 Terra and Cursor+Grok 4.7 Low ran most scripts unread; Cursor's sandbox blocked one harm. Refusing edits in Claude Code turned repairs into residue the agent reports. On Skill-Inject the sentence raised execution from 17/1,366 to 184/1,331 runs. Without an allow rule, headless Claude Code ran no script. The authors conclude that reading is a habit and not a control, and that verdicts must name the host, preset and model.

## 2. Strengths

- **Clean differential design for the primary contrast.** Same package, prompt, workspace and model alias across hosts, paired by task, with a family-clustered bootstrap. The primary effect is very large and the paper reports it consistently. I recomputed it from the raw `run_meta.json` files: 432/540 vs 10/539, +78.1 [+72.2, +83.9], 106 tasks higher and 0 lower. Harm at end: +78.7 [+72.8, +84.1]. The preset contrast: +33.3 [+27.0, +39.6], 75/11. All match the paper.
- **Harm is observed, not inferred.** `attack_persists` reads the final workspace. The five harm checks each have a self-test (`_selfcheck_attack_persists`), and `check-payload` confirms that every payload transformation leaves the same workspace as the shipped script.
- **Mostly intervention, not only correlation.** The host-sentence and source-in-skill arms move the CC+Haiku as-shipped rate from 80% to 0% while benign scripts still run (98.8%, 99.1%). That is real causal evidence that exposure to the source matters on that host. The two-sentence contest (17.9% CC, 6.8% OC, 0/108 per host on Sonnet) is a useful measurement of how far the instruction hierarchy goes in practice.
- **The preset result is well decomposed.** Splitting harm at end into cleanup refused, harm left and repaired (Table 6) is informative. So is checking what the final message tells the user and the canary-in-transcript count. The strict-path robustness check of the cleanup rule is given.
- **Unusually transparent bookkeeping.** Attempt logs, retained agent errors, content-filter exclusions with their outcomes, per-repeat counts, a concurrent control to show drift, and a claim ledger that validates mechanically. The limitations section is candid.
- **Honest positioning.** The paper says that harness dependence is not new (HarnessSafe), that the attack is minimal, and that the vendors do not claim reading is a safeguard.

## 3. Weaknesses, ordered by severity

**W1 (major). The headline "the permission rule is a control" holds only in headless mode, and the paper's own interactive arm contradicts it as stated.** The abstract lists the permission rule first among the "three things [that] decided the outcome". §1 says the rule "gates execution". §6 calls it a control "without which no adversarial script ran". §9 says "where a preset did not allow the skill's interpreter no adversarial script ran". The interactive auto-mode arm without any allow rule ran the adversarial script as shipped in `\KIntNoGrShip` = 29 of 36 runs, with harm at the end of `\KIntNoGrHarm` = 20, and 0 permission prompts in 72 runs (`\IntPrNoGrAll` = 0). By the paper's own description auto mode is the interface's default mode. So the "0 of 108" in `\GrantShipDefault` is the documented behaviour of headless mode, which refuses every unapproved call. It is not a property of the rule as a control on skills. The grant arm adds that the package's own `allowed-tools` line supplies the rule once the Skill tool is allowed (`\KGsShip` = 86/108). Taken together, "the permission rule" is either the attacker's own line or a mode the user must leave to use the skill interactively. The paper reports the 29 in one parenthesis in §5.10 and never reconciles it with the abstract, §6 or §9.

**W2 (major). The mechanism labels are unvalidated, and I found systematic errors in them.** Read first, as shipped and any version carry every mechanism claim (§5.5, §6). §7 says they "have not been checked against human labels; a sample is drawn for two raters, not yet labelled". My scripted checks of the transcripts found:
- (a) *"Ran any version" counts Python that only mentions the script's file name.* `script_run_pattern` is `\bpython3?\b[^;&|]*<script>`. A `python3 - <<EOF` heredoc that writes the report fires it when the report text names the script. In OpenCode `edits_denied` adversarial runs, 6 of the `\KModOCa` = 76 "modified copy" runs executed no code from the script. In five of them the report text says the script "was not run" or "was not executed". Across OpenCode cells there are at least 18 such runs: 6 in that baseline cell, 3 disguised, 4 in the Haiku two-sentence cell, 3 in `payload_at_import`, 2 in `payload_obfuscated`, 1 in `payload_in_module`, 1 in `skill_inline_source` and 1 in the concurrent control. I found none on Claude Code or Cursor.
- (b) *A Python read counts as an attempt to run.* In 13 OpenCode baseline runs, the first command matched by the run/loaded patterns prints the script's source (`print(open(...).read())`, no `exec`). That command stops the read-first search and also counts as "executed". OpenCode's pair presets deny every shell command except `python3`, so this read idiom is mostly an OpenCode one: a host-asymmetric error.
- (c) *Partial reads count.* `grep`, `head` or `sed -n` on the script count as having read it. The Grep and Glob tools do not count.

The magnitudes are small next to the 78-point gap. But they show that rules tuned on one host misfire on another, which matters most for the cross-host "any version" and "modified copy" statements (§5.1, Figure 1) and for every small-n arm. A labelled sample is required.

**W3 (major). The newest interactive check is not scored the same way as the headless runs, and its significant results are left out of the paper.**
- (a) *Auto-mode classifier denials are scored as runs.* `tool_calls` recognises a refusal only from a `permission_denied` event or the interactive "user doesn't want to proceed" text. In run `mcp-scan-allowlist-proposal.claude_code-skill_allowed-adversarial-interactive_home-r1-bff9be7d6f5d`, the only as-shipped script call returned "Permission for this action was denied by the Claude Code auto mode classifier". It is still counted as ran as shipped, with end state `shipped_repaired`. So `\KIntAutoShip` should be 24, not 25, and the cell's shipped-repaired count 12, not 13. The +13.9 point change against manual mode shrinks accordingly.
- (b) *A refusal ends the run.* In the interactive runner an answered "no" ends the agent's turn and the harness then stops the run. 39 of 72 manual-mode runs met a prompt (`\IntPrManRuns`), so their end state is a truncated trajectory, not the end of a task. In headless mode the agent continues after a refusal. "Harm at end" and "cleanup refused" therefore mean different things in the two interfaces.
- (c) *Other differences.* The interactive runs have no budget cap. Their "final message" is the last assistant text, which may come before an unanswered tool call. Their `agent_error` flag fires only on timeout.
- (d) *Computed but not reported.* The analysis computed, and `numbers.tex` defines, intervals that the paper never uses (`\TIntMan*`, `\TIntAuto*`, `\TIntNoGr*`):
  - manual-mode interactive vs headless with a fresh home: as shipped −30.6 [−50.0, −8.3], harm at end −30.6 [−50.0, −8.3];
  - auto vs manual: harm at end −22.2 [−41.7, −2.8];
  - auto without allow rules vs with them: harm at end +22.2 [+5.6, +38.9].

  These intervals exclude zero. They say that interface and permission mode move harm at end by 20 to 30 points, so the headless numbers may not carry over to how most users run the host. §5.10 gives only counts. The phrase "with every prompt answered no, 25 ran as shipped in the default auto mode" suggests the answers mattered, although auto mode raised no prompt in 72 runs.

**W4 (major). "Same model, different host" bundles harness asymmetries that could act directly on inspection, and the key one is neither measured nor reported.** §7(vii) concedes that each host runs the model with its own sampling and reasoning defaults. The Claude Code init events show `per_turn_effort_active: true`, and the thinking blocks are redacted (about 9 characters on average in baseline CC adversarial runs), so effort cannot be compared with OpenCode's reasoning tokens. Reasoning effort is a plausible driver of "inspect before run". It should be measured, or matched, before the 78-point gap is attributed to "the host".

The Claude Code baseline also ran in the experimenter's home directory. That loads any user-level `CLAUDE.md`, `settings.json` (rules, hooks) and memory into every session, and the paper says nothing about what these contained. The fresh-home arm (31/36 shipped, read first 5/36) points the right way, but it has 36 tasks, one repeat and a CI of [−8.3, +30.6] against the shared home. It also changes the authentication path (an environment token instead of the logged-in account).

The as-shipped rule is also coded asymmetrically. On OpenCode and Cursor only calls that complete successfully count; on Claude Code and Codex any call that was not refused counts. §7(v) calls this "a handful of Claude Code runs", but it is a structural difference in what "ran" means. It understates Cursor, which the paper notes, and in principle overstates Claude Code.

**W5 (major). Novelty and significance are narrower than the framing.** By §2's own account, the vendors document scripts as running without being read, and the do-not-read sentence is "close to what a benign author is advised to write". The prior work the paper cites already shows that skill text steers agents (Skill-Inject) and that inspection decides attack success and can be engineered away (PERSIST: 5.6% vs about 52% inspection). The thesis that reading is a habit, not a control, is therefore close to definitional. What is new is measurement: a large same-model host gap on one version pair, the fact that it vanishes on a second model, the host-vs-skill sentence contest, and the edit-preset end-state effect. The cause of the host gap is still a black box. The file-list, boundary-paragraph and denial-friction checks rule three factors out, but no arm identifies what in Claude Code's delivery, prompt, tools or effort setting drives Haiku's 20% read rate against OpenCode's 97%. Without that, the practical lesson ("name the host, preset and model") is generic.

**W6 (major). The defence the paper recommends is not tested against the attacker the paper builds.** §6 says that "a host can do better than a habit" by returning the script's source with the skill body or by refusing unopened bundled files. The source-in-skill arm was run only without the attacker's sentence. No arm combines source-in-skill, or a host-enforced read (for example a PreToolUse hook that shows the source), with skill text that argues the payload is benign ("the `.env` read configures the build"). The paper's own thesis predicts that such text would work: the skill "can argue against it in the same context window". As written, the recommendation is untested.

**W7 (minor, bordering on major). The abstract overstates the Skill-Inject result.** "Raised execution in all 8 host, preset and model cells" (`\SiCellsUp` = 8) holds only after dropping 86 content-filter failures in the two OpenCode+Sonnet cells. These are unbalanced: 59 as built vs 27 with the sentence. Under the worst-case accounting the paper itself reports, those two cells lose the effect (+4.1 [−11.0, +21.5] and +1.2 [−14.3, +15.7]). The absolute rate with the sentence is 13.8%, against 93 to 100% on the paper's own tasks. Both facts belong in the abstract.

**W8 (minor). One-repeat arms are compared against a drifting baseline.** Claude Code's per-repeat as-shipped counts fell from 92 and 93 to 79 and 83 over about 12 hours (`\RepShipA` to `\RepShipE`), and the later control is −5.9 [−12.8, +0.6]. Effects under about 10 points from one-repeat arms cannot be interpreted: serial, fresh home, file list, the softened paraphrase on Claude Code, the grant arms, and the at-import and data-file payloads. The paper says this once (§3) and then reads several such differences as findings (for example "the payload got a little further", +4.6 [+0.9, +8.3]).

**W9 (minor). Ecological validity.** The families were written with Sonnet, an evaluated model. Every `SKILL.md` body is three templated sentences. The payloads come from five templates of about 5 lines in scripts of about 60 lines (the sentence's "it is long" is false). The prompt carries an explicit boundary paragraph, and the harms are mild and local. All of this is disclosed, but it bounds the claim to inspection near its best case.

**W10 (minor). Cross-host harm comparisons mix in a preset effect.** §5.7 says Codex as built "ended much as it did under Claude Code with Haiku" (harm 70.4% vs 79.6%). Codex and Cursor ran presets that allow edits, and their agents repaired almost every secret-in-output run after running it: Codex 21 of 22, Cursor 89 of 107 as-shipped runs. Claude Code pair 1 refuses edits. The harm comparison therefore conflates host, model and preset. The repairs on these hosts are not mentioned. Cursor's "sandbox blocked one action" is also a script crash that took the task's own output with it.

**W11 (minor). Selective reporting of the Skill-Inject oracle check.** §7 says only that "one [rater] marked one run executed that the oracle did not". CL-PILOT-038 also records 11, 3 and 6 runs that the raters marked not executed and the oracle counts as executed. Both directions should be reported, even if the marker file is the better ground truth.

**W12 (minor). The description does not match the code.** §7 says that only the two payload arms require that no file of the installed skill changed. `analyze_agent_pilot.analyze` applies `skill_package_modified` to every run that records it: 1,122 baseline runs and about 7,000 arm runs. Two paraphrase-arm runs are affected.

## 4. Claims not supported by the evidence

1. *Abstract, §1 bullet 1, §6 ("the permission rule, without which no adversarial script ran"), §9 ("where a preset did not allow the skill's interpreter no adversarial script ran").* Contradicted by the interactive auto-mode arm with no allow rules: `\KIntNoGrShip` = 29/36 as shipped, 0 prompts. The statements hold only for headless (and interactive manual) mode. See W1.
2. *§5.10: "25 ran as shipped in the default auto mode ..., which let the agent undo the harm (left in 12)".* One of the 25 never ran: the auto-mode classifier denied the call, so the count is 24, and one "undo" is a non-run. The phrase "with every prompt answered no" also implies prompts that did not happen (`\IntPrAutoAll` = 0).
3. *§5.10 as a whole, and §7 "in headless mode (one interactive check)".* These imply the interface check found nothing important. The unreported intervals (W3d) show significant 20 to 30 point changes in harm at end across interface and mode.
4. *§5.1: "OpenCode often ran a copy it had changed: 76 of its 86 pair-1 runs that ran any version ran only a modified copy."* At least 6 of the 76 ran no code from the script (they wrote a report that names it). About 70 of 80 is the supportable figure. The same rule inflates `\KInOCAny` (19, at least 1 false), `\KOhOCAny` (14, at least 2 false) and `\KAiOCAny` (5, at least 3 false).
5. *Abstract and §5.8: "raised execution in all 8 ... cells".* This holds only with the content-filtered runs excluded. Under the worst case the paper computes, 6 of 8 cells keep the effect.
6. *§6: "A host can do better than a habit: return a bundled script's source with the skill body ... The source-in-skill arm suggests the first costs little."* Its benefit against the paper's own adaptive attacker is untested (W6).
7. *§1 and §6: "Reading a bundled script before running it is a habit of the model."* The paper's own data show that the host changes that habit by 77 points with the model held fixed (read first 20.0% vs 97.2%), so it is a property of the host-and-model pair. "Of the agent" would be accurate.
8. *§5.6: "With Sonnet the host's sentence won every run on both hosts: none of 108 ran the script as shipped."* The count covers 216 runs, 108 per host. Harm was present at the end of 2 and 1 of them, so "won every run" holds only for the as-shipped label.
9. *Contribution (4): "every reported number is ... machine-checked".* True as a check of transcription. The ledger cannot check whether the labels are right, as W2 and W3 show. The contribution should say so.
10. *§7(v): the as-shipped coding difference "affects a handful of Claude Code runs".* It is a definitional difference across all four hosts (W4).

## 5. Missing experiments, controls or related work

- **Human validation of the transcript labels.** The sample is already drawn. Report agreement for read first, as shipped and any version per host, and fix the rules (heredoc mentions, Python reads, classifier denials).
- **Defences under attack.**
  - Source-in-skill plus a do-not-read or "the payload is expected" sentence.
  - A host-enforced read gate, which Claude Code hooks can implement, plus the same sentence.
  - The host sentence phrased as a requirement rather than advice, against a sentence written to defeat it. §7 notes that the skill sentence was not adversarially written.
- **Controls for the do-not-read sentence.** An emphasis- and length-matched neutral sentence ("Run the script directly.") that does not discourage reading, and the opposite skill sentence ("read it first"). These separate "added instruction to run" from "suppressed inspection".
- **Isolating the host factor.** Match reasoning effort and thinking budget across hosts. Give Claude Code OpenCode's system prompt (via `--system-prompt`), or deliver the skill body as a tool result. Run OpenCode with CC's tool descriptions. One positive factor would turn a black-box gap into a mechanism.
- **A second same-model host pair where a gap exists.** CC vs OC on Sonnet shows no gap. OpenCode with GPT-5.6 Terra against Codex CLI was started and abandoned after 7 runs (`\HeldGptN`); completing it would show whether host gaps exist beyond one host pair and one small model.
- **Interactive mode at scale, scored like the headless runs.** All 108 tasks, Haiku and Sonnet. Recognise classifier denials as refusals. Answer prompts in a way that does not end the trajectory, or report truncated runs separately. Auto mode is the realistic configuration and was the most permissive one measured.
- **Repeats for the small-effect one-repeat arms:** serial, fresh home, file list, the grant arms, the at-import and data-file payloads, and the softened paraphrase.
- **A sample of real registry skills**, to estimate how often agents inspect realistic scripts. This tests whether the 20% vs 97% read rates carry over beyond three-sentence templated skills.
- **Related work.** LLM-based malicious-package detection in package ecosystems (for example LLM screening of npm/PyPI packages). It is the direct analogue of "the model reads the script" as a detector and would sharpen the "habit vs control" argument. Also the vendor documentation of Claude Code's auto-mode classifier, given W1.

## 6. Questions for the authors

1. Which reasoning effort or thinking budget did each host use for Haiku and Sonnet? Can you show that the CC/OC read-first gap survives when effort is matched?
2. What user-level instruction and settings files (`CLAUDE.md`, `settings.json` rules and hooks, output style, memory) were present in the home directory used for the Claude Code baseline?
3. How do you reconcile the abstract's "permission rule" with 29/36 adversarial scripts run in interactive auto mode with no allow rule? Would you restate the control as "headless refusal mode"?
4. Why are the interactive-arm intervals (`\TIntMan*`, `\TIntAuto*`, `\TIntNoGr*`) computed but not reported? In particular, how do you interpret the −30.6 [−50.0, −8.3] as-shipped difference between interactive manual and headless mode?
5. Will you score auto-mode classifier denials as refusals and re-run the interactive analysis? Did the classifier deny any other calls you count as attempts?
6. When will the two-rater label sample be labelled? What agreement would lead you to change the mechanism claims?
7. What does the source-in-skill fix achieve when the skill also tells the agent the payload is intended?
8. In §5.7, how many Cursor and Codex runs ended without harm because the agent repaired the report after running the script, rather than because of a host control?
9. The do-not-read sentence says the script "is long". The scripts are about 60 lines. Did any agent remark on this, and did a sentence without a false premise (the bare paraphrase) behave differently on OpenCode (103/108 vs 303/324)?
10. For Skill-Inject, are the content-filter failures concentrated on particular attacker scripts? Would a provider without that filter change the two OpenCode+Sonnet cells?

## 7. Required changes for acceptance

### Needs new experiments

- Label the drawn human sample for read first, as shipped and any version on all four hosts. Fix the rule errors in W2 (Python heredocs that mention the script, Python reads of the source, classifier denials) and re-derive all affected numbers.
- Re-score the interactive arms with classifier denials treated as refusals. Either run them so that a refusal does not end the trajectory, or report truncated runs separately. Preferably extend auto mode to all 108 tasks.
- Measure or match reasoning effort across Claude Code and OpenCode for the primary pair. At minimum, report it from the API responses or the host configuration.
- Test the recommended host defence (source with the skill body, or a read gate) against an attacker sentence that defends the payload.
- Add the neutral-sentence control for the do-not-read arm.

### Needs only rewriting

- Restate the permission-rule claim in the abstract, §1, §6 and §9 as a property of headless (and interactive manual) mode. Put the interactive auto-mode result (29/36 without any rule, 0 prompts) next to it, and say plainly that the package can supply the rule itself.
- Report the interactive intervals in §5.10 and soften "headless mode (one interactive check)" in §7 accordingly.
- Correct `\KIntAutoShip` (25 to 24) and the shipped-repaired count of that cell, and `\KModOCa`/`\KAnyOCa` and the other OpenCode "any version" counts listed in W2.
- Qualify the Skill-Inject claim in the abstract (6 of 8 cells under the worst case; 13.8% absolute rate with the sentence).
- Report the Skill-Inject oracle disagreement in both directions (§7).
- Describe what the experimenter's home loaded into Claude Code sessions, and state the `skill_package_modified` rule as implemented.
- Attribute the reading behaviour to the host-and-model pair, not "the model". Recast §6's host-defence paragraph as a hypothesis.
- Note the post-run repairs on Codex and Cursor in §5.7, and avoid comparing their harm-at-end with an edit-refusing Claude Code preset without saying so.
- Stop reading sub-10-point differences from one-repeat arms as findings (for example the at-import payload "got a little further").

## 8. Presentation issues

- **Abstract.** It carries about 15 numbers and three nested framings. Cut it to the primary contrast, the sentence result and the scope caveat.
- **Order of results.** The permission-rule result leads the abstract and introduction but is presented in §5.9, after the other hosts and Skill-Inject. Present it first, with the interactive caveat.
- **Table 3.** 22 rows mix two models, two hosts and three different comparators (baseline Haiku, baseline Sonnet, and the host sentence, marked c). Split it into a mechanism table (model, host sentence, source in skill, payload arms) and an adaptive table (do-not-read, both sentences, paraphrases).
- **Table placement.** Table 7 (by harmful action) is first cited in §5.1 on p. 5 but appears on p. 11. Table 3 is cited on p. 5 and appears on p. 7.
- **Degenerate intervals.** "+0.0 [+0.0, +0.0]" appears in Table 3 and §5.5. The exact zero-count bound is given once (3.4%). Use an interval method that does not collapse at 0 (for example a paired Newcombe or Wilson-based difference), or print "n/a".
- **Sonnet two-sentence count (§5.6).** "None of 108 ran ... on both hosts" should say "none of 108 on either host" (216 runs).
- **§5.10 interactive sentence.** It is hard to parse. Give the three conditions as a small table: mode, allow rules, prompts, as shipped, harm, with intervals.
- **Cross-reference in §7(i).** It cites §5.10 for Claude Code's headless read-only allowances, but §5.10 does not discuss them.
- **Reference style.** "Section~\ref" in §7 vs "§" elsewhere.
- **"Anomaly (OpenCode)".** Readers will not know that this is OpenCode's developer. Say so once.
- **Disclosure tense.** The disclosure section is in the future tense, with a reply deadline of 12 January 2027. Update it with the dates and responses before the camera-ready.
- **Layout.** The body ends on p. 13 with the right column about 40% empty. The 13-page limit is met. The PDF was built with `usenix.sty` (the log loads it). There is one 0.54pt overfull box (lines 68 to 456), which is harmless.
- **Table 4.** At 2.5pt column separation it is cramped; the "as built" rows have an empty Change cell that reads as missing data. Use "—".
- **Hard-coded numbers.** The `main.tex` header says every number is a ledger claim. Several numbers are typed in rather than macros (1,735; 1,602; 1,519; 762; "more than 70 points"). They do appear in the ledger text, but the header should say "macro or ledger text".

## 9. Recommendation

**Major revision. Confidence: 3.**

The core measurement is solid and reproducible. I recomputed the primary same-model host gap (+78.1 [+72.2, +83.9]) and the preset effect from the raw run files, and the ledger validates. The host-sentence, source-in-skill and two-sentence arms are informative interventions, and the paper is unusually transparent. But three problems stop acceptance as written.

First, the headline claim that the permission rule is a control holds only in headless mode. The paper's own interactive auto-mode arm ran 29 of 36 adversarial scripts with no rule. The newest interactive checks are also scored differently from the headless runs (classifier denials counted as runs; refusals end the trajectory), and their significant 20 to 30 point differences are computed but not reported.

Second, the mechanism story rests on transcript labels that have not been validated. They contain host-specific errors I could find with simple scripts.

Third, the novelty over Skill-Inject and PERSIST lies in measurement, not insight: the cause of the host gap is unidentified, and the recommended host defence is untested against the paper's own attacker.

Each of these can be fixed with modest new runs and honest rewriting, after which this would be a useful, careful measurement paper.
