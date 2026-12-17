#!/bin/bash -l
# What one node of the big job does: its own problem first, then one MLE-bench training problem after another until the
# job's time is nearly up. One problem at a time on a node.
#
# The plan is two files in $W/results/$LABEL: problems.tsv (an AstaBench task, TAB, a problem's id) and mle.txt (a
# competition, a dot, the number of its draw). A problem is taken by making a folder of its name, which only one node
# can do; the folders are the job's own, so a later job takes up whatever has no result yet. A finished AstaBench
# problem has asta/NAME/outcome.json, a finished MLE-bench one mle/NAME/grade.json.
# Started by big_job.pbs with the repository already unpacked on the node (node_setup.sh, beside this file), and with
# LABEL, CODE and FOLDER (the root Episode's folder in the repository) set.
export began=$(date +%s)
deadline=$1                                        # the second at which the job ends
export W=/lus/flare/projects/BioReason-Aurora-Test/chian/gpal-bench
ALL=$W/results/$LABEL; taken=$ALL/taken/$PBS_JOBID; rank=${PMIX_RANK:-${PALS_RANKID:-0}}
mkdir -p "$taken" "$ALL/asta" "$ALL/mle" "$ALL/nodes"
exec > "$ALL/nodes/${PBS_JOBID%%.*}-$rank.out" 2>&1
echo "node $rank, $(hostname)"
# A quarter of the runs go to minerva (8 nodes), the rest to tara (672): a run stays on the one it began with.
[ $(( rank % 4 )) = 0 ] && export CLUSTER=minerva || export CLUSTER=tara
sleep $(( rank * ${STAGGER:-2} ))

slug() { printf '%s' "$1" | tr -c 'A-Za-z0-9_.-' '_'; }
line() { printf '%s %s %s\n' "$(date -u +%FT%T)" "$rank" "$*" >> "$ALL/progress.log"; }
asta() {  # one AstaBench problem: TASK ID
  local task=$1 id=$2 name extra=""
  name=$(slug "${task##*@}.$id")
  case $task in *core_bench*) task="${task%@*}@core_bench"; extra="TARGS=split=train:capsule_ids=$id ANSWER=none" ;; super/*) extra="STEPS=true" ;; esac
  [ -d "$R/t" ] && mv "$R/t" "$R/t.$(date +%s)"; [ -d "$R/logs" ] && mv "$R/logs" "$R/logs.$(date +%s)"
  line "began asta $name"
  # The suite's setup runs the one launch command beside the sample's container; then the suite's grading, which
  # writes outcome.json.
  local out=$ALL/asta/$name suite=$REPO/benchmark/asta_bench/aurora
  env SAMPLES="$id" AT_ONCE=1 OFFLINE=1 LOCAL_CACHE=1 WALL_SECONDS=$(( deadline - $(date +%s) )) AFTER_SECONDS=${ASTA_AFTER:-1500} $extra \
    bash "$suite/setup.sh" "$task" "$out" -- \
    env -C "$INSIDE" "$INSIDE/.venv/bin/python" -B -m episode_runtime --episodes "$INSIDE/$FOLDER" --problem "{trial}/wall/task/instruction.md" \
    --work "{work}" --out "{trial}/gpal" --model-url http://127.0.0.1:8081/v1 --model "${MODEL:-inkling-2-small}" --effort "${EFFORT:-high}" \
    > "$out.out" 2>&1
  bash "$suite/grade.sh" "$out" >> "$out.out" 2>&1
  [ -s "$ALL/asta/$name/outcome.json" ]; local code=$?
  line "ended asta $name $([ $code = 0 ] && echo "with a result" || echo "WITHOUT A RESULT")"; return $code
}

. "$(dirname "$0")/node_setup.sh"
faults=0
n=0
# Its own problem is the one of its number; the rest of the list, if there is one, goes to whoever is free.
total=$(wc -l < "$ALL/problems.tsv")
for (( k = 0; k < total && faults < 2; k++ )); do
  IFS=$'\t' read -r task id < <(sed -n "$(( (rank + k) % total + 1 ))p" "$ALL/problems.tsv")
  [ $k = 0 ] && [ "$rank" -ge "$total" ] && break   # more nodes than problems: straight to MLE-bench
  name=$(slug "${task##*@}.$id")
  [ -s "$ALL/asta/$name/outcome.json" ] && continue
  mkdir "$taken/asta.$name" 2>/dev/null || continue
  [ $(( deadline - $(date +%s) )) -lt ${ASTA_LEAST:-5400} ] && break
  asta "$task" "$id" && faults=0 || faults=$((faults+1))
done

MLE=$REPO/benchmark/mle_bench/aurora
while [ $faults -lt 2 ] && [ $(( deadline - $(date +%s) )) -gt ${MLE_LEAST:-3600} ]; do
  pick=""
  # Those begun in an earlier job come first: their time is running out of jobs, not of seconds.
  for it in $( (for d in "$ALL"/mle/*/used; do [ -e "$d" ] && x=$(basename "$(dirname "$d")") && echo "${x%-*}.${x##*-}"; done; shuf --random-source=<(yes "$rank") "$ALL/mle.txt") | awk '!seen[$0]++'); do
    name=${it%.*}-${it##*.}
    [ -s "$ALL/mle/$name/grade.json" ] && continue
    mkdir "$taken/mle.$name" 2>/dev/null && { pick=$it; break; }
  done
  [ -n "$pick" ] || { echo "nothing is left to take"; break; }
  line "began mle $name"
  trial=$ALL/mle/$name
  # The suite's setup makes the room and starts the one command in it; once the run is over, the suite's grading.
  bash "$MLE/setup.sh" "${pick%.*}" "${pick##*.}" "$trial" $(( deadline - ${MLE_KEEP:-1200} )) -- \
    env -C "$INSIDE" "$INSIDE/.venv/bin/python" -B -m episode_runtime --episodes "$INSIDE/$FOLDER" --problem /task/instruction.md \
    --work /home --out "$trial/gpal" --model-url http://127.0.0.1:8081/v1 --model "${MODEL:-inkling-2-small}" --effort "${EFFORT:-high}" \
    > "$trial.out" 2>&1; code=$?
  [ $code = 0 ] && { bash "$MLE/grade.sh" "${pick%.*}" "${pick##*.}" "$trial" >> "$trial.out" 2>&1 || code=1; }
  case $code in 0) line "ended mle $name graded"; faults=0 ;; 3) line "ended mle $name to be continued"; faults=0 ;; *) line "ended mle $name WITH A FAULT"; faults=$((faults+1)) ;; esac
done
line "node done, faults in a row: $faults"
