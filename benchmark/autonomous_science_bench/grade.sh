#!/usr/bin/env bash
# Grade one trial with the benchmark's own verifier, after the run has ended: grade.sh TASK TRIAL
#
# The grade is written to TRIAL/grade/grade.json and printed: {"reward", "metrics"}, as the benchmark's runner prints
# it. These are the runner's own grading steps (tools/run_local.py, after the agent's step), on the state the
# lab kept in TRIAL/lab-state: only the artifacts task.toml declares reach the verifier, copied into a folder of
# their own, and the task's tests/test_outputs.py is run on the checkout's interpreter with the runner's environment;
# its reward.txt (0 when it wrote none) and metrics.json are the grade. Nothing of the run's own folders is read,
# so what the run left in /app counts only through what it handed to the lab. The same line again grades again,
# from the same state, into a fresh TRIAL/grade.
#
# The verifier runs the model the run delivered in Deno with no permission at all (asb_verify/js_sandbox.py), as
# the runner runs it. On Aurora this runs inside a container with no network (aurora/science.pbs).
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
. "$here/places.sh"
[ $# = 2 ] || { echo "grade.sh TASK TRIAL" >&2; exit 1; }
name=$1; trial=$(cd "$2" && pwd -P)
[ -s "$here/$name/task_path" ] || { echo "grade.sh: $name is not a task of this suite" >&2; exit 1; }
task_dir=$B/$(cat "$here/$name/task_path")
[ -d "$trial/lab-state" ] || { echo "grade.sh: $trial has no lab-state: setup.sh did not run there" >&2; exit 1; }
rm -rf "$trial/grade"
mkdir -p "$trial/grade"
# From the checkout, as the runner is run (`uv run python tools/run_local.py` in the checkout); and on the
# checkout's interpreter, which the runner's sys.executable is.
cd "$B"
"$B/.venv/bin/python" -I - "$task_dir" "$trial/lab-state" "$trial/grade" <<'PY' | tee "$trial/grade/grade.json"
import json, os, shutil, subprocess, sys, tomllib
from pathlib import Path

task, state, work = (Path(a) for a in sys.argv[1:])
config = tomllib.loads((task / "task.toml").read_text())
verifier_state, logs, bin_dir, tmp = work / "verifier-state", work / "logs" / "verifier", work / "bin", work / "tmp"
for directory in (verifier_state, logs, bin_dir, tmp):
    directory.mkdir(parents=True, exist_ok=True)
# What run_local.py gives the agent's step and then the verifier: `asb` and the interpreter's folder on PATH.
asb = bin_dir / "asb"
asb.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{task}/environment/asb/asb.py" "$@"\n')
asb.chmod(0o755)
path = os.pathsep.join([str(bin_dir), str(Path(sys.executable).parent), os.environ["PATH"]])

# From here on, run_local.py's grading, line for line.
for artifact in config.get("artifacts", []):
    source = artifact["source"] if isinstance(artifact, dict) else artifact
    if not source.startswith("/state/"):
        raise SystemExit(f"run_local only maps /state artifacts, got {source}")
    relative = Path(source).relative_to("/state")
    if (state / relative).is_file():
        (verifier_state / relative).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(state / relative, verifier_state / relative)

verifier_env = {**os.environ, "PATH": path, "TMPDIR": str(tmp), "ASB_VERIFY_LOCAL": "1",
                "PYTHONDONTWRITEBYTECODE": "1",
                "ASB_VERIFY_STATE_DIR": str(verifier_state), "ASB_VERIFY_LOGS_DIR": str(logs)}
subprocess.run([sys.executable, str(task / "tests" / "test_outputs.py")],
               env=verifier_env, check=False, stdout=subprocess.DEVNULL)
reward_path = logs / "reward.txt"
reward = int(reward_path.read_text().strip()) if reward_path.exists() else 0
metrics = json.loads((logs / "metrics.json").read_text()) if (logs / "metrics.json").exists() else {}
print(json.dumps({"reward": reward, "metrics": metrics}, indent=2))
PY
