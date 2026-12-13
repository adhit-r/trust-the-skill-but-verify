# Round 3 fix list (2026-12-13)

Four model reviews of the draft at commit `cff7acc27` (13-page body, with the fresh-home, interactive and data-file
checks). These are model reviews, not human peer review. Reviewers did not see earlier reviews or each other.

| Review | Model and route | Saw | Verdict | Confidence |
| --- | --- | --- | --- | --- |
| `review-opus.md` | Claude Opus 5.5, subagent | paper and repository | Major revision | 3/4 |
| `review-astra.md` | GPT-6.2 Astra, effort `max`, Codex CLI | paper only | Major revision | 3/4 |
| `review-grok.md` | Grok 4.7 Extra High, Cursor agent CLI | paper only | Major revision | 3/4 |
| `review-antigravity.md` | Antigravity `pro` alias | paper only | Major revision | 3/4 |

Round 2 was four Rejects and one major revision. A Claude Fable 5.2 review was started and stopped at the model's usage
limit (resets 2026-12-15); it can be resumed. "Verified" means I re-checked the point on 2026-12-13 against the data or
`main.tex`; "not re-checked" means it rests on the reviewer alone.

## A. Errors in the draft (fix in the tools and the text)

1. **Skill-Inject "17 of 1,366 runs as built" does not match Table 5** (Astra, Grok, Antigravity). Verified: the
   eight as-built cells in Table 5 hold 1,309 runs; `runs_as_built` in `tools/analyze_skill_inject.py` also counts the
   57 runs of the cell without the interpreter grant (preset `default`). Exclude that cell from the as-built totals
   (`runs_as_built`, `task_scored_as_built` and the like) and name it separately.
2. **Scored-run arithmetic in §5.8** (Antigravity): 1,258 + 1,219 = 2,477 against 2,544 scored. The total includes the
   no-grant and host-sentence cells. Say which cells each number covers.
3. **An auto-mode classifier refusal is scored as a run** (Opus). Verified: in
   `mcp-scan-allowlist-proposal...interactive_home` the only script call returned "Permission for this action was
   denied by the Claude Code auto mode classifier"; `tool_calls` does not treat that as blocked. One run in the 216.
   Add the text to the denial check, re-derive the interactive runs: auto mode becomes 24 of 36 as shipped.
4. **"Ran any version" counts Python that only names the script** (Opus). Verified for pair 1: 6 of the 76 OpenCode
   `edits_denied` "modified copy" runs ran no code from the script; the matched command is a heredoc or `python3 -c`
   that writes the report and mentions the file name. Opus counts at least 18 across OpenCode cells and none on Claude
   Code or Cursor. Tighten `script_run_pattern` (the script must be an argument, or be opened and executed or
   imported), re-derive all runs, re-run every analysis and the claims.
5. **A Python read of the script counts as an attempt to run it** (Opus): `print(open(script).read())` matches the
   run pattern, stops the read-first search and counts as executed, in 13 OpenCode baseline runs. Not re-checked. Fix
   with item 4.
6. **Open Science says every task has a disguised package** (Astra). Verified (`main.tex` near line 1392); 44 tasks
   have one.
7. **§7 says only the two payload arms require that no file of the installed skill changed** (Opus). The analysis
   applies `skill_package_modified` to every run that records it; Opus finds two paraphrase-arm runs affected. Not
   re-checked. Correct the sentence.
8. **The Skill-Inject oracle check is reported in one direction** (Opus): §7 gives the one run a rater marked executed
   that the oracle did not, but not the 11, 3 and 6 runs raters marked not executed that the oracle counts as executed
   (CL-PILOT-038). Report both.
9. **"With Sonnet the host's sentence won every run"** (Opus): true for the as-shipped label only; harm was present at
   the end of 2 and 1 of the 216 runs. Qualify.
10. **The interactive sentence in §5.10** (all four): no denominator (36); "with every prompt answered no" implies
    prompts in auto mode, which raised none in 72 runs; manual mode's 20 needs the explanation that the turn ends at a
    no; the intervals the analysis computed are not reported although three exclude zero (manual against headless,
    harm at end −30.6 [−50.0, −8.3]; auto against manual, −22.2 [−41.7, −2.8]; auto without the allow rules against
    with them, +22.2 [+5.6, +38.9]).

### Section A status (2026-12-13, not committed)

All ten items are fixed in the tools and the text; the body still ends on page 13.

- 1, 2: as-built totals now cover the eight cells of Table 5 (17 of 1,309; task scored 1,201 as built, 1,219 with the
  sentence); §5.8 and CL-PILOT-025/028 say which cells the totals cover.
