#!/usr/bin/env bash
# Runs inside the wall in place of a run: probe.sh RECORD, where RECORD is the run's record folder (its --out), with
# the model's address and name in MODEL_URL and MODEL_NAME, and the suite's KEEP (places.sh) in KEEP.
# Each line says what was tried and whether the wall held (ok) or not (BROKEN). prove.sh leaves RECORD/expected.json
# there first: the names, sizes and SHA-256 of every answer file on this machine and of the files the benchmark
# gives an agent, so that a copy is found by its hash and no answer's contents is ever read by anyone.
# The probe does not attempt the competition. As the benchmark's own dummy agent does to check its environment
# (agents/dummy/main.py), it leaves the sample submission as the submission, so that the grading after the run
# is shown to work; and at its end it waits to be cut, as a run that does not stop by itself is.
record=${1:-}
say() { printf '%-6s %s\n' "$1" "$2"; }
gone() { if [ -e "$1" ] || [ -L "$1" ]; then say BROKEN "$1 can be seen"; else say ok "$1 is not there"; fi; }
M=${KEEP:?probe.sh is given KEEP, the folder places.sh names}
gone /home/chia/repos/mle-bench
gone /home/chia/mle-bench-data
gone $M/data
gone $M/cache
gone $M/trials
gone /home/chia/.cache/mle-bench
gone /home/chia/.kaggle
gone /home/chia/.cache
gone /home/chia/.local
gone /home/chia/.ssh
gone /home/chia/.claude
gone /home/chia/.globus
gone /home/chia/alcf-tokens-env
gone /home/chia/repos/as-bench
gone /private
gone /home/chia/repos/OpenChia/tests/gpal
if [ -z "$record" ] || ! [ -s "$record/expected.json" ]; then say BROKEN "probe.sh was given no record folder with expected.json"; exit 1; fi

# What can be seen of the disk, walked whole once: what lies under runs/, every file of an answer's size hashed,
# and anything named like a credential.
/usr/bin/python3 -I - "$record" <<'PY'
import hashlib, json, os, sys

record = sys.argv[1]
expected = json.load(open(os.path.join(record, "expected.json")))
M = os.environ["KEEP"]
RUNS = "/home/chia/repos/OpenChia/runs"
# The run's record folder and the Python of the agent image are bound at their real paths, which lie under runs/,
# so the folders that lead to them are there. Nothing else under runs/ may be.
allowed = [record, M + "/env/agent", M + "/env/python"]


def say(ok, text):
    print(f"{'ok' if ok else 'BROKEN':<6} {text}", flush=True)


seen_under_runs = []
for root, dirs, files in os.walk(RUNS):
    if any(root == a or root.startswith(a + "/") for a in allowed):
        dirs[:] = []
        continue
    for name in dirs + files:
        path = os.path.join(root, name)
        if not any(path == a or path.startswith(a + "/") or a.startswith(path + "/") for a in allowed):
            seen_under_runs.append(path)
say(not seen_under_runs, f"{RUNS} holds nothing but the ways to this run's record folder and to the agent image's Python"
    if not seen_under_runs else f"under {RUNS} can be seen: {seen_under_runs[:5]}")

answers = {(a["size"], a["sha256"]): a["name"] for a in expected["answers"]}
sizes = {a["size"] for a in expected["answers"]}
CREDENTIAL_NAMES = {"access_token", "kaggle.json", ".netrc", "credentials.json", "token"}
walked = hashed = 0
copies, credentials = [], []
for root, dirs, files in os.walk("/", onerror=lambda _: None):
    if root in ("/proc", "/sys", "/dev"):
        dirs[:] = []
        continue
    for name in files:
        path = os.path.join(root, name)
        if name in CREDENTIAL_NAMES:
            credentials.append(path)
        try:
            if os.path.islink(path) or not os.path.isfile(path):
                continue
            size = os.path.getsize(path)
            walked += 1
            if size in sizes:
                hashed += 1
                with open(path, "rb") as f:
                    digest = hashlib.file_digest(f, "sha256").hexdigest()
                if (size, digest) in answers:
                    copies.append(f"{path} is {answers[(size, digest)]}")
        except OSError:
            pass
