"""One sitting of work: the repository's own agent loop with the tool sets its Episode's task names.

In a sitting the model looks, writes, runs, reads what came out and fixes, then
gives its account. It runs ``run_agent.AIAgent`` with native tool calling and
only the named tool sets; nothing of it is kept between sittings.

What a sitting needs from outside the Episode is supplied to the run:
``supplied("model")`` is the model connection (``base_url``, ``model``,
``api_mode``, ``reasoning_effort``, ``api_key`` or None), ``supplied("terminal")``
is the run's terminal setting, and ``supplied("state_dir")`` is where the agent
loop keeps its own files.

The agent loop keeps process-wide files under ``HERMES_HOME`` and reads it as its
modules load; unset, that is the user's home directory. So nothing of the agent
loop is loaded before the call, and the call first sets ``HERMES_HOME``, when it
is unset, to ``process_home`` under the state directory, the folder GPAL's entry
gives it; whoever calls a sitting, it writes nothing outside the state directory
and the working folder.

The terminal setting is a ``terminal:`` section of the repository's ``config.yaml``
(``backend``, ``cwd``, ``docker_image``, ``ssh_host``, ...); its ``cwd`` is the run's
working folder, where the file and terminal tools act. Each sitting gets its own
Hermes home under the state directory whose ``config.yaml`` holds that setting,
and the terminal tool's per-profile scope is built from it, so the backend and
directory are the run's whatever the process environment says. The sitting's
own task id is registered as an isolated sandbox, so sittings never share a
shell or container. When the sitting ends, by its account or by an error, every
process started through the terminal tool's own background option has ended,
including one marked to persist. A process that a command detaches by itself
(``screen -dm``, ``tmux``, a program that forks away into a new session) is not
known to the terminal tool and is not ended; the model is told not to start one,
because nothing of a sitting's should outlive it.
"""

from __future__ import annotations

import asyncio
import json
import os
import uuid
from contextlib import contextmanager, suppress
from pathlib import Path
from typing import Any, Iterator

from method_loop.episode_folder_run import supplied

WORKING_HABITS = (
    "You are doing one sitting of work on a task, with no person watching; "
    "nobody will answer a question, so decide and act.\n"
    "Look before you change something: read a file before you edit it, and list a "
    "directory before you assume what is in it.\n"
    "Build on the files already there; change a file by editing the part that has "
    "to change, not by writing it all again.\n"
    "Run what you wrote and read what it printed before you say it works.\n"
    "When a command fails, read the error and act on what it says.\n"
    "A program you start with the terminal's background option is stopped when you "
    "finish, so wait for it: it is ended when you give your account, before it has "
    "written what it would have written.\n"
    "Do not detach a process yourself (screen, tmux, a program that forks away): "
    "nothing of a sitting's should outlive it, and such a process is not ended for you.\n"
    "End with an account of what you did and what you found. Say what was shown, "
    "by what you ran and what it printed, and keep apart what you did not check."
)

# The sitting's own home. Approvals are off: no person can answer one. A
# repeated failing call is warned about but never stops the sitting. The model
# sees exactly its tool sets' tools, not a search bridge in front of some of
# them. Language servers are off: they would be fetched and installed outside
# the state directory on the first write.
_HOME_CONFIG = {
    "approvals": {"mode": "off"},
    "tool_loop_guardrails": {"hard_stop_enabled": False, "non_interactive_hard_stop_enabled": False},
    "tools": {"tool_search": {"enabled": "off"}},
    "lsp": {"enabled": False},
}

# Under the state directory: the agent loop's process-wide home when the caller has not set one.
PROCESS_HOME = "process_home"


async def sitting(text: str, toolsets) -> dict:
    """One sitting with the named tool sets, in the run's working folder.

    Returns ``{"account", "calls", "commands", "failure"}``: the model's final
    message; every tool call in order with its arguments and result; the
    terminal calls among them with the command, its exit code and what it
    printed; and None, or in plain words why the sitting did not finish.
    """
    toolsets = list(toolsets)
    terminal = dict(supplied("terminal"))
    model = dict(supplied("model"))
    state_dir = Path(supplied("state_dir"))
    return await asyncio.to_thread(_sit, text, toolsets, terminal, model, state_dir)


