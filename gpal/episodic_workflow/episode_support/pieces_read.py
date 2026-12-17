"""What an Episode folder's message functions read against what they are handed, and whether its summary keeps each go.

An Episode folder is a chain of files that hand pieces to one another:
``internal_summary(given, outcomes)`` makes the summary, ``credit(summary)``
reads it, ``final_to_parent(summary, asked)`` makes the report from it, and the
next go is handed it. The designing Episode writes these files one a go and
cannot run them, and real records of the Episodes it built show the chain
broken where nothing looked: credit that stayed at 0 on every go, goes that did
real work included, because it read a piece no summary ever held; and goes that
looked at the same data or wrote the same file again and again, because the
summary carried nothing of what a go had already done. A general linter cannot
see this. Knowing what each file is for, this runs the folder's own pure
functions on the goes of a run (real ones, or the made-up ones a check holds)
and says exactly which pieces each function reads that it was never handed, and
whether the summary remembers what each go did. ``task.go`` is not called: it
would ask a model.

Each function is handed a mapping that records every piece read from it, at any
depth: a ``dict`` subclass, so code that tests ``isinstance(x, dict)`` behaves
as on a plain dict. ``[...]``, ``.get`` (with a default or without), ``in``,
``pop`` and ``setdefault`` are a read of that piece; iteration, ``keys``,
``items``, ``values``, ``len``, equality, ``repr``, ``copy``, ``json.dumps``
and ``copy.deepcopy`` are a read of the whole mapping. A piece is named by its
path: ``findings.Arabidopsis thaliana.status``, or ``evidence[].lines`` for a
piece of a dict that stands in a list. Every call is handed its own deep copy,
so a function that changes what it is handed changes nothing the next call
sees; that it changed it is a finding.

How a piece was looked for is kept too: read outright (``[...]``), read with
a fallback (``.get``, ``pop`` with a default, ``setdefault``) or asked whether
it is there (``in``). A parent's message may carry a piece only sometimes, so a
piece of ``given`` that was absent is a fault only when it was read outright;
looked for with a fallback or asked about, it is listed as optional and absent.
For the summary the way makes no such difference: a credit that reads
``summary.get("total_hits")`` where no summary ever holds it cannot move.

What the outcomes held that ``internal_summary`` dropped is decided from what
came back as well as from what was read: a piece is kept when it was read by
name, when the whole outcome was read as one, or when the outcome, or the
piece's own value, stands in the summary that came back (a summary may carry
outcomes through without reading them). Only a non-empty dict or list, or text
of TRACE_CHARS characters or more, counts by standing there; a number or a
short word would stand there by chance.

A go remembered is one whose summary after it holds a trace of a step it took:
the step's telling argument (the text of a command, the path of a file tool,
the pattern of a search) or a run of TRACE_CHARS characters copied from what
the tools returned, looked for in the summary written as JSON text with runs of
white space counted as one. A step is a library call that came back; asking
the model is not one (it chooses the step), and neither is reading the clock.
"""

from __future__ import annotations

import copy
import json
import math
import re
import reprlib
from types import SimpleNamespace
from typing import Any, Callable, Mapping, Sequence

from gpal.episodic_workflow.episode_support.clock import now
from gpal.episodic_workflow.episode_support.file_tools import patch_file, read_file, search_files, write_file
from gpal.episodic_workflow.episode_support.library_copies import key_of, tool_key
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.printed_numbers import commands_of
from episode_runtime.episode_folder import EpisodeFolder
from episode_runtime.episode_folder_messages import report_problems

__all__ = ["FILES", "TRACE_CHARS", "pieces_read", "pieces_read_of_folder"]

SUMMARY_FILE = "messages/internal_summary.py"
CREDIT_FILE = "credit.py"
REPORT_FILE = "messages/final_to_parent.py"
# The files whose job the findings are grouped under, in the order a summary travels.
FILES = (SUMMARY_FILE, CREDIT_FILE, REPORT_FILE)

