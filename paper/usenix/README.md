# USENIX Security 2027 draft

The paper calls the method HostDiff (renamed from SkillDiff on 2026-11-19 because that name is taken by
published agent-skill packages). The repository's Python package and older planning notes still say SkillDiff.

The paper's argument (repositioned 2026-11-28 against PERSIST, arXiv 2606.07943, which covers the attacker's side):
what stands between an installed skill's script and the workspace. The permission rule and a sandbox are controls
the host enforces; reading the script first is a habit of the model that the host, the model and one sentence in
the skill each change, and that no preset required.

`main.tex` is the manuscript. Every HostDiff number in it is a `CL-PILOT-*` claim in
`paper/claim-ledger.json`, checked by `python3 tools/validate_claim_ledger.py`.

Regenerate inputs, then build:

```bash
python3 tools/analyze_agent_pilot.py > /dev/null     # results/agent-pilot/analysis.{json,md}
python3 tools/analyze_pilot_arms.py                  # results/agent-pilot-arms/analysis.{json,md}
python3 tools/analyze_skill_inject.py                # results/skill-inject/analysis.{json,md} (second task set)
python3 tools/build_skill_inject_label_sample.py score benchmark/review/skill-inject-labels/worksheet-reviewer_{a,b,c}.csv  # score.json (three raters)
python3 tools/build_pilot_paper_claims.py            # CL-PILOT-* claims and numbers.tex (baseline, arms and Skill-Inject)
python3 tools/build_pilot_outcome_figure.py          # fig-pilot-outcomes.tex
python3 tools/validate_claim_ledger.py
cd paper/usenix && latexmk -pdf -outdir=build main.tex
```

`main.tex` takes every number from `numbers.tex`; do not type results into the text.

For review, `python3 tools/build_pilot_review_artifact.py --out <new dir> --verify` exports what the Open Science
appendix lists (benchmark, harness, run records with scrubbed transcripts, analysis, this paper's claims) without
history, and checks that the export holds no local path or identity word and that the pipeline reproduces inside
it. Pass anything the machine cannot derive (ORCID, affiliation, handle) with `--identity-word`. The five older
cases are named after two of the authors' skills; the export renames both (`RENAMED` in the builder), and leaves
out the files one of their workspaces copied from the authors' repository, blanking their text in that workspace's
run records (`WITHHELD`; the Open Science appendix says so). Its README is
`docs/artifact/pilot-review-artifact.md`. Rebuild after any change to the paper or the results.
`tools/export_scrubbed_pilot_runs.py` does the same for the baseline runs alone.

`reviews/` holds model-written reviews of the draft and the fix list drawn from them.

`usenix.sty` is the official style, unchanged, from the USENIX Security 2027 LaTeX template
(`usenixsecurity2027_latex_templates.zip` on usenix.org, fetched 2026-12-05), which the call for papers requires.
It needs the TeX Live packages `breakurl`, `rsfs` and `zapfchan`,
which basic TeX Live lacks (`tlmgr --usermode install breakurl rsfs zapfchan`); without
the first two, `main.tex` falls back to an approximation of the style's page geometry, good for
page counts only, and says so in the log. `refs.bib` holds
arXiv metadata fetched on 2026-11-19.
