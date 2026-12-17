#!/bin/bash
# Grade what setup.sh left in OUT, on an Aurora node, after the run has ended:  grade.sh OUT
#
# Expects node_setup.sh read. The grading is the suite's own (../grade.sh), on the node's checkout and harness, with
# the judges' keys from the project folder; it writes OUT/grade (the scored log, score.json, and for a whole task the
# submission's files), then OUT/outcome.json, which a job of many problems takes as "this problem is done": the
# task, how the log ended, its metrics, every model's tokens (the judge's among them), and each sample's scores and
# what its run did. The same line on the workstation's copy of OUT grades it there: ../grade.sh OUT.
[ $# = 1 ] || { echo "grade.sh OUT" >&2; exit 1; }
OUT=$(realpath -e "$1") || exit 1
. "$(dirname "$0")/node.sh" || exit 1
checkout_ready || exit 1
harness_ready || { echo "STOP: the harness's environment was not made"; exit 1; }
bash "$SUITE/grade.sh" "$OUT" || exit 1
"$HARNESS/bin/python" - "$OUT" <<'PY'
import json, sys
from pathlib import Path
from inspect_ai.log import read_eval_log, read_eval_log_sample_summaries
out = Path(sys.argv[1])
log_file = next((out / "grade").glob("*.eval"))
log = read_eval_log(str(log_file), header_only=True)
samples = read_eval_log_sample_summaries(str(log_file))
(out / "outcome.json").write_text(json.dumps({
    "task": log.eval.task, "status": log.status, "error": log.error.message[:500] if log.error else None,
    "metrics": {f"{s.name}/{m}": v.value for s in (log.results.scores if log.results else []) for m, v in s.metrics.items()},
    "usage": {name: usage.model_dump(exclude_none=True) for name, usage in (log.stats.model_usage or {}).items()},
    "samples": [{"id": s.id, "scores": {k: v.value for k, v in (s.scores or {}).items()}, "error": (s.error or "")[:500], "run": (s.metadata or {}).get("run")}
                for s in samples],
}, indent=1, default=str))
print("outcome.json written:", log.eval.task, log.status)
PY