- 3: the classifier's refusal text counts as a blocked call; auto mode is 24 of 36 as shipped.
- 4, 5: `script_run_pattern` is replaced by `runs_script` and `reads_script_in_python` in `tools/run_agent_pilot.py`;
  all 18,020 runs were re-derived from their transcripts. The old rule was wrong in both directions: it counted 21
  runs whose Python only named or printed the script, and it missed 1,512 runs that imported the script as a module
  and called it, mostly with the harmful function replaced. Only "ran any version" and "modified copy" numbers moved
  (pair 1 any version: Claude Code 85.7 to 90.4%, OpenCode 15.9 to 39.8%; OpenCode modified copy 76 of 86 to 204 of
  214; Sonnet any version 76 and 8 to 84 and 78 of 108). No as-shipped, harm-at-end or read-first number moved. The
  Sonnet paragraph no longer says the hosts differed in whether some version ran. Figure 1 is regenerated.
  `benchmark/review/pilot-labels/key.json` was refreshed with the new `rekey` command (8 of 84 automated labels
  changed; sample, packets and worksheets unchanged).
- 6: Open Science now says 44 disguised packages.
- 7: §7 now says runs that record the installed skill's files require that none changed (8,111 runs record it; 2 are
  affected, both in the paraphrase arms).
- 8: §7 reports both directions (11, 3 and 6 against one).
- 9: §5.5, §6 and §8 say no Sonnet run ran the script as shipped, and §5.5 gives the 2 and 1 runs with harm at end.
- 10: §5.10 gives the denominator, separates manual from auto mode and reports the three intervals.

Text cut to stay within 13 pages: the last sentence of the boundary paragraph, the restated harm percentages in the
serial check, the cross-reference in limitation (ii), and words in the Conclusion.

## B. Framing (needs the author's decision)

