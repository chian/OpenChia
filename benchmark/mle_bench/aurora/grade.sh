#!/bin/bash
# Grade one MLE-bench training problem with the benchmark's own grader, after its run is over (setup.sh said 0):
#
#   grade.sh COMPETITION DRAW TRIAL
#
# Expects node_setup.sh read. The submission is the file the run left at /home/submission/submission.csv, read out of
# what setup.sh kept (TRIAL/trial.tar, the run's /home under ./home). As ../grade.sh grades on the workstation: only a
# plain file at exactly that place, reached through no link, is graded; anything else is graded as the benchmark grades a
# missing submission. tar keeps a link a link, so a link to the answers' path is never followed here. The answers are
# those of the same draw, made on the node if they are not there (node.sh). Writes TRIAL/grade.json (the benchmark's
# report of the submission, with the draw), TRIAL/submission.csv (what was graded) and TRIAL/grade.log.
[ $# = 3 ] || { echo "grade.sh COMPETITION DRAW TRIAL" >&2; exit 1; }
id=$1; n=$2; keep=$(realpath -e "$3") || exit 1
. "$(dirname "$0")/node.sh"
name=$(basename "$keep")
work=$R/mle/grade-$name
mle_ready > /dev/null || { echo "$name: the MLE-bench room could not be made on $(hostname)"; exit 1; }
at=$(drawn "$id" "$n") || exit 1
rm -rf "$work"; mkdir -p "$work/grade"
trap 'rm -rf "$work"' EXIT
tar xf "$keep/trial.tar" -C "$work" ./home/submission/submission.csv 2> /dev/null
left=$work/home/submission/submission.csv
if [ -f "$left" ] && [ "$(realpath -e "$left")" = "$(realpath "$work")/home/submission/submission.csv" ]; then
  cp --no-dereference "$left" "$work/grade/submission.csv"; why="graded the plain file the run left at /home/submission/submission.csv"
else
  why="the run left no plain file reached through no link at /home/submission/submission.csv, so it is graded as a missing submission"
fi
echo "$name: $why" > "$keep/grade.log"
bench_python "-v $at:$at:ro -v $work/grade:/grade" -c "
import json
from pathlib import Path
from mlebench.grade import grade_csv
from mlebench.registry import registry
r = grade_csv(Path('/grade/submission.csv'), registry.set_data_dir(Path('$at')).get_competition('$id')).to_dict()
r.update(draw=$n)
json.dump(r, open('/grade/grade.json', 'w'), default=str)
print({k: r[k] for k in ('score', 'gold_medal', 'silver_medal', 'bronze_medal', 'above_median', 'valid_submission')})" >> "$keep/grade.log" 2>&1
tail -1 "$keep/grade.log" | cut -c1-300
[ -s "$work/grade/grade.json" ] || { echo "$name: NOT GRADED; see $keep/grade.log"; exit 1; }
cp "$work/grade/submission.csv" "$keep/" 2> /dev/null
cp "$work/grade/grade.json" "$keep/grade.json"
# The draw is no longer needed on this node: what counts is kept in TRIAL.
rm -rf "$at" "$at.out"
