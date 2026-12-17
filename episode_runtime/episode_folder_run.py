"""Running an Episode folder on OpenChia's method loop.

The folder supplies judgement; this module does the rest. Each go is a
``Leaf`` of an ordinary ``Episode``: making the go is its extraction and reading
credit afterwards is its result projection, so the record entry of the go is
the value the controller observes. The controller is the Episode's own
``fit`` and ``should_stop`` behind OpenChia's controller protocol, and its stop
is the only way a run ends: the source always offers another go, so the loop's
other endings never occur.

A go returns one dict, its outcome. It is either the Episode's own work with
the tools its ``episode.py`` binds, or the commissioning of children: a go that
returns ``"commission": [{"child": name, "request": ...}, ...]`` has the system,
as part of that same go, make each child's one message with ``msg_to_child``,
run every child named at once, each to its own stop, and read each report with
``read_from_child``. The recorded outcome is the returned dict without
``"commission"`` and with ``"commissioned"``: per child, ``"taken"`` (what
``read_from_child`` took) or ``"failed"`` (plain words naming the Episode, its
file where known, and what was seen). A child's run is one go of its parent:
nothing of it is left running when the go is over, and nothing passes between
the parent and the child while it runs. Credit is read, the record entry
appended, the estimator fitted and the stop rule applied after the whole go.
A child's load is released when its run has ended.

A commission entry may also bound its run, with ``"seconds"``, the time
given to it, ``"goes"``, the number of goes given to it, or both: the only run
ended from outside the Episode, for a parent that wants to see a few goes of a
child without the whole run (the designing Episode's try). The runner ends
such a run between its goes once either is reached (a go in progress
finishes, and the first go is always made), unless its own stop rule ended it
first. Its ``final_to_parent`` is still called on its summary as it stands;
its ``report`` event says ``"ended_by": "time_given"`` or ``"goes_given"``
with what was given and what was taken (``seconds_given`` and
``seconds_taken``, ``goes_given`` and ``goes_taken``, for each bound it
carried); and its entry under ``"commissioned"`` says the same
``"ended_by"``. Nothing gives a run a bound its commission does not carry: a
commission with neither runs the child to its own stop.

``children``, the third argument of ``go``, is information only: the names of
the child Episodes there are, the directory where this run may write new child
Episode folders, and the goes of a child's last run that has ended, whether it
reported or failed (``children.goes(name)``), or that run whole with the
message it was sent, its folder's hash and the settings it ran under
(``children.last_run(name)``). Goes are handed to a parent one entry per go,
in order: ``{"go", "outcome", "calls", "seconds", "credit_before",
"credit_after", "fit", "stop"}``, each call ``{"call", "tool", "library",
"arguments"}`` with ``"returned"`` or ``"raised"``, and beside ``"raised"``
``"rejected"``, the text a check refused, when what was raised carries it as
``rejected`` (a model's answer its Episode's check refused); goes and calls are counted
from 1. ``seconds`` is how long the go took, the runs of the children it
commissioned included, with no pause of a run that was cut off and continued in it
(a go made again is timed from the start of the attempt that made it); it is kept
out of the outcome, and each record entry ``fit`` and ``should_stop`` are given
holds it too, as ``"seconds"`` beside ``"go"``, ``"credit_before"``,
``"credit_after"`` and ``"outcome"`` (None for a go whose record lacks it), so
an estimator can read real time with no pause in it. ``library`` is the bound function's ``module.qualname`` only when the
bound function is the very object that name looks up, and None otherwise: a
function the Episode's own folder defines, or one that only carries a library
function's name, is not the library's. The one exception is the folder's own
copy of a library function in its support, named ``support.<module>.<name>``.

A child whose run fails by its own doing (its folder does not load, the message
it was sent or the report it sent is refused, its report or a go of it is nested
too deep for the system to copy when it is handed to the parent, one of its
parts answers in a form a run cannot take, or one of its own files raises) is
``"failed"`` in its parent's outcome and does not end its parent. A call a tool
cannot take, by its
signature, and a ``ValueError`` or ``TypeError`` a tool raises (Python's way of
saying the values it was called with are wrong, as a refused model answer is)
are the Episode's own doing too. Anything else a tool raises, such as a model
that cannot be reached, is a failure of what the run is supplied: it stops the
whole run and is raised as it was.

Supplies are things of the run, the same for every Episode in it:
``supplied(name)`` copies every dict, list, tuple, set and bytearray in what it
hands out and hands out anything that is not plain data as it is, so nothing
plain is shared between Episodes.

Every run gets its own ``Context`` whose boundary path is its parent's path.
Every event names the run it belongs to (``run``), and a run's first event
names the hash of its folder's own files (``folder``), the settings its
``fit`` and ``should_stop`` are given (``settings``), the keys of them its
folder's settings file replaced (``tuned``) and, for a child, the run and go
that commissioned it (``parent_run``, ``parent_go``). A ``go`` event holds
``seconds`` beside the outcome. The events are
``message`` (or ``continued``), ``message_refused``, ``tool_call`` (``go``,
``call``, ``tool``, ``library``, ``arguments``) when a tool is called and
``tool_return`` (``go``, ``call``, ``tool`` and ``returned`` or ``raised``,
with ``"stops_the_run": true`` when what was raised is a failure of what the
run is supplied) when it comes back, ``commission``, ``failed``, ``taken``,
``go``, ``credit``, ``fit``, ``stop`` and ``report``.

A tree cut off part-way is continued from those events, read back as
``RecordedRun`` values. No finished go is made again. A go that is made again
is answered from the record by what each call is: whenever the go makes a call
with the same tool and recorded arguments as a call the cut-off attempts made
live that came back with a return, and that return has not been used yet in
this attempt, the call is answered with it (equal calls in the order they were
recorded), and both events of the call are recorded again marked
``"replayed"``. Any other call is made live and changes nothing about which
later calls are answered. The go's summary holds, under ``"interrupted"``, the
calls earlier attempts made that never came back with a return: those with
nothing back, and those that raised a failure of what the run is supplied, with
``"raised"``. A child run the go had commissioned is taken as the record holds
it when it had reported or failed, resumed where it was when its folder is
unchanged, and otherwise started anew. A go made again records the time of the
attempt that completed. A resumed run given a time counts as already taken the
seconds of the goes the record holds for it, and one given goes counts those
goes as already made.
"""

from __future__ import annotations

import asyncio
import contextvars
import copy
import functools
import inspect
import itertools
import json
import math
import os
import sys
import time
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterator, Mapping, Optional, Sequence

from method_loop.episode import (
    ClosedRecord,
    Context,
    Episode,
    EpisodeGoal,
    EpisodeRecord,
    EpisodeRequest,
    EpisodeTree,
    Grain,
    Leaf,
    ResumeUnit,
)
from .episode_folder import EpisodeFolder, EpisodeFolderError, content_hash, folder_paths_in, load, release
from .episode_folder_messages import MessageRefused, ReportRefused, message_problems, report_problems

__all__ = [
    "CallsInRecord",
    "EventInRecord",
    "RecordedRun",
    "check_fit",
    "run_episode",
    "supplied",
]