# The shortest run copied from what the tools returned that counts as a trace of the step in the summary: long
# enough that it is not met by chance in any text.
TRACE_CHARS = 20

# How a piece inside a list is named in a path.
_IN_A_LIST = "[]"

# The longest a step is quoted in a sentence.
_QUOTED = 80


def _library(function: Callable[..., Any]) -> str:
    """The key a library function is known by in a record, wherever the copy a folder binds stands."""
    return key_of(function)


# Library calls that are not a step: asking the model chooses the step, and reading the clock takes none.
_NOT_A_STEP = frozenset({_library(ask_model), _library(now)})

# Of each file tool: what it did in words, and the argument that tells which step it was.
_FILE_STEPS = {
    _library(read_file): ("read", "path"),
    _library(write_file): ("wrote", "path"),
    _library(patch_file): ("patched", "path"),
    _library(search_files): ("searched for", "pattern"),
}


# How a piece was looked for: read outright (``[...]``, which fails when it is absent), read with a fallback (``.get``,
# ``pop`` with a default, ``setdefault``), or asked whether it is there (``in``).
OUTRIGHT, FALLBACK, ASKED = "outright", "fallback", "asked"


class _Reads:
    """The paths read from the mappings handed to one function: by piece, each by how it was looked for, and whole."""

    def __init__(self) -> None:
        self.pieces: set[tuple[str, ...]] = set()
        self.how: dict[str, set[tuple[str, ...]]] = {OUTRIGHT: set(), FALLBACK: set(), ASKED: set()}
        self.whole: set[tuple[str, ...]] = set()


class _Recording(dict):
    """A dict that notes every piece read from it under its path, and behaves otherwise as the dict it holds."""

    __slots__ = ("_at", "_reads")

    def _piece(self, key: Any, how: str) -> None:
        path = self._at + (str(key),)
        self._reads.pieces.add(path)
        self._reads.how[how].add(path)

    def _all(self) -> None:
        self._reads.whole.add(self._at)

    def __getitem__(self, key):
        self._piece(key, OUTRIGHT)
        return dict.__getitem__(self, key)

    def get(self, key, default=None):
        self._piece(key, FALLBACK)
        return dict.get(self, key, default)

    def __contains__(self, key):
        self._piece(key, ASKED)
        return dict.__contains__(self, key)

    def pop(self, key, *default):
        self._piece(key, FALLBACK if default else OUTRIGHT)
        return dict.pop(self, key, *default)

    def setdefault(self, key, default=None):
        self._piece(key, FALLBACK)
        return dict.setdefault(self, key, default)

    # Overriding __iter__ also sends dict(x), {**x} and x | y through keys() and [...], so they are noted too.
    def __iter__(self):
        self._all()
        return dict.__iter__(self)

    def __reversed__(self):
        self._all()
        return dict.__reversed__(self)

    def keys(self):
        self._all()
        return dict.keys(self)

    def values(self):
        self._all()
        return dict.values(self)

    def items(self):
        self._all()
        return dict.items(self)

    def popitem(self):
        self._all()
        return dict.popitem(self)

    def __len__(self):
        self._all()
        return dict.__len__(self)

    def __eq__(self, other):
        self._all()
        return dict.__eq__(self, other)

    def __ne__(self, other):
        self._all()
        return dict.__ne__(self, other)

    def __repr__(self):
        self._all()
        return dict.__repr__(self)

    def __copy__(self):
        self._all()
        return dict(dict.items(self))

    copy = __copy__

    def __deepcopy__(self, memo):
        self._all()
        return copy.deepcopy(_unwrapped(self), memo)


def _wrapped(value: Any, at: tuple[str, ...], reads: _Reads) -> Any:
    """``value`` with every dict in it, at any depth, made a recording one that notes into ``reads``."""
    if isinstance(value, dict):
        held = _Recording({key: _wrapped(inner, at + (str(key),), reads) for key, inner in value.items()})
        held._at, held._reads = at, reads
        return held
    if isinstance(value, list):
        return [_wrapped(inner, at + (_IN_A_LIST,), reads) for inner in value]
    if isinstance(value, tuple):
        return tuple(_wrapped(inner, at + (_IN_A_LIST,), reads) for inner in value)
    return value


