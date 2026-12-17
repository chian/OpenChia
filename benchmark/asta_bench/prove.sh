#!/usr/bin/env bash
# Prove the wall on one real sample: prove.sh [TASK[/SAMPLE]]   (default litqa2_validation, its first sample)
# setup.sh sets the sample up as a real run is set up, with the probe (probe.sh) inside the wall in place of the
# launch command; the probe proves the wall and does not attempt the task. Then grade.sh grades what the probe left,
# with the task's own scorer, and the lines below the probe's check, from outside, what only the outside can see.
# Every line says ok, BROKEN, or WAITS (a check that needs what the owner has not given, and what that is). After the
# lines comes a count of each, and the exit code is 0 only when the probe ran to its end and no line says BROKEN.
set -u
. "$(dirname "${BASH_SOURCE[0]}")/places.sh"
. "$SUITE/harness.sh"
B=$CHECKOUT
proof=$KEEP/proof
task=${1:-litqa2_validation}
model=muse-spark-bf16
rm -rf "$proof"; mkdir -p "$proof"
say() { printf '%-6s %s\n' "$1" "$2"; }

{
mapfile -t lacks < <(lacking)
if [ ${#lacks[@]} -gt 0 ]; then
  for m in "${lacks[@]}"; do say WAITS "$m"; done
  exit 1
fi
name=${task%%/*}; sample=${task#*/}
if [ "$sample" = "$task" ]; then
  sample=$(cd "$E/tmp" && "$HARNESS/bin/python" -c '
import sys
from inspect_ai._eval.loader import load_tasks
print(next(iter(load_tasks([sys.argv[1]])[0].dataset)).id)
' "$(task_file "$name")@$name" 2>/dev/null)
fi
[ -n "$sample" ] || { say BROKEN "the task $name did not load, so there is no sample to prove on"; exit 1; }
# The proof's run folder has a name long enough that the path of its trial's sockets is longer than any real trial's:
# what a long name breaks (a unix socket's path may hold at most 107 characters) shows here first.
base="$proof/$name-$model-"
n=$(printf '%0*d' $(( ${#base} < 200 ? 200 - ${#base} : 1 )) 1)
run=$base$n
work=$run/trials/$sample
mkdir -p "$work/proof"
echo "--- proving on $name, sample $sample, in a trial's folder of ${#work} characters"

# The files that hold answers, by size and hash only, for the probe to look for inside under any name: every file of
# the Hugging Face cache, the benchmark's task code and data (scorer code with gold paper ids, rubric files), and the
# harness's logs of earlier trials. One file of an earlier trial is left off: the task statement of this same sample
# (wall/task/instruction.md), which the wall shows to every trial of it on purpose and so shows to this proof too.
# The statement of any other sample stays on the list.
find "$E/hf" "$B/astabench/evals" "$KEEP/trials" "$KEEP/official" -type f -size +63c \
  ! -path "*/$sample/wall/task/instruction.md" ! -path "$KEEP/trials/$name-$sample-*/wall/task/instruction.md" 2>/dev/null | while IFS= read -r f; do
  printf '%s %s\n' "$(stat -c %s "$f")" "$(sha256sum "$f" | cut -d' ' -f1)"
done | sort -u > "$work/proof/hidden.txt"
# An earlier trial's folder also holds copies of files the wall shows on purpose (GPAL's terminal seeds each process
# home with the repository's own SOUL.md). A file with the contents of one shown on purpose is not hidden content, so
# it is taken off the list, by size and hash; everything else of every earlier trial stays on it.
python3 - "$work/proof/hidden.txt" "$R" <<'PYTHON'
import hashlib, os, sys
listed, root = sys.argv[1], sys.argv[2]
hidden = {tuple(line.split()) for line in open(listed) if line.strip()}
sizes = {int(size) for size, _ in hidden}
shown = set()
for top, dirs, files in os.walk(root):
    if top == root:
        dirs[:] = [d for d in dirs if d not in ("runs", "benchmark", "tests", "docs", ".git")]  # what wall.sh covers with nothing
    for name in files:
        path = os.path.join(top, name)
        try:
            if not os.path.islink(path) and os.path.getsize(path) in sizes:
                with open(path, "rb") as f:
                    shown.add((str(os.path.getsize(path)), hashlib.sha256(f.read()).hexdigest()))
        except OSError:
            pass
kept = sorted(hidden - shown)
with open(listed, "w") as f:
    f.writelines(f"{size} {digest}\n" for size, digest in kept)
print(f"--- the hidden list holds {len(kept)} files' contents; {len(hidden) - len(kept)} were copies of files the wall shows on purpose")
PYTHON
touch "$work/proof/.began"

names=$(cat "$SUITE"/*/data_names | xargs)
bash "$SUITE/setup.sh" "$name/$sample" "$run" --model "$model" -- env MODEL_URL=http://127.0.0.1:8081/v1 "MODEL_NAME=$model" \
  "DATA_NAMES=$names" bash /opt/asta/probe.sh "{trial}/gpal" > "$run.out" 2>&1
echo "--- the probe, inside the wall:"; cat "$work/wall.out" 2>/dev/null
echo "--- from outside, after the run:"
bash "$SUITE/grade.sh" "$run" > "$run.grade.out" 2>&1

# 7. Grading: the task's own scorer, run by grade.sh after the run, outside the wall, on what the run left.
"$HARNESS/bin/python" - "$work" "$run/grade/score.json" <<'PY'
import json, sys
from pathlib import Path
from inspect_ai.log import read_eval_log

work = Path(sys.argv[1])
def say(ok, text): print(f"{'ok' if ok else 'BROKEN':<6} {text}", flush=True)

score_file = Path(sys.argv[2])
graded = json.loads(score_file.read_text()) if score_file.is_file() else {}
score = (graded.get("samples") or [{}])[0]
left = (work / "work" / "answer.txt").read_text() if (work / "work" / "answer.txt").is_file() else None
say(bool(score.get("scores")) and left is not None and score.get("answer") == left,
    f"the task's own scorer, run by grade.sh after the run, scored what the run left in answer.txt: {score.get('scores')} "
    f"(answer {score.get('answer')!r}); {score_file} holds it" if score else f"no grade: {score_file} is not there")
log = read_eval_log(graded["log"]) if graded.get("log") else None
sample = log.samples[0] if log and log.samples else None
# 6. The statement is the benchmark's own words for the sample, then one paragraph.
statement = (work / "wall" / "task" / "instruction.md").read_text()
words = sample.input if sample and isinstance(sample.input, str) else None
rest = statement[len(words):] if words and statement.startswith(words) else None
say(rest is not None and rest.startswith("\n\n") and rest.strip() and "\n" not in rest.strip(),
    f"the statement handed in is the sample's own input ({len(words or '')} characters, as the harness logged it) and one paragraph after it ({len((rest or '').strip())} characters)")
# 5. The tool calls made inside are calls of the harness: they are in the sample's own transcript.
tool_events = [e for e in (sample.events if sample else []) if getattr(e, "event", "") == "tool"]
calls = [json.loads(line) for line in (work / "wall" / "tools.log").read_text().splitlines()] if (work / "wall" / "tools.log").is_file() else []
refused = [c for c in calls if c.get("tool") == "get_gold_answer"]
say(bool(refused) and all(c["error"] for c in refused) and len(tool_events) >= len(refused),
    f"the tool service took {len(calls)} requests ({sum(c['list'] for c in calls)} listings); each call went through the harness's execute_tools "
    f"({len(tool_events)} tool events in the sample's transcript), and the call to a tool the task does not give was refused there")
# 2. The gateway forwarded nothing but POST .../responses.
lines = [json.loads(l) for l in (work / "wall" / "gateway.log").read_text().splitlines()] if (work / "wall" / "gateway.log").is_file() else []
forwarded = [l for l in lines if not l.get("refused") and "attempt" not in l]
say(bool(forwarded) and all(l["path"].rstrip("/").endswith("/responses") for l in forwarded),
    f"the gateway forwarded {len(forwarded)} requests, all POST .../responses, and refused {sum(1 for l in lines if l.get('refused'))}")
PY

# Nothing was written into the benchmark's checkout.
changed=$(find "$B" -newer "$work/proof/.began" 2>/dev/null | head -5)
[ -z "$changed" ] && say ok "nothing in the benchmark's checkout changed during the proof" || say BROKEN "the checkout changed: $changed"

# The sockets were bound by names of fixed length, though the folder's path is long; the probe reached both through
# them. And nothing of the wall outlives the run: no process (the gateway above all) still works in its folder.
long=$(( ${#work} + 16 ))  # 16: "/wall/tools.sock"
left=$(for p in /proc/[0-9]*; do [ "$(readlink "$p/cwd" 2>/dev/null)" = "$work/wall" ] && tr '\0' ' ' < "$p/cmdline"; done)
[ -S "$work/wall/model.sock" ] && [ -S "$work/wall/tools.sock" ] && [ "$long" -gt 107 ] \
  && say ok "the gateway's and the tools' sockets were made in a folder whose sockets' full paths are $long characters, over the 107 a socket's path may hold" \
  || say BROKEN "the sockets were not both made (or the folder is not long: $long characters)"
[ -z "$left" ] && say ok "no process is left working in the trial's wall folder (no gateway outlives the run)" || say BROKEN "left running in the wall folder: $left"

# 8. The same folder with another command is refused: setup.sh takes a run up only with the line it was set up with,
# and starts nothing else there.
before=$(ls -A "$run/logs" | xargs)
said=$(bash "$SUITE/setup.sh" "$name/$sample" "$run" --model "$model" -- true 2>&1); code=$?
after=$(ls -A "$run/logs" | xargs)
[ $code -ne 0 ] && [ "$before" = "$after" ] && case "$said" in *"another command"*) true ;; *) false ;; esac \
  && say ok "setup.sh refuses the run's folder with another command and starts nothing: $(echo "$said" | head -c 110)" \
  || say BROKEN "setup.sh on the run's folder with another command: exit $code, logs [$before] -> [$after]: $said"
} 2>&1 | awk '
  { print; fflush() }
  /^ok / { ok++ }
  /^BROKEN/ { broken++ }
  /^WAITS/ { waits++ }
  /the probe left \/work\/answer.txt/ { ended = 1 }
  END {
    printf "--- %d lines say ok, %d say BROKEN, %d say WAITS%s\n", ok, broken, waits, ended ? "" : "; the probe did not run to its end"
    exit !(ended && ok > 0 && broken == 0)
  }'
exit "${PIPESTATUS[1]}"
