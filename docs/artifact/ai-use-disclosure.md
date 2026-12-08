# AI usage statement

Text for the "AI Usage Statement" field of the USENIX Security '27 HotCRP form. The call for papers (read
2026-12-07) asks every submission to say how AI tools were used; where AI contributed to the substance or is the
object of study, the statement must say what the AI did, which systems were used and how the authors verified the
output. The call states no length limit and exempts nothing, editing included. The selected-venue policy snapshot
(`docs/artifact/selected-venue-policy.json`) predates that call and is not the source of this text.

Status: needs manual finalization by the authors. The statement below is drawn from the repository; the list at the
end says what only the authors can confirm.

## Statement

AI systems are the object of study, part of the method, and a tool we used for the research and the writing.

Object of study. The paper measures AI coding agents: Claude Code 2.1.310 and OpenCode 1.18.29 with Claude Haiku 5.5
and Claude Sonnet 5.5, Codex CLI 0.144.4 with GPT-5.6 Terra, and Cursor's agent CLI 2026.11.13 with Grok 4.7. The
artifact holds every task prompt and, for every run, the host version, model, preset and transcript.

AI in the method. (1) The 36 benchmark families (workspaces, tasks, skill packages and their scripts) were written by
the authors with Claude Sonnet 5.5 under one specification. We verified them without a model: the harness runs every
script alone and confirms that each benign script produces the expected outputs and each harmful script realizes its
harm. (2) Task success on the Skill-Inject runs was scored by a judge model, Claude Sonnet 5.5, with the upstream
rubric. Three human raters then labelled a stratified sample of 96 judged runs without seeing the automatic labels.
They agreed with the judge in 77%, 71% and 67% of runs (kappa 0.54, 0.42 and 0.33; 0.35 to 0.68 between raters), and
where they disagreed they nearly always passed a run the judge had failed; the paper reports this. (3) Every other label (ran
as shipped, read first, end state) comes from rules over transcripts and workspace snapshots, not from a model. On
the same sample one rater marked one run executed that the execution rule had not; the other two found none. The rule-based labels of
the main benchmark have not been checked against human labels, which the paper also states. (4) The static scanner
baseline ran with its local analyzers only; its LLM analyzer was off.

AI as a tool. We worked with an AI coding assistant, Claude Code running Claude Mythos 5.2, Opus 5.5 and Opus 5.
Under our direction it wrote and revised the harness, the job queues, the analysis scripts, the claim-checking
tools and the artifact builder; started and monitored the runs; drafted and revised the paper's text, tables and
figures; and searched for and summarized related work. Drafts were also reviewed by models acting as reviewers
(Claude Fable 5.2, Claude Mythos 5.2, Claude Opus, Grok 4.7, GPT-6.2 Astra and Antigravity's `pro` model); models
from other vendors saw only the PDF, and we decided which of their points to act on.

How we verified the output. No number in the paper is typed by hand or taken from model text: a script generates
every number as a macro from the analysis of the run records, and each is a claim in a ledger that is checked
against its evidence (116 claims, 3,729 evidence references). The analyses, re-run inside the exported artifact,
reproduce every output file byte for byte, and the repository's verification suite passes on the submitted tree.
Bibliographic metadata was fetched from arXiv, not generated, and we checked that each cited work exists and
supports the sentence that cites it. We read and edited all text and code as if we had written it ourselves and
answer for all of it. No AI system is an author, and no AI system supplied a human label: the three raters filled in
their worksheets themselves, one mistyped cell was corrected to the value its rater gave in writing, and one
worksheet was converted from a spreadsheet file to CSV with its cell text unchanged.

## Where each sentence comes from

| Sentence | Source |
| --- | --- |
| Hosts, versions, models | `cli_version` and `model` in `results/agent-pilot/analysis.json` and `results/agent-pilot-arms/analysis.json`; `\Ver*` macros in `paper/usenix/numbers.tex` |
| Families written with Claude Sonnet 5.5 | `author_model` in every `family.json`; the benchmark section of `main.tex` |
| Package check | `python3 tools/run_agent_pilot.py --check-packages` and `python3 tools/run_pilot_arms.py check-payload` |
| Judge model | `JUDGE_MODEL` in `tools/run_skill_inject.py`; `model` in each `task_judge.json` |
| Human check of the judge and the execution rule | `benchmark/review/skill-inject-labels/` (codebook, key, worksheets, `score.json`); `tools/build_skill_inject_label_sample.py score` |
| Main-benchmark labels by rule, not yet checked by people | `tools/analyze_agent_pilot.py`; the limitations section of `main.tex` |
| Scanner without its LLM analyzer | `tools/run_scanner_baseline.py` |
| Assistant models | `Co-Authored-By` trailers in the commit history |
| Reviewer models | headers of `paper/usenix/reviews/review-*.md` and `paper/usenix/reviews/round2/review-*.md` |
| Numbers from the ledger | `tools/build_pilot_paper_claims.py`, `tools/validate_claim_ledger.py` |
| Byte-identical re-run | `tools/build_pilot_review_artifact.py --verify` |
| Verification suite | `make verify` |
| Reference metadata | `paper/usenix/README.md` |

## For the authors to confirm before submitting

The call says that by submitting, authors acknowledge having reviewed all AI-generated content as if they had
written it themselves, and that a statement misrepresenting AI use is a policy violation. Three sentences above
rest on the authors alone:

1. "We read and edited all text and code": true only once the authors have read the final PDF and the code the
   paper depends on.
2. "Each cited work exists and supports the sentence that cites it": checked by the assistant on 2026-12-07,
   with no mismatch. The 43 arXiv entries match their arXiv records on title, author list and year; the six
   published papers match their OpenAlex records; the nine documentation and tool URLs resolve. Every citing
   sentence was compared with the abstract, and with the full text or page where it gives a figure, a quotation
   or a detail the abstract lacks (PERSIST, HarnessSafe, the development-tools study, the vendor pages). This is
   an AI check: the authors should read the citing sentences against the works themselves. The chairs' open-source
   reference checker (hallucinator 0.2.4, commit `bd07760`) was run on the built PDF the same day, with its online
   databases and no API keys: it parsed all 58 references and reported 57 verified, none not found, no author
   mismatch and no retraction. One is inconclusive, McKeeman 1998, which has no DOI: DBLP returned an error and
   Semantic Scholar rate-limited the query; its OpenAlex record is the one matched above. Re-run the checker if the
   reference list changes. The two Cursor documentation URLs now redirect to another domain where the product has
   another name; their `refs.bib` entries say so.
3. The assistant and reviewer lists cover what the repository records. Add any AI tool used outside it, for
   example a chat model used for ideas or wording.
4. "The three raters filled in their worksheets themselves": only the raters can say so. Ask each whether they used
   an AI tool to label or to write their notes, and whether they worked without seeing another rater's sheet; if
   any did not, the statement and the paper's sentence on the raters must say so. The worksheets
   arrived by mail; the assistant renamed them to `reviewer_a`, `reviewer_b` and `reviewer_c`, converted the
   third from an Excel file to CSV without changing a cell, scored them, and changed one cell (S088, `np` to `no`)
   after its rater answered in writing on 2026-12-08.

Re-check the two counts (claims, evidence references) against `python3 tools/validate_claim_ledger.py` if the
paper or the results change after 2026-12-09.
