"""sitting: the repository's agent loop with the tool sets its Episode's task names, acting in the run's working folder.

The model is the repository's loopback fake provider (a real HTTP server
speaking the chat completions wire format), so the real client, agent loop,
tool registry, file tools and local terminal run end to end.
"""

import asyncio
import json
import os
import socket
import subprocess
import sys
from pathlib import Path

import pytest

import toolsets
from gpal.episodic_workflow.episode_support import sitting as sitting_module
from gpal.episodic_workflow.episode_support.sitting import sitting
from tests.fakes.fake_llm_provider import MODEL_ID, Error, FakeLLMServer, Text, ToolCall


@pytest.fixture
def working_folder(tmp_path):
    folder = tmp_path / "work"
    folder.mkdir()
    return folder


@pytest.fixture
def supply(monkeypatch, tmp_path, working_folder):
    """Supplies one run would give: a model at ``base_url``, a local terminal in the working folder and a state directory."""

    def install(base_url):
        supplies = {
            "model": {"base_url": base_url, "model": MODEL_ID, "api_mode": "chat_completions",
                      "reasoning_effort": None, "api_key": None},
            "terminal": {"backend": "local", "cwd": str(working_folder)},
            "state_dir": str(tmp_path / "state"),
        }
        monkeypatch.setattr(sitting_module, "supplied", supplies.__getitem__)
        return supplies

    return install


def sit(text, tool_sets):
    return asyncio.run(sitting(text, tool_sets))


def offered_tools(server):
    return {tool["function"]["name"] for tool in server.main_requests()[0]["tools"]}


def test_reads_writes_patches_and_runs_come_back_in_order_with_the_account(supply, working_folder):
    asked = [
        ("write_file", {"path": "fit.py", "content": "print(2)\n"}),
        ("read_file", {"path": "fit.py"}),
        ("patch", {"mode": "replace", "path": "fit.py", "old_string": "print(2)", "new_string": "print(3)"}),
        ("terminal", {"command": "python3 fit.py"}),
    ]
    account = "I wrote fit.py, changed it to print 3 and ran it; it printed 3."
    with FakeLLMServer([*(ToolCall(name, args) for name, args in asked), Text(account)]) as server:
        supply(server.base_url)
        result = sit("Write fit.py and run it.", ["file", "terminal"])

    assert result["failure"] is None
    assert result["account"] == account
    assert [(call["tool"], call["arguments"]) for call in result["calls"]] == asked
    assert all(call["result"] is not None for call in result["calls"])
    # The tools acted in the working folder: the patched file is there, and running it printed what it holds.
    assert (working_folder / "fit.py").read_text(encoding="utf-8-sig") == "print(3)\n"
    assert "3" in result["calls"][-1]["result"]["output"]


def test_commands_are_exactly_the_terminal_calls_with_what_they_printed(supply):
    script = [
        ToolCall("terminal", {"command": "echo first-line"}),
        ToolCall("write_file", {"path": "note.txt", "content": "x\n"}),
        ToolCall("terminal", {"command": "echo second-line; exit 3"}),
        Text("Ran two commands."),
    ]
    with FakeLLMServer(script) as server:
        supply(server.base_url)
        result = sit("Run two commands.", ["file", "terminal"])

    terminal_calls = [call for call in result["calls"] if call["tool"] == "terminal"]
    assert [command["command"] for command in result["commands"]] == [
        call["arguments"]["command"] for call in terminal_calls
    ]
    assert [command["exit_code"] for command in result["commands"]] == [0, 3]
    assert "first-line" in result["commands"][0]["output"]
    assert "second-line" in result["commands"][1]["output"]


def test_a_sitting_without_the_terminal_tool_set_has_no_terminal_tool(supply, working_folder):
    marker = working_folder / "ran.txt"
    script = [ToolCall("terminal", {"command": f"touch {marker}"}), Text("Tried to run a command.")]
    with FakeLLMServer(script) as server:
        supply(server.base_url)
        result = sit("Run a command.", ["file"])
        offered = offered_tools(server)

    assert offered and offered <= set(toolsets.resolve_toolset("file"))
    assert not offered & set(toolsets.resolve_toolset("terminal"))
    assert result["commands"] == []
    assert not marker.exists()


def test_an_unreachable_model_is_a_failure_in_plain_words_not_an_exception(supply, monkeypatch):
    # The loop's own patience with a provider that is away is not what is tested here.
    monkeypatch.setitem(sitting_module._HOME_CONFIG, "agent", {"api_max_retries": 1, "auto_recovery_cycles": 0})
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        closed_port = probe.getsockname()[1]
    supply(f"http://127.0.0.1:{closed_port}/v1")

    result = sit("Say hello.", ["file"])

    assert isinstance(result["failure"], str) and result["failure"].strip()
    assert result["calls"] == [] and result["commands"] == []


