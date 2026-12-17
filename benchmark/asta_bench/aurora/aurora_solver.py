"""The solver of an AstaBench task that gives its agent a container (the benchmark's own sandbox), on Aurora: a command
is run beside the task's container, and every step it carries out is carried out in that container.

  inspect eval <task file>@ds1000_validation --sample-id ID --model none/none --sandbox docker:<compose file> \
      --solver aurora_solver.py@beside_sandbox -S trials=DIR -S model=M -S repo=REPO -S token_file=FILE \
      -S upstream=URL -S 'command=["ARGV0", ...]' [-S proxy=URL] [-S runner_image=NAME] [-S seconds=S] \
      [-S answer=FILE|none] [-S hand_in_steps=true]

(setup.sh makes that call.) It knows nothing of what is run: COMMAND is whatever is run, `{trial}` in any word of it
standing for the sample's trial folder, DIR/<sample id>, and `{work}` for the working folder of the task's container.
REPO is the repository unpacked on the node, shown read-only in the command's container at INSIDE, its path on the
workstation, where its interpreter was built, so every path in it holds. The harness starts the task's container and,
after the run, the task is graded as its own step (grade.sh), or by the harness itself for a task whose scorer reads
the container. For each sample this

1. writes the statement, TRIAL/wall/task/instruction.md: the benchmark's words for the sample, then one paragraph of
   what is true of this run that those words do not say (where the work is carried out, the limits, where the answer
   goes);
2. serves one unix socket, TRIAL/wall/tools.sock. A request on it is carried out in the task's container with the
   harness's own sandbox calls: {"exec": COMMAND, "cwd", "timeout", "input", "environment"} gives {"exit_code",
   "output"}. The command and file tools send every step there when the variable HARNESS_SANDBOX_SOCKET names it
   (harness_sandbox.py, put into the code by apply_overlay.py), so no such step is carried out anywhere else. The
   task's own tools are served on the same socket;
3. starts the model gateway (benchmark/common/gateway.py), which holds the way to a token outside every container, and
   logs the token counts;
4. runs COMMAND in a container of its own with no network: the code read-only (without benchmark/), this sample's
   trial folder, an empty folder at the path of the task container's working folder (so a command that names that
   folder finds one, while every step goes to the task's container), and through the trial folder the two sockets.
   That container is what keeps the run's own process, and any Episode file a model wrote that it loads, away from
   the harness's files, where the task's answers are. Nothing is copied: the Episodes run from the code where it is;
5. hands the harness the content of ANSWER in the task container's working folder as the completion, and records the
   token counts in the sample's transcript.
"""

from __future__ import annotations

import asyncio
import contextvars
import json
import os
import re
import signal
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from inspect_ai.model import ChatMessageAssistant, ModelOutput, ModelUsage, execute_tools
from inspect_ai.solver import Generate, Solver, TaskState, solver
from inspect_ai.tool import ToolCall, ToolDef
from inspect_ai.util import sample_limits, sandbox

from astabench.util.model import record_model_usage_with_inspect

HERE = Path(__file__).resolve().parent
COMMON = HERE.parents[1] / "common"  # gateway.py and relay.py, every suite's
ANSWER = "answer.txt"
INSIDE = "/home/chia/repos/OpenChia"  # where the code is shown: the path its interpreter was built at
TOOL_COMMAND = "/usr/local/bin/asta-tool"  # in the task's container: the command that reaches the task's own tools
PATIENCE = 43200  # how long a request waits its turn at a busy model service, in seconds: as long as the longest job
LONGEST_REQUEST = 32 << 20  # one request line, in bytes: a file being written travels in it
COUNTS = ("input_tokens", "output_tokens", "total_tokens", "reasoning_tokens", "cached_tokens")