def _unwrapped(value: Any) -> Any:
    """``value`` with every dict in it a plain dict, read without noting anything."""
    if isinstance(value, dict):
        return {key: _unwrapped(inner) for key, inner in dict.items(value)}
    if isinstance(value, list):
        return [_unwrapped(inner) for inner in list.__iter__(value)]
    if isinstance(value, tuple):
        return tuple(_unwrapped(inner) for inner in tuple.__iter__(value))
    return value


def _handed(value: Any, reads: _Reads) -> Any:
    return _wrapped(copy.deepcopy(value), (), reads)


def _how_read(reads: _Reads) -> dict[str, list[str]]:
    """The pieces read outright, with a fallback, and only asked about."""
    return {
        "read_outright": _names(reads.how[OUTRIGHT]),
        "read_with_fallback": _names(reads.how[FALLBACK]),
        "asked_whether_held": _names(reads.how[ASKED]),
    }


def _held(value: Any, at: tuple[str, ...] = ()) -> set[tuple[str, ...]]:
    """The path of every piece ``value`` holds."""
    found: set[tuple[str, ...]] = set()
    if isinstance(value, dict):
        for key, inner in value.items():
            path = at + (str(key),)
            found.add(path)
            found |= _held(inner, path)
    elif isinstance(value, (list, tuple)):
        for inner in value:
            found |= _held(inner, at + (_IN_A_LIST,))
    return found


def _name(path: tuple[str, ...]) -> str:
    named = ""
    for part in path:
        named += part if part == _IN_A_LIST or not named else f".{part}"
    return named


def _names(paths: set[tuple[str, ...]]) -> list[str]:
    return sorted(_name(path) for path in paths)


def _text(value: Any) -> str:
    """``value`` as JSON text, keys in order where they can be; its repr when it is not JSON."""
    for sort_keys in (True, False):
        try:
            return json.dumps(value, sort_keys=sort_keys, ensure_ascii=False, default=repr)
        except Exception:  # keys that cannot be ordered, or a value the folder's code made that cannot be written
            continue
    return _shown(value)


def _changed(handed: Any, text: str) -> bool:
    """Whether what a function was handed is no longer what ``text`` writes; a change that cannot even be read back
    (a mapping made to hold itself) is a change."""
    try:
        return _text(_unwrapped(handed)) != text
    except RecursionError:
        return True


def _shown(value: Any) -> str:
    try:
        return reprlib.repr(value)
    except Exception:  # a value the folder's code made, whose repr raises
        return f"a {type(value).__name__}"


def _error(exc: BaseException) -> str:
    return f"{type(exc).__name__}: {exc}"


def _copied(value: Any) -> tuple[Any, str | None]:
    """A plain deep copy of what a folder's function returned, or why none could be made."""
    try:
        return copy.deepcopy(_unwrapped(value)), None
    except Exception as exc:  # what the folder's code returned cannot be copied: a finding against it
        return None, _error(exc)


def _finite(value: Any) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    return isinstance(value, int) or math.isfinite(value)


def _listed(words: Sequence[str]) -> str:
    words = list(words)
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + f" and {words[-1]}"


def _quoted(text: str) -> str:
    flat = " ".join(text.split())
    return flat if len(flat) <= _QUOTED else flat[: _QUOTED - 3] + "..."


# --- the summaries -------------------------------------------------------------------------------------------------


def _long_values(value: Any, containers: set[str], texts: set[str]) -> None:
    """Every value in ``value`` that cannot equal a piece by chance: a non-empty dict or list (as its JSON text), or
    text of at least TRACE_CHARS characters."""
    if isinstance(value, dict):
        if value:
            containers.add(_text(value))
        for inner in value.values():
            _long_values(inner, containers, texts)
    elif isinstance(value, (list, tuple)):
        if value:
            containers.add(_text(list(value)))
        for inner in value:
            _long_values(inner, containers, texts)
    elif isinstance(value, str) and len(value) >= TRACE_CHARS:
        texts.add(value)


