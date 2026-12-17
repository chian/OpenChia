"""GPAL's entry: what a run is supplied, when a start is refused, where the wrapped tools keep their files, and
running again to continue.

These tests run a small Episode folder of their own, written under a
temporary directory and passed to ``gpal.run.run_task`` as the root, not the
root in ``gpal/episodic_workflow/root``: what is tested is the entry itself.
The small Episode writes numbers.txt a go with one more number in it, with
write_file, and counts the lines with a single command; its credit is the count
over the number the task statement names, and its stop rule ends it when the
fitted gain of the next go is nil. The write and the single command are
stand-ins supplied in place of
``gpal.episodic_workflow.episode_support.file_tools.write_file`` and
``gpal.episodic_workflow.episode_support.terminal_command.run_command``, in their forms
``write_file(path, text)`` and ``run_command(command)``; they act in the
working folder of the run's terminal, as the tools do. The model transport is
scripted with no answers: the small Episode never asks the model.

One test gives the small Episode a go that asks the model, and runs it from
the command line with the model address set to a Responses service on the
loopback interface: the form of the answer that the go hands ``ask_model`` is
the schema that service is sent.

The command line is run in process with the repository taken to be the test's
temporary directory, so every run folder it names is inside it.
"""

from __future__ import annotations

import asyncio
import json
import re
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace

import pytest

import gpal.episodic_workflow.episode_support.file_tools
import gpal.episodic_workflow.episode_support.terminal_command
import gpal.__main__ as entry
import gpal.run
from gpal.config import COMMAND_SECONDS, ConfigError, settings_from, terminal_from
from gpal.run import RESULT, STATE, recorded_run, run_task
from hermes_constants import get_hermes_home
from episode_runtime.episode_folder_run import supplied

NUMBERS = 4
TASK = f"Write the numbers from 1 to {NUMBERS} into numbers.txt, one a line."

COUNTER = {
    "goal.py": '''\
GOAL = "Every number from one to the count the task statement names, written into numbers.txt, one a line."
RESULT = "How many lines numbers.txt holds, as a single command counted them."
''',
    "task.py": '''\
async def go(summary, tools, children):
    """One write gives numbers.txt the next number; one command counts the lines."""
    number = summary["counted"] + 1
    await tools["write_file"]("numbers.txt", "".join(f"{each}\\n" for each in range(1, number + 1)))
    counted = await tools["run_command"]("wc -l < numbers.txt")
    return {"number": number, "counted": int(counted["output"])}
''',
    "credit.py": '''\
MEANING = "The share of the numbers named that numbers.txt holds, as the last count found it."


def credit(summary):
    return min(1.0, summary["counted"] / summary["target"])
''',
    "yield_estimator.py": '''\
FORMULA = (
    "The expected next gain is the mean credit gain per go so far, capped by the room left below the "
    "ceiling credit of one; the Episode stops when it is at most SETTINGS['enough']."
)
SETTINGS = {"enough": 1e-9}


def fit(record, settings):
    if not record:
        return {"fitted": False, "expected_next_gain": None, "upper": None}
    mean = sum(entry["credit_after"] - entry["credit_before"] for entry in record) / len(record)
    room = 1.0 - record[-1]["credit_after"]
    return {"fitted": True, "expected_next_gain": max(0.0, min(mean, room)), "upper": 1.0}


def should_stop(fit_result, settings):
    return fit_result["expected_next_gain"] <= settings["enough"]
''',
    "episode.py": '''\
from gpal.episodic_workflow.episode_support.file_tools import write_file
from gpal.episodic_workflow.episode_support.terminal_command import run_command

TOOLS = {"write_file": write_file, "run_command": run_command}
''',
    "messages/read_from_parent.py": '''\
import re

ACCEPTS = {"task": "The task statement; its last number is how many numbers are to be written."}
REQUIRED = ("task",)


def read_from_parent(message):
    return {"target": int(re.findall(r"[0-9]+", message["given"]["task"])[-1])}
''',
    "messages/internal_summary.py": '''\
def internal_summary(given, outcomes):
    return {"target": given["target"], "counted": outcomes[-1]["counted"] if outcomes else 0}
''',
    "messages/final_to_parent.py": '''\
OFFERS = {"lines": "How many lines numbers.txt holds, as the last count found it."}


def final_to_parent(summary, asked):
    found = {"lines": summary["counted"]} if "lines" in asked else {}
    return {"found": found, "not_settled": {}, "needs": []}
''',
}

