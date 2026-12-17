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

The command that launches a run is tested in tests/episode_runtime/test_launch.py.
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