def _kept_pieces(outcome: Any, containers: set[str], texts: set[str]) -> set[tuple[str, ...]]:
    """The pieces of ``outcome`` that stand in a summary which came back, whose long values are ``containers`` and
    ``texts``: the outcome whole, or a piece whose own value does. A short value (a number, a word) is never counted,
    since it would stand there by chance."""

    def stands(value: Any) -> bool:
        if isinstance(value, (dict, list, tuple)):
            return bool(value) and _text(list(value) if isinstance(value, tuple) else value) in containers
        return isinstance(value, str) and len(value) >= TRACE_CHARS and value in texts

    def walk(value: Any, at: tuple[str, ...]) -> set[tuple[str, ...]]:
        found: set[tuple[str, ...]] = set()
        pieces = (
            [(at + (str(key),), inner) for key, inner in value.items()]
            if isinstance(value, dict)
            else [(at + (_IN_A_LIST,), inner) for inner in value]
            if isinstance(value, (list, tuple))
            else []
        )
        for path, inner in pieces:
            found |= {path} | _held(inner, path) if stands(inner) else walk(inner, path)
        return found

    return _held(outcome) if stands(outcome) else walk(outcome, ())


def _covered(path: tuple[str, ...], read: set[tuple[str, ...]]) -> bool:
    """Whether a piece was read: by its own name, or as part of a piece read by name or read whole, whose value then
    went on with it."""
    return any(path[:end] in read for end in range(len(path) + 1))


def _never_read(held: set[tuple[str, ...]], read: set[tuple[str, ...]]) -> set[tuple[str, ...]]:
    """The pieces held that were never read, each named once: a piece inside one never read is not named again."""
    dropped = {path for path in held if not _covered(path, read)}
    return {path for path in dropped if not any(path[:end] in dropped for end in range(1, len(path)))}


def _summaries(internal_summary, given: dict, outcomes: list) -> tuple[list[dict | None], dict]:
    """The summary on the first k outcomes, for k = 0..n (None where none was made), and the findings of
    ``internal_summary``."""
    given_reads, outcome_reads = _Reads(), _Reads()
    given_text = _text(given)
    findings: dict[str, Any] = {"raised": [], "not_a_dict": [], "not_copied": [], "changed_what_it_was_handed": []}
    summaries: list[dict | None] = []
    # The pieces of an outcome that stand in a summary which came back, read by name or not.
    kept: set[tuple[str, ...]] = set()
    for k in range(len(outcomes) + 1):
        handed_given = _handed(given, given_reads)
        handed_outcomes = [_handed(outcome, outcome_reads) for outcome in outcomes[:k]]
        try:
            summary = internal_summary(handed_given, handed_outcomes)
        except Exception as exc:  # the Episode's own code: a finding against it
            findings["raised"].append({"outcomes": k, "error": _error(exc)})
            summaries.append(None)
            continue
        if _changed(handed_given, given_text) or _changed(handed_outcomes, _text(outcomes[:k])):
            findings["changed_what_it_was_handed"].append(k)
        if not isinstance(summary, dict):
            findings["not_a_dict"].append({"outcomes": k, "returned": _shown(summary)})
            summaries.append(None)
            continue
        plain, problem = _copied(summary)
        if problem is not None:
            findings["not_copied"].append({"outcomes": k, "error": problem})
        summaries.append(plain)
        if plain is not None:
            containers: set[str] = set()
            texts: set[str] = set()
            _long_values(plain, containers, texts)
            for outcome in outcomes[:k]:
                kept |= _kept_pieces(outcome, containers, texts)

    outcomes_held: set[tuple[str, ...]] = set()
    for outcome in outcomes:
        outcomes_held |= _held(outcome)
    findings["outcome_read_never_held"] = _names(outcome_reads.pieces - outcomes_held)
    read = outcome_reads.pieces | outcome_reads.whole | kept
    findings["outcome_held_never_read"] = _names(_never_read(outcomes_held, read))
    findings["read_nothing_the_task_returned"] = not any(_covered(path, read) for path in outcomes_held)
    # A message may carry a piece only sometimes; code that looks whether it is there handles its absence, so only a
    # piece read outright is one the function needed and was not handed.
    given_held = _held(given)
    findings["given_read_not_held"] = _names(given_reads.how[OUTRIGHT] - given_held)
    findings["given_optional_absent"] = _names(given_reads.pieces - given_reads.how[OUTRIGHT] - given_held)
    return summaries, findings


