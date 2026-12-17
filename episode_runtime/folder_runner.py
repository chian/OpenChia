"""Running a tree of Episode folders with a record it can be continued from.

The record is every event the method loop emits for the tree, one JSON line
each in ``record.jsonl``, written as it happens, so a process that ends
anywhere leaves a record of everything up to that moment: each message a
child was sent, each tool call when it is made and when it comes back, each
commission a go made, each child run that failed and how, each go with the
seconds it took and its credit, each fit and stop decision, and each report;
each run's first event holds the settings its yield estimator was given.
Reading back, each go of a run gets back what a parent is handed of it:
``seconds``, credit, fit and stop, as the record holds them. Children commissioned in
one go run at once and interleave their events, each under its own run.
``log.txt`` carries the same events as readable lines, one per event.

Continuing after a cut is the system resuming, not a parent and a child
exchanging anything. The events are read back into the runs they describe and
handed to the method loop, which makes again only goes that have no recorded
outcome. Such a go is answered from the record whenever it makes a call equal
(same tool, same recorded arguments) to one its cut-off attempts made live
that came back with a return, each such return answering one call, whatever
came before it; it is shown under ``"interrupted"`` the calls that never came
back with a return: those with nothing back, and those that raised a failure
of what the run is supplied, with the words they raised. The child
runs it had commissioned are taken as the record holds them when they had
reported or failed, resumed where they were when their folders are unchanged,
and started anew when their folders have changed: a changed Episode is a new
Episode. A root whose folder has changed is not continued at all.

Each attempt at a go numbers its calls from 1. Attempts are told apart by the
``continued`` event each later process writes for a run before its first go.

A run that is going on can be sent a further message from its parent, a human
in the parent's seat among them (``send_to_run``). It is written to the same
record at once, as a ``message`` event that holds ``"said"``, the words as they
were written, where a run's opening message holds ``"message"``; the run takes
it at its next go (``ParentMessages``). Whoever follows a run reads the record
as it grows with ``RecordTail``, which hands each event once.
"""

from __future__ import annotations

import contextlib
import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Mapping, Optional, Sequence

from episode_runtime.episode_folder import EpisodeFolder, EpisodeFolderError, content_hash, loaded
from episode_runtime.episode_folder_run import _SUPPLIES, CallsInRecord, EventInRecord, RecordedRun, run_episode

RECORD = "record.jsonl"
LOG = "log.txt"
WORK = "work"
# What a further message from the parent holds: the words as they were written, who wrote them, and how many goes
# the run had made when they were written.
SAID, BY, AFTER_GO = "said", "by", "after_go"

_RESULT = ("report", "credit", "goes", "ended_by")
_LOGGED = 400


def as_loaded(root_folder: EpisodeFolder | str | os.PathLike[str]) -> contextlib.AbstractContextManager[EpisodeFolder]:
    """The root folder for a block: a loaded folder stays its caller's, one loaded here is released after."""
    if isinstance(root_folder, EpisodeFolder):
        return contextlib.nullcontext(root_folder)
    return loaded(root_folder)


def _shortened(text: str) -> str:
    return text if len(text) <= _LOGGED else text[: _LOGGED - 3] + "..."


def _json_text(value: Any) -> str:
    return _shortened(json.dumps(value, sort_keys=True))


def _go_line(event: Mapping[str, Any]) -> str:
    outcome = event["outcome"]
    said = "nothing done; " if outcome.get("nothing_done") else ""
    return f"go {event['go']}: {said}{_json_text(outcome)}"


def _from_record(event: Mapping[str, Any]) -> str:
    return ", answered from the record" if event.get("replayed") else ""


def _tool_call_line(event: Mapping[str, Any]) -> str:
    source = event.get("library") or "the Episode's own folder"
    return (
        f"go {event['go']} call {event['call']}: {event['tool']} ({source}) called with "
        f"{_json_text(event['arguments'])}{_from_record(event)}"
    )


def _tool_return_line(event: Mapping[str, Any]) -> str:
    came = f"raised {_shortened(event['raised'])}" if "raised" in event else f"returned {_json_text(event['returned'])}"
    stops = ", which stops the run" if event.get("stops_the_run") else ""
    return f"go {event['go']} call {event['call']}: {event['tool']} {came}{stops}{_from_record(event)}"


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


def event_line(event: Mapping[str, Any]) -> str:
    """One readable line for ``event``, starting with the Episode it belongs to: the line ``log.txt`` holds for it."""
    kind, episode = event["event"], event["episode"]
    if kind in _LINES:
        return f"{episode} {_LINES[kind](event)}"
    rest = {key: value for key, value in event.items() if key not in ("event", "episode")}
    return f"{episode} {kind}: {_json_text(rest)}"


