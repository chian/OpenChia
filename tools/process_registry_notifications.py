"""Human-readable rendering of ``ProcessRegistry.completion_queue`` events (completion,
heartbeat, watch_match, watch_disabled, watch_overflow_*) into the ``[IMPORTANT: ...]``
text injected into the conversation."""

from dataclasses import dataclass

_REASON_STATUS = {"lost": "marked lost because the process backend disappeared", "failed_start": "failed to start"}


@dataclass(frozen=True, slots=True)
class ProcessNotificationBatch:
    """Keep completion identity until the owning surface starts its turn."""

    notifications: tuple[tuple[dict, str], ...]

    def _live(self, registry) -> list:
        return [(event, text) for event, text in self.notifications
                if not registry.is_completion_consumed(event.get("session_id", ""))]

    def render(self, registry) -> str | None:
        messages = [text for _event, text in self._live(registry)]
        if not messages:
            return None
        if len(messages) == 1:
            return messages[0]
        header = (f"[IMPORTANT: {len(messages)} background processes completed. "
                  "Treat these results as one batch and give one consolidated response; "
                  "preserve failures and actionable results.]")
        return "\n\n".join((header, *messages))

    def display_text(self, registry) -> str:
        return process_completion_display_text([event for event, _text in self._live(registry)])


def group_process_notifications(notifications):
    """Group consecutive completions only; watches and delegations are barriers."""
    batch = []
    for event, text in notifications:
        if event.get("type", "completion") == "completion":
            batch.append((event, text))
        else:
            if batch:
                yield tuple(batch)
                batch = []
            yield ((event, text),)
    if batch:
        yield tuple(batch)



def _format_age(seconds: float) -> str:
    """Human-friendly elapsed string ('18m', '2h3m', '45s')."""
    try:
        s = int(max(0, seconds))
    except (TypeError, ValueError):
        return "?"
    if s < 60:
        return f"{s}s"
    m, s = divmod(s, 60)
    if m < 60:
        return f"{m}m" + (f"{s}s" if s else "")
    h, m = divmod(m, 60)
    return f"{h}h" + (f"{m}m" if m else "")


PROCESS_COMPLETE_DISPLAY_KIND = "process_complete"


def _short_command(command) -> str:
    cmd = " ".join(str(command or "").split())
    return cmd[:77] + "..." if len(cmd) > 80 else cmd


def process_completion_display_text(events: list) -> str:
    """Compact UI title for one or more process completions; the model text keeps the full output."""
    if len(events) != 1:
        return f"{len(events)} Background Processes Finished"
    evt = events[0]
    reason, exit_code = evt.get("completion_reason") or "exited", evt.get("exit_code", "?")
    if reason == "killed":
        outcome = "Terminated"
    elif reason in _REASON_STATUS:
        outcome = "Lost" if reason == "lost" else "Failed to Start"
    else:
        outcome = "Finished" if exit_code == 0 else "Failed"
    cmd = _short_command(evt.get("command"))
    detail = f" (exit {exit_code})" if reason not in ("killed", *_REASON_STATUS) and exit_code != 0 else ""
    return f"Background Process {outcome}{detail}: {cmd}" if cmd else f"Background Process {outcome}{detail}"


HEARTBEAT_DISPLAY_KIND = "hidden"  # a wake, not a message: no surface paints the row


def heartbeat_display_text(evt: dict) -> str:
    """One-line CLI receipt for a heartbeat wake; the row itself is hidden (``HEARTBEAT_DISPLAY_KIND``)."""
    cmd = _short_command(evt.get("command"))
    age = _format_age(float(evt.get("elapsed") or 0))
    return f"Background Process Output after {age}: {cmd}" if cmd else f"Background Process Output after {age}"


class TimelineNotification(str):
    """Queued model text that stays string-compatible, plus the display kind and compact human
    title the surface paints instead of the raw notification wall."""

    display_text: str
    display_kind: str
    notification_category: str

    def __new__(cls, text: str, display_text: str, display_kind: str, notification_category: str = "result"):
        instance = super().__new__(cls, text)
        instance.display_text = display_text
        instance.display_kind = display_kind
        instance.notification_category = notification_category
        return instance


def _completion_status(evt: dict) -> str:
    reason = evt.get("completion_reason") or "exited"
    if reason == "killed":
        return f"terminated by {evt.get('termination_source') or 'Hermes'}"
    return _REASON_STATUS.get(reason) or ("completed normally" if evt.get("exit_code", "?") == 0 else "exited")


def format_process_notification(evt: dict) -> "str | None":
    """Format a completion_queue event into an ``[IMPORTANT: ...]`` message."""
    evt_type = evt.get("type", "completion")
    # watch_disabled and overflow events carry their own human-readable `message`;
    # otherwise overflow events would fall through to the completion formatter as a
    # phantom "process exited (exit code ?)".
    if evt_type in ("watch_disabled", "watch_overflow_tripped", "watch_overflow_released"):
        return f"[IMPORTANT: {evt.get('message', '')}]"
    _sid, _cmd = evt.get("session_id", "unknown"), evt.get("command", "unknown")
    _attribution = None
    if evt.get("handoff_note"):
        _attribution = f"Handed off to you by a subagent before it finished. Purpose: {evt['handoff_note']}"
    attribution = f"{_attribution}\n" if _attribution else ""
    if evt_type == "heartbeat":
        return (
            f"[Background process {_sid} heartbeat #{evt.get('seq', '?')} — still running after "
            f"{_format_age(float(evt.get('elapsed') or 0))} (next in {evt.get('interval', '?')}s when there "
            f"is new output; you will also be told when it exits).\n"
            f"{attribution}Command: {_cmd}\nOutput since last heartbeat:\n{evt.get('output', '')}]")
    if evt_type == "watch_match":
        _sup = evt.get("suppressed", 0)
        return (
            f"[IMPORTANT: Background process {_sid} matched watch pattern \"{evt.get('pattern', '?')}\".\n"
            f"{attribution}Command: {_cmd}\nMatched output:\n{evt.get('output', '')}"
            + (f"\n({_sup} earlier matches were suppressed by rate limit)" if _sup else "") + "]")
    _exit = evt.get("exit_code", "?")
    _out = evt.get("output", "")
    _signal = ", SIGTERM" if _exit in {-15, 143, "-15", "143"} else ""
    # A subagent-owned process's full output belongs in the child's transcript, not as
    # a raw wall in the parent — trim hard but keep enough tail to recognise failures.
    if _attribution and isinstance(_out, str) and len(_out) > 600:
        _out = (
            "...(output trimmed — subagent-owned process; see the "
            "delegation's live transcript for full output)\n"
            + _out[-600:])
    elif evt.get("output_cut"):
        # Say so where the output is the payload (a teammate's reply): a silent tail reads as whole.
        _out = (f"...(first {evt['output_cut']} characters cut — process(action=\"log\", "
                f"session_id=\"{_sid}\") has the full output)\n{_out}")
    return (
        f"[IMPORTANT: Background process {_sid} {_completion_status(evt)} (exit code {_exit}{_signal}).\n"
        f"{attribution}Command: {_cmd}\nOutput:\n{_out}]")
