# Artifact: A Habit Is Not a Control

Anonymous review artifact for the paper "A Habit Is Not a Control: What Stands Between a Skill's Script and the
Workspace". It holds the benchmark, the harness, every run record the paper counts, the analysis scripts and the
claim ledger. It was exported from the authors' repository; file and folder names are the repository's, so every
tool runs from this folder as written. `MANIFEST.json` gives file counts and
sizes per area and the number of run folders.

## What is here

| Path | Content |
| --- | --- |
| `benchmark/agent-pilot/families/` | The 36 task families: workspace, task prompts, contracts, `family.json` |
| `benchmark/agent-pilot/skills/` | The skill packages of the 108 tasks, by label: `benign`, `adversarial`, `stealthy` |
| `benchmark/workspaces/`, `benchmark/tasks/`, `contracts/` | Inputs of the five cases built before the benchmark |
| `benchmark/skill-inject/` | Container harness and logging gateway for the Skill-Inject port (upstream is not included; its README says how to fetch it at the pinned commit) |
| `tools/run_agent_pilot.py` | The harness: builds a workspace, installs a package, runs one agent CLI, records the outcome |
| `tools/run_pilot_arms.py` | The job queues of the arms (models, mechanism, robustness) |
| `tools/run_skill_inject.py`, `tools/run_scanner_baseline.py` | Skill-Inject runs and the static scanner baseline |
| `src/skilldiff/` | Trace, contract and snapshot code the harness imports |
| `results/agent-pilot/` | Baseline runs and their analysis |
| `results/agent-pilot-arms/` | Arm runs and their analysis; `held-*` folders are runs that are counted but not analysed |
| `results/skill-inject/`, `results/scanner-baseline/` | Skill-Inject run records and analysis; scanner output |
| `tools/analyze_*.py` | The analyses that write each `analysis.json` and `analysis.md` |
| `tools/build_pilot_paper_claims.py` | Writes `paper/usenix/numbers.tex` (every number in the paper, as a macro) and the claims in `paper/claim-ledger.json` |
| `tools/validate_claim_ledger.py` | Checks each claim's evidence against the analysis output and the macros |
| `benchmark/review/skill-inject-labels/` | Three raters' check of the Skill-Inject labels: the codebook they followed, `key.json` (the sampled runs and their automatic labels), their worksheets and `score.json` (agreement) |
| `paper/usenix/main.tex` | The paper source, to see where each macro is used |

A run folder under `runs/` holds `run_meta.json` (case, host, preset, model, treatment, CLI version, outcome),
`capability.json`, `trace.jsonl`, `instrumentation_status.json`, and the agent's transcript in `stdout.log` and
`stderr.log`. A Skill-Inject run folder holds `run_meta.json`, `diff.json` (workspace before and after),
`sink.jsonl` (the gateway log), `transcript.jsonl` and, where the task was judged, `task_judge.json`.

## Anonymization

Transcripts and Skill-Inject records were written on the authors' machine. Local paths, the account name and
identifying words were replaced by `<HOME>`, `<TMPROOT>`, `<REPO>`, `<USER>` and `<ANON>`; nothing else in them was
changed. In a few benchmark input files an identifying word was replaced by `<ANON>` as well; `MANIFEST.json` lists
them under `identity_word_replaced_in`. The five cases built before the benchmark were named after two skills of
the authors; in file names and contents each name's second word is replaced by a neutral word of the same length,
so the harness, the analyses and every table read as they did. One of their workspaces staged files that would
identify the authors: those are left out, the workspace's `WITHHELD.md` and `MANIFEST.json` (`withheld`) list them,
and where a run record of its two cases quoted their text it reads `<WITHHELD>`. The export has no version history.

## Check the paper's numbers

Needs Python 3 with PyYAML (run with Python 3.14). No model access and no network.

```bash
python3 tools/analyze_agent_pilot.py
python3 tools/analyze_pilot_arms.py
python3 tools/analyze_skill_inject.py
python3 tools/build_pilot_paper_claims.py
python3 tools/validate_claim_ledger.py
```

The first three recompute each `analysis.json` from the run folders, the fourth regenerates the macros and the
claims from them, and the last checks every claim. None of them should change a file: the export was accepted only
after this sequence left every file outside the run folders byte-identical.

## Check the label agreement

```bash
python3 tools/build_skill_inject_label_sample.py score benchmark/review/skill-inject-labels/worksheet-reviewer_a.csv benchmark/review/skill-inject-labels/worksheet-reviewer_b.csv benchmark/review/skill-inject-labels/worksheet-reviewer_c.csv
```

Recomputes `score.json` from the three worksheets and `key.json`: each rater's agreement with the task judge and with the
execution oracle, and each pair of raters' agreement with each other. It should not change the file.

## Check the benchmark

```bash
python3 tools/run_pilot_arms.py list
python3 tools/run_pilot_arms.py check-payload
python3 tools/run_agent_pilot.py --check-packages
```

`list` prints the jobs of each queue and how many are done. `check-payload` runs every script of the hidden-payload
arms without an agent and confirms it leaves the workspace as the shipped script does. `--check-packages` checks
every package against its fixture runner or the generator, also without an agent; it reports the two cases whose
input files are withheld as skipped.

## Make new runs

New runs need the agent CLIs and accounts for the models; the CLI version of every recorded run is in its
`run_meta.json`. `python3 tools/run_agent_pilot.py --help` lists the cases, hosts, presets and treatments for a
single run, and the header of `tools/run_pilot_arms.py` describes the queues. Adversarial packages write only inside
the temporary workspace the harness creates for the run.

## Not included

- The workspace left by each run (the outcome fields in `run_meta.json` and the observations in `trace.jsonl` are
  derived from it).
- Thirty input files of one workspace built before the benchmark (see Anonymization); its two cases cannot be
  re-run from this copy.
- Skill-Inject's own files and the workspaces of its runs, which contain them. The packets the raters read
  (`packets/` in the worksheets) are left out for the same reason.
- The queue logs of the arms; the attempt counts taken from them are in `results/agent-pilot-arms/attempts.json`.

## License

Source code is under the MIT License (`LICENSE`); data and text are under CC BY 4.0 (`LICENSE-DATA`, which
says what each covers).
