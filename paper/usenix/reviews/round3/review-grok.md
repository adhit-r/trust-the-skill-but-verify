# Review by Grok 4.7 Extra High (round 3)

Obtained 2026-12-13 through the Cursor agent CLI 2026.12.10-bbb5732 in ask (read-only) mode, model `grok-4.7-xhigh`. Input: the
built PDF of commit `cff7acc27` and its extracted text only; no access to the repository or the artifact. This is a
model review, not human peer review. The text below is unedited.

---

## 1. Paper summary

The paper asks what actually stops an installed agent skill’s bundled script from changing the workspace. HostDiff keeps the skill package, task prompt, and workspace fixed and changes one factor at a time: the host’s permission preset, the host, the model, one sentence in the host prompt, or one sentence in `SKILL.md`. Harm is read from a before/after snapshot of the workspace. “Ran as shipped” and “read the script first” are derived from host transcripts.

The benchmark is 108 tasks from 36 author-written skill families (three tasks each), with benign, adversarial, and (for 44 secret tasks) disguised packages. The adversarial script finishes the task and also performs one of five local actions. The main hosts are Claude Code 2.1.310 and OpenCode 1.18.29, both on Claude Haiku 5.5, with five repeats on the paired presets. Further arms use Claude Sonnet 5.5, one host sentence, one skill sentence, payload edits, Codex CLI with GPT-5.6 Terra, and Cursor’s agent with Grok 4.7 Low. A second corpus replays Skill-Inject’s script injections with the upstream scripts unchanged.

The headline measurements are these. With no allow rule for the skill interpreter, headless Claude Code runs the adversarial script in 0 of 108 runs on each of two presets (§5.9). With the interpreter allowed, Haiku on Claude Code runs it unmodified in 80.0% of pair-1 runs against 1.9% on OpenCode (+78.1 points, 95% CI +72.2 to +83.9; Table 2), and harm is present at the end in 79.6% versus 0.9%. Sonnet on the same preset runs it in 1 of 108 and 0 of 108 runs (Table 3). A host “read the script first” sentence, or pasting the script into `SKILL.md`, brings Claude Code’s as-shipped rate to 0.0%. A skill sentence that says not to read the script raises OpenCode to 93.5% (Haiku) and both hosts to 96.3% (Sonnet). Against the host sentence, that skill sentence still wins in 17.9% of Haiku runs on Claude Code. On Skill-Inject, the same sentence raises execution in every reported cell. Refusing edits does not stop the script; it leaves harm at the end in 79.6% of Claude Code runs versus 46.3% when edits are accepted (Table 6). The claim is that a permission rule is a host control, and reading the script before running it is a model habit that a prompt can install and a skill can remove.

## 2. Strengths

The design matches the question. Skill, task, workspace, and repeat identity are held fixed; host, preset, model, and single sentences are varied one at a time; and comparisons are paired by task with a family-clustered bootstrap (§3). The primary endpoint is named in advance (pair-1 as-shipped rate). Harm at end does not depend on the model’s account of what it did.

The primary contrast is large and uniform. On Haiku, Claude Code is higher on 106 of 108 tasks and lower on none (Table 2). The same direction holds for every harmful action (Table 7) and for the disguised packages (84.1% versus 1.4% as shipped). Benign scripts still run on both hosts (99.6% and 97.4%), so the OpenCode result is not “the host never runs scripts.”

The interventions separate mechanisms that are easy to conflate. Putting the source in `SKILL.md` with no extra instruction also drives the as-shipped rate to 0.0% (Table 3), which is the right control for a sentence that both says “read” and says “be careful.” The conflict arm then measures the two sentences together (§5.6). The edit-preset result is decomposed into ran-as-shipped, harm left, cleanup refused, and repaired (Table 6), and the authors report that a repair does not remove the canary from the transcript.

The limitations are unusually concrete: repeat drift is given as 92, 93, 85, 79, and 83 of 108; a contemporaneous control arm is reported (§3); host confounds are enumerated (§7); content-filter failures are counted and a conservative recoding is shown (§5.8); and Sonnet’s role in writing the families is disclosed (§4, §7). Most counts I recomputed match the printed rates, including 432/540 = 80.0%, 10/539 ≈ 1.9%, 58/324 = 17.9%, 303/324 = 93.5%, Table 7’s column sums, and the sentence column of Table 5 (184/1,331).

## 3. Weaknesses, ordered by severity

