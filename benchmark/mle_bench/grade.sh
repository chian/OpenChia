#!/usr/bin/env bash
# Grade one trial with the benchmark's own grader, outside the wall, after the run: grade.sh COMPETITION TRIAL
#
# The benchmark grades the file /home/submission/submission.csv that its runner takes out of the container
# (agents/run.py save_output) with `mlebench grade` (README, "Grading Submissions"), which writes a grading report
# with the score, the medal thresholds of the competition's leaderboard, and the medals. The report is written in
# TRIAL/grade.
#
# The run's /home is the trial's own folder, so whatever the run left there is still there, links included. The
# runner takes the submission out with tar, which keeps a link a link and never reads what it points to; here a
# link would be followed, and a link to the answers' path on this machine would be graded as a perfect
# submission. So only a plain file at exactly TRIAL/home/submission/submission.csv, reached through no link, is
# copied into TRIAL/grade and graded; anything else is graded as the benchmark grades a missing submission.
set -euo pipefail
. "$(dirname "${BASH_SOURCE[0]}")/places.sh"
competition=$1; trial=$(cd "$2" && pwd -P)
left=$trial/home/submission/submission.csv
mkdir -p "$trial/grade"
rm -f "$trial/grade/submission.csv"
if [ -f "$left" ] && [ "$(realpath -e "$left")" = "$left" ]; then
  cp --no-dereference "$left" "$trial/grade/submission.csv"
  why="graded the plain file $left"
else
  why="$left is not a plain file reached through no link, so it is graded as a missing submission"
fi
printf '{"competition_id": "%s", "submission_path": "%s"}\n' "$competition" "$trial/grade/submission.csv" > "$trial/grade/submission.jsonl"
# The benchmark keeps a cache in a folder named "cache" under the folder it is started in (mlebench/data.py).
mkdir -p "$KEEP/cache"
cd "$KEEP/cache"
{ echo "grade.sh: $why"
  XDG_CACHE_HOME=$KEEP/cache "$B/.venv/bin/mlebench" grade --submission "$trial/grade/submission.jsonl" \
    --output-dir "$trial/grade" --data-dir "$KEEP/data"
} > "$trial/grade/grade.log" 2>&1
