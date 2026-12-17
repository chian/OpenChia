#!/usr/bin/env bash
# Set up an AstaBench task and run a command in each sample's room, through the benchmark's own harness:
#
#   setup.sh TASK[/SAMPLE] TRIAL --model NAME [--at-once N] [--gap S] [--limit N] [--sample ID]... [--show FOLDER]... -- ARGV...
#   setup.sh TASK TRIAL --answers DIR      no run: the files of DIR, each named by a sample's id, are the answers
#
# The harness loads the task as the benchmark defines it (dataset, tools, scorer) and runs solver.py on its samples
# (all of them, the one named after TASK/, the first N, or those given with --sample), at most --at-once at work
# (default 4), their starts --gap seconds apart (default 180). Each sample's room is wall.sh, and ARGV runs in it,
# in a trial folder of its own, TRIAL/trials/<sample id>, which `{trial}` in ARGV stands for; --show names a folder of
# the repository ARGV reads. --model is only the name the harness logs the run's token counts under. Nothing is
# scored here: when the harness has ended, grade.sh TRIAL grades what was left. To run a tree of Episodes:
#
#   S=/home/chia/repos/OpenChia/benchmark/asta_bench; R=/home/chia/repos/OpenChia; E=$R/gpal/episodic_workflow/root; T=$R/runs/bench/asta/official/<a new name>
#   $S/setup.sh litqa2_validation $T --model inkling-2-small --show $E -- /usr/bin/env -C $R $R/.venv/bin/python -B -m episode_runtime --episodes $E --problem /task/instruction.md --work /work --out {trial}/gpal --model-url http://127.0.0.1:8081/v1 --model inkling-2-small --effort high
#   $S/grade.sh $T
#
# The same line again takes up a run that was cut off: the samples already ended are kept, and one that was under
# way continues from its own record in its own trial folder. While it runs, `BENCH_ROUND=$T/round.txt
# .venv/bin/python -B benchmark/common/watch.py line` shows each sample's trial.
#
# What is particular to one benchmark of the suite is in its folder here (benchmark_of in harness.sh): keys.sh, the
# judge's key and what loading its task needs; fix.py, a fix of its tool code; graded_in_the_run, when its scorer
# can only be run while the sample's room still stands.
#
# A start the benchmark's search service turned away while the task loaded (429, no sample begun) is set aside as void
# and made again, at most three times.
set -uo pipefail
. "$(dirname "${BASH_SOURCE[0]}")/places.sh"
usage="setup.sh TASK[/SAMPLE] TRIAL --model NAME [--at-once N] [--gap S] [--limit N] [--sample ID]... [--show FOLDER]... -- ARGV...  |  setup.sh TASK TRIAL --answers DIR"
[ $# -ge 2 ] || { echo "$usage" >&2; exit 1; }
task=$1; trial=$(realpath -m "$2"); shift 2
name=${task%%/*}; samples=(); [ "$name" != "$task" ] && samples=("${task#*/}")
model= at_once=4 gap=180 limit= answers_dir=
while [ $# -gt 0 ] && [ "$1" != "--" ] && [ "$1" != "--show" ]; do
  case $1 in
    --model) model=$2 ;; --at-once) at_once=$2 ;; --gap) gap=$2 ;; --limit) limit=$2 ;;
    --sample) samples+=("$2") ;; --answers) answers_dir=$(realpath -e "$2") || exit 1 ;;
    *) echo "setup.sh: $1 is not an option; $usage" >&2; exit 1 ;;
  esac
  shift 2
done
inside=() shown=()
if [ -z "$answers_dir" ]; then
  . "$COMMON/shown.sh"
  [ -n "$model" ] || { echo "setup.sh: --model is needed; nothing was written" >&2; exit 1; }
