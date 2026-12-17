"""One exact command, run in the run's working folder, with no model.

For an Episode that must carry out one step itself, and for measuring. This is
the one tool of the Hermes code this repository grew from that GPAL uses: its
terminal tool, wrapped here so that an Episode calls it as a library function of
GPAL's own. No agent runs: the command is given to the tool as it is and what
the tool answers is returned. The command acts in ``supplied("terminal")``, the
run's terminal setting, in a sandbox of its own, and the tool keeps its files
under ``supplied("state_dir")``. Nothing of that tool is loaded before the call,
which first sets ``HERMES_HOME``, when it is unset, to a folder under the state
directory, so the command writes nothing in the user's home. A process the
command detaches by itself (``screen -dm``, a program that forks away) is not
ended when the command returns.

What this returns is a command of the run: a number counts as printed only
where a command like this one printed it. The printed-number functions in
``printed_numbers`` recognise the call by where this function comes from, so an
Episode binds this function itself in its ``TOOLS`` and does not write its own.
"""

from __future__ import annotations

import asyncio
import json
import os
import uuid
from contextlib import contextmanager, suppress
from pathlib import Path
from typing import Any, Iterator

from episode_runtime.episode_folder_run import supplied

# The terminal tool's own home for one command. Approvals are off: no person can
# answer one. Language servers are off: they would be fetched and installed
# outside the state directory on the first write.
_HOME_CONFIG = {
    "approvals": {"mode": "off"},
    "tool_loop_guardrails": {"hard_stop_enabled": False, "non_interactive_hard_stop_enabled": False},
    "tools": {"tool_search": {"enabled": "off"}},
    "lsp": {"enabled": False},
}

# Under the state directory: the terminal tool's process-wide home when the caller has not set one.
PROCESS_HOME = "process_home"


async def run_command(command: str) -> dict:
    """``{"command", "exit_code", "output"}``: ``command`` run once in the run's working folder, its exit code (124
    past the terminal's time limit, None when the terminal gave none) and what it printed, output and errors
    together, whole; a failing command raises nothing. For example
    ``await tools["run_command"]("python3 count.py")`` gives
    ``{"command": "python3 count.py", "exit_code": 0, "output": "rows above 2.0: 7"}``."""
    terminal = dict(supplied("terminal"))
    state_dir = Path(supplied("state_dir"))
    return await asyncio.to_thread(_run, command, terminal, state_dir)


def _run(command: str, terminal: dict, state_dir: Path) -> dict:
    with acting_in(state_dir, terminal) as task_id:
        from tools.terminal_tool import terminal_tool

        return command_record(command, terminal_tool(command=command, task_id=task_id))


@contextmanager
def acting_in(state_dir: Path, terminal: dict) -> Iterator[str]:
    """A fresh home for the terminal tool under ``state_dir``, holding the terminal setting and bound for this thread;
    yields the task id the one command runs under.

    The task id is registered as an isolated sandbox, which is torn down on exit,
    however the command ends; every process the terminal tool started under it
    ends then too.
    """
    # The fresh home binds this thread only; the terminal tool's own threads, such as
    # its cleanup, read the process's home, and its modules read it as they load.
    # So the process's home is set first, before any of them is loaded.
    if not os.environ.get("HERMES_HOME", "").strip():
        process_home = state_dir / PROCESS_HOME
        process_home.mkdir(parents=True, exist_ok=True)
        os.environ["HERMES_HOME"] = str(process_home)

    from hermes_constants import reset_hermes_home_override, set_hermes_home_override
    from tools.terminal_scope import install_profile_terminal_scope, reset_terminal_scope, terminal_env
    from utils import atomic_yaml_write

    ident = uuid.uuid4().hex
    home = state_dir / "terminal" / ident
    home.mkdir(parents=True)
    atomic_yaml_write(home / "config.yaml", dict(_HOME_CONFIG, terminal=terminal))
    home_token = set_hermes_home_override(home)
    scope_token = install_profile_terminal_scope(home)
    try:
        from tools.terminal_tool import _resolve_container_task_id, clear_task_env_overrides, register_task_env_overrides
        from tools.terminal_tool_lifecycle import cleanup_vm

        task_id = f"command-{ident}"
        # An env_type override keys the sandbox by this task id alone.
        register_task_env_overrides(task_id, {"env_type": terminal_env("TERMINAL_ENV", "local")})
        try:
            yield task_id
        finally:
            # Before the sandbox goes, which a process in a container is ended through.
            _end_started(task_id)
            # The sandbox is cached under the key the override gives the task id.
            cleanup_vm(_resolve_container_task_id(task_id), force_remove=True)
            clear_task_env_overrides(task_id)
    finally:
        reset_terminal_scope(scope_token)
        reset_hermes_home_override(home_token)