# What one answer of the asking go looks like, and an answer in that form.
FORM = {
    "type": "object",
    "properties": {"choice": {"type": "string", "enum": ["write", "end"]}, "why": {"type": "string"}},
    "required": ["choice", "why"],
}
ANSWER = {"choice": "write", "why": "the next number is not written yet"}

# The files of the small Episode that differ when each go first asks the model, handing ask_model FORM.
ASKING = {
    "task.py": f"FORM = {FORM!r}\n"
    + '''\


async def go(summary, tools, children):
    """The model is asked about the next number; one write gives it; one command counts the lines."""
    number = summary["counted"] + 1
    chosen = await tools["ask_model"](
        "counter", "Answer with one JSON object.", f"Write the number {number} next, or end?", dict, FORM
    )
    await tools["write_file"]("numbers.txt", "".join(f"{each}\\n" for each in range(1, number + 1)))
    counted = await tools["run_command"]("wc -l < numbers.txt")
    return {"number": number, "chosen": chosen, "counted": int(counted["output"])}
''',
    "episode.py": '''\
from gpal.episodic_workflow.episode_support.file_tools import write_file
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.terminal_command import run_command

TOOLS = {"ask_model": ask_model, "write_file": write_file, "run_command": run_command}
''',
}


class StandIns:
    """The write and the single command, acting in the working folder of the run's terminal.

    Each call keeps what the run in progress was supplied and the home the wrapped
    tools would use for their process-wide files. ``fail_at`` is the write, counted
    from one, at which the working folder cannot be reached.
    """

    def __init__(self, fail_at=None):
        self.calls = []
        self._fail_at = fail_at

    def _seen(self, kind, **what):
        self.calls.append(
            {
                "kind": kind,
                "terminal": supplied("terminal"),
                "state_dir": supplied("state_dir"),
                "model_transport": supplied("model_transport"),
                "settings": supplied("settings"),
                "process_home": get_hermes_home(),
                **what,
            }
        )

    async def write_file(self, path, text):
        self._seen("write", path=path, text=text)
        if sum(call["kind"] == "write" for call in self.calls) == self._fail_at:
            raise ConnectionError("the working folder cannot be reached")
        (Path(supplied("terminal")["cwd"]) / path).write_text(text, encoding="utf-8")
        return {"path": path, "written": len(text), "error": None}

    async def run_command(self, command):
        self._seen("command", command=command)
        numbers = Path(supplied("terminal")["cwd"]) / "numbers.txt"
        lines = len(numbers.read_text(encoding="utf-8").splitlines()) if numbers.exists() else 0
        return {"command": command, "exit_code": 0, "output": f"{lines}\n"}

    def numbers_written(self):
        return [int(re.findall(r"[0-9]+", call["text"])[-1]) for call in self.calls if call["kind"] == "write"]


class Unasked:
    """A scripted model transport with no answers."""

    def __init__(self):
        self.asked = []

    async def __call__(self, request):
        self.asked.append(request)
        raise RuntimeError("the scripted model has no answer")


def _held(directory):
    """Every path under ``directory`` with the bytes of each file, or None when it does not exist."""

    if not directory.exists():
        return None
    return {path: path.read_bytes() if path.is_file() else None for path in directory.rglob("*")}


