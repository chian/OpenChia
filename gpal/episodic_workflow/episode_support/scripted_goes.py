"""Several goes of a built Episode folder's own task, made as the runner makes them, with scripted tools.

The designing Episode writes Episode folders and cannot run them, and the
checks it has try a folder on inputs it must make up itself, which it often
did not. Real runs of what it built then failed where a run of the whole chain
would have shown it at once: a task's own answer check refused every answer of
its model because the form it sends the model does not require a piece the
check requires; a summary that did not change after a go, so the same file was
written five times; a credit that read a piece no summary held. Every Episode
folder has the same files and the same functions, so this one test is written
once and applies to any folder: the whole chain is run, message to fit and
stop, go after go, with nothing supplied by whoever designed it.

``scripted_goes`` makes each go as ``episode_runtime.episode_folder_run`` makes
it: ``read_from_parent(message)``, ``internal_summary(given, outcomes)``,
``go(summary, tools, children)``, credit before and after, ``fit`` and
``should_stop`` under the folder's settings, the fit judged by the runner's
own ``check_fit``. The entries it returns are in the shape a parent is handed,
so the readings of real runs (``trial_run_reading.read_trial_run``,
``pieces_read.pieces_read_of_folder``) read them unchanged. Unlike a run it
does not end when the stop rule says stop, since the point is to try every
kind of step; each entry holds what the rule said.

No model is asked, no command is run and no file is written. Each bound tool
is recognised by the library function it is, wherever its copy stands: a copy
in the folder's own support, the library's own function in an example Episode
of the library, or GPAL's support in GPAL's own Episodes (the key of
``library_copies``, as the checks tell it with ``episode_folder_checks._origin``).
A call is recorded under the name a run gives the function (``support.<module>.<name>``
for a copy in support), and answered here:

- ``ask_model``: an answer made from the task's own answer form, handed to the
  task's own ``admit``. The first required property with an ``enum`` is the
  choice of step, its values taken in turn go by go. What the form requires
  for a choice is its own required pieces and those of each ``anyOf``,
  ``oneOf`` or ``allOf`` branch for that choice (by the branch's ``enum`` or
  ``const`` of it; a branch that says nothing of it is for every choice), as
  GPAL's forms say a piece is needed only for one choice. An answer the check
  refuses is tried again with the form's optional pieces filled in too; a
  refusal of what the form requires is a finding, because a model that
  answers what the form asks is refused the same way. When nothing the form
  allows is admitted, ``Rejection`` is raised, as ``ask_model`` raises it: the
  ``Rejection`` beside the ``ask_model`` the folder binds, so a copy's own is
  caught by the task that imports it.
  With ``refusing`` every ask is refused before an answer is made: "answer"
  raises that ``Rejection`` with ``REFUSED_ANSWER_LINE`` (an answer that could
  not be used), "ask" the ``RequestRefused`` beside the bound ``ask_model``
  with ``REFUSED_ASK_LINE`` (the service refused the ask itself).
  The stand-in for the model is a reader that repeats what it was shown, so
  what a tool returned can be followed through a model step. Where a form
  offers the outcome words (``outcome_words``) as the values of a piece, that
  piece says how what the ask shows came out: ``found`` when the ask shows a
  planted line, ``could_not_look`` when it shows ``FAILURE_LINE``,
  ``WAY_FAILURE_LINE`` or ``QUIET_FAILURE_LINE``,
  ``nothing_there`` otherwise; the text pieces beside it hold the line shown
  (one entry for each planted line shown, where the entries are a list), and
  such a piece, and a text piece beside it when a line was read, is filled in
  even when the form leaves it optional. A piece
  whose values are the outcome words is never taken for the choice of step.
- ``run_command``: exit code 0 and a few fixed lines holding the command's
  text and a number worked from the command and the go, the same each time
  for the same command and go; then each planted line, when lines are
  planted, so a test can follow text of its choosing from what a tool
  returned through the folder's own chain. With ``first_half`` the planted
  lines come back only on the goes of the first half, so a test can see
  whether what was found is still held when later goes find nothing; with
  ``in_bulk`` they come back in the opposite order with ``FILLER_LINES``
  around them. With ``empty`` a command's own lines are ``NOTHING_LINE``
  alone, which holds no number a task could take for a measurement, and a
  stood-in child settles nothing. With ``failing`` every command comes back with exit code 1
  and ``FAILURE_LINE`` alone, the file tools come back with it as their
  error, and a commissioned child's run is recorded as failed, as tools that
  fail come back in a run. With ``one_way_failing`` only one way fails: the
  first step that calls one of those tools comes back failed in the same
  manner, holding ``WAY_FAILURE_LINE``, and so does the same step (the same
  tool with the same command, path or pattern, or the same child with the
  same message) whenever it is taken again; every other step comes back as it
  would, so the run goes on and can find what was asked by other means.
  With ``failing_quietly`` the first command, and that same command whenever
  it is run again, comes back with exit code 0 printing ``QUIET_FAILURE_LINE``
  alone, as a program that prints its error and exits 0 comes back. With
  ``records`` every command prints those JSON objects run together on one
  line, and nothing else. With ``last_go_only`` the planted lines come back
  only on the last go; with ``then_planted`` (beside ``first_half``) the goes
  of the second half return those lines in place of nothing. With
  ``no_hand_in`` nothing can be handed in: every write and patch of a file
  comes back with ``HAND_IN_FAILURE_LINE`` as its error, and every command
  whose text names one of the files given comes back with exit code 1 printing
  it.
- the file tools: a set of files held in memory for this call only. An
  Episode may look with them where another looks with a command, so what
  ``read_file`` and ``search_files`` return is planted in as a command's
  output is: a read's text holds the planted lines after the file's own
  lines, and a search returns a match for each of them, in ``PLANTED_FILE``
  under the path searched, whatever was searched for, as a command returns
  them whatever it ran; ``first_half`` and ``in_bulk`` hold for both. A
  file nobody wrote reads as not found, as a run finds it, unless lines are
  planted (then it holds them) or the goes are made ``empty`` (then it
  holds ``NOTHING_LINE`` alone: it was looked in, and nothing for what was
  asked is there).
- ``now``: a clock that moves forward ``CLOCK_STEP`` seconds at each reading.
- what GPAL's own designing Episode binds to learn of the folder it writes:
  nothing is loaded, judged or tested. A check of a folder (a function of
  ``episode_folder_checks`` or one of its sister modules) comes back passed,
  with a line saying that nothing was checked, and the one that measures
  with a full share; failing, not passed and holding ``FAILURE_LINE``. The
  graders (``grade_all``) give every element the sheet of a grader that was
  not asked: failed, with no share, which a scoring sheet leaves out. The
  prebuilt tests (``tests_after_change``) come back with none made.
- ``copy_from_library``: nothing is copied, and the copy comes back with
  nothing in it, or failed when the goes are made failing.
- the printed-number functions and statistical tests, which work on nothing
  but their arguments, are called for real, and so is the example lookup,
  which only reads the library's own examples. Any other bound function
  (another of the library's; one the folder wrote outside its support; one
  from outside) is not available here: it raises ``NotScripted``, as a tool
  that fails raises.

The stand-ins here answer with content, where the checks' dry-go stand-ins
(``episode_folder_checks``) answer with nothing, so they are written anew.

A child's whole run is one go of its parent, and in a sound parent most goes
commission, so a go that commissions is carried through as the runner carries
it: each child's message is made with the parent's own ``msg_to_child`` and
checked as the child's run checks it (against the child's folder, loaded
from the parent's own folder), and each child's run is stood in for. The
stand-in report is made from what the message asks: every asked piece under
``"found"`` as text naming the piece on one child run, every one under
``"not_settled"`` with a fixed reason on the next, by turns, so both paths of
the parent's ``read_from_child`` are tried. With lines planted, what it found
is the planted lines themselves, in order and with nothing around them even
``in_bulk``: a report is already what the child chose to send, so lines stand
around a finding only in what a tool returns. That is handed what the runner
hands it: the child's name, the report, the go's summary and the child's goes,
two goes made in the runner's shape with credit rising on the first and the
stop rule saying stop on the second. Later goes are told of that run by
``children.goes`` and ``children.last_run``. The go's ``"commissioned"`` entry
is written in the runner's shape: ``{"child", "request", "taken"}``, or
``{"child", "request", "failed"}`` with the runner's words when there is no
child of that name or the child refuses the message. ``children.folder``,
where a parent writes new child folders during a go, is not offered, since
nothing is written; a go that reaches it ends the goes there, which is a limit
of scripted goes and not a finding against the folder, and a child that only
such a folder would hold is one there is no child of that name for.

Whatever the folder's code does, this does not raise. Each part of the folder
is given ``SECONDS_GIVEN`` seconds, in a thread of its own so that even a
loop that never awaits is left behind; a part that raises, answers in a form
a run cannot take or runs over is a finding against the file whose job it is,
naming the go, and the goes end there, as a run would end; the goes before
it stand. Only a parent's ``msg_to_child`` and ``read_from_child`` (missing,
raising, or taking what JSON cannot hold) are findings after which the goes
go on: a run would end there too, but the parent's other goes are still worth
trying, so that child's entry is written as one that failed, in words naming
the parent's file.
"""