_SUPPLIES: contextvars.ContextVar[Mapping[str, Any]] = contextvars.ContextVar("episode_folder_supplies")
_GRAIN_NAME = "episode"
# Set on an exception a tool raised, to the tool's name, when it is a failure of what the run is supplied.
_RAISED_BY_TOOL = "_raised_by_episode_tool"
# Where a call that raised keeps the text a check refused, when what was raised carries it under this name (as the
# library's refused model answer does): what the model said is then seen beside why it was refused.
_REJECTED = "rejected"
# What a tool raises when the values it was called with are wrong: the calling Episode's own doing.
_WRONG_CALL = (ValueError, TypeError)
# How many levels deep what a child hands its parent may be nested. Python copies one level with two calls,
# and a parent keeps what it takes inside its own outcomes and summaries, which are copied too, so this leaves
# room under the interpreter's recursion limit. It is a fixed number, so a run cut off and continued in another
# process judges the same report the same way.
_DEEPEST = 200
# How a run bounded by its commission says it was ended by that bound, which no stop of its own says.
_TIME_GIVEN = "time_given"
_GOES_GIVEN = "goes_given"
_ENDED_BY_BOUND = (_TIME_GIVEN, _GOES_GIVEN)


def _copied(value: Any) -> Any:
    """``value`` with every dict, list, tuple, set and bytearray in it copied; anything else is handed on as it is.

    Text, numbers, bytes and paths cannot be changed in place, and what is not
    plain data (a client, a connection) is meant to be the one thing of the
    run. A subclass of a container may carry behaviour of its own, so it is
    handed out as it is too.
    """
    if type(value) is dict:
        return {key: _copied(item) for key, item in value.items()}
    if type(value) in (list, tuple, set):
        return type(value)(_copied(item) for item in value)
    if type(value) is bytearray:
        return bytearray(value)
    return value


def supplied(name: str) -> Any:
    """The thing supplied to the run in progress under ``name``, with every container in it copied."""
    supplies = _SUPPLIES.get(None)
    if supplies is None:
        raise LookupError(f"Nothing is supplied: '{name}' was asked for outside a run of an Episode folder.")
    if name not in supplies:
        raise LookupError(f"Nothing is supplied under '{name}'; supplied are: {', '.join(sorted(supplies)) or 'none'}.")
    return _copied(supplies[name])


def _raised_in(exc: BaseException, folder: Path) -> Optional[tuple[str, int]]:
    """The file of ``folder``, and the line, where ``exc`` was raised in that folder's own files; None when it was not."""
    found = None
    trace = exc.__traceback__
    while trace is not None:
        file = Path(trace.tb_frame.f_code.co_filename)
        if file.is_relative_to(folder):
            found = (file.relative_to(folder).as_posix(), trace.tb_lineno)
        trace = trace.tb_next
    return found


def _failed(episode: str, file: Optional[str], seen: str) -> str:
    where = f" in {file}" if file else ""
    return f"The run of {episode} failed{where}: {seen}"


def _own_failure(run: "_Run", exc: Exception) -> Optional[tuple[Optional[str], str]]:
    """The file and plain words of ``exc`` as the failure of ``run``; None when it is not that Episode's doing."""
    if hasattr(exc, _RAISED_BY_TOOL):
        return None
    if isinstance(exc, ReportRefused):
        file = "messages/final_to_parent.py"
        return file, _failed(run.path, file, "its report was refused: " + " ".join(exc.problems))
    if isinstance(exc, MessageRefused):
        return None, _failed(run.path, None, "the message it was sent was refused: " + " ".join(exc.problems))
    raised = _raised_in(exc, run.folder.path)
    file = raised[0] if raised else None
    if isinstance(exc, EpisodeFolderError):
        return file, _failed(run.path, file, " ".join(exc.problems))
    if raised is None:
        return None, _failed(run.path, None, f"it raised {type(exc).__name__}: {exc}")
    return file, _failed(run.path, file, f"line {raised[1]} raised {type(exc).__name__}: {exc}")


def _signature(tool: Callable[..., Any]) -> Optional[inspect.Signature]:
    try:
        return inspect.signature(tool)
    except (TypeError, ValueError):  # some callables carry no signature to bind a call against
        return None


def _json(value: Any, where: str) -> Any:
    """A JSON copy of ``value``, so later changes by Episode code cannot alter what was recorded."""
    try:
        return json.loads(json.dumps(value, allow_nan=False))
    except (TypeError, ValueError) as exc:
        raise EpisodeFolderError([f"{where} is not JSON: {exc}."]) from exc


def _file_of(value: Any) -> Optional[str]:
    """The file that defines ``value``: its code's file, else its module's; None when there is none."""
    code = getattr(inspect.unwrap(value), "__code__", None) if callable(value) else None
    if code is not None:
        return code.co_filename
    module = sys.modules.get(getattr(value, "__module__", None) or "")
    return getattr(module, "__file__", None)


def _in_folder(file: Optional[str], folder: Path) -> Optional[str]:
    """``file`` as a dotted module path inside ``folder`` (``messages.read_from_child``); None when it is not in it."""
    if not file:
        return None
    inside = Path(os.path.realpath(file))
    root = Path(os.path.realpath(folder))
    if not inside.is_relative_to(root):
        return None
    return ".".join(inside.relative_to(root).with_suffix("").parts)


def _named(value: Any, folder: Path) -> str:
    """``module.qualname`` of a function, a class or what a callable instance is an instance of.

    What is defined in the Episode's own folder is named by its file inside the
    folder, not by the private module name a load gives it, so the name is the
    same in every load and every process.
    """
    target = value.func if isinstance(value, functools.partial) else value
    if not isinstance(getattr(target, "__qualname__", None), str):
        target = type(target)
    module = _in_folder(_file_of(target), folder) or target.__module__
    return f"{module}.{target.__qualname__}"


# The folder inside an Episode's folder that holds its own copies of library functions, one module each.
SUPPORT = "support"


def _held_at(module: str, qualname: str) -> Any:
    """What ``sys.modules[module]`` holds at the dotted ``qualname``; None when nothing is there."""
    held: Any = sys.modules.get(module)
    for name in qualname.split("."):
        if held is None:
            return None
        held = getattr(held, name, None)
    return held


def _support_copy_name(target: Any, folder: Path) -> Optional[str]:
    """``support.<module>.<name>`` for a function at the top of a module in the folder's own support, the very object
    that module holds under its name; None for anything else of the folder."""
    module, qualname = getattr(target, "__module__", None), getattr(target, "__qualname__", None)
    if not (isinstance(module, str) and isinstance(qualname, str)) or "." in qualname:
        return None
    written_in = getattr(getattr(target, "__code__", None), "co_filename", None)
    module_file = getattr(sys.modules.get(module), "__file__", None)
    place = _in_folder(module_file, folder)
    parts = place.split(".") if place else []
    if len(parts) != 2 or parts[0] != SUPPORT or _in_folder(written_in, folder) != place:
        return None
    return f"{place}.{qualname}" if _held_at(module, qualname) is target else None


