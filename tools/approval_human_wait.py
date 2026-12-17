"""Time spent waiting on a human, kept apart so it is never counted as the work's own time.

A command that waits for the human's approval (``tools.approval_bridge.ask``) or
for a sudo password (``tools/terminal_tool_sudo.py``) is parked on a person, not
working. The windows are recorded per key (the run the interface follows), so
whoever times the work can take the human's share out. The runner times each go
by its real time and the ready stop rules read that time, so the share a human
took belongs out of it; ``method_loop/folder_runner.py`` does not take it out yet.
"""

import contextlib
import threading
import time


class _HumanWaitState:
    __slots__ = ("pending", "window_started", "completed_seconds")

    def __init__(self) -> None:
        self.pending = 0
        self.window_started: float | None = None
        self.completed_seconds = 0.0


_human_wait_lock = threading.Lock()
_human_wait_states: dict[str, _HumanWaitState] = {}
# Added on top of approvals.timeout when clamping one window: a window that overstays it was wedged, not waiting.
HUMAN_WAIT_MARGIN_S = 60.0


def human_wait_ceiling() -> float:
    """The most one window may count: approvals.timeout plus the margin. Never call while
    holding ``_human_wait_lock`` — it reads the config cache."""
    from tools import approval_context
    from agent.deadline import MAX_SAFE_TIMEOUT_S
    return min(MAX_SAFE_TIMEOUT_S, float(approval_context._get_approval_timeout()) + HUMAN_WAIT_MARGIN_S)


def _clamped_window_seconds(started: float, now: float, ceiling: float) -> float:
    return min(max(0.0, now - started), ceiling)


def _resolve_key(key: str | None) -> str:
    if key is not None:
        return key
    from tools import approval_context
    return approval_context.get_current_session_key()


@contextlib.contextmanager
def human_wait_window(key: str | None = None):
    """Mark the enclosed block as time parked on a human's answer. Wrap only code that is
    really waiting for a person; overlapping windows of one key count the wall clock once."""
    key = _resolve_key(key)
    now = time.monotonic()
    with _human_wait_lock:
        state = _human_wait_states.setdefault(key, _HumanWaitState())
        if state.pending == 0:
            state.window_started = now
        state.pending += 1
    try:
        yield
    finally:
        now = time.monotonic()
        ceiling = human_wait_ceiling()
        with _human_wait_lock:
            state = _human_wait_states[key]
            state.pending -= 1
            if state.pending == 0:
                if state.window_started is not None:
                    state.completed_seconds += _clamped_window_seconds(state.window_started, now, ceiling)
                state.window_started = None


def human_wait_seconds(key: str | None = None) -> float:
    """Seconds spent waiting on a human under ``key`` so far, the open window included. Never
    decreases, so a reader takes the difference between two readings."""
    key = _resolve_key(key)
    now = time.monotonic()
    ceiling = human_wait_ceiling()
    with _human_wait_lock:
        state = _human_wait_states.get(key)
        if state is None:
            return 0.0
        total = state.completed_seconds
        if state.window_started is not None:
            total += _clamped_window_seconds(state.window_started, now, ceiling)
        return total
