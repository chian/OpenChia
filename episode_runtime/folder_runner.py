"""Running a tree of Episode folders with a record it can be continued from.

The record is every event the method loop emits for the tree, one JSON line
each in ``record.jsonl``, written as it happens, so a process that ends
anywhere leaves a record of everything up to that moment: each message a
child was sent, each tool call when it is made and when it comes back, each
commission a go made, each child run that failed and how, each go and its
credit, each fit and stop decision, and each report. Children commissioned in
one go run at once and interleave their events, each under its own run.
``log.txt`` carries the same events as readable lines, one per event.

Continuing after an interruption is the system resuming, not a parent and a
child exchanging anything. The events are read back into the runs they
describe and handed to the method loop, which makes again only goes that have
no recorded outcome: the child runs such a go had commissioned are found again
by their messages and resumed where they were, and a go that had called tools
before it was cut short sees those calls in its summary under
``"interrupted"``, so an Episode whose step cannot be undone can see that the
step may already have been taken.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence

from method_loop.episode_folder import EpisodeFolder, load
from method_loop.episode_folder_run import RecordedRun, run_episode

RECORD = "record.jsonl"
LOG = "log.txt"
WORK = "work"

_RESULT = ("report", "credit", "goes", "ended_by")
_LOGGED = 400


def _folder(root_folder: EpisodeFolder | str | os.PathLike[str]) -> EpisodeFolder:
    return root_folder if isinstance(root_folder, EpisodeFolder) else load(root_folder)


def _shortened(text: str) -> str:
    return text if len(text) <= _LOGGED else text[: _LOGGED - 3] + "..."


def _json_text(value: Any) -> str:
    return _shortened(json.dumps(value, sort_keys=True))


def _go_line(event: Mapping[str, Any]) -> str:
    outcome = event["outcome"]
    said = "nothing done; " if outcome.get("nothing_done") else ""
    return f"go {event['go']}: {said}{_json_text(outcome)}"


def _tool_call_line(event: Mapping[str, Any]) -> str:
    return f"go {event['go']} call {event['call']}: {event['tool']} called with {_json_text(event['arguments'])}"


def _tool_return_line(event: Mapping[str, Any]) -> str:
    came = f"raised {_shortened(event['raised'])}" if "raised" in event else f"returned {_json_text(event['returned'])}"
    return f"go {event['go']} call {event['call']}: {event['tool']} {came}"


def _commission_line(event: Mapping[str, Any]) -> str:
    return f"go {event['go']} commissions {_json_text(event['commission'])}"


def _failed_line(event: Mapping[str, Any]) -> str:
    return f"failed, commissioned in go {event['parent_go']}: {_shortened(event['failed'])}"


def _credit_line(event: Mapping[str, Any]) -> str:
    return f"go {event['go']}: credit {event['credit_before']:.6g} -> {event['credit_after']:.6g}"


_LINES: dict[str, Callable[[Mapping[str, Any]], str]] = {
    "go": _go_line,
    "tool_call": _tool_call_line,
    "tool_return": _tool_return_line,
    "commission": _commission_line,
    "failed": _failed_line,
    "credit": _credit_line,
}


def _log_line(event: Mapping[str, Any]) -> str:
    """One readable line for ``event``, starting with the Episode it belongs to."""
    kind, episode = event["event"], event["episode"]
    if kind in _LINES:
        return f"{episode} {_LINES[kind](event)}"
    rest = {key: value for key, value in event.items() if key not in ("event", "episode")}
    return f"{episode} {kind}: {_json_text(rest)}"


class _Recorder:
    """Writes each event to the record, and its line to the log, as it comes."""

    def __init__(self, record_dir: Path) -> None:
        self._record = (record_dir / RECORD).open("a", encoding="utf-8")
        self._log = (record_dir / LOG).open("a", encoding="utf-8")

    def __call__(self, event: dict[str, Any]) -> None:
        self._record.write(json.dumps(event, allow_nan=False) + "\n")
        self._record.flush()
        self._log.write(_log_line(event) + "\n")
        self._log.flush()

    def close(self) -> None:
        self._record.close()
        self._log.close()


async def _run(
    folder: EpisodeFolder,
    message: Any,
    record_dir: Path,
    supplies: Mapping[str, Any],
    recorded: Sequence[RecordedRun],
) -> dict[str, Any]:
    recorder = _Recorder(record_dir)
    try:
        return await run_episode(
            folder,
            message,
            supplies=supplies,
            work_dir=record_dir / WORK,
            on_event=recorder,
            recorded=recorded,
        )
    finally:
        recorder.close()


async def run_tree(
    root_folder: EpisodeFolder | str | os.PathLike[str],
    message: Any,
    *,
    record_dir: str | os.PathLike[str],
    supplies: Mapping[str, Any],
) -> dict[str, Any]:
    """Run the tree rooted at ``root_folder`` to the root's own stop, recording it in ``record_dir``.

    Returns what ``run_episode`` returns for the root. A ``record_dir`` that
    already holds a record is refused: two trees in one record could not be
    told apart, and that record is continued with ``continue_tree``.
    """
    record_dir = Path(record_dir)
    record = record_dir / RECORD
    if record.is_file() and record.stat().st_size:
        raise FileExistsError(f"{record} already holds a record; continue it with continue_tree or name another record_dir.")
    record_dir.mkdir(parents=True, exist_ok=True)
    return await _run(_folder(root_folder), message, record_dir, supplies, ())


async def continue_tree(
    root_folder: EpisodeFolder | str | os.PathLike[str],
    *,
    record_dir: str | os.PathLike[str],
    supplies: Mapping[str, Any],
) -> dict[str, Any]:
    """Continue the tree recorded in ``record_dir`` without making a finished go anywhere in it again.

    The new events are added to the same record, so it can be continued again.
    A record whose root had already reported gives back that report, and
    nothing is run.
    """
    folder = _folder(root_folder)
    record_dir = Path(record_dir)
    events = _events(record_dir / RECORD)
    recorded = _read_back(events)
    root = next((run for run in recorded if run.parent_run is None), None)
    if root is None:
        raise ValueError(f"{record_dir / RECORD} holds no run of a root Episode to continue.")
    if root.finished_at is not None:
        reported = events[root.finished_at]
        return {key: reported[key] for key in _RESULT}
    return await _run(folder, dict(root.message), record_dir, supplies, recorded)


def _events(record: Path) -> list[dict[str, Any]]:
    """The events of ``record``; a last line cut short when the process ended mid-write is removed."""
    if not record.is_file():
        raise FileNotFoundError(f"There is no record at {record}.")
    data = record.read_bytes()
    complete = data.rfind(b"\n") + 1
    if complete < len(data):
        with record.open("r+b") as written:
            written.truncate(complete)
    events = []
    for number, line in enumerate(data[:complete].decode("utf-8").splitlines(), start=1):
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise ValueError(f"{record} line {number} is not a JSON event: {exc}.") from exc
    return events


def _read_go(found: dict[str, Any], event: Mapping[str, Any], index: int) -> None:
    found["outcomes"][event["go"]] = event["outcome"]


def _read_credit(found: dict[str, Any], event: Mapping[str, Any], index: int) -> None:
    found["credits"][event["go"]] = (event["credit_before"], event["credit_after"])


def _read_decision(found: dict[str, Any], event: Mapping[str, Any], index: int) -> None:
    found["decided"].setdefault(event["go"], set()).add(event["event"])


def _read_report(found: dict[str, Any], event: Mapping[str, Any], index: int) -> None:
    found["finished_at"] = index


def _read_tool_call(found: dict[str, Any], event: Mapping[str, Any], index: int) -> None:
    found["calls"].append({"go": event["go"], "call": event["call"], "tool": event["tool"], "arguments": event["arguments"]})


def _read_tool_return(found: dict[str, Any], event: Mapping[str, Any], index: int) -> None:
    """Attach what came back to its call: the latest call of that go and number not yet come back.

    A go made again numbers its calls from one again, so the latest such call
    is the one this attempt made.
    """
    came = {key: event[key] for key in ("returned", "raised") if key in event}
    for call in reversed(found["calls"]):
        if (call["go"], call["call"]) == (event["go"], event["call"]) and "returned" not in call and "raised" not in call:
            call.update(came)
            return


_READ: dict[str, Callable[[dict[str, Any], Mapping[str, Any], int], None]] = {
    "go": _read_go,
    "credit": _read_credit,
    "fit": _read_decision,
    "stop": _read_decision,
    "report": _read_report,
    "tool_call": _read_tool_call,
    "tool_return": _read_tool_return,
}


def _read_back(events: Sequence[Mapping[str, Any]]) -> list[RecordedRun]:
    """The runs the events describe, each with what it had made when the events end.

    A run resumed by a later process keeps its name, so its events from every
    process gather under it.
    """
    runs: dict[str, dict[str, Any]] = {}
    for index, event in enumerate(events):
        run = event.get("run")
        kind = event.get("event")
        if run not in runs:
            if kind != "message":
                continue  # a message refused, or a child that could not be started: no run was begun
            runs[run] = _started(event)
        if kind in _READ:
            _READ[kind](runs[run], event, index)
    return [_recorded_run(run, found) for run, found in runs.items()]


def _started(event: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "path": event["episode"],
        "parent_run": event.get("parent_run"),
        "parent_go": event.get("parent_go"),
        "message": event["message"],
        "outcomes": {},
        "credits": {},
        "decided": {},
        "calls": [],
        "finished_at": None,
    }


def _recorded_run(run: str, found: Mapping[str, Any]) -> RecordedRun:
    goes = sorted(found["outcomes"])
    if goes != list(range(1, len(goes) + 1)):
        raise ValueError(f"The record of run {run} of {found['path']} holds goes {goes}, not one after another.")
    outcomes = tuple(found["outcomes"][go] for go in goes)
    entries = []
    for go in goes:
        if go not in found["credits"]:
            break
        before, after = found["credits"][go]
        entries.append({"go": go, "credit_before": before, "credit_after": after, "outcome": outcomes[go - 1]})
    last = len(entries)
    # Every attempt at the go that has no outcome, in the order its calls were made.
    interrupted = tuple(
        {key: value for key, value in call.items() if key not in ("go", "call")}
        for call in found["calls"]
        if call["go"] == len(goes) + 1
    )
    return RecordedRun(
        run=run,
        path=found["path"],
        parent_run=found["parent_run"],
        parent_go=found["parent_go"],
        message=found["message"],
        outcomes=outcomes,
        entries=tuple(entries),
        decided=frozenset(found["decided"].get(last, ())) if last else frozenset({"fit", "stop"}),
        finished_at=found["finished_at"],
        interrupted=interrupted,
    )