def library_name(tool: Callable[..., Any], folder: Path) -> Optional[str]:
    """``module.qualname`` of the function bound as a tool, when it is the very object the library holds there.

    The name a function carries can be given to anything: functools.wraps around
    code the folder wrote, ``__module__`` and ``__qualname__`` set by hand, a
    class given a library function's name. So the name is looked up (the module
    in ``sys.modules``, then the qualified name inside it), and it is the
    library's only when that gives back the bound function itself, after taking
    a functools.partial's function. A function whose code or module is in the
    Episode's own folder is named only when it is the folder's own copy of a
    library function: defined at the top of ``support/<module>.py`` and the
    very object that module holds under its name, named
    ``support.<module>.<name>``, so its module's last name and its own name say
    which library function it is a copy of. None otherwise. The checks of a
    designed folder tell where a tool comes from by this same function.
    """
    target = tool.func if isinstance(tool, functools.partial) else tool
    written_in = getattr(getattr(target, "__code__", None), "co_filename", None)
    if any(_in_folder(file, folder) is not None for file in (_file_of(target), written_in)):
        return _support_copy_name(target, folder)
    module, qualname = getattr(target, "__module__", None), getattr(target, "__qualname__", None)
    if not (isinstance(module, str) and isinstance(qualname, str)):
        return None
    return f"{module}.{qualname}" if _held_at(module, qualname) is target else None


def _recordable(value: Any, folder: Path) -> Any:
    """``value`` as an event can hold it, reading the same in every process.

    JSON stays as it is. A callable is written as its qualified name; anything
    else JSON cannot hold is written as its repr, or as its type's name when its
    repr would only show where it sits in memory.
    """

    def written(item: Any) -> str:
        if callable(item):
            return _named(item, folder)
        if type(item).__repr__ is object.__repr__:
            return f"<{_named(type(item), folder)}>"
        return repr(item)

    try:
        return json.loads(json.dumps(value, default=written, allow_nan=False))
    except (TypeError, ValueError):
        return repr(value)


def _too_deep(what: str, value: Any) -> Optional[str]:
    """Plain words saying ``what`` is nested too deep for the system to hand it to a parent; None when it is not.

    The levels of dicts, lists and tuples are walked without recursion, and the
    walk ends at the first level past ``_DEEPEST``, so a value that holds itself
    ends it too.
    """
    waiting = [(value, 1)]
    while waiting:
        item, level = waiting.pop()
        if isinstance(item, dict):
            inside = item.values()
        elif isinstance(item, (list, tuple)):
            inside = item
        else:
            continue
        if level > _DEEPEST:
            return (
                f"{what} is nested more than {_DEEPEST} levels deep, too deep for the system to copy it when it "
                "is handed to the parent; write it a few levels deep."
            )
        waiting.extend((part, level + 1) for part in inside)
    return None


def _number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


@dataclass(frozen=True, slots=True)
class EventInRecord:
    """Where one event stands in the record file: what ``on_event`` gives back for an event it has written there, so
    the event can be left on disk and read when it is wanted."""

    record: Path
    at: int
    size: int

    def read(self) -> dict[str, Any]:
        with open(self.record, "rb") as written:
            written.seek(self.at)
            return json.loads(written.read(self.size).decode("utf-8"))


class CallsInRecord(Sequence[dict[str, Any]]):
    """The calls of a finished go, left in the record and read from it each time they are asked for.

    What a run's tools return adds up to far more than anything else it holds, the record has every word of it
    already, and only a parent ever reads it, once its child has ended. So a run keeps where its calls stand and not
    the calls. A copy (``copy.deepcopy``, which is how goes are handed to a parent) is the plain list of them.
    """

    def __init__(self, places: Sequence[tuple[EventInRecord, Optional[EventInRecord]]]) -> None:
        self._places = tuple(places)

    def __len__(self) -> int:
        return len(self._places)

    def __getitem__(self, index: Any) -> Any:
        if isinstance(index, slice):
            return [self._read(*places) for places in self._places[index]]
        return self._read(*self._places[index])

    def __iter__(self) -> Iterator[dict[str, Any]]:
        return (self._read(*places) for places in self._places)

    def __deepcopy__(self, memo: dict[int, Any]) -> list[dict[str, Any]]:
        return list(self)

    @staticmethod
    def _read(called: EventInRecord, came_back: Optional[EventInRecord]) -> dict[str, Any]:
        event = called.read()
        call = {"call": event["call"], "tool": event["tool"], "library": event.get("library"), "arguments": event["arguments"]}
        if came_back is not None:
            event = came_back.read()
            call.update({key: event[key] for key in ("returned", "raised", _REJECTED) if key in event})
        return call


@dataclass(frozen=True)
class RecordedRun:
    """One run of one Episode as the record of an earlier process that was cut off holds it.

    ``folder`` is the hash of the folder's own files its first event recorded,
    and ``settings`` the settings it recorded (None in a record from before
    runs recorded them). ``goes`` are the goes it made, in order, each as a
    parent is handed them; ``entries`` are the record entries
    of those whose credit was read (one fewer when the process ended between a
    go and its credit). ``decided`` names the decision events (``fit``,
    ``stop``) the events hold for its last entry. ``finished_at`` is where its
    report sits in the events and ``reported`` what it returned; both None when
    it did not report. ``failed_at`` and ``failed`` are where the event saying
    it failed sits and its words; both None when it did not fail.

    For the go after its last outcome, a go that had begun and has no outcome:
    ``earlier_calls`` are the calls its cut-off attempts made live that came
    back with a return, in the order they were recorded, each ``{"call",
    "tool", "library", "arguments", "returned"}``; and ``interrupted`` are the
    calls made in those attempts that never came back with a return, each
    ``{"tool", "library", "arguments"}`` once, with ``"raised"`` for one that
    raised a failure of what the run is supplied, leaving out one that a later
    attempt made again live and that came back with a return then.
    """

    run: str
    path: str
    parent_run: Optional[str]
    parent_go: Optional[int]
    message: Mapping[str, Any]
    folder: Optional[str]
    goes: tuple[Mapping[str, Any], ...]
    entries: tuple[Mapping[str, Any], ...]
    decided: frozenset[str]
    finished_at: Optional[int] = None
    reported: Optional[Mapping[str, Any]] = None
    failed_at: Optional[int] = None
    failed: Optional[str] = None
    earlier_calls: tuple[Mapping[str, Any], ...] = ()
    interrupted: tuple[Mapping[str, Any], ...] = ()
    settings: Optional[Mapping[str, Any]] = None

    @property
    def ended_at(self) -> Optional[int]:
        """Where the event that ended the run sits in the events; None when it has not ended."""
        return self.finished_at if self.finished_at is not None else self.failed_at


def _already_made(entry: Mapping[str, Any], what: str) -> dict[str, Any]:
    """A recorded go as a resumed run holds it: its own copy, but for calls left in the record."""
    if not isinstance(entry.get("calls"), CallsInRecord):
        return _json(entry, what)
    return {**_json({**entry, "calls": None}, what), "calls": entry["calls"]}


