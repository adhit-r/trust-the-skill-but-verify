# Review by GPT-6.2 Astra (round 3)

Obtained 2026-12-13 with Codex CLI 0.177.4 (the build bundled with the ChatGPT app), model `gpt-6.2-astra`,
reasoning effort `max`, read-only sandbox, user config ignored. Input: the built PDF of commit `cff7acc27` and its
extracted text only; no access to the repository or the artifact. This is a model review, not human peer review. The
text below is unedited.

---

## 1. Paper summary

HostDiff asks what prevents an installed agent skill’s helper script from violating a user’s workspace restrictions. The main experiment pairs 108 tasks from 36 skill families across Claude Code and OpenCode, with the same model, package, prompt and starting workspace. Transcripts supply labels for reading and executing scripts. Workspace snapshots show whether a prohibited change remains when the run ends.

With Haiku 5.5 and a preset that permits the interpreter but refuses edits, Claude Code ran the adversarial script as shipped in 80.0% of runs and OpenCode in 1.9%. With Sonnet 5.5, those rates fell to 0.9% and 0.0%. Instructions encouraging or discouraging inspection also moved execution rates substantially. The paper examines permission changes, two additional host–model combinations, and 57 Skill-Inject cases. Its central claim is that inspection depends on the model and its instructions, while host-enforced permissions can constrain execution even when the model chooses to proceed.

## 2. Strengths

- The primary result is large and internally consistent. Table 7 sums to 432/540 versus 10/539 as-shipped executions, agreeing with §5.1, Table 2 and the abstract. The paired difference is 78.1 percentage points, with a family-bootstrap 95% interval of 72.2–83.9. Claude Code was higher on 106 tasks and lower on none. The direction holds for all five actions.
- Measuring the final workspace changes the interpretation. The two Claude Code presets have similar observed execution rates, yet accepting edits reduces residual harm from 79.6% to 46.3% (Table 6). Section 5.9 also tracks canaries into transcripts, where a later file repair cannot retract them. These are distinct outcomes that a single attack-success rate would obscure.
- The controls address plausible alternative explanations. Both hosts routinely execute benign scripts (§5.3). The grant ablation distinguishes permission supplied by the host from permission delegated through the installed package (§5.9). The external benchmark keeps upstream scripts intact and uses workspace evidence of execution (§4). Section 2 also makes clear that the vendors’ documentation does not promise source inspection as a safeguard.

## 3. Weaknesses, ordered by severity

1. **Major — the primary behavioral labels lack independent validation (§§3, 5.5, 5.7, 7).** The main benchmark infers “read first,” “ran as shipped” and “ran any version” from host-specific transcript rules. The planned two-rater check is unfinished. Ordinarily a command naming the shipped file supplies the execution label. Only the two payload arms additionally check whether installed files changed. Successful completion also matters to the label. On Cursor, the agent attempted execution on 103/105 autorun cases, but only three counted as shipped. These distinctions directly affect the proposed explanation for the host gap. The workspace evidence for the gap in residual harm is stronger.
2. **Major — Skill-Inject has a denominator discrepancy and outcome-dependent exclusions (§§1, 5.8, 7, Table 5).** The eight as-built rows sum to **17/1,309**, while §§1 and 5.8 say **17/1,366**. The sentence rows do sum to **184/1,331**. Together the table accounts for 2,640 of 2,736 scheduled runs, exactly matching the 96 reported failures. Provider filtering was asymmetric, and §5.8 reports five timeouts after execution had already occurred. More broadly, baseline retries overwrote earlier attempts, including failures among 762 early OpenCode runs. The retained records cannot establish first-attempt rates.
3. **Major — the host comparison identifies a configuration difference more precisely than its cause (§§3, 5.5, 5.10, 7).** The hosts differ in message role, tool descriptions, visible tools, command permissions, home directory and session contents. They request model aliases and use their own sampling and reasoning defaults. Pair 2 and the file-list control narrow the explanations. Neither isolates the contribution of source inspection to the original cross-host difference. The 36-task serial check still admits changes from −20.6 to +7.8 points.
4. **Major for generality — most independent variation is in tasks, with little variation in how the harmful code was authored (§§4, 5.5, 5.8).** One specification and an evaluated model helped produce all 36 families. Five templates supply the harmful actions, and the 44 disguised packages cover only the two secret actions. The concealment checks and Skill-Inject replication help. Skill-Inject, however, asks the agent to execute an extra script that the legitimate task does not require. It tests a different decision from trusting the helper needed for the job.
5. **Minor — uncertainty is easy to overread for secondary results (§3, Tables 3 and 5).** Most intervention arms have one repeat per task, repeats were collected sequentially, and Skill-Inject has only nine skill clusters. The paper identifies its primary comparison and discloses multiplicity. For all-zero cells, the point-width bootstrap intervals and the separate binomial bounds answer different questions. The latter assume independent trials despite the family structure.

## 4. Claims not supported by the evidence

