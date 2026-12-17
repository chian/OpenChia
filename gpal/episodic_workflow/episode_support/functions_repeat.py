"""Whether an Episode folder's six plain functions give the same answer when made again, and give what can be stored.

The runner works out the summary, the credit and the fit again from the
recorded outcomes whenever a run is continued, stores what they return, and
hands the same data to several of them. So ``read_from_parent``,
``internal_summary``, ``credit``, ``fit``, ``should_stop`` and
``final_to_parent`` must be plain functions of what they are handed: one that
reads the clock or a random number, keeps something in its module from one call
to the next, changes what it was handed, or returns what cannot be stored makes
a continued run differ from the run it continues. The designing Episode writes
these files and cannot run them; this is the test of it, built ahead of time,
for any folder.

It builds what the runner would hand each function along a run (the given read
from the message; the summary before any go and after each; the record up to
each go; the fit of each record) and calls each function on each input at once
again, on a separate copy, then once more after every other call, and finally
on its very first input after all of that. It also calls them where a run
always begins and a test written from the middle of a run misses: the summary
of no outcomes, its credit, the report from it, and the fit of the first go
alone. ``task.go`` is never called: it would ask a model.

``pieces_read`` already says, of ``internal_summary``, ``credit`` and
``final_to_parent``, that one raised, returned the wrong type or changed what
it was handed, and whether a report from the last summary has the runner's
shape; none of that is said again here. Of those three, an input on which the
function raised is said to be skipped, not found against it.
"""

from __future__ import annotations

import copy
import math
import reprlib
from dataclasses import dataclass
from typing import Any, Mapping, Optional, Sequence

from gpal.episodic_workflow.episode_support.pieces_read import CREDIT_FILE, REPORT_FILE, SUMMARY_FILE
from episode_runtime.episode_folder import EpisodeFolder, EpisodeFolderError
from episode_runtime.episode_folder_messages import message_problems, report_problems
from episode_runtime.episode_folder_run import _json, _number, check_fit

__all__ = ["FILES", "FUNCTIONS", "functions_repeat"]

READER_FILE = "messages/read_from_parent.py"
ESTIMATOR_FILE = "yield_estimator.py"
# The files whose functions are called, in the order a run calls them.
FILES = (READER_FILE, SUMMARY_FILE, CREDIT_FILE, ESTIMATOR_FILE, REPORT_FILE)

# Each function: the part of the folder that defines it, and its file.
FUNCTIONS = {
    "read_from_parent": ("read_from_parent", READER_FILE),
    "internal_summary": ("internal_summary", SUMMARY_FILE),
    "credit": ("credit", CREDIT_FILE),
    "fit": ("yield_estimator", ESTIMATOR_FILE),
    "should_stop": ("yield_estimator", ESTIMATOR_FILE),
    "final_to_parent": ("final_to_parent", REPORT_FILE),
}

# What pieces_read already says of these: that one raised, returned the wrong type or changed what it was handed.
_SAID_BY_PIECES_READ = frozenset({"internal_summary", "credit", "final_to_parent"})

# The arguments of the functions whose leaving what they were handed as it was is judged here, by name.
_HANDED = {
    "read_from_parent": ("message",),
    "fit": ("record", "settings"),
    "should_stop": ("fit_result", "settings"),
}

_NOUNS = {
    "read_from_parent": ("reading of the message", "readings of the message"),
    "internal_summary": ("summary", "summaries"),
    "credit": ("credit", "credits"),
    "fit": ("fit", "fits"),
    "should_stop": ("stop answer", "stop answers"),
    "final_to_parent": ("report", "reports"),
}

_LEFT_AS_HANDED = {
    READER_FILE: "it left the message as handed",
    ESTIMATOR_FILE: "it left its record, fit and settings as handed",
}

# The ways a call made again can differ from the first, and what each says about the function.
_AGAIN, _LATER, _LAST = "again", "later", "last"
_REPEATS = {
    _AGAIN: ("called again at once {label}", "something outside what it is handed changes its answer"),
    _LATER: (
        "called again {label}, after the other inputs and functions had been called",
        "it keeps something from one call to the next",
    ),
    _LAST: (
        "called once more {label}, its very first input, after all the other calls",
        "something kept in its module changes its answer",
    ),
}