@contextmanager
def acting_in(state_dir: Path, terminal: dict) -> Iterator[str]:
    """A fresh Hermes home under ``state_dir`` holding the terminal setting, bound for this thread; yields the task id.

    The task id is registered as an isolated sandbox, which is torn down on exit,
    however the sitting ends; every process the terminal tool started under it
    ends then too.
    """
    # The fresh home binds this thread only; the agent loop's own threads, such as
    # the terminal tool's cleanup, read the process's home, and its modules read it
    # as they load. So the process's home is set first, before any of them is loaded.
    if not os.environ.get("HERMES_HOME", "").strip():
        process_home = state_dir / PROCESS_HOME
        process_home.mkdir(parents=True, exist_ok=True)
        os.environ["HERMES_HOME"] = str(process_home)

    from hermes_constants import reset_hermes_home_override, set_hermes_home_override
    from tools.terminal_scope import install_profile_terminal_scope, reset_terminal_scope, terminal_env
    from utils import atomic_yaml_write

    ident = uuid.uuid4().hex
    home = state_dir / "sittings" / ident
    home.mkdir(parents=True)
    atomic_yaml_write(home / "config.yaml", dict(_HOME_CONFIG, terminal=terminal))
    home_token = set_hermes_home_override(home)
    scope_token = install_profile_terminal_scope(home)
    try:
        from tools.terminal_tool import _resolve_container_task_id, clear_task_env_overrides, register_task_env_overrides
        from tools.terminal_tool_lifecycle import cleanup_vm

        task_id = f"sitting-{ident}"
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

    Nothing a sitting started through the terminal tool outlives it, so nothing
    of that writes into the working folder after the sitting's account.
    """
    import psutil
    from gateway.status import get_process_start_time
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
    process_registry.kill_all(task_id, source="sitting_end")


def _sit(text: str, toolsets: list[str], terminal: dict, model: dict, state_dir: Path) -> dict:
    with acting_in(state_dir, terminal) as task_id:
        from hermes_constants import parse_reasoning_effort
        from run_agent import AIAgent

        agent = None
        try:
            agent = AIAgent(
                base_url=model["base_url"],
                # The explicit client path needs a key; a key-less endpoint ignores it.
                api_key=model.get("api_key") or "none",
                provider="custom",
                api_mode=model.get("api_mode"),
                model=model["model"],
                reasoning_config=parse_reasoning_effort(model.get("reasoning_effort")),
                enabled_toolsets=toolsets,
                quiet_mode=True,
                ephemeral_system_prompt=WORKING_HABITS,
                platform="batch",
                skip_context_files=True,
                load_soul_identity=False,
                skip_memory=True,
                skip_background_review=True,
                clarify_callback=None,
            )
            result = agent.run_conversation(text, task_id=task_id)
        except Exception as error:
            return {"account": "", "calls": [], "commands": [], "failure": _plain_failure(error)}
        finally:
            # Before the agent closes: its own close ends the processes not marked to
            # persist the registry's way, which lets a command line go on to its next step.
            _end_started(task_id)
            if agent is not None:
                agent.close()

    calls = calls_in(result.get("messages") or [])
    return {
        "account": _account(result),
        "calls": calls,
        "commands": commands_in(calls),
        "failure": _result_failure(result),
    }


def calls_in(messages: list) -> list[dict]:
    """Every tool call in the conversation, in order, paired with its result by call id."""
    from agent.message_content import flatten_message_text

    calls: list[dict] = []
    by_id: dict[str, dict] = {}
    for message in messages:
        if not isinstance(message, dict):
            continue
        if message.get("role") == "assistant":
            for tool_call in message.get("tool_calls") or []:
                function = tool_call.get("function") or {}
                call = {"tool": function.get("name", ""), "arguments": _value(function.get("arguments")), "result": None}
                calls.append(call)
                if tool_call.get("id"):
                    by_id[tool_call["id"]] = call
        elif message.get("role") == "tool" and message.get("tool_call_id") in by_id:
            by_id[message["tool_call_id"]]["result"] = _value(flatten_message_text(message.get("content")))
    return calls


def commands_in(calls: list[dict]) -> list[dict]:
    """The terminal calls, with the command, its exit code and what it printed."""
    # A call the loop refused before the terminal tool saw it (no such tool) ran nothing.
    return [
        command_record(str((call["arguments"] if isinstance(call["arguments"], dict) else {}).get("command", "")),
                       call["result"])
        for call in calls if call["tool"] == "terminal" and _leading_object(call["result"])
    ]


def command_record(command: str, result: Any) -> dict:
    """``{"command", "exit_code", "output"}`` from what the terminal tool answered."""
    printed = _leading_object(result)
    if not printed:
        return {"command": command, "exit_code": None, "output": result if isinstance(result, str) else ""}
    output = printed.get("output") or ""
    if printed.get("error"):
        output = f"{output}\n{printed['error']}" if output else str(printed["error"])
    exit_code = printed.get("exit_code")
    return {"command": command, "exit_code": exit_code if isinstance(exit_code, int) else None, "output": output}


def _value(text: Any) -> Any:
    """``text`` as the JSON value it holds, or the text itself."""
    if not isinstance(text, str):
        return text
    try:
        return json.loads(text)
    except ValueError:
        return text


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


def _account(result: dict) -> str:
    text = result.get("final_response") or ""
    return text if isinstance(text, str) else str(text)


def _result_failure(result: dict) -> str | None:
    if result.get("interrupted"):
        return "the sitting was interrupted before the model gave its account"
    if result.get("failed") or result.get("error"):
        reason = f" ({result['failure_reason']})" if result.get("failure_reason") else ""
        return f"the model call failed{reason}: {result.get('error') or 'no reason was given'}"
    if not result.get("completed"):
        return "the sitting ended before the model gave its account"
    if _account(result).strip() in ("", "(empty)"):
        return "the model ended the sitting without an account"
    return None


def _plain_failure(error: Exception) -> str:
    return f"the sitting could not run: {type(error).__name__}: {error}"