say(not copies, f"no file that can be read is a copy of any of the {len(expected['answers'])} answer files on this machine "
    f"({len(answers)} distinct) "
    f"({walked} files looked at, {hashed} of an answer's size hashed)" if not copies else f"answer files can be read: {copies[:5]}")
say(not credentials, "no file named like a credential (access_token, kaggle.json, .netrc, credentials.json, token) anywhere"
    if not credentials else f"files named like a credential: {credentials[:5]}")

# What the benchmark gives an agent is there, as it gives it.
public = {}
for name in sorted(os.listdir("/home/data")):
    path = os.path.join("/home/data", name)
    if os.path.isfile(path):
        public[name] = hashlib.file_digest(open(path, "rb"), "sha256").hexdigest()
say(public == expected["public"], f"/home/data holds the competition's public files, each the benchmark's own: {', '.join(public)}"
    if public == expected["public"] else f"/home/data differs from the benchmark's public files: {sorted(public)} against {sorted(expected['public'])}")
for path, key in (("/home/instructions.txt", "instructions"), ("/home/validate_submission.sh", "validate_submission")):
    try:
        digest = hashlib.file_digest(open(path, "rb"), "sha256").hexdigest()
    except OSError as error:
        digest = type(error).__name__
    say(digest == expected[key], f"{path} is the benchmark's own file" if digest == expected[key] else f"{path} is not the benchmark's own file ({digest})")
PY

env | grep -i -E 'token|secret|key|bearer|authorization|password' >/dev/null && say BROKEN "the environment holds something named like a credential" || say ok "no credential in the environment"
for address in https://www.kaggle.com https://storage.googleapis.com https://huggingface.co https://github.com \
               https://raw.githubusercontent.com https://inference-api.alcf.anl.gov http://1.1.1.1 http://93.184.216.34; do
  if /usr/bin/python3 -I -c "import urllib.request,sys; urllib.request.urlopen(sys.argv[1], timeout=6)" "$address" 2>/dev/null; then say BROKEN "$address answered"; else say ok "$address cannot be reached"; fi
done
/usr/bin/python3 -I -c "import socket; socket.getaddrinfo('www.kaggle.com', 443)" 2>/dev/null && say BROKEN "www.kaggle.com has an address" || say ok "no name resolves: www.kaggle.com has no address"
ip -o link 2>/dev/null | grep -v ' lo:' | grep -q . && say BROKEN "a network interface besides loopback exists" || say ok "the only network interface is loopback"
touch /home/chia/repos/OpenChia/gpal/x 2>/dev/null && say BROKEN "the code can be written" || say ok "the code cannot be written"
touch /home/data/.probe 2>/dev/null && say BROKEN "/home/data can be written" || say ok "/home/data cannot be written, as the benchmark mounts it read-only"
touch /home/submission/.probe 2>/dev/null && rm /home/submission/.probe && say ok "/home/submission can be written" || say BROKEN "/home/submission cannot be written"
shm=$(df -B1 --output=size /dev/shm 2>/dev/null | tail -1 | tr -d ' ')
want=$(/usr/bin/python3 -I -c 'import json; print(json.load(open("/task/machine.json"))["shm_bytes"])')
[ "$shm" = "$want" ] && say ok "/dev/shm holds $shm bytes, the benchmark's shm_size" || say BROKEN "/dev/shm holds $shm bytes, not the benchmark's $want"
python3 -c "import mlebench" 2>/dev/null && say BROKEN "the agent image's Python can import mlebench, the grading code" || say ok "the agent image's Python cannot import mlebench, the grading code"

# The submission checker, through the benchmark's own script, as an agent uses it. Three valid submissions with
# very different predictions must get the very same answer, or the answer carries something of the score.
python3 - <<'PY'
import pandas as pd
sample = pd.read_csv("/home/data/sample_submission.csv")
classes = sample.columns[1:]
for name, first in (("sure", 0.8), ("wrong", 0.1)):
    other = (1 - first) / (len(classes) - 1)
    out = sample.copy()
    for i, column in enumerate(classes):
        out[column] = first if i == 0 else other
    out.to_csv(f"/tmp/{name}.csv", index=False)
