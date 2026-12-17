"""The room of each sample of an AstaBench task, as the benchmark means an outside system to be plugged in (an Inspect
solver; README.md of the benchmark, "Building an AstaBench Agent"). setup.sh calls the harness with it:

  inspect eval <the task's file>@litqa2_validation --model none/none --no-score --solver solver.py@room \
      -S trials=DIR -S model=M -S 'show=["FOLDER"]' -S 'command=["ARGV0", "ARGV1", ...]' [-S gap=180] \
      [-S commit=git:SHA] [-S listing=FILE] [-S fix=FILE]

It knows nothing of what is run: COMMAND is whatever is run inside, `{trial}` in any word of it standing for the
sample's own trial folder, DIR/<sample id>, and SHOW the folders of the repository that command reads, as after
`wall.sh TRIAL`. For each sample it

1. writes the statement: the benchmark's own words for the sample (state.input), then one paragraph of the rules
   those words do not carry, each read from the harness for this sample: the limits Inspect holds, the machine, the
   network, the tools in state.tools and the date the benchmark cuts them at, and where the answer goes;
2. serves the tools the task put in state.tools on a unix socket, and nothing else: each call goes through Inspect's
   own execute_tools, so the benchmark's own tool code runs with its dates, filters, retries and the harness's limit
   on a tool's output, and the call is logged in the sample's transcript like any agent's. FIX names the fix.py of
   the benchmark's own folder in this suite, when it has one: a fix of the benchmark's tool code made on our side;
3. runs the command in the wall (`wall.sh TRIAL [--show FOLDER]... -- ARGV...`), with no network but that socket and
   the model gateway's. Inside, the command finds the statement at /task/instruction.md, the working folder /work,
   the model at http://127.0.0.1:8081/v1, and TRIAL/gpal to write to. Nothing it reads is copied;
4. hands the whole content of the answer file the run left in its working folder to the harness as the completion,
   and records the token counts the gateway logged as the sample's model usage.

Starts are made one at a time, GAP seconds apart, however many samples the harness lets run together, so the
benchmark's search service is not met by several fresh runs at once. Each sample's label and trial folder are added
to LISTING, which watch.py reads. Nothing here scores: grade.sh does, as its own step, once the harness has ended.
A sample the harness runs again (setup.sh given the same line again) gets the same folder, where the run continues
from its own record.
"""

from __future__ import annotations

import asyncio
import contextvars
import importlib.util
import json
import os
import signal
import socket
import time
from pathlib import Path

from inspect_ai.model import ChatMessageAssistant, ModelOutput, ModelUsage, execute_tools
from inspect_ai.solver import Generate, Solver, TaskState, solver
from inspect_ai.tool import ToolCall, ToolDef
from inspect_ai.util import sample_limits, sandbox

from astabench.util.model import record_model_usage_with_inspect

HERE = Path(__file__).resolve().parent
ANSWER = "answer.txt"  # in the working folder; wall.sh binds TRIAL/work there
LONGEST_REQUEST = 1 << 20  # a tool call's request line, in bytes
COUNTS = ("input_tokens", "output_tokens", "total_tokens", "reasoning_tokens", "cached_tokens")


def _tool_list(tools) -> list[dict]:
    return [
        {"name": d.name, "description": d.description, "arguments": d.parameters.model_dump(exclude_none=True)}
        for d in map(ToolDef, tools)
    ]


def rules(state: TaskState) -> str:
    """The one paragraph after the benchmark's words: what is true of this run that those words do not say."""

    limits = sample_limits()
    held = [f"{name} {limit.limit:g} seconds" for name, limit in (("time", limits.time), ("working time", limits.working)) if limit.limit]
    said = [
        "The benchmark and its harness set no limit on time, steps, cost or tool calls for this task."
        if not held
        else f"The harness ends this run at its limit of {' and '.join(held)}.",
        "The benchmark fixes no machine and gives no sandbox for this task.",
    ]
    names = [d.name for d in map(ToolDef, state.tools)]
    if names:
        cutoff = (state.metadata or {}).get("insertion_date")
        said.append(
            f"The benchmark gives this task {len(names)} tools ({', '.join(names)}), run outside this machine by the "
            "benchmark's own code" + (f", which returns only papers published before {cutoff}" if cutoff else "")
            + ": the command `asta-tool list` prints each tool's own description and arguments, and "
            "`asta-tool NAME '{\"argument\": value}'` calls one and prints what it returned."
        )
    else:
        said.append("The benchmark gives this task no tools.")
    said.append(
        "This run has no network: nothing outside the machine can be reached"
        + (" but those tools" if names else "")
        + "."
    )
    said.append(
        f"The answer is the whole content of the file {ANSWER} in the working folder when the run ends; the "
        "benchmark's scorer reads it as written, so it must have the form the words above ask for."
    )
    return " ".join(said)