class _Recorder:
    """Writes each event to the record, and its line to the log, as it comes."""

    def __init__(self, record_dir: Path) -> None:
        self._place = record_dir / RECORD
        self._record = self._place.open("ab")
        self._log = (record_dir / LOG).open("a", encoding="utf-8")

    def __call__(self, event: dict[str, Any]) -> EventInRecord:
        line = json.dumps(event, allow_nan=False).encode("utf-8")
        self._record.write(line + b"\n")
        self._record.flush()
        # Where the line ended up: another process may add a parent's message to the same record between two events.
        written = EventInRecord(self._place, self._record.tell() - len(line) - 1, len(line))
        self._log.write(event_line(event) + "\n")
        self._log.flush()
        return written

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
    with as_loaded(root_folder) as folder:
        record_dir.mkdir(parents=True, exist_ok=True)
        return await _run(folder, message, record_dir, supplies, ())


async def continue_tree(
    root_folder: EpisodeFolder | str | os.PathLike[str],
    *,
    record_dir: str | os.PathLike[str],
    supplies: Mapping[str, Any],
) -> dict[str, Any]:
    """Continue the tree recorded in ``record_dir`` without making a finished go anywhere in it again.

    The new events are added to the same record, so it can be continued again.
    A record whose root had already reported gives back that report, and
    nothing is run. It raises FileNotFoundError when there is no record, and
    EpisodeFolderError, in plain words, when the record is damaged, holds no
    run of a root, or was begun by a root folder whose files have changed since.
    """
    record_dir = Path(record_dir)
    record = record_dir / RECORD
    recorded = recorded_runs(record)
    root = next((run for run in recorded if run.parent_run is None), None)
    if root is None:
        raise EpisodeFolderError([f"{record} holds no run of a root Episode to continue; start a new run directory."])
    if root.reported is not None:
        _ready_for_more(record)  # a report written without its line end is given it; nothing else is touched
        return {key: root.reported[key] for key in _RESULT}
    with as_loaded(root_folder) as folder:
        if root.folder != content_hash(folder.path):
            raise EpisodeFolderError(
                [
                    f"The files of the root Episode {folder.path} have changed since the run recorded in {record} "
                    "began. A changed Episode is a new Episode with a fresh record: start a new run directory."
                ]
            )
        _ready_for_more(record)
        return await _run(folder, dict(root.message), record_dir, supplies, recorded)


def recorded_runs(record: str | os.PathLike[str]) -> list[RecordedRun]:
    """The runs the record file holds, read without changing it.

    This is how continuing reads a record, so whoever asks what a record holds
    before deciding to continue it is told what continuing would be told.
    """
    return _read_back(_events(Path(record)))


def send_to_run(record_dir: str | os.PathLike[str], episode: str, said: str, *, by: str) -> dict[str, Any]:
    """Record ``said`` as a further message from the parent of the run of ``episode`` going on in the tree recorded
    in ``record_dir``, and return the event written.

    ``episode`` is the Episode's path in the tree (``"root/design_child"``);
    the run it goes to is the latest run of that path that has neither
    reported nor failed, which is the one a process is making goes of, or the
    one continuing will resume. ``said`` is written as it was given: nothing
    is added to it, so words that are a human's stay only theirs. The event is
    written beside the running process's own, one whole line at once, so it is
    in the record before that run's next go. It raises LookupError when no run
    of ``episode`` is going on, ValueError when ``said`` holds no words, and
    BlockingIOError when the record's last line is still being written.
    """
    if not said.strip():
        raise ValueError("the message holds no words")
    record_dir = Path(record_dir)
    record = record_dir / RECORD
    going = [run for run in recorded_runs(record) if run.path == episode and run.reported is None and run.failed is None]
    if not going:
        raise LookupError(f"No run of {episode} is going on in {record}: it has ended, or it was never started there.")
    with record.open("rb") as written:
        written.seek(0, os.SEEK_END)
        if written.tell():
            written.seek(-1, os.SEEK_END)
            if written.read(1) != b"\n":
                raise BlockingIOError(f"The last line of {record} is still being written; send the message again.")
    run = going[-1]
    event = {"event": "message", "episode": episode, "run": run.run, SAID: said, BY: by, AFTER_GO: len(run.goes)}
    recorder = _Recorder(record_dir)
    try:
        recorder(event)
    finally:
        recorder.close()
    return event