@pytest.fixture
def counter(tmp_path, monkeypatch):
    root = tmp_path / "counter"
    for name, text in COUNTER.items():
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text, encoding="utf-8")
    working = tmp_path / "working"
    working.mkdir()
    env = {"GPAL_WORKING_DIRECTORY": str(working)}
    out = tmp_path / "run"
    # The command line, run in process: the repository is the temporary directory, the root is the small
    # Episode, and main's own setting of the process home is undone after the test.
    monkeypatch.setattr(entry, "REPOSITORY", tmp_path)
    monkeypatch.setattr(gpal.run, "ROOT_FOLDER", root)
    monkeypatch.setenv("HERMES_HOME", str(tmp_path / "home"))
    task_file = tmp_path / "task.md"
    task_file.write_text(TASK)

    def stand_in(fail_at=None):
        tools = StandIns(fail_at)
        monkeypatch.setattr(gpal.episodic_workflow.episode_support.file_tools, "write_file", tools.write_file)
        monkeypatch.setattr(gpal.episodic_workflow.episode_support.terminal_command, "run_command", tools.run_command)
        return tools

    def run(tools, transport=None, settings=None):
        return asyncio.run(
            run_task(
                TASK,
                transport=transport or Unasked(),
                terminal=terminal_from(env),
                out_dir=out,
                settings=settings_from({}) if settings is None else settings,
                root=root,
            )
        )

    def goes():
        events = [json.loads(line) for line in (out / "record.jsonl").read_text().splitlines()]
        return [event["go"] for event in events if event["event"] == "go"]

    return SimpleNamespace(
        root=root, working=working, env=env, out=out, task_file=task_file, stand_in=stand_in, run=run, goes=goes
    )


@pytest.fixture
def responses_service():
    """A Responses service on the loopback interface: it answers every request with ANSWER, and keeps what each
    request held and how it was authorised."""

    asked, authorised = [], []
    reply = {"status": "completed", "output": [{"type": "message", "content": [{"type": "output_text", "text": json.dumps(ANSWER)}]}]}

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            asked.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
            authorised.append(self.headers["Authorization"])
            payload = json.dumps(reply).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield SimpleNamespace(url=f"http://127.0.0.1:{server.server_port}", asked=asked, authorised=authorised)
    server.shutdown()
    server.server_close()


def _entry_env(working):
    return {"GPAL_MODEL_URL": "http://127.0.0.1:9", "GPAL_MODEL_NAME": "scripted", "GPAL_WORKING_DIRECTORY": str(working)}


def test_every_tool_of_the_run_reaches_what_the_run_was_supplied_and_acts_in_the_working_folder(counter):
    transport = Unasked()
    terminal = terminal_from(counter.env)
    settings = settings_from({"GPAL_SHOWN_TEXT_CHARS": "900"})

    tools = counter.stand_in()
    result = counter.run(tools, transport, settings=settings)

    assert result["report"]["found"] == {"lines": NUMBERS}
    assert (counter.working / "numbers.txt").read_text().splitlines() == [str(number) for number in range(1, NUMBERS + 1)]
    assert {call["kind"] for call in tools.calls} == {"write", "command"}
    for call in tools.calls:
        assert call["model_transport"] is transport
        assert (call["settings"], call["terminal"]) == (settings, terminal)
        assert Path(call["state_dir"]) == counter.out.resolve() / STATE
    assert transport.asked == []


# The two ways the environment names the service: behind a gateway that holds the credentials, and with a
# command that prints the bearer token of each request.
TOKEN = "made-up-token"
TOKEN_COMMANDS = {"no token command": None, "a token command": [sys.executable, "-c", f"print({TOKEN!r})"]}


@pytest.mark.parametrize("named", TOKEN_COMMANDS)
def test_the_form_a_go_hands_ask_model_is_the_schema_the_service_named_in_the_environment_is_sent(counter, responses_service, named):
    for name, text in ASKING.items():
        (counter.root / name).write_text(text, encoding="utf-8")
    counter.stand_in()
    env = {**_entry_env(counter.working), "GPAL_MODEL_URL": responses_service.url}
    if TOKEN_COMMANDS[named]:
        env["GPAL_MODEL_TOKEN_COMMAND"] = json.dumps(TOKEN_COMMANDS[named])

    assert entry.main(["--task-file", str(counter.task_file), "--out", str(counter.out)], env=env) == 0

    events = [json.loads(line) for line in (counter.out / "record.jsonl").read_text().splitlines()]
    chosen = [event["outcome"]["chosen"] for event in events if event["event"] == "go"]
    # Every go asked once, was answered by the service, and sent it the form with the question.
    assert chosen and all(answer == ANSWER for answer in chosen)
    schemas = [sent["text"]["format"]["schema"] for sent in responses_service.asked]
    # The service is sent everything the form says; what the form leaves unsaid is the transport's to say.
    assert [{key: schema[key] for key in FORM} for schema in schemas] == [FORM] * len(chosen)
    assert {sent["text"]["format"]["type"] for sent in responses_service.asked} == {"json_schema"}
    assert set(responses_service.authorised) == {f"Bearer {TOKEN}" if TOKEN_COMMANDS[named] else None}


