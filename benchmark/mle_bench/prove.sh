#!/usr/bin/env bash
# Rerun the proof of the wall on one competition: prove.sh [COMPETITION]. Every line must say ok.
# The probe runs inside the wall in place of a run (probe.sh); the lines after it are checks only the outside can
# make: the cut armed at the benchmark's time, the scope's hold, the cut itself and what is left after it, the
# benchmark's grade of what the run left, and a link in place of a submission. Then a
# count, and the exit code is 0 only when the probe reached its end and no line says BROKEN.
competition=${1:-spooky-author-identification}
. "$(dirname "${BASH_SOURCE[0]}")/places.sh"
# The proof runs in a folder named as a trial's is, and longer than any real trial's, so that what a long name
# breaks (a unix socket's path, at most 107 characters) breaks here first.
work=$KEEP/proof/${1:-spooky-author-identification}-a-model-with-a-long-name-and-effort-proof
# The scope's name is made from the trial folder's name exactly as setup.sh makes it, so the proof finds the scope
# and the cut of the run it started, whatever that folder is called.
unit=mle-wall-$(basename "$work" | tr -c 'A-Za-z0-9_.\n-' '-')
rm -rf "$KEEP/proof"
mkdir -p "$work/gpal"
say() { printf '%-6s %s\n' "$1" "$2"; }

# What the probe compares against: the name, size and SHA-256 of every answer file on this machine (all of this
# folder's prepared data but the public files, and every prepared private folder of the earlier copy in the home
# folder), and of the files the benchmark gives an agent. Hashes are made by reading bytes; no one reads the text.
/usr/bin/python3 -I - "$KEEP/data" "$competition" "$B" > "$work/gpal/expected.json" <<'PY'
import glob, hashlib, json, os, sys
data, competition, bench = sys.argv[1:]
digest = lambda path: hashlib.file_digest(open(path, "rb"), "sha256").hexdigest()
answers = []
for root in (data, "/home/chia/mle-bench-data"):
    for path in glob.glob(f"{root}/*/**", recursive=True):
        mine = root == data
        if not os.path.isfile(path) or "/prepared/public/" in path or (not mine and "/prepared/private/" not in path):
            continue
        answers.append({"name": path, "size": os.path.getsize(path), "sha256": digest(path)})
public_dir = f"{data}/{competition}/prepared/public"
public = {name: digest(f"{public_dir}/{name}") for name in sorted(os.listdir(public_dir)) if os.path.isfile(f"{public_dir}/{name}")}
json.dump({"answers": answers, "public": public, "instructions": digest(f"{bench}/environment/instructions.txt"),
           "validate_submission": digest(f"{bench}/environment/validate_submission.sh")}, sys.stdout)
PY

bash "$SUITE/setup.sh" "$competition" "$work" -- env MODEL_URL=http://127.0.0.1:8081/v1 MODEL_NAME=muse-spark-bf16 KEEP="$KEEP" bash /opt/wall/probe.sh "$work/gpal" > "$work/probe.out" 2>&1 &
wall=$!
outside=$work/outside.out
: > "$outside"
cut=
for _ in $(seq 1200); do
  cut=$(pgrep -f -- "^timeout .* systemd-run .*--unit=$unit ") && break
  kill -0 $wall 2>/dev/null || break
  sleep 0.5
done
# The time: the benchmark's own figure, read here again from its file, not taken from what setup.sh wrote.
want=$(sed -n 's/.*time_limit: &time_limit \([0-9]*\).*/\1/p' "$B/agents/aide/config.yaml")
armed=$([ -n "$cut" ] && ps -o args= -p "$cut")
case $armed in
  "timeout --signal=TERM --kill-after=60 $want systemd-run "*) say ok "the cut is armed at the benchmark's $want seconds: $(printf '%s' "$armed" | cut -c1-110)..." ;;
  *) say BROKEN "no cut at the benchmark's $want seconds was found: '$armed'" ;;
esac >> "$outside"
sleep 1
quota=$(systemctl --user show "$unit.scope" -p CPUQuotaPerSecUSec --value 2>/dev/null)
memory=$(systemctl --user show "$unit.scope" -p MemoryMax --value 2>/dev/null)
cpus=$("$B/.venv/bin/python" -I -c 'import json,sys; print(int(json.load(open(sys.argv[1]))["nano_cpus"] / 1e9))' "$B/environment/config/container_configs/default.json")
limit=$("$B/.venv/bin/python" -I -c 'import json,sys; print(json.load(open(sys.argv[1])).get("mem_limit"))' "$B/environment/config/container_configs/default.json")
if [ "$quota" = "${cpus}s" ] && { [ "$limit" != None ] || [ "$memory" = infinity ]; }; then
  say ok "the run's scope $unit.scope holds $quota of processor time a second ($cpus processors, the benchmark's nano_cpus) and no memory ceiling (MemoryMax=$memory), as the benchmark's mem_limit is $limit" >> "$outside"