class RecordTail:
    """Reads a record as it grows: each ``read`` hands the events written since the last one, each event once.

    Only whole lines are handed; a line still being written is handed at a
    later read, once its line end is there. A record a process left with a
    line cut short is made whole again by continuing, which takes away only
    that line, so what was handed stays handed.
    """

    def __init__(self, record: str | os.PathLike[str]) -> None:
        self.record = Path(record)
        self._read_to = 0

    def read(self) -> list[dict[str, Any]]:
        """The events written since the last read, in the order written; none when there is no record yet.

        A line before the last whole one that holds no event is refused with
        EpisodeFolderError, as continuing refuses it, and so is a record that
        is now shorter than what was already read: it is another record.
        """
        return list(self.new())

    def new(self) -> Iterator[dict[str, Any]]:
        """The events ``read`` gives, one at a time, so a long record is never held whole."""
        if not self.record.is_file():
            return
        with self.record.open("rb") as written:
            written.seek(0, os.SEEK_END)
            if written.tell() < self._read_to:
                raise EpisodeFolderError(
                    [f"{self.record} is shorter than what was already read of it: it is another record. Follow it anew."]
                )
            written.seek(self._read_to)
            for line in written:
                if not line.endswith(b"\n"):
                    return  # a line still being written is read once it is whole
                event = _event(line)
                if event is None:
                    raise EpisodeFolderError([f"{self.record} holds a line that is not a JSON event: the record is damaged."])
                self._read_to += len(line)
                yield event


class ParentMessages:
    """The further messages from the parent the record holds for each run, read as the record grows.

    This is how a run takes what its parent sent while it was going on: the
    messages to it so far, each ``{"said", "by", "after_go"}``, in the order
    written. They are read from the record itself, so a run continued in
    another process takes the same ones.
    """

    def __init__(self, record: str | os.PathLike[str]) -> None:
        self._tail = RecordTail(record)
        self._to: dict[str, list[dict[str, Any]]] = {}

    def to(self, run: str) -> list[dict[str, Any]]:
        for event in self._tail.new():
            if event.get("event") == "message" and SAID in event:
                self._to.setdefault(event["run"], []).append({key: event[key] for key in (SAID, BY, AFTER_GO)})
        return [dict(message) for message in self._to.get(run, ())]


@contextlib.contextmanager
def supplying(supplies: Mapping[str, Any]) -> Iterator[None]:
    """Supply ``supplies`` for a block outside any run, as a run supplies them to its Episodes' tools.

    A tool of the library reads what it is supplied with ``supplied``; the
    checks, tests and graders of a folder that a human asks for between runs
    are those same tools, so they are supplied the same things.
    """
    token = _SUPPLIES.set(dict(supplies))
    try:
        yield
    finally:
        _SUPPLIES.reset(token)