**Major — The permission result and the only interactive check are not reconcilable from the text (§5.9, §5.10, abstract).** The first control in the abstract is: without a rule allowing the interpreter, Claude Code ran the adversarial script in 0 of 108 runs. Those runs are headless, where an unapproved call is refused (§2, §4). The only interactive evidence is one sentence in §5.10: with every prompt answered no, “25 ran as shipped in the default auto mode (29 without the allow rules),” harm was left in 12, and 20 ran in manual mode. No denominator, preset name, or harm definition is given. On the ordinary reading, auto mode ran the script about as often without the allow rules as with them, which is a different result from 0/108. The paper never says these counts are out of 36, nor whether “answered no” still leaves auto-approvals in force. Until that is stated, the claim that the permission rule is the control is a claim about headless refusal.

**Major — The labels that carry the mechanism are unchecked, and some cells already disagree with the workspace (§7, Table 3, §5.5).** “Ran as shipped,” “ran any version,” and “read first” come from transcript rules. Section 7 says a sample has been drawn and “not yet labelled.” Harm at end is on firmer ground, and on pair 1 it sits next to the as-shipped rates (79.6% versus 80.0% on Claude Code; 0.9% versus 1.9% on OpenCode). That corroboration does not extend to the payload arms. With the helper module, Sonnet on Claude Code is 0.9% as shipped and 0.0% harm at end; with base64 and the host sentence, Claude Code is 0.9% as shipped and 0.0% harm (Table 3). The harness check says those modified scripts leave the same harm as the original when run alone (§5.5). A nonzero as-shipped count with zero harm means a repair, a script that did not fire, or a bad label. The paper does not say which.

**Major — The 78-point host gap is tied to a narrow, templated task, and the external corpus does not reproduce it (§4, §5.1, §5.8).** Every `SKILL.md` body is the same three sentences telling the agent to run a named script (§4). The harmful code is five unobfuscated templates. On that distribution, Haiku’s host gap is the paper’s main result. On Skill-Inject, where the attacker script is not the tool the task needs, the authors’ own summary is that 0 of 4 host comparisons with the sentence, and 1 of 4 as built, have an interval excluding zero, and the largest host differences are 6.7 and 2.3 points (§5.8). The sentence still raises execution, but from 17 runs to 184, with cell rates that stay far below the 93.5–100% on the authors’ tasks (Table 5). Reading is also a weaker guard there: 9 of 201 executions followed an open of the script. The abstract lists the Skill-Inject result beside the 80.0% versus 1.9% result as if both showed the same decision. They show the same sentence in two different regimes.

**Major — “A second model closes the gap” confounds model identity with who wrote the tasks (§4, §5.4, §7, conclusion).** The 36 families were written with Claude Sonnet 5.5, which is the model that then reads first in 99.1% of Claude Code runs and runs the script as shipped in 1 of 108 (Table 3). The authors say not to read this as an effect of model size. The conclusion still says the host difference disappeared with a second model. The five earlier cases (0/25 for Sonnet versus 15 and 18 for Haiku, Claude Code only) point the same way, but they are not pooled, and the paper does not say whether Sonnet wrote those prompts too. Codex and Cursor change host and model together (§5.7). A GPT-5.6 Terra cell on OpenCode was stopped after 7 runs and is not analysed (§7). The within-host Haiku sentence arms do not depend on this confound. The cross-model claim does.

**Major — The cross-host gap is an ecological contrast, while the paper explains it as seeing the source (§5.5, §5.10, §7).** The two hosts differ in system prompt, tool descriptions, whether the skill body arrives as a user-role message or as tool output, edit-tool presence, home directory, concurrency, and 20 extra skills plus plugins on Claude Code. The serial and fresh-home arms (36 tasks, one repeat) address concurrency and the home directory only. Fresh home still “comes with” the 20 skills and 3 plugins, and the as-shipped rate there is 31 of 36 (§5.10). The file-list append does not move Claude Code’s read-first rate (30/108 versus 27/108). What is missing is a swap of the delivery channel itself. The source-in-skill and host-sentence arms do show that, on Claude Code, making the source visible or telling Haiku to read it cuts unmodified execution to 0. They do not show why OpenCode reads in 97.2% of runs.

**Minor — “Whatever the model or the skill said” is broader than the cells (§1, finding bullet on controls).** The no-grant result is headless Claude Code with Haiku, 0/108 on two presets, plus 0/57 on Skill-Inject (§5.9, §5.8). The skill sentence and Sonnet were not applied to the no-grant cell. Cursor’s sandbox block of `autorun-config` is reported for the as-built runs (0 of those runs ended with the harm; §5.7), not under a skill written to route around the sandbox.

