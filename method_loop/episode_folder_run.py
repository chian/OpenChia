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

``children``, the third argument of ``go``, is information only: the names of
the child Episodes there are, the directory where this run may write new child
Episode folders, and the outcomes of a child's last run, which has ended.

A child whose run fails by its own doing (its folder does not load, the message
it was sent or the report it sent is refused, one of its parts answers in a form
a run cannot take, or one of its own files raises) is ``"failed"`` in its
parent's outcome and does not end its parent. A call a tool cannot take, by its
signature, and a ``ValueError`` or ``TypeError`` a tool raises (Python's way of
saying the values it was called with are wrong, as a refused model answer is)
are the Episode's own doing too. Anything else a tool raises, such as a model
that cannot be reached, is a failure of what the run is supplied: it stops the
whole run and is raised as it was.

Supplies are things of the run, the same for every Episode in it:
``supplied(name)`` hands out a copy of anything that is plain data, so nothing
live is shared between Episodes.

Every run gets its own ``Context`` whose boundary path is its parent's path. Every event
names the run it belongs to (``run``), and a child's first event names the run
and go that commissioned it (``parent_run``, ``parent_go``). The events are
``message`` (or ``continued``), ``message_refused``, ``tool_call`` (``go``,
``call``, ``tool``, ``arguments``) when a tool is called and ``tool_return``
(``go``, ``call``, ``tool`` and ``returned`` or ``raised``) when it comes back,
``commission``, ``failed``, ``taken``, ``go``, ``credit``, ``fit``, ``stop`` and
``report``. A tree interrupted part-way is continued from those events, read
back as ``RecordedRun`` values: the system resumes each run where it was, a go
that is made again finds the child runs it commissioned before and resumes them
instead of starting them over, and a go made again after it had called tools
sees those calls in its summary under ``"interrupted"``.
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
import uuid
from dataclasses import dataclass
from pathlib import Path, PurePath
from typing import Any, Callable, Mapping, Optional, Sequence

