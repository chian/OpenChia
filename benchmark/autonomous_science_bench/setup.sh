#!/usr/bin/env bash
# The room of one task of the Autonomous Science Bench: setup.sh TASK TRIAL [--show FOLDER]... -- ARGV...
# TASK is a folder of this suite (coercivity_peak_search, ...); TRIAL is the folder everything of this run is kept in.
#
# Two steps, neither of which knows how the other works: this starts the task's lab, runs ARGV in the task's room
# and stops the lab, and the lab's state stays in TRIAL/lab-state; grade.sh grades that state once the run has
# ended. The lines a person types are in README.md. The same line again takes up a run that was cut off: the lab
# starts again on the state it kept, /app keeps what the run wrote, and the run has what is left of the allowance.
#
# It knows nothing of what is run in it: ARGV is whatever command is run inside, and --show names a folder of the
# repository that command reads (benchmark/common/shown.sh). Inside, the command finds the statement at
# /task/instruction.md, the working folder /app, the lab at http://127.0.0.1:8080 (through `asb`), the model at
# http://127.0.0.1:8081/v1, and TRIAL/gpal to write to.
#
# The benchmark's runner (tools/run_local.py) starts the lab, runs the agent and grades in one call. Its lab and its
# grading are each the benchmark's own code, and the lab writes every change of its state to disk as it happens
# (asb_lab/ledger.py, atomic_write_text), so here they are two steps, with no line of the benchmark's changed:
#  - the lab: the task's own asb_lab server on the checkout's interpreter, started as run_local.py starts it, in a
#    wall of its own: its folder (environment/lab, with the campaign), the checkout's .venv, and TRIAL/lab-state at
#    /state; no network. Its one way in is a socket that the run reaches as 127.0.0.1:8080;
#  - the run's wall: the code of this repository (read-only, with runs/, tests/, docs/, benchmark/ and .git
#    hidden), /app, TRIAL/gpal, the statement, the lab's client `asb`, and the Python and deno of the benchmark's
#    image. No network. Two unix sockets lead out: one to the lab, one to the model gateway, which holds the token
#    outside. The benchmark's checkout, with every answer in it, does not exist inside; nor do the lab's state, the
#    home folder or any credential.
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
R=$(cd "$here/../.." && pwd)
COMMON=$R/benchmark/common
. "$here/places.sh"
[ $# -ge 2 ] || { echo "setup.sh TASK TRIAL [--show FOLDER]... -- ARGV..." >&2; exit 1; }
name=$1; trial=$(realpath -m "$2"); shift 2
. "$COMMON/shown.sh"
unit=asb-wall-$(basename "$trial" | tr -c 'A-Za-z0-9_.\n-' '-')
if systemctl --user is-active --quiet "$unit.scope"; then echo "setup.sh: a run is going on in $trial ($unit.scope)" >&2; exit 1; fi
checkout=$B host_python=/usr/bin/python3
. "$here/prepare.sh"
lab_dir=$task_dir/environment/lab
[ -f "$side/started" ] || date +%s > "$side/started"
rm -f "$side/ended" "$side/exit"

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
left=$((allowance - used))
if [ "$left" -le 0 ]; then echo "setup.sh: the run in $trial has used the task's $allowance seconds" >&2; exit 1; fi

# The run itself is on this repository's interpreter, .venv/bin/python, with this repository's packages. A command
# an Episode runs must get the benchmark's python3 and python instead, as in the benchmark's image. The terminal
# tool puts the folder of the `hermes` script in front of every command's PATH, and finds that script beside the
# running interpreter (tools/environments/local.py: _resolve_hermes_bin_dir, _scrubbed_env), so with the real
# .venv/bin an Episode's python3 was this repository's. Inside the wall .venv/bin is therefore covered by a folder
# that holds the interpreter's link and nothing else: no hermes, so nothing is put in front of PATH, and no
# python3 or pip to be picked up. The venv is still found from .venv/pyvenv.cfg, one folder above the link.
mkdir -p "$side/gpal-bin"
cp -P --remove-destination "$R/.venv/bin/python" "$side/gpal-bin/python"
pools=()
for pool in "${THREAD_POOLS[@]}"; do pools+=(--setenv "$pool" "$cpus"); done

# A unix socket's path may be at most 107 characters, and a trial's folder, named by its task, model, effort and
# number, can be longer than that leaves room for (a real trial's model.sock came to 108, and the run never
# started). So each socket is made and asked from inside its folder under its bare name, whose length no trial's
# name changes. Sockets an earlier start of this trial left are taken away first: the wait below is for new ones.
rm -f "$side/model.sock" "$side/lab/lab.sock"
(cd "$side" && exec /usr/bin/python3 "$COMMON/gateway.py" --socket model.sock --log "$side/gateway.log" \
  --upstream https://inference-api.alcf.anl.gov/resource_server/minerva/api/v1 \
  --token-command '["/home/chia/alcf-tokens-env/bin/alcf-tokens","get-token","inference"]') &
gateway=$!
# The lab, as run_local.py starts it: `python -m asb_lab.server --campaign campaign/campaign.json --state-dir STATE
# --host 127.0.0.1 --port PORT` from the task's environment/lab, with PYTHONDONTWRITEBYTECODE=1. Inside its wall it
# listens on port 8080 of a network of its own that has nothing but loopback; relay.py carries the one socket the
# run is given to that port.
bwrap --unshare-all --die-with-parent \
  --ro-bind /usr /usr --ro-bind /bin /bin --ro-bind /lib /lib --ro-bind /lib64 /lib64 --ro-bind /etc /etc \
  --proc /proc --dev /dev --tmpfs /tmp \
  --ro-bind "$B/.venv" "$B/.venv" --ro-bind "$UVPY" "$UVPY" --ro-bind "$lab_dir" "$lab_dir" \
  --bind "$trial/lab-state" /state --ro-bind "$COMMON/relay.py" /opt/relay.py --bind "$side/lab" /run/lab \
  --chdir "$lab_dir" --clearenv --setenv PATH /usr/bin:/bin --setenv HOME /tmp --setenv LANG C.UTF-8 \
  --setenv PYTHONDONTWRITEBYTECODE 1 \
  /bin/sh -c '/usr/bin/python3 -I /opt/relay.py outer /run/lab/lab.sock 127.0.0.1:8080 & exec "$0" -m asb_lab.server --campaign campaign/campaign.json --state-dir /state --host 127.0.0.1 --port 8080' \
  "$B/.venv/bin/python" >> "$side/lab.log" 2>&1 < /dev/null &
lab=$!
ended() {
  code=$?
  kill $gateway $lab 2>/dev/null || true
  if [ -f "$side/began" ]; then echo $((used + $(date +%s) - $(cat "$side/began"))) > "$side/used"; rm "$side/began"; fi
  echo "$code" > "$side/exit"; date +%s > "$side/ended"
}
trap ended EXIT
# As run_local.py does, the run starts only once the lab answers /health (it waits 15 seconds; the model gateway
# is waited for in the same loop, so here it is 30).
healthy() { [ -S "$side/model.sock" ] && (cd "$side/lab" && curl -sf --unix-socket lab.sock http://localhost/health) > /dev/null 2>&1; }
for _ in $(seq 300); do healthy && break; sleep 0.1; done
if ! healthy; then echo "setup.sh: the lab or the model gateway did not answer within 30 seconds; see $side/lab.log" >&2; exit 1; fi

# The run is held to the benchmark's machine as its container would hold it: the processors as a share of time,
# the memory as a ceiling with no swap, and a command that goes over the memory is ended alone while the run goes
# on (OOMPolicy=continue). systemd-run puts the wall in a scope of its own, named after the trial, and then becomes
# bwrap, so the cut at the allowance still reaches it. When no scope can be made the run does not start: it is
# never run unheld. Nothing inside reads this script's standard input, so the wall is given none of it.
date +%s > "$side/began"
timeout --signal=TERM --kill-after=60 "$left" \
  systemd-run --user --scope --quiet --unit="$unit" -p CPUQuota="$((cpus * 100))%" -p MemoryMax="${memory_mb}M" \
  -p MemorySwapMax=0 -p OOMPolicy=continue -- bwrap \
  --unshare-net --unshare-ipc --unshare-pid --die-with-parent \
  --ro-bind /usr /usr --ro-bind /bin /bin --ro-bind /lib /lib --ro-bind /lib64 /lib64 --ro-bind /etc /etc \
  --proc /proc --dev /dev --tmpfs /tmp --tmpfs /run --tmpfs /home/chia --dir /tmp/home \
  --ro-bind "$R" "$R" --tmpfs "$R/runs" --tmpfs "$R/tests" --tmpfs "$R/docs" --tmpfs "$R/benchmark" --tmpfs "$R/.git" \
  "${shown[@]}" \
  --ro-bind "$side/gpal-bin" "$R/.venv/bin" \
  --ro-bind "$B/.venv" "$B/.venv" --ro-bind "$UVPY" "$UVPY" \
  --ro-bind "$task_dir/environment/asb" /opt/asb --ro-bind "$side/bin" /opt/tools/bin \
  --ro-bind "$COMMON/relay.py" /opt/wall/relay.py --ro-bind "$here/probe.sh" /opt/wall/probe.sh \
  --ro-bind "$side/task" /task \
  --ro-bind "$side/lab/lab.sock" /run/wall/lab.sock --ro-bind "$side/model.sock" /run/wall/model.sock \
  --bind "$trial/app" /app --bind "$trial/gpal" "$trial/gpal" \
  --chdir /app --clearenv \
  --setenv PATH "/opt/tools/bin:$B/.venv/bin:/usr/bin:/bin" --setenv HOME /tmp/home --setenv TMPDIR /tmp \
  --setenv LANG C.UTF-8 --setenv PYTHONDONTWRITEBYTECODE 1 \
  "${pools[@]}" \
  --setenv ASB_LAB_URL http://127.0.0.1:8080 --setenv ASB_APP_DIR /app \
  /usr/bin/python3 -I /opt/wall/relay.py inner 8080=/run/wall/lab.sock 8081=/run/wall/model.sock -- "${inside[@]}" \
  < /dev/null
