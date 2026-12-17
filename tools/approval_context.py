"""Approval context: whether a human can answer, and under which settings.

A command an Episode runs is checked in the run's own process (``python -m
gpal``). A human can answer only when the interface started or follows that run
and named its approval folder (``tools.approval_bridge``); the interface's own
``approvals`` settings then travel in that folder and are the ones that apply. Without
the folder nobody can answer, and the settings of the config the command runs
under apply as they always have (GPAL's wrapped terminal sets ``mode: off``).
"""

import contextvars
import logging

logger = logging.getLogger("tools.approval")


# The id of the tool call in progress. Read by the terminal tool's output hook
# (``tools/terminal_tool_result.py``); nothing in OpenChia sets it, so it reads empty.
_approval_tool_call_id: contextvars.ContextVar[str] = contextvars.ContextVar("approval_tool_call_id", default="")


def human_can_answer() -> bool:
    """True when the interface follows this run and a request reaches the human through the approval folder."""
    from tools.approval_bridge import bridge_dir
    return bridge_dir() is not None


def get_current_session_key(default: str = "default") -> str:
    """The scope a "for this session" approval lasts: the run the interface follows, else ``default``.

    The terminal tool and the process registry also key their records on it.
    """
    from tools.approval_bridge import bridge_dir
    folder = bridge_dir()
    return str(folder) if folder is not None else default


_VALID_MODES = ("manual", "smart", "off")


def _normalize_approval_mode(mode) -> str:
    """YAML 1.1 reads a bare ``off`` as False, so ``mode: off`` arrives as a bool; an unknown
    string warns and falls back to 'manual' instead of silently failing every mode check."""
    if isinstance(mode, bool):
        return "off" if mode is False else "manual"
    if isinstance(mode, str):
        normalized = mode.strip().lower()
        if normalized in _VALID_MODES:
            return normalized
        if normalized:
            logger.warning("Unknown approvals.mode %r — defaulting to 'manual'. Valid values: %s",
                           mode, ", ".join(_VALID_MODES))
    return "manual"


def _get_approval_config() -> dict:
    """The ``approvals`` block that applies: the interface's, carried in the approval folder, when
    the interface follows this run; else the config's. Callers must not mutate it."""
    from tools.approval_bridge import bridge_dir, read_settings
    folder = bridge_dir()
    if folder is not None:
        return read_settings(folder).get("approvals") or {}
    try:
        from openchia_cli.config import load_config_readonly
        return load_config_readonly().get("approvals", {}) or {}
    except Exception as e:
        logger.warning("Failed to load approval config: %s", e)
        return {}


def _get_approval_mode() -> str:
    """'manual', 'smart' or 'off'."""
    return _normalize_approval_mode(_get_approval_config().get("mode", "manual"))


def _get_approval_timeout() -> int:
    """``approvals.timeout`` in seconds (default 300), clamped to ``agent.deadline.MAX_SAFE_TIMEOUT_S``:
    a larger value overflows ``time_t`` inside ``Thread.join`` / ``Lock.acquire`` on macOS."""
    try:
        raw = int(_get_approval_config().get("timeout", 300))
    except (ValueError, TypeError):
        return 300
    from agent.deadline import MAX_SAFE_TIMEOUT_S
    safe_cap = int(MAX_SAFE_TIMEOUT_S)
    if raw > safe_cap:
        logger.warning("approvals.timeout=%s exceeds the platform-safe maximum; clamping to %ss", raw, safe_cap)
    return min(raw, safe_cap)


def format_approval_window(seconds: int) -> str:
    """One wording for an approval window, shared by the result a command gets back and the
    prompt: 300 → "5 minutes", 90 → "90 seconds", 7200 → "2 hours"."""
    seconds = max(int(seconds or 0), 0)
    if seconds and seconds % 3600 == 0:
        count, unit = seconds // 3600, "hour"
    elif seconds and seconds % 60 == 0:
        count, unit = seconds // 60, "minute"
    else:
        count, unit = seconds, "second"
    return f"{count} {unit}" if count == 1 else f"{count} {unit}s"


def _tirith_fail_open() -> bool:
    """``security.tirith_fail_open`` (default True; True when config is unreadable). False means
    the operator chose fail-closed: an un-importable scanner must not silently grant access."""
    try:
        from openchia_cli.config import load_config_readonly
        _sec = (load_config_readonly() or {}).get("security", {}) or {}
        return bool(_sec.get("tirith_fail_open", True)) if _sec.get("tirith_enabled", True) else True
    except Exception:
        return True