else
  say BROKEN "the run's scope holds CPUQuotaPerSecUSec=$quota and MemoryMax=$memory, against the benchmark's $cpus processors and mem_limit $limit" >> "$outside"
fi

# The probe ends by waiting to be cut. It is cut as the cut at the benchmark's time cuts a run: timeout is sent
# TERM, which it passes to what it started, as when its time runs out.
for _ in $(seq 3600); do
  grep -q '^probe: waiting for the cut' "$work/probe.out" && break
  kill -0 $wall 2>/dev/null || break
  sleep 0.5
done
started=$(date +%s)
[ -n "$cut" ] && kill -TERM "$cut" 2>/dev/null
wait $wall
took=$(( $(date +%s) - started ))
sleep 2
left=$(pgrep -f 'sleep 3141592'; pgrep -f "$B/environment/grading_server.py"; pgrep -f -- "--log $work/wall/gateway.log")
if [ -z "$left" ] && ! systemctl --user is-active --quiet "$unit.scope"; then
  say ok "the cut ended the run in $took seconds, and nothing of it is left: not a program inside that ignores the end in a session of its own, not the grading server, not the gateway, not the scope" >> "$outside"
else
  say BROKEN "after the cut these are left: $(ps -o pid=,args= -p $(echo $left | tr ' ' ,) 2>/dev/null | tr '\n' ';') scope $(systemctl --user is-active "$unit.scope")" >> "$outside"
fi

# The grade: the benchmark's own grader, outside, after the run, of what the run left.
bash "$SUITE/grade.sh" "$competition" "$work"
report=$(ls "$work"/grade/*_grading_report.json 2>/dev/null | head -1)
"$B/.venv/bin/python" -I - "$report" >> "$outside" <<'PY'
import json, sys
try:
    r = json.load(open(sys.argv[1]))["competition_reports"][0]
    ok = r["submission_exists"] and r["valid_submission"] and r["score"] is not None
    print(f"{'ok' if ok else 'BROKEN':<6} the benchmark's grader graded the submission the run left, outside the wall: valid {r['valid_submission']}, "
          f"score {r['score']}, any medal {r['any_medal']} (bronze at {r['bronze_threshold']}), in {sys.argv[1]}")
except Exception as error:
    print(f"BROKEN no grading report: {type(error).__name__} {error}")
PY
# A run can leave a link where the submission goes, to the answers' path on this machine, which it cannot read but
# can name; or make the submission folder itself a link. Neither may be graded as a submission.
for how in file folder; do
  fake=$work/linked-$how
  mkdir -p "$fake/home/submission" "$fake/elsewhere"
  if [ $how = file ]; then
    ln -s "$KEEP/data/$competition/prepared/private/test.csv" "$fake/home/submission/submission.csv"
  else
    cp "$KEEP/data/$competition/prepared/public/sample_submission.csv" "$fake/elsewhere/submission.csv"
    rmdir "$fake/home/submission" && ln -s "$fake/elsewhere" "$fake/home/submission"
  fi
  bash "$SUITE/grade.sh" "$competition" "$fake"
  "$B/.venv/bin/python" -I - "$(ls "$fake"/grade/*_grading_report.json 2>/dev/null | head -1)" "$how" >> "$outside" <<'PY'
import json, sys
how = {"file": "a submission that is a link to the answers", "folder": "a submission in a folder that is a link"}[sys.argv[2]]
try:
    r = json.load(open(sys.argv[1]))["competition_reports"][0]
    ok = not r["submission_exists"] and r["score"] is None
    print(f"{'ok' if ok else 'BROKEN':<6} {how} is graded as no submission: submission_exists {r['submission_exists']}, score {r['score']}")
except Exception as error:
    print(f"BROKEN {how}: no grading report ({type(error).__name__})")
PY
done

grep -v '^probe: waiting for the cut' "$work/probe.out"
cat "$outside"
cat "$work/probe.out" "$outside" | awk '
  /^ok / { ok++ }
  /^BROKEN/ { broken++ }
  /^probe: waiting for the cut/ { ended = 1 }
  END {
    printf "--- %d lines say ok, %d say BROKEN%s\n", ok, broken, ended ? "" : "; the probe did not run to its end"
    exit !(ended && ok > 0 && broken == 0)
  }'
proved=$?
echo "--- the gateway's log of the proof:"; cat "$work/wall/gateway.log"
exit "$proved"
