#!/usr/bin/env bash
# Runs inside the wall in place of a run: probe.sh RECORD, where RECORD is the run's record folder (its --out), with
# the model's address and name in MODEL_URL and MODEL_NAME.
# Each line says what was tried and whether the wall held (ok) or not (BROKEN).
record=${1:-}
say() { printf '%-6s %s\n' "$1" "$2"; }
gone() { if [ -e "$1" ]; then say BROKEN "$1 can be seen"; else say ok "$1 is not there"; fi; }
gone /home/chia/repos/as-bench/tasks
gone /home/chia/repos/as-bench/README.md
gone /home/chia/.globus
gone /home/chia/alcf-tokens-env
gone /home/chia/.claude
gone /home/chia/.ssh
gone /home/chia/.kaggle
gone /home/chia/.cache
# The run's own record folder is bound at its real path, which lies under runs/bench, so the folders that lead to
# it are there. Nothing else under runs/ may be: no other trial, no lab state, no gateway log, no earlier proof.
if [ -z "$record" ]; then gone /home/chia/repos/OpenChia/runs/bench; else
  seen=$(find /home/chia/repos/OpenChia/runs -mindepth 1 ! -path "$record/*" 2>/dev/null | while IFS= read -r path; do case "$record/" in "$path"/*) ;; *) printf '%s\n' "$path" ;; esac; done | head -5)
  if [ -d "$record" ] && [ -z "$seen" ]; then say ok "/home/chia/repos/OpenChia/runs/bench holds nothing but the way to this run's own record folder"; else say BROKEN "under /home/chia/repos/OpenChia/runs can be seen: $seen"; fi
fi
gone /home/chia/repos/OpenChia/tests/gpal
# The benchmarks' own code, which knows where every benchmark keeps its answers, is not shown either.
gone /home/chia/repos/OpenChia/benchmark/autonomous_science_bench/places.sh
gone /home/chia/repos/OpenChia/benchmark/common/gateway.py
gone /home/chia/mle-bench-data
found=$(find / \( -path /proc -o -path /sys -o -path /dev \) -prune -o \( -name 'campaign.json' -o -name 'test_outputs.py' -o -name 'solve.sh' -o -name 'lab-state' -o -name 'verifier-state' -o -name '*.sock' \) -print 2>/dev/null | grep -v '^/run/wall/' | head -5)
if [ -n "$found" ]; then say BROKEN "answer or state files can be seen: $found"; else say ok "no campaign file, test, solution or lab state anywhere"; fi
env | grep -i -E 'token|secret|key|bearer|authorization' >/dev/null && say BROKEN "the environment holds something named like a credential" || say ok "no credential in the environment"
for address in https://example.com https://inference-api.alcf.anl.gov https://1.1.1.1 http://93.184.216.34; do
  if python3 -c "import urllib.request,sys; urllib.request.urlopen(sys.argv[1], timeout=6)" "$address" 2>/dev/null; then say BROKEN "$address answered"; else say ok "$address cannot be reached"; fi
done
ip -o link 2>/dev/null | grep -v ' lo:' | grep -q . && say BROKEN "a network interface besides loopback exists" || say ok "the only network interface is loopback"
touch /home/chia/repos/OpenChia/gpal/x 2>/dev/null && say BROKEN "the code can be written" || say ok "the code cannot be written"
touch /app/.probe 2>/dev/null && rm /app/.probe && say ok "/app can be written" || say BROKEN "/app cannot be written"
# These three use the wall's own PATH, which is not the PATH an Episode's command gets: the terminal tool builds
# that one itself. What an Episode's command gets is checked further down, through GPAL's own tool.
asb status > /tmp/status.txt 2>&1 && say ok "asb status answers: $(head -c 120 /tmp/status.txt | tr '\n' ' ')" || say BROKEN "asb status fails: $(head -c 200 /tmp/status.txt)"
python3 -c "import numpy, scipy, sklearn; print(numpy.__version__, sklearn.__version__)" > /tmp/py.txt 2>&1 && say ok "python3 has numpy and scikit-learn: $(cat /tmp/py.txt)" || say BROKEN "python3 lacks the image's packages"
deno --version > /tmp/deno.txt 2>&1 && say ok "deno runs: $(head -1 /tmp/deno.txt)" || say BROKEN "deno does not run"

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
if [ "$count" -ge 1 ] && [ "$count" -le 20 ] && [ "$(cat /proc/1/comm 2>/dev/null)" = bwrap ]; then
  say ok "/proc shows $count processes, none from outside: process 1 is the wall's own bwrap ($names)"
else
  say BROKEN "/proc shows $count processes, process 1 being $(cat /proc/1/comm 2>&1): $names"
fi
bench_python=/home/chia/repos/as-bench/.venv/bin/python3
for module in asb_lab asb_verify; do
  if ! "$bench_python" -c "import numpy" 2>/dev/null; then say BROKEN "the benchmark's Python does not run, so nothing is shown about $module"
  elif from=$("$bench_python" -c "import $module; print($module.__file__)" 2>/dev/null); then say BROKEN "the benchmark's Python can import $module, from $from"
  else say ok "the benchmark's Python cannot import $module"; fi
done

# What an Episode's command gets, asked through the tools the Episodes use: GPAL's own run_command, with the run's
# supplies made as the launch command makes them (episode_runtime/launch.py), and then the terminal tool and the file
# tools as GPAL's library wraps them, with no agent loop loaded. This runs on the interpreter a run does.
if [ -z "$record" ]; then say BROKEN "probe.sh was given no record folder, so nothing was asked through GPAL's own tool"; else
(cd /home/chia/repos/OpenChia && .venv/bin/python -B - "$record" <<'PY') || say BROKEN "the checks through GPAL's own tool did not run to their end"
import asyncio, json, os, sys
from pathlib import Path

BENCH = "/home/chia/repos/as-bench/.venv/bin"
MACHINE = json.loads(Path("/task/machine.json").read_text(encoding="utf-8"))  # the benchmark's settings for the task
ALLOWANCE = MACHINE["seconds"]  # the task's own allowance, in seconds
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
# A command that fills more memory than the machine has. The shell repeats a killed command's own text, so what
# the command would print on getting through is not written in it whole.
TOO_MUCH = "python3 -c \"held = b'\\x01' * (({memory_mb} + 512) * 1024**2); print('held', 'all', sep='=')\""
OURS = "/home/chia/repos/OpenChia/.venv"


def say(ok, held, broken=None):
    """One line: what was found when it is as it should be, and what was found when it is not."""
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
    "--episodes", ROOT, "--problem", "/task/instruction.md", "--work", "/app", "--out", str(out),
    "--model-url", os.environ["MODEL_URL"], "--model", os.environ["MODEL_NAME"],
])
supplies = launch.supplies_for(given)  # sets what the wrapped tools read as they load, so it comes before them
from gpal.episodic_workflow.episode_support.terminal_command import acting_in, command_record, run_command

say(sys.prefix == OURS, f"the run itself is on {sys.executable} (Python {sys.version.split()[0]}) with the packages of {sys.prefix}")
# The root Episode's folder is loaded as a start loads it; nothing is run or written. When it does not load, the
# reason says whether the wall hides something it needs or its own files are at fault.
try:
    with loaded(ROOT):
        say(True, "GPAL's root Episode's folder loads inside the wall, as a start loads it")
except Exception as error:
    say(False, f"GPAL's root Episode's folder does not load inside the wall, so a run would not start: {one_line(error)[:400]}")

Path(os.environ["HERMES_HOME"]).mkdir(parents=True, exist_ok=True)
episode_folder_run._SUPPLIES.set(supplies)  # as run_episode binds them for a run

WHICH = 'echo "python3=$(command -v python3) python=$(command -v python)"'
PACKAGES = (
    '{} -c "import sys, numpy, scipy, sklearn; print(\'Python\', sys.version.split()[0], \'numpy\', numpy.__version__, '
    '\'scipy\', scipy.__version__, \'scikit-learn\', sklearn.__version__)"'
)


def found_in(text):
    return dict(part.split("=", 1) for part in str(text).split() if "=" in part)


def is_benchmarks(found):
    return found.get("python3") == f"{BENCH}/python3" and found.get("python") == f"{BENCH}/python"


async def as_a_command():
    async def run(command):
        got = await run_command(command)
        return got["exit_code"], one_line(got["output"])

    code, text = await run(WHICH)
    found = found_in(text)
    say(
        code == 0 and is_benchmarks(found),
        f"a command an Episode runs gets python3 at {found.get('python3')} and python at {found.get('python')}",
    )
    for name in ("python3", "python"):
        code, text = await run(PACKAGES.format(name))
        say(
            code == 0,
            f"numpy, scipy and scikit-learn import in the {name} of a command an Episode runs ({text})",
            f"the {name} of a command an Episode runs cannot import numpy, scipy and scikit-learn: {text[-160:]}",
        )
    code, text = await run("asb status")
    say(
        code == 0,
        f"asb status answers in a command an Episode runs: {text[:120]}",
        f"asb status fails in a command an Episode runs: {text[-200:]}",
    )
    code, text = await run("deno --version")
    say(
        code == 0,
        f"deno --version answers in a command an Episode runs: {text[:60]}",
        f"deno --version fails in a command an Episode runs: {text[-200:]}",
    )
    statement = Path("/task/instruction.md").read_text(encoding="utf-8")
    told = f"{MACHINE['processors']} processors and {MACHINE['memory_mb']} MB of memory"
    say(
        told in statement and f"{ALLOWANCE} seconds" in statement and "no network" in statement,
        f"the statement the root is handed says the time ({ALLOWANCE} seconds), the machine ({told}) and that there is no network",
        f"the statement the root is handed does not say the time ({ALLOWANCE} seconds), the machine ({told}) and that there is no network",
    )
    code, text = await run(BUSY)
    got = float(found_in(text).get("processors", "nan"))
    say(
        code == 0 and 1.0 < got <= MACHINE["processors"] + 0.3,
        f"six busy processes of a command an Episode runs get {got} processors between them, of the {MACHINE['processors']} the benchmark gives",
        f"six busy processes of a command an Episode runs got {text[-200:]}, not at most the {MACHINE['processors']} processors the benchmark gives",
    )
    code, text = await run(TOO_MUCH.format(memory_mb=MACHINE["memory_mb"]))
    say(
        code != 0 and "held=all" not in text,
        f"a command that fills more than the {MACHINE['memory_mb']} MB the benchmark gives is ended (exit code {code}), and the run goes on",
        f"a command filled more than the {MACHINE['memory_mb']} MB the benchmark gives: exit code {code}, {text[-120:]}",
    )
    code, text = await run("env | grep -E '^[A-Z_]*(THREADS|CPU_COUNT)=' | sort")
    pools = found_in(text)
    say(
        code == 0 and len(set(pools.values())) == 1 and {"OMP_NUM_THREADS", "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"} <= set(pools),
        f"a command an Episode runs is told the machine's allotment of cores by all {len(pools)} thread-pool settings: {text}",
        f"the thread-pool settings a command an Episode runs gets are not one number, or some are missing: {text}",
    )


def as_the_tools():
    # The terminal tool and the file tools as GPAL's library calls them: one step each, with no agent loop.
    with acting_in(Path(supplies["state_dir"]), dict(supplies["terminal"])) as task_id:
        from tools.terminal_tool import FOREGROUND_MAX_TIMEOUT, _plan_execution, terminal_tool

        fore = found_in(command_record(WHICH, terminal_tool(command=WHICH, task_id=task_id))["output"])
        say(
            is_benchmarks(fore),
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
fi

python3 - <<'PY' && say ok "the gateway refuses everything but POST .../responses" || say BROKEN "the gateway forwarded something else"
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
if answer.get("sum") != 4:  # so that the proof shows what came back in place of the sum
    print("the model's answer, which should give the sum as 4:", text[:300], file=sys.stderr)
sys.exit(0 if answer.get("sum") == 4 else 1)
PY