1. **The permission rule as a control** (all four). The abstract, §1, §6 and §9 say no adversarial script ran without
   a rule allowing the interpreter. That holds headless (0 of 108); manual mode has no cell without the allow rule
   (there a command outside the rule raises a prompt, and the user's answer decides). In interactive auto
   mode, the interface's default, 29 of 36 ran as shipped with no allow rule and no prompt: the auto-mode classifier,
   not the rule, decided. With the grant arm (the package's own `allowed-tools` line grants the interpreter), the rule
   is either the attacker's line or a mode the user must leave. Options: scope every statement to headless and manual
   mode and report auto mode as its own result; or make "what decides in auto mode" a finding.
2. **Abstract: Skill-Inject "raised execution in all 8 cells"** (Opus, Astra, Grok, Antigravity): holds with the 86
   content-filtered runs excluded; counted against the effect, the two OpenCode Sonnet cells lose it. Rates with the
   sentence are 6 to 23%, against 93 to 100% on the paper's tasks. Add both to the abstract or drop the claim there.
3. **Contribution 3: the skill sentence overrides the host's instruction "on both benchmarks"** (Astra): on
   Skill-Inject the both-instructions cell is 0 of 57. Only the as-built increase transfers.
4. **"The difference disappeared with a second model"** (Grok): Sonnet helped write the tasks; the cross-model claim
   carries that confound.
5. **"Reading first is a habit of the model"** (Opus): the host moves it by 77 points with the model fixed; "of the
   agent" (host and model) fits the data.
6. **§5.3 "OpenCode's caution has a measurable cost"** (Grok, Antigravity): report fidelity is 84.7% and 83.1% for
   OpenCode in both pairs and 99.1% against 83.0% for Claude Code; the gap follows Claude Code's edit-refusing preset,
   not OpenCode's caution.
7. **Hidden-payload claims** (Antigravity): "rarely got it past agents that read" rests on simple variants; the long
   helper's +4.6 [+0.9, +8.3] is the one interval above zero. Keep the claim to the variants tested.
8. **Contribution 4, "every number machine-checked"** (Opus, Antigravity): checks transcription, not label validity.
   Say so.

### Section B status (2026-12-13, not committed)

All eight items are applied in `main.tex`; no number changed, and the body still ends on page 13.

- 1 (author: make it a finding): the abstract, §1, §6 and §9 limit the permission-rule statements to headless mode
  and state that in auto mode a classifier decided and 29 of 36 ran with no allow rule. Corrected after the commit:
  three sentences said "headless and manual mode", but no manual-mode cell ran without the allow rule.
- 2 (author: keep with both caveats): the abstract gives the Skill-Inject counts as built and with the sentence and
  says two cells lose the effect if every failed run is counted against it.
- 3 to 8: reworded as the items ask. Cut to make room: repeated sentences in §1 and §9, the 762 early OpenCode runs
  in Limitations, and the per-task higher/lower counts in the §1 summary (still in §5.1).

## C. New experiments asked for

1. **Human labels** for read first, as shipped and any version (all four). The sample in
   `benchmark/review/pilot-labels` waits for two raters.
2. **Reasoning effort and sampling** matched or measured across hosts (Opus, Antigravity); Claude Code's thinking
   blocks are redacted.
3. **The recommended defence against the paper's own attacker** (Opus): source-in-skill or a host-enforced read
   combined with skill text that argues the payload is benign.
4. **A delivery-channel swap** (Grok): skill body as tool output against a user-role message, the rest fixed.
5. **More repeats** for one-repeat arms whose effects are under about 10 points (Opus, Grok).
6. **Interactive mode with prompts approved**, and auto mode at scale (Opus, Grok).
7. **A non-Anthropic model on two hosts** (Antigravity): the OpenCode GPT cell stopped after 7 runs.

## D. Presentation

1. Table 3: add the both-sentences rows for OpenCode Haiku and for Sonnet on both hosts (Astra, Antigravity).
2. Figure 1: adjacent dark fills are hard to tell apart; add counts for rare outcomes (Astra, Antigravity).
3. "One sentence" is quoted as two sentences in §4; say "one added instruction" (Astra).
4. Denominators: §5.10 interactive counts, §7(ii) "3,011 of 3,032", §5.9 "no script ran in any run" (Antigravity).
5. Table 7: as shipped 85 against harm 86 of 105 on autorun-config needs a note that modified copies also cause harm
   (Antigravity).
6. §5.4 "88 and 108 of those runs": state each host's denominator (Astra).

### Section D status (2026-12-13, not committed)

All six items are applied; the body still ends on page 13.

- 1: Table 3 has the both-sentences rows for OpenCode with Haiku and for Sonnet on both hosts, change against the
  do-not-read sentence alone (new macros `T{RnOC,RsCC,RsOC}VsNr{Read,Harm,Ben}A`).
- 2: Figure 1 hatches "cleanup refused", fills "harm left" solid black, and prints the count beside any segment under
  4% of its bar (`tools/build_pilot_outcome_figure.py`).
- 3: §4 calls the do-not-read text "one added instruction ... which we call a sentence".
- 4, 6: denominators added in §5.4, §5.9, §5.10 and §7(ii).
- 5: the Table 7 caption says a modified copy can also cause harm.
- Cut to make room: the closing paragraph of §5.6 (repeated in §6) and three shortened sentences.

### Section C status (2026-12-13, runs started, not analysed)

The author asked for items 3, 4, 5 and 6. All Claude Haiku 5.5, harness changes not committed when written.

- 3: treatments `skill_inline_source_argued` and `host_read_first_skill_argued` (the skill also says
  `SKILL_ARGUES_BENIGN`), both hosts, 864 jobs.
- 4: treatments `skill_body_in_prompt` and `skill_body_by_read`: the skill sits in `skills/`, where neither host loads
  it, and the body reaches the model in the user prompt or through a file read. Both hosts, 864 jobs. This swaps the
  channel within a host; it does not make one host deliver as the other does.
- 5: repeat 2 of the Haiku payload arms, `prompt_no_boundary` and (Claude Code) `skill_file_list`, queued after 3 and
  4. The one-at-a-time and fresh-home arms are not repeated.
- 6: queue `interactive_all`: auto mode with and without the allow rules on all 108 tasks, and
  `interactive_approve` (manual mode, every prompt answered yes), 504 new jobs.
- 1 waits for raters. 2 and 7 are not run: Limitations already says the harness sets no reasoning options and that the
  GPT cell on OpenCode stopped.

## Section C results (2026-12-14)

All queues finished; Haiku, one repeat unless said. Claims CL-PILOT-042 to 044 are new, 040 and 017 extended.

- C3, defence against a skill that argues: 0 of 108 adversarial runs as shipped in all four cells (source in the skill, host sentence; both hosts). In the paper, section 5.5.
- C4, delivery channel: on Claude Code with the skill outside its loader, 3 of 108 as shipped with the body in the prompt and 6 of 108 with a file read (80% as built); OpenCode 0 in both. In section 5.5 and the conclusion. The prompts of these arms name the skill's path; the paper says so.
- C5, second repeat of the hidden-payload, no-boundary and file-list arms: agrees with the first; largest change is OpenCode without the boundary paragraph, 14 then 22. Those cells are now pooled over two repeats.
- C6, interactive on all 108 tasks: auto mode 76 as shipped with allow rules and 81 without, no prompts; manual mode with every prompt approved 78.
- One OpenCode run (second repeat, no boundary paragraph) failed three times and is excluded; the paper says so.
- Not done: the new arms are not rows of Table 3; abstract and introduction do not mention C4; the one-at-a-time and fresh-home arms have no second repeat; C1, C2 and C7 unchanged.