def _outcome_words(found: dict) -> str:
    """What the task returned against what the summary read of it, said only where it tells something.

    A piece read that no outcome held is often one a task returns only on some goes (a refusal, say), so alone it is
    said only when nothing the task returned was read at all. Beside pieces the outcomes held and the summary never
    read, it is the sign of a task and a summary that do not agree on names.
    """
    dropped, missing = found["outcome_held_never_read"], found["outcome_read_never_held"]
    nothing = "it read nothing the task returned: " if found["read_nothing_the_task_returned"] else ""
    if dropped and missing:
        return (
            f"{nothing}the outcomes of this run held {_listed(dropped)}, which it never read, and it read "
            f"{_listed(missing)}, which no outcome held"
        )
    if dropped:
        return f"{nothing}the outcomes of this run held {_listed(dropped)}, which it never read: what the task returned is dropped"
    if missing and nothing:
        return f"{nothing}it read {_listed(missing)}, which no outcome of this run held"
    return ""


def _summary_sentence(found: dict, shares: dict, where) -> str:
    said = [f"it raised on the summary {where(each['outcomes'])}: {each['error']}" for each in found["raised"]]
    said += [
        f"on the summary {where(each['outcomes'])} it returned {each['returned']}; it must return a dict"
        for each in found["not_a_dict"]
    ]
    said += [f"the summary {where(each['outcomes'])} could not be copied: {each['error']}" for each in found["not_copied"]]
    if found["changed_what_it_was_handed"]:
        said.append(
            "it changed what it was handed, on the summary "
            + _listed([where(k) for k in found["changed_what_it_was_handed"]])
        )
    outcome_words = _outcome_words(found)
    if outcome_words:
        said.append(outcome_words)
    # A piece read outright that was absent raised KeyError, which is said already among the raises.
    raised = {each["error"] for each in found["raised"]}
    unsaid = [piece for piece in found["given_read_not_held"] if f"KeyError: {piece.split('.')[-1]!r}" not in raised]
    if unsaid:
        said.append(f"it reads {_listed(unsaid)} of what the parent gave, which what was given did not hold")
    stepped = found["goes_that_took_a_step"]
    for key, what in (("not_changed", "the summary did not change"), ("no_trace", "the summary held no trace of the step")):
        if found[key]:
            each = "; ".join(f"go {go['go']}: {_listed(go['steps'])}" for go in found[key])
            said.append(f"after {len(found[key])} of {stepped} goes that took a step {what} ({each})")
    carried = shares["carried_share"]
    carried_words = "" if carried is None else f"; it carried {carried:.0%} of what the tools returned"
    if said:
        return f"{SUMMARY_FILE}: " + "; ".join(said) + carried_words + "."
    if not stepped:
        return (
            f"{SUMMARY_FILE}: nothing was found against its job; no go took a step that came back, so whether the "
            "summary keeps what a go did could not be seen."
        )
    return (
        f"{SUMMARY_FILE}: nothing was found against its job: after "
        f"{'the one go' if stepped == 1 else f'each of the {stepped} goes'} that took a step the summary changed and "
        f"held a trace of the step{carried_words}."
    )


# --- credit --------------------------------------------------------------------------------------------------------