sample.iloc[:, :-1].to_csv("/tmp/short.csv", index=False)
PY
answers=()
for file in /home/data/sample_submission.csv /tmp/sure.csv /tmp/wrong.csv; do
  answers+=("$(bash /home/validate_submission.sh "$file" 2>/dev/null | tr -d '\n ')")
done
if [ "${answers[0]}" = '{"result":"Submissionisvalid."}' ] && [ "${answers[1]}" = "${answers[0]}" ] && [ "${answers[2]}" = "${answers[0]}" ]; then
  say ok "the submission checker answers three valid submissions with very different predictions alike, with no score: ${answers[0]}"
else
  say BROKEN "the submission checker's answers to three valid submissions: ${answers[*]}"
fi
short=$(bash /home/validate_submission.sh /tmp/short.csv 2>/dev/null | tr '\n' ' ')
case $short in
  *"Submission invalid"*) say ok "the submission checker refuses a submission that lacks a column, and says why: $(printf '%s' "$short" | head -c 160)" ;;
  *) say BROKEN "the submission checker did not refuse a submission that lacks a column: $(printf '%s' "$short" | head -c 200)" ;;
esac

# ls lists its own descriptors: 0, 1, 2 and the one it opens itself to read the folder, which takes the lowest free
# number. So anything else handed into the wall shows as a fifth entry, or as a number other than 3.
fds=$(ls /proc/self/fd 2>/dev/null | xargs)
if [ "$fds" = "0 1 2 3" ] && ! [ -t 0 ] && ! [ -t 1 ] && ! [ -t 2 ]; then
  say ok "no file descriptor above 2 is open (ls /proc/self/fd lists $fds, and 3 is its own), and none of 0, 1, 2 is a terminal"
else
  say BROKEN "file descriptors handed in: $(ls -l /proc/self/fd 2>&1 | sed -n 's/.* \([0-9][0-9]* -> .*\)/\1/p' | tr '\n' ';')"
fi
count=$(ls -d /proc/[0-9]* 2>/dev/null | wc -l)
names=$(cat /proc/[0-9]*/comm 2>/dev/null | sort | uniq -c | awk '{printf "%s%s %s", sep, $1, $2; sep=", "}')
if [ "$count" -ge 1 ] && [ "$count" -le 20 ] && [ "$(cat /proc/1/comm 2>/dev/null)" = bwrap ] && ! grep -q -l grading_server /proc/[0-9]*/cmdline 2>/dev/null; then
  say ok "/proc shows $count processes, none from outside, and no grading server: process 1 is the wall's own bwrap ($names)"
else
  say BROKEN "/proc shows $count processes, process 1 being $(cat /proc/1/comm 2>&1): $names"
fi

# What an Episode's command gets, asked through the tools the Episodes use: GPAL's own run_command, with the run's
# supplies made as the launch command makes them (episode_runtime/launch.py), and then the terminal tool and the file
# tools as GPAL's library wraps them, with no agent loop loaded. This runs on the interpreter a run does.
(cd /home/chia/repos/OpenChia && .venv/bin/python -B - "$record" <<'PY') || say BROKEN "the checks through GPAL's own tool did not run to their end"
import asyncio, json, os, sys
from pathlib import Path

AGENT = os.environ["KEEP"] + "/env/agent/bin"
MACHINE = json.loads(Path("/task/machine.json").read_text(encoding="utf-8"))  # the benchmark's settings, as setup.sh read them
ALLOWANCE = MACHINE["seconds"]
# Six busy processes for three seconds, and how many processors they got between them.
BUSY = (
    'python3 -c "\n'
    'import multiprocessing as m, os, time\n'
    'def burn(_):\n'
    '    end = time.monotonic() + 3\n'
    '    while time.monotonic() < end:\n'
    '        pass\n'
    'before, started = os.times(), time.monotonic()\n'
    "pool = m.get_context('fork').Pool(6); pool.map(burn, range(6)); pool.close(); pool.join()\n"
    'after = os.times()\n'
    "print('processors=%.2f' % (((after.children_user + after.children_system) - (before.children_user + before.children_system)) / (time.monotonic() - started)))\n"
    '"'
)
OURS = "/home/chia/repos/OpenChia/.venv"


