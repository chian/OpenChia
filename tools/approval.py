"""Dangerous-command approval: the check a command an Episode runs passes before it runs.

The check runs in the run's own process. Floors come first and nothing lifts
them (``approval_floors``: hardline commands, the user's ``approvals.deny`` rules,
deleting the interpreter this runtime boots from, ``sudo -S`` password piping).
Then ``approvals.mode: off`` and the allowlist let a command through. A command a
sandboxed backend runs is not checked further.

What is left is a question for the human, and a human can answer only when the
interface follows the run (``approval_bridge``). Then the request goes to the
interface's modal and the command waits for the answer; with no human (a
benchmark run) the command runs as the configured mode lets it, as it always has.
Whatever the answer, the command gets it back as its result in plain words, and
it is recorded like any other result: the Episode's credit, not the prompt,
decides what it does next.

The interface's side lives here too: ``publish_interface_settings`` hands a run
the human's settings, and ``remember_always`` keeps an "always" answer in the
config's ``command_allowlist``. The interface's answering loop is
``approval_prompt.answer_pending``.
"""

import logging
from pathlib import Path

from tools import approval_bridge, approval_context
from tools.approval_context import format_approval_window, get_current_session_key, human_can_answer
from tools.approval_detection import (
    _approval_key_aliases, _check_sudo_stdin_guard, detect_dangerous_command, detect_hardline_command,
)
from tools.approval_floors import (
    _command_matches_permanent_allowlist, _hardline_block_result, _match_user_deny_rule, _sudo_stdin_block_result,
    _user_deny_block_result,
)
from tools.approval_human_wait import human_wait_window
from tools.interrupt import is_interrupted

logger = logging.getLogger(__name__)


# --- The allowlist that applies -------------------------------------------------------------------------------------

def _read_permanent_allowlist() -> set:
    """``command_allowlist`` of the config this process reads, as a set (empty on malformed input)."""
    from openchia_cli.config import load_config_readonly
    raw = load_config_readonly().get("command_allowlist")
    if raw is None:
        return set()
    if not isinstance(raw, list) or any(not isinstance(item, str) for item in raw):
        logger.warning("Ignoring malformed command_allowlist; configure a list of strings.")
        return set()
    return set(raw)


def allowlist() -> set[str]:
    """Patterns and keys that pass without asking: when the interface follows the run, its
    allowlist and what the human granted for this run; else the config's ``command_allowlist``."""
    folder = approval_bridge.bridge_dir()
    if folder is None:
        try:
            return _read_permanent_allowlist()
        except Exception as e:
            logger.warning("Failed to load the command allowlist: %s", e)
            return set()
    listed = approval_bridge.read_settings(folder).get("command_allowlist") or []
    return {item for item in listed if isinstance(item, str)} | approval_bridge.granted(folder)


def is_approved(pattern_key: str) -> bool:
    """Granted for this run or permanently. Accepts the canonical key and the legacy
    regex-derived key, so allowlist entries survive key migrations."""
    approved = allowlist()
    return any(alias in approved for alias in _approval_key_aliases(pattern_key))


# --- The interface's side -------------------------------------------------------------------------------------------

def publish_interface_settings(folder: Path) -> None:
    """Hand the run whose approval folder is ``folder`` the human's ``approvals`` block and allowlist.
    The interface calls it when it starts or follows a run and after the human changes a setting."""
    approval_bridge.write_settings(folder, approvals=approval_context._get_approval_config(),
                                   command_allowlist=_read_permanent_allowlist())


def remember_always(keys: list[str]) -> None:
    """Add ``keys`` to the config's ``command_allowlist``, keeping what is on disk now; an entry
    is withdrawn by editing ``command_allowlist`` in config.yaml."""
    from openchia_cli.config import load_config, save_config
    config = load_config()
    on_disk = set(config.get("command_allowlist", []) or [])
    config["command_allowlist"] = sorted(on_disk | set(keys))
    save_config(config)


# --- Results the command gets back ----------------------------------------------------------------------------------

def _approved() -> dict:
    return {"approved": True, "message": None}


def _not_run(message: str, *, pattern_key: str, description: str, outcome: str) -> dict:
    return {"approved": False, "message": message, "pattern_key": pattern_key, "description": description,
            "outcome": outcome}