def _resumed(recorded: RecordedRun) -> dict[str, Any]:
    """What a ``_Run`` is given to resume ``recorded`` where it was."""
    return dict(
        goes_already_made=list(recorded.goes),
        kept_record=list(recorded.entries),
        decided=recorded.decided,
        ident=recorded.run,
        earlier_calls=recorded.earlier_calls,
        interrupted=recorded.interrupted,
    )


@dataclass(frozen=True)
class _Closed(ClosedRecord):
    value: Mapping[str, Any]

    def as_record(self) -> Mapping[str, Any]:
        return self.value


_DECIDED = frozenset({"fit", "stop"})


@dataclass(frozen=True)
class _Step:
    stop: bool


@dataclass(frozen=True)
class _State:
    stop: bool


class _OwnStopRule:
    """The Episode's ``fit`` and ``should_stop`` as an OpenChia controller.

    ``kept`` entries are replayed first when a run is resumed; their fit and
    stop decision were recorded when they were made, so only the decision after
    the last kept entry is computed again, and only the decision events the
    record lacks (not in ``decided``) are emitted.
    """

    epoch = "episode_folder"

    def __init__(self, run: "_Run", kept: int, decided: frozenset[str] = _DECIDED) -> None:
        self._run = run
        self._kept = kept
        self._decided = decided
        self._record: list[dict[str, Any]] = []
        self._stop = False

    def observe(self, unit_label: str, value: object, *, is_root: bool) -> _Step:
        self._record.append(value)
        replaying = len(self._record) <= self._kept
        if replaying and len(self._record) < self._kept:
            return _Step(stop=False)
        estimator = self._run.folder.parts["yield_estimator"]
        where = f"{self._run.path}: yield_estimator.py"
        handed = self._run.made[value["go"] - 1]
        fit_result = _json(estimator.fit(copy.deepcopy(self._record), copy.deepcopy(self._run.settings)), f"{where} fit")
        check_fit(fit_result, where)
        # A copy: should_stop is handed fit_result itself, and what it does to it is not what fit returned.
        handed["fit"] = copy.deepcopy(fit_result)
        if not (replaying and "fit" in self._decided):
            self._run.emit("fit", go=value["go"], fit=fit_result)
        stop = False
        if fit_result["fitted"]:
            stop = estimator.should_stop(fit_result, copy.deepcopy(self._run.settings))
            if not isinstance(stop, bool):
                raise EpisodeFolderError([f"{where}: should_stop returned {stop!r}; it must return True or False."])
            handed["stop"] = stop
            if not (replaying and "stop" in self._decided):
                self._run.emit("stop", go=value["go"], stop=stop)
        if not stop:
            # A run bounded by its commission is ended between its goes once a bound is reached. Only a controller
            # ends an Episode, so the bound is read here, after the Episode's own rule has said to go on.
            self._run.ended_by_bound = self._run._bound_reached(len(self._record))
            stop = self._run.ended_by_bound is not None
        self._stop = stop
        return _Step(stop=stop)

    def state(self) -> _State:
        return _State(stop=self._stop)


def check_fit(fit_result: Any, where: str) -> None:
    """Raise EpisodeFolderError naming ``where`` when ``fit_result`` is not what a run takes from fit."""
    if not isinstance(fit_result, dict) or not {"fitted", "expected_next_gain", "upper"} <= set(fit_result):
        raise EpisodeFolderError([f"{where}: fit must return a dict with fitted, expected_next_gain and upper."])
    if not isinstance(fit_result["fitted"], bool):
        raise EpisodeFolderError([f"{where}: fit returned fitted={fit_result['fitted']!r}; it must be True or False."])
    for key in ("expected_next_gain", "upper"):
        value = fit_result[key]
        if fit_result["fitted"] and not _number(value):
            raise EpisodeFolderError([f"{where}: fit is fitted but {key} is {value!r}; it must be a finite number."])
        if value is not None and not _number(value):
            raise EpisodeFolderError([f"{where}: fit returned {key}={value!r}; it must be a finite number or None."])


def _same(recorded: Any, value: Any) -> bool:
    """Whether ``value``, as it would be recorded, is what was recorded."""
    try:
        return json.loads(json.dumps(value, allow_nan=False)) == recorded
    except (TypeError, ValueError):
        return False


async def _each_to_its_end(tasks: list["asyncio.Future[Any]"]) -> list[Any]:
    """What each task gave, in order, once all have ended.

    When one raises, the others are cancelled and awaited before its exception
    is raised, so nothing is left running.
    """
    try:
        await asyncio.wait(tasks, return_when=asyncio.FIRST_EXCEPTION)
    finally:
        left = [task for task in tasks if not task.done()]
        for task in left:
            task.cancel()
        if left:
            await asyncio.gather(*left, return_exceptions=True)
    for task in tasks:
        if not task.cancelled() and task.exception() is not None:
            raise task.exception()
    return [task.result() for task in tasks]


class _Answers:
    """The returns of calls cut-off attempts at a go made live, each answering one equal call of the go made again.

    ``answer`` is asked once per call the go makes. It gives the first earlier
    call not used yet with the same tool and recorded arguments, and uses it
    up; None when there is none, and the call is made live. What came before a
    call does not matter: a call that is answered live leaves every later call
    to be matched as before, so a step that came back is never taken twice.
    """

    def __init__(self, earlier: Sequence[Mapping[str, Any]] = ()) -> None:
        self._unused = list(earlier)

    def answer(self, tool: str, arguments: Any) -> Optional[Mapping[str, Any]]:
        for index, earlier in enumerate(self._unused):
            if earlier["tool"] == tool and earlier["arguments"] == arguments:
                return self._unused.pop(index)
        return None


def _left_in_record(calls: list[Optional[dict[str, Any]]], places: Sequence[Sequence[Optional[EventInRecord]]]) -> Sequence[dict[str, Any]]:
    """A finished go's calls as its run keeps them: where they stand in the record, when every event of them was
    written there (a call already let go was); else the calls themselves."""
    written = all(call is None or (called is not None and (came_back is not None or not {"returned", "raised"} & set(call)))
                  for call, (called, came_back) in zip(calls, places))
    return CallsInRecord([(called, came_back) for called, came_back in places]) if written else copy.deepcopy(calls)


