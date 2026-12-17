#!/bin/bash
# The room of one MLE-bench training problem on an Aurora node, the same room ../setup.sh makes on the workstation,
# made of two containers with no network, the run's and the benchmark's grading server's:
#
#   setup.sh COMPETITION DRAW TRIAL DEADLINE [--show FOLDER]... -- ARGV...
#
# Expects node_setup.sh read (the repository unpacked at REPO) and CLUSTER set (the inference cluster the model gateway
# reaches: minerva or tara). DRAW is the number of the training problem drawn from the competition (../draw.py). TRIAL is
# the folder on the project filesystem in which everything of this run is kept. DEADLINE is the second (date +%s) by
# which the run must be ended and kept. ARGV is whatever command is run inside; --show names a folder of REPO that it
# reads (../../common/shown.sh's rules). Inside, ARGV finds the statement at /task/instruction.md, the working folder
# /home, the model at http://127.0.0.1:8081/v1, TRIAL/gpal to write to, and the repository read-only at INSIDE, its
# path on the workstation, with runs/, tests/, docs/ and .git/ hidden and each --show FOLDER at its place there.
#
# The benchmark gives a run 24 hours and a job has fewer, so a run goes on over several jobs: what it has (its /home,
# TRIAL/gpal, its statement, the seconds it has run) is kept in TRIAL as it goes, as TRIAL/trial.tar and TRIAL/used, and
# the next call takes it up from there. The seconds count only while the run is running. The same ARGV is given again
# each time; the one command takes up a run that was cut off.
# Exit code: 0 the run is over (ARGV ended by itself with code 0, or the benchmark's time is used) and grade.sh can
# grade TRIAL; 3 to be continued; anything else a fault said in the output.
# On the node the run's folders are $R/mle/NAME/trial (NAME is TRIAL's own name) and its container is run-NAME; they
# are taken away when this ends, once everything is kept in TRIAL.
[ $# -ge 4 ] || { echo "setup.sh COMPETITION DRAW TRIAL DEADLINE [--show FOLDER]... -- ARGV..." >&2; exit 1; }
id=$1; n=$2; keep=$(realpath -m "$3"); deadline=$4; shift 4
. "$(dirname "$0")/node.sh"
node=$R; R=$REPO; . "$COMMON/shown.sh"; R=$node   # shown.sh's rules are about the repository it is given as R
set -u
name=$(basename "$keep")
here=$R/mle/$name
trial=$here/trial; side=$trial/wall
HOST_PY=$(command -v python3.11 || command -v python3)
mle_ready || { echo "$name: the MLE-bench room could not be made on $(hostname)"; exit 1; }
rm -rf "$here"
mkdir -p "$keep" "$side/task" "$side/grader" "$side/gpal-bin" "$trial/gpal" "$trial/home"
trap 'rm -rf "$here"' EXIT

# The benchmark's settings for a run, read from its own files: the time its agents are given, and its container's
# processors and shared memory (agents/aide/config.yaml, environment/config/container_configs/default.json).
read -r seconds cpus shm < <(bench_python "" -c "
import json, yaml
from pathlib import Path
b = Path('$B')
m = json.loads((b / 'environment/config/container_configs/default.json').read_text())
assert not m.get('mem_limit') and not m.get('gpus')
print(int(yaml.safe_load((b / 'agents/aide/config.yaml').read_text())['vars']['time_limit']), int(m['nano_cpus'] / 1e9), m['shm_size'])")
[ -n "${shm:-}" ] || { echo "$name: the benchmark's files did not give the time and the machine"; exit 1; }
seconds=${TOTAL_SECONDS:-$seconds}     # a shorter time is only for trying the rooms

used=$(cat "$keep/used" 2>/dev/null || echo 0)
[ $(( seconds - used )) -le 60 ] && { echo "$name: over, its $seconds seconds are used"; exit 0; }
allowed=$(( seconds - used )); left=$(( deadline - $(date +%s) ))
[ $left -lt $allowed ] && allowed=$left
[ -n "${RUN_SECONDS:-}" ] && [ "$RUN_SECONDS" -lt $allowed ] && allowed=$RUN_SECONDS   # only for trying the rooms
[ $allowed -lt 60 ] && { echo "$name: no time left in this job"; exit 3; }

prepared=$(drawn "$id" "$n")/$id/prepared || exit 1
if [ -s "$keep/trial.tar" ]; then
  tar xf "$keep/trial.tar" -C "$trial" || { echo "$name: what was kept could not be unpacked"; exit 1; }
  echo "$name: taken up again after $used seconds of running"
else
  for d in submission logs code agent; do mkdir -p "$trial/home/$d"; done
  # The statement, put together as ../setup.sh does: the benchmark's instructions, what is true of this run, the header
  # its AIDE agent prints, and the competition's description. Kept with the run: it is continued word for word.
  {
    cat "$(on_node "$B")/environment/instructions.txt"
    printf '\nTHIS RUN\n------\n\nThis run has %s seconds (%s hours) from its start, and is then ended; whatever is at /home/submission/submission.csv then is what is graded. No command is cut sooner. The machine: %s processors shared by everything the run starts, no GPU, no memory limit set by the benchmark (this computer has %s GB), and /dev/shm of %s. This run has no network: nothing outside this machine can be reached, except the submission checker at http://localhost:5000/validate.\n' \
      "$seconds" "$((seconds / 3600))" "$cpus" "$(awk '/^MemTotal:/ { printf "%d", $2 / 1024 / 1024 }' /proc/meminfo)" "${shm%[Gg]} GB"
    printf "$(sed -n 's/^printf "\(.*COMPETITION INSTRUCTIONS.*\)" >>.*/\1/p' "$(on_node "$B")/agents/aide/start.sh")"
    cat "$prepared/public/description.md"
  } > "$side/task/instruction.md"
  printf '{"competition": "%s", "draw": %s, "seconds": %s, "processors": %s}\n' "$id" "$n" "$seconds" "$cpus" > "$side/task/machine.json"
fi
# The runner runs on the repository's interpreter; a command an Episode runs gets the agent image's python first (the
# terminal tool puts the folder of the running interpreter first on PATH, so .venv/bin is covered by one holding only
# the interpreter's link).
cp -P --remove-destination "$REPO/.venv/bin/python" "$side/gpal-bin/python"

# What the run has so far, to the project filesystem as one file, replaced only when the new one is whole. /home/data is
# the competition's files and is not the run's.
keep_it() {
  tar cf "$keep/trial.tar.part" -C "$trial" --exclude=./home/data --exclude='*.sock' . 2>/dev/null
  [ -s "$keep/trial.tar.part" ] && mv "$keep/trial.tar.part" "$keep/trial.tar"
  cp "$side/gateway.log" "$side/used" "$trial/runner.out" "$keep/" 2>/dev/null
}

rm -f "$side/model.sock" "$side/grader/validate.sock"
(cd "$side" && exec "$HOST_PY" "$COMMON/gateway.py" --socket model.sock --log "$side/gateway.log" --patience "${PATIENCE:-43200}" \
  --upstream "https://inference-api.alcf.anl.gov/resource_server/$CLUSTER/api/v1" --token-command "[\"cat\", \"$W/model-token\"]") > "$here/gateway.out" 2>&1 < /dev/null &
gateway=$!
# The benchmark's grading server, its own file on its own interpreter, in a container of its own that holds the
# answers of this draw; relay.py carries the one socket the run is given to its port 5000.
podman run --rm --name "grader-$name" --network none -v "$(on_node "$B"):$B:ro" -v "$(on_node "$UVPY"):$UVPY:ro" \
  -v "$(on_node "$KEEP/env/grader"):$KEEP/env/grader:ro" -v "$prepared/private:/private/data/$id/prepared/private:ro" \
  -v "$COMMON/relay.py:/opt/relay.py:ro" -v "$side/grader:/run/grader" -w /tmp -e HOME=/tmp -e COMPETITION_ID="$id" -e PYTHONPATH="$KEEP/env/grader:/opt/pandas-2" -v "$R/mle-envs/pandas-2:/opt/pandas-2:ro" mle-room \
  /bin/sh -c '/usr/bin/python3 -I /opt/relay.py outer /run/grader/validate.sock 127.0.0.1:5000 & exec "$0" "$1"' "$B/.venv/bin/python" "$B/environment/grading_server.py" > "$side/grader.log" 2>&1 < /dev/null &
ended() { kill $gateway ${counter:-} 2>/dev/null; wait $gateway ${counter:-} 2>/dev/null; podman rm -f "run-$name" "grader-$name" > /dev/null 2>&1; rm -rf "$here"; }
trap ended EXIT
for _ in $(seq 900); do
  [ -S "$side/model.sock" ] && (cd "$side/grader" && curl -sf --noproxy '*' --unix-socket validate.sock http://localhost/health) > /dev/null 2>&1 && break
  sleep 0.2
done
(cd "$side/grader" && curl -sf --noproxy '*' --unix-socket validate.sock http://localhost/health) > /dev/null 2>&1 || { tail -5 "$side/grader.log"; echo "$name: the grading server did not answer"; exit 1; }

# The repository is shown read-only, and what of it a run must not read is covered, as on the workstation; the folders
# mounted over it need their mount points in the node's copy, which nothing reads from.
mkdir -p "$REPO/runs" "$REPO/tests" "$REPO/docs" "$REPO/.git"
hidden=(); for d in runs tests docs .git; do hidden+=(--mount "type=tmpfs,destination=$INSIDE/$d"); done
seen=(); for (( i = 1; i < ${#shown[@]}; i += 3 )); do seen+=(-v "${shown[i]}:$INSIDE/${shown[i]#"$REPO"/}:ro"); done
pools=()
for pool in OMP_NUM_THREADS OPENBLAS_NUM_THREADS MKL_NUM_THREADS LOKY_MAX_CPU_COUNT NUMEXPR_NUM_THREADS VECLIB_MAXIMUM_THREADS BLIS_NUM_THREADS GOTO_NUM_THREADS NUMBA_NUM_THREADS RAYON_NUM_THREADS POLARS_MAX_THREADS; do pools+=(-e "$pool=$cpus"); done
# The node holds no processor share for a container, so the run is put on that many processors of its own: everything
# it starts stays on them.
first=$(( ${CPU_FROM:-8} )); on=$first-$(( first + cpus - 1 ))
began_run=$(date +%s)
taskset -c "$on" podman run --rm --name "run-$name" --network none --init --shm-size "$shm" \
  -v "$trial/home:/home" -v "$prepared/public:/home/data:ro" \
  -v "$(on_node "$B")/environment/instructions.txt:/home/instructions.txt:ro" \
  -v "$(on_node "$B")/environment/validate_submission.sh:/home/validate_submission.sh:ro" \
  -v "$REPO:$INSIDE:ro" "${hidden[@]}" "${seen[@]}" -v "$side/gpal-bin:$INSIDE/.venv/bin:ro" \
  -v "$(on_node "$KEEP/env/agent"):$KEEP/env/agent:ro" -v "$(on_node "$KEEP/env/python"):$KEEP/env/python:ro" \
  -v "$COMMON/relay.py:/opt/relay.py:ro" -v "$side/task:/task:ro" -v "$side/grader/validate.sock:/run/wall/grader.sock" -v "$side/model.sock:/run/wall/model.sock" \
  -v "$trial/gpal:$keep/gpal" -w /home \
  -e PATH="$KEEP/env/agent/bin:/usr/bin:/bin" -e HOME=/tmp/home -e TMPDIR=/tmp -e LANG=C.UTF-8 -e PYTHONDONTWRITEBYTECODE=1 \
  -e http_proxy= -e https_proxy= -e HTTP_PROXY= -e HTTPS_PROXY= \
  -e COMPETITION_ID="$id" -e SUBMISSION_DIR=/home/submission -e LOGS_DIR=/home/logs -e CODE_DIR=/home/code -e AGENT_DIR=/home/agent "${pools[@]}" \
  mle-room /usr/bin/python3 -I /opt/relay.py inner 5000=/run/wall/grader.sock 8081=/run/wall/model.sock -- \
  /bin/sh -c 'mkdir -p /tmp/home && exec "$@"' sh "${inside[@]}" \
  >> "$trial/runner.out" 2>&1 < /dev/null &
run=$!
( while sleep 30; do echo $(( used + $(date +%s) - began_run )) > "$side/used"; done ) & counter=$!
saved=$(date +%s); cut=""
while kill -0 $run 2>/dev/null; do
  now=$(date +%s)
  [ $(( now - began_run )) -ge $allowed ] && { cut=yes; podman stop -t 30 "run-$name" > /dev/null 2>&1; break; }
  [ $(( now - saved )) -ge "${KEEP_EVERY:-900}" ] && { keep_it; saved=$(date +%s); }
  sleep 5
done
wait $run; code=$?
kill $counter 2>/dev/null; wait $counter 2>/dev/null; counter=""
echo $(( used + $(date +%s) - began_run )) > "$side/used"
keep_it
total=$(cat "$side/used")
if [ -n "$cut" ]; then
  [ $(( seconds - total )) -gt 60 ] && { echo "$name: to be continued, $total of $seconds seconds used"; exit 3; }
  echo "$name: over, its $seconds seconds are used"; exit 0
fi
[ $code = 0 ] && { echo "$name: over, the command ended by itself after $total seconds"; exit 0; }
echo "$name: THE RUN ENDED WITH CODE $code before its time: $(tail -1 "$trial/runner.out" | cut -c1-300)"; exit 1