def rules(folder: str, network: bool, seconds: int = 0, names: tuple = (), answer: str = ANSWER) -> str:
    """The one paragraph after the benchmark's words: what is true of this run that those words do not say."""

    limits = sample_limits()
    held = [f"{name} {limit.limit:g} seconds" for name, limit in (("time", limits.time), ("working time", limits.working)) if limit.limit]
    return " ".join([
        "The benchmark gives this task a container of its own, and this run works in it: every command you carry "
        f"out, and every file you read, write, change or search, is in that container, in its working folder {folder}.",
        (f"This run has {seconds} seconds from its start, and is then ended; whatever "
         + (f"the file {answer} holds" if answer else "the container holds")
         + " then is what the scorer reads. That time is this run's own, not the benchmark's, which sets no limit on "
         "time, steps, cost or tool calls for this task.")
        if seconds
        else "The benchmark and its harness set no limit on time, steps, cost or tool calls for this task."
        if not held
        else f"The harness ends this run at its limit of {' and '.join(held)}.",
        "Commands in the container reach the internet." if network else "The container has no network.",
        (f"The benchmark gives this task {len(names)} tools ({', '.join(names)}), run by the benchmark's own code: the "
         "command `asta-tool list` prints each tool's own description and arguments, and "
         "`asta-tool NAME '{\"argument\": value}'` calls one and prints what it returned.")
        if names else "The benchmark gives this task no tools.",
        (f"The answer is the whole content of the file {answer} in that working folder when the run ends; the "
         "benchmark's scorer reads it as written, so it must have the form the words above ask for.")
        if answer
        else "The benchmark's scorer reads what the words above say to leave in the container, as it stands there "
             "when the run ends.",
    ])


async def serve(path: Path, box, tools, log: Path, steps: Path | None = None) -> asyncio.AbstractServer:
    """One JSON request line in, one JSON reply out, per connection: a step in the task's container, or a task tool.
    Each command is also written to STEPS, when it is given, as the benchmark's scorer reads a step."""

    listing = [{"name": d.name, "description": d.description, "arguments": d.parameters.model_dump(exclude_none=True)} for d in map(ToolDef, tools)]
    context = contextvars.copy_context()  # each call is a call of this sample: its transcript, its limits

    async def call(request: dict) -> dict:
        if isinstance(request.get("exec"), str):
            seconds = request.get("timeout")
            seconds = int(seconds) if isinstance(seconds, (int, float)) and seconds > 0 else 86_400
            given = request.get("input")
            environment = {str(k): str(v) for k, v in (request.get("environment") or {}).items()}
            try:
                done = await box.exec(
                    ["bash", "-c", request["exec"]], input=given if isinstance(given, str) else None,
                    cwd=request.get("cwd") or None, env=environment, timeout=seconds,
                )
            except TimeoutError:
                return {"exit_code": 124, "output": f"[Command timed out after {seconds}s]"}
            except Exception as failed:  # the sandbox could not carry it out: said as the command's own failure
                return {"exit_code": 1, "output": f"{type(failed).__name__}: {failed}"}
            output = done.stdout + (("\n" if done.stdout and not done.stdout.endswith("\n") else "") + done.stderr if done.stderr else "")
            return {"exit_code": done.returncode, "output": output}
        if request.get("list"):
            return {"tools": listing}
        name, arguments = request.get("tool"), request.get("arguments")
        if not isinstance(name, str) or not isinstance(arguments, dict):
            return {"error": 'a request is {"exec": COMMAND}, {"tool": NAME, "arguments": {...}} or {"list": true}'}
        made = ToolCall(id=f"gpal-{time.monotonic_ns()}", function=name, arguments=arguments)
        result = await execute_tools([ChatMessageAssistant(content="", tool_calls=[made])], tools)
        message = result.messages[0]
        return {"error": message.error.message} if message.error is not None else {"text": message.text}

    async def handle(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        began, started = time.monotonic(), datetime.now(timezone.utc)
        try:
            request = json.loads(await reader.readline())
            reply = await asyncio.create_task(call(request), context=context.copy())
        except ValueError as bad:
            request, reply = {}, {"exit_code": 1, "output": f"the request is not one JSON line: {type(bad).__name__}"}
        body = json.dumps(reply).encode() + b"\n"
        with log.open("a", encoding="utf-8") as out:  # what kind of step and how it went; never what was sent or came back
            out.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%S"), "step": "exec" if "exec" in request else request.get("tool") or "list",
                                  "exit_code": reply.get("exit_code"), "bytes": len(body), "seconds": round(time.monotonic() - began, 1)}) + "\n")
        if steps is not None and isinstance(request.get("exec"), str) and not isinstance(request.get("input"), str):
            # A command of the run; a file step of the harness is the one that carries an input, and is no code run.
            with steps.open("a", encoding="utf-8") as out:
                out.write(json.dumps({
                    "action": {"type": "execute", "content": request["exec"]}, "observation": reply.get("output") or "",
                    "execution_start_time": started.isoformat(), "execution_end_time": datetime.now(timezone.utc).isoformat(),
                }) + "\n")
        writer.write(body)
        await writer.drain()
        writer.close()

    if path.exists():
        path.unlink()
    return await asyncio.start_unix_server(handle, path=str(path), limit=LONGEST_REQUEST)