REPOSITORY = Path(__file__).resolve().parents[3]

# The agent loop reads its home as its modules load and sets parts of it up once
# per process, so where a sitting writes shows only when it is the first call of
# a fresh interpreter, whatever other tests ran before.
FIRST_SITTING = """
import asyncio, json, os, sys
from gpal.episodic_workflow.episode_support import sitting
supplies = json.loads(sys.argv[1])
sitting.supplied = supplies.__getitem__
result = asyncio.run(sitting.sitting(sys.argv[2], json.loads(sys.argv[3])))
print(json.dumps({"result": result, "home": os.environ.get("HERMES_HOME")}))
"""


def files_under(folder):
    return {path for path in folder.rglob("*") if path.is_file()}


def test_the_loop_writes_only_under_state_dir_and_the_working_folder(tmp_path, working_folder):
    user_home = tmp_path / "user-home"
    user_home.mkdir()
    # A caller that has not set HERMES_HOME: the loop's default home is then under
    # HOME, so a write that missed the state directory lands where this test looks.
    environment = {name: value for name, value in os.environ.items() if name != "HERMES_HOME"}
    environment["HOME"] = str(user_home)
    state_dir = tmp_path / "state"
    elsewhere_before = files_under(tmp_path)
    script = [
        ToolCall("write_file", {"path": "a.txt", "content": "a\n"}),
        ToolCall("terminal", {"command": "cat a.txt"}),
        Text("Wrote and read a.txt."),
    ]
    with FakeLLMServer(script) as server:
        supplies = {
            "model": {"base_url": server.base_url, "model": MODEL_ID, "api_mode": "chat_completions",
                      "reasoning_effort": None, "api_key": None},
            "terminal": {"backend": "local", "cwd": str(working_folder)},
            "state_dir": str(state_dir),
        }
        done = subprocess.run(
            [sys.executable, "-c", FIRST_SITTING, json.dumps(supplies), "Write a.txt.", json.dumps(["file", "terminal"])],
            cwd=REPOSITORY, env=environment, capture_output=True, text=True, timeout=300,
        )

    assert done.returncode == 0, done.stderr[-4000:]
    ended = json.loads(done.stdout.strip().splitlines()[-1])
    assert ended["result"]["failure"] is None
    assert (working_folder / "a.txt").read_text(encoding="utf-8-sig") == "a\n"
    assert list(user_home.rglob("*")) == []
    written_elsewhere = {
        path for path in files_under(tmp_path) - elsewhere_before
        if not path.is_relative_to(state_dir) and not path.is_relative_to(working_folder)
    }
    assert written_elsewhere == set()
    # The loop's process-wide home, and its own log of this conversation, are under the state directory.
    assert Path(ended["home"]).is_relative_to(state_dir)
    logs = [path.read_text(encoding="utf-8-sig") for path in state_dir.rglob("*.log")]
    assert any("Write a.txt." in log for log in logs)


# Long enough that the background job is still sleeping when the sitting ends.
LATE_AFTER_SECONDS = 3


@pytest.mark.parametrize("persist", [True, False], ids=["marked_to_persist", "background"])
@pytest.mark.parametrize(
    "ending",
    [Text("I started the job and wrote early.txt."), Error(status=400, message="scripted refusal")],
    ids=["account", "model_error"],
)
def test_a_process_the_sitting_started_has_ended_when_the_sitting_returns(
        supply, monkeypatch, working_folder, ending, persist):
    # The loop's own patience with a failing provider is not what is tested here.
    monkeypatch.setitem(sitting_module._HOME_CONFIG, "agent", {"api_max_retries": 1, "auto_recovery_cycles": 0})
    job = f"sleep {LATE_AFTER_SECONDS}; echo late > late.txt"
    script = [
        ToolCall("terminal", {"command": job, "background": True, "persist_on_release": persist}),
        ToolCall("write_file", {"path": "early.txt", "content": "early\n"}),
        ending,
    ]
    with FakeLLMServer(script) as server:
        supply(server.base_url)
        result = sit("Start the job and write early.txt.", ["file", "terminal"])

    # The same job, started only now, has had less time than the sitting's own when it ends.
    control = subprocess.run(["sh", "-c", job.replace("late.txt", "control.txt")],
                             cwd=working_folder, timeout=LATE_AFTER_SECONDS + 30)

    assert (result["failure"] is None) == isinstance(ending, Text)
    started = result["calls"][0]
    assert started["tool"] == "terminal" and started["result"].get("session_id")
    assert (working_folder / "early.txt").read_text(encoding="utf-8-sig") == "early\n"
    assert control.returncode == 0 and (working_folder / "control.txt").read_text(encoding="utf-8-sig") == "late\n"
    assert not (working_folder / "late.txt").exists()
