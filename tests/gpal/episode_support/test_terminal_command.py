"""run_command: one command through the repository's terminal tool, in the run's working folder."""

import asyncio
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from gpal.episodic_workflow.episode_support import sitting as sitting_module
from gpal.episodic_workflow.episode_support import terminal_command
from gpal.episodic_workflow.episode_support.terminal_command import run_command


@pytest.fixture
def working_folder(tmp_path):
    folder = tmp_path / "work"
    folder.mkdir()
    return folder


@pytest.fixture
def supply(monkeypatch, tmp_path, working_folder):
    supplies = {
        "terminal": {"backend": "local", "cwd": str(working_folder)},
        "state_dir": str(tmp_path / "state"),
    }
    for module in (sitting_module, terminal_command):
        monkeypatch.setattr(module, "supplied", supplies.__getitem__)
    return supplies


def run(command):
    return asyncio.run(run_command(command))


def test_the_exit_code_and_what_the_command_printed_come_back(supply, working_folder):
    (working_folder / "data.txt").write_text("forty-two\n")

    shown = run("cat data.txt")
    failed = run("echo broke; exit 4")

    assert shown["command"] == "cat data.txt"
    assert shown["exit_code"] == 0 and "forty-two" in shown["output"]
    assert failed["exit_code"] == 4 and "broke" in failed["output"]


def test_a_command_acts_in_the_working_folder(supply, working_folder):
    made = run("echo made > made.txt")

    assert made["exit_code"] == 0
    assert (working_folder / "made.txt").read_text() == "made\n"


REPOSITORY = Path(__file__).resolve().parents[3]

# The agent loop reads its home as its modules load and sets parts of it up once
# per process, so where a command writes shows only when it is the first call of
# a fresh interpreter, whatever other tests ran before.
FIRST_COMMAND = """
import asyncio, json, os, sys
from gpal.episodic_workflow.episode_support import terminal_command
terminal_command.supplied = json.loads(sys.argv[1]).__getitem__
ran = asyncio.run(terminal_command.run_command(sys.argv[2]))
print(json.dumps({"ran": ran, "home": os.environ.get("HERMES_HOME")}))
"""


def files_under(folder):
    return {path for path in folder.rglob("*") if path.is_file()}


def test_nothing_is_written_under_the_user_home(tmp_path, working_folder):
    user_home = tmp_path / "user-home"
    user_home.mkdir()
    # A caller that has not set HERMES_HOME: the loop's default home is then under
    # HOME, so a stray write lands where this test looks.
    environment = {name: value for name, value in os.environ.items() if name != "HERMES_HOME"}
    environment["HOME"] = str(user_home)
    state_dir = tmp_path / "state"
    supplies = {"terminal": {"backend": "local", "cwd": str(working_folder)}, "state_dir": str(state_dir)}

    done = subprocess.run(
        [sys.executable, "-c", FIRST_COMMAND, json.dumps(supplies), "echo hello > hello.txt; cat hello.txt"],
        cwd=REPOSITORY, env=environment, capture_output=True, text=True, timeout=300,
    )

    assert done.returncode == 0, done.stderr[-4000:]
    ended = json.loads(done.stdout.strip().splitlines()[-1])
    assert ended["ran"]["exit_code"] == 0 and "hello" in ended["ran"]["output"]
    assert list(user_home.rglob("*")) == []
    written_elsewhere = {
        path for path in files_under(tmp_path)
        if not path.is_relative_to(state_dir) and not path.is_relative_to(working_folder)
    }
    assert written_elsewhere == set()
    # The loop's process-wide home and the command's own home are under the state directory.
    assert Path(ended["home"]).is_relative_to(state_dir)
    assert any(state_dir.rglob("config.yaml"))
