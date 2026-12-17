"""The ``openchia`` commands: one table read by help, completion and dispatch, and the human's edits kept as
versions so that no earlier text is ever lost."""

from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

import pytest

from episode_runtime.version_tree import read_tree
from openchia_cli.cli_commands_mixin import CLICommandsMixin, looks_like_command
from openchia_cli.commands import COMMAND_REGISTRY, COMMANDS, resolve_command
from openchia_cli.openchia_commands import HANDLERS
from openchia_cli.slash_exec import run_slash


def test_every_command_in_the_table_has_a_handler_and_every_handler_a_command():
    assert {command.handler for command in COMMAND_REGISTRY} == set(HANDLERS)
    for command in COMMAND_REGISTRY:
        for name in (command.name, *command.aliases):
            assert f"/{name}" in COMMANDS
            assert resolve_command(f"/{name.upper()}") is command


@pytest.mark.parametrize("name", ["/done", "/stop", "/approve", "/deny", "/goal", "/delegate"])
def test_no_command_ends_stops_or_approves_an_episode(name):
    assert resolve_command(name) is None


def test_a_path_typed_as_words_goes_to_an_episode_not_to_dispatch():
    assert not looks_like_command("/home/me/data holds the logs; find why jobs fail")
    assert looks_like_command("/open ./folder")
    sent, said = [], []
    shell = SimpleNamespace(_episode_turn=sent.append, _say=lambda style, text: said.append(text),
                            process_command=lambda line: said.append(("command", line)))
    CLICommandsMixin._handle_line(shell, "/home/me/data holds the logs")
    assert sent == ["/home/me/data holds the logs"]


def _folder(tmp_path: Path) -> Path:
    folder = tmp_path / "counts_lines"
    (folder / "messages").mkdir(parents=True)
    for part in ("goal.py", "task.py", "credit.py", "yield_estimator.py", "episode.py"):
        (folder / part).write_text(f"# {part}\n", encoding="utf-8")
    (folder / "messages" / "read_from_parent.py").write_text("# read\n", encoding="utf-8")
    return folder


def _shell(folder: Path):
    said: list[str] = []
    shell = SimpleNamespace(folder=folder, viewing=None, run_dir=None, said=said,
                            _say=lambda style, text: said.append(str(text)))
    return shell


def test_saved_edits_are_versions_by_the_human_and_going_back_loses_nothing(tmp_path):
    folder = _folder(tmp_path)
    shell = _shell(folder)
    assert run_slash(shell, '/save "first"')
    first = shell.viewing
    (folder / "task.py").write_text("# task.py\nasync def go(summary, tools, children): ...\n", encoding="utf-8")
    run_slash(shell, '/save "the task makes a go"')
    second = shell.viewing
    assert second != first

    shell.said.clear()
    run_slash(shell, f"/diff {first} {second}")
    assert "+async def go(summary, tools, children): ..." in shell.said

    # An edit not saved is kept as a version before an earlier one is checked out.
    (folder / "task.py").write_text("# an edit never saved\n", encoding="utf-8")
    run_slash(shell, f"/use {first}")
    assert (folder / "task.py").read_text(encoding="utf-8") == "# task.py\n"
    tree = read_tree(folder)
    assert all(node["by"] == "human" for node in tree)
    kept = [node for node in tree if node["changed"]["said"].startswith("kept before")]
    assert len(kept) == 1
    assert any(reach["from"] == kept[0]["number"] for node in tree if node["number"] == first for reach in node["reached"])


def test_a_command_that_cannot_be_carried_out_is_answered_in_words(tmp_path):
    shell = _shell(_folder(tmp_path))
    assert run_slash(shell, "/use 7")
    assert any("holds no version 7" in line for line in shell.said)
    assert run_slash(shell, "/nonesuch") is False