def _end_started(task_id: str) -> None:
    """End every process the terminal tool started under ``task_id``, in the background or marked to persist.

    Nothing a command started through the terminal tool outlives it, so nothing
    of that writes into the working folder after the command has returned.
    """
    import psutil
    from hermes_platform.host.processes import get_process_start_time
    from tools.process_registry import process_registry

    # The registry's tree kill asks the outer shell to stop and waits before it
    # ends what runs under it. The terminal's shell is interactive and ignores the
    # request, so when the step under it is ended it goes on to the next step of
    # the command line: "sleep 3; echo late > late.txt" still writes late.txt.
    # A process tree on this host is ended whole and at once first, so no step
    # is left to go on to.
    for session in process_registry.running_owned_by(task_id):
        if session.pid_scope != "host" or not session.pid:
            continue
        # A number the kernel has given to another process since is not this one.
        if session.host_start_time is not None and get_process_start_time(session.pid) != session.host_start_time:
            continue
        with suppress(psutil.Error):
            root = psutil.Process(session.pid)
            tree = [root, *root.children(recursive=True)]
            for process in tree:
                with suppress(psutil.Error):
                    process.kill()
    # The registry then records each as ended, and ends one in a container through
    # its sandbox. Its own agent-lifecycle sweeps pass over a process marked to
    # persist; this source is not one of them, so it reaches those too.
    process_registry.kill_all(task_id, source="command_end")


def command_record(command: str, result: Any) -> dict:
    """``{"command", "exit_code", "output"}`` from what the terminal tool answered, the output whole.

    The terminal tool keeps only the head and tail of a long output in its answer and saves the whole of it, with
    its secrets masked, to a file it names (``full_output_path``): the output is read back from that file, so nothing
    of it is lost. When that file cannot be read, the output is the head and tail, with the tool's own note and why
    the file could not be read, so the Episode is told its middle is missing."""
    printed = _leading_object(result)
    if not printed:
        return {"command": command, "exit_code": None, "output": result if isinstance(result, str) else ""}
    output = printed.get("output") or ""
    if printed.get("full_output_path"):
        try:
            output = Path(printed["full_output_path"]).read_text(encoding="utf-8", errors="replace").strip()
        except OSError as exc:
            output = f"{output}\n[{printed.get('truncation_note') or 'the middle of the output was left out'}; the whole output could not be read back: {exc}]"
    if printed.get("error"):
        output = f"{output}\n{printed['error']}" if output else str(printed["error"])
    exit_code = printed.get("exit_code")
    return {"command": command, "exit_code": exit_code if isinstance(exit_code, int) else None, "output": output}


def _leading_object(result: Any) -> dict:
    """The JSON object a terminal result starts with; notes the loop appends after it are dropped."""
    if isinstance(result, dict):
        return result
    if isinstance(result, str):
        try:
            value, _end = json.JSONDecoder().raw_decode(result.lstrip())
        except ValueError:
            return {}
        return value if isinstance(value, dict) else {}
    return {}
