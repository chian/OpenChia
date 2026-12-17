"""The interface's side of an approval: ask the human about each request a followed run is waiting on.

A run writes a request into its approval folder (``tools.approval_bridge``) and
its command waits. The interface, which follows the run, finds the request,
shows it in its approval modal (``approval_callback``, the prompt_toolkit modal of
the shell) or, with no modal, on the terminal, and settles the request with the
human's answer. In smart mode a model call reads the command first
(``tools.approval_smart``). A "session" answer holds for the rest of that run, an
"always" answer also goes into the config's ``command_allowlist``.

Nothing here decides what the Episode does next: the answer goes back to the
command as its result, and the Episode's credit does the rest.
"""

import logging
import sys
import threading
import time
from pathlib import Path
from typing import Callable

from tools import approval_bridge, approval_context as _ctx

logger = logging.getLogger("tools.approval")


class Unanswered(str):
    """Choice ``"cancelled"`` carrying the reason nobody answered: the prompt never reached a
    person, which is not a refusal."""
    __slots__ = ("cause",)

    def __new__(cls, cause: str):
        self = super().__new__(cls, "cancelled")
        self.cause = cause
        return self


_CHOICE_INPUTS = {"o": "once", "once": "once", "s": "session", "session": "session", "a": "always", "always": "always",
                  "d": "deny", "deny": "deny"}


def _read_choice(prompt: str, timeout_seconds: float) -> str | None:
    """Read one answer on a daemon thread; None when nobody answered in time."""
    result = {"choice": ""}

    def get_input():
        try:
            result["choice"] = input(prompt).strip().lower()
        except (EOFError, OSError):
            result["choice"] = ""

    thread = threading.Thread(target=get_input, daemon=True)
    thread.start()
    thread.join(timeout=timeout_seconds)
    return None if thread.is_alive() else result["choice"]


def _ask_on_terminal(command: str, description: str, timeout_seconds: float, choices: list[str]) -> str:
    """The plain-terminal prompt, for an interface without the full-screen modal."""
    menu = " / ".join(f"[{choice[0]}]{choice[1:]}" for choice in choices)
    print(f"\n  Approve this command? {description}\n      {command}\n\n  {menu}\n")
    sys.stdout.flush()
    answer = _read_choice("  Choice: ", timeout_seconds)
    if answer is None:
        print("\n  No answer in time: the command does not run.")
        return "timeout"
    choice = _CHOICE_INPUTS.get(answer, "deny")
    return choice if choice in choices else "deny"


def prompt_dangerous_approval(command: str, description: str, *, timeout_seconds: float,
                              allow_permanent: bool = True, allow_session: bool = True,
                              smart_denied: bool = False, approval_callback=None) -> str:
    """Ask the human once: 'once', 'session', 'always', 'deny', 'timeout', or an
    :class:`Unanswered` 'cancelled' when the prompt never reached a person.

    ``approval_callback`` is the modal ``(command, description, *, allow_permanent,
    allow_session, smart_denied) -> str``. A smart DENY, or a gate with no session scope,
    offers once/deny only; ``allow_permanent=False`` hides 'always'.
    """
    if approval_callback is not None:
        try:
            return approval_callback(command, description, allow_permanent=allow_permanent,
                                     allow_session=allow_session and not smart_denied, smart_denied=smart_denied)
        except Exception as e:
            logger.error("Approval modal failed: %s", e, exc_info=True)
            return Unanswered(f"the approval modal failed: {type(e).__name__}")
    try:
        # A full-screen app owns the keyboard: an input() read would never see Enter.
        from prompt_toolkit.application.current import get_app_or_none
        if get_app_or_none() is not None:
            return Unanswered("no approval modal is registered while the full-screen interface owns the terminal")
    except ImportError:
        pass
    if smart_denied or not allow_session:
        choices = ["once", "deny"]
    else:
        choices = ["once", "session", "always", "deny"] if allow_permanent else ["once", "session", "deny"]
    try:
        return _ask_on_terminal(command, description, timeout_seconds, choices)
    except KeyboardInterrupt:
        return Unanswered("the prompt was interrupted before an answer was given")


def answer_pending(folder: Path, approval_callback=None, *,
                   smart: Callable[[str, str], str] | None = None) -> int:
    """Settle every request the run with approval folder ``folder`` is waiting on; returns how many
    were settled by this call. ``smart(command, description) -> 'approve'|'deny'|'escalate'`` is
    the smart-mode reader (``approval_smart.smart_verdict`` bound to the interface's transport),
    None in manual mode. A request whose run stopped waiting meanwhile is left as the run settled it.
    """
    from tools.approval import remember_always

    settled = 0
    for request in approval_bridge.pending(folder):
        request_id = request["id"]
        command, description = request.get("command", ""), request.get("description", "")
        keys = [key for key in request.get("pattern_keys") or [request.get("pattern_key")] if key]
        verdict = smart(command, description) if smart is not None else "escalate"
        if verdict == "approve":
            settled += approval_bridge.answer(folder, request_id, "once", by="smart")
            continue
        remaining = _ctx._get_approval_timeout() - (time.time() - float(request.get("asked_at", time.time())))
        choice = prompt_dangerous_approval(
            command, description, timeout_seconds=max(remaining, 1.0),
            allow_permanent=bool(request.get("allow_permanent", True)),
            allow_session=bool(request.get("allow_session", True)),
            smart_denied=verdict == "deny", approval_callback=approval_callback,
        )
        if choice not in approval_bridge.CHOICES:
            continue  # nobody answered here: the run's own wait settles it
        if not approval_bridge.answer(folder, request_id, choice):
            logger.info("Approval %s was answered after the run stopped waiting", request_id)
            continue
        settled += 1
        if choice in ("session", "always"):
            approval_bridge.grant(folder, keys)
        if choice == "always":
            # Tirith findings are content-level: kept for the run only, never permanently.
            remember_always([key for key in keys if not key.startswith("tirith:")])
    return settled