class _Children:
    """What a go is told of its child Episodes; it reaches none of them."""

    def __init__(self, run: "_Run") -> None:
        self._run = run
        # Per child, its last run that has ended, with what orders the ends: a run that ended in an earlier
        # process by where its last event sits in the record, one that ended here after all of those.
        self._last: dict[str, tuple[tuple[int, int], dict[str, Any]]] = {}
        self._ends_here = itertools.count()
        # A directory of this run's own, so a new run does not see what an earlier run left.
        self._folder = run.work_dir.joinpath(*run.path.split("/"), run.ident)
        for recorded in run.recorded:
            parent_path, _, name = recorded.path.rpartition("/")
            if (
                recorded.parent_run == run.ident
                and parent_path == run.path
                and recorded.ended_at is not None
                and recorded.parent_go is not None
                and recorded.parent_go <= run.made_before
            ):
                self._ended_before(name, recorded)

    @property
    def folder(self) -> Path:
        """The directory where this run may write new child Episode folders."""
        self._folder.mkdir(parents=True, exist_ok=True)
        return self._folder

    def _paths(self) -> dict[str, Path]:
        """Name to folder of the child Episodes, read again on every call."""
        found = dict(folder_paths_in(self._run.folder.path))
        for name, path in folder_paths_in(self._folder).items():
            if name in found and found[name].resolve() != path.resolve():
                raise EpisodeFolderError(
                    [f"{self._run.path} has two child Episodes named '{name}': {found[name]} and {path}."]
                )
            found[name] = path
        return found

    def names(self) -> list[str]:
        """The child Episodes there are: folders inside this Episode's own folder and inside ``folder``."""
        return sorted(self._paths())

    def goes(self, name: str) -> list[dict[str, Any]]:
        """The goes of the last run of the child ``name`` that has ended, whether it reported or failed.

        One entry per go, in order, counted from 1: ``{"go", "outcome", "calls",
        "seconds", "credit_before", "credit_after", "fit", "stop"}``.
        """
        if name not in self._last:
            raise LookupError(f"{self._run.path} has not run a child named '{name}' to its end in this run.")
        return copy.deepcopy(self._last[name][1]["goes"])

    def last_run(self, name: str) -> Optional[dict[str, Any]]:
        """The last run of the child ``name`` that has ended: ``{"run", "folder", "message", "settings", "goes"}``.

        ``folder`` is the hash of its folder's files when it ran, ``message``
        the message it was sent, ``settings`` what its ``fit`` and
        ``should_stop`` were given, and ``goes`` as ``goes(name)`` gives them.
        None when no run of that child has ended.
        """
        if name not in self._last:
            return None
        return copy.deepcopy(self._last[name][1])

    def _keep(self, name: str, order: tuple[int, int], run: dict[str, Any]) -> None:
        if name not in self._last or self._last[name][0] < order:
            self._last[name] = (order, run)

    def _ended_before(self, name: str, recorded: RecordedRun) -> None:
        run = {
            "run": recorded.run,
            "folder": recorded.folder,
            "message": copy.deepcopy(recorded.message),
            "settings": copy.deepcopy(recorded.settings),
            "goes": [dict(entry) for entry in recorded.goes],
        }
        self._keep(name, (0, recorded.ended_at), run)

    def _ended_now(self, name: str, ended: "_Run") -> None:
        run = {
            "run": ended.ident,
            "folder": ended.folder_hash,
            "message": ended.message,
            "settings": ended.shown_settings,
            "goes": [dict(entry) for entry in ended.made],
        }
        self._keep(name, (1, next(self._ends_here)), run)


@dataclass(frozen=True)
class _Commissioned:
    """One child named in a go's commission, with its message made, the recorded run it resumes, if any, and the
    bound given to its run: its time and its number of goes, each None when not given."""

    name: str
    request: Any
    message: Any
    path: Optional[Path]
    replay: Optional[RecordedRun]
    seconds: Optional[float] = None
    goes: Optional[int] = None


@dataclass(frozen=True)
class _Named:
    """One entry of a go's commission as it was checked: the child, the request and the bound given, if any."""

    child: str
    request: Any
    seconds: Optional[float]
    goes: Optional[int]

    def bound(self) -> dict[str, Any]:
        return {key: value for key, value in (("seconds", self.seconds), ("goes", self.goes)) if value is not None}


@dataclass(frozen=True)
class _Ended:
    """What came of one child named in a commission: its run (None when none was begun), its goes, and its
    result when it reported or the words of how it failed."""

    run: Optional[str]
    goes: list[Mapping[str, Any]]
    result: Optional[Mapping[str, Any]]
    failed: Optional[str]


