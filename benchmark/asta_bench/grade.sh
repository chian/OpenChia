#!/usr/bin/env bash
# Grade what an AstaBench run left, with the task's own scorer, outside every wall, after the run: grade.sh TRIAL
#
# TRIAL is a folder setup.sh made (or a run made elsewhere with the same shape: TRIAL/logs holding the one log of
# the harness's run, as Aurora's aurora/setup.sh leaves it). setup.sh runs the harness with --no-score, so each
# sample's answer is in the log and nothing is scored. This scores it as Inspect's own `inspect score LOG --action
# overwrite` does (inspect_ai/_cli/score.py, score: read the log, resolve_scorers from the log's own task file and
# the scorers and options it records, score_async, write the log), so the scorer and its options are the ones the
# task was loaded with. Everything goes to TRIAL/grade, made afresh each time (a judge is a model, so the same answer
# graded twice need not get the same grade); the log of the run is only read:
#   TRIAL/grade/<the log's name>  the scored log, which is what the benchmark takes;
#   TRIAL/grade/score.json        for each sample its id, any error, its scores and the answer scored; the task's
#                                 metrics; never a target;
#   and, when the log holds every sample of the task, the two files a submission has beside the log, made with the
#   benchmark's own commands: eval_config.json (`astabench eval --config-only`) and the scores (`astabench score`).
#   A submission is then: tar czf NAME.tar.gz -C TRIAL/grade .
# A task whose folder here holds graded_in_the_run was scored by the harness in the run (that file says why); its
# scores are taken as the run made them.
set -uo pipefail
. "$(dirname "${BASH_SOURCE[0]}")/places.sh"
[ $# -eq 1 ] || { echo "grade.sh TRIAL" >&2; exit 1; }
trial=$(cd "$1" && pwd -P) || exit 1
logs=("$trial"/logs/*.eval)
[ -e "${logs[0]}" ] && [ ${#logs[@]} -eq 1 ] || { echo "grade.sh: $trial/logs holds ${#logs[@]} logs; one run of the harness leaves one" >&2; exit 1; }
log=${logs[0]}
. "$SUITE/harness.sh"
[ -x "$HARNESS/bin/python" ] || { echo "grade.sh: no harness's environment at $HARNESS: run $SUITE/env.sh first" >&2; exit 1; }
# The task file the log names, here: a log made on another machine names that machine's checkout, and the same file
# of this one is used only when this checkout is at the commit the log records for it.
read -r task file < <("$HARNESS/bin/python" -I - "$log" "$CHECKOUT" <<'PY'
import sys
from pathlib import Path
from inspect_ai.log import read_eval_log
log, checkout = read_eval_log(sys.argv[1], header_only=True), Path(sys.argv[2])
named = Path(log.eval.task_file)
if not named.is_file():
    part = str(named).partition("astabench/evals/")[2]
    named = checkout / "astabench" / "evals" / part
print(log.eval.task, named)
PY
)
bench=$(benchmark_of "$file")
[ -n "$bench" ] && [ -f "$bench/keys.sh" ] && . "$bench/keys.sh"
in_run=0; [ -n "$bench" ] && [ -f "$bench/graded_in_the_run" ] && in_run=1
grade=$trial/grade
rm -rf "$grade"; mkdir -p "$grade"
export LITELLM_LOCAL_MODEL_COST_MAP=True
# Inspect writes nothing of its own into the folder it is started in; the scorer's helpers may, so it is grade/. Not
# isolated (-I): a judge's package may be put ahead of the locked one on PYTHONPATH (a benchmark's keys.sh).
(cd "$grade" && "$HARNESS/bin/python" - "$log" "$grade/$(basename "$log")" "$file" "$in_run" "$CHECKOUT" <<'PY'
import anyio, json, os, subprocess, sys
from pathlib import Path
from inspect_ai._eval.context import init_eval_context
from inspect_ai._eval.score import resolve_scorers, score_async
from inspect_ai._util.module import load_module
from inspect_ai._util.platform import platform_init
from inspect_ai.log import read_eval_log, read_eval_log_sample_summaries, write_eval_log

source, out, file, in_run, checkout = sys.argv[1], Path(sys.argv[2]), sys.argv[3], sys.argv[4] == "1", sys.argv[5]


async def scored():
    platform_init()
    init_eval_context("warning", None, log_refusals=True)
    log = read_eval_log(source)
    recorded = log.eval.task_file
    if recorded != file:
        revision = (log.eval.revision.commit if log.eval.revision else "") or ""
        here = subprocess.run(["git", "-C", checkout, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        if not here.startswith(revision) or not revision:
            sys.exit(f"grade.sh: the log was made with {recorded} at commit {revision or 'unknown'}, and {checkout} is at "
                     f"{here}: its scorer would not be the one the task was loaded with; nothing was graded")
        log.eval.task_file = file
    # The task's file is loaded first, so its scorers are in the registry by the names the log records. Inspect's
    # own lookup means to do this when a name is not found, but does not reach it in this version: scorer_from_spec
    # (inspect_ai/_eval/loader.py) falls back to load_module(task_path) on a ValueError, and registry_create
    # (inspect_ai/_util/registry.py) raises a LookupError, so `inspect score` itself fails with "score_litqa2 was not
    # found in the registry".
    load_module(Path(file))
    if not log.results:
        sys.exit(f"grade.sh: the harness's run did not end (the log says {log.status}); take it up with the same "
                 "setup.sh line first; nothing was graded")
    scorers = resolve_scorers(log)
    if not scorers:
        sys.exit("grade.sh: the log records no scorer of its task; nothing was graded")
    log = await score_async(log=log, scorers=scorers, metrics=None, action="overwrite", copy=False)
    log.eval.task_file = recorded
    return log


log = read_eval_log(source) if in_run else anyio.run(scored)
write_eval_log(log, str(out))
secrets = [value for name, value in os.environ.items() if value and (name.endswith("_API_KEY") or name == "ASTA_TOOL_KEY")]


def said(text):
    # What the harness said of a sample that ended in an error, on one line, with no key in it.
    text = " ".join(str(text).split())[:300]
    for secret in secrets:
        text = text.replace(secret, "[key]")
    return text


samples = read_eval_log_sample_summaries(str(out))
made = {
    "task": log.eval.task, "log": str(out), "status": log.status, "graded_by": "the harness, in the run" if in_run else "grade.sh",
    "samples_in_the_task": log.eval.dataset.samples, "samples_in_the_log": len(samples),
    "metrics": {f"{s.name}/{m}": v.value for s in (log.results.scores if log.results else []) for m, v in s.metrics.items()},
    "samples": [{"id": str(s.id), "error": said(s.error) if s.error else None,
                 "scores": {name: score.value for name, score in (s.scores or {}).items()},
                 "answer": next((score.answer for score in (s.scores or {}).values()), None)} for s in samples],
}
(out.parent / "score.json").write_text(json.dumps(made, indent=2) + "\n", encoding="utf-8")
print(json.dumps({key: made[key] for key in ("task", "status", "samples_in_the_task", "samples_in_the_log", "metrics")}))
for row in made["samples"]:
    print(f"{row['id']}\t{'error: ' + row['error'] if row['error'] else json.dumps(row['scores'])}")
PY
) || exit 1
# A submission is one log a task with every sample of it; a part of a task is graded, and is no submission.
whole=$("$HARNESS/bin/python" -I -c 'import json, sys; d = json.load(open(sys.argv[1])); print(int(d["samples_in_the_log"] == d["samples_in_the_task"]))' "$grade/score.json")
[ "$whole" = 1 ] || exit 0
split=validation; case $task in *_test) split=test ;; esac
astabench() { (cd "$grade" && "$HARNESS/bin/python" -c 'import sys; from astabench.cli import cli; sys.exit(cli())' "$@"); }
# The benchmark's command line is called as its entry point calls it: run as a module it does nothing.
astabench eval --config-only --log-dir "$grade" --config-path "$CHECKOUT/astabench/config/v1.0.0.yml" --split "$split" --ignore-git >> "$grade/submission.out" 2>&1
astabench score "$grade" >> "$grade/submission.out" 2>&1
[ -f "$grade/eval_config.json" ] && echo "eval_config.json: made" || echo "eval_config.json: NOT made (see $grade/submission.out)"
ls "$grade"/*scores*.json > /dev/null 2>&1 && echo "the scores: made" || echo "the scores: NOT made (see $grade/submission.out)"