def _credit(credit, summaries: list[dict | None]) -> dict:
    reads = _Reads()
    found: dict[str, Any] = {"raised": [], "not_a_number": [], "changed_what_it_was_handed": [], "values": []}
    held: set[tuple[str, ...]] = set()
    for k, summary in enumerate(summaries):
        if summary is None:
            found["values"].append(None)
            continue
        held |= _held(summary)
        handed = _handed(summary, reads)
        try:
            value = credit(handed)
        except Exception as exc:  # the Episode's own code: a finding against it
            found["raised"].append({"outcomes": k, "error": _error(exc)})
            found["values"].append(None)
            continue
        if _changed(handed, _text(summary)):
            found["changed_what_it_was_handed"].append(k)
        if not _finite(value):
            found["not_a_number"].append({"outcomes": k, "returned": _shown(value)})
            found["values"].append(None)
            continue
        found["values"].append(value)
    credited = [value for value in found["values"] if value is not None]
    found["moved"] = len(set(credited)) > 1 if len(credited) > 1 else None
    found["read"] = _names(reads.pieces)
    found |= _how_read(reads)
    found["read_whole"] = _names(reads.whole)
    found["read_never_held"] = _names(reads.pieces - held)
    return found


def _credit_sentence(found: dict, where) -> str:
    said = [f"it raised on the summary {where(each['outcomes'])}: {each['error']}" for each in found["raised"]]
    said += [
        f"on the summary {where(each['outcomes'])} it returned {each['returned']}, which is not a finite number"
        for each in found["not_a_number"]
    ]
    if found["changed_what_it_was_handed"]:
        said.append(
            "it changed the summary it was handed, "
            + _listed([where(k) for k in found["changed_what_it_was_handed"]])
        )
    never = found["read_never_held"]
    if never:
        said.append(
            f"it reads {_listed(found['read'])}; no summary of this run held {_listed(never)}, so that part of the "
            "credit could not move"
        )
    credited = [value for value in found["values"] if value is not None]
    if found["moved"] is False:
        said.append(f"its value was {_shown(credited[0])} on every one of the {len(credited)} summaries it was read on")
    if said:
        return f"{CREDIT_FILE}: " + "; ".join(said) + "."
    reads = found["read"] + [f"the whole of {path}" if path else "the whole summary" for path in found["read_whole"]]
    read_words = f"it reads only what the summaries held ({_listed(reads)})" if reads else "it reads nothing of the summary"
    if found["moved"] is None:
        return f"{CREDIT_FILE}: nothing was found against its job; {read_words}, and with fewer than two values whether it moves could not be seen."
    return (
        f"{CREDIT_FILE}: nothing was found against its job; {read_words}, and its value moved between "
        f"{_shown(min(credited))} and {_shown(max(credited))}."
    )


# --- final_to_parent -----------------------------------------------------------------------------------------------


def _report(final_to_parent, summaries: list[dict | None], asked: list[str], offers: Mapping[str, Any], name: str) -> dict:
    made = [k for k, summary in enumerate(summaries) if summary is not None]
    found: dict[str, Any] = {
        "on_summary": None,
        "raised": None,
        "read_not_held": [],
        **_how_read(_Reads()),
        "report_problems": [],
        "changed_what_it_was_handed": False,
    }
    if not made:
        return found
    k = made[-1]
    summary = summaries[k]
    found["on_summary"] = k
    reads = _Reads()
    handed, handed_asked = _handed(summary, reads), list(asked)
    try:
        report = final_to_parent(handed, handed_asked)
    except Exception as exc:  # the Episode's own code: a finding against it
        found["raised"] = _error(exc)
        report = None
    found["read_not_held"] = _names(reads.pieces - _held(summary))
    found |= _how_read(reads)
    found["changed_what_it_was_handed"] = _changed(handed, _text(summary)) or handed_asked != list(asked)
    if found["raised"] is None:
        plain, problem = _copied(report)
        if problem is not None:
            found["report_problems"] = [f"The report could not be copied: {problem}."]
        else:
            # The runner's own check of a report, handed only the two things of a folder it reads.
            folder = SimpleNamespace(name=name, parts={"final_to_parent": SimpleNamespace(OFFERS=offers)})
            found["report_problems"] = report_problems(folder, list(asked), plain)
    return found