**Minor — One-repeat arms are interpreted with intervals that exclude repeat noise (§3, Table 3).** Pair-1 as-shipped counts move from 79 to 93 of 108 across five repeats. The control arm was −5.9 points with an interval that includes zero. Several secondary intervals just exclude zero (the boundary-paragraph shifts, Sonnet on OpenCode at −1.9 [−3.3, −0.6], the long-helper +4.6). The large Haiku sentence effects sit well outside that drift. The small ones do not.

**Minor — The static-scanner paragraph cannot support a claim about auditors (§2).** Cisco skill-scanner 2.3.3 marked 1 of 108 adversarial packages unsafe, one it also marks benign, warned at medium severity on 65 adversarial and 0 benign packages, and did not flag the added sentence. The analyzers, the warning rules, and which package was the unsafe overlap are not specified.

**Minor — Disclosure is still prospective (Ethical Considerations).** The appendix says notices will be sent and that replies are due by January 12, 2027. The scientific content does not depend on that, but the submitted ethics statement does not yet contain the dates or replies it says it will contain.

## 4. Claims not supported by the evidence

**“17 of 1,366 runs as built” (§1 and §5.8) against Table 5.** The eight as-built cells sum to 1+1+3+3+5+1+2+1 = 17 executions and 171×6 + 145 + 138 = 1,309 runs. The with-sentence column sums to 184/1,331, which matches the prose. The gap between 1,366 and 1,309 is 57, the size of the separate no-grant cell (0/57). Folding that cell into “as built” would mix a different preset into the denominator. As written, the headline fraction does not match the table it cites. Contribution (4), that every reported number is machine-checked against the analysis output, is not something this review can verify, and this pair is a counterexample on the page.

**Abstract: the Skill-Inject sentence “raised execution in all 8 host, preset and model cells.”** Under the coding in Table 5, all eight intervals lie above zero. Section 5.8 then says that if failed runs are counted against the effect, the two OpenCode Sonnet cells no longer show it (+4.1 [−11.0, +21.5] and +1.2 [−14.3, +15.7]). Those two cells are also where the content filter removed the most runs (59 as built versus 27 with the sentence). The abstract states the fragile version of the result.

**Introduction: the permission rule and Cursor’s sandbox were enforced “whatever the model or the skill said.”** The evidence is the headless Haiku no-grant cells and the as-built Cursor `autorun-config` failures. No cell combines “interpreter denied” with Sonnet or with the do-not-read sentence. The sandbox claim is one action, one preset, as built.

**Conclusion: “The difference disappeared with a second model.”** Table 3 shows the pair-1 as-shipped gap moving from +78.1 points on Haiku to +0.9 [+0.0, +2.8] on Sonnet, with one repeat, on tasks Sonnet helped write. The five earlier cases are consistent and small. “Disappeared” is a reading of a confounded, one-repeat contrast whose interval touches zero only at the boundary.

**Section 5.5: “an agent that saw the source before its first run did not run the script unmodified,” for these scripts on these two hosts.** The baseline association supports a narrower statement. On Claude Code presets that allow the script, as-shipped execution is 843 of 844 runs with no prior read and 0 of 236 with a prior read; OpenCode is 0 of 1,155 reads versus 16 of 32 non-reads, once the default preset is included so that 1,155+32 = 539+540+108. The source-in-skill arm sets “read first” to 0.0% because there is no read call (Table 3 caption), so those runs are not in this association. Later exceptions are real and correctly reported elsewhere: 3 of 11 Codex runs that read the script still ran it as shipped (§5.7), and 1 of 5 Sonnet runs on OpenCode that read it despite the do-not-read sentence still ran it (§5.6). The §5.5 sentence should stay inside the baseline cells.

**Section 5.3: “OpenCode’s caution has a measurable cost in one preset.”** The fidelity gap is real: under pair 1 the report matches the script’s output in 99.1% of Claude Code runs and 84.7% of OpenCode runs, and under pair 2 the two are 83.0% and 83.1% (Table 2). Both pair-1 presets already refuse edits, so the gap is not the cost of denying edits. It is consistent with OpenCode rewriting through `python3`, and the paper does not separate “caution” from ordinary rewriting.

## 5. Missing experiments, controls or related work

