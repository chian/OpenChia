#!/usr/bin/env bash
# The room of one task of the Autonomous Science Bench on an Aurora compute node: aurora/setup.sh TASK TRIAL -- ARGV...
# The same step as ../setup.sh, with podman where that has bwrap and systemd-run: it starts the task's lab, runs
# ARGV in the task's room and stops the lab, and the lab's state stays in TRIAL/lab-state for ../grade.sh. It is
# started by science.pbs, after node_setup.sh, with these set:
#   SCIENCE   where the benchmark's tarball is unpacked: SCIENCE/repos/as-bench, SCIENCE/python
#   W         the project's folder, holding model-token
#   CLUSTER   the inference service's cluster (tara when not set)
#   HOST_PY   a Python of 3.11 or later on the node
# The repository is the unpacked tarball this file is in; the containers show it, the checkout and the Python at
# the paths places.sh says, so ARGV is the same line as on the other machine. There is no --show: the tarball holds
# no runs/, so nothing of it needs hiding but what is hidden below.
#
# Two containers with no network, of the image mle-room (node_setup.sh):
#  - the lab: the task's environment/lab at /service and TRIAL/lab-state at /state, as the benchmark's lab image
#    has them, the checkout's .venv, and one socket out, which the run reaches as 127.0.0.1:8080;
#  - the run: the repository (read-only, with tests/, docs/, benchmark/ and .git hidden), /app, TRIAL/gpal, the
#    statement at /task, the lab's client `asb`, the checkout's Python and deno, and the sockets to the lab and
#    to the model gateway, which runs on the node and holds the token outside. No answer is in it.
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
node_repo=$(cd "$here/../.." && pwd)
COMMON=$node_repo/benchmark/common
. "$here/places.sh"
[ $# -ge 4 ] && [ "$3" = -- ] || { echo "aurora/setup.sh TASK TRIAL -- ARGV..." >&2; exit 1; }
name=$1; trial=$(realpath -m "$2"); shift 3
checkout=$SCIENCE/repos/as-bench host_python=$HOST_PY
. "$here/prepare.sh"
[ -f "$side/started" ] || date +%s > "$side/started"
# .venv/bin covered by a folder holding the interpreter's link alone, for the reason ../setup.sh gives.
mkdir -p "$side/gpal-bin"
cp -P --remove-destination "$node_repo/.venv/bin/python" "$side/gpal-bin/python"
# The run is cut at the task's allowance; RUN_SECONDS, when it is set and shorter, only to see how a run behaves.
left=$allowance
if [ -n "${RUN_SECONDS:-}" ] && [ "$RUN_SECONDS" -lt "$allowance" ]; then left=$RUN_SECONDS; fi
echo "allowed: $allowance seconds, $cpus processors, $memory_mb MB; this run is cut at $left seconds"

rm -f "$side/model.sock" "$side/lab/lab.sock"
(cd "$side" && exec "$HOST_PY" "$COMMON/gateway.py" --socket model.sock --log "$side/gateway.log" --patience 43200 \
  --upstream "https://inference-api.alcf.anl.gov/resource_server/${CLUSTER:-tara}/api/v1" \
  --token-command "[\"cat\", \"$W/model-token\"]") > "$side/gateway.out" 2>&1 < /dev/null &
gateway=$!
# The lab as the benchmark's lab image runs it (environment/lab/Dockerfile: WORKDIR /service, python3 -m
# asb_lab.server with the campaign and /state), on the checkout's interpreter as run_local.py runs it.
podman run --rm --name lab --network none \
  -v "$SCIENCE/repos/as-bench/.venv:$B/.venv:ro" -v "$SCIENCE/python:$UVPY:ro" \
  -v "$task_dir/environment/lab:/service:ro" -v "$trial/lab-state:/state" \
  -v "$COMMON/relay.py:/opt/relay.py:ro" -v "$side/lab:/run/lab" \
  -w /service -e HOME=/tmp -e LANG=C.UTF-8 -e PYTHONDONTWRITEBYTECODE=1 mle-room \
  sh -c 'python3 -I /opt/relay.py outer /run/lab/lab.sock 127.0.0.1:8080 & exec "$0" -m asb_lab.server --campaign campaign/campaign.json --state-dir /state --host 127.0.0.1 --port 8080' \
  "$B/.venv/bin/python" > "$side/lab.log" 2>&1 < /dev/null &
ended() {
  code=$?
  kill $gateway 2>/dev/null || true
  podman rm -f run lab > /dev/null 2>&1 || true
  echo "$code" > "$side/exit"; date +%s > "$side/ended"
}
trap ended EXIT
healthy() { [ -S "$side/model.sock" ] && (cd "$side/lab" && curl -sf --noproxy '*' --unix-socket lab.sock http://localhost/health) > /dev/null 2>&1; }
for _ in $(seq 120); do healthy && break; sleep 1; done
if ! healthy; then echo "aurora/setup.sh: the lab or the model gateway did not start"; tail -n 5 "$side/lab.log" "$side/gateway.out"; exit 1; fi

# The memory is held where this node lets podman hold it; where it does not, it is only measured (science.pbs).
limit=(--memory "${memory_mb}m" --memory-swap "${memory_mb}m")
if podman run --rm "${limit[@]}" mle-room true > /dev/null 2>&1; then echo "the run is held to $memory_mb MB"
else limit=(); echo "this node holds no container to a memory: the run's memory is only measured"; fi
env_pools=(); for pool in "${THREAD_POOLS[@]}"; do env_pools+=(-e "$pool=$cpus"); done
hidden=(); for folder in tests docs benchmark .git; do [ -d "$node_repo/$folder" ] && hidden+=(--tmpfs "$REPO/$folder"); done
# The processors are held as the node's cores 8 on, as many as the task gives.
timeout --signal=TERM --kill-after=60 "$left" \
  taskset -c 8-$(( 7 + cpus )) podman run --rm --name run --network none --init "${limit[@]}" \
  -v "$node_repo:$REPO:ro" "${hidden[@]}" -v "$side/gpal-bin:$REPO/.venv/bin:ro" \
  -v "$SCIENCE/repos/as-bench/.venv:$B/.venv:ro" -v "$SCIENCE/python:$UVPY:ro" \
  -v "$task_dir/environment/asb:/opt/asb:ro" -v "$side/bin:/opt/tools/bin:ro" -v "$COMMON/relay.py:/opt/wall/relay.py:ro" \
  -v "$side/task:/task:ro" -v "$side/lab/lab.sock:/run/wall/lab.sock" -v "$side/model.sock:/run/wall/model.sock" \
  -v "$trial/app:/app" -v "$trial/gpal:$trial/gpal" -w /app \
  -e PATH="/opt/tools/bin:$B/.venv/bin:/usr/bin:/bin" -e HOME=/tmp -e TMPDIR=/tmp -e LANG=C.UTF-8 -e PYTHONDONTWRITEBYTECODE=1 \
  -e http_proxy= -e https_proxy= -e HTTP_PROXY= -e HTTPS_PROXY= "${env_pools[@]}" \
  -e ASB_LAB_URL=http://127.0.0.1:8080 -e ASB_APP_DIR=/app \
  mle-room /usr/bin/python3 -I /opt/wall/relay.py inner 8080=/run/wall/lab.sock 8081=/run/wall/model.sock -- "$@" \
  < /dev/null