def test_the_working_folder_is_the_terminal_directory_and_further_terminal_settings_are_kept(tmp_path):
    further = {"backend": "docker", "docker_image": "python:3.12"}
    terminal = terminal_from({"GPAL_WORKING_DIRECTORY": "/workspace", "GPAL_TERMINAL": json.dumps(further)})
    assert terminal["cwd"] == "/workspace"
    assert further.items() <= terminal.items()

    local = terminal_from({"GPAL_WORKING_DIRECTORY": str(tmp_path)})
    assert Path(local["cwd"]) == tmp_path.resolve()

    with pytest.raises(ConfigError, match="GPAL_WORKING_DIRECTORY"):
        terminal_from({"GPAL_WORKING_DIRECTORY": str(tmp_path), "GPAL_TERMINAL": json.dumps({"cwd": "/elsewhere"})})
    with pytest.raises(ConfigError, match="not a directory"):
        terminal_from({"GPAL_WORKING_DIRECTORY": str(tmp_path / "absent")})


def _limit_the_wrapped_tool_reads(terminal, state_dir):
    """The seconds the terminal tool gives a command that names no time of its own, under ``terminal``."""
    with gpal.episodic_workflow.episode_support.terminal_command.acting_in(state_dir, terminal):
        from tools.terminal_tool import _get_env_config

        return _get_env_config()["timeout"]


def test_a_command_of_the_run_may_take_gpal_s_own_time_unless_gpal_terminal_names_one(tmp_path):
    working = tmp_path / "work"
    working.mkdir()
    built = terminal_from({"GPAL_WORKING_DIRECTORY": str(working)})
    named = terminal_from({"GPAL_WORKING_DIRECTORY": str(working), "GPAL_TERMINAL": json.dumps({"timeout": 60})})
    wrapped_own = _limit_the_wrapped_tool_reads({"backend": "local", "cwd": str(working)}, tmp_path / "state")

    assert _limit_the_wrapped_tool_reads(built, tmp_path / "state") == COMMAND_SECONDS > wrapped_own
    assert _limit_the_wrapped_tool_reads(named, tmp_path / "state") == 60


def test_the_time_the_run_s_terminal_gives_is_the_time_a_command_has(tmp_path, monkeypatch):
    working = tmp_path / "work"
    working.mkdir()
    longer_than_short, short, long = 4, 2, 60
    command = f"sleep {longer_than_short}; echo finished"
    ran = {}
    for limit in (short, long):
        terminal = terminal_from({"GPAL_WORKING_DIRECTORY": str(working), "GPAL_TERMINAL": json.dumps({"timeout": limit})})
        supplies = {"terminal": terminal, "state_dir": str(tmp_path / "state")}
        monkeypatch.setattr(gpal.episodic_workflow.episode_support.terminal_command, "supplied", supplies.__getitem__)
        ran[limit] = asyncio.run(gpal.episodic_workflow.episode_support.terminal_command.run_command(command))

    assert ran[short]["exit_code"] == 124 and "finished" not in ran[short]["output"]
    assert ran[long]["exit_code"] == 0 and "finished" in ran[long]["output"]


# Each way --out can be written that the parser takes, given the run's folder and another folder.
SPELLINGS = {
    "separate": lambda out, other: ["--out", str(out)],
    "joined": lambda out, other: [f"--out={out}"],
    "relative": lambda out, other: ["--out", out.name],
    "repeated": lambda out, other: ["--out", str(other), "--out", str(out)],
    "repeated_joined": lambda out, other: [f"--out={other}", "--out", str(out)],
}