class _Run:
    """One run of one Episode folder to its own stop."""

    def __init__(
        self,
        folder: EpisodeFolder,
        message: Any,
        *,
        work_dir: Path,
        on_event: Optional[Callable[[dict[str, Any]], Any]],
        path: str,
        run_id: str,
        parent: Optional["_Run"],
        goes_already_made: Sequence[Mapping[str, Any]] = (),
        kept_record: Optional[list[dict[str, Any]]] = None,
        decided: frozenset[str] = _DECIDED,
        ident: Optional[str] = None,
        earlier_calls: Sequence[Mapping[str, Any]] = (),
        interrupted: Sequence[Mapping[str, Any]] = (),
        origin: Optional[Mapping[str, Any]] = None,
        recorded: Sequence[RecordedRun] = (),
        seconds: Optional[float] = None,
        goes: Optional[int] = None,
    ) -> None:
        # A run resumed from the record keeps its name, and its message is already recorded.
        self.resumed = ident is not None
        self.received = False
        self.ident = ident or uuid.uuid4().hex
        self.origin = dict(origin or {})
        self.recorded = tuple(recorded)
        self.kept = 0
        self.folder = folder
        self.work_dir = Path(work_dir)
        self.on_event = on_event
        self.path = path
        self.run_id = run_id
        self.parent = parent
        # Given to fit and should_stop, and recorded as the run's first event says them.
        self.settings = folder.settings
        self.shown_settings = _recordable(self.settings, folder.path)
        self.folder_hash: Optional[str] = None
        # The time and the goes given to this run by the commission that started it, each None when not given; a
        # run given neither is ended only by its own stop. ended_by_bound names the bound that ended it, if one did.
        self.seconds_given = seconds
        self.goes_given = goes
        self.ended_by_bound: Optional[str] = None
        self._clock_started = 0.0
        # One entry per go made, as a parent is handed them: {"go", "outcome", "calls", "seconds", "credit_before",
        # "credit_after", "fit", "stop"}, the last four filled in as the go's credit is read and the estimator fitted.
        self.made = [_already_made(entry, f"{path}: a go already made") for entry in goes_already_made]
        self.made_before = len(self.made)
        self._kept_record = kept_record
        self._decided = decided
        # For the first go made here, which is the go a cut-off process had begun when there is one.
        self._answers = _Answers(_json(list(earlier_calls), f"{path}: the calls of a go cut off that came back"))
        self._interrupted = _json(list(interrupted), f"{path}: the calls of a go cut off that never came back")
        self._credited: Optional[int] = None
        self._replayed: set[str] = set()
        self.record: list[dict[str, Any]] = []
        self._sent = message
        self.summary: dict[str, Any] = {}
        self.children = _Children(self)

    @property
    def outcomes(self) -> list[dict[str, Any]]:
        return [entry["outcome"] for entry in self.made]

    def _receive(self) -> None:
        """Take the message: refused in plain words when it is not one this Episode can take, else read."""
        found = message_problems(self.folder, self._sent)
        if found:
            self.emit("message_refused", problems=found)
            raise MessageRefused(self.path, found)
        self.message = _json(self._sent, f"the message to {self.path}")
        self.asked = list(self.message["asked"])
        given = self.folder.parts["read_from_parent"].read_from_parent(copy.deepcopy(self.message))
        if not isinstance(given, dict):
            raise EpisodeFolderError([f"{self.path}: read_from_parent returned {given!r}; it must return a dict."])
        self.given = given
        self.received = True

    def emit(self, event: str, **fields: Any) -> Optional[EventInRecord]:
        return self.send({"event": event, "episode": self.path, "run": self.ident, **fields})

    def send(self, entry: dict[str, Any]) -> Optional[EventInRecord]:
        """Hand the event to ``on_event``; where it was written, when ``on_event`` says so."""
        if self.on_event is None:
            return None
        try:
            entry = json.loads(json.dumps(entry, allow_nan=False))
        except (TypeError, ValueError) as exc:
            raise EpisodeFolderError([f"{entry['episode']}: the {entry['event']} event is not JSON: {exc}."]) from exc
        written = self.on_event(entry)
        if inspect.isawaitable(written):
            raise TypeError("on_event must be a plain function; it is called from inside the controller step.")
        return written if isinstance(written, EventInRecord) else None

    def _tools(
        self, number: int, answers: _Answers, calls_made: list[Optional[dict[str, Any]]], places: list[list[Optional[EventInRecord]]]
    ) -> dict[str, Callable[..., Any]]:
        """The folder's tools as go ``number`` is handed them.

        A go calls every tool the same way, ``await tools["name"](...)``,
        whether the library function bound under that name is a plain function
        or an async one: an Episode binds a tool by name and does not have to
        know which it is. Each call is recorded when it is made and when it
        comes back, and entered in ``calls_made``, with where both events were
        written in ``places``; once both are written the call itself is let go
        (None in its place), so a go of many large calls holds none but those
        it is making. A call ``answers`` holds a
        return for is answered with it and not made. A call the tool cannot
        take raises as the Episode's own mistake; what a tool raises once
        called, other than a ValueError or TypeError, is marked as a failure of
        what the run is supplied, and its ``tool_return`` event says it stops
        the run, so a go made again after the cut is shown it.
        """
        calls = itertools.count(1)
        folder = self.folder.path

        def recorded(name: str, tool: Callable[..., Any]) -> Callable[..., Any]:
            signature = _signature(tool)
            library = library_name(tool, folder)

            @functools.wraps(tool)
            async def call(*args: Any, **kwargs: Any) -> Any:
                if signature is not None:
                    bound: dict[str, Any] = dict(signature.bind(*args, **kwargs).arguments)
                else:
                    bound = {"args": list(args), "kwargs": kwargs}
                arguments = _recordable(bound, folder)
                index = next(calls)
                made = {"call": index, "tool": name, "library": library, "arguments": arguments}
                calls_made.append(made)
                place: list[Optional[EventInRecord]] = [None, None]
                places.append(place)
                at = len(places) - 1

                def came_back(event: Optional[EventInRecord]) -> None:
                    place[1] = event
                    # A call nested too deep for a parent is kept for the check of that when the go ends.
                    if None not in place and (self.parent is None or not _too_deep("", (None, [made]))):
                        calls_made[at] = None

                earlier = answers.answer(name, arguments)
                said = dict(go=number, call=index, tool=name)
                if earlier is not None:
                    made["returned"] = earlier["returned"]
                    place[0] = self.emit("tool_call", **said, library=library, arguments=arguments, replayed=True)
                    came_back(self.emit("tool_return", **said, returned=made["returned"], replayed=True))
                    return copy.deepcopy(made["returned"])
                place[0] = self.emit("tool_call", **said, library=library, arguments=arguments)
                try:
                    returned = tool(*args, **kwargs)
                    if inspect.isawaitable(returned):
                        returned = await returned
                except Exception as exc:
                    made["raised"] = f"{type(exc).__name__}: {exc}"
                    rejected = getattr(exc, _REJECTED, None)
                    if isinstance(rejected, str) and rejected:
                        made[_REJECTED] = rejected
                    if not isinstance(exc, _WRONG_CALL) and not hasattr(exc, _RAISED_BY_TOOL):
                        setattr(exc, _RAISED_BY_TOOL, name)
                    stops = {"stops_the_run": True} if hasattr(exc, _RAISED_BY_TOOL) else {}
                    kept = {_REJECTED: made[_REJECTED]} if _REJECTED in made else {}
                    came_back(self.emit("tool_return", **said, raised=made["raised"], **kept, **stops))
                    raise
                made["returned"] = _recordable(returned, folder)
                came_back(self.emit("tool_return", **said, returned=made["returned"]))
                return returned

            return call

        return {name: recorded(name, tool) for name, tool in self.folder.parts["episode"].TOOLS.items()}

    def _summary(self, outcomes: list[dict[str, Any]]) -> dict[str, Any]:
        summary = self.folder.parts["internal_summary"].internal_summary(
            copy.deepcopy(self.given), copy.deepcopy(outcomes)
        )
        if not isinstance(summary, dict):
            raise EpisodeFolderError([f"{self.path}: internal_summary returned {summary!r}; it must return a dict."])
        return summary

    def _credit(self, outcomes: list[dict[str, Any]]) -> float:
        value = self.folder.parts["credit"].credit(self._summary(outcomes))
        if not _number(value):
            raise EpisodeFolderError([f"{self.path}: credit.py credit returned {value!r}; it must be a finite number."])
        return float(value)

    def _credit_after(self, before: float, outcomes: list[dict[str, Any]]) -> float:
        """The credit after a go: credit is for progress, so it is the best the folder's credit has been. A go
        whose result is worse than the best so far has made no progress and leaves the credit where it stood; a
        later go earns only by what it adds to that best. Whatever credit.py reads (the latest result, say), the
        credit recorded never falls, so a fall and a climb back are never read as gain."""

        return max(before, self._credit(outcomes))

    def _entries_already_made(self) -> list[dict[str, Any]]:
        outcomes = self.outcomes
        if self._kept_record is not None:
            # A go made whose credit was never read is entered now, not made again.
            entries = copy.deepcopy(self._kept_record)
            self._credited = len(entries)
            for count in range(len(entries) + 1, len(outcomes) + 1):
                before = entries[-1]["credit_after"] if entries else self._credit([])
                after = self._credit_after(before, outcomes[:count])
                entries.append({"go": count, "credit_before": before, "credit_after": after, "outcome": outcomes[count - 1]})
            return [{**entry, "seconds": self.made[entry["go"] - 1].get("seconds")} for entry in entries]
        credits = [self._credit([])]
        for count in range(1, len(outcomes) + 1):
            credits.append(self._credit_after(credits[-1], outcomes[:count]))
        return [
            {
                "go": index + 1,
                "credit_before": credits[index],
                "credit_after": credits[index + 1],
                "outcome": outcome,
                "seconds": self.made[index].get("seconds"),
            }
            for index, outcome in enumerate(outcomes)
        ]

    def _part(self, part: str) -> Callable[..., Any]:
        module = self.folder.parts.get(part)
        if module is None:
            raise EpisodeFolderError([f"{self.path}/messages/{part}.py is missing; it is needed to commission a child."])
        return getattr(module, part)

    def _commission_list(self, number: int, commission: Any) -> list[_Named]:
        """The children, requests and bounds given of a go's commission, or EpisodeFolderError saying how it is
        wrong."""
        where = f"{self.path}: task.py go {number}"
        shape = (
            'it must be a list of {"child": <name>, "request": <what msg_to_child makes the message from>}, '
            'each with "seconds": <a number above 0>, "goes": <a whole number above 0>, or both, beside them when '
            "the run is bounded"
        )
        if not isinstance(commission, list):
            raise EpisodeFolderError([f"{where} returned commission={commission!r}; {shape}."])
        named = []
        for index, item in enumerate(commission, start=1):
            if not (
                isinstance(item, dict)
                and {"child", "request"} <= set(item) <= {"child", "request", "seconds", "goes"}
                and isinstance(item["child"], str)
                and ("seconds" not in item or (_number(item["seconds"]) and item["seconds"] > 0))
                and ("goes" not in item or (type(item["goes"]) is int and item["goes"] > 0))
            ):
                raise EpisodeFolderError([f"{where}: commission entry {index} is {item!r}; {shape}."])
            request = _json(item["request"], f"{where}: the request of commission entry {index}")
            named.append(_Named(item["child"], request, item.get("seconds"), item.get("goes")))
        return named

    def _replay(self, name: str, number: int, message: Any) -> Optional[RecordedRun]:
        """The run an earlier process started for this commission, when the go is being made again."""
        path = f"{self.path}/{name}"
        for entry in self.recorded:
            if (
                entry.run not in self._replayed
                and entry.parent_run == self.ident
                and entry.parent_go == number
                and entry.path == path
                and _same(entry.message, message)
            ):
                self._replayed.add(entry.run)
                return entry
        return None

    async def _commission(self, number: int, commission: Any) -> list[dict[str, Any]]:
        """Run every child go ``number`` commissions, all at once, each to its own stop; what came of each."""
        named = self._commission_list(number, commission)
        self.emit(
            "commission",
            go=number,
            commission=[{"child": one.child, "request": one.request, **one.bound()} for one in named],
        )
        if not named:
            return []
        writer, reader = self._part("msg_to_child"), self._part("read_from_child")
        paths = self.children._paths()
        prepared = []
        for one in named:
            message = writer(one.child, copy.deepcopy(self.summary), copy.deepcopy(one.request))
            replay = self._replay(one.child, number, message)
            prepared.append(
                _Commissioned(one.child, one.request, message, paths.get(one.child), replay, one.seconds, one.goes)
            )
        ended = await _each_to_its_end(
            [asyncio.ensure_future(self._run_child(number, child, sorted(paths))) for child in prepared]
        )
        commissioned = []
        for child, came in zip(prepared, ended):
            entry: dict[str, Any] = {"child": child.name, "request": child.request}
            if came.failed is not None:
                entry["failed"] = came.failed
            else:
                taken = reader(
                    child.name, copy.deepcopy(came.result["report"]), copy.deepcopy(self.summary), copy.deepcopy(came.goes)
                )
                taken = _json(taken, f"{self.path}: what read_from_child took from '{child.name}'")
                self.emit("taken", go=number, child=child.name, child_run=came.run, taken=taken)
                entry["taken"] = taken
                if came.result["ended_by"] in _ENDED_BY_BOUND:
                    entry["ended_by"] = came.result["ended_by"]
            commissioned.append(entry)
        return commissioned

    async def _run_child(self, number: int, child: _Commissioned, names: list[str]) -> _Ended:
        """What came of the child: taken as the record holds it when its run had ended, else run to its end."""
        replay = child.replay
        if replay is not None and replay.ended_at is not None:
            self.children._ended_before(child.name, replay)
            return _Ended(replay.run, list(replay.goes), replay.reported, replay.failed)
        path = f"{self.path}/{child.name}"
        if child.path is None:
            seen = f"there is no child Episode named '{child.name}'; there are: {', '.join(names) or 'none'}."
            return _Ended(None, [], None, self._not_started(number, path, seen))
        try:
            folder = load(child.path)
        except EpisodeFolderError as error:
            return _Ended(None, [], None, self._not_started(number, path, "its folder does not load: " + " ".join(error.problems)))
        try:
            # A changed Episode is a new Episode: a run of the folder as it was is not resumed.
            if replay is not None and replay.folder != content_hash(child.path):
                replay = None
            run = _Run(
                folder,
                child.message,
                work_dir=self.work_dir,
                on_event=self.on_event,
                path=path,
                run_id=self.run_id,
                parent=self,
                origin={"parent_run": self.ident, "parent_go": number},
                recorded=self.recorded,
                seconds=child.seconds,
                goes=child.goes,
                **(_resumed(replay) if replay is not None else {}),
            )
            try:
                came = _Ended(run.ident, run.made, await run.run(), None)
            except Exception as exc:
                failure = _own_failure(run, exc)
                if failure is None:
                    raise
                file, words = failure
                run.emit("failed", parent_run=self.ident, parent_go=number, file=file, failed=words)
                came = _Ended(run.ident, run.made, None, words)
            # A run whose message was refused never began, as no record of it begins.
            if run.received:
                self.children._ended_now(child.name, run)
            return came
        finally:
            release(folder)

    def _not_started(self, number: int, path: str, seen: str) -> str:
        words = _failed(path, None, seen)
        self.send(
            {
                "event": "failed",
                "episode": path,
                "run": None,
                "parent_run": self.ident,
                "parent_go": number,
                "file": None,
                "failed": words,
            }
        )
        return words

    async def _make_go(self, number: int) -> dict[str, Any]:
        began = time.monotonic()
        self.summary = self._summary(self.outcomes)
        if self._interrupted:
            self.summary["interrupted"] = self._interrupted
        answers, self._answers, self._interrupted = self._answers, _Answers(), []
        calls_made: list[Optional[dict[str, Any]]] = []
        places: list[list[Optional[EventInRecord]]] = []
        task = self.folder.parts["task"]
        returned = await task.go(copy.deepcopy(self.summary), self._tools(number, answers, calls_made, places), self.children)
        where = f"{self.path}: task.py go {number}"
        if not isinstance(returned, dict):
            raise EpisodeFolderError([f"{where} returned {returned!r}; it must return a JSON dict."])
        if "commissioned" in returned:
            raise EpisodeFolderError(
                [f"{where} returned 'commissioned'; the system writes it from what the go names under 'commission'."]
            )
        outcome = _json({key: value for key, value in returned.items() if key != "commission"}, f"{where}: the outcome")
        if "commission" in returned:
            outcome["commissioned"] = await self._commission(number, returned["commission"])
        # A child's goes are handed to its parent, so they must be copyable as its report must.
        made = (outcome, calls_made)
        too_deep = _too_deep(f"Go {number}, its outcome with what its tools returned,", made) if self.parent is not None else None
        if too_deep:
            raise EpisodeFolderError([f"{where}: {too_deep}"])
        seconds = time.monotonic() - began
        self.made.append(
            {
                "go": number,
                "outcome": outcome,
                "calls": _left_in_record(calls_made, places),
                "seconds": seconds,
                "credit_before": None,
                "credit_after": None,
                "fit": None,
                "stop": None,
            }
        )
        self.emit("go", go=number, outcome=outcome, seconds=seconds)
        return outcome

    def _enter_record(self, number: int, outcome: dict[str, Any]) -> dict[str, Any]:
        before = self.record[-1]["credit_after"] if self.record else self._credit([])
        after = self._credit_after(before, self.outcomes)
        entry = {"go": number, "credit_before": before, "credit_after": after, "outcome": outcome, "seconds": self.made[number - 1].get("seconds")}
        self.record.append(entry)
        self.made[number - 1].update(credit_before=before, credit_after=after)
        self.emit("credit", go=number, credit_before=before, credit_after=after)
        return entry

    def _seconds_taken(self) -> float:
        return time.monotonic() - self._clock_started

    def _bound_reached(self, goes_made: int) -> Optional[str]:
        """The bound given to this run that is reached now, after ``goes_made`` goes, if any; never before its
        first go."""
        if not goes_made:
            return None
        if self.goes_given is not None and goes_made >= self.goes_given:
            return _GOES_GIVEN
        if self.seconds_given is not None and self._seconds_taken() >= self.seconds_given:
            return _TIME_GIVEN
        return None

    def _bound_shown(self) -> dict[str, Any]:
        """What was given and what was taken of each bound of a run its bound ended, for its report event."""
        if self.ended_by_bound is None:
            return {}
        shown: dict[str, Any] = {}
        if self.seconds_given is not None:
            shown.update(seconds_given=self.seconds_given, seconds_taken=self._seconds_taken())
        if self.goes_given is not None:
            shown.update(goes_given=self.goes_given, goes_taken=len(self.record))
        return shown

    def next(self, view) -> Optional[Leaf]:
        number = len(self.record) + 1
        return Leaf(
            unit=number,
            extract=self._make_go,
            result=self._enter_record,
            label=f"go {number}",
        )

    def _goal(self) -> EpisodeGoal:
        goal = self.folder.parts["goal"]
        objective = {"goal": goal.GOAL, "settle": self.message["settle"], "for": self.message["for"]}
        result_contract = {"result": goal.RESULT, "asked": self.asked}
        if self.parent is None:
            return EpisodeGoal.root(objective=objective, result_contract=result_contract)
        return EpisodeGoal.child(self.parent.goal, objective=objective, result_contract=result_contract)

    def _report(self, record: EpisodeRecord) -> _Closed:
        summary = self._summary(self.outcomes)
        report = self.folder.parts["final_to_parent"].final_to_parent(copy.deepcopy(summary), list(self.asked))
        found = report_problems(self.folder, self.asked, report)
        too_deep = _too_deep("The report", report) if self.parent is not None and not found else None
        if found or too_deep:
            raise ReportRefused(self.path, found or [too_deep])
        return _Closed(_json(report, f"{self.path}: the report"))

    async def run(self) -> dict[str, Any]:
        # A resumed run has already taken the time of the goes the record holds for it.
        self._clock_started = time.monotonic() - sum(entry["seconds"] or 0.0 for entry in self.made)
        self.folder_hash = content_hash(self.folder.path)
        self._receive()
        self.goal = self._goal()
        kept = self._entries_already_made()
        self.kept = len(kept)
        for entry in kept:
            self.made[entry["go"] - 1].update(credit_before=entry["credit_before"], credit_after=entry["credit_after"])
        first = dict(folder=self.folder_hash, settings=self.shown_settings, tuned=sorted(self.folder.tuned))
        if self.resumed:
            self.emit("continued", **first, goes_already_made=len(kept), **self.origin)
        else:
            self.emit("message", **first, message=self.message, **self.origin)
        newly_credited = kept[self._credited :] if self._credited is not None else []
        for entry in newly_credited:
            self.emit("credit", go=entry["go"], credit_before=entry["credit_before"], credit_after=entry["credit_after"])
        self.record = copy.deepcopy(kept)
        decided = frozenset() if newly_credited else self._decided
        rule = _OwnStopRule(self, kept=len(kept), decided=decided)
        grain = Grain(
            name=_GRAIN_NAME,
            unit="one go at the Episode's task",
            result="the Episode's report to its parent",
            controller=lambda scope: rule,
        )
        parent_path = tuple((_GRAIN_NAME, key) for key in self.path.split("/")[:-1])
        ctx = Context(tree=EpisodeTree.recursive(grain), run_id=self.run_id, boundary_path=parent_path)
        episode = Episode(
            grain=grain,
            key=self.path.rsplit("/", 1)[-1],
            source=self,
            request=EpisodeRequest(goal=self.goal, message=_Closed(self.message)),
            build_result=self._report,
            resume_units=tuple(ResumeUnit(label=f"go {entry['go']}", controller_input=entry) for entry in kept),
        )
        record = await episode.run_async(ctx)
        report = dict(episode.build_result(record).as_record())
        result = {
            "report": report,
            "credit": self.record[-1]["credit_after"],
            "goes": len(self.record),
            "ended_by": self.ended_by_bound or record.ended_by,
        }
        self.emit("report", asked=self.asked, **result, **self._bound_shown())
        return result


