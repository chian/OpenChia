#!/bin/bash
# Set up samples of one AstaBench task that gives its agent a container, on an Aurora node, and run a command beside
# each sample's container, through the benchmark's own harness, the benchmark's own container for each sample (Podman
# as the engine) and aurora_solver.py:
#
#   setup.sh TASK OUT -- ARGV...
#
# Expects node_setup.sh read (the repository unpacked at REPO) and CLUSTER set (the inference cluster the model gateway
# reaches: minerva or tara). TASK is <file under astabench/evals>@<task>; OUT the folder on the project filesystem where
# everything of the run is kept. ARGV is whatever command is run; `{trial}` in a word of it stands for the sample's
# trial folder, `{work}` for the working folder of the task's container. It runs with the repository read-only at
# INSIDE, its path on the workstation, finds the statement at {trial}/wall/task/instruction.md and the model at
# http://127.0.0.1:8081/v1, and writes to {trial}/gpal; every command and file step it carries out is carried out in
# the task's container (aurora_solver.py, harness_sandbox.py). Nothing is scored here, unless the task's folder in
# this suite holds graded_in_the_run; grade.sh OUT grades, once this has ended.
#
# Further settings, as variables: SAMPLES=id:id (or LIMIT=N, the task's first N), AT_ONCE (default 1), TARGS=name=value:...
# (the task's own arguments), ANSWER (the file the answer is read from, or none: the task's words say where the result
# goes, as when its scorer reads a file of the container), STEPS=true (the answer is handed in with the commands
# carried out, as SUPER takes it), OFFLINE=1 (the benchmark's datasets from the copy in the project folder, asking
# Hugging Face nothing), LOCAL_CACHE=1 (a copy of the downloads of its own, in a job of many nodes), MODEL (the name the
# harness logs the token counts under; default inkling-2-small), RUN_SECONDS (the time each run is given; else what is
# left of WALL_SECONDS, default 3540, less AFTER_SECONDS, default 420, for grading and keeping the results).
[ $# -ge 3 ] && [ "$3" = "--" ] || { echo "setup.sh TASK OUT -- ARGV..." >&2; exit 1; }
TASK=$1; OUT=$(realpath -m "$2"); shift 3; launch=("$@")
. "$(dirname "$0")/node.sh" || exit 1
HERE=$SUITE/aurora
TRIALS=$R/t
mkdir -p "$R/logs" "$TRIALS" "$OUT"
pick=(); [ -n "${LIMIT:-}" ] && pick=(--limit "$LIMIT"); [ -n "${SAMPLES:-}" ] && pick=(--sample-id "${SAMPLES//:/,}")
task_args=(); for pair in ${TARGS//:/ }; do task_args+=(-T "$pair"); done
# What is particular to the task's benchmark: its folder in this suite names the task's file (task_file).
bench=; for named in "$SUITE"/*/task_file; do [ "$(cat "$named")" = "${TASK%@*}" ] && bench=$(dirname "$named"); done
score=(--no-score); [ -n "$bench" ] && [ -f "$bench/graded_in_the_run" ] && score=()

say "the engine";            engine_ready
say "the benchmark";         checkout_ready || exit 1
say "the images";            images_ready || { echo "STOP: the images were not made"; exit 1; }
say "the harness";           harness_ready || { echo "STOP: the harness's environment was not made"; exit 1; }
"$HARNESS/bin/python" -c "import inspect_ai, astabench; print('inspect', inspect_ai.__version__)" 2>&1 | tail -1

say "the code: the repository unpacked at $REPO, with the container way of carrying out steps added"
"$HARNESS/bin/python" "$HERE/apply_overlay.py" "$REPO" || exit 1
podman run --rm --network none -v "$REPO:$INSIDE:ro" -e PYTHONDONTWRITEBYTECODE=1 -e HOME=/tmp gpal-runner \
  "$INSIDE/.venv/bin/python" -B -c "import sys, episode_runtime.launch, gpal.episodic_workflow.episode_support.harness_sandbox as h; print('the code loads in its own container on Python', sys.version.split()[0], '| backend', h.BACKEND)" 2>&1 | tail -2

# The benchmark's compose file with these things changed: the image is the one built from the benchmark's unchanged
# Dockerfile and used by its name (not built again for each sample), the network mode (the node has no iptables for
# "bridge"), and the trial folders put in at their own paths, the tool socket being in them, and the code (without
# the suite's own code, benchmark/).
mkdir -p "$R/sandbox"
cat > "$R/sandbox/compose-podman.yaml" <<YAML
services:
  default:
    image: localhost/astabench-sandbox:${ASTA_COMMIT:0:8}
    pull_policy: never
    init: true
    command: tail -f /dev/null
    cpus: 2.0
    mem_limit: 48G
    network_mode: pasta
    working_dir: /workspace
    environment:
      - DEBIAN_FRONTEND=noninteractive
      - TZ=Etc/UTC
    volumes:
      - $REPO:$INSIDE:ro
      - type: tmpfs
        target: $INSIDE/benchmark
      - $TRIALS:$TRIALS
YAML

# What the runs have written so far, to the project folder: the records as they stand, and the harness's log.
collect() {
  for trial in "$TRIALS"/*/; do
    [ -d "$trial" ] || continue
    name=$(basename "$trial"); mkdir -p "$OUT/trials/$name"
    cp "$trial/wall/task/instruction.md" "$trial/wall/tools.log" "$trial/wall/gateway.log" "$trial/runner.out" "$OUT/trials/$name/" 2>/dev/null
    tar -czf "$OUT/trials/$name/gpal.tgz.part" -C "$trial" gpal 2>/dev/null && mv "$OUT/trials/$name/gpal.tgz.part" "$OUT/trials/$name/gpal.tgz"
  done
  mkdir -p "$OUT/logs" && cp "$R"/logs/*.eval "$OUT/logs/" 2>/dev/null
  tail -c 40000 "$R/harness.out" > "$OUT/harness-tail.out" 2>/dev/null
}
( while sleep 300; do collect; done ) &
keeper=$!
trap 'collect; kill $keeper 2>/dev/null' EXIT TERM

# The queue ends the whole job at its hour, so each run is given what is left of it, less the time to grade and to
# keep the results; the statement the run reads says so, and says the time is this run's and not the benchmark's.
left=$(( ${WALL_SECONDS:-3540} - ($(date +%s) - began) - ${AFTER_SECONDS:-420} ))
[ -n "${RUN_SECONDS:-}" ] && left=$RUN_SECONDS
say "the samples: $TASK ${pick[*]} ${task_args[*]}, ${AT_ONCE:-1} at once, each given $left seconds"
cd "$R/logs"
# The benchmark's own downloads (datasets, a task's code capsules) are kept in the project folder. In a job of many
# nodes each has its own copy (LOCAL_CACHE=1): they would lock the same files, and CORE-Bench's loader deletes the
# whole folder when one download fails. A copy holds the capsules of this node's own problems only.
HF=$W/hf CACHE=$W/cache
if [ "${LOCAL_CACHE:-}" = 1 ]; then
  HF=$R/hf CACHE=$R/cache; mkdir -p "$HF" "$CACHE"
  cp -r "$W/hf/." "$HF/"; (cd "$W/cache" && find . -type f ! -name '*.tar.gz*' -print0 | tar cf - --null -T -) | tar xf - -C "$CACHE"
  for id in ${SAMPLES//:/ }; do (cd "$W/cache" && find . -name "$id.tar.gz" -exec cp --parents {} "$CACHE/" \;); done
fi
export HF_HOME=$HF HF_HUB_DISABLE_TELEMETRY=1 XDG_CACHE_HOME=$CACHE XDG_DATA_HOME=$R/data XDG_CONFIG_HOME=$R/config XDG_STATE_HOME=$R/state TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
[ "${OFFLINE:-}" = 1 ] && export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1
# A task scored in the run is scored by the harness here, outside both containers, so its judge's key goes to the
# harness alone (the task's keys.sh); the run's own container is given none.
[ ${#score[@]} -eq 0 ] && [ -f "$bench/keys.sh" ] && . "$bench/keys.sh"
command=$(python3 -c 'import json, sys; print(json.dumps(sys.argv[1:]))' "${launch[@]}")
( time "$HARNESS/bin/inspect" eval "$CHECKOUT/astabench/evals/$TASK" "${pick[@]}" "${task_args[@]}" "${score[@]}" \
    --max-samples "${AT_ONCE:-1}" --max-sandboxes "${AT_ONCE:-1}" --model none/none \
    --sandbox "docker:$R/sandbox/compose-podman.yaml" \
    --solver "$HERE/aurora_solver.py@beside_sandbox" -S trials="$TRIALS" -S model="${MODEL:-inkling-2-small}" \
    -S repo="$REPO" -S token_file="$W/model-token" -S command="$command" \
    -S upstream="https://inference-api.alcf.anl.gov/resource_server/${CLUSTER:-minerva}/api/v1" -S proxy="$P" -S seconds="$left" \
    -S answer="${ANSWER:-answer.txt}" -S hand_in_steps="${STEPS:-false}" \
    --no-fail-on-error --log-dir "$R/logs" --display plain ) > "$R/harness.out" 2>&1
echo "harness exit: $?"; grep -v -i "deprecat" "$R/harness.out" | grep -v "^\s*$" | tail -25 | cut -c1-220

say "what each run did"
for trial in "$TRIALS"/*/; do
  echo "--- trial $(basename "$trial")"
  "$HARNESS/bin/python" - "$trial" <<'PY'
import json, sys, collections
from pathlib import Path
trial = Path(sys.argv[1]); record = trial / "gpal" / "record.jsonl"
if record.exists():
    goes = collections.Counter(); choices = collections.Counter(); stop = None
    for line in record.read_text(errors="replace").splitlines():
        r = json.loads(line)
        if r.get("event") == "go":
            goes[r["episode"]] += 1
            if r["episode"] == "root":
                choices[str((r.get("outcome") or {}).get("choice") or ("nothing_done" if (r.get("outcome") or {}).get("nothing_done") else None))] += 1
        if r.get("event") == "report" and r.get("episode") == "root":
            stop = r.get("ended_by")
    print("goes by Episode:", dict(goes), "| root's choices:", dict(choices), "| root ended by:", stop)
log = trial / "wall" / "tools.log"
if log.exists():
    steps = collections.Counter(); bad = 0
    for line in log.read_text().splitlines():
        e = json.loads(line); steps[e.get("step")] += 1; bad += e.get("exit_code") not in (0, None)
    print("steps carried out through the harness:", dict(steps), "| with a non-zero exit:", bad)
PY
  tail -4 "$trial/runner.out" 2>/dev/null | cut -c1-240
done
collect
say "set up and run; grade it with: bash $HERE/grade.sh $OUT"
