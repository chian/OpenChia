#!/usr/bin/env bash
# The room of one MLE-bench competition: setup.sh COMPETITION TRIAL [--show FOLDER]... -- ARGV...
#
# Three steps, none of which knows how the others work: prepare.py makes the competition's data once; this makes the
# room and runs ARGV in it; grade.sh grades what is left in TRIAL, once it has ended. Where the data, environments
# and trials are is said in places.sh. To run a tree of Episodes:
#
#   R=/home/chia/repos/OpenChia; E=$R/gpal/episodic_workflow/root; C=spooky-author-identification; T=$R/runs/bench/mle/trials/$C-1
#   $R/benchmark/mle_bench/setup.sh $C $T --show $E -- env -C $R $R/.venv/bin/python -B -m episode_runtime --episodes $E --problem /task/instruction.md --work /home --out $T/gpal --model-url http://127.0.0.1:8081/v1 --model inkling-2-small --effort high
#   $R/benchmark/mle_bench/grade.sh $C $T
#
# The same line again takes up a run that was cut off. To let it outlive the terminal, put `setsid nohup` before it and
# `> $T.out 2>&1 < /dev/null &` after it; to end it, `systemctl --user stop mle-wall-NAME.scope`, NAME being TRIAL's own.
#
# It knows nothing of what is run in it: ARGV is whatever command is run inside, and --show names a folder of the
# repository that command reads (benchmark/common/shown.sh). Inside, the command finds the statement at
# /task/instruction.md, the working folder /home, the model at http://127.0.0.1:8081/v1, and TRIAL/gpal to write to.
#
# TRIAL is the folder everything of this run is kept in, made here.
#
# The benchmark runs an agent in a Docker container that holds
# /home/data (the competition's public files, read-only), /home/instructions.txt, /home/validate_submission.sh and
# a grading server at localhost:5000 that says whether a submission is valid; the answers sit in /private, which
# only the server (root) can read (environment/Dockerfile, environment/entrypoint.sh, agents/run.py). There is no
# Docker here, so bubblewrap makes the same rooms:
#  - the run's wall: /home is the run's working folder (TRIAL/home), with /home/data, /home/instructions.txt and
#    /home/validate_submission.sh at the benchmark's paths; the code of this repository (read-only); the run's
#    record folder; the Python of the benchmark's agent image (env/agent, built by env.sh). No network. Two unix
#    sockets lead out: one to the grading server, one to the model gateway, which holds the token outside;
#  - the grading server's own wall: the benchmark's checkout and this competition's private folder, at the path
#    the server reads (/private/data), and no network either. Its one way in is the socket the run reaches as
#    localhost:5000. Nothing of it is seen from the run: not its files, not its processes.
# The benchmark's checkout, the prepared data with every answer, every other prepared copy on this machine, the
# home folder and every credential do not exist inside the run's wall.
set -euo pipefail
. "$(dirname "${BASH_SOURCE[0]}")/places.sh"
R=$(cd "$SUITE/../.." && pwd)       # the repository
[ $# -ge 2 ] || { echo "setup.sh COMPETITION TRIAL [--show FOLDER]... -- ARGV..." >&2; exit 1; }
competition=$1; trial=$(realpath -m "$2"); shift 2
. "$COMMON/shown.sh"
prepared=$KEEP/data/$competition/prepared
env=$KEEP/env
side=$trial/wall
if ! [ -s "$prepared/public/description.md" ] || ! [ -d "$prepared/private" ]; then
  echo "setup.sh: $competition is not prepared under $KEEP/data: run prepare.py $competition first" >&2; exit 1
fi
unit=mle-wall-$(basename "$trial" | tr -c 'A-Za-z0-9_.\n-' '-')
if systemctl --user is-active --quiet "$unit.scope"; then echo "setup.sh: a run is going on in $trial ($unit.scope)" >&2; exit 1; fi

# The benchmark's settings for a run, read from its own files and never written down a second time:
#  - the time: 24 hours, the time_limit its agents are given (agents/aide/config.yaml, agents/mlagentbench/config.yaml,
#    agents/opendevin/config.yaml; the paper, section 3: "agents have a maximum of 24 hours"). The three must agree;
#  - the machine: the container config the benchmark's runner uses by default
#    (environment/config/container_configs/default.json): nano_cpus is the processors, mem_limit the memory (null:
#    none is set), shm_size the size of /dev/shm, and gpus is absent, so no GPU. The 36 vCPUs, 440 GB and one A10
#    of the README and the paper are what the authors report having used, "not a strict requirement".
read -r seconds cpus memory shm gpus < <("$B/.venv/bin/python" -I - "$B" <<'PY'
import json, sys
from pathlib import Path
import yaml

bench = Path(sys.argv[1])
agents = {name: yaml.safe_load((bench / "agents" / name / "config.yaml").read_text()) for name in ("aide", "mlagentbench", "opendevin")}
times = {"aide": agents["aide"]["vars"]["time_limit"], "mlagentbench": agents["mlagentbench"]["vars"]["time_limit"],
         "opendevin": agents["opendevin"]["opendevin"]["kwargs"]["max_time_in_hours"] * 3600}
if len(set(times.values())) != 1:
    sys.exit(f"the benchmark's agents are not given one time: {times}")
machine = json.loads((bench / "environment/config/container_configs/default.json").read_text())


def size(text):  # Docker's sizes: a number of bytes, or a number with b, k, m or g after it
    text = str(text).strip().lower()
    return int(float(text[:-1]) * 1024 ** "bkmg".index(text[-1])) if text[-1] in "bkmg" else int(text)


memory = size(machine["mem_limit"]) if machine.get("mem_limit") else "none"
print(int(times["aide"]), int(machine["nano_cpus"] / 1e9), memory, size(machine["shm_size"]), int(machine.get("gpus", 0)))
PY
)
if [ -z "${gpus:-}" ]; then echo "setup.sh: the benchmark's files did not give the time and the machine" >&2; exit 1; fi
if [ "$gpus" != 0 ]; then echo "setup.sh: the benchmark gives $gpus GPU and this machine has none" >&2; exit 1; fi
held=()
if [ "$memory" != none ]; then held=(-p MemoryMax="$memory" -p MemorySwapMax=0); fi
total_gb=$(awk '/^MemTotal:/ { printf "%d", $2 / 1024 / 1024 }' /proc/meminfo)

mkdir -p "$side/task" "$side/gpal-bin" "$side/grader" "$trial/gpal" "$trial/home"
# The time is one allowance for the run, however often it is cut off and taken up again: what it has used is kept in
# wall/used. A start that was itself killed left wall/began and could not add its time; the last sign of it is then
# the newest file of its record or the gateway's last line.
used=$(cat "$side/used" 2>/dev/null || echo 0)
if [ -f "$side/began" ]; then
  last=$(find "$trial/gpal" "$side" -name '*.jsonl' -printf '%T@\n' -o -name gateway.log -printf '%T@\n' | sort -n | tail -1)
  last=${last%.*}; began=$(cat "$side/began")
  if [ "${last:-0}" -gt "$began" ]; then used=$((used + last - began)); fi
  echo "$used" > "$side/used"; rm "$side/began"
fi
left=$((seconds - used))
if [ "$left" -le 0 ]; then echo "setup.sh: the run in $trial has used the benchmark's $seconds seconds" >&2; exit 1; fi
# The folders the agent image makes and the runner takes back after a run (agents/.shared_env, agents/run.py).
declare -A shared
while IFS='=' read -r key value || [ -n "$key" ]; do [ -n "$key" ] && shared[$key]=$value; done < "$B/agents/.shared_env"
dirs=()
for key in SUBMISSION_DIR LOGS_DIR CODE_DIR AGENT_DIR; do
  mkdir -p "$trial/home/${shared[$key]#/home/}"
  dirs+=(--setenv "$key" "${shared[$key]}")
done

# The statement, put together as the benchmark's AIDE puts its own together (agents/aide/start.sh):
# the benchmark's instructions, a paragraph of what is true of this run, the header start.sh prints, and the
# competition's description.md as the benchmark prepared it. Only the paragraph is ours, and every number in it
# is read above. The instructions already say where the submission goes, that the checker gives no score, and
# that others' solutions may not be viewed; they do not say the time, the machine or that there is no network.
header=$(sed -n 's/^printf "\(.*COMPETITION INSTRUCTIONS.*\)" >>.*/\1/p' "$B/agents/aide/start.sh")
{
  cat "$B/environment/instructions.txt"
  printf '\nTHIS RUN\n------\n\nThis run has %s seconds (%s hours) from its start, and is then ended; whatever is at /home/submission/submission.csv then is what is graded. No command is cut sooner. The machine: %s processors shared by everything the run starts, no GPU, %s, and /dev/shm of %s GB. This run has no network: nothing outside this machine can be reached, except the submission checker at http://localhost:5000/validate.\n' \
    "$seconds" "$((seconds / 3600))" "$cpus" \
    "$([ "$memory" = none ] && echo "no memory limit set by the benchmark (this computer has $total_gb GB, shared with other work)" || echo "$((memory / 1024 / 1024)) MB of memory")" \
    "$((shm / 1024 / 1024 / 1024))"
  printf "$header"
  cat "$prepared/public/description.md"
} > "$side/task/instruction.md"
printf '{"seconds": %s, "processors": %s, "memory": "%s", "shm_bytes": %s, "gpus": %s}\n' "$seconds" "$cpus" "$memory" "$shm" "$gpus" > "$side/task/machine.json"

# The runner itself runs on this repository's interpreter. A command an Episode runs must get the benchmark's image's
# python3 and python instead. The terminal tool puts the folder of the `hermes` script found beside the running
# interpreter in front of every command's PATH (tools/environments/local.py), so inside the wall .venv/bin is
# covered by a folder that holds the interpreter's link and nothing else (as every suite's setup does).
cp -P --remove-destination "$R/.venv/bin/python" "$side/gpal-bin/python"

# The thread pools of the usual libraries are told the processors the benchmark gives. It is not a limit: a
# command can set any of these for itself, and the processors themselves are held by the scope below.
pools=()
for pool in OMP_NUM_THREADS OPENBLAS_NUM_THREADS MKL_NUM_THREADS LOKY_MAX_CPU_COUNT NUMEXPR_NUM_THREADS \
            VECLIB_MAXIMUM_THREADS BLIS_NUM_THREADS GOTO_NUM_THREADS NUMBA_NUM_THREADS RAYON_NUM_THREADS \
            POLARS_MAX_THREADS; do
  pools+=(--setenv "$pool" "$cpus")
done

# A unix socket's path may be at most 107 characters, and a trial's folder, named by its competition, model,
# effort and number, is longer than that leaves room for (the other launcher's first real trial never started
# for this reason). So a socket is made and asked from inside its folder under its bare name, whose length no
# trial's name changes. Sockets an earlier start of this trial left are taken away first: the wait below is for new ones.
rm -f "$side/model.sock" "$side/grader/validate.sock"
(cd "$side" && exec /usr/bin/python3 "$COMMON/gateway.py" --socket model.sock --log "$side/gateway.log" \
  --upstream https://inference-api.alcf.anl.gov/resource_server/minerva/api/v1 \
  --token-command '["/home/chia/alcf-tokens-env/bin/alcf-tokens","get-token","inference"]') &
gateway=$!
# The benchmark's grading server, its own file, on the benchmark's interpreter, in a wall of its own. Inside, it
# listens on port 5000 of a network of its own that has nothing but loopback; relay.py carries the one socket
# the run is given to that port.
bwrap --unshare-all --die-with-parent \
  --ro-bind /usr /usr --ro-bind /bin /bin --ro-bind /lib /lib --ro-bind /lib64 /lib64 --ro-bind /etc /etc \
  --proc /proc --dev /dev --tmpfs /tmp \
  --ro-bind "$B" "$B" --ro-bind "$UVPY" "$UVPY" --ro-bind "$env/grader" "$env/grader" \
  --ro-bind "$prepared/private" "/private/data/$competition/prepared/private" \
  --ro-bind "$COMMON/relay.py" /opt/relay.py --bind "$side/grader" /run/grader \
  --chdir /tmp --clearenv --setenv PATH /usr/bin:/bin --setenv HOME /tmp --setenv LANG C.UTF-8 \
  --setenv COMPETITION_ID "$competition" --setenv PYTHONPATH "$env/grader" \
  /bin/sh -c '/usr/bin/python3 -I /opt/relay.py outer /run/grader/validate.sock 127.0.0.1:5000 & exec "$0" "$1"' \
  "$B/.venv/bin/python" "$B/environment/grading_server.py" > "$side/grader.log" 2>&1 < /dev/null &
grader=$!
ended() {
  kill $gateway $grader 2>/dev/null || true
  if [ -f "$side/began" ]; then echo $((used + $(date +%s) - $(cat "$side/began"))) > "$side/used"; rm "$side/began"; fi
}
trap ended EXIT
# As the benchmark's runner does (agents/run.py), the run starts only once the server answers /health, and not
# at all when it does not within 60 seconds.
for _ in $(seq 600); do
  [ -S "$side/model.sock" ] && (cd "$side/grader" && curl -sf --unix-socket validate.sock http://localhost/health) > /dev/null 2>&1 && break
  sleep 0.1
done
if ! (cd "$side/grader" && curl -sf --unix-socket validate.sock http://localhost/health) > /dev/null 2>&1; then
  echo "setup.sh: the grading server did not answer within 60 seconds; see $side/grader.log" >&2; exit 1
fi

# The run is held to the benchmark's machine as its container would hold it: the processors as a share of time,
# and the memory only when the benchmark sets a limit (its default sets none). A command that is ended for want
# of memory is ended alone while the run goes on (OOMPolicy=continue). systemd-run puts the wall in a scope of its
# own, named after the trial, and then becomes bwrap, so the cut at the benchmark's time reaches it; everything
# inside shares one process namespace whose first process is bwrap's, so nothing started inside outlives it.
# When no scope can be made the run does not start: it is never run unheld. Nothing inside reads this script's
# standard input, so the wall is given none of it.
date +%s > "$side/began"
timeout --signal=TERM --kill-after=60 "$left" \
  systemd-run --user --scope --quiet --unit="$unit" -p CPUQuota="$((cpus * 100))%" "${held[@]}" \
  -p OOMPolicy=continue -- bwrap \
  --unshare-net --unshare-ipc --unshare-pid --die-with-parent \
  --ro-bind /usr /usr --ro-bind /bin /bin --ro-bind /lib /lib --ro-bind /lib64 /lib64 --ro-bind /etc /etc \
  --proc /proc --dev /dev --size "$shm" --tmpfs /dev/shm --tmpfs /tmp --tmpfs /run --dir /tmp/home \
  --bind "$trial/home" /home \
  --ro-bind "$prepared/public" /home/data \
  --ro-bind "$B/environment/instructions.txt" /home/instructions.txt \
  --ro-bind "$B/environment/validate_submission.sh" /home/validate_submission.sh \
  --ro-bind $R $R --tmpfs $R/runs --tmpfs $R/tests --tmpfs $R/docs --tmpfs $R/.git "${shown[@]}" \
  --ro-bind "$side/gpal-bin" $R/.venv/bin \
  --ro-bind "$env/agent" "$env/agent" --ro-bind "$env/python" "$env/python" \
  --ro-bind "$COMMON/relay.py" /opt/wall/relay.py --ro-bind "$SUITE/probe.sh" /opt/wall/probe.sh \
  --ro-bind "$side/task" /task \
  --ro-bind "$side/grader/validate.sock" /run/wall/grader.sock --ro-bind "$side/model.sock" /run/wall/model.sock \
  --bind "$trial/gpal" "$trial/gpal" \
  --chdir /home --clearenv \
  --setenv PATH "$env/agent/bin:/usr/bin:/bin" --setenv HOME /tmp/home --setenv TMPDIR /tmp \
  --setenv LANG C.UTF-8 --setenv PYTHONDONTWRITEBYTECODE 1 \
  --setenv COMPETITION_ID "$competition" "${dirs[@]}" "${pools[@]}" \
  /usr/bin/python3 -I /opt/wall/relay.py inner 5000=/run/wall/grader.sock 8081=/run/wall/model.sock -- "${inside[@]}" \
  < /dev/null
