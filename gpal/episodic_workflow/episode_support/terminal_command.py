"""One exact command, run through the repository's own terminal tool in the run's working folder, with no model.

For an Episode that must carry out one step itself, and for measuring. It
reads the same supplies as a sitting (``gpal.episodic_workflow.episode_support.sitting``): the
command acts in ``supplied("terminal")``, the run's terminal setting, in a
sandbox of its own, and the terminal tool keeps its files under
``supplied("state_dir")``. As in a sitting, nothing of the agent loop is loaded
before the call, which first sets ``HERMES_HOME``, when it is unset, to a folder
under the state directory, so the command writes nothing in the user's home.
A process the command detaches by itself (``screen -dm``, a program that forks
away) is not ended when the command returns.

What this returns is a command of the run: a number counts as printed only
where a command like this one (or one inside a sitting) printed it. The
printed-number functions in ``printed_numbers`` recognise the call by where
this function comes from, so an Episode binds this function itself in its
``TOOLS`` and does not write its own.
"""

from __future__ import annotations

import asyncio
from pathlib import Path

from gpal.episodic_workflow.episode_support.sitting import acting_in, command_record
from method_loop.episode_folder_run import supplied


async def run_command(command: str) -> dict:
    """``{"command", "exit_code", "output"}``: the command, its exit code and what it printed."""
    terminal = dict(supplied("terminal"))
    state_dir = Path(supplied("state_dir"))
    return await asyncio.to_thread(_run, command, terminal, state_dir)


def _run(command: str, terminal: dict, state_dir: Path) -> dict:
    with acting_in(state_dir, terminal) as task_id:
        from tools.terminal_tool import terminal_tool

        return command_record(command, terminal_tool(command=command, task_id=task_id))