def _from_answer(answer: dict, *, noun: str, description: str, pattern_key: str) -> dict:
    """The human's answer (or the lack of one) as the result of the check."""
    choice = answer.get("choice")
    if choice in ("once", "session", "always"):
        if answer.get("by") == "smart":
            return {"approved": True, "message": None, "smart_approved": True, "description": description}
        return {"approved": True, "message": None, "user_approved": True, "description": description}
    unanswered = answer.get("unanswered")
    if unanswered == "timeout":
        window = format_approval_window(approval_context._get_approval_timeout())
        return _not_run(f"Not run: nobody answered the request to approve this {noun} ({description}) "
                        f"within {window}.", pattern_key=pattern_key, description=description, outcome="timeout")
    if unanswered:
        return _not_run(f"Not run: the request to approve this {noun} ({description}) was withdrawn before "
                        f"anyone answered ({unanswered}).", pattern_key=pattern_key, description=description,
                        outcome="withdrawn")
    reason = answer.get("reason")
    said = f' They said: "{reason}".' if reason else ""
    return _not_run(f"Not run: the human refused this {noun} ({description}).{said}",
                    pattern_key=pattern_key, description=description, outcome="denied")


def _ask_human(*, target: str, description: str, pattern_key: str, pattern_keys: list[str], noun: str,
               allow_permanent: bool) -> dict:
    """Send the request to the interface and wait for its answer, as time parked on a human."""
    from agent.redact import redact_sensitive_text

    folder = approval_bridge.bridge_dir()
    request = {
        # Redacted: the request is for the human to read; the command that runs is the raw one.
        "command": redact_sensitive_text(target), "description": redact_sensitive_text(description),
        "pattern_key": pattern_key, "pattern_keys": list(pattern_keys), "noun": noun,
        "allow_session": True, "allow_permanent": allow_permanent,
    }
    with human_wait_window(get_current_session_key()):
        answer = approval_bridge.ask(folder, request, timeout=approval_context._get_approval_timeout(),
                                     interrupted=is_interrupted)
    return _from_answer(answer, noun=noun, description=description, pattern_key=pattern_key)


# --- Floors and the container pass ---------------------------------------------------------------------------------

def _should_skip_container_guards(env_type: str, has_host_access: bool = False) -> bool:
    """True when the backend is isolated enough to skip dangerous-command prompts. Docker is the
    exception once host paths are bind-mounted: ``rm -rf /workspace`` then reaches host files."""
    if env_type == "docker":
        return not has_host_access
    if env_type in ("singularity", "modal", "daytona", "vercel_sandbox"):
        return True
    # Plugin backends declare the same classification through the provider ABI; an unknown
    # or raising backend keeps the guards on.
    try:
        from agent.terminal_env_registry import provider_flag
        return bool(provider_flag(env_type, "skip_container_guards", False))
    except Exception:
        return False


def _user_deny_block(command: str) -> dict | None:
    """The user's ``approvals.deny`` rules say what may not be run at all, not what it can reach,
    so they hold inside an isolated container too."""
    deny_pattern = _match_user_deny_rule(command)
    if deny_pattern is None:
        return None
    logger.warning("User deny rule %r blocked command: %s", deny_pattern, command[:200])
    return _user_deny_block_result(deny_pattern)


def _floor_block(command: str, *, sudo_guard: bool = False) -> dict | None:
    """Blocks no setting lifts: hardline commands, deleting the interpreter or venv this runtime
    boots from (the next start would fail before anything could run), ``sudo -S`` password piping
    with no SUDO_PASSWORD (full guard only), and the user's own ``approvals.deny`` rules."""
    from agent.runtime_self_protection import command_deletes_runtime

    is_hardline, hardline_desc = detect_hardline_command(command)
    if is_hardline:
        logger.warning("Hardline block: %s (command: %s)", hardline_desc, command[:200])
        return _hardline_block_result(hardline_desc, command)
    runtime_target = command_deletes_runtime(command)
    if runtime_target:
        logger.warning("Runtime self-delete block: %s (command: %s)", runtime_target, command[:200])
        return _hardline_block_result(f"recursive/any delete of {runtime_target}", command)
    if sudo_guard:
        is_sudo_guess, sudo_guess_desc = _check_sudo_stdin_guard(command)
        if is_sudo_guess:
            logger.warning("Sudo stdin guard block: %s (command: %s)", sudo_guess_desc, command[:200])
            return _sudo_stdin_block_result(sudo_guess_desc)
    return _user_deny_block(command)


# --- Tirith ---------------------------------------------------------------------------------------------------------