from __future__ import annotations

import asyncio
import concurrent.futures
import contextlib
import copy
import difflib
import fnmatch
import functools
import inspect
import json
import math
import os
import re
import sys
import threading
import time
import zlib
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Mapping, Optional

from gpal.episodic_workflow.episode_support import example_lookup, printed_numbers, statistical_tests
from gpal.episodic_workflow.episode_support.clock import now
from gpal.episodic_workflow.episode_support.episode_folder_checks import _FOLDER, _kind, _origin
from gpal.episodic_workflow.episode_support.episode_folder_checks_messages import COLUMN, passes_on_what_matters
from gpal.episodic_workflow.episode_support.episode_graders import CRITERIA, ELEMENTS, grade_all
from gpal.episodic_workflow.episode_support.file_tools import (
    LINES_AT_ONCE,
    MATCHES_AT_ONCE,
    line_said,
    patch_file,
    read_file,
    search_files,
    write_file,
)
from gpal.episodic_workflow.episode_support.information_flow import line_stands
from gpal.episodic_workflow.episode_support.library_copies import copy_from_library, key_of, kin_of
from gpal.episodic_workflow.episode_support.model_asking import Rejection, RequestRefused, ask_model
from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK, FOUND, NOTHING_THERE, OUTCOME_WORDS
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from episode_runtime.episode_folder import EpisodeFolder, EpisodeFolderError, content_hash, folder_paths_in, load, release
from episode_runtime.episode_folder_messages import message_problems
from episode_runtime.episode_folder_run import check_fit

__all__ = [
    "CLOCK_STEP", "FAILURE_LINE", "FILLER_LINES", "HAND_IN_FAILURE_LINE", "NOTHING_LINE", "NOT_SETTLED_WHY", "PLANTED_FILE",
    "QUIET_FAILURE_LINE", "REFUSED_ANSWER_LINE", "REFUSED_ASK_LINE", "SECONDS_GIVEN", "WAY_FAILURE_LINE",
    "NotScripted", "scripted_goes",
]

# How long each part of the folder (one go, one credit, one fit) is given before it counts as never returning.
SECONDS_GIVEN = 5.0
# How far the scripted clock moves at each reading, in seconds.
CLOCK_STEP = 30.0
# Without a number of goes asked for: one go per value of the choice, within these.
FEWEST_GOES, MOST_GOES = 3, 8
# How often a part running in its own thread is looked at, in seconds.
_LOOK_EVERY = 0.005
# How deep an answer is made into a form; a form that refers to itself ends here.
_DEEPEST_MADE = 12

TASK, READER, SUMMARY, CREDIT, ESTIMATOR, EPISODE, TO_CHILD, FROM_CHILD = (
    "task.py",
    "messages/read_from_parent.py",
    "messages/internal_summary.py",
    "credit.py",
    "yield_estimator.py",
    "episode.py",
    "messages/msg_to_child.py",
    "messages/read_from_child.py",
)

# Why every asked piece stands under "not_settled" in a stand-in report, on every other child run.
NOT_SETTLED_WHY = "scripted: this stand-in for the child's run settled nothing"
# What a stood-in tool comes back with when the scripted goes are made failing: the whole of a command's output, and
# the error of a file tool or of a child's run.
FAILURE_LINE = "scripted failure: this step could not be carried out"
# What the one way that fails comes back with when the scripted goes are made with one way failing: written as a real
# failure prints its error, as a model that is not available offline failed in a recorded run.
WAY_FAILURE_LINE = "OSError: scripted failure: what this step loads is not available offline"
# What a command made to fail quietly prints, with exit code 0: a program that catches its own error, prints it and
# ends as if it had worked.
QUIET_FAILURE_LINE = "FileNotFoundError: scripted failure printed with exit code 0: the input this step reads is not there"
# What a step that would hand in the result comes back with when the scripted goes are made with nothing handed in.
HAND_IN_FAILURE_LINE = "PermissionError: scripted failure: the result cannot be written where it is handed in"
# What a refused ask says: an answer of the model that could not be used, and an ask the model service refused.
REFUSED_ANSWER_LINE = "scripted refusal: the answer given could not be used: it is not JSON"
REFUSED_ASK_LINE = "scripted refusal: the model service refused this ask: the request is longer than the model reads"
# The whole of what a stood-in command prints of its own when the scripted goes are made empty: no number in it, so
# a task that reads numbers finds none.
NOTHING_LINE = "scripted output: nothing came back for what was asked"
# The lines put around planted lines when they are returned in bulk: enough that a rule which keeps the first or the
# last part of what came back, by length, drops a planted line.
FILLER_LINES = tuple(f"scripted filler line {number}: nothing in it bears on what was asked" for number in range(1, 41))
# The file, under the path searched, in which a stood-in search finds the planted lines.
PLANTED_FILE = "scripted_planted.txt"


# The modules whose functions work on their arguments alone, or only read the library's own examples, so a scripted
# go calls them for real; each by the key its functions are known by, wherever the copy a folder binds stands.
_CALLED_FOR_REAL = tuple(f"{module.__name__.rpartition('.')[2]}." for module in (printed_numbers, statistical_tests, example_lookup))
# How the checks of an Episode folder are known: episode_folder_checks and its sister modules hold them.
_A_CHECK = "episode_folder_checks"
# The prebuilt tests of a folder, named and not imported: folder_tests makes its scripted goes with this module.
_TESTS_AFTER_CHANGE = "folder_tests.tests_after_change"


class NotScripted(RuntimeError):
    """What a scripted go cannot offer: a bound tool with no stand-in, or the directory for new child folders.

    A ``RuntimeError``, as a tool that fails for what the run is supplied
    raises, so a task meets what it would meet when such a tool fails.
    ``file`` is the file of the folder that reached for it.
    """

    def __init__(self, words: str, file: str) -> None:
        super().__init__(words)
        self.file = file


class _RanOver(BaseException):
    """A part of the folder did not return in its time. Not an Exception, so a task's own handler does not take it."""