def tokens_used(log: Path) -> dict:
    """What the gateway's log adds up to: each count over the requests that stated it, and how many requests did."""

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


@solver
def beside_sandbox(
    trials: str, model: str, repo: str, token_file: str, upstream: str, command: list[str], proxy: str = "",
    runner_image: str = "gpal-runner", seconds: int = 0, answer: str = ANSWER, hand_in_steps: bool = False,
) -> Solver:
    """COMMAND beside the task's container for each sample; TRIALS is the folder the samples' trial folders go in.
    MODEL is only the name the harness logs the run's token counts under. HAND_IN_STEPS is for a task scored from the
    code that was run (SUPER): the answer is handed in with the commands carried out, in the form that task documents
    for a solver with its own way of running code."""

    answer_file = "" if str(answer).strip().lower() in ("", "none") else str(answer)

    async def solve(state: TaskState, generate: Generate) -> TaskState:
        box = sandbox()  # the task's own container; a task without one is not this solver's
        limits = sample_limits()
        unheld = [n for n, limit in (("token", limits.token), ("message", limits.message), ("cost", limits.cost)) if limit.limit]
        if unheld:
            raise RuntimeError(f"a {', '.join(unheld)} limit is set, which this solver cannot hold for the run")

        folder = (Path(trials) / re.sub(r"[^A-Za-z0-9_.-]", "_", str(state.sample_id))).resolve()
        side = folder / "wall"
        (side / "task").mkdir(parents=True, exist_ok=True)
        (folder / "gpal").mkdir(exist_ok=True)
        where = (await box.exec(["pwd"])).stdout.strip() or "/"
        environment = {name: proxy for name in ("http_proxy", "https_proxy", "HTTP_PROXY", "HTTPS_PROXY")} if proxy else {}
        names = tuple(d.name for d in map(ToolDef, state.tools))
        if names:
            # The task's own tools are reached from the task's container, where every command of the run is carried
            # out: the command is put there, and it speaks to this sample's tool service on the socket the trial
            # folder (shown in the container at its own path) holds.
            environment["ASTA_TOOL_SOCKET"] = str(side / "tools.sock")
            await box.write_file(TOOL_COMMAND, (HERE / "asta-tool").read_text(encoding="utf-8"))
            await box.exec(["chmod", "755", TOOL_COMMAND])
        (side / "task" / "instruction.md").write_text(f"{state.input_text}\n\n{rules(where, True, int(seconds), names, answer_file)}\n", encoding="utf-8")
        inside = [str(word).replace("{trial}", str(folder)).replace("{work}", where) for word in command]

        server = await serve(side / "tools.sock", box, state.tools, side / "tools.log", side / "steps.jsonl" if hand_in_steps else None)
        outside = {k: v for k, v in dict(os.environ, **environment).items() if not k.endswith("_API_KEY")}
        gateway = await asyncio.create_subprocess_exec(
            sys.executable, str(COMMON / "gateway.py"), "--socket", "model.sock", "--log", "gateway.log",
            "--patience", str(PATIENCE), "--upstream", upstream, "--token-command", json.dumps(["cat", token_file]),
            cwd=side, env=outside, stdin=asyncio.subprocess.DEVNULL, start_new_session=True,
        )
        began = time.time()
        try:
            for _ in range(100):
                if (side / "model.sock").exists():
                    break
                await asyncio.sleep(0.1)
            name = f"run-{os.getpid()}-{folder.name}"
            with (folder / "runner.out").open("ab") as out:
                # The working folder's path, empty, in the command's own container, unless it is the root itself.
                empty = ["--mount", f"type=tmpfs,destination={where}"] if where != "/" else []
                run = await asyncio.create_subprocess_exec(
                    "podman", "run", "--rm", "--name", name, "--network", "none",
                    "-v", f"{repo}:{INSIDE}:ro", "--mount", f"type=tmpfs,destination={INSIDE}/benchmark", *empty,
                    "-v", f"{folder}:{folder}:rw", "-v", f"{COMMON / 'relay.py'}:/opt/relay.py:ro",
                    "-w", str(folder), "-e", "PYTHONDONTWRITEBYTECODE=1", "-e", "HOME=/tmp",
                    "-e", f"HARNESS_SANDBOX_SOCKET={side / 'tools.sock'}", "-e", f"HARNESS_SANDBOX_ENVIRONMENT={json.dumps(environment)}",
                    runner_image, f"{INSIDE}/.venv/bin/python", "/opt/relay.py", "inner", f"8081={side / 'model.sock'}", "--", *inside,
                    stdin=asyncio.subprocess.DEVNULL, stdout=out, stderr=out, start_new_session=True,
                )
                try:
                    # The time this run is given, when it is given one: the queue this job sits in ends the whole job
                    # at a fixed hour, so the run is ended before that and what it has left is still graded.
                    code = await asyncio.wait_for(run.wait(), timeout=int(seconds)) if int(seconds) else await run.wait()
                except asyncio.TimeoutError:
                    code = None
                finally:
                    if run.returncode is None:
                        stop = await asyncio.create_subprocess_exec("podman", "rm", "-f", name, stdout=asyncio.subprocess.DEVNULL, stderr=asyncio.subprocess.DEVNULL)
                        await stop.wait()
        finally:
            server.close()
            if gateway.returncode is None:
                os.killpg(gateway.pid, signal.SIGTERM)
                await gateway.wait()

        # Read with a command of the container, not by copying the file out: the engine's copy of a file that is
        # not there fails as a general error, which would end the sample unscored instead of scoring no answer.
        if answer_file:
            read = await box.exec(["cat", answer_file])
            answered = read.returncode == 0
            text = read.stdout if answered else ""
        else:
            answered, text = False, ""
        if hand_in_steps:
            kept = side / "steps.jsonl"
            history = [json.loads(line) for line in kept.read_text(encoding="utf-8").splitlines()] if kept.is_file() else []
            try:
                result = json.loads(text)
            except ValueError:
                result = text
            text = json.dumps({"exec_result": result, "history": history, "submitted": int(answered and bool(text.strip()))})
        used = tokens_used(side / "gateway.log")
        if used["with_counts"]:
            cached = used["cached_tokens"]
            record_model_usage_with_inspect(
                model,
                ModelUsage(
                    input_tokens=used["input_tokens"] - cached, output_tokens=used["output_tokens"],
                    total_tokens=used["total_tokens"] or used["input_tokens"] + used["output_tokens"],
                    input_tokens_cache_read=cached or None, reasoning_tokens=used["reasoning_tokens"] or None,
                ),
                allow_invalid=True,
            )
        state.metadata["run"] = {"exit_code": code, "ended_at_its_time": code is None, "answer_file": answered, "trial": str(folder), "command": inside, "seconds": round(time.time() - began, 1), "model_requests": used}
        state.output = ModelOutput.from_content(model="gpal", content=text)
        state.messages.append(ChatMessageAssistant(content=text))
        return state

    return solve