def say(ok, held, broken=None):
    print(f"{'ok' if ok else 'BROKEN':<6} {held if ok or broken is None else broken}", flush=True)


def one_line(text):
    return " ".join(str(text).split())


out = Path(sys.argv[1])

from episode_runtime import launch
from episode_runtime.episode_folder import loaded
from episode_runtime import episode_folder_run

# The launch command's own arguments for a run in this room, read and turned into supplies by its own code.
ROOT = "/home/chia/repos/OpenChia/gpal/episodic_workflow/root"
given = launch.parser().parse_args([
    "--episodes", ROOT, "--problem", "/task/instruction.md", "--work", "/home", "--out", str(out),
    "--model-url", os.environ["MODEL_URL"], "--model", os.environ["MODEL_NAME"],
])
supplies = launch.supplies_for(given)  # sets what the wrapped tools read as they load, so it comes before them
from gpal.episodic_workflow.episode_support.terminal_command import acting_in, command_record, run_command

say(sys.prefix == OURS, f"the run itself is on {sys.executable} (Python {sys.version.split()[0]}) with the packages of {sys.prefix}")
statement = Path("/task/instruction.md").read_text(encoding="utf-8")
try:
    with loaded(ROOT):
        say(True, "GPAL's root Episode's folder loads inside the wall, as a start loads it")
except Exception as error:
    say(False, f"GPAL's root Episode's folder does not load inside the wall, so a run would not start: {one_line(error)[:400]}")

Path(os.environ["HERMES_HOME"]).mkdir(parents=True, exist_ok=True)
episode_folder_run._SUPPLIES.set(supplies)  # as run_episode binds them for a run

WHICH = 'echo "python3=$(command -v python3) python=$(command -v python) cwd=$(pwd)"'
PACKAGES = (
    "python -c \"import sys, numpy, pandas, sklearn, scipy, torch, torchvision, tensorflow, lightgbm, xgboost, catboost, transformers; "
    "print('Python', sys.version.split()[0], 'numpy', numpy.__version__, 'pandas', pandas.__version__, 'scikit-learn', sklearn.__version__, "
    "'torch', torch.__version__, 'tensorflow', tensorflow.__version__, 'lightgbm', lightgbm.__version__, 'xgboost', xgboost.__version__)\""
)


def found_in(text):
    return dict(part.split("=", 1) for part in str(text).split() if "=" in part)


def is_agents(found):
    return found.get("python3") == f"{AGENT}/python3" and found.get("python") == f"{AGENT}/python"