@pytest.mark.parametrize("spelling", SPELLINGS)
def test_however_out_is_spelt_the_wrapped_tools_keep_their_files_inside_the_run_folder(counter, tmp_path, monkeypatch, spelling):
    monkeypatch.chdir(tmp_path)
    other = tmp_path / "other"
    tools = counter.stand_in()

    assert entry.main(["--task-file", str(counter.task_file), *SPELLINGS[spelling](counter.out, other)], env=_entry_env(counter.working)) == 0

    homes = {call["process_home"] for call in tools.calls}
    assert len(homes) == 1
    home = homes.pop()
    assert home.is_dir() and home.resolve().is_relative_to(counter.out.resolve())
    assert recorded_run(counter.out) == {"task": TASK, "ended": True}
    assert not other.exists()


@pytest.mark.parametrize("abbreviated", [["--ou", "{out}"], ["--o={out}"]])
def test_an_abbreviated_out_is_refused_and_nothing_is_made(counter, monkeypatch, abbreviated):
    home = get_hermes_home()
    tools = counter.stand_in()
    argv = ["--task-file", str(counter.task_file), *[part.format(out=counter.out) for part in abbreviated]]

    with pytest.raises(SystemExit) as refused:
        entry.main(argv, env=_entry_env(counter.working))

    assert refused.value.code == 2
    assert not counter.out.exists()
    assert get_hermes_home() == home
    assert tools.calls == []


def _no_working_directory(counter, env):
    del env["GPAL_WORKING_DIRECTORY"]


def _absent_working_directory(counter, env):
    env["GPAL_WORKING_DIRECTORY"] = str(counter.working / "absent")


def _no_model_address(counter, env):
    del env["GPAL_MODEL_URL"]


def _empty_task_file(counter, env):
    counter.task_file.write_text(" \n")


def _missing_task_file(counter, env):
    counter.task_file.unlink()


def _task_file_not_text(counter, env):
    counter.task_file.write_bytes(b"\xff\xfe numbers")


def _record_of_another_task(counter, env):
    counter.run(counter.stand_in())
    counter.task_file.write_text("Write the numbers from 1 to 9 into numbers.txt, one a line.")


def _record_without_a_root(counter, env):
    counter.out.mkdir()
    (counter.out / "record.jsonl").write_text(json.dumps({"event": "go", "run": "x", "go": 1, "outcome": {}}) + "\n")


def _root_that_does_not_load(counter, env):
    (counter.root / "credit.py").write_text("def credit(summary:\n", encoding="utf-8")


def _root_changed_since_its_record_began(counter, env):
    with pytest.raises(ConnectionError):
        counter.run(counter.stand_in(fail_at=3))
    with (counter.root / "goal.py").open("a", encoding="utf-8") as goal:
        goal.write("# changed after the run began\n")


REFUSED_STARTS = {
    "no working directory": _no_working_directory,
    "absent working directory": _absent_working_directory,
    "no model address": _no_model_address,
    "empty task file": _empty_task_file,
    "missing task file": _missing_task_file,
    "task file not text": _task_file_not_text,
    "record of another task": _record_of_another_task,
    "record without a root": _record_without_a_root,
    "root that does not load": _root_that_does_not_load,
    "root changed since its record began": _root_changed_since_its_record_began,
}


@pytest.mark.parametrize("refusal", REFUSED_STARTS)
def test_a_refused_start_is_said_and_leaves_the_run_folder_as_it_was(counter, capsys, refusal):
    env = _entry_env(counter.working)
    REFUSED_STARTS[refusal](counter, env)
    before = _held(counter.out)
    tools = counter.stand_in()

    assert entry.main(["--task-file", str(counter.task_file), "--out", str(counter.out)], env=env) == 2

    assert capsys.readouterr().err.strip()
    assert _held(counter.out) == before
    assert tools.calls == []


