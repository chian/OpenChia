#!/usr/bin/env bash
# Rerun the proof of the room on one task: prove.sh [TASK] (a folder of this suite; coercivity_peak_search when none
# is named). Every line must say ok. After the probe's lines comes a count of them, and the exit code is 0 only when
# the probe ran to its end and no line says BROKEN.
set -u
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
. "$here/places.sh"
name=${1:-coercivity_peak_search}
# The proof runs in a folder named as a trial's is, and longer than any real trial of this task, so that what a
# long name breaks (a unix socket's path, at most 107 characters) breaks here first. The probe is given the run's
# record folder, where a run keeps the files of its commands.
work=$RUNS/proof/$name-a-model-with-a-long-name-and-effort-proof
rm -rf "$RUNS/proof"
mkdir -p "$RUNS/proof"
"$here/setup.sh" "$name" "$work" -- env MODEL_URL=http://127.0.0.1:8081/v1 MODEL_NAME=muse-spark-bf16 bash /opt/wall/probe.sh "$work/gpal" 2>&1 | awk '
    { print; fflush() }
    /^ok / { ok++ }
    /^BROKEN/ { broken++ }
    END {
      printf "--- %d lines say ok, %d say BROKEN\n", ok, broken
      exit !(ok > 0 && broken == 0)
    }'
codes=("${PIPESTATUS[@]}")
echo "--- the probe ended with code ${codes[0]}; the gateway's log of the proof:"; cat "$work/wall/gateway.log"
[ "${codes[0]}" = 0 ] && [ "${codes[1]}" = 0 ]