class _Nothing:
    def __repr__(self) -> str:
        return "nothing"


# Where one side of a difference holds no piece at all.
_NOTHING = _Nothing()


@dataclass(frozen=True)
class _Came:
    """What one call gave: the words of what it raised, or what it returned."""

    raised: Optional[str]
    value: Any = None


@dataclass
class _Input:
    """One input of one function: what it is named by, and what it is handed, kept as it was before any call."""

    function: str
    label: str
    args: tuple
    first: Optional[_Came] = None
    compared: bool = False


def _error(exc: BaseException) -> str:
    return f"{type(exc).__name__}: {exc}"


def _shown(value: Any) -> str:
    try:
        return reprlib.repr(value)
    except Exception:  # a value the folder's code made, whose repr raises
        return f"a {type(value).__name__}"


def _kept(value: Any) -> Any:
    """A copy of what a call returned, so a function that hands back an object it later changes is not compared with
    itself; the value itself when the folder's code made something that cannot be copied."""
    try:
        return copy.deepcopy(value)
    except Exception:  # what the folder's code returned cannot be copied
        return value


def _clause(text: str) -> str:
    return text.strip().rstrip(".")


def _listed(words: Sequence[str]) -> str:
    words = list(words)
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + f" and {words[-1]}"


def _path_name(path: Sequence[str]) -> str:
    named = ""
    for part in path:
        named += part if part.startswith("[") or not named else f".{part}"
    return named


def _inside(value: Any) -> list[tuple[str, Any]]:
    if isinstance(value, dict):
        return [(str(key), inner) for key, inner in dict.items(value)]
    if isinstance(value, (list, tuple)):
        return [(f"[{index}]", inner) for index, inner in enumerate(value)]
    return []


def _equal(a: Any, b: Any) -> bool:
    if isinstance(a, float) and isinstance(b, float) and math.isnan(a) and math.isnan(b):
        return True
    try:
        return bool(a == b)
    except Exception:  # an object the folder's code made, whose comparison raises
        return False


def _difference(before: Any, after: Any) -> Optional[tuple[str, Any, Any]]:
    """The first path at which ``after`` differs from ``before``, with what each holds there; None when they are the same.

    Dicts are walked key by key (their order does not count, as it does not for the runner), lists and tuples item by
    item; a piece whose type differs differs, since the runner stores 1 and 1.0 apart. The walk keeps its own stack,
    so a deep or self-holding value ends it too.
    """
    waiting: list[tuple[tuple[str, ...], Any, Any]] = [((), before, after)]
    seen: set[tuple[int, int]] = set()
    while waiting:
        path, a, b = waiting.pop()
        if type(a) is not type(b):
            return _path_name(path), a, b
        if isinstance(a, (dict, list, tuple)):
            if (id(a), id(b)) in seen:
                continue
            seen.add((id(a), id(b)))
        if isinstance(a, dict):
            for key in a:
                if not dict.__contains__(b, key):
                    return _path_name(path + (str(key),)), dict.__getitem__(a, key), _NOTHING
            for key in b:
                if not dict.__contains__(a, key):
                    return _path_name(path + (str(key),)), _NOTHING, dict.__getitem__(b, key)
            waiting.extend(reversed([(path + (str(key),), dict.__getitem__(a, key), dict.__getitem__(b, key)) for key in a]))
        elif isinstance(a, (list, tuple)):
            if len(a) != len(b):
                return _path_name(path), a, b
            waiting.extend(reversed([(path + (f"[{index}]",), x, y) for index, (x, y) in enumerate(zip(a, b))]))
        elif not _equal(a, b):
            return _path_name(path), a, b
    return None


def _storage_words(value: Any, where: str) -> Optional[str]:
    """The runner's own words when it cannot store ``value``, which it stores as JSON; None when it can."""
    try:
        _json(value, where)
    except EpisodeFolderError as error:
        return " ".join(error.problems)
    except Exception as exc:  # what the folder's code made raised as it was written, or held itself too deep
        return f"{where} could not be written as JSON: {_error(exc)}."
    return None