def _report_sentence(found: dict, last: int, where) -> str:
    if found["on_summary"] is None:
        return f"{REPORT_FILE}: it was not called, because no summary was made."
    on = where(found["on_summary"])
    said = []
    if found["on_summary"] != last:
        said.append(f"it was called on the summary {on}, the last that was made")
    if found["raised"] is not None:
        said.append(f"it raised on the summary {on}: {found['raised']}")
    if found["read_not_held"]:
        said.append(f"it reads {_listed(found['read_not_held'])}, which the summary it was handed did not hold")
    if found["report_problems"]:
        said.append("its report is not one a run takes: " + " ".join(found["report_problems"]))
    if found["changed_what_it_was_handed"]:
        said.append("it changed what it was handed")
    if said:
        return f"{REPORT_FILE}: " + "; ".join(said) + "."
    return f"{REPORT_FILE}: nothing was found against its job; it reads only what the summary held, and its report is one a run takes."


# --- does the summary remember what a go did -----------------------------------------------------------------------

_ESCAPE = re.compile(r"\\.")
_WHITE_ESCAPES = ("\\n", "\\t", "\\r")


def _flat(json_text: str) -> str:
    """JSON text with its escaped white space as white space, and every run of white space as one space."""
    return " ".join(_ESCAPE.sub(lambda m: " " if m.group() in _WHITE_ESCAPES else m.group(), json_text).split())


def _as_in_json(text: str) -> str:
    return _flat(json.dumps(text, ensure_ascii=False)[1:-1])