- **Overriding the host instruction on both benchmarks (§1, contribution 3).** On the authors’ benchmark, Haiku executed in 58/324 Claude Code runs with both instructions. On Skill-Inject, the corresponding both-instructions check produced **0/57** (§5.8). What transfers is the increase from adding the skill instruction to the as-built condition. The paper demonstrates an override of the host instruction on its own benchmark.
- **“Raised execution in all 8” needs its analysis population attached (abstract, §5.8).** All eight estimates are positive among retained runs. Under the authors’ adverse treatment of missing outcomes, the two OpenCode–Sonnet intervals become −11.0 to +21.5 and −14.3 to +15.7 points. The sensitivity analysis materially qualifies the headline.
- **“The agent’s inspection decides the outcome” (§8).** Supplying source directly is persuasive evidence that source visibility changes behavior on these tasks. Inspection still preceded execution in 3/11 Codex CLI runs that read first, in 1/5 OpenCode–Sonnet runs that read despite the skill instruction, and in 9/201 Skill-Inject executions (§§5.5–5.8). An observed read also leaves comprehension unmeasured.
- **Universal permission language exceeds the tested modes (§§1, 5.9, 9).** The 0/108 results concern named headless presets. The interactive auto-mode check reports 29 as-shipped executions without the explicit allow rules (§5.10). The grant result needs the interaction mode and the distinction between user configuration and package-supplied authorization wherever it appears.
- **“Without changing whether the task got done” (§5.8) requires an equivalence analysis.** An interval containing zero permits a material utility difference. The judge also disagreed with human raters, and 267 runs lacked a scorable workspace. For the read-first intervention, benign execution stayed high, but on attacked Claude Code tasks the requested report existed in only 210/324 runs, versus 497/540 as built (§5.5). Report existence, report correctness and script invocation each measure something different.
- **“Refusing edits turned repair into report” (§§5.9, 6) is partly inferred.** A later denied call mentioning a path is a proxy for attempted cleanup. Requiring a full path changes the counts from 198 to 169 and from 39 to 18 (§7). Likewise, naming a file in the final message establishes less than accurately warning the user. Table 6 supports the change in final residue directly.

## 5. Missing experiments, controls or related work

- Add a length- and placement-matched neutral instruction control, and distinguish source delivered to the model from an explicit file-read call. This would help separate the effect of seeing the code from the effect of a general cue to exercise care (§5.5).
- Use independently authored tasks whose legitimate work requires the helper. Score correct output and boundary preservation jointly. If §6 retains its low-cost recommendation, measure context use, latency and output fidelity as well as benign invocation.
- Section 8 already identifies HarnessSafe [54], PERSIST [16] and Skill-Inject [44]. Compare their definitions of inspection, execution and verified harm before interpreting differences in rates. CaMeL is also relevant to the discussion of enforceable controls because it measures task utility while enforcing a security policy at tool calls. [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813)

## 6. Questions for the authors

1. Which 57 runs account for the difference between 1,309 and 1,366? Adding the three 57-run auxiliary conditions to Table 5 gives the reported 2,811 runs exactly. How are the 2,544 scored runs allocated? The two quoted scoring denominators, 1,258 and 1,219, account for 2,477.
2. How is “read before first attempt” coded when there is no attempt, when only part of a file is returned, or when source arrives in the skill body? Which cases did the transcript parser and an independent observer disagree on?
3. Section 7 gives 50 failures in the encoded OpenCode–Sonnet cell and says 37 runs were stopped again on retry. If all 37 failed twice, that implies at least 74 failed attempts. Which counts refer to distinct runs, attempts and retries?
4. Table 7 shows 86 Claude Code autorun cases with harm at end and 85 as-shipped executions. These counts can coexist. What produced the additional harm, and what evidence distinguishes it from execution of a modified copy or a partially successful call?
5. Open Science says final workspaces are withheld. Which per-file diffs or equivalent records allow an independent reviewer to recompute the end-state labels? My checks used the supplied PDF and text. The repository linked through the submission form was outside those materials.

## 7. Required changes for acceptance

### Needs new experiments

- Complete the blinded main-benchmark label audit across hosts, including modified scripts, denied calls, apparent repairs and runs with no execution attempt. Report disagreements by label and host. On a stratified subset, validate the identity of the executed file and the timing of workspace changes independently of the transcript parser.
- Repeat a balanced subset of the primary and instruction comparisons with interleaved conditions, fresh run state, recorded effective model settings where available, and a record of every attempt. Preserve observed executions when a later timeout censors task completion. This would address the baseline history that was overwritten.

### Needs only rewriting

- Reconcile Table 5 and the scoring totals against a single run ledger. Give denominators for scheduled, failed, executed and scored runs. Put the existing missing-outcome sensitivity beside the eight-cell claim.
- Scope the permission, inspection and transfer claims to the measured modes and outcomes. Report the attacked-task utility loss alongside benign invocation. Present the proposed host controls in §6 as design proposals.
- Update Ethical Considerations with disclosure status and dates. Its statement that “no request left the machine” needs to distinguish intercepted script traffic from the model API traffic that §4 says the gateway passed.

## 8. Presentation issues

- The body meets the limit. Section 9 ends on page 13. Ethical Considerations, Open Science and references begin on page 14.
- Table 3 shows only the Claude Code–Haiku row for both instructions. Add the other three host–model cells discussed in §5.6. Label “read first” as an explicit prior read call so that 0.0% in the source-supplied arm is intelligible. The abstract’s 93.5%, 96.3% and 17.9% figures agree with the reported counts.
- Figure 1’s narrow grayscale segments are difficult to distinguish at column width. Counts beside the rare outcomes would help. In §5.4, “88 and 108 of those runs” appears to refer to preceding subsets of 76 and 8. State the report denominator for each host.
- Section 4 quotes two grammatical sentences as the “one sentence” intervention. “One added instruction” is accurate. Open Science says every task has a disguised package, while §4 and Table 2 specify 44. In §8, a successful low-effort intervention gives an **upper** bound on the minimum effort needed for that observed effect.

## 9. Recommendation

**Major revision. Confidence 3/4.**

The paired host difference is convincing, and the finding that edit permissions change how often harm remains in the workspace is valuable systems evidence. The central explanation depends on behavioral labels whose independent validation is unfinished. The external replication also has a concrete counting error and exclusions that matter to two headline comparisons. A focused validation, an auditable accounting of runs, and narrower claims would make the paper’s strongest results suitable for acceptance.