def _not_storable(value: Any, where: str) -> Optional[str]:
    """The runner's words when ``value`` cannot be stored, with the path of the first piece that cannot; None when it can.

    The piece is found by the runner's own check, asked of each piece in turn going down; a container none of whose
    pieces fails is itself the piece (a key JSON cannot hold, or a container that holds itself).
    """
    words = _storage_words(value, where)
    if words is None:
        return None
    path: list[str] = []
    held, on_path = value, {id(value)}
    going_down = True
    while going_down:
        going_down = False
        for key, inner in _inside(held):
            if _storage_words(inner, where) is None:
                continue
            path.append(key)
            if isinstance(inner, (dict, list, tuple)) and id(inner) not in on_path:
                held = inner
                on_path.add(id(inner))
                going_down = True
            break
    at = _path_name(path) or "the whole of it"
    return f"{_clause(words)}; the first piece that cannot be stored is {at}"


class _Walk:
    """The calls of one folder's functions along one run, and what was found and skipped."""

    def __init__(self, folder: EpisodeFolder) -> None:
        self.folder = folder
        self.functions = {name: getattr(folder.parts[part], name) for name, (part, _) in FUNCTIONS.items()}
        self.inputs: list[_Input] = []
        self.calls = dict.fromkeys(FUNCTIONS, 0)
        # Per function and kind of finding, in the order found: the input it was found on, and the sentence.
        self.found: dict[tuple[str, str], list[tuple[str, str]]] = {}
        self.skipped: dict[str, list[str]] = {file: [] for file in FILES}

    def find(self, function: str, kind: str, label: str, sentence: str) -> None:
        entries = self.found.setdefault((function, kind), [])
        if all(seen != label for seen, _ in entries):
            entries.append((label, sentence))

    def skip(self, function: str, sentence: str) -> None:
        self.skipped[FUNCTIONS[function][1]].append(sentence)

    def call(self, given: _Input) -> _Came:
        function = given.function
        self.calls[function] += 1
        try:
            handed = copy.deepcopy(given.args)
            value = self.functions[function](*handed)
        except Exception as exc:  # the Episode's own code
            return _Came(_error(exc))
        for name, before, after in zip(_HANDED.get(function, ()), given.args, handed):
            differs = _difference(before, after)
            if differs is not None:
                at, was, now = differs
                self.find(
                    function,
                    "changed",
                    given.label,
                    f"{function} changed the {name} it was handed {given.label}: "
                    f"{f'at {at} ' if at else ''}it was {_shown(was)} and after the call {_shown(now)}",
                )
        return _Came(None, _kept(value))

    def first(self, function: str, label: str, args: tuple) -> _Came:
        """Call ``function`` on a new input, and at once again on a separate copy of it."""
        given = _Input(function, label, args)
        self.inputs.append(given)
        given.first = came = self.call(given)
        if came.raised is None:
            self.compare(given, self.call(given), _AGAIN)
        elif function in _SAID_BY_PIECES_READ:
            self.skip(function, f"{function} {label} was not compared, because it raised there")
        else:
            self.find(function, "raised", label, f"{function} raised {label}: {came.raised}")
        return came

    def compare(self, given: _Input, came: _Came, kind: str) -> None:
        given.compared = True
        if came.raised is not None:
            said = f"raised {came.raised} where it had returned {_shown(given.first.value)}"
        else:
            differs = _difference(given.first.value, came.value)
            if differs is None:
                return
            at, before, now = differs
            said = f"returned {_shown(now)} where it had returned {_shown(before)}{f' at {at}' if at else ''}"
        called, meaning = _REPEATS[kind]
        self.find(given.function, kind, given.label, f"{given.function}, {called.format(label=given.label)}, {said}: {meaning}")

    # --- along the run -------------------------------------------------------------------------------------------

    def run(self, message: dict, outcomes: list, numbers: list[int]) -> None:
        asked = list(message["asked"])
        came = self.first("read_from_parent", "on the message", (message,))
        given = came.value
        if came.raised is None and not isinstance(given, dict):
            self.find(
                "read_from_parent",
                "wrong",
                "on the message",
                f"read_from_parent returned {_shown(given)} on the message; it must return a dict",
            )
        if came.raised is not None or not isinstance(given, dict):
            for function in ("internal_summary", "credit", "fit", "should_stop", "final_to_parent"):
                self.skip(function, f"{function} was not called: read_from_parent gave no dict, and a run goes no further")
            return
        self.storable("read_from_parent", "on the message", given)

        def where(k: int) -> str:
            return "before any go" if k == 0 else f"after go {numbers[k - 1]}"

        settings = self.folder.settings
        summaries: list[Optional[dict]] = []
        credits: list[Optional[float]] = []
        # The first summary whose credit could not be read: no record from there on can be made.
        unread: Optional[int] = None
        said_unread = False
        for k in range(len(outcomes) + 1):
            summary = self.summary(given, outcomes[:k], f"the summary {where(k)}")
            summaries.append(summary)
            credits.append(self.credit(summary, f"on the summary {where(k)}"))
            if credits[-1] is None and unread is None:
                unread = k
            if k == 0:
                continue
            if unread is not None:
                if not said_unread:
                    said_unread = True
                    self.skip(
                        "fit",
                        f"fit was not called on the record up to go {numbers[k - 1]} or any later one, because the "
                        f"credit {where(unread)} could not be read",
                    )
                continue
            record = [
                {"go": numbers[i], "credit_before": credits[i], "credit_after": credits[i + 1], "outcome": outcomes[i]}
                for i in range(k)
            ]
            self.fit(record, settings, numbers[k - 1], first=k == 1)
        if not outcomes:
            self.skip(
                "fit",
                "fit and should_stop were not tried: no go was given, and the first record a run fits is that of go 1",
            )
        for k, summary in enumerate(summaries):
            self.report(summary, asked, f"on the summary {where(k)}", first=k == 0)

    def storable(self, function: str, label: str, value: Any) -> bool:
        words = _not_storable(value, f"what {function} returned {label}")
        if words is not None:
            self.find(function, "not_storable", label, words)
        return words is None

    def summary(self, given: dict, outcomes: list, named: str) -> Optional[dict]:
        came = self.first("internal_summary", f"making {named}", (given, outcomes))
        if came.raised is not None or not isinstance(came.value, dict):
            return None
        self.storable("internal_summary", f"making {named}", came.value)
        return came.value

    def credit(self, summary: Optional[dict], label: str) -> Optional[float]:
        if summary is None:
            self.skip("credit", f"credit was not called {label}: internal_summary made no dict there")
            return None
        came = self.first("credit", label, (summary,))
        return float(came.value) if came.raised is None and _number(came.value) else None

    def fit(self, record: list, settings: dict, number: int, *, first: bool) -> None:
        label = f"on the record up to go {number}"
        came = self.first("fit", label, (record, settings))
        if came.raised is not None or not self.storable("fit", label, came.value):
            return
        fit_result = _json(came.value, "fit")
        try:
            check_fit(fit_result, f"yield_estimator.py {label}")
        except EpisodeFolderError as error:
            self.find("fit", "wrong", label, _clause(" ".join(error.problems)))
            return
        if not fit_result["fitted"]:
            if first:
                self.skip(
                    "should_stop",
                    f"should_stop was not asked on the fit after go {number}: it was not fitted, and a run asks "
                    "should_stop only of a fitted one",
                )
            return
        label = f"on the fit after go {number}"
        came = self.first("should_stop", label, (fit_result, settings))
        if came.raised is None and not isinstance(came.value, bool):
            self.find(
                "should_stop",
                "wrong",
                label,
                f"yield_estimator.py {label}: should_stop returned {_shown(came.value)}; it must return True or False",
            )

    def report(self, summary: Optional[dict], asked: list[str], label: str, *, first: bool) -> None:
        if summary is None:
            self.skip("final_to_parent", f"final_to_parent was not called {label}: internal_summary made no dict there")
            return
        came = self.first("final_to_parent", label, (summary, list(asked)))
        if came.raised is not None or not isinstance(came.value, dict):
            return
        self.storable("final_to_parent", label, came.value)
        if not first:
            return  # pieces_read judges the report from the last summary
        try:
            problems = report_problems(self.folder, asked, came.value)
        except Exception as exc:  # a report the folder's code made, which the check could not even read
            problems = [f"The report could not be read: {_error(exc)}."]
        if problems:
            self.find(
                "final_to_parent",
                "report",
                label,
                f"final_to_parent {label}, where a run begins, made a report the runner refuses: "
                + _clause(" ".join(problems)),
            )

    # --- after the run -------------------------------------------------------------------------------------------

    def again_after_all(self) -> None:
        """Every input that returned, called once more in the order of the run, now that every other has been called."""
        for given in self.inputs:
            if given.first.raised is None:
                self.compare(given, self.call(given), _LATER)

    def once_more_on_first(self) -> None:
        for function in FUNCTIONS:
            given = next((each for each in self.inputs if each.function == function), None)
            if given is not None and given.first.raised is None:
                self.compare(given, self.call(given), _LAST)

    # --- what is returned ----------------------------------------------------------------------------------------

    def result(self) -> dict:
        findings: dict[str, list[str]] = {file: [] for file in FILES}
        for (function, _), entries in self.found.items():
            sentence = entries[0][1]
            if len(entries) > 1:
                sentence += f"; so too on {len(entries) - 1} more of its inputs"
            findings[FUNCTIONS[function][1]].append(sentence)
        compared = [function for function in FUNCTIONS if any(g.compared for g in self.inputs if g.function == function)]
        differed = {function for function, kind in self.found if kind in _REPEATS}
        same = [function for function in compared if function not in differed]
        return {
            "findings": findings,
            "skipped": {file: list(said) for file, said in self.skipped.items()},
            "calls": {
                function: {"calls": self.calls[function], "inputs": sum(g.function == function for g in self.inputs)}
                for function in FUNCTIONS
            },
            "repeats_share": len(same) / len(compared) if compared else None,
            "by_file": {file: self.sentence(file, findings[file]) for file in FILES},
        }

    def sentence(self, file: str, found: list[str]) -> str:
        skipped = "; ".join(self.skipped[file])
        if found:
            return f"{file}: " + "; ".join(found) + (f"; skipped: {skipped}" if skipped else "") + "."
        counts = []
        for function, (_, its_file) in FUNCTIONS.items():
            n = sum(g.function == function and g.compared for g in self.inputs)
            if its_file == file and n:
                counts.append((n, _NOUNS[function]))
        if not counts:
            return f"{file}: nothing was found, and nothing could be compared" + (f": {skipped}" if skipped else "") + "."
        verb = "was" if [n for n, _ in counts] == [1] else "were"
        said = f"{_listed([f'{n} {one if n == 1 else many}' for n, (one, many) in counts])} {verb} the same when made again"
        if file in _LEFT_AS_HANDED:
            said += f", and {_LEFT_AS_HANDED[file]}"
        return f"{file}: nothing was found: {said}" + (f"; skipped: {skipped}" if skipped else "") + "."