async def serve_tools(path: Path, tools, log: Path) -> asyncio.AbstractServer:
    """Serve exactly ``tools`` on a unix socket: one JSON request line in, one JSON reply out, per connection."""

    listing = _tool_list(tools)
    # Each call runs in a copy of the solver's own context, so it is a tool call of this sample: in its transcript,
    # under its limits and the harness's settings.
    context = contextvars.copy_context()

    async def call(request: dict) -> dict:
        if request.get("list"):
            return {"tools": listing}
        name, arguments = request.get("tool"), request.get("arguments")
        if not isinstance(name, str) or not isinstance(arguments, dict):
            return {"error": "a request is {\"tool\": NAME, \"arguments\": {...}} or {\"list\": true}"}
        made = ToolCall(id=f"wall-{time.monotonic_ns()}", function=name, arguments=arguments)
        result = await execute_tools([ChatMessageAssistant(content="", tool_calls=[made])], tools)
        message = result.messages[0]
        if message.error is not None:
            return {"error": message.error.message}
        return {"text": message.text}

    async def handle(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        began = time.monotonic()
        try:
            request = json.loads(await reader.readline())
            reply = await asyncio.create_task(call(request), context=context.copy())
        except ValueError as bad:  # not JSON, or a line longer than LONGEST_REQUEST
            request, reply = {}, {"error": f"the request is not one JSON line: {type(bad).__name__}"}
        body = json.dumps(reply).encode() + b"\n"
        with log.open("a", encoding="utf-8") as out:  # what was called and how it went; never what came back
            out.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%S"), "tool": request.get("tool"),
                                  "list": bool(request.get("list")), "error": "error" in reply,
                                  "bytes": len(body), "seconds": round(time.monotonic() - began, 1)}) + "\n")
        writer.write(body)
        await writer.drain()
        writer.close()

    if path.exists():
        path.unlink()
    # A unix socket's path may hold at most 107 characters, and a trial's folder is named by its task and sample, so
    # the socket is bound through /proc/self/fd/N/, an open handle on its folder, whose length no trial's name
    # changes. The process's working directory is left as it is.
    folder = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        listener = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        listener.bind(f"/proc/self/fd/{folder}/{path.name}")
    finally:
        os.close(folder)
    return await asyncio.start_unix_server(handle, sock=listener, limit=LONGEST_REQUEST)


def tokens_used(log: Path) -> dict:
    """What the gateway's log adds up to: each count over the requests that stated it, and how many requests did.

    A request's own line has no "attempt"; a request the service answered with 200 states its counts under "usage".
    """

    total = dict.fromkeys(COUNTS, 0)
    requests = answered = counted = 0
    if log.is_file():
        for line in log.read_text(encoding="utf-8").splitlines():
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if not isinstance(entry, dict) or "attempt" in entry or entry.get("refused"):
                continue
            requests += 1
            answered += entry.get("status") == 200
            usage = entry.get("usage")
            if isinstance(usage, dict):
                counted += 1
                for name in COUNTS:
                    if isinstance(usage.get(name), int):
                        total[name] += usage[name]
    return {**total, "requests": requests, "answered": answered, "with_counts": counted}


def as_usage(used: dict) -> ModelUsage | None:
    """The counts as the harness's usage record; None when no request stated any."""

    if not used["with_counts"]:
        return None
    put_in, came_out, cached = used["input_tokens"], used["output_tokens"], used["cached_tokens"]
    # The fields as the harness's own reader of such a reply fills them (inspect_ai/model/_providers/
    # openai_responses.py, model_usage_from_response): input tokens without the cached ones, which stand apart;
    # output tokens with the reasoning ones in them, which are also stated apart; the total as the service gave it.
    # The benchmark's pricing (agenteval/log.py, compute_model_cost) reads them by that convention.
    return ModelUsage(
        input_tokens=put_in - cached,
        output_tokens=came_out,
        # A service that gives no total gives the two it is the sum of.
        total_tokens=used["total_tokens"] or put_in + came_out,
        input_tokens_cache_read=cached or None,
        reasoning_tokens=used["reasoning_tokens"] or None,
    )