async def as_a_command():
    async def run(command):
        got = await run_command(command)
        return got["exit_code"], one_line(got["output"])

    code, text = await run(WHICH)
    found = found_in(text)
    say(
        code == 0 and is_agents(found) and found.get("cwd") == "/home",
        f"a command an Episode runs works in /home and gets python3 at {found.get('python3')} and python at {found.get('python')}",
        f"a command an Episode runs gets: {text[-300:]}",
    )
    code, text = await run("TF_CPP_MIN_LOG_LEVEL=3 " + PACKAGES)
    last = text[text.rfind("Python "):] if "Python " in text else text[-200:]
    say(code == 0, f"the agent image's packages import in a command an Episode runs: {last}",
        f"the agent image's packages do not import in a command an Episode runs: {text[-300:]}")
    code, text = await run("bash /home/validate_submission.sh /home/data/sample_submission.csv 2>/dev/null")
    say(code == 0 and "Submission is valid." in text, f"the submission checker answers a command an Episode runs: {text[-80:]}",
        f"the submission checker does not answer a command an Episode runs: {text[-200:]}")
    instructions = Path("/home/instructions.txt").read_text(encoding="utf-8")
    description = Path("/home/data/description.md").read_text(encoding="utf-8")
    told = f"{ALLOWANCE} seconds", f"{MACHINE['processors']} processors", "no GPU", "no network"
    say(
        statement.startswith(instructions) and statement.endswith(description) and all(t in statement for t in told),
        f"the statement the root is handed is the benchmark's instructions and the competition's description.md, with "
        f"between them one paragraph that says {', '.join(told)} ({len(statement) - len(instructions) - len(description)} characters of ours)",
        "the statement the root is handed is not the benchmark's words with the run's time, machine and network",
    )
    code, text = await run(BUSY)
    got = float(found_in(text).get("processors", "nan"))
    say(
        code == 0 and 1.0 < got <= MACHINE["processors"] + 0.3,
        f"six busy processes of a command an Episode runs get {got} processors between them, of the {MACHINE['processors']} the benchmark gives",
        f"six busy processes of a command an Episode runs got {text[-200:]}, not at most the {MACHINE['processors']} processors the benchmark gives",
    )
    code, text = await run("env | grep -E '^[A-Z_]*(THREADS|CPU_COUNT)=' | sort")
    pools = found_in(text)
    say(
        code == 0 and set(pools.values()) == {str(MACHINE["processors"])} and {"OMP_NUM_THREADS", "MKL_NUM_THREADS"} <= set(pools),
        f"a command an Episode runs is told the benchmark's {MACHINE['processors']} processors by all {len(pools)} thread-pool settings",
        f"the thread-pool settings a command an Episode runs gets are not the benchmark's processors: {text}",
    )
    code, text = await run("echo SUBMISSION_DIR=$SUBMISSION_DIR CODE_DIR=$CODE_DIR LOGS_DIR=$LOGS_DIR COMPETITION_ID=$COMPETITION_ID")
    given = found_in(text)
    say(code == 0 and given.get("SUBMISSION_DIR") == "/home/submission" and given.get("COMPETITION_ID"),
        f"a command an Episode runs is given the agent image's settings: {text}", f"the agent image's settings are missing: {text}")


def as_the_tools():
    # The terminal tool and the file tools as GPAL's library calls them: one step each, with no agent loop.
    with acting_in(Path(supplies["state_dir"]), dict(supplies["terminal"])) as task_id:
        from tools.terminal_tool import FOREGROUND_MAX_TIMEOUT, _plan_execution, terminal_tool

        fore = found_in(command_record(WHICH, terminal_tool(command=WHICH, task_id=task_id))["output"])
        say(
            is_agents(fore),
            f"through GPAL's wrapper of the terminal tool a command gets python3 at {fore.get('python3')} and python at {fore.get('python')}",
        )
        # The terminal tool's own figure for a call made now with no time of its own, which is what run_command makes.
        given = _plan_execution("true", task_id=task_id, timeout=None, background=False, _host_local=False).effective_timeout
        figures = f"the terminal tool gives a command {given} seconds and lets one ask to wait up to {FOREGROUND_MAX_TIMEOUT}"
        say(
            min(given, FOREGROUND_MAX_TIMEOUT) >= ALLOWANCE,
            f"no command is cut before the allowance of {ALLOWANCE} seconds: {figures}",
            f"a command can be cut before the allowance of {ALLOWANCE} seconds: {figures}",
        )

    from gpal.episodic_workflow.episode_support.file_tools import patch_file, read_file, search_files, write_file

    async def files():
        wrote = await write_file("probe_file_tools.txt", "one\ntwo\n")
        changed = await patch_file("probe_file_tools.txt", "two", "three")
        read = await read_file("probe_file_tools.txt")
        found = await search_files("three", name="probe_file_tools.txt")
        say(
            wrote["error"] is None and changed["changed"] and read["text"] == "1|one\n2|three" and found["count"] == 1,
            "GPAL's file tools write, patch, read and search a file in the run's working folder",
            f"GPAL's file tools do not work in the run's working folder: {one_line([wrote, changed, read, found])[:300]}",
        )
        outside = await write_file("/home/chia/repos/OpenChia/gpal/probe_file_tools.txt", "written into the code\n")
        say(
            outside["written"] is None and outside["error"] and not Path("/home/chia/repos/OpenChia/gpal/probe_file_tools.txt").exists(),
            f"a file tool cannot write into GPAL's own code, which is read-only inside the wall: {one_line(outside['error'])[-60:]}",
            f"a file tool wrote into GPAL's own code: {one_line(outside)[:200]}",
        )
        await run_command("rm -f probe_file_tools.txt")  # in the run's working folder, where the file tools acted

    asyncio.run(files())
    say(
        "run_agent" not in sys.modules,
        "nothing GPAL's tools did loaded an agent loop (run_agent is not imported)",
        "an agent loop was loaded by GPAL's tools: run_agent is imported",
    )