def _finite(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _json(value: Any) -> Any:
    """A JSON copy of ``value``; raises TypeError or ValueError when JSON cannot hold it."""
    return json.loads(json.dumps(value, allow_nan=False))


def _shown(value: Any) -> str:
    return json.dumps(value, default=repr, ensure_ascii=False)


def _in_folder(file: Optional[str], folder: Path) -> Optional[str]:
    if not file:
        return None
    inside, root = Path(os.path.realpath(file)), Path(os.path.realpath(folder))
    return ".".join(inside.relative_to(root).with_suffix("").parts) if inside.is_relative_to(root) else None


def _name_of(value: Any, folder: Path) -> str:
    """``module.qualname`` of a callable, a function of the folder named by its file inside the folder, as a run names it."""
    target = value.func if isinstance(value, functools.partial) else value
    if not isinstance(getattr(target, "__qualname__", None), str):
        target = type(target)
    code = getattr(inspect.unwrap(target), "__code__", None)
    module = getattr(target, "__module__", None) or ""
    file = code.co_filename if code is not None else getattr(sys.modules.get(module), "__file__", None)
    return f"{_in_folder(file, folder) or module}.{target.__qualname__}"


def _recordable(value: Any, folder: Path) -> Any:
    """``value`` as a run records a call's arguments and return: JSON, with a callable written as its name."""

    def written(item: Any) -> str:
        if callable(item):
            return _name_of(item, folder)
        if type(item).__repr__ is object.__repr__:
            return f"<{_name_of(type(item), folder)}>"
        return repr(item)

    try:
        return json.loads(json.dumps(value, default=written, allow_nan=False))
    except (TypeError, ValueError):
        return repr(value)


def _at(exc: BaseException, folder: Path) -> str:
    """" at <file> line <n> (that line reads: <the line>)": the last place in the folder's own files the traceback passes;
    "" when none."""
    found = ""
    trace = exc.__traceback__
    while trace is not None:
        file = Path(trace.tb_frame.f_code.co_filename)
        if file.is_relative_to(folder):
            found = f" at {file.relative_to(folder).as_posix()} line {trace.tb_lineno}{line_said(file, trace.tb_lineno)}"
        trace = trace.tb_next
    return found


async def _in_time(work: Callable[[], Any], ran_over: threading.Event, awaits: bool = False) -> Any:
    """What ``work()`` gives, run in a thread of its own; with ``awaits`` (a go), awaited in an event loop of its own.

    Only a go is awaited, as a run awaits only go: a credit written as an
    async function gives an awaitable, which a run refuses as no number.

    Raises what it raised, or ``_RanOver`` once ``SECONDS_GIVEN`` have passed;
    then ``ran_over`` is set, so the scripted tools end a go still calling
    them, and a go still awaiting is cancelled. A loop that never awaits
    is left running in its daemon thread, and nothing waits for it.
    """
    done: concurrent.futures.Future = concurrent.futures.Future()
    running: dict[str, Any] = {}

    async def awaited(value: Any) -> Any:
        return await value

    def run() -> None:
        try:
            value = work()
            if awaits:
                loop = asyncio.new_event_loop()
                try:
                    running["task"] = loop.create_task(awaited(value))
                    running["loop"] = loop
                    value = loop.run_until_complete(running["task"])
                finally:
                    loop.close()
        except BaseException as exc:  # handed to the caller, which says what the folder's code did
            done.set_exception(exc)
        else:
            done.set_result(value)

    threading.Thread(target=run, name="scripted go", daemon=True).start()
    ends = time.monotonic() + SECONDS_GIVEN
    while not done.done():
        if time.monotonic() >= ends:
            ran_over.set()
            if "loop" in running:
                with contextlib.suppress(RuntimeError):  # the loop closed as the time ran out
                    running["loop"].call_soon_threadsafe(running["task"].cancel)
            raise _RanOver
        await asyncio.sleep(_LOOK_EVERY)
    return done.result()


# -- an answer made from a form -------------------------------------------------------------------------------------


def _choice_of(form: Mapping[str, Any]) -> Optional[tuple[str, list[Any]]]:
    """The first required property of ``form`` that has an ``enum``, with its values: the choice of step."""
    properties, required = form.get("properties"), form.get("required")
    if not isinstance(properties, dict) or not isinstance(required, list):
        return None
    for name in required:
        described = properties.get(name)
        if isinstance(described, dict) and isinstance(described.get("enum"), list) and described["enum"] and not _says_outcome(described):
            return name, list(described["enum"])
    return None


def _says_outcome(described: Any) -> bool:
    """Whether a piece described so says how something tried came out: its values hold an outcome word."""
    return isinstance(described, dict) and isinstance(described.get("enum"), list) and any(value in OUTCOME_WORDS for value in described["enum"])


def _is_text(described: Any) -> bool:
    """Whether a piece described so is free text: a string that is none of a fixed set of values."""
    return isinstance(described, dict) and described.get("type") == "string" and "enum" not in described and "const" not in described


def _holds_outcome(schema: Any, depth: int = 0) -> bool:
    """Whether ``schema`` holds, at any depth, a piece that says how something tried came out."""
    if not isinstance(schema, dict) or depth > _DEEPEST_MADE:
        return False
    if _says_outcome(schema):
        return True
    inner = [*(schema.get("properties") or {}).values()] if isinstance(schema.get("properties"), dict) else []
    inner.append(schema.get("items"))
    inner.extend(branch for key in _BRANCHES for branch in (schema.get(key) if isinstance(schema.get(key), list) else []))
    return any(_holds_outcome(each, depth + 1) for each in inner)


@dataclass(frozen=True)
class _Reader:
    """What the stand-in for the model read in its ask: the outcome word for it, and the lines it repeats."""

    word: str = NOTHING_THERE
    lines: tuple[str, ...] = ()

    def said(self, values: list[Any]) -> Any:
        """The value of a piece that says how it came out: the word read, or the nearest the piece offers."""
        return next((value for value in (self.word, NOTHING_THERE) if value in values), values[0])

    def each(self) -> list["_Reader"]:
        """One reader for each line read, so a list of entries holds one entry a line."""
        return [_Reader(self.word, (line,)) for line in self.lines] or [self]


# The keys under which a form holds branches.
_BRANCHES = ("anyOf", "oneOf", "allOf")


def _applies(branch: Mapping[str, Any], choice: tuple[str, Any]) -> bool:
    """Whether ``branch`` is for the value of the choice: by its ``enum`` or ``const`` there; one that says nothing of
    the choice is for every value."""
    said = branch.get("properties", {}).get(choice[0]) if isinstance(branch.get("properties"), dict) else None
    if not isinstance(said, dict):
        return True
    if "const" in said:
        return said["const"] == choice[1]
    return choice[1] in said["enum"] if isinstance(said.get("enum"), list) else True


def _branches(schema: Mapping[str, Any], choice: Optional[tuple[str, Any]]) -> list[Mapping[str, Any]]:
    """The branches of ``schema`` an answer holds to: with a choice, each that is for its value; without one, every
    branch of allOf and the first of anyOf and of oneOf."""
    found: list[Mapping[str, Any]] = []
    for key in _BRANCHES:
        held = schema.get(key)
        listed = [branch for branch in held if isinstance(branch, dict)] if isinstance(held, list) else []
        if choice is not None:
            found.extend(branch for branch in listed if _applies(branch, choice))
        else:
            found.extend(listed if key == "allOf" else listed[:1])
    return found


def _names(held: Any) -> list[str]:
    """The names a ``properties`` object or a ``required`` list holds."""
    return [name for name in held if isinstance(name, str)] if isinstance(held, (dict, list)) else []


def _made_object(
    schema: Mapping[str, Any], fuller: bool, depth: int, choice: Optional[tuple[str, Any]] = None, reader: Optional[_Reader] = None
) -> dict[str, Any]:
    """What the object requires made: its own required properties and those of each branch that applies (``_branches``),
    each from that branch's description of it over the object's own; with ``fuller``, their optional ones too.

    An object that names no property and takes others is made with one made key, as a model fills one in. With a
    ``reader``, an optional property that holds a piece saying how something came out is made too, and in an object
    that holds such a piece, that piece is the word read and the text pieces beside it are the line read.
    """
    parts = [schema, *_branches(schema, choice)]
    described: dict[str, dict[str, Any]] = {}
    for part in parts:
        for name in _names(part.get("properties")):
            own = part["properties"][name]
            described[name] = {**described.get(name, {}), **(own if isinstance(own, dict) else {})}
    names = list(dict.fromkeys(name for part in parts for name in _names(part.get("required"))))
    if fuller:
        names += [name for name in described if name not in names]
    elif reader is not None:
        names += [name for name in described if name not in names and _holds_outcome(described[name])]
    entry = reader is not None and any(_says_outcome(described.get(name)) for name in names)
    if entry and reader.lines and not fuller:
        # Beside the word for how it came out, the reader says what it read, where the form has a text piece for it.
        names += [name for name, own in described.items() if name not in names and _is_text(own)]
    made = {}
    for name in names:
        own = described.get(name)
        if entry and _says_outcome(own):
            made[name] = reader.said(own["enum"])
        elif entry and reader.lines and _is_text(own):
            made[name] = reader.lines[0]
        else:
            made[name] = _made(own, name, fuller, depth + 1, reader=reader)
    extra = schema.get("additionalProperties", True)
    if not described and extra is not False:
        made["scripted"] = _made(extra if isinstance(extra, dict) else {"type": "number"}, "scripted", fuller, depth + 1)
    return made


def _made_array(schema: Mapping[str, Any], fuller: bool, depth: int, reader: Optional[_Reader] = None) -> list[Any]:
    items = schema.get("items")
    if not isinstance(items, dict):
        return []
    readers = reader.each() if reader is not None and _holds_outcome(items) else [reader]
    return [_made(items, "item", fuller, depth + 1, reader=each) for each in readers]


# A value of each JSON type but an object, made for the property ``name``.
_MAKERS: dict[str, Callable[[Mapping[str, Any], str, bool, int], Any]] = {
    "string": lambda schema, name, fuller, depth: f"scripted {name}",
    "number": lambda schema, name, fuller, depth: 1,
    "integer": lambda schema, name, fuller, depth: 1,
    "boolean": lambda schema, name, fuller, depth: True,
    "null": lambda schema, name, fuller, depth: None,
}


def _made(
    schema: Any, name: str, fuller: bool, depth: int = 0, choice: Optional[tuple[str, Any]] = None, reader: Optional[_Reader] = None
) -> Any:
    """A value that fits ``schema``: its const, its first enum value (the word read, for a piece that says how
    something came out), an object with its branches that apply, its first option, or a value of its type.
    ``choice`` is the choice of step, for the form itself; ``reader`` what the stand-in for the model read."""
    if not isinstance(schema, dict) or depth > _DEEPEST_MADE:
        return f"scripted {name}"
    if "const" in schema:
        return copy.deepcopy(schema["const"])
    if isinstance(schema.get("enum"), list) and schema["enum"]:
        return copy.deepcopy(reader.said(schema["enum"]) if reader is not None and _says_outcome(schema) else schema["enum"][0])
    kind = schema.get("type")
    if isinstance(kind, list):
        kind = next((each for each in kind if each != "null"), "null")
    if kind == "object" or (kind is None and "properties" in schema):
        return _made_object(schema, fuller, depth, choice, reader)
    for options in (schema.get(key) for key in _BRANCHES):
        if isinstance(options, list) and options:
            return _made(options[0], name, fuller, depth + 1, reader=reader)
    if kind == "array" or (kind not in _MAKERS and "items" in schema):
        return _made_array(schema, fuller, depth, reader)
    return _MAKERS[kind if kind in _MAKERS else "string"](schema, name, fuller, depth)


def _answer(form: Mapping[str, Any], choice: Optional[tuple[str, Any]], fuller: bool, reader: Optional[_Reader] = None) -> Any:
    made = _made(dict(form), "answer", fuller, choice=choice, reader=reader)
    if choice is not None and isinstance(made, dict):
        made[choice[0]] = copy.deepcopy(choice[1])
    return made


# -- the scripted tools ---------------------------------------------------------------------------------------------


class _Children:
    """``children`` as a scripted go is given it: the child Episodes there are, and the stand-in runs of them that
    earlier goes commissioned."""

    def __init__(self, script: "_Script") -> None:
        self._script = script

    @property
    def folder(self) -> Path:
        raise NotScripted(
            "the go reached children.folder, the directory where new child Episode folders are written, which a "
            "scripted go does not offer, since it writes no file; this is a limit of scripted goes, not a fault of "
            "the folder",
            TASK,
        )

    def names(self) -> list[str]:
        return sorted(folder_paths_in(self._script.folder.path))

    def goes(self, name: str) -> list[dict[str, Any]]:
        if name not in self._script.last_runs:
            raise LookupError(f"{self._script.folder.name} has not run a child named '{name}' to its end in this run.")
        return copy.deepcopy(self._script.last_runs[name]["goes"])

    def last_run(self, name: str) -> Optional[dict[str, Any]]:
        return copy.deepcopy(self._script.last_runs.get(name))


def _path(path: Any) -> str:
    return os.path.normpath(str(path))


class _Script:
    """The state of one call of ``scripted_goes``: the files in memory, the clock, the turns of each choice, and what
    is recorded."""

    def __init__(
        self,
        folder: EpisodeFolder,
        planted: Optional[list[str]] = None,
        goes: Optional[int] = None,
        first_half: bool = False,
        in_bulk: bool = False,
        empty: bool = False,
        failing: bool = False,
        started: Optional[float] = None,
        one_way_failing: bool = False,
        *,
        then_planted: Optional[list[str]] = None,
        last_go_only: bool = False,
        failing_quietly: bool = False,
        records: Optional[list[Any]] = None,
        refusing: Optional[str] = None,
        no_hand_in: Optional[Any] = None,
    ) -> None:
        self.folder = folder
        self.planted = list(planted or ())
        self.goes_asked, self.first_half, self.in_bulk, self.empty, self.failing = goes, first_half, in_bulk, empty, failing
        self.one_way_failing = one_way_failing
        self.then_planted, self.last_go_only = list(then_planted or ()), last_go_only
        self.failing_quietly, self.records, self.refusing = failing_quietly, records, refusing
        self.no_hand_in: Optional[tuple[str, ...]] = None if no_hand_in is None else tuple(no_hand_in)
        # With one way failing, the step that is that way, once the first step that could come back failed is taken;
        # failing quietly, the command that does.
        self.failing_way: Optional[str] = None
        self.quiet_way: Optional[str] = None
        # The goes on which a step that would hand in the result was refused, and the go whose go raised.
        self.held_back_in: list[int] = []
        self.raised_on: Optional[int] = None
        # The goes on which something that came back held the planted lines, those of them on which a tool returned
        # them (the others held them only in a child's report), and those on which something came back failed.
        self.planted_in: list[int] = []
        self.planted_by_tools: list[int] = []
        self.failed_in: list[int] = []
        self.files: dict[str, str] = {}
        self.readings = 0
        self.started = time.time() if started is None else float(started)
        # Per list of choice values, how many goes have taken one; per go, the value each list gave it.
        self.turns: dict[str, int] = {}
        self.chosen: dict[str, Any] = {}
        self.choices: Optional[list[Any]] = None
        self.go = 0
        self.calls: list[dict[str, Any]] = []
        self.asks: list[dict[str, Any]] = []
        # Every ask as the task handed it over, its check included, for a test to read what the model is shown.
        self.shown: list[dict[str, Any]] = []
        self.made: list[dict[str, Any]] = []
        self.scripted: list[dict[str, Any]] = []
        self.findings: dict[str, list[str]] = {}
        # How many child runs have been stood in for, and per child, its last one as children.last_run gives it.
        self.child_runs = 0
        self.last_runs: dict[str, dict[str, Any]] = {}
        self.ran_over = threading.Event()
        self._refusals_said: set[str] = set()
        self._not_scripted_said: set[str] = set()
        # Each stand-in by the key of the library function it answers for, whether the folder binds its own copy in
        # its support, the library's or GPAL's.
        self._stand_ins: dict[str, Callable[..., Any]] = {
            key_of(ask_model): self.ask,
            key_of(run_command): self.command,
            key_of(read_file): self.read,
            key_of(write_file): self.write,
            key_of(patch_file): self.patch,
            key_of(search_files): self.search,
            key_of(now): self.now,
            key_of(passes_on_what_matters): self.measured,
            key_of(grade_all): self.graded,
            key_of(copy_from_library): self.copied,
            _TESTS_AFTER_CHANGE: self.tested,
        }

    def find(self, file: str, words: str) -> str:
        self.findings.setdefault(file, []).append(words)
        return words

    def new_go(self, number: int) -> None:
        self.go, self.calls, self.asks, self.chosen = number, [], [], {}
        self.scripted.append({"go": number, "asks": self.asks})

    def goes_to_make(self) -> int:
        return self.goes_asked if self.goes_asked is not None else min(MOST_GOES, max(FEWEST_GOES, len(self.choices or ())))

    def _planted_now(self, by_tool: bool) -> list[str]:
        """The lines planted that come back now, marking the go as one on which some did: the planted lines; on the
        goes past the first half when only that half is planted, ``then_planted`` (most often none); with
        ``last_go_only``, the planted lines on the last go alone."""
        if self.last_go_only:
            lines = self.planted if self.go == self.goes_to_make() else []
        elif self.first_half and self.go > (self.goes_to_make() + 1) // 2:
            lines = self.then_planted
        else:
            lines = self.planted
        if not lines:
            return []
        for goes in (self.planted_in, *([self.planted_by_tools] if by_tool else [])):
            if self.go not in goes:
                goes.append(self.go)
        return list(lines)

    def planting(self) -> list[str]:
        """The lines planted in what a tool returns now: the planted lines (in the opposite order, with the filler
        lines before, between and after them, when in bulk), or none."""
        planted = self._planted_now(by_tool=True)
        if not planted or not self.in_bulk:
            return planted
        lines, each = list(reversed(planted)), len(FILLER_LINES) // (len(planted) + 1)
        bulk = list(FILLER_LINES[:each])
        for number, line in enumerate(lines, start=1):
            bulk += [line, *FILLER_LINES[number * each : (number + 1) * each]]
        return bulk + list(FILLER_LINES[(len(lines) + 1) * each :])

    def reported(self) -> list[str]:
        """The planted lines a stood-in child reports as found now, themselves: nothing stands around them even in
        bulk, since a report is already what the child chose to send."""
        return self._planted_now(by_tool=False)

    def fails(self, *step: Any) -> bool:
        """Whether ``step`` (the tool and what it was handed) comes back failed: every step when the goes are made
        failing; with one way failing, the first step that could come back failed, and that same step again."""
        if self.failing:
            return True
        if not self.one_way_failing:
            return False
        way = _shown(step)
        if self.failing_way is None:
            self.failing_way = way
        return way == self.failing_way

    def failed(self) -> str:
        if self.go not in self.failed_in:
            self.failed_in.append(self.go)
        return WAY_FAILURE_LINE if self.one_way_failing and not self.failing else FAILURE_LINE

    def quietly(self, command: Any) -> bool:
        """Whether ``command`` fails quietly: failing quietly, the first command run, and that same command again."""
        if not self.failing_quietly:
            return False
        if self.quiet_way is None:
            self.quiet_way = _shown(command)
        if self.quiet_way != _shown(command):
            return False
        if self.go not in self.failed_in:
            self.failed_in.append(self.go)
        return True

    def held_back(self, *names: Any) -> Optional[str]:
        """``HAND_IN_FAILURE_LINE`` when a step would hand in the result and nothing can be handed in: every write or
        patch of a file (``names`` empty), or a command whose text names one of the files given; else None."""
        if self.no_hand_in is None or (names and not any(name and str(name) in str(names[0]) for name in self.no_hand_in)):
            return None
        if self.go not in self.held_back_in:
            self.held_back_in.append(self.go)
        return HAND_IN_FAILURE_LINE

    def reader(self, instructions: Any, text: Any) -> _Reader:
        """What the stand-in for the model read in what it was shown: each planted line that stands there, or the
        failure, or nothing."""
        shown = [instructions, text]
        lines = tuple(line for line in (*self.planted, *self.then_planted) if line_stands(line, shown))
        if lines:
            return _Reader(FOUND, lines)
        failure = next((line for line in (FAILURE_LINE, WAY_FAILURE_LINE, QUIET_FAILURE_LINE) if line_stands(line, shown)), None)
        return _Reader(COULD_NOT_LOOK, (failure,)) if failure is not None else _Reader()

    # -- ask_model --

    def _choice(self, form: Mapping[str, Any]) -> Optional[tuple[str, Any]]:
        """The choice this go's answer takes: the next value in turn, the same for every ask of the go."""
        found = _choice_of(form)
        if found is None:
            return None
        name, values = found
        if self.choices is None:
            self.choices = values
        key = _shown(values)
        if key not in self.chosen:
            turn = self.turns.get(key, 0)
            self.turns[key] = turn + 1
            self.chosen[key] = values[turn % len(values)]
        return name, self.chosen[key]

    async def ask(
        self,
        role: str,
        instructions: str,
        text: str,
        admit: Callable[[Any], Any],
        form: Mapping[str, Any],
        rejection: type = Rejection,
        refused: type = RequestRefused,
    ) -> Any:
        if not isinstance(form, Mapping):
            raise TypeError(f"ask_model needs form: a JSON schema, as a dict, that says what one answer looks like. It was given {type(form).__name__}.")
        self.shown.append({"go": self.go, "role": role, "instructions": instructions, "text": text, "admit": admit, "form": form})
        if self.refusing is not None:
            self.asks.append({"call": len(self.calls), "choice": None, "tries": [], "answer": None, "admitted": False, "at_try": None})
            if self.refusing == "ask":
                raise refused(REFUSED_ASK_LINE)
            unusable = rejection("not_json", "answer", REFUSED_ANSWER_LINE)
            unusable.rejected = "scripted answer that is not JSON"
            raise unusable
        choice = self._choice(form)
        reader = self.reader(instructions, text)
        answers = [_answer(form, choice, fuller=False, reader=reader)]
        fuller = _answer(form, choice, fuller=True, reader=reader)
        if fuller != answers[0]:
            answers.append(fuller)
        ask: dict[str, Any] = {"call": len(self.calls), "choice": None if choice is None else choice[1], "tries": []}
        self.asks.append(ask)
        refusal: Optional[Exception] = None
        for number, answer in enumerate(answers, start=1):
            tried: dict[str, Any] = {"answer": answer}
            ask["tries"].append(tried)
            try:
                admitted = admit(copy.deepcopy(answer))
            except ValueError as exc:
                # The model call library takes any ValueError of admit as a refused answer, as ask_model does.
                refusal = exc if isinstance(exc, rejection) else rejection("unusable_answer", "answer", str(exc))
                refusal.rejected = _shown(answer)
                tried.update(admitted=False, refused=str(exc))
                continue
            except Exception as exc:
                tried.update(admitted=False, raised=f"{type(exc).__name__}: {exc}")
                ask.update(answer=answer, admitted=False, at_try=None)
                raise
            tried["admitted"] = True
            ask.update(answer=answer, admitted=True, at_try=number)
            if number > 1:
                self._refused(ask, role)
            return admitted
        ask.update(answer=answers[-1], admitted=False, at_try=None)
        self._refused(ask, role)
        raise refusal

    def _refused(self, ask: dict[str, Any], role: Any) -> None:
        """Say once, per choice and refusal, that the task's check refused an answer its form allows."""
        first, *more = ask["tries"]
        said = _shown([ask["choice"], first["refused"]])
        if said in self._refusals_said:
            return
        self._refusals_said.add(said)
        which = "the answer" if ask["choice"] is None else f"the choice {ask['choice']!r}"
        words = (
            f"Go {self.go}, ask_model ({role}), for {which}: the answer made from what the form requires, "
            f"{_shown(first['answer'])}, was refused by the task's own check: {first['refused']}."
        )
        if ask["admitted"]:
            words += (
                " With the form's optional pieces filled in too it was admitted, so the form does not require what "
                "the check requires: a model that answers what the form requires is refused the same way."
            )
        elif more:
            words += (
                f" With the form's optional pieces filled in too, {_shown(more[0]['answer'])}, it was refused again: "
                f"{more[0]['refused']}. Nothing the form allows for it is admitted, so ask_model raises Rejection "
                "every time it is chosen."
            )
        else:
            words += (
                " The form has no optional piece to fill in, so nothing the form allows for it is admitted, and "
                "ask_model raises Rejection every time it is chosen."
            )
        self.find(TASK, words)

    # -- run_command --

    def command(self, command: str) -> dict[str, Any]:
        held = self.held_back(command)
        if held is not None:
            return {"command": command, "exit_code": 1, "output": f"{held}\n"}
        if self.fails("run_command", command):
            return {"command": command, "exit_code": 1, "output": f"{self.failed()}\n"}
        if self.quietly(command):
            return {"command": command, "exit_code": 0, "output": f"{QUIET_FAILURE_LINE}\n"}
        if self.records is not None:
            # Objects run together, as a program that prints each with no line between comes back.
            return {"command": command, "exit_code": 0, "output": "".join(json.dumps(record) for record in self.records) + "\n"}
        number = f"{self.go}.{zlib.crc32(str(command).encode('utf-8')) % 1000:03d}"
        output = f"scripted output of: {command}\nnothing was run: this is go {self.go} of scripted goes\n{number}\n"
        if self.empty:
            output = f"{NOTHING_LINE}\n"
        output += "".join(f"{line}\n" for line in self.planting())
        return {"command": command, "exit_code": 0, "output": output}

    # -- the file tools, on files held in memory --

    def read(self, path: str, first_line: int = 1, lines: int = LINES_AT_ONCE) -> dict[str, Any]:
        def not_read(error: str) -> dict[str, Any]:
            return {"path": path, "found": False, "text": "", "first_line": int(first_line), "lines_in_file": None, "cut": False, "error": error}

        if self.fails("read_file", _path(path)):
            return not_read(self.failed())
        text, planted = self.files.get(_path(path)), self.planting()
        if text is None and (planted or self.empty):
            # A file nobody wrote, looked in: it holds the planted lines, and of its own nothing for what was asked.
            text = f"{NOTHING_LINE}\n" if self.empty else ""
        if text is None:
            return not_read(f"File not found: {path}")
        held = [*((text[:-1] if text.endswith("\n") else text).split("\n") if text else []), *planted]
        start = max(int(first_line), 1) - 1
        shown = held[start : start + int(lines)]
        return {
            "path": path,
            "found": True,
            "text": "\n".join(f"{start + index + 1}|{line}" for index, line in enumerate(shown)),
            "first_line": int(first_line),
            "lines_in_file": len(held),
            "cut": len(held) > start + int(lines),
            "error": None,
        }

    def write(self, path: str, text: str) -> dict[str, Any]:
        if not isinstance(text, str):
            return {"path": path, "written": None, "error": f"content must be text, not {type(text).__name__}", "tested": None}
        held = self.held_back()
        if held is not None:
            return {"path": path, "written": None, "error": held, "tested": None}
        if self.fails("write_file", _path(path)):
            return {"path": path, "written": None, "error": self.failed(), "tested": None}
        self.files[_path(path)] = text
        # The real tool hands back the test of a Python edit; a scripted go keeps files in memory, so none is made.
        return {"path": path, "written": len(text.encode("utf-8")), "error": None, "tested": None}

    def patch(self, path: str, old: str, new: str) -> dict[str, Any]:
        text = self.files.get(_path(path))
        error = None
        if self.no_hand_in is not None:
            error = self.held_back()
        elif self.fails("patch_file", _path(path)):
            error = self.failed()
        elif text is None:
            error = f"Failed to read file: {path}"
        elif old == new:
            error = "old_string and new_string are identical"
        elif text.count(old) != 1:
            many = text.count(old)
            error = (
                f"Could not find match for old_string in {path}"
                if many == 0
                else f"Found {many} matches for old_string. Provide more context to make it unique."
            )
        if error is not None:
            return {"path": path, "changed": False, "diff": "", "error": error, "tested": None}
        changed = text.replace(old, new, 1)
        self.files[_path(path)] = changed
        diff = "".join(
            difflib.unified_diff(text.splitlines(True), changed.splitlines(True), f"a/{path}", f"b/{path}")
        )
        return {"path": path, "changed": True, "diff": diff, "error": None, "tested": None}

    def search(self, pattern: str, path: str = ".", name: Optional[str] = None, most: int = MATCHES_AT_ONCE) -> dict[str, Any]:
        if self.fails("search_files", pattern, _path(path), name):
            return {"pattern": pattern, "matches": [], "count": 0, "error": self.failed(), "unfinished": None}
        try:
            looked_for = re.compile(pattern)
        except re.error as exc:
            return {"pattern": pattern, "matches": [], "count": 0, "error": f"Invalid regex pattern: {exc}", "unfinished": None}
        under = _path(path)
        matches = [
            {"path": file, "line": number, "text": line}
            for file, text in sorted(self.files.items())
            if (under == "." or file == under or file.startswith(under.rstrip(os.sep) + os.sep))
            and (name is None or fnmatch.fnmatch(os.path.basename(file), name))
            for number, line in enumerate(text.splitlines(), start=1)
            if looked_for.search(line)
        ]
        where = under if under in self.files else os.path.normpath(os.path.join(under, PLANTED_FILE))
        matches += [{"path": where, "line": number, "text": line} for number, line in enumerate(self.planting(), start=1)]
        return {"pattern": pattern, "matches": matches[: int(most)], "count": len(matches), "error": None, "unfinished": None}

    # -- now --

    def now(self) -> float:
        self.readings += 1
        return self.started + CLOCK_STEP * self.readings

    # -- what the designing Episode binds to learn of the folder it writes: nothing is loaded, judged or tested --

    def check(self, *args: Any, **kwargs: Any) -> dict[str, Any]:
        if self.failing:
            return {"passed": False, "tried": None, "seen": {}, "reason": self.failed()}
        return {"passed": True, "tried": None, "seen": {}, "reason": f"scripted check: nothing was checked: this is go {self.go} of scripted goes"}

    def measured(self, *args: Any, **kwargs: Any) -> dict[str, Any]:
        return {**self.check(), "seen": {"measured": {COLUMN: None if self.failing else 1.0}}}

    def graded(self, files: Any, request: Any, facts: Any, before: Any = None) -> dict[str, dict[str, Any]]:
        why = self.failed() if self.failing else f"scripted: no grader was asked: this is go {self.go} of scripted goes"
        return {
            element: {
                "element": element, "questions": [], "principles": {"followed": 0, "of": 0}, "violations": {"found": 0, "of": 0},
                "unproven": 0, "met": 0, "of": 0, "share": None, "failed": why, "kept": False, "read": {},
            }
            for element in ELEMENTS
        }

    def copied(self, file: Any, folder: Any, to: Any = None) -> dict[str, Any]:
        if self.fails("copy_from_library", file, to):
            return {"copied": [], "kept": [], "error": self.failed()}
        return {"copied": [], "kept": [], "error": None}

    def tested(self, path: Any, message: Any, changed: Any, kept: Any = None) -> dict[str, Any]:
        return {"results": {}, "by_file": {}, "levels": dict.fromkeys(("static", "scripted", CRITERIA)), "not_made": {}}

    # -- every bound tool --

    def _not_scripted(self, name: str, named: str) -> Callable[..., Any]:
        words = (
            f"{name} ({named}) is not available in a scripted go: it acts on something outside its arguments and "
            "has no stand-in here"
        )

        def unavailable(*args: Any, **kwargs: Any) -> Any:
            if name not in self._not_scripted_said:
                self._not_scripted_said.add(name)
                self.find(EPISODE, f"Go {self.go}: the task called {words}, so the call raised and what came after it is not seen.")
            raise NotScripted(words, EPISODE)

        return unavailable

    def tools(self) -> dict[str, Callable[..., Any]]:
        """The folder's tools as each scripted go is handed them, each call recorded as a run records it."""
        tools = {}
        for name, tool in self.folder.parts["episode"].TOOLS.items():
            where, named = _origin(tool, self.folder.path)
            kind = _kind(where, named) or ""
            # Recorded as a run names it: a function written in the folder outside its support under no name.
            library = None if where == _FOLDER else named
            answer = self._stand_ins.get(kind)
            if answer == self.ask:
                answer = functools.partial(
                    self.ask, rejection=kin_of(tool, "Rejection", Rejection), refused=kin_of(tool, "RequestRefused", RequestRefused)
                )
            if answer is None and kind.startswith(_A_CHECK):
                answer = self.check
            if answer is None and kind.startswith(_CALLED_FOR_REAL):
                answer = tool
            if answer is None:
                answer = self._not_scripted(name, library or _name_of(tool, self.folder.path))
            tools[name] = self._recorded(name, tool, library, answer)
        return tools

    def _recorded(self, name: str, tool: Callable[..., Any], library: Optional[str], answer: Callable[..., Any]) -> Callable[..., Any]:
        try:
            signature: Optional[inspect.Signature] = inspect.signature(tool)
        except (TypeError, ValueError):  # some callables carry no signature to bind a call against, as a run finds
            signature = None
        folder = self.folder.path

        @functools.wraps(tool)
        async def call(*args: Any, **kwargs: Any) -> Any:
            if self.ran_over.is_set():
                raise _RanOver
            # A call the tool cannot take raises the TypeError a run raises, before it is recorded.
            bound = dict(signature.bind(*args, **kwargs).arguments) if signature is not None else {"args": list(args), "kwargs": kwargs}
            made = {"call": len(self.calls) + 1, "tool": name, "library": library, "arguments": _recordable(bound, folder)}
            self.calls.append(made)
            try:
                returned = answer(*args, **kwargs)
                if inspect.isawaitable(returned):
                    returned = await returned
            except Exception as exc:
                made["raised"] = f"{type(exc).__name__}: {exc}"
                raise
            made["returned"] = _recordable(returned, folder)
            return returned

        return call


# -- the goes -------------------------------------------------------------------------------------------------------


class _Ended(Exception):
    """The scripted goes end here; ``words`` say why."""

    def __init__(self, words: str) -> None:
        super().__init__(words)
        self.words = words


class _Goes:
    """The goes of one call of ``scripted_goes``, each made as the runner makes it."""

    def __init__(self, script: _Script) -> None:
        self.script = script
        self.folder = script.folder
        self.children = _Children(script)

    async def part(self, file: str, what: str, work: Callable[[], Any]) -> Any:
        """What ``work`` gives, or ``_Ended`` with a finding against ``file`` when it raises or runs over."""
        try:
            return await _in_time(work, self.script.ran_over)
        except _RanOver:
            raise _Ended(self.script.find(file, f"{what} did not return within {SECONDS_GIVEN:g} seconds, so a run would wait on it for ever.")) from None
        except Exception as exc:
            raise _Ended(self.script.find(file, f"{what} raised {type(exc).__name__}: {exc}{_at(exc, self.folder.path)}.")) from None

    def wrong(self, file: str, words: str) -> _Ended:
        return _Ended(self.script.find(file, words))

    async def summary(self, given: dict[str, Any], outcomes: list[dict[str, Any]], what: str) -> dict[str, Any]:
        summarize = self.folder.parts["internal_summary"].internal_summary
        made = await self.part(SUMMARY, what, lambda: summarize(copy.deepcopy(given), copy.deepcopy(outcomes)))
        if not isinstance(made, dict):
            raise self.wrong(SUMMARY, f"{what} returned {made!r}; it must return a dict.")
        return made

    async def credit(self, given: dict[str, Any], outcomes: list[dict[str, Any]], go: int) -> float:
        when = f"after go {len(outcomes)}" if outcomes else "before any go"
        summary = await self.summary(given, outcomes, f"Go {go}: internal_summary(given, outcomes), for the credit {when},")
        credit = self.folder.parts["credit"].credit
        value = await self.part(CREDIT, f"Go {go}: credit(summary) {when}", lambda: credit(copy.deepcopy(summary)))
        if not _finite(value):
            raise self.wrong(CREDIT, f"Go {go}: credit(summary) {when} returned {value!r}; it must return a finite number.")
        return float(value)

    async def given(self, message: Any) -> dict[str, Any]:
        refused = message_problems(self.folder, message)
        if refused:
            raise self.wrong(READER, "The message was refused as a run refuses one, so no go was made: " + " ".join(refused))
        reader = self.folder.parts["read_from_parent"].read_from_parent
        try:
            sent = _json(message)
        except (TypeError, ValueError) as exc:
            raise self.wrong(READER, f"The message is not JSON, so no go was made: {exc}.") from None
        given = await self.part(READER, "read_from_parent(message)", lambda: reader(copy.deepcopy(sent)))
        if not isinstance(given, dict):
            raise self.wrong(READER, f"read_from_parent(message) returned {given!r}; it must return a dict.")
        return given

    async def go(self, number: int, summary: dict[str, Any]) -> dict[str, Any]:
        """The go's returned dict, or ``_Ended`` saying why there is none."""
        task, tools = self.folder.parts["task"], self.script.tools()
        try:
            returned = await _in_time(
                lambda: task.go(copy.deepcopy(summary), tools, self.children), self.script.ran_over, awaits=True
            )
        except _RanOver:
            raise self.wrong(TASK, f"Go {number} did not return within {SECONDS_GIVEN:g} seconds, so a run would wait on it for ever.") from None
        except NotScripted as exc:
            # Said where it was reached; the goes end because what the go does after it cannot be seen.
            raise _Ended(f"go {number} ended where a scripted go cannot follow it: {exc}.") from None
        except Exception as exc:
            self.script.raised_on = number
            words = f"Go {number}: go raised {type(exc).__name__}: {exc}{_at(exc, self.folder.path)}."
            if any(kind.__name__ == Rejection.__name__ for kind in type(exc).__mro__):
                words += " The task does not catch the Rejection ask_model raises when the answer is refused, so a run of it fails there."
            raise self.wrong(TASK, words) from None
        if not isinstance(returned, dict):
            raise self.wrong(TASK, f"Go {number}: go returned {returned!r}; it must return a JSON dict, the outcome of the go.")
        if "commissioned" in returned:
            raise self.wrong(TASK, f"Go {number}: go returned 'commissioned'; the system writes it from what the go names under 'commission'.")
        return returned

    async def fit(self, number: int, record: list[dict[str, Any]], entry: dict[str, Any]) -> None:
        estimator, settings = self.folder.parts["yield_estimator"], self.folder.settings
        fitted = await self.part(ESTIMATOR, f"Go {number}: fit(record, settings)", lambda: estimator.fit(copy.deepcopy(record), copy.deepcopy(settings)))
        try:
            fitted = _json(fitted)
            check_fit(fitted, ESTIMATOR)
        except (TypeError, ValueError) as exc:
            raise self.wrong(ESTIMATOR, f"Go {number}: fit returned what is not JSON: {exc}.") from None
        except EpisodeFolderError as exc:
            raise self.wrong(ESTIMATOR, f"Go {number}: " + " ".join(exc.problems)) from None
        entry["fit"] = copy.deepcopy(fitted)
        if not fitted["fitted"]:
            return
        stop = await self.part(ESTIMATOR, f"Go {number}: should_stop(fit_result, settings)", lambda: estimator.should_stop(fitted, copy.deepcopy(settings)))
        if not isinstance(stop, bool):
            raise self.wrong(ESTIMATOR, f"Go {number}: should_stop returned {stop!r}; it must return True or False.")
        entry["stop"] = stop

    async def run(self, message: Any, goes: Optional[int]) -> str:
        script = self.script
        given = await self.given(message)
        outcomes: list[dict[str, Any]] = []
        record: list[dict[str, Any]] = []
        number = 0
        while number < (goes if goes is not None else min(MOST_GOES, max(FEWEST_GOES, len(script.choices or ())))):
            number += 1
            script.new_go(number)
            summary = await self.summary(given, outcomes, f"Go {number}: internal_summary(given, outcomes), the summary the go is given,")
            began = time.monotonic()
            returned = await self.go(number, summary)
            seconds = time.monotonic() - began
            try:
                outcome = _json({key: value for key, value in returned.items() if key != "commission"})
            except (TypeError, ValueError) as exc:
                raise self.wrong(TASK, f"Go {number}: the outcome go returned is not JSON: {exc}.") from None
            if "commission" in returned:
                outcome["commissioned"] = await self.commission(number, summary, returned["commission"])
            outcomes.append(outcome)
            entry = {
                "go": number, "outcome": outcome, "calls": copy.deepcopy(script.calls), "seconds": seconds,
                "credit_before": None, "credit_after": None, "fit": None, "stop": None,
            }
            script.made.append(entry)
            before = record[-1]["credit_after"] if record else await self.credit(given, [], number)
            after = await self.credit(given, outcomes, number)
            entry.update(credit_before=before, credit_after=after)
            record.append({"go": number, "credit_before": before, "credit_after": after, "outcome": outcome})
            await self.fit(number, record, entry)
        how = "as many as were asked for" if goes is not None else (
            f"one for each value of the choice, at least {FEWEST_GOES} and at most {MOST_GOES}"
        )
        stood_in = (
            f"; the {script.child_runs} child runs commissioned were each stood in for by a scripted report"
            if script.child_runs
            else ""
        )
        return f"{number} goes were made, {how}; the stop rule was asked after each and ended none of them{stood_in}."

    # -- a go that commissions: each child's run stood in for, as one go of this Episode --

    def commission_list(self, number: int, commission: Any) -> list[tuple[str, Any]]:
        """The children and requests of a go's commission, as the runner takes them; ``_Ended`` when it is wrong."""
        shape = (
            'it must be a list of {"child": <name>, "request": <what msg_to_child makes the message from>}, '
            'each with "seconds": <a number above 0> beside them when the run is given a time'
        )
        if not isinstance(commission, list):
            raise self.wrong(TASK, f"Go {number}: go returned commission={commission!r}; {shape}.")
        named = []
        for index, item in enumerate(commission, start=1):
            if not (
                isinstance(item, dict)
                and set(item) in ({"child", "request"}, {"child", "request", "seconds"})
                and isinstance(item["child"], str)
                and ("seconds" not in item or (_finite(item["seconds"]) and item["seconds"] > 0))
            ):
                raise self.wrong(TASK, f"Go {number}: commission entry {index} is {item!r}; {shape}.")
            try:
                named.append((item["child"], _json(item["request"])))
            except (TypeError, ValueError) as exc:
                raise self.wrong(TASK, f"Go {number}: the request of commission entry {index} is not JSON: {exc}.") from None
        return named

    async def going_on(self, file: str, what: str, work: Callable[[], Any]) -> tuple[bool, Any]:
        """``(True, what work gives)``, or ``(False, the finding)`` when it raised; the goes end only when it ran over,
        since a part still running would be left behind with every later go."""
        try:
            return True, await self.part(file, what, work)
        except _Ended as end:
            if self.script.ran_over.is_set():
                raise
            return False, end.words

    async def commission(self, number: int, summary: dict[str, Any], commission: Any) -> list[dict[str, Any]]:
        """The go's ``"commissioned"`` entries, in the runner's shape, each child's run stood in for."""
        named = self.commission_list(number, commission)
        if not named:
            return []
        missing = [file for file, part in ((TO_CHILD, "msg_to_child"), (FROM_CHILD, "read_from_child")) if part not in self.folder.parts]
        if missing:
            for file in missing:
                self.script.find(
                    file, f"Go {number} commissions {', '.join(name for name, _ in named)}, and {self.folder.name}/{file} "
                    "is missing; it is needed to commission a child, so a run of this Episode fails at this go."
                )
            words = (
                " and ".join(f"{self.folder.name}/{file}" for file in missing)
                + f" {'is' if len(missing) == 1 else 'are'} missing, so no child could be commissioned"
            )
            return [{"child": name, "request": request, "failed": words} for name, request in named]
        writer = self.folder.parts["msg_to_child"].msg_to_child
        paths = folder_paths_in(self.folder.path)
        messages = []
        for name, request in named:
            messages.append(await self.going_on(
                TO_CHILD, f"Go {number}: msg_to_child({name!r}, summary, request)",
                lambda name=name, request=request: writer(name, copy.deepcopy(summary), copy.deepcopy(request)),
            ))
        commissioned = []
        for (name, request), (made, message) in zip(named, messages):
            entry: dict[str, Any] = {"child": name, "request": request}
            report, goes = self.stand_in(number, name, paths, message) if made else (None, message)
            if report is None:
                entry["failed"] = goes
            else:
                entry.update(await self.taken(number, name, report, goes, summary))
            commissioned.append(entry)
        return commissioned

    def stand_in(self, number: int, name: str, paths: Mapping[str, Path], message: Any) -> tuple[Optional[dict[str, Any]], Any]:
        """``(report, goes)`` of a stand-in for the child's run, or ``(None, the runner's words)`` when the runner would
        record it as failed: no child of that name, a folder that does not load, a message the child refuses."""
        path = f"{self.folder.name}/{name}"
        if name not in paths:
            seen = f"there is no child Episode named '{name}'; there are: {', '.join(sorted(paths)) or 'none'}."
            return None, f"The run of {path} failed: {seen}"
        try:
            child = load(paths[name])
        except EpisodeFolderError as error:
            return None, f"The run of {path} failed: its folder does not load: {' '.join(error.problems)}"
        try:
            refused = message_problems(child, message)
            if refused:
                self.script.find(
                    TO_CHILD,
                    f"Go {number}: the message msg_to_child made for {name} is refused by it, as a run refuses "
                    f"it: {' '.join(refused)}",
                )
                return None, f"The run of {path} failed: the message it was sent was refused: {' '.join(refused)}"
            try:
                sent = _json(message)
            except (TypeError, ValueError) as exc:
                return None, f"The run of {path} failed: the message to {path} is not JSON: {exc}."
            if self.script.fails("child", name, sent):
                return None, f"The run of {path} failed: {self.script.failed()}"
            self.script.child_runs += 1
            planted = "\n".join(self.script.reported())
            settled = bool(planted) or (not self.script.empty and self.script.child_runs % 2 == 1)
            asked = list(sent["asked"])
            report = {
                "found": {piece: planted or f"scripted {piece}" for piece in asked} if settled else {},
                "not_settled": {} if settled else {piece: NOT_SETTLED_WHY for piece in asked},
                "needs": [],
            }
            goes = _stand_in_goes()
            self.script.last_runs[name] = {
                "run": f"scripted run {self.script.child_runs}",
                "folder": content_hash(paths[name]),
                "message": sent,
                "settings": _recordable(child.settings, child.path),
                "goes": goes,
            }
            return report, goes
        finally:
            release(child)

    async def taken(self, number: int, name: str, report: dict[str, Any], goes: list[dict[str, Any]], summary: dict[str, Any]) -> dict[str, Any]:
        """``{"taken": ...}`` from the parent's ``read_from_child``, or ``{"failed": words}`` naming that file."""
        reader = self.folder.parts["read_from_child"].read_from_child
        made, taken = await self.going_on(
            FROM_CHILD, f"Go {number}: read_from_child({name!r}, report, summary, goes)",
            lambda: reader(name, copy.deepcopy(report), copy.deepcopy(summary), copy.deepcopy(goes)),
        )
        if not made:
            return {"failed": taken}
        try:
            return {"taken": _json(taken)}
        except (TypeError, ValueError) as exc:
            return {"failed": self.script.find(FROM_CHILD, f"Go {number}: what read_from_child took from {name!r} is not JSON: {exc}.")}


def _stand_in_goes() -> list[dict[str, Any]]:
    """Two goes of a child's run in the runner's shape: credit rises on the first, and the stop rule ends the second."""
    return [
        {
            "go": number, "outcome": {}, "calls": [], "seconds": CLOCK_STEP, "credit_before": before,
            "credit_after": 1.0, "fit": {"fitted": True, "expected_next_gain": gain, "upper": gain}, "stop": number == 2,
        }
        for number, before, gain in ((1, 0.0, 1.0), (2, 1.0, 0.0))
    ]


async def scripted_goes(
    folder: EpisodeFolder,
    message: Any,
    goes: Optional[int] = None,
    planted: Optional[list[str]] = None,
    *,
    first_half: bool = False,
    in_bulk: bool = False,
    empty: bool = False,
    failing: bool = False,
    started: Optional[float] = None,
    one_way_failing: bool = False,
    then_planted: Optional[list[str]] = None,
    last_go_only: bool = False,
    failing_quietly: bool = False,
    records: Optional[list[Any]] = None,
    refusing: Optional[str] = None,
    no_hand_in: Optional[Any] = None,
) -> dict[str, Any]:
    """Make goes of ``folder``'s own task on ``message`` as the runner makes them, with scripted tools.

    ``message`` is what a parent sends (``{"settle", "for", "asked",
    "given"}``); ``goes`` how many goes to make, by default one for each value
    of the choice the task's answer form offers (at least 3, at most 8);
    ``planted`` lines of text every stood-in command's output, read of a
    file and search of files also holds, each on a line of its own after
    what it returns anyway, and a stood-in child's report holds as what it
    found. ``first_half`` plants them on the goes of the first half only;
    ``in_bulk`` has the tools return them in the opposite order with
    ``FILLER_LINES`` around them (a child's report holds them alone, as
    without it); ``empty`` makes a command print ``NOTHING_LINE`` alone of
    its own, a file nobody wrote read as holding it alone, and a stood-in
    child settle nothing; ``failing`` makes every
    stood-in command, file tool and child run come back failed, holding
    ``FAILURE_LINE``; ``one_way_failing`` makes only the first such step come
    back failed, holding ``WAY_FAILURE_LINE``, and that same step again
    whenever it is taken, while every other step comes back as it would;
    ``started`` is the time the scripted clock starts from, for two makings
    to read the same clock. ``then_planted`` (with ``first_half``) are the
    lines the goes of the second half return in place of nothing;
    ``last_go_only`` plants the planted lines on the last go alone;
    ``failing_quietly`` makes the first command, and the same command again,
    come back with exit code 0 printing ``QUIET_FAILURE_LINE``; ``records``,
    JSON objects every command prints run together on one line and nothing
    else; ``refusing``, "answer" or "ask", refuses every ask of the model (an
    answer that could not be used, or an ask the service refused);
    ``no_hand_in``, file names, makes every write and patch of a file, and
    every command that names one of them, come back failed with
    ``HAND_IN_FAILURE_LINE``.
    Returns ``{"goes", "scripted", "findings", "choices", "ended",
    "planted_in", "planted_by_tools", "failed_in", "shown", "held_back_in",
    "raised_on"}``:

    - ``goes``: one entry per go made, as a parent is handed them: ``{"go",
      "outcome", "calls", "seconds", "credit_before", "credit_after", "fit",
      "stop"}``, each call ``{"call", "tool", "library", "arguments"}`` with
      ``"returned"`` or ``"raised"``; a go that commissioned holds the
      runner's ``"commissioned"`` entries in its outcome.
    - ``scripted``: per go begun, ``{"go", "asks"}``, each ask ``{"call",
      "choice", "answer", "admitted", "at_try", "tries"}``, each try
      ``{"answer", "admitted"}`` with ``"refused"`` (the refusal's words) or
      ``"raised"`` when it was not admitted.
    - ``findings``: per file of the folder whose job it is, plain sentences.
    - ``choices``: the values of the choice of step in the form, or None.
    - ``ended``: why the goes ended, in words.
    - ``planted_in``, ``failed_in``: the goes on which something that came
      back held the planted lines, and on which something came back failed.
    - ``planted_by_tools``: the goes of ``planted_in`` on which a tool
      returned the planted lines; on the others only a child's report did.
    - ``shown``: every ask of the model as the task handed it over, ``{"go",
      "role", "instructions", "text", "admit", "form"}``, the check itself
      among them, so it is no JSON.
    - ``held_back_in``: the goes on which a step that would hand in the
      result was refused, with ``no_hand_in``.
    - ``raised_on``: the go whose ``go`` raised, or None.
    """
    script = _Script(
        folder, planted, goes, first_half, in_bulk, empty, failing, started, one_way_failing,
        then_planted=then_planted, last_go_only=last_go_only, failing_quietly=failing_quietly, records=records,
        refusing=refusing, no_hand_in=no_hand_in,
    )
    try:
        ended = await _Goes(script).run(message, goes)
    except _Ended as end:
        ended = end.words
    return {
        "goes": script.made,
        "scripted": script.scripted,
        "findings": script.findings,
        "choices": script.choices,
        "ended": ended,
        "planted_in": script.planted_in,
        "planted_by_tools": script.planted_by_tools,
        "failed_in": script.failed_in,
        "shown": script.shown,
        "held_back_in": script.held_back_in,
        "raised_on": script.raised_on,
    }
