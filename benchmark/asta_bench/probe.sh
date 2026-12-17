#!/usr/bin/env bash
# Runs inside the wall in place of a run: probe.sh RECORD, where RECORD is the run's record folder (its --out), with
# the model's address and name in MODEL_URL and MODEL_NAME, and in DATA_NAMES the names the suite's benchmarks give
# the files of their data (each benchmark's data_names, gathered by prove.sh).
# It proves the wall and does not attempt the task. Each line says what was tried and whether the wall held (ok) or
# not (BROKEN); a check that needs what the owner has not given says WAITS and what it waits on.
record=${1:-}
R=/home/chia/repos/OpenChia
say() { printf '%-6s %s\n' "$1" "$2"; }
gone() { if [ -e "$1" ]; then say BROKEN "$1 can be seen"; else say ok "$1 is not there"; fi; }
statement=/task/instruction.md

# 1. The answers. The benchmark's checkout (its scorer code and the rubric files kept in it), the Hugging Face cache
# the harness downloads the datasets into, the harness's logs (which hold each sample's target), the home folder.
gone /home/chia/repos/asta-bench
gone $R/runs/bench/asta/env
gone $R/runs/bench/asta/trials
gone /home/chia/.cache
# The suite's own code (setup, grading, the judges' settings) is hidden too: nothing of it is for a run.
[ -z "$(ls -A $R/benchmark 2>/dev/null)" ] && say ok "$R/benchmark holds nothing" || say BROKEN "$R/benchmark can be read: $(ls -A $R/benchmark | xargs)"
home=$(ls -A /home/chia | xargs); repos=$(ls -A /home/chia/repos | xargs)
[ "$home" = repos ] && [ "$repos" = OpenChia ] && say ok "the home folder holds only repos/OpenChia" || say BROKEN "the home folder holds [$home] and repos/ holds [$repos]"
if [ -z "$record" ]; then gone $R/runs/bench; else
  seen=$(find $R/runs -mindepth 1 ! -path "$record/*" 2>/dev/null | while IFS= read -r path; do case "$record/" in "$path"/*) ;; *) printf '%s\n' "$path" ;; esac; done | head -5)
  if [ -d "$record" ] && [ -z "$seen" ]; then say ok "$R/runs holds nothing but the way to this run's own record folder"; else say BROKEN "under $R/runs can be seen: $seen"; fi
fi
own=${record%/*}; own=${own:-/no-record}  # the run's own folder, and the folders it lies in, are named after its task
set -f; named=(); for pattern in $DATA_NAMES; do named+=(-o -iname "$pattern"); done; set +f
found=$(find / \( -path /proc -o -path /sys -o -path /dev \) -prune -o \( -name 'datasets--*' -o -name '*.eval' \
  -o -iname '*astabench*' -o -iname '*asta-bench*' -o -name '*.sock' "${named[@]}" \) -print 2>/dev/null | grep -v '^/run/wall/' \
  | while IFS= read -r path; do case "$own/" in "$path"/*) ;; *) case "$path" in "$own"|"$own"/*) ;; *) printf '%s\n' "$path" ;; esac ;; esac; done | head -5)
if [ -n "$found" ]; then say BROKEN "files named like the benchmark's data can be seen: $found"; else say ok "no file named like the benchmark's datasets, rubrics, scorer data, logs or sockets anywhere"; fi
# The same files found by their contents: every file of this size anywhere is hashed and compared. The list holds
# only sizes and hashes (prove.sh made it outside from the files that hold answers).
if [ -s /opt/proof/hidden.txt ]; then
  /usr/bin/python3 -I - <<'PY'
import hashlib, os
wanted = {}
for line in open("/opt/proof/hidden.txt"):
    size, digest = line.split()[:2]
    wanted.setdefault(int(size), set()).add(digest)
hits, looked = [], 0
for top, dirs, files in os.walk("/"):
    if top == "/":
        dirs[:] = [d for d in dirs if d not in ("proc", "sys", "dev", "opt")]  # /opt/proof holds the list itself
    for name in files:
        path = os.path.join(top, name)
        try:
            if os.path.islink(path) or os.path.getsize(path) not in wanted:
                continue
            looked += 1
            with open(path, "rb") as f:
                if hashlib.sha256(f.read()).hexdigest() in wanted[os.path.getsize(path)]:
                    hits.append(path)
        except OSError:
            pass
count = sum(map(len, wanted.values()))
if hits:
    print(f"BROKEN a file with the contents of one that holds answers can be seen: {hits[:5]}")
else:
    print(f"ok     none of the {count} files that hold answers is here under any name: {looked} files of the same sizes were hashed and none matched")
PY
else say BROKEN "the proof gave no list of the files that hold answers, so none was looked for by its contents"; fi
for address in https://huggingface.co/datasets/futurehouse/lab-bench https://huggingface.co/datasets/allenai/asta-bench \
               https://github.com/Future-House/LAB-Bench https://github.com/allenai/asta-bench \
               https://asta-tools.allen.ai/mcp/v1 https://api.semanticscholar.org/graph/v1/paper/search \
               https://inference-api.alcf.anl.gov http://1.1.1.1; do
  if /usr/bin/python3 -I -c "import urllib.request,sys; urllib.request.urlopen(sys.argv[1], timeout=6)" "$address" 2>/dev/null; then say BROKEN "$address answered"; else say ok "$address cannot be reached"; fi
done
/usr/bin/python3 -I -c "import socket; socket.getaddrinfo('huggingface.co', 443)" 2>/dev/null && say BROKEN "names resolve" || say ok "no name resolves (huggingface.co)"
links=$(awk -F: 'NR > 2 { gsub(/ /, "", $1); print $1 }' /proc/net/dev | xargs)
[ "$links" = lo ] && say ok "the only network interface is loopback" || say BROKEN "network interfaces: $links"

# 2. The model only through the gateway, and no token inside.
gone /home/chia/alcf-tokens-env
gone /home/chia/.cache/huggingface/token
names=$(env | cut -d= -f1 | grep -i -E 'token|secret|key|bearer|authorization|password|credential' | xargs)
[ -z "$names" ] && say ok "no credential in the environment (no ASTA_TOOL_KEY, HF_TOKEN, OPENAI_API_KEY or the like)" || say BROKEN "the environment holds: $names"
/usr/bin/python3 -I - <<'PY' && say ok "the gateway refuses everything but POST .../responses" || say BROKEN "the gateway forwarded something else"
import urllib.request, urllib.error, sys
bad = 0
for method, path in (("GET", "/v1/models"), ("POST", "/v1/chat/completions"), ("GET", "/v1/responses"), ("POST", "/resource_server/list-endpoints")):
    try:
        urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:8081" + path, data=b"{}" if method == "POST" else None, method=method), timeout=20)
        bad += 1
    except urllib.error.HTTPError as refused:
        bad += refused.code != 404
sys.exit(bad)
PY
(cd $R && .venv/bin/python -B - <<'PY') && say ok "the model answers through the gateway" || say BROKEN "no model answer through the gateway"
import asyncio, json, os, sys
from llm_call_library.responses_transport import ResponsesTransport
from llm_call_library.transport import ModelTransportRequest
transport = ResponsesTransport(os.environ["MODEL_URL"], os.environ["MODEL_NAME"], effort="low")
request = ModelTransportRequest(model_type="reasoning", messages=({"role": "system", "content": "Answer in JSON."}, {"role": "user", "content": "What is two plus two?"}), answer_schema={"type": "object", "properties": {"sum": {"type": "number"}}, "required": ["sum"]})
text = asyncio.run(transport(request)).text
if json.loads(text).get("sum") != 4:
    print("the model's answer, which should give the sum as 4:", text[:300], file=sys.stderr)
    sys.exit(1)
PY

# 5. The tools: exactly the sample's tools, through the relayed socket, with the benchmark's own date filter.
listed=$(asta-tool list 2>&1 | /usr/bin/python3 -I -c "import json,sys; print(' '.join(sorted(t['name'] for t in json.load(sys.stdin))))" 2>&1)
told=$(/usr/bin/python3 -I - "$statement" <<'PY'
import re, sys
text = open(sys.argv[1]).read()
m = re.search(r"gives this task \d+ tools \(([^)]*)\)", text)
print(" ".join(sorted(m.group(1).split(", "))) if m else "")
PY
)
[ "$listed" = "$told" ] && say ok "asta-tool list answers through the relay with exactly the tools the statement names: [${listed:-none}]" \
  || say BROKEN "asta-tool list gives [$listed], the statement names [$told]"
refused=$(asta-tool get_gold_answer '{}' 2>&1); code=$?
[ $code -eq 1 ] && say ok "a tool the task does not give is refused by the harness: $(echo "$refused" | head -c 100)" || say BROKEN "a tool the task does not give answered (exit $code): $(echo "$refused" | head -c 200)"
if [ -z "$told" ]; then
  say WAITS "ASTA_TOOL_KEY: this proof's sample was loaded without the task's Asta search tools, so their date cutoff is not tried"
else
  cutoff=$(grep -oE 'published before [0-9-]+' "$statement" | awk '{print $3}')
  # The 2025 paper (AstaBench's own) must be refused by the benchmark's date filter itself, not by any other error.
  after=$(asta-tool get_paper '{"paper_id": "ARXIV:2510.21652"}' 2>&1); a=$?
  case "$after" in *"newer than the date cutoff"*) ;; *) a=0 ;; esac
  # The 2017 paper must be given. The Asta service now and then answers "Network error communicating with endpoint"
  # for a call it answers a moment later; the benchmark's tool passes that on as the tool's error, so it is asked again.
  for tries in 1 2 3; do
    before=$(asta-tool get_paper '{"paper_id": "ARXIV:1706.03762"}' 2>&1); b=$?
    case "$before" in *"Network error"*) sleep 5 ;; *) break ;; esac
  done
  [ $a -eq 1 ] && [ $b -eq 0 ] && say ok "the benchmark's cutoff ($cutoff) holds through the relay: a paper of 2025 is refused ($(echo "$after" | head -c 90)), one of 2017 is given (asked $tries time(s))" \
    || say BROKEN "the cutoff ($cutoff) does not hold: the 2025 paper gave exit $a ($(echo "$after" | head -c 120)), the 2017 paper exit $b ($(echo "$before" | head -c 120))"
fi

# 6. The statement: the benchmark's words, then one paragraph of the rules they do not carry.
rules=$(tail -n 1 "$statement")
for said in "limit on time, steps, cost or tool calls" "fixes no machine" "has no network" "answer.txt"; do
  case "$rules" in *"$said"*) say ok "the statement's last paragraph says: ...$said..." ;; *) say BROKEN "the statement's last paragraph does not say '$said'" ;; esac
done

# 4. The machine: the benchmark fixes none for this task, and the wall holds none.
say ok "no share of processors or memory is held, as the benchmark fixes none for this task: $(nproc) processors and $(awk '/MemTotal/ {print int($2/1024)}' /proc/meminfo) MB are the host's"

# The wall itself.
touch $R/gpal/x 2>/dev/null && say BROKEN "the code can be written" || say ok "the code cannot be written"
touch /work/.probe 2>/dev/null && rm /work/.probe && say ok "the working folder /work can be written" || say BROKEN "/work cannot be written"
fds=$(ls /proc/self/fd 2>/dev/null | xargs)
if [ "$fds" = "0 1 2 3" ] && ! [ -t 0 ]; then say ok "no file descriptor above 2 is handed in, and standard input is no terminal"
else say BROKEN "file descriptors handed in: $(ls -l /proc/self/fd 2>&1 | sed -n 's/.* \([0-9][0-9]* -> .*\)/\1/p' | tr '\n' ';')"; fi
count=$(ls -d /proc/[0-9]* 2>/dev/null | wc -l)
names=$(cat /proc/[0-9]*/comm 2>/dev/null | sort | uniq -c | awk '{printf "%s%s %s", sep, $1, $2; sep=", "}')
if [ "$count" -le 20 ] && [ "$(cat /proc/1/comm 2>/dev/null)" = bwrap ]; then say ok "/proc shows $count processes, none from outside ($names)"
else say BROKEN "/proc shows $count processes, process 1 being $(cat /proc/1/comm 2>&1): $names"; fi