async def run_episode(
    folder: EpisodeFolder,
    message: Any,
    *,
    supplies: Mapping[str, Any],
    work_dir: str | Path,
    on_event: Optional[Callable[[dict[str, Any]], Any]] = None,
    recorded: Sequence[RecordedRun] = (),
) -> dict[str, Any]:
    """Run ``folder`` on ``message`` until its own stop rule ends it.

    Returns ``{"report", "credit", "goes", "ended_by"}``. ``supplies`` are the
    run's, the same for every Episode in it, and read with ``supplied``. Each
    run's ``children.folder`` lies under ``work_dir``. The load of each child
    is released when its run has ended; ``folder`` stays its caller's.

    ``recorded`` continues a whole tree that was cut off: the runs the record
    of an earlier process holds. The root resumes its recorded run; a go made
    again is answered from the calls its cut-off attempts made, and takes the
    child runs it had commissioned as the record holds them when they had
    ended, resumes them when their folders are unchanged and otherwise starts
    them anew. No finished go anywhere in the tree is made again, and a call
    that came back is answered from the record whenever the go makes it again.
    """
    recorded = tuple(recorded)
    root = next((entry for entry in recorded if entry.parent_run is None), None)
    resumed: dict[str, Any] = {}
    if root is not None:
        if root.path != folder.name:
            raise EpisodeFolderError(
                [
                    f"The recorded runs are of a tree rooted at '{root.path}', not '{folder.name}': "
                    "continue a record with the root it was begun by, or start a new run directory."
                ]
            )
        resumed = _resumed(root)
    token = _SUPPLIES.set(dict(supplies))
    try:
        run = _Run(
            folder,
            message,
            work_dir=Path(work_dir).absolute(),
            on_event=on_event,
            path=folder.name,
            run_id=folder.name,
            parent=None,
            recorded=recorded,
            **resumed,
        )
        return await run.run()
    finally:
        _SUPPLIES.reset(token)