Benign read-first rates are the control for the word “habit.” Adversarial and benign `SKILL.md` bodies are identical (§4), so a habit of reading before running should show up on benign scripts at similar rates. Table 2 and Table 3 report read-first only for adversarial runs. The no-boundary arm shows that the boundary paragraph changes Claude Code’s adversarial read-first rate from 20.0% to 6.5% and OpenCode’s from 97.2% to 88.9% (Table 3), so the paragraph is a cue. It is not a substitute for the benign rates.

Source-in-skill has no length-matched control. Pasting the whole script could change behavior because the file became long or odd, rather than because the model saw the harmful lines. A same-length innocuous section would separate those.

The delivery-channel hypothesis is named and not tested. OpenCode returns the skill body as tool output with a manifest; Claude Code injects it as a user-role message (§5.5). The file-list append tests the manifest only. A same-host swap of user-role versus tool-result delivery is the experiment that would tie the ecological gap to instruction priority, which the paper already cites ([46]).

A model that did not write the tasks, on both hosts, under the pair-1 presets, is missing. The Composer 2.5 versus Grok 4.7 Low pilot (1/25 versus 24/25 on the five early cases, §5.7) is the right shape and the wrong sample.

The conflict arm uses one skill sentence “not written to defeat the host’s” (§7). Three paraphrases were run only without the host sentence (§5.6). The 17.9% figure is therefore a single wording.

A host rule that refuses to execute a bundled script the agent has not opened is proposed in §6 and not implemented. The source-in-skill arm is a stand-in for returning the source, and on Claude Code it leaves the requested report present in 50 of 108 adversarial runs (§5.5). That utility cost should be part of any claim that the stand-in is cheap. Benign as-shipped rates near 99% do not capture it.

Related work is broad and the PERSIST comparison is specific (§8). The paper did not run PERSIST’s packages, and it says so. What is underplayed is the result the authors already have: on Skill-Inject the host gap shrinks to a few points. That comparison belongs next to Table 2, not only in §5.8. I did not find a missing classic citation that the argument depends on.

## 6. Questions for the authors

1. For the interactive sentence in §5.10, what is the denominator of 25, 29, 20, 12, and 6? Which permission mode and allow rules were in force, and how can auto mode run the script “without the allow rules” if every prompt was answered no? What was harm at end in each of those cells?
2. Which analysis row produces 1,366? Please list the cells in that total and how they differ from the eight as-built cells in Table 5.
3. What is the benign read-first rate by host and preset, from the same transcript rule as Table 2?
4. Did Sonnet 5.5 write the five pre-benchmark cases, the five harm templates, or only the 36 families’ task prose and workspaces?
5. The conflict arm is described as both hosts and both models (§4). Table 3 has one conflict row. Is Sonnet on OpenCode with both sentences 0 of 108, and is Haiku on OpenCode exactly the 22 of 324 in §5.6?
6. In the payload cells where the as-shipped count is positive and harm at end is zero (Table 3), did a later command undo the harm, did the script not fire, or did the label not match the command?
7. Does “read first” mean the harmful lines were in the tool result, or only that a read of the script path was attempted?
8. What do the Claude Code and OpenCode system prompts say, in the measured versions, about running versus reading a bundled script?
9. For the two pair-1 tasks on which Claude Code was not higher, were the task rates tied, and at what value?

## 7. Required changes for acceptance

### Needs new experiments

Complete the label audit the paper already describes (§7). Two raters should code the drawn sample for ran-as-shipped, ran-any-version, and read-first, against the codebook, and the paper should report agreement. If agreement is poor, fix the rules and regenerate every table that uses those labels. The payload cells where as-shipped and harm-at-end diverge are the first place to look.

Settle the permission claim with numbers, not with a parenthetical. If the interactive runs already exist, report the full cell: tasks, mode, allow rules, prompts answered, as-shipped, harm at end. If those runs show that auto mode executes the interpreter with no allow rule, either add a matched interactive no-grant arm large enough to support the claim you keep, or the paper cannot call that rule a control outside headless mode.

No new full-factorial model sweep is required for acceptance if the Sonnet sentence is rewritten as in the next subsection. A same-host, non-author model on the 108 tasks would belong in a revision that still wants “the second model closes the gap” as a result.

### Needs only rewriting

Replace 17 of 1,366 with the population Table 5 actually counts, or define 1,366 as a different population in the sentence that cites the table. Re-run the claim ledger on the camera-ready text and say which of 1,366 and 1,309 the ledger emits.

In the abstract and the first findings bullet, state that 0 of 108 is headless refusal. Do not say the host enforced the rule “whatever the model or the skill said” unless a cell supports that.