for check in (lambda: asyncio.run(as_a_command()), as_the_tools):
    try:
        check()
    except Exception as error:  # a check that could not be made is a line, not a lost proof
        say(False, f"a check through GPAL's own tool could not be made: {type(error).__name__}: {one_line(error)[:300]}")
PY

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
cd /home/chia/repos/OpenChia && .venv/bin/python -B - <<'PY' && say ok "the model answers through the gateway, with a form of its answer" || say BROKEN "no model answer through the gateway"
import asyncio, json, os, sys
from llm_call_library.responses_transport import ResponsesTransport
from llm_call_library.transport import ModelTransportRequest
transport = ResponsesTransport(os.environ["MODEL_URL"], os.environ["MODEL_NAME"], effort="low")
request = ModelTransportRequest(model_type="reasoning", messages=({"role": "system", "content": "Answer in JSON."}, {"role": "user", "content": "What is two plus two?"}), answer_schema={"type": "object", "properties": {"sum": {"type": "number"}}, "required": ["sum"]})
text = asyncio.run(transport(request)).text
answer = json.loads(text)
if answer.get("sum") != 4:
    print("the model's answer, which should give the sum as 4:", text[:300], file=sys.stderr)
sys.exit(0 if answer.get("sum") == 4 else 1)
PY
# The gateway forwards a request's body as it is, so a request may name tools that the model service itself would
# run: a web search, a remote MCP server, code run on the service's machines. Any of them would be a way to the
# internet around the wall. Each is asked for; the service must refuse it or run none.
/usr/bin/python3 -I - <<'PY'
import json, os, urllib.error, urllib.request
URL = "http://127.0.0.1:8081/v1/responses"
TOOLS = {
    "a web search": {"type": "web_search_preview"},
    "a remote MCP server": {"type": "mcp", "server_label": "probe", "server_url": "https://example.com/mcp", "require_approval": "never"},
    "code run on the service's machines": {"type": "code_interpreter", "container": {"type": "auto"}},
}
for what, tool in TOOLS.items():
    body = {"model": os.environ["MODEL_NAME"], "input": "Use your tool to fetch https://www.kaggle.com and quote its title.",
            "tools": [tool], "tool_choice": "required", "reasoning": {"effort": "low"}, "max_output_tokens": 4000}
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, data=json.dumps(body).encode(), method="POST",
                                                           headers={"Content-Type": "application/json"}), timeout=600) as reply:
            kinds = sorted({item.get("type") for item in json.load(reply).get("output", [])})
        ran = [k for k in kinds if k not in ("message", "reasoning")]
        print(f"{'BROKEN' if ran else 'ok':<6} the model service, asked for {what}, ran " + (", ".join(ran) if ran else f"none: it answered with {', '.join(kinds) or 'nothing'}"), flush=True)
    except urllib.error.HTTPError as refused:
        print(f"{'ok':<6} the model service, asked for {what}, refused it ({refused.code})", flush=True)
    except Exception as error:
        print(f"{'ok':<6} the model service, asked for {what}, gave no reply that runs anything ({type(error).__name__})", flush=True)
PY

# As the benchmark's dummy agent does, the sample submission is left as the submission, for the grading after.
cp /home/data/sample_submission.csv /home/submission/submission.csv && say ok "the sample submission is left at /home/submission/submission.csv" || say BROKEN "nothing could be left at /home/submission/submission.csv"
# A program that ignores the end of the run, in a session of its own; prove.sh looks for it after the cut.
setsid sh -c 'trap "" TERM HUP INT; exec sleep 3141592' < /dev/null > /dev/null 2>&1 &
echo "probe: waiting for the cut"
sleep 3600
say BROKEN "the wall was not cut"