def test_a_damaged_record_is_refused_in_words_and_left_as_it_was(counter, capsys):
    with pytest.raises(ConnectionError):
        counter.run(counter.stand_in(fail_at=3))
    record = counter.out / "record.jsonl"
    lines = record.read_text().splitlines(keepends=True)
    lines[len(lines) // 2] = '{"event": "go", "cut\n'
    record.write_text("".join(lines))
    before = _held(counter.out)
    tools = counter.stand_in()

    assert entry.main(["--task-file", str(counter.task_file), "--out", str(counter.out)], env=_entry_env(counter.working)) == 2

    assert capsys.readouterr().err.strip()
    assert _held(counter.out) == before
    assert tools.calls == []


def test_an_out_directory_outside_the_repository_is_refused_in_plain_words(tmp_path, capsys):
    task_file = tmp_path / "task.md"
    task_file.write_text(TASK)
    out = tmp_path / "run"

    assert entry.main(["--task-file", str(task_file), "--out", str(out)], env=_entry_env(tmp_path)) == 2

    assert str(entry.REPOSITORY) in capsys.readouterr().err
    assert not out.exists()


def test_running_again_continues_an_unfinished_run_without_making_a_finished_go_again(counter):
    with pytest.raises(ConnectionError):
        counter.run(counter.stand_in(fail_at=3))
    assert recorded_run(counter.out) == {"task": TASK, "ended": False}
    assert counter.goes() == [1, 2]

    again = counter.stand_in()
    result = counter.run(again)

    assert again.numbers_written() == [3, 4]
    assert counter.goes() == list(range(1, NUMBERS + 1))
    assert (counter.working / "numbers.txt").read_text().splitlines() == [str(number) for number in range(1, NUMBERS + 1)]
    assert json.loads((counter.out / RESULT).read_text())["report"] == result["report"]
    assert recorded_run(counter.out) == {"task": TASK, "ended": True}


def test_running_again_on_a_finished_run_changes_nothing(counter):
    first = counter.run(counter.stand_in())
    kept = _held(counter.out)
    numbers = (counter.working / "numbers.txt").read_bytes()

    again = counter.stand_in()
    result = counter.run(again)

    assert again.calls == []
    assert result == {key: first[key] for key in result}
    assert _held(counter.out) == kept
    assert (counter.working / "numbers.txt").read_bytes() == numbers


def test_running_again_with_another_task_statement_is_refused_and_the_record_is_kept(counter):
    counter.run(counter.stand_in())
    record = (counter.out / "record.jsonl").read_bytes()

    with pytest.raises(ConfigError, match="another task statement"):
        asyncio.run(
            run_task(
                "Write the numbers from 1 to 9 into numbers.txt, one a line.",
                transport=Unasked(),
                terminal=terminal_from(counter.env),
                out_dir=counter.out,
                root=counter.root,
            )
        )
    assert (counter.out / "record.jsonl").read_bytes() == record


def test_the_command_line_says_which_of_ran_continued_and_already_ended_happened(counter, tmp_path, capsys):
    env = _entry_env(counter.working)
    fresh = tmp_path / "fresh"
    said = {}

    counter.stand_in()
    assert entry.main(["--task-file", str(counter.task_file), "--out", str(fresh)], env=env) == 0
    said["ran"] = capsys.readouterr().out
    (counter.working / "numbers.txt").unlink()

    argv = ["--task-file", str(counter.task_file), "--out", str(counter.out)]
    counter.stand_in(fail_at=2)
    with pytest.raises(ConnectionError):
        entry.main(argv, env=env)
    capsys.readouterr()

    continued = counter.stand_in()
    assert entry.main(argv, env=env) == 0
    said["continued"] = capsys.readouterr().out
    assert continued.numbers_written() == [2, 3, 4]

    ended = counter.stand_in()
    assert entry.main(argv, env=env) == 0
    said["ended"] = capsys.readouterr().out
    assert ended.calls == []

    assert len(set(said.values())) == len(said)
    for case, out in (("ran", fresh), ("continued", counter.out), ("ended", counter.out)):
        result = json.loads((out / RESULT).read_text())
        assert str(out / RESULT) in said[case] and result["ended_by"] in said[case]