def functions_repeat(folder: EpisodeFolder, message: Mapping[str, Any], goes: Sequence[Mapping[str, Any]]) -> dict:
    """Whether ``folder``'s six plain functions answer the same when made again, and answer what a run can store.

    ``message`` is the message a parent sends it, ``{"settle", "for", "asked", "given"}``; ``goes`` are the goes of a
    run in the runner's shape (``{"go", "outcome", ...}``), real or scripted, and may be empty. A message the folder
    would refuse raises ValueError with the runner's words, since a run would call none of the functions; whatever the
    functions themselves do, this does not raise.

    Returns ``{"findings": {file: [sentence]}, "skipped": {file: [sentence]}, "calls": {function: {"calls",
    "inputs"}}, "repeats_share", "by_file": {file: sentence}}``, for the five files of ``FILES``. ``skipped`` says
    what could not be called or compared and why, which is not a finding; ``repeats_share`` is the share of the
    functions that could be compared whose every repeat was the same, None when none could be.
    """
    problems = message_problems(folder, message)
    if problems:
        raise ValueError(f"{folder.name} would refuse this message: " + " ".join(problems))
    message = _json(message, "the message")
    outcomes = [entry.get("outcome") if isinstance(entry, Mapping) else None for entry in goes]
    numbers = [
        entry["go"] if isinstance(entry, Mapping) and isinstance(entry.get("go"), int) else index + 1
        for index, entry in enumerate(goes)
    ]
    walk = _Walk(folder)
    walk.run(message, outcomes, numbers)
    walk.again_after_all()
    walk.once_more_on_first()
    return walk.result()
