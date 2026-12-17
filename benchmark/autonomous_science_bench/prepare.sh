# What a start of one task needs before any wall is made, on any machine. Read with `.` by setup.sh and
# aurora/setup.sh, which set
#   here          this suite's folder
#   checkout      the benchmark's checkout, where this machine holds it
#   name, trial   the task's folder in this suite, and the trial's folder
#   host_python   a Python of 3.11 or later
# It leaves task_dir (the task's folder in the checkout), side (TRIAL/wall, the room's own files), the task's
# allowance in seconds and its machine (cpus, memory_mb, gpus), and THREAD_POOLS; and it makes
#   TRIAL/app        the task's working folder, staged once as the benchmark stages it, so a run taken up keeps it
#   TRIAL/lab-state  the lab's state: everything the lab has recorded, kept after the run for grade.sh
#   TRIAL/gpal       the folder the command run in the room writes to
#   TRIAL/wall/task  the statement and the machine, read by the run at /task
[ -s "$here/$name/task_path" ] || { echo "$(basename "$0"): $name is not a task of this suite (no $here/$name/task_path)" >&2; exit 1; }
task_dir=$checkout/$(cat "$here/$name/task_path")
[ -s "$task_dir/task.toml" ] || { echo "$(basename "$0"): the benchmark's checkout has no $task_dir/task.toml" >&2; exit 1; }
side=$trial/wall

# The task's own allowance and machine, from its task.toml, never written down a second time.
read -r allowance cpus memory_mb gpus < <("$host_python" -I -c '
import sys, tomllib
task = tomllib.load(open(sys.argv[1], "rb"))
machine = task["environment"]
print(int(task["agent"]["timeout_sec"]), int(machine["cpus"]), int(machine["memory_mb"]), int(machine.get("gpus", 0)))
' "$task_dir/task.toml")
if [ -z "${gpus:-}" ]; then echo "$(basename "$0"): $task_dir/task.toml does not give the time, processors and memory" >&2; exit 1; fi
if [ "$gpus" != 0 ]; then echo "$(basename "$0"): the task asks for $gpus GPU and this room gives none" >&2; exit 1; fi

mkdir -p "$trial/app" "$trial/lab-state" "$trial/gpal" "$side/task" "$side/bin" "$side/lab"
# /app as the benchmark's image makes it (environment/Dockerfile: COPY MODEL_FORMAT.md model_template.js and data/
# to /app) and as its runner stages it (tools/run_local.py, stage_app). Only on the first start: a run that is taken
# up keeps what it wrote there.
if ! [ -d "$trial/app/data" ]; then
  cp -r "$task_dir/environment/data" "$trial/app/data"
  for file in MODEL_FORMAT.md model_template.js; do
    if [ -f "$task_dir/environment/$file" ]; then cp "$task_dir/environment/$file" "$trial/app/$file"; fi
  done
fi
# The lab's client, as the image puts it on PATH.
printf '#!/bin/sh\nexec python3 /opt/asb/asb.py "$@"\n' > "$side/bin/asb"
chmod 755 "$side/bin/asb"

# The rules of the run that the task's statement does not carry. The statement itself says the time, what can be
# ordered and what passes. The machine the benchmark gives the task is in its settings alone, and the room holds
# the run to it; and the room gives no network, where the benchmark's own machine has one. Both are said after the
# benchmark's words, so the root is told the rules it runs under and finds none of them by failing.
cp "$task_dir/instruction.md" "$side/task/instruction.md"
printf '{"seconds": %s, "processors": %s, "memory_mb": %s, "gpus": %s}\n' "$allowance" "$cpus" "$memory_mb" "$gpus" > "$side/task/machine.json"
printf '\n\nThe machine this run has, as the benchmark sets it for this task: %s processors and %s MB of memory, shared by everything the run starts, and no GPU. A command that takes more memory than that is ended. This run has no network: nothing outside the machine can be reached except the lab, through the `asb` command.\n' \
  "$cpus" "$memory_mb" >> "$side/task/instruction.md"

# The thread pools of the usual libraries are told the machine's processors, as a container's CPU count would tell
# them. It is not a limit on what an Episode may choose: a command can set any of these for itself.
THREAD_POOLS=(OMP_NUM_THREADS OPENBLAS_NUM_THREADS MKL_NUM_THREADS LOKY_MAX_CPU_COUNT NUMEXPR_NUM_THREADS
              VECLIB_MAXIMUM_THREADS BLIS_NUM_THREADS GOTO_NUM_THREADS NUMBA_NUM_THREADS RAYON_NUM_THREADS
              POLARS_MAX_THREADS)