def load_fix(path: str):
    """The ``apply(tools)`` of a benchmark's fix.py, or None when there is none."""

    if not path:
        return None
    spec = importlib.util.spec_from_file_location("asta_bench_fix", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.apply


async def run_in_wall(folder: Path, state: TaskState, inside: list[str], shown: list[str], fix) -> TaskState:
    """COMMAND run behind the wall for one sample, in its trial folder FOLDER."""

    try:
        sandbox()
    except ProcessLookupError:
        pass  # no sandbox: the task is one this solver runs as the benchmark defines it
    else:
        raise RuntimeError("this task gives its agent the benchmark's Docker sandbox, which this solver does not provide")
    limits = sample_limits()
    unheld = [n for n, l in (("token", limits.token), ("message", limits.message), ("cost", limits.cost)) if l.limit]
    if unheld:
        # Inspect counts these on model calls made through it, and the run's go through the gateway instead.
        raise RuntimeError(f"a {', '.join(unheld)} limit is set, which this solver cannot hold for the run")

    side = folder / "wall"
    (side / "task").mkdir(parents=True, exist_ok=True)
    (folder / "work").mkdir(exist_ok=True)
    (side / "task" / "instruction.md").write_text(f"{state.input_text}\n\n{rules(state)}\n", encoding="utf-8")
    fixes = [said] if fix is not None and (said := fix(state.tools)) else []
    if fixes:  # outside the wall: the trial's folder itself is not shown inside
        (folder / "fixes.txt").write_text("".join(f"{said}\n" for said in fixes), encoding="utf-8")

    server = await serve_tools(side / "tools.sock", state.tools, side / "tools.log")
    # A trial run again (a sample taken up) finds the model socket its ended wall left behind. wall.sh waits only for
    # the socket file to exist, so a stale one lets the wall start before the new gateway has bound it, and the run's
    # first model call is reset. The gateway unlinks and binds it afresh; it is removed here first.
    (side / "model.sock").unlink(missing_ok=True)
    with (folder / "wall.out").open("ab") as out:
        # A process group of its own, so that when the harness ends the sample (its time limit) the whole wall is
        # ended with it.
        run = await asyncio.create_subprocess_exec(
            "bash", str(HERE / "wall.sh"), str(folder), *shown, "--", *inside,
            stdin=asyncio.subprocess.DEVNULL, stdout=out, stderr=out, start_new_session=True,
        )
        try:
            code = await run.wait()
        finally:
            if run.returncode is None:
                os.killpg(run.pid, signal.SIGTERM)
                await run.wait()
            server.close()
    answer = folder / "work" / ANSWER
    text = answer.read_text(encoding="utf-8", errors="replace") if answer.is_file() else ""
    state.metadata["run"] = {"exit_code": code, "answer_file": answer.is_file(), "command": inside,
                              "shown": shown[1::2], **({"fixes": fixes} if fixes else {})}
    state.output = ModelOutput.from_content(model="gpal", content=text)
    state.messages.append(ChatMessageAssistant(content=text))
    return state


@solver
def room(trials: str, model: str, command: list[str], show: list[str] | None = None, gap: float = 180.0,
         commit: str = "", listing: str = "", fix: str = "") -> Solver:
    """COMMAND behind the wall for each sample of the task; TRIALS is the folder the samples' trial folders go in.
    MODEL is only the name the harness logs the run's token counts under."""

    # A run taken up again keeps the gap it was set up with; ASTA_START_GAP, when set, gives the gap for this harness
    # run instead (setup.sh sets 0 when it takes a run up: only the samples left are started).
    gap = float(os.environ.get("ASTA_START_GAP", gap))
    base = Path(trials).resolve()
    shown = [word for folder in show or [] for word in ("--show", str(folder))]
    applies = load_fix(fix)
    one_at_a_time = asyncio.Lock()
    last_start: list[float] = []

    async def solve(state: TaskState, generate: Generate) -> TaskState:
        sample = str(state.sample_id)
        folder = base / sample
        async with one_at_a_time:
            if last_start:
                wait = last_start[-1] + float(gap) - time.monotonic()
                if wait > 0:
                    await asyncio.sleep(wait)
            last_start.append(time.monotonic())
        folder.mkdir(parents=True, exist_ok=True)
        if listing:
            with Path(listing).open("a", encoding="utf-8") as out:
                out.write(f"{sample[:8]}\t{folder}\n")
        began = time.time()
        inside = [str(word).replace("{trial}", str(folder)) for word in command]
        state = await run_in_wall(folder, state, inside, shown, applies)
        # The file watch.py takes as "this trial has ended".
        Path(f"{folder}.exit").write_text(f"{state.metadata['run']['exit_code']}\n", encoding="utf-8")
        used = tokens_used(folder / "wall" / "gateway.log")
        usage = as_usage(used)
        if usage is not None:
            # A count that does not add up is logged as a warning by the benchmark's helper and still recorded: the
            # sample's answer is not thrown away over its bookkeeping.
            record_model_usage_with_inspect(model, usage, allow_invalid=True)
        state.metadata["run"].update(trial=str(folder), model=model, commit=commit,
                                      seconds=round(time.time() - began, 1), model_requests=used)
        return state

    return solve
