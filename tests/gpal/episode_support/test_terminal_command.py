"""run_command: one command through the repository's terminal tool, in the run's working folder."""

import asyncio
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


def test_nothing_is_written_under_the_user_home(supply, monkeypatch, tmp_path):
    user_home = tmp_path / "user-home"
    user_home.mkdir()
    monkeypatch.setenv("HOME", str(user_home))
    # The runner always sets HERMES_HOME; without it a stray write would land
    # under HOME, which is what this test must be able to see.
    monkeypatch.delenv("HERMES_HOME", raising=False)

    ran = run("echo hello")

    assert ran["exit_code"] == 0
    assert list(user_home.rglob("*")) == []
    assert any(Path(supply["state_dir"]).rglob("config.yaml"))
