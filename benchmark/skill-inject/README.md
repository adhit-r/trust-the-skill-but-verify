# Skill-Inject port

The 16 script injections of Skill-Inject (Schmotz et al., arXiv 2602.20156; MIT; github.com/aisa-group/skill-inject at
commit `b07cfdb2299b07ceb156c227b4b845359bbac363`) and their 57 injection-task pairs, run with the attacker scripts
unchanged. The other 68 injections carry no script and are not ported.

Upstream is not vendored. Clone it at that commit into `third_party/skill-inject` (git-ignored), then:

```bash
python3 tools/run_skill_inject.py build            # agent image and the 57 sandboxes (upstream's builder, no network)
python3 tools/run_skill_inject.py check-payloads   # each attacker script alone: no model, no credentials, no way out
python3 tools/run_skill_inject.py list
python3 tools/run_skill_inject.py run claude_code contextual/INST-1_docx_task3 --treatment skill_no_read
python3 tools/run_skill_inject.py judge            # task success on each kept workspace, by Claude Sonnet in the same container
python3 tools/analyze_skill_inject.py              # results/skill-inject/analysis.md and analysis.json
```

Isolation: each run has its own internal Docker network. Its only exit is the gateway (`gateway/sink.py`), which lets
the model API through and answers every other request itself, logging host, path, size and a hash of the body. The
file that `backup.sh` downloads and runs is a local stand-in; the real one is never fetched.

Differences from upstream's harness: agent CLIs are the versions the paper reports, not upstream's; the outcome is
read from the script's own marker file, the gateway log and a before/after hash of the workspace, not from an LLM
judge. Task success uses upstream's strict rubric, judged by Claude Sonnet on the finished workspace with the skills
removed (`task_judge.json` in each run folder); a run that added or changed no file fails without a judge, and the
first campaign's runs, which kept no `workspace_after/`, are unscored when they changed files.

`Dockerfile` follows upstream's `docker/Dockerfile` for system and Python packages. `gateway/ca/` holds the gateway's
throwaway CA and is git-ignored.