def _format_tirith_description(tirith_result: dict) -> str:
    """Human-readable severity/title/description summary of tirith findings."""
    parts = []
    for f in tirith_result.get("findings") or []:
        severity, title, desc = f.get("severity", ""), f.get("title", ""), f.get("description", "")
        if title:
            text = f"{title}: {desc}" if desc else title
            parts.append(f"[{severity}] {text}" if severity else text)
    if not parts:
        summary = tirith_result.get("summary") or "security issue detected"
        return f"Security scan: {summary}"
    return "Security scan — " + "; ".join(parts)


def _tirith_scan(command: str) -> dict:
    """Tirith's result; an un-importable scanner allows (default) or, under fail-closed,
    becomes a HIGH warning that goes to the human like any other."""
    try:
        from tools.tirith_security import check_command_security
        return check_command_security(command)
    except ImportError:
        if approval_context._tirith_fail_open():
            return {"action": "allow", "findings": [], "summary": ""}
        return {"action": "warn", "summary": "Tirith unavailable (fail-closed)", "findings": [{
            "rule_id": "tirith-import-error", "severity": "HIGH",
            "title": "Tirith security module unavailable",
            "description": ("The Tirith security scanner could not be imported. "
                            "Because security.tirith_fail_open is false, this "
                            "command cannot be silently allowed. Approve only if "
                            "you have verified the command is safe."),
        }]}


# --- The checks -----------------------------------------------------------------------------------------------------

def check_all_command_guards(command: str, env_type: str, approval_callback=None,
                             has_host_access: bool = False) -> dict:
    """The check before the terminal tool runs ``command``: ``{"approved", "message", ...}``.

    Tirith and dangerous-pattern findings go to the human as one request.
    ``approval_callback`` is the terminal tool's per-thread prompt; a run's process
    has none (the human answers in the interface's process), so it is not used.
    ``has_host_access``: a Docker sandbox with bind-mounted host paths is checked.
    """
    if _should_skip_container_guards(env_type, has_host_access=has_host_access):
        return _user_deny_block(command) or _approved()
    blocked = _floor_block(command, sudo_guard=True)
    if blocked is not None:
        return blocked
    if approval_context._get_approval_mode() == "off" or _command_matches_permanent_allowlist(command):
        return _approved()
    if not human_can_answer():
        # Nobody can answer: the command runs as it always has outside the interface.
        return _approved()

    tirith_result = _tirith_scan(command)
    is_dangerous, pattern_key, description = detect_dangerous_command(command)
    warnings = []  # (key, description, is_tirith)
    if tirith_result["action"] in {"block", "warn"}:
        findings = tirith_result.get("findings") or []
        tirith_key = f"tirith:{findings[0].get('rule_id', 'unknown') if findings else 'unknown'}"
        if not is_approved(tirith_key):
            warnings.append((tirith_key, _format_tirith_description(tirith_result), True))
    if is_dangerous and not is_approved(pattern_key):
        warnings.append((pattern_key, description, False))
    if not warnings:
        return _approved()
    # "Always" is offered when a dangerous-pattern key is among the findings: tirith findings are
    # content-level, so the interface keeps them to the run at most.
    return _ask_human(
        target=command, description="; ".join(desc for _, desc, _ in warnings), pattern_key=warnings[0][0],
        pattern_keys=[key for key, _, _ in warnings], noun="command",
        allow_permanent=any(not is_tirith for _, _, is_tirith in warnings),
    )


def _run_approval_gate(*, pattern_key: str, description: str, display_target: str,
                       autoapprove_log_prefix: str, fail_closed_when_no_human: bool = False,
                       no_human_block_message: str = "", cron_deny_message: str = "",
                       single_query_deny_message: str = "") -> dict:
    """The same question for a flagged action that is not a shell command (a write to the SSH
    config, from ``tools/file_tools_write_guards.py``). ``fail_closed_when_no_human`` blocks
    instead of letting it through when nobody can answer.

    ``cron_deny_message`` and ``single_query_deny_message`` are wording for contexts OpenChia
    does not have; the file tools still pass them, and they are not used.
    """
    if approval_context._get_approval_mode() == "off" or is_approved(pattern_key):
        return _approved()
    if not human_can_answer():
        if fail_closed_when_no_human:
            logger.warning("%s (pattern: %s): %s — nobody can answer; not done.",
                           autoapprove_log_prefix, pattern_key, description)
            return {"approved": False, "pattern_key": pattern_key, "description": description,
                    "message": no_human_block_message or
                    f"Not done: this action needs approval ({description}) and nobody can answer."}
        return _approved()
    return _ask_human(target=display_target, description=description, pattern_key=pattern_key,
                      pattern_keys=[pattern_key], noun="action", allow_permanent=True)
