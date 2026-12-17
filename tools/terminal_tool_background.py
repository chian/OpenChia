"""Background-process launch path: ``terminal(background=true)`` spawns a tracked
process via the process registry (Popen locally, ``env.execute`` in a sandbox) and
returns the JSON result. Lazy ``tools.terminal_tool`` imports keep the origin's
monkeypatch points authoritative.

A completion can never come back later on its own: an Episode's go is one step, and
nothing arrives between goes but what the Episode itself reads. So notify_on_complete,
watch_patterns and heartbeats are dropped with a note, and the Episode learns how its
process went by polling or waiting on it in a later go.
"""

import json
import logging
from typing import Any, List, Optional

logger = logging.getLogger("tools.terminal_tool")

# A background process runs silently: nothing reports its exit. For bounded tasks the
# Episode almost always wanted the outcome, so say how to get it (cheap false positive).
_SILENT_BACKGROUND_HINT = (
    'This process runs in the background and nothing will report when it exits. If it is a '
    'bounded task (test suite, build, poller, anything with a defined end), learn its outcome '
    "with process(action='poll') or process(action='wait'). Long-lived servers, watchers and "
    'daemons can be left running.'
)

_ASYNC_UNSUPPORTED_NOTE = (
    'notify_on_complete / watch_patterns / heartbeats are not available: nothing comes back on '
    'its own after this step. The process is running in the background; retrieve its result '
    "with process(action='poll') or process(action='wait')."
)


def _spawn(process_registry, *, env, env_type, command, cwd, effective_task_id, task_id,
           session_key, effective_pty, persist_on_release: bool = False):
    common = dict(command=command, cwd=cwd, task_id=effective_task_id,
                  owner_task_id=task_id or effective_task_id, session_key=session_key,
                  persist_on_release=persist_on_release)
    if env_type == "local":
        return process_registry.spawn_local(
            env_vars=env.env if hasattr(env, 'env') else None, use_pty=effective_pty, **common)
    return process_registry.spawn_via_env(env=env, **common)


def spawn_background_process(
    *, command: str, env: Any, env_type: str, effective_task_id: str, task_id: Optional[str],
    session_key: str, workdir: Optional[str], cwd: str, effective_pty: bool,
    notify_on_complete: bool, watch_patterns: Optional[List[str]], approval_note: Optional[str],
    completion_output_chars: int = 0,
    pty_disabled_reason: Optional[str],
    heartbeat_seconds: int = 0,
    persist_on_release: bool = False,
    mounted_host: Optional[str] = None,
) -> str:
    """Spawn *command* as a tracked background process and return the JSON result.

    Never inline-polls ``is_interrupted()``: the spawn detaches and returns
    exit_code 0 immediately, so the stale-interrupt kill cannot occur here.
    """
    from tools.process_registry import process_registry
    from tools.terminal_tool import _redact_terminal_error_text, _resolve_command_cwd

    effective_cwd = _resolve_command_cwd(
        workdir=workdir, default_cwd=cwd, session_key=session_key, env_type=env_type,
        mounted_host=mounted_host if mounted_host is not None else getattr(env, "host_cwd", None),
        env=env,
    )
    try:
        proc_session = _spawn(
            process_registry, env=env, env_type=env_type, command=command, cwd=effective_cwd,
            effective_task_id=effective_task_id, task_id=task_id, session_key=session_key,
            effective_pty=effective_pty, persist_on_release=persist_on_release,
        )
        result_data = {"output": "Background process started", "session_id": proc_session.id,
                       "pid": proc_session.pid, "exit_code": 0, "error": None}
        if persist_on_release:
            result_data["persist_on_release"] = True
        if approval_note:
            result_data["approval"] = approval_note
        if pty_disabled_reason:
            result_data["pty_note"] = pty_disabled_reason
        if not notify_on_complete and not watch_patterns:
            result_data["hint"] = _SILENT_BACKGROUND_HINT

        if notify_on_complete or watch_patterns or heartbeat_seconds:
            result_data["notify_on_complete"] = False
            result_data["notify_unsupported"] = _ASYNC_UNSUPPORTED_NOTE
        return json.dumps(result_data, ensure_ascii=False)
    except Exception as e:
        return json.dumps({
            "output": "", "exit_code": -1,
            "error": _redact_terminal_error_text(f"Failed to start background process: {e}"),
        }, ensure_ascii=False)


_YIELDED_NOTE = (
    "This command was asked to yield while it was running, so it was moved to the background "
    "WITHOUT being killed and is still running. Nothing will report when it exits; use "
    "process(action='poll'|'wait'|'log', session_id=...) to check on it."
)


def yield_to_background_handler(
    *, command: str, env_type: str, cwd: Optional[str], effective_task_id: str,
    task_id: Optional[str], session_key: str,
):
    """Build the ``yield_handler`` a foreground ``env.execute`` calls when the tool thread is
    asked to yield. Local backend only: the live Popen is adopted by the process registry as
    a background session and the partial output is returned right away. Other backends
    return None (no adoptable host process) and the foreground wait continues."""
    if env_type != "local":
        return None

    def _handler(proc, output_so_far: str) -> dict:
        from tools.process_registry import process_registry
        session = process_registry.adopt_local(
            proc, command=command, cwd=cwd, task_id=effective_task_id,
            owner_task_id=task_id or effective_task_id, session_key=session_key,
            output_so_far=output_so_far)
        session.notify_on_complete = False
        logger.info("foreground command yielded to background as %s (pid %s)", session.id, session.pid)
        return {
            "output": output_so_far, "returncode": None, "yielded_session_id": session.id, "pid": session.pid,
        }
    return _handler