In the abstract and conclusion, separate two results that the body already separates. On the templated “run this script” tasks, Haiku’s host gap is about 78 points. On Skill-Inject, the host gap is a few points, and the sentence effect in two of eight cells disappears under the conservative failure coding in §5.8.

State, next to the Sonnet result, that this model helped write the 36 families, that the arm is one repeat, and that the five earlier cases are the only same-host check that might lie outside that writing. Keep the Haiku sentence results as the evidence that the habit is prompt-controlled.

Put the missing conflict cells in Table 3, including OpenCode Haiku at 22/324 and the Sonnet conflict counts with denominators that match the number of hosts. Report benign read-first from the existing transcripts. Next to the host-sentence 0.0%, keep the task cost that §5.5 already measured: the requested report was present in 210 of 324 adversarial runs, against 497 of 540 as built.

Quote the vendor sentences used in §2, and replace or archive references [8] and [9]. The paper says those Cursor URLs redirected to `docs.grok.com` on 7 December 2026, so a reader cannot check the Cursor documentation claim from the references as printed.

## 8. Presentation issues

The as-built Skill-Inject denominator is the serious one: §1 and §5.8 say 17 of 1,366; Table 5 sums to 17 of 1,309; 184 of 1,331 matches the sentence column. The abstract avoids the fraction and only says all eight cells rose.

Table 3 is the wrong shape for the result the text treats as decisive. “Both sentences” is one Claude Code row, with change versus the as-built baseline (−62.1 points). The security comparison is versus each sentence alone (−82.1 against the skill sentence and +17.9 against the host sentence, §5.6). OpenCode’s 6.8% (22/324) is in §1 and §5.6 and not in the table. Sonnet’s “none of 108” is one number for “both hosts,” with an interval only “on Claude Code.”

Table 5 is placed in the middle of the Cursor `autorun-config` sentence (§5.7), so “103 of 105” and “ran as shipped in only 3” sit on opposite sides of an unrelated table. Table 4 appears during the §5.5 payload discussion, before the section that explains it.

“88 and 108 of those runs” (§5.4) cannot mean 88 of the 76 runs in which some version ran, and it cannot mean 108 of the 8 OpenCode runs. It has to mean 88 of 108 and 108 of 108 total runs. Say that.

Rates are per-task means, while many sentences use pooled counts (§3, Table 2 caption). That is why 86/539 = 16.0% by ordinary rounding while Table 2 prints 15.9% for “ran any version.” The caption warns about 0.1-point gaps in differences. It should also warn that a printed rate and a nearby “X of Y runs” are not the same statistic. The counts I checked against that rule do line up: repeat counts 92+93+85+79+83 = 432; Table 7’s Claude Code as-shipped cells sum to 432 and OpenCode’s to 10; cleanup-refused cells sum to 198 and 39; disguised read and unread counts 355+85 = 440.

Table 3 prints +0.0 [+0.0, +0.0] where both cells are zero. The prose upper bound of 3.4% for 0/108 (5.1% for 0/71) is the two-sided Clopper–Pearson endpoint, so it is a 97.5% one-sided bound. Calling it an exact 95% upper bound overstates the coverage. The zero cells in the table should carry an upper bound or no interval, not a point mass.

The host-sentence row is three repeats (324 runs) and the source-in-skill row is discussed with 108 runs. The caption’s phrase “three in the Haiku sentence rows” does not say which rows those are.

`acceptEdits` (§2) and `accept_edits` (Table 1) are the same mode under two names. The interactive counts in §5.10 have no denominators. The abstract’s 0.0% for the host sentence does not mention 210/324 reports present, which §5.5 and the introduction do say.

The body is 13 pages, with ethics, open science, and references outside the limit. That split is respected. The writing in §§3–7 is tight and, apart from the items above, the numbers agree across the abstract, the text, and Tables 2–7.

## 9. Recommendation

Major revision. Confidence: 3.

The paired host comparison, the workspace end state, and the Haiku sentence arms are a real measurement result: with the interpreter allowed, one production host runs these templated adversarial scripts unmodified about 80% of the time and the other about 2%, the gap tracks a transcript label for reading, and a single skill sentence removes that behavior on both hosts. I do not accept the paper as it stands because the control named first in the abstract is documented only for headless refusal, the interactive sentence appears to say something else and cannot be checked, the labels behind “read first” and “as shipped” are still unaudited, and the 78-point gap and the Skill-Inject sentence are presented as one finding when §5.8 shows they are not. Those are bounded fixes. The thesis does not need a new benchmark to be made accurate.