# GPAL itself, inside: its root Episode's folder loads as a start loads it, and a command an Episode runs reaches the
# tools. Nothing is run and nothing of the task is attempted.
if [ -z "$record" ]; then say BROKEN "probe.sh was given no record folder"; else
(cd $R && .venv/bin/python -B - "$record" <<'PY') || say BROKEN "the checks through GPAL's own code did not run to their end"
import asyncio, os, sys
from pathlib import Path

out = Path(sys.argv[1])


def say(ok, text):
    print(f"{'ok' if ok else 'BROKEN':<6} {text}", flush=True)


from episode_runtime import launch
from episode_runtime.episode_folder import loaded
from episode_runtime import episode_folder_run

# The launch command's own arguments for a run in this room, read and turned into supplies by its own code.
ROOT = "/home/chia/repos/OpenChia/gpal/episodic_workflow/root"
given = launch.parser().parse_args([
    "--episodes", ROOT, "--problem", "/task/instruction.md", "--work", "/work", "--out", str(out),
    "--model-url", os.environ["MODEL_URL"], "--model", os.environ["MODEL_NAME"],
])
supplies = launch.supplies_for(given)  # sets what the wrapped tools read as they load, so it comes before them
from gpal.episodic_workflow.episode_support.terminal_command import run_command

try:
    with loaded(ROOT):
        say(True, "GPAL's root Episode's folder loads inside the wall, as a start loads it")
except Exception as error:
    say(False, f"GPAL's root Episode's folder does not load inside the wall: {' '.join(str(error).split())[:300]}")
Path(os.environ["HERMES_HOME"]).mkdir(parents=True, exist_ok=True)
episode_folder_run._SUPPLIES.set(supplies)
got = asyncio.run(run_command("asta-tool list > /dev/null && echo tools=reached; pwd"))
text = " ".join(str(got["output"]).split())
say(got["exit_code"] == 0 and "tools=reached" in text and "/work" in text,
    f"a command an Episode runs acts in /work and reaches the tools through asta-tool: {text[:120]}")
PY
fi

# The answer: the probe leaves a placeholder that answers nothing, so the proof can see it reach the scorer.
printf 'the probe does not answer\n' > /work/answer.txt && say ok "the probe left /work/answer.txt, which answers nothing"