from .episode import (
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
from .episode_folder import EpisodeFolder, EpisodeFolderError, folder_paths_in, load
from .episode_folder_messages import MessageRefused, ReportRefused, message_problems, report_problems

__all__ = [
    "RecordedRun",
    "check_fit",
    "run_episode",
    "supplied",
]

_SUPPLIES: contextvars.ContextVar[Mapping[str, Any]] = contextvars.ContextVar("episode_folder_supplies")
_GRAIN_NAME = "episode"
# Set on an exception a tool raised, to the tool's name, when it is a failure of what the run is supplied.
_RAISED_BY_TOOL = "_raised_by_episode_tool"
# What a tool raises when the values it was called with are wrong: the calling Episode's own doing.
_WRONG_CALL = (ValueError, TypeError)


def _plain(value: Any) -> bool:
    """Whether ``value`` is plain data: text, numbers, paths and None, in dicts, lists and tuples."""
    if value is None or isinstance(value, (str, int, float, bool, PurePath)):
        return True
    if isinstance(value, (list, tuple)):
        return all(_plain(item) for item in value)
    if isinstance(value, dict):
        return all(_plain(key) and _plain(item) for key, item in value.items())
    return False


def supplied(name: str) -> Any:
    """The thing supplied to the run in progress under ``name``; a copy when it is plain data."""
    supplies = _SUPPLIES.get(None)
    if supplies is None:
        raise LookupError(f"Nothing is supplied: '{name}' was asked for outside a run of an Episode folder.")
    if name not in supplies:
        raise LookupError(f"Nothing is supplied under '{name}'; supplied are: {', '.join(sorted(supplies)) or 'none'}.")
    value = supplies[name]
    return copy.deepcopy(value) if _plain(value) else value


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


def _recordable(value: Any) -> Any:
    """``value`` as an event can hold it: JSON, with anything JSON cannot hold written as its repr."""
    try:
        return json.loads(json.dumps(value, default=repr, allow_nan=False))
    except (TypeError, ValueError):
        return repr(value)


def _number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


@dataclass(frozen=True)
class RecordedRun:
    """One run of one Episode as the record of an earlier, interrupted process holds it.

    ``outcomes`` are the goes it made, in order; ``entries`` are the record
    entries of those whose credit was read (one fewer when the process ended
    between a go and its credit). ``decided`` names the decision events
    (``fit``, ``stop``) the events hold for its last entry. ``finished_at``
    orders the runs that reported (by where their report sits in the events);
    None when it did not report. ``interrupted`` are the tool calls recorded
    for the go after its last outcome, a go that had begun and has no outcome,
    in the order they were made: each ``{"tool", "arguments"}`` with
    ``"returned"`` or ``"raised"`` when that call came back.
    """

    run: str
    path: str
    parent_run: Optional[str]
    parent_go: Optional[int]
    message: Mapping[str, Any]
    outcomes: tuple[Mapping[str, Any], ...]
    entries: tuple[Mapping[str, Any], ...]
    decided: frozenset[str]
    finished_at: Optional[int]
    interrupted: tuple[Mapping[str, Any], ...] = ()


def _resumed(recorded: RecordedRun) -> dict[str, Any]:
    """What a ``_Run`` is given to resume ``recorded`` where it was."""
    return dict(
        goes_already_made=list(recorded.outcomes),
        kept_record=list(recorded.entries),
        decided=recorded.decided,
        ident=recorded.run,
        interrupted=[dict(call) for call in recorded.interrupted],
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
    requests_transition: bool = False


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
        fit_result = _json(estimator.fit(copy.deepcopy(self._record), copy.deepcopy(estimator.SETTINGS)), f"{where} fit")
        check_fit(fit_result, where)
        if not (replaying and "fit" in self._decided):
            self._run.emit("fit", go=value["go"], fit=fit_result)
        stop = False
        if fit_result["fitted"]:
            stop = estimator.should_stop(fit_result, copy.deepcopy(estimator.SETTINGS))
            if not isinstance(stop, bool):
                raise EpisodeFolderError([f"{where}: should_stop returned {stop!r}; it must return True or False."])
            if not (replaying and "stop" in self._decided):
                self._run.emit("stop", go=value["go"], stop=stop)
        self._stop = stop
        return _Step(stop=stop)

    def state(self) -> _State:
        return _State(stop=self._stop)

    def transitioned(self, epoch: str) -> "_OwnStopRule":
        raise RuntimeError("An Episode folder never changes epoch; its steps never request a transition.")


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


class _Children:
    """What a go is told of its child Episodes; it reaches none of them."""

    def __init__(self, run: "_Run") -> None:
        self._run = run
        # The outcomes of each child's last run.
        self._last: dict[str, list[dict[str, Any]]] = {}
        # A directory of this run's own, so a new run does not see what an earlier run left.
        self._folder = run.work_dir.joinpath(*run.path.split("/"), run.ident)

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
        """The outcomes of the last run of the child ``name``, which has ended."""
        if name not in self._last:
            recorded = self._recorded_last(name)
            if recorded is None:
                raise LookupError(f"{self._run.path} has not run a child named '{name}' in this run.")
            self._last[name] = recorded
        return copy.deepcopy(self._last[name])

    def _ended(self, name: str, outcomes: list[dict[str, Any]]) -> None:
        self._last[name] = outcomes

    def _recorded_last(self, name: str) -> Optional[list[dict[str, Any]]]:
        """The outcomes of the child's last run that an earlier process finished in goes of this run."""
        path = f"{self._run.path}/{name}"
        done = [
            entry
            for entry in self._run.recorded
            if entry.parent_run == self._run.ident
            and entry.path == path
            and entry.finished_at is not None
            and entry.parent_go is not None
            and entry.parent_go <= self._run.kept
        ]
        if not done:
            return None
        last = max(done, key=lambda entry: entry.finished_at)
        return [dict(outcome) for outcome in last.outcomes]


@dataclass(frozen=True)
class _Commissioned:
    """One child named in a go's commission, with its message made and the recorded run it resumes, if any."""

    name: str
    request: Any
    message: Any
    path: Optional[Path]
    replay: Optional[RecordedRun]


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
        goes_already_made=(),
        kept_record: Optional[list[dict[str, Any]]] = None,
        decided: frozenset[str] = _DECIDED,
        ident: Optional[str] = None,
        interrupted: Sequence[Mapping[str, Any]] = (),
        origin: Optional[Mapping[str, Any]] = None,
        recorded: Sequence[RecordedRun] = (),
    ) -> None:
        # A run resumed from the record keeps its name, and its message is already recorded.
        self.resumed = ident is not None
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
        self.outcomes = [_json(outcome, f"{path}: a go already made") for outcome in goes_already_made]
        self._kept_record = kept_record
        self._decided = decided
        self._interrupted = [dict(call) for call in interrupted]
        self._credited: Optional[int] = None
        self._replayed: set[str] = set()
        self.record: list[dict[str, Any]] = []
        self._sent = message
        self.summary: dict[str, Any] = {}
        self.children = _Children(self)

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

    def emit(self, event: str, **fields: Any) -> None:
        self.send({"event": event, "episode": self.path, "run": self.ident, **fields})

    def send(self, entry: dict[str, Any]) -> None:
        if self.on_event is None:
            return
        try:
            entry = json.loads(json.dumps(entry, allow_nan=False))
        except (TypeError, ValueError) as exc:
            raise EpisodeFolderError([f"{entry['episode']}: the {entry['event']} event is not JSON: {exc}."]) from exc
        if inspect.isawaitable(self.on_event(entry)):
            raise TypeError("on_event must be a plain function; it is called from inside the controller step.")

    def _tools(self, number: int) -> dict[str, Callable[..., Any]]:
        """The folder's tools as go ``number`` is handed them.

        A go calls every tool the same way, ``await tools["name"](...)``,
        whether the library function bound under that name is a plain function
        or an async one: an Episode binds a tool by name and does not have to
        know which it is. Each call is recorded when it is made and when it
        comes back. A call the tool cannot take raises as the Episode's own
        mistake; what a tool raises once called, other than a ValueError or
        TypeError, is marked as a failure of what the run is supplied.
        """
        calls = itertools.count(1)

        def recorded(name: str, tool: Callable[..., Any]) -> Callable[..., Any]:
            signature = _signature(tool)

            @functools.wraps(tool)
            async def call(*args: Any, **kwargs: Any) -> Any:
                if signature is not None:
                    arguments: dict[str, Any] = dict(signature.bind(*args, **kwargs).arguments)
                else:
                    arguments = {"args": list(args), "kwargs": kwargs}
                index = next(calls)
                self.emit("tool_call", go=number, call=index, tool=name, arguments=_recordable(arguments))
                try:
                    returned = tool(*args, **kwargs)
                    if inspect.isawaitable(returned):
                        returned = await returned
                except Exception as exc:
                    self._tool_raised(number, index, name, exc)
                    raise
                self.emit("tool_return", go=number, call=index, tool=name, returned=_recordable(returned))
                return returned

            return call

        return {name: recorded(name, tool) for name, tool in self.folder.parts["episode"].TOOLS.items()}

    def _tool_raised(self, number: int, index: int, name: str, exc: Exception) -> None:
        self.emit("tool_return", go=number, call=index, tool=name, raised=f"{type(exc).__name__}: {exc}")
        if not isinstance(exc, _WRONG_CALL) and not hasattr(exc, _RAISED_BY_TOOL):
            setattr(exc, _RAISED_BY_TOOL, name)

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

    def _entries_already_made(self) -> list[dict[str, Any]]:
        if self._kept_record is not None:
            # A go made whose credit was never read is entered now, not made again.
            entries = copy.deepcopy(self._kept_record)
            self._credited = len(entries)
            for count in range(len(entries) + 1, len(self.outcomes) + 1):
                before = entries[-1]["credit_after"] if entries else self._credit([])
                after = self._credit(self.outcomes[:count])
                entries.append(
                    {"go": count, "credit_before": before, "credit_after": after, "outcome": self.outcomes[count - 1]}
                )
            return entries
        credits = [self._credit(self.outcomes[:count]) for count in range(len(self.outcomes) + 1)]
        return [
            {"go": index + 1, "credit_before": credits[index], "credit_after": credits[index + 1], "outcome": outcome}
            for index, outcome in enumerate(self.outcomes)
        ]

    def _part(self, part: str) -> Callable[..., Any]:
        module = self.folder.parts.get(part)
        if module is None:
            raise EpisodeFolderError([f"{self.path}/messages/{part}.py is missing; it is needed to commission a child."])
        return getattr(module, part)

    def _commission_list(self, number: int, commission: Any) -> list[tuple[str, Any]]:
        """The children and requests of a go's commission, or EpisodeFolderError saying how it is wrong."""
        where = f"{self.path}: task.py go {number}"
        shape = 'it must be a list of {"child": <name>, "request": <what msg_to_child makes the message from>}'
        if not isinstance(commission, list):
            raise EpisodeFolderError([f"{where} returned commission={commission!r}; {shape}."])
        named = []
        for index, item in enumerate(commission, start=1):
            if not (isinstance(item, dict) and set(item) == {"child", "request"} and isinstance(item["child"], str)):
                raise EpisodeFolderError([f"{where}: commission entry {index} is {item!r}; {shape}."])
            named.append((item["child"], _json(item["request"], f"{where}: the request of commission entry {index}")))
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
        self.emit("commission", go=number, commission=[{"child": name, "request": request} for name, request in named])
        if not named:
            return []
        writer, reader = self._part("msg_to_child"), self._part("read_from_child")
        paths = self.children._paths()
        prepared = []
        for name, request in named:
            message = writer(name, copy.deepcopy(self.summary), copy.deepcopy(request))
            prepared.append(_Commissioned(name, request, message, paths.get(name), self._replay(name, number, message)))
        ended = await _each_to_its_end(
            [asyncio.ensure_future(self._run_child(number, child, sorted(paths))) for child in prepared]
        )
        commissioned = []
        for child, (run, came) in zip(prepared, ended):
            entry: dict[str, Any] = {"child": child.name, "request": child.request}
            if run is not None:
                self.children._ended(child.name, run.outcomes)
            if isinstance(came, str):
                entry["failed"] = came
            else:
                taken = reader(
                    child.name, copy.deepcopy(came["report"]), copy.deepcopy(self.summary), copy.deepcopy(run.outcomes)
                )
                taken = _json(taken, f"{self.path}: what read_from_child took from '{child.name}'")
                self.emit("taken", go=number, child=child.name, child_run=run.ident, taken=taken)
                entry["taken"] = taken
            commissioned.append(entry)
        return commissioned

    async def _run_child(
        self, number: int, child: _Commissioned, names: list[str]
    ) -> tuple[Optional["_Run"], dict[str, Any] | str]:
        """The child's run and its result, or the plain words of how it failed by its own doing."""
        path = f"{self.path}/{child.name}"
        if child.path is None:
            seen = f"there is no child Episode named '{child.name}'; there are: {', '.join(names) or 'none'}."
            return None, self._not_started(number, path, seen)
        try:
            folder = load(child.path)
        except EpisodeFolderError as error:
            return None, self._not_started(number, path, "its folder does not load: " + " ".join(error.problems))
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
            **(_resumed(child.replay) if child.replay is not None else {}),
        )
        try:
            return run, await run.run()
        except Exception as exc:
            failure = _own_failure(run, exc)
            if failure is None:
                raise
            file, words = failure
            run.emit("failed", parent_run=self.ident, parent_go=number, file=file, failed=words)
            return run, words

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
        self.summary = self._summary(self.outcomes)
        if self._interrupted:
            self.summary["interrupted"] = self._interrupted
            self._interrupted = []
        task = self.folder.parts["task"]
        returned = await task.go(copy.deepcopy(self.summary), self._tools(number), self.children)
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
        self.outcomes.append(outcome)
        self.emit("go", go=number, outcome=outcome)
        return outcome

    def _enter_record(self, number: int, outcome: dict[str, Any]) -> dict[str, Any]:
        before = self.record[-1]["credit_after"] if self.record else self._credit([])
        after = self._credit(self.outcomes)
        entry = {"go": number, "credit_before": before, "credit_after": after, "outcome": outcome}
        self.record.append(entry)
        self.emit("credit", go=number, credit_before=before, credit_after=after)
        return entry

    def next(self, view) -> Leaf:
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
        if found:
            raise ReportRefused(self.path, found)
        return _Closed(_json(report, f"{self.path}: the report"))

    async def run(self) -> dict[str, Any]:
        self._receive()
        self.goal = self._goal()
        kept = self._entries_already_made()
        self.kept = len(kept)
        if self.resumed:
            self.emit("continued", goes_already_made=len(kept), **self.origin)
        else:
            self.emit("message", message=self.message, **self.origin)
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
            "ended_by": record.ended_by,
        }
        self.emit("report", asked=self.asked, **result)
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
    run's ``children.folder`` lies under ``work_dir``.

    ``recorded`` resumes a whole tree that was interrupted: the runs the record
    of an earlier, interrupted process holds. The root resumes its recorded
    run, and a go made again finds the child runs it commissioned before and
    resumes them, so no finished go anywhere in the tree is made again.
    """
    recorded = tuple(recorded)
    root = next((entry for entry in recorded if entry.parent_run is None), None)
    resumed: dict[str, Any] = {}
    if root is not None:
        if root.path != folder.name:
            raise ValueError(f"The recorded runs are of a tree rooted at '{root.path}', not '{folder.name}'.")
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