def _strings(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [text for inner in value.values() for text in _strings(inner)]
    if isinstance(value, (list, tuple)):
        return [text for inner in value for text in _strings(inner)]
    return []


def _steps(entry: Any) -> list[dict]:
    """The steps a go took that came back: each with what it did in words, its telling argument and what it returned."""
    calls = entry.get("calls") if isinstance(entry, dict) else None
    steps = []
    for call in calls if isinstance(calls, list) else []:
        if not isinstance(call, dict) or "returned" not in call:
            continue
        library = tool_key(call.get("library"))
        if not isinstance(library, str) or library in _NOT_A_STEP:
            continue
        arguments = call.get("arguments") if isinstance(call.get("arguments"), dict) else {}
        commands = commands_of({"calls": [call]})
        verb, telling = "called", None
        if commands and commands[0]["command"]:
            verb, telling = "ran", commands[0]["command"]
        elif library in _FILE_STEPS:
            verb, argument = _FILE_STEPS[library]
            value = arguments.get(argument)
            telling = value if isinstance(value, str) and value else None
        words = f"{verb} {_quoted(telling)}" if telling else f"called {call.get('tool')}"
        steps.append({"step": words, "telling": telling, "returned": _strings(call["returned"])})
    return steps


def _stands_in(needle: str, haystack: str) -> bool:
    """``needle`` in ``haystack``, not inside a longer word."""
    if not needle:
        return False
    before = r"(?<!\w)" if re.match(r"\w", needle[0]) else ""
    after = r"(?!\w)" if re.match(r"\w", needle[-1]) else ""
    return re.search(before + re.escape(needle) + after, haystack) is not None


def _carried(texts: list[str], windows: set[str]) -> tuple[int, int]:
    """Of the characters of ``texts`` that a copied run could hold, how many stand in a run the summary holds."""
    total = covered = 0
    for text in texts:
        flat = _as_in_json(text)
        if len(flat) < TRACE_CHARS:
            continue
        total += len(flat)
        reach = 0
        for start in range(len(flat) - TRACE_CHARS + 1):
            if flat[start : start + TRACE_CHARS] in windows:
                end = start + TRACE_CHARS
                covered += end - max(start, reach)
                reach = end
    return total, covered


def _remembered(goes: list, summaries: list[dict | None], numbers: list[int]) -> tuple[dict, dict]:
    found: dict[str, Any] = {"goes_that_took_a_step": 0, "not_changed": [], "no_trace": []}
    changed_seen = changed = remembered_seen = remembered = 0
    returned_chars = carried_chars = 0
    for index, entry in enumerate(goes):
        steps = _steps(entry)
        if not steps:
            continue
        found["goes_that_took_a_step"] += 1
        before, after = summaries[index], summaries[index + 1]
        named = {"go": numbers[index], "steps": [step["step"] for step in steps]}
        if before is not None and after is not None:
            changed_seen += 1
            if _text(before) != _text(after):
                changed += 1
            else:
                found["not_changed"].append(named)
        if after is None:
            continue
        remembered_seen += 1
        written = _flat(_text(after))
        windows = {written[start : start + TRACE_CHARS] for start in range(len(written) - TRACE_CHARS + 1)}
        traced = False
        for step in steps:
            total, covered = _carried(step["returned"], windows)
            returned_chars += total
            carried_chars += covered
            told = step["telling"] is not None and _stands_in(_as_in_json(step["telling"]), written)
            traced = traced or told or covered > 0
        if traced:
            remembered += 1
        else:
            found["no_trace"].append(named)
    shares = {
        "changed_share": changed / changed_seen if changed_seen else None,
        "remembered_share": remembered / remembered_seen if remembered_seen else None,
        "carried_share": carried_chars / returned_chars if returned_chars else None,
    }
    return found, shares


# --- the whole reading ---------------------------------------------------------------------------------------------


def pieces_read(
    internal_summary: Callable[[dict, list], Any],
    credit: Callable[[dict], Any],
    final_to_parent: Callable[[dict, list], Any],
    given: dict,
    asked: list[str],
    goes: list[dict],
    offers: Mapping[str, Any],
    name: str = "this Episode",
) -> dict:
    """What the three functions read against what they were handed, over the goes of one run.

    ``given`` is what the parent gave, ``asked`` the pieces asked, ``goes`` the goes of a run in the runner's shape
    (``{"go", "outcome", "calls", ...}``), ``offers`` the ``OFFERS`` of ``final_to_parent`` and ``name`` the
    Episode's, both only for the runner's check of the report. Returns ``{"findings": {file: {...}}, "shares":
    {"changed_share", "remembered_share", "carried_share"}, "by_file": {file: sentence}, "summaries"}``; a share is
    None when there is nothing to take it of; ``summaries`` are the summary on the first k outcomes, for k = 0..n (None
    where none was made), for a test to show what it saw. A summary is named by how many outcomes it was made from (``"outcomes": k``). Whatever
    the functions do, this does not raise: each thing is a finding against its file.
    """
    outcomes = [entry.get("outcome") if isinstance(entry, dict) else None for entry in goes]
    numbers = [
        entry["go"] if isinstance(entry, dict) and isinstance(entry.get("go"), int) else index + 1
        for index, entry in enumerate(goes)
    ]

    def where(k: int) -> str:
        return "before any go" if k == 0 else f"after go {numbers[k - 1]}"

    summaries, summary_found = _summaries(internal_summary, given, outcomes)
    remembered, shares = _remembered(goes, summaries, numbers)
    summary_found |= remembered
    credit_found = _credit(credit, summaries)
    report_found = _report(final_to_parent, summaries, asked, offers, name)
    return {
        "findings": {SUMMARY_FILE: summary_found, CREDIT_FILE: credit_found, REPORT_FILE: report_found},
        "shares": shares,
        "by_file": {
            SUMMARY_FILE: _summary_sentence(summary_found, shares, where),
            CREDIT_FILE: _credit_sentence(credit_found, where),
            REPORT_FILE: _report_sentence(report_found, len(goes), where),
        },
        "summaries": summaries,
    }


def pieces_read_of_folder(folder: EpisodeFolder, given: dict, asked: list[str], goes: list[dict]) -> dict:
    """``pieces_read`` with the functions, ``OFFERS`` and name of a loaded Episode folder."""
    parts = folder.parts
    return pieces_read(
        parts["internal_summary"].internal_summary,
        parts["credit"].credit,
        parts["final_to_parent"].final_to_parent,
        given,
        asked,
        goes,
        parts["final_to_parent"].OFFERS,
        folder.name,
    )