def _event(line: bytes) -> Optional[dict[str, Any]]:
    """The event a line of the record holds; None when it holds none."""
    try:
        event = json.loads(line.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return None
    return event if isinstance(event, dict) else None


def _events(record: Path) -> Iterator[tuple[dict[str, Any], EventInRecord]]:
    """The events of ``record``, one at a time, each with where it stands there, so a long record is never held whole.

    Only the last line may hold no event: it was cut short when a process ended
    while writing it, and it is left out. A line before the last that holds no
    event is refused with EpisodeFolderError naming the line. Nothing is written.
    """
    if not record.is_file():
        raise FileNotFoundError(f"There is no record at {record}.")
    at, damaged = 0, None
    with record.open("rb") as lines:
        for number, line in enumerate(lines, start=1):
            if damaged is not None:
                raise EpisodeFolderError(
                    [
                        f"{record} line {damaged} is not a JSON event, and only the last line of a record can be cut "
                        "short. The record is damaged and cannot be continued: start a new run directory."
                    ]
                )
            event = _event(line)
            if event is None:
                damaged = number
                continue
            yield event, EventInRecord(record, at, len(line.rstrip(b"\n")))
            at += len(line)


def _ready_for_more(record: Path) -> None:
    """Leave ``record`` ending right after its last event, so events can be added.

    A last line cut short is removed; a complete last event whose line end was
    not written yet has its line ended.
    """
    end = 0
    for _, place in _events(record):
        end = place.at + place.size + 1
    size = record.stat().st_size
    if end < size:
        with record.open("r+b") as written:
            written.truncate(end)
    elif end > size:
        with record.open("ab") as written:
            written.write(b"\n")


def _read_message(found: dict[str, Any], event: Mapping[str, Any], index: int, place: EventInRecord) -> None:
    if SAID in event:
        return  # a further message from the parent: the run takes it at its next go through ParentMessages
    found.update(
        path=event["episode"],
        parent_run=event.get("parent_run"),
        parent_go=event.get("parent_go"),
        message=event["message"],
        folder=event.get("folder"),
        settings=event.get("settings"),
    )


def _read_continued(found: dict[str, Any], event: Mapping[str, Any], index: int, place: EventInRecord) -> None:
    found["attempt"] += 1


def _read_go(found: dict[str, Any], event: Mapping[str, Any], index: int, place: EventInRecord) -> None:
    # A record written before goes were timed holds no seconds.
    found["goes"][event["go"]] = {"outcome": event["outcome"], "attempt": found["attempt"], "seconds": event.get("seconds")}


def _read_credit(found: dict[str, Any], event: Mapping[str, Any], index: int, place: EventInRecord) -> None:
    found["credits"][event["go"]] = (event["credit_before"], event["credit_after"])


def _read_decision(found: dict[str, Any], event: Mapping[str, Any], index: int, place: EventInRecord) -> None:
    """What the fit or stop event decided for its go, under the event's name."""
    kind = event["event"]
    found["decided"].setdefault(event["go"], {})[kind] = event[kind]


def _read_report(found: dict[str, Any], event: Mapping[str, Any], index: int, place: EventInRecord) -> None:
    found["finished_at"] = index
    found["reported"] = {key: event[key] for key in _RESULT}


def _read_failed(found: dict[str, Any], event: Mapping[str, Any], index: int, place: EventInRecord) -> None:
    found["failed_at"] = index
    found["failed"] = event["failed"]


def _read_tool_call(found: dict[str, Any], event: Mapping[str, Any], index: int, place: EventInRecord) -> None:
    """Where the call stands; what it holds stays in the record (``CallsInRecord``)."""
    event["tool"], event["arguments"]  # a call without them is a damaged one
    found["calls"].setdefault((event["go"], found["attempt"]), {})[event["call"]] = (place, None)
    if event.get("replayed"):
        found["replayed"].add((event["go"], found["attempt"], event["call"]))


def _read_tool_return(found: dict[str, Any], event: Mapping[str, Any], index: int, place: EventInRecord) -> None:
    """Attach what came back to its call, the one of that go, attempt and number."""
    calls = found["calls"].get((event["go"], found["attempt"]), {})
    if event["call"] in calls:
        calls[event["call"]] = (calls[event["call"]][0], place)
        if event.get("stops_the_run"):
            found["stopped"].add((event["go"], found["attempt"], event["call"]))


_READ: dict[str, Callable[[dict[str, Any], Mapping[str, Any], int, EventInRecord], None]] = {
    "message": _read_message,
    "continued": _read_continued,
    "go": _read_go,
    "credit": _read_credit,
    "fit": _read_decision,
    "stop": _read_decision,
    "report": _read_report,
    "failed": _read_failed,
    "tool_call": _read_tool_call,
    "tool_return": _read_tool_return,
}


def _read_back(events: Iterable[tuple[Mapping[str, Any], EventInRecord]]) -> list[RecordedRun]:
    """The runs the events describe, each with what it had made when the events end.

    A run resumed by a later process keeps its name, so its events from every
    process gather under it. An event that lacks what its kind holds is refused
    with EpisodeFolderError naming its line.
    """
    runs: dict[str, dict[str, Any]] = {}
    for index, (event, place) in enumerate(events):
        run = event.get("run")
        kind = event.get("event")
        if run not in runs:
            if kind != "message":
                continue  # a message refused, or a child that could not be started: no run was begun
            runs[run] = _started()
        if kind in _READ:
            try:
                _READ[kind](runs[run], event, index, place)
            except (KeyError, TypeError, AttributeError) as exc:
                raise EpisodeFolderError(
                    [
                        f"Line {index + 1} of the record is a {kind} event without what such an event holds "
                        f"({type(exc).__name__}: {exc}). The record is damaged and cannot be continued: start a new run directory."
                    ]
                ) from exc
    return [_recorded_run(run, found) for run, found in runs.items()]


def _started() -> dict[str, Any]:
    return {
        "attempt": 1,
        "goes": {},
        "credits": {},
        "decided": {},
        "calls": {},
        # The calls, by go, attempt and number, answered from the record, and those that raised a failure that stops the run.
        "replayed": set(),
        "stopped": set(),
        "finished_at": None,
        "reported": None,
        "failed_at": None,
        "failed": None,
    }


def _calls(found: Mapping[str, Any], go: int, attempt: int) -> CallsInRecord:
    """The calls one attempt at a go made, in the order it made them, left in the record."""
    made = found["calls"].get((go, attempt), {})
    return CallsInRecord([made[number] for number in sorted(made)])


@dataclass(frozen=True)
class _Made:
    """One call an attempt at a go made, with whether it was answered from the record and whether what it
    raised stops the run."""

    call: Mapping[str, Any]
    replayed: bool
    stopped: bool

    @property
    def live_return(self) -> bool:
        return "returned" in self.call and not self.replayed


def _attempt(found: Mapping[str, Any], go: int, attempt: int) -> list[_Made]:
    """The calls one attempt at a go made, in the order it made them, each with its marks."""
    made = []
    for call in _calls(found, go, attempt):
        key = (go, attempt, call["call"])
        made.append(_Made(call, key in found["replayed"], key in found["stopped"]))
    return made


def _same_call(one: Mapping[str, Any], other: Mapping[str, Any]) -> bool:
    return one["tool"] == other["tool"] and one["arguments"] == other["arguments"]


def _earlier_calls(attempts: Sequence[Sequence[_Made]]) -> list[Mapping[str, Any]]:
    """The returns a go made again is answered from: every call its cut-off attempts made live that came back
    with a return, in the order recorded. A call answered from the record is left out, since its return is
    already here once."""
    return [made.call for calls in attempts for made in calls if made.live_return]


def _never_came_back(attempts: Sequence[Sequence[_Made]]) -> list[dict[str, Any]]:
    """Each call the attempts made that never came back with a return, once, in the order made.

    A call that raised is one only when what it raised stops the run, and then
    it carries ``"raised"``. A call a later attempt made again live and that
    came back with a return then is left out: each such return covers one
    equal call of an earlier attempt.
    """
    pending: list[tuple[int, Mapping[str, Any]]] = []
    for place, calls in enumerate(attempts):
        for made in calls:
            if made.live_return:
                covered = next(
                    (index for index, (when, call) in enumerate(pending) if when < place and _same_call(call, made.call)),
                    None,
                )
                if covered is not None:
                    del pending[covered]
            elif "returned" not in made.call and ("raised" not in made.call or made.stopped):
                pending.append((place, made.call))
    never: list[dict[str, Any]] = []
    for _, call in pending:
        shown = {key: call[key] for key in ("tool", "library", "arguments", "raised") if key in call}
        if shown not in never:
            never.append(shown)
    return never


def _recorded_run(run: str, found: Mapping[str, Any]) -> RecordedRun:
    numbers = sorted(found["goes"])
    if numbers != list(range(1, len(numbers) + 1)):
        raise EpisodeFolderError(
            [
                f"The record of run {run} of {found['path']} holds goes {numbers}, not one after another from 1. "
                "The record is damaged and cannot be continued: start a new run directory."
            ]
        )
    goes = tuple(_handed(found, go) for go in numbers)
    entries = []
    for go in numbers:
        if go not in found["credits"]:
            break
        before, after = found["credits"][go]
        entries.append({"go": go, "credit_before": before, "credit_after": after, "outcome": goes[go - 1]["outcome"]})
    last = len(entries)
    pending = len(numbers) + 1
    attempts = [_attempt(found, go, attempt) for go, attempt in sorted(found["calls"]) if go == pending]
    return RecordedRun(
        run=run,
        path=found["path"],
        parent_run=found["parent_run"],
        parent_go=found["parent_go"],
        message=found["message"],
        folder=found["folder"],
        goes=goes,
        entries=tuple(entries),
        decided=frozenset(found["decided"].get(last, ())) if last else frozenset({"fit", "stop"}),
        finished_at=found["finished_at"],
        reported=found["reported"],
        failed_at=found["failed_at"],
        failed=found["failed"],
        earlier_calls=tuple(_earlier_calls(attempts)),
        interrupted=tuple(_never_came_back(attempts)),
        settings=found["settings"],
    )


def _handed(found: Mapping[str, Any], go: int) -> dict[str, Any]:
    """Go ``go`` as a parent is handed it, each part the record lacks None."""
    made = found["goes"][go]
    before, after = found["credits"].get(go, (None, None))
    decided = found["decided"].get(go, {})
    return {
        "go": go,
        "outcome": made["outcome"],
        "calls": _calls(found, go, made["attempt"]),
        "seconds": made["seconds"],
        "credit_before": before,
        "credit_after": after,
        "fit": decided.get("fit"),
        "stop": decided.get("stop"),
    }