elif [ $# -gt 0 ]; then
  echo "setup.sh: with --answers nothing is run, so it takes no command; nothing was written" >&2; exit 1
fi
. "$SUITE/harness.sh"
mapfile -t lacks < <(lacking)
if [ ${#lacks[@]} -gt 0 ]; then
  printf 'setup.sh: nothing was written; the task cannot be loaded without:\n' >&2; printf '  - %s\n' "${lacks[@]}" >&2; exit 1
fi
file=$(task_file "$name")
[ -n "$file" ] || { echo "setup.sh: the benchmark defines no task $name; nothing was written" >&2; exit 1; }
bench=$(benchmark_of "$file")
[ -n "$bench" ] && [ -f "$bench/keys.sh" ] && . "$bench/keys.sh"
# A scorer that reads the sample's room (its container) can only be run while that room stands, so such a task is
# scored by the harness in this run; grade.sh then takes those scores as they are.
score=(--no-score); [ -n "$bench" ] && [ -f "$bench/graded_in_the_run" ] && score=()
as_json() { /usr/bin/python3 -I -c 'import json, sys; print(json.dumps(sys.argv[1:]))' "$@"; }
say() { echo "$(date +%H:%M:%S) $*"; }

if [ -f "$trial/run.json" ]; then
  # Taken up: the harness runs again the samples of its log that did not end, each in its own trial folder.
  given=$(as_json "${inside[@]}")
  /usr/bin/python3 -I -c 'import json, sys; sys.exit(json.load(open(sys.argv[1])).get("command", []) != json.loads(sys.argv[2]))' \
    "$trial/run.json" "$given" || { echo "setup.sh: $trial was set up with another command; nothing was started" >&2; exit 1; }
  logs=("$trial"/logs/*.eval)
  [ -e "${logs[0]}" ] && [ ${#logs[@]} -eq 1 ] || { echo "setup.sh: $trial/logs holds ${#logs[@]} logs, not one; nothing was started" >&2; exit 1; }
  aside=$trial/interrupted-logs; mkdir -p "$aside"; mv "${logs[0]}" "$aside/"
  held=$aside/$(basename "${logs[0]}")
  at_once=$(/usr/bin/python3 -I -c 'import json, sys; print(json.load(open(sys.argv[1])).get("at_once", 4))' "$trial/run.json")
  say "taking up $trial"
  (cd "$trial" && ASTA_START_GAP=0 "$HARNESS/bin/inspect" eval-retry "$held" "${score[@]}" --max-samples "$at_once" \
    --no-fail-on-error --log-dir "$trial/logs" --log-buffer 1 --display plain) >> "$trial/harness.out" 2>&1 < /dev/null
  code=$?
  say "the harness ended (exit $code); grade it with: $SUITE/grade.sh $trial"
  exit $code
fi

if [ -e "$trial/logs" ] || [ -e "$trial/harness.out" ]; then
  echo "setup.sh: $trial holds a run of the harness that setup.sh did not set up; nothing was written" >&2; exit 1
fi
mkdir -p "$trial"
if [ -n "$answers_dir" ]; then
  mapfile -t samples < <(find "$answers_dir" -mindepth 1 -maxdepth 1 \( -type f -o -type l \) -printf '%f\n' | sort)
  [ ${#samples[@]} -gt 0 ] || { echo "setup.sh: $answers_dir holds no file, so there is nothing to grade" >&2; rmdir "$trial"; exit 1; }
  solver=(--solver "$SUITE/fixed_answer.py@fixed_answer" -S answers="$answers_dir")
else
  commit=$(git -C "$R" rev-parse HEAD)
  folders=(); for ((i = 1; i < ${#shown[@]}; i += 3)); do folders+=("${shown[i]}"); done  # shown.sh: --ro-bind F F
  solver=(--solver "$SUITE/solver.py@room" -S trials="$trial/trials" -S model="$model" -S show="$(as_json "${folders[@]}")"
          -S command="$(as_json "${inside[@]}")" -S gap="$gap" -S commit="git:$commit" -S listing="$trial/round.txt")
  [ -n "$bench" ] && [ -f "$bench/fix.py" ] && solver+=(-S fix="$bench/fix.py")
fi
pick=(); [ -n "$limit" ] && pick+=(--limit "$limit")
[ ${#samples[@]} -gt 0 ] && pick+=(--sample-id "$(IFS=,; echo "${samples[*]}")")
# What was set up, as it was given; the answers' files by name, size and hash, so the graded files are known.
/usr/bin/python3 -I - "$trial/run.json" "$task" "$name" "$file" "${bench:-}" "$model" "$at_once" "$gap" "$limit" "$answers_dir" "$R" "${#score[@]}" \
  "$(as_json "${samples[@]}")" "$(as_json "${inside[@]}")" "$(as_json "${solver[@]}")" <<'PY'
import hashlib, json, subprocess, sys, time
from pathlib import Path
out, task, name, file, bench, model, at_once, gap, limit, answers, repo, no_score, samples, command, solver = sys.argv[1:]
git = lambda *words: subprocess.run(["git", "-C", repo, *words], capture_output=True, text=True).stdout.strip()
commit = git("rev-parse", "HEAD")
made = {"task": name, "task_file": file, "benchmark_folder": bench or None, "samples": json.loads(samples) or None,
        "limit": int(limit) if limit else None, "scored_by_the_harness_in_the_run": no_score == "0",
        "started": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "solver": json.loads(solver)}
if answers:
    made["answers"] = {f.name: {"file": str(f.resolve()), "bytes": len(f.read_bytes()), "sha256": hashlib.sha256(f.read_bytes()).hexdigest()}
                       for f in sorted(Path(answers).iterdir()) if f.is_file()}
else:
    made.update(command=json.loads(command), model=model, at_once=int(at_once), gap=float(gap), commit=commit,
                commit_on_a_remote=bool(git("branch", "-r", "--contains", commit)),
                files_that_differ_from_the_commit=git("status", "--porcelain").splitlines())
Path(out).write_text(json.dumps(made, indent=2) + "\n", encoding="utf-8")
PY
say "set up $task in $trial"
for attempt in 1 2 3; do
  (cd "$trial" && "$HARNESS/bin/inspect" eval "$file@$name" --model none/none "${solver[@]}" "${pick[@]}" "${score[@]}" \
    --max-samples "$at_once" --no-fail-on-error --log-dir "$trial/logs" --display plain --log-buffer 1) >> "$trial/harness.out" 2>&1 < /dev/null
  code=$?
  # No sample began and the service said 429 while the task loaded: nothing was run. The log of that start is set
  # aside, because a second log of the task in logs/ would make the run ungradable.
  if [ $code -eq 0 ] || [ -e "$trial/round.txt" ] || [ -n "$answers_dir" ] || ! grep -q 429 "$trial/harness.out" || [ $attempt -eq 3 ]; then break; fi
  [ -d "$trial/logs" ] && mv "$trial/logs" "$trial/void-logs-$attempt"
  mv "$trial/harness.out" "$trial/void-harness-$attempt.out"
  say "void start $attempt: the search service answered 429 while the task loaded; starting again in 120s"
  sleep 120
done
say "the harness ended (exit $code); grade it with: $SUITE/grade.sh $trial"
exit $code
