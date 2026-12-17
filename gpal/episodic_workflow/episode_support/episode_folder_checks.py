"""Checks of an Episode folder, for whoever builds or revises one.

Each check tries the folder's own files on what the caller gives and returns
``{"passed", "tried", "seen", "reason"}``: what was tried, what came back, and
in plain words why that passes or not. The results are facts for a designer to
act on; nothing here refuses a folder, runs it as a run would or changes it.

The folder's parts are what is tried, so they are called: credit, fit and
should_stop, the functions of its messages, and go. A go of its task is made
only by a_go_can_be_made, and by a_go_can_adjust when it is given made-up
inputs; such a dry go is handed stand-ins for its bound tools. The library's
run_command, ask_model and file tools are never called: a stand-in that takes
what the real tool takes answers in its form, a command handed to run_command
is read, as a shell and Python read it, and never run, and no file is read or
written. Only the
library's functions that change nothing, its printed-number functions, its
statistical tests and its clock, are called for real. Any other bound function, the
folder's own or another module's, is not called and gives back {}, and the
check says so.

A file that raises while being tried is something seen, not a crash of the
check, so a designer learns which file failed and how. Every check loads the
folder only for as long as it looks and releases it after, so checking a folder
again and again during a long run leaves no modules behind.

An Episode a designing Episode builds binds its own copies of the library's
functions, in its own support (``support/`` of its folder); an example Episode
of the library binds the library's, and GPAL's own Episodes GPAL's support
(``library_copies``). A tool is known as the library's function it is wherever
its copy stands, so a stand-in answers for a copy as for the library's own.
"""

from __future__ import annotations

import ast
import collections
import contextlib
import contextvars
import copy
import functools
import inspect
import json
import math
import os
import reprlib
import sys
from pathlib import Path
from typing import Any, Callable, Mapping

from gpal.episodic_workflow.episode_support import clock, printed_numbers, statistical_tests
from gpal.episodic_workflow.episode_support.file_tools import (
    LINES_AT_ONCE,
    MATCHES_AT_ONCE,
    line_said,
    patch_file,
    read_file,
    search_files,
    write_file,
)
from gpal.episodic_workflow.episode_support.episode_folder_checks_commands import cannot_read, given_as
from gpal.episodic_workflow.episode_support.library_copies import (
    GPAL_SUPPORT,
    LIBRARY_PACKAGE,
    SUPPORT,
    key_of,
    kin_of,
    library_holds,
    place_of,
    shared_modules,
    support_copy,
    tool_key,
)
from gpal.episodic_workflow.episode_support.model_asking import Rejection, ask_model
from gpal.episodic_workflow.episode_support.printed_numbers import ROW_KEYS, row_forms
from gpal.episodic_workflow.episode_support.stop_rules import ROUNDING, declared_most
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from episode_runtime.episode_folder import EpisodeFolder, EpisodeFolderError, folder_paths_in, loaded
# The same rules a run applies to a message, a report and a fit result, so a
# designer is told exactly what a run would refuse.
from episode_runtime.episode_folder_messages import message_problems, report_problems
from episode_runtime.episode_folder_run import check_fit, library_name

__all__ = [
    "RECORD_KINDS",
    "a_go_can_adjust",
    "a_go_can_be_made",
    "asked_is_offered",
    "binds_library_tools",
    "built_around_used",
    "credit_responds",
    "estimator_behaviour",
    "folder_loads",
    "report_is_a_report",
    "reports_rows",
    "runs_its_own_chain",
    "sheet_rows",
]


class HowFarACheckLooks:
    """How far a check looks before it stops looking: plumbing, so that a check itself always ends.

    A check walks a stop rule over a made-up record and makes dry goes, and
    the folder decides what comes of that: a rule may never stop, and a go
    may call its tools for ever, since a stand-in answers the same every
    time. These numbers end the check there. They limit how far it looks,
    never an Episode, and what a check says names the number it looked to,
    saying nothing past it.
    """

    # A record in which no go gains anything is walked for this many times the longest record given, and never
    # for fewer goes than the least: long enough that a fit which lowers its hope a little with every go without
    # gain gets below what it waits for.
    times_the_longest_record = 4
    goes_without_gain_at_least = 60
    # A dry go is answered this many calls of its tools; its next call ends it.
    calls_of_a_dry_go = 200


# The modules of the library whose functions change nothing (they work numbers out, or read the time), by the key
# their functions are known by wherever the copy stands, so that a dry go calls them for real.
_CALLED_FOR_REAL = tuple(f"{module.__name__.rpartition('.')[2]}." for module in (clock, printed_numbers, statistical_tests))

# The piece of a message under "given" that holds what an Episode is built around, as its parent hands it.
SITUATION = "situation"

# The kinds of made-up record estimator_behaviour takes, and what each asks of
# the stop rule.
RECORD_KINDS = {
    "credit_still_coming": "credit is still coming in these records, so the stop rule should not stop on any of their goes",
    "nothing_coming": "credit has stopped coming in these records, so the stop rule should stop by their last go",
    "nothing_earned_yet": "nothing could have been earned yet in these records, so the stop rule should not stop on any of their goes",
}


def _result(passed: bool, tried: Any, seen: Any, reason: str) -> dict[str, Any]:
    return {"passed": passed, "tried": tried, "seen": seen, "reason": reason}


def _not_loaded(path: str | Path, problems: list[str], tried: Any) -> dict[str, Any]:
    return _result(
        False,
        tried,
        {"load_problems": problems},
        f"The folder at {path} does not load, so nothing else was tried: " + " ".join(problems),
    )


def _on_folder(path: str | Path, tried: Any, look: Callable[[EpisodeFolder], dict[str, Any]]) -> dict[str, Any]:
    """``look(folder)`` on the folder at ``path``, released when it returns; or why the folder does not load."""
    with contextlib.ExitStack() as stack:
        try:
            folder = stack.enter_context(loaded(path))
        except EpisodeFolderError as error:
            return _not_loaded(path, error.problems, tried)
        return look(folder)


def _raised(exc: BaseException) -> str:
    return f"raised {type(exc).__name__}: {exc}"


def _finite(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _plain(value: Any) -> Any:
    """``value`` as JSON carries it; what JSON cannot carry is shown as its repr."""
    return json.loads(json.dumps(value, default=repr))


def folder_loads(path: str | Path) -> dict[str, Any]:
    """Whether the folder loads and each of its files supplies what it must."""
    tried = f"loading the folder at {path} as the method loop loads an Episode folder"

    def look(folder: EpisodeFolder) -> dict[str, Any]:
        return _result(
            True,
            tried,
            {"parts": sorted(folder.parts)},
            f"The folder loads and every part it holds supplies what it must: {', '.join(sorted(folder.parts))}.",
        )

    return _on_folder(path, tried, look)


def _layers(tool: Callable[..., Any]) -> list[Any]:
    """Each function or class that calling ``tool`` passes through, outermost first.

    Partials, bound methods and wrappers (``__wrapped__``) are followed in;
    an object called through its class's ``__call__`` is its class.
    """
    layers: list[Any] = []
    target: Any = tool
    while True:
        if isinstance(target, functools.partial):
            target = target.func
        elif inspect.ismethod(target):
            target = target.__func__
        elif inspect.isfunction(target) or inspect.isclass(target) or inspect.isbuiltin(target):
            layers.append(target)
            inner = getattr(target, "__wrapped__", None)
            if inner is None or any(inner is seen for seen in layers):
                return layers
            target = inner
        else:
            layers.append(type(target))
            return layers


def _qualified(target: Any) -> str:
    return f"{target.__module__}.{target.__qualname__}"


def _written_in(target: Any, folder: Path) -> str | None:
    """The file of ``folder`` that defines ``target``, relative to it; None when no file of it is seen to.

    Both the file its code was compiled from and the file of the module it
    names are looked at. A wrapper copies the module name of what it wraps, so
    its code's file is looked at first.
    """
    code = getattr(target, "__code__", None)
    module_file = getattr(sys.modules.get(getattr(target, "__module__", None) or ""), "__file__", None)
    root = Path(os.path.realpath(folder))
    for file in (code.co_filename if code is not None else None, module_file):
        if file and Path(os.path.realpath(file)).is_relative_to(root):
            return Path(os.path.realpath(file)).relative_to(root).as_posix()
    return None


def _own_files(folder: Path) -> list[Path]:
    """The folder's own Python files: not those of the child Episode folders inside it, not bytecode caches."""
    children = list(folder_paths_in(folder).values())
    return sorted(
        file
        for file in folder.rglob("*.py")
        if "__pycache__" not in file.parts and not any(file.is_relative_to(child) for child in children)
    )


def _named_tools(folder: Path) -> dict[str, list[str]]:
    """Each literal name used as ``tools["name"]`` in the folder's own files, with the files that use it."""
    named: dict[str, list[str]] = {}
    for file in _own_files(folder):
        try:
            tree = ast.parse(file.read_text(encoding="utf-8"), filename=str(file))
        except SyntaxError:
            # A file no part imports may be half-written; it names nothing a go can call.
            continue
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Subscript)
                and isinstance(node.value, ast.Name)
                and node.value.id == "tools"
                and isinstance(node.slice, ast.Constant)
                and isinstance(node.slice.value, str)
            ):
                where = named.setdefault(node.slice.value, [])
                relative = file.relative_to(folder).as_posix()
                if relative not in where:
                    where.append(relative)
    return named


# The library tools through which a go can show a model what came back and let it choose what to do next, by key.
_MODEL_TOOLS = {key_of(ask_model)}


#: Where a bound tool comes from, as ``_origin`` tells it: a copy in the folder's own support, the library itself,
#: GPAL's private support, the folder's own code elsewhere, or outside all of them.
_OWN_SUPPORT, _LIBRARY, _GPAL_SUPPORT, _FOLDER, _OUTSIDE = "own_support", "library", "gpal_support", "folder", "outside"
#: The places whose functions are the library's functions, wherever the copy stands, and are stood in for by key.
_KNOWN = (_OWN_SUPPORT, _LIBRARY, _GPAL_SUPPORT)


def _origin(tool: Callable[..., Any], folder: Path) -> tuple[str, str]:
    """Where ``tool`` comes from, and its name.

    A wrapper written in the folder runs the folder's code first, whatever it
    wraps, so the first of the layers calling it passes through (partials,
    bound methods, wrappers) that is written in the folder's own files says
    where it is from. One written in the folder's own support, ``support/<module>.py``,
    is ``(_OWN_SUPPORT, "support.<module>.<name>")``; one written anywhere else in
    the folder is the folder's own, ``(_FOLDER, its file)``, whatever it wraps
    or is named. A tool none of whose layers is written in the folder is
    named as a run names it (``library_name``): the very object a module of
    the library holds is ``_LIBRARY``, one of GPAL's support ``_GPAL_SUPPORT``,
    one another module holds (os.getpid, subprocess.run) ``_OUTSIDE``. One a
    run cannot name (code made with exec, a module name set by hand) is the
    folder's own, from episode.py, whose TOOLS binds it.
    """
    for layer in _layers(tool):
        written = _written_in(layer, folder)
        if written is None:
            continue
        stem = support_copy(written)
        if stem is not None and isinstance(getattr(layer, "__qualname__", None), str):
            return _OWN_SUPPORT, f"{SUPPORT}.{stem}.{layer.__qualname__}"
        return _FOLDER, written
    named = library_name(tool, folder)
    if named is None:
        return _FOLDER, "episode.py"
    if named.startswith(f"{LIBRARY_PACKAGE}."):
        return _LIBRARY, named
    if named.startswith(f"{GPAL_SUPPORT}."):
        return _GPAL_SUPPORT, named
    return _OUTSIDE, named


def _kind(where: str, named: str) -> str | None:
    """The key a tool is stood in for by: that of the library's function it is, wherever its copy stands; None for
    the folder's own code and for what comes from outside."""
    return tool_key(named) if where in _KNOWN else None


def _from_where(where: str, named: str) -> str:
    """Where a tool comes from, in words."""
    return {
        _OWN_SUPPORT: f"this Episode's own copy in its support ({named})",
        _LIBRARY: f"the library itself ({named})",
        _GPAL_SUPPORT: f"GPAL's private support ({named})",
        _FOLDER: f"defined in this folder ({named})",
    }.get(where, f"from outside the library ({named})")


# Where the tools of an Episode folder are bound from, by where the folder is (``library_copies.place_of``), and how
# that is said.
_PLACE_WORDS = {
    _OWN_SUPPORT: "its own support, a copy of the library's function in support/ of the folder",
    _LIBRARY: "the library, since it is an example Episode of the library",
    _GPAL_SUPPORT: "GPAL's private support, since it is one of GPAL's own Episodes",
}


def _where_tools_come_from(folder: EpisodeFolder) -> tuple[dict[str, str], list[str], list[str], list[str]]:
    """Where each tool in TOOLS comes from; the ones bound from where they should come from; those bound from
    anywhere else, each with where; and the bound names that reach a model.

    Where a tool comes from is told as ``_origin`` tells it. The place it
    should come from is the folder's (``library_copies.place_of``): an
    Episode a designing Episode builds binds copies in its own support, each a
    copy of a function the library holds under that module and name; an
    example Episode of the library binds the library's; GPAL's own Episodes
    bind GPAL's support.
    """
    place = place_of(folder.path)
    tools: dict[str, str] = {}
    bound_right: list[str] = []
    elsewhere: list[tuple[str, str, str]] = []
    reach: list[str] = []
    for name, tool in folder.parts["episode"].TOOLS.items():
        where, named = _origin(tool, folder.path)
        right = where == place and (where != _OWN_SUPPORT or library_holds(tool_key(named)))
        tools[name] = named if right else _from_where(where, named)
        if right:
            bound_right.append(name)
        else:
            elsewhere.append((name, where, named))
        # Whether a tool reaches a model is the function's, wherever it was bound from; where is binds_library_tools's.
        if _kind(where, named) in _MODEL_TOOLS:
            reach.append(name)
    return tools, bound_right, elsewhere, reach


def _copy_it(named: str) -> str:
    """How the library's function a tool names is copied into an Episode's own support and bound, in words."""
    key = tool_key(named) or named
    stem, _, function = key.partition(".")
    source = shared_modules().get(stem)
    if source is None:
        return f"{named}: no module of the library holds it; bind a copy of a library function instead"
    return (
        f"{named}: copy the library's {LIBRARY_PACKAGE}/{source} into the folder as {SUPPORT}/{stem}.py and bind the "
        f"copy, from .{SUPPORT}.{stem} import {function}"
    )


def _elsewhere_words(place: str, elsewhere: list[tuple[str, str, str]]) -> list[str]:
    """Why each tool bound from anywhere but where the folder's tools come from is not, and what to do instead."""
    words: list[str] = []
    by_where: dict[str, list[tuple[str, str]]] = {}
    for name, where, named in elsewhere:
        by_where.setdefault(where, []).append((name, named))
    for where, bound in by_where.items():
        listed = ", ".join(f"{name} ({named})" for name, named in bound)
        if where == _FOLDER:
            words.append(
                f"TOOLS binds functions written in this folder outside its support: {listed}. One made in the folder "
                "is the folder's own, whatever name, module or wrapper it is given; it is no copy of a library "
                "function, so the checks and tests cannot stand in for it."
            )
        elif where == _OWN_SUPPORT:
            words.append(
                f"TOOLS binds functions in this folder's support that no module of the library holds under that "
                f"module and name: {listed}. A tool in support is a copy of a library function, under the library "
                "module's name."
            )
        elif where == _GPAL_SUPPORT:
            words.append(
                f"TOOLS binds GPAL's private support ({GPAL_SUPPORT}): {listed}. That support is GPAL's own and is not "
                "the library; an Episode does not bind it."
            )
        elif where == _LIBRARY:
            words.append(
                f"TOOLS binds the library's own functions ({LIBRARY_PACKAGE}): {listed}. The library is what an Episode "
                "copies from, and an Episode built from it binds its own copy, so that it can be changed there."
            )
        else:
            words.append(
                f"TOOLS binds functions from outside the library: {listed}. Such a function is not one of the library's "
                "tools: what it runs does not act through the run's terminal, and nothing it returns is a command of "
                "the run."
            )
    if place == _OWN_SUPPORT:
        modules = shared_modules()
        copies = [
            _copy_it(named)
            for _, where, named in elsewhere
            if where != _FOLDER and (tool_key(named) or "").partition(".")[0] in modules
        ]
        example = (
            f"for example the library's {LIBRARY_PACKAGE}/{modules.get('model_asking', 'model_asking/model_asking.py')} "
            f"copied as {SUPPORT}/model_asking.py, then in episode.py from .{SUPPORT}.model_asking import ask_model and "
            'TOOLS = {"ask_model": ask_model}'
        )
        words.append(
            "Copy each tool's function from the library into this Episode's own support, with the library modules it "
            "imports, and bind the copy: " + ("; ".join(copies) if copies else example) + "."
        )
    else:
        words.append(f"Bind each tool from {_PLACE_WORDS[place]}.")
    return words


def binds_library_tools(path: str | Path) -> dict[str, Any]:
    """Whether the folder's TOOLS are bound from where its tools come from and bind every tool its task names.

    An Episode a designing Episode builds binds its own copies of the
    library's functions: each tool is written in the folder's own support
    (``support/<module>.py``) and is a copy of a function the library holds
    under that module and name. Binding the library itself, GPAL's private
    support, a function written elsewhere in the folder or one from outside is
    refused, in words that say which library file to copy into support. An
    example Episode inside the library binds the library's functions, and
    GPAL's own Episodes bind GPAL's support (``_where_tools_come_from``). Every
    ``tools["name"]`` with a literal name in the folder's own files must be
    bound in TOOLS. Seen: where each bound tool comes from, the names used but
    not bound, and which bound names are the library's ask_model
    (whether a go calls it is a_go_can_adjust's to say).
    """
    tried = {
        "how": "where each function in TOOLS of episode.py is written: in the folder's own support as a copy of a "
        "function the library holds under that module and name (in an example Episode of the library, the library's "
        "own function), and every tools[\"name\"] with a literal name in the folder's own files, read with ast"
    }

    def look(folder: EpisodeFolder) -> dict[str, Any]:
        place = place_of(folder.path)
        tools, _, elsewhere, reach = _where_tools_come_from(folder)
        named = _named_tools(folder.path)
        unbound = sorted(name for name in named if name not in tools)
        seen = {"tools": tools, "named_but_not_bound": unbound, "reach_a_model": reach}

        words = _elsewhere_words(place, elsewhere) if elsewhere else []
        if unbound:
            words.append(
                "The task names tools TOOLS does not bind, so a go that calls one fails: "
                + "; ".join(f"tools[{name!r}] in {', '.join(named[name])}" for name in unbound)
                + "."
            )
        if not words:
            words.append(f"Every tool in TOOLS is bound from {_PLACE_WORDS[place]}, and every tool the task names is bound.")
        return _result(not elsewhere and not unbound, tried, seen, " ".join(words))

    return _on_folder(path, tried, look)


async def a_go_can_adjust(path: str | Path, message: Any = None, outcomes: list[Any] = ()) -> dict[str, Any]:
    """Whether a go of the folder's task calls a library tool that reaches a model: the library's ask_model.

    Given the made-up ``message`` and ``outcomes`` a_go_can_be_made takes,
    the same two dry goes are made, and what is seen is whether either called
    one of them with a call it takes. Without them no go is made: what is
    seen is what TOOLS binds, and that whether a go calls it is not yet known.
    Where a tool comes from is told as binds_library_tools tells it, so a
    function written in the folder that wraps one of them or takes its name is
    the folder's own and does not count.

    Seen: ``reach_a_model``, the bound names that are the library's
    ask_model; ``tools``, every bound name; ``dry_goes``, None when no go was
    made, ``{"not_made": why}`` when its summary could not be, and otherwise,
    for ``first_go`` and ``after_outcomes``, each call made
    (``{"tool", "fits"}``); and ``called_a_model``, the bound names of the
    library's ask_model a go called with a call that fits, None
    when no go was made. Passed when a go called one; when no go was made,
    when TOOLS binds one.
    """
    outcomes = list(outcomes)
    tried = {
        "how": "where each function in TOOLS of episode.py comes from, as binds_library_tools finds it"
        + (
            "; then the two dry goes a_go_can_be_made makes, on the made-up message and outcomes, and which tools "
            "they called"
            if message is not None
            else "; no made-up message was given, so no go was made"
        ),
        "outcomes": len(outcomes),
    }
    with contextlib.ExitStack() as stack:
        try:
            folder = stack.enter_context(loaded(path))
        except EpisodeFolderError as error:
            return _not_loaded(path, error.problems, tried)
        return await _a_go_can_adjust(folder, message, outcomes, tried)


async def _a_go_can_adjust(folder: EpisodeFolder, message: Any, outcomes: list[Any], tried: Any) -> dict[str, Any]:
    tools, _, elsewhere, reach = _where_tools_come_from(folder)
    written_here = [f"{name} ({named})" for name, where, named in elsewhere if where == _FOLDER]
    seen: dict[str, Any] = {"reach_a_model": reach, "tools": list(tools), "dry_goes": None, "called_a_model": None}
    not_made = "no made-up message and outcomes were given"
    if message is not None:
        made = _summaries(folder, message, outcomes)
        if isinstance(made, str):
            seen["dry_goes"] = {"not_made": made}
            not_made = f"its summary could not be made: {made}"
        else:
            goes = {"first_go": await _one_go(folder, made[0]), "after_outcomes": await _one_go(folder, made[1])}
            seen["dry_goes"] = {
                key: [{"tool": call["tool"], "fits": call["fits"]} for call in each["calls"]] for key, each in goes.items()
            }
            calls = [call for each in seen["dry_goes"].values() for call in each]
            seen["called_a_model"] = sorted({call["tool"] for call in calls if call["fits"] and call["tool"] in reach})
    seen = _plain(seen)
    own = (
        "Written in this folder, and so its own even where it wraps the library's or takes its name: "
        f"{', '.join(written_here)}."
        if written_here
        else ""
    )
    if not reach:
        words = (
            f"TOOLS binds {', '.join(tools) or 'nothing'} and no library tool that reaches a model, so every go of "
            "this Episode is fixed code: nothing in it can look at what came back and adjust. A go that asks the "
            "model what to do next (ask_model), shown what came back, can. A finished program held as text in "
            f"task.py and run step by step is a script, not an Episode. {own}"
        )
        return _result(False, tried, seen, words.strip())
    bound = f"TOOLS binds {', '.join(reach)}, the library's ask_model, through which a go can reach a model"
    if seen["called_a_model"] is None:
        return _result(
            True,
            tried,
            seen,
            f"{bound}. Whether a go calls {'it' if len(reach) == 1 else 'them'} is not yet known: no go was made, "
            f"because {not_made}. Given them, this check makes the dry goes a_go_can_be_made makes and says which "
            "tools they called.",
        )
    if seen["called_a_model"]:
        return _result(
            True,
            tried,
            seen,
            f"In the dry goes made on the made-up inputs, a go called {', '.join(seen['called_a_model'])}, the "
            "library's ask_model, so a go reaches a model, which can look at what came back and choose "
            "what to do next.",
        )
    labels = _labels(outcomes)
    did = "; ".join(
        f"{labels[key]} called {', '.join(dict.fromkeys(call['tool'] for call in calls)) or 'no tool'}"
        for key, calls in seen["dry_goes"].items()
    )
    misfits = sorted({call["tool"] for calls in seen["dry_goes"].values() for call in calls if call["tool"] in reach})
    words = [
        f"{bound}, but neither dry go made on the made-up inputs called {'it' if len(reach) == 1 else 'any of them'} "
        f"with a call it takes: {did}. As written, every go of this Episode is fixed code: nothing in it looks at "
        "what came back and adjusts. A go that asks the model what to do next, shown what came back, can."
    ]
    if misfits:
        words.append(
            f"A call of {', '.join(misfits)} that does not fit what it takes reaches no model; a_go_can_be_made "
            "says why it does not fit."
        )
    return _result(False, tried, seen, " ".join(words))


def _credit_of(folder: EpisodeFolder, summary: Any) -> tuple[float | None, str | None]:
    try:
        value = folder.parts["credit"].credit(copy.deepcopy(summary))
    except Exception as exc:  # the Episode's own code: report it to the designer
        return None, _raised(exc)
    if not _finite(value):
        return None, f"returned {value!r}, which is not a finite number"
    return float(value), None


def credit_responds(
    path: str | Path,
    summaries_more_established_each: list[Any],
    unrelated_pairs: list[Any],
) -> dict[str, Any]:
    """Whether the folder's credit follows what its goal is about.

    A summary here is what the folder's ``internal_summary(given, outcomes)``
    would return. ``summaries_more_established_each`` are made-up summaries,
    each more established than the one before it: credit must never read one
    as less than the one before, and must read the last as more than the first.
    ``unrelated_pairs`` are pairs of summaries that differ only in something the
    goal is not about: credit must read both of a pair the same.
    """
    summaries = list(summaries_more_established_each)
    pairs = [tuple(pair) for pair in unrelated_pairs]
    tried = {
        "summaries_more_established_each": len(summaries),
        "unrelated_pairs": len(pairs),
        "how": "credit(summary) on each summary given",
    }
    return _on_folder(path, tried, lambda folder: _credit_responds(folder, summaries, pairs, tried))


def _credit_responds(folder: EpisodeFolder, summaries: list[Any], pairs: list[tuple], tried: Any) -> dict[str, Any]:
    failures: list[str] = []
    readings: list[dict[str, Any]] = []
    for index, summary in enumerate(summaries, start=1):
        value, wrong = _credit_of(folder, summary)
        readings.append({"summary": index, "credit": value} if wrong is None else {"summary": index, "wrong": wrong})
        if wrong is not None:
            failures.append(f"credit on summary {index} {wrong}.")
    numbers = [reading.get("credit") for reading in readings]
    for index in range(1, len(numbers)):
        before, after = numbers[index - 1], numbers[index]
        if before is not None and after is not None and after < before:
            failures.append(
                f"credit read summary {index + 1} as {after} and summary {index} as {before}, "
                f"though summary {index + 1} is the more established: more established reads as less."
            )
    if len(numbers) >= 2 and None not in numbers and not numbers[-1] > numbers[0]:
        failures.append(
            f"credit read the last summary as {numbers[-1]} and the first as {numbers[0]}: "
            "it does not rise as the summaries become more established."
        )

    pair_readings: list[dict[str, Any]] = []
    for index, pair in enumerate(pairs, start=1):
        if len(pair) != 2:
            failures.append(f"unrelated pair {index} holds {len(pair)} summaries, not two.")
            pair_readings.append({"pair": index, "wrong": f"holds {len(pair)} summaries"})
            continue
        (first, first_wrong), (second, second_wrong) = (_credit_of(folder, summary) for summary in pair)
        pair_readings.append({"pair": index, "credit": [first, second]})
        if first_wrong or second_wrong:
            pair_readings[-1]["wrong"] = [first_wrong, second_wrong]
            failures.append(f"credit on unrelated pair {index} {first_wrong or second_wrong}.")
        elif not math.isclose(first, second, rel_tol=1e-9, abs_tol=1e-12):
            failures.append(
                f"credit read unrelated pair {index} as {first} and {second}: "
                "it changed with something the goal is not about."
            )

    seen = {"more_established": readings, "unrelated_pairs": pair_readings}
    if not summaries and not pairs:
        return _result(False, tried, seen, "No summaries were given, so nothing about credit was seen.")
    if failures:
        return _result(False, tried, seen, " ".join(failures))
    return _result(
        True,
        tried,
        seen,
        "credit never read a more established summary as less, rose from the first to the last, "
        "and read each unrelated pair the same.",
    )


def _fit_on(folder: EpisodeFolder, record: list[Any]) -> dict[str, Any]:
    """What fit returns on ``record``, as a run takes it; raises EpisodeFolderError saying what is wrong."""
    estimator = folder.parts["yield_estimator"]
    try:
        fit_result = estimator.fit(copy.deepcopy(record), folder.settings)
        fit_result = json.loads(json.dumps(fit_result, allow_nan=False))
    except Exception as exc:  # the Episode's own code, or a fit result JSON cannot carry
        raise EpisodeFolderError([f"fit {_raised(exc)}"]) from exc
    check_fit(fit_result, f"{folder.name}: yield_estimator.py")
    return fit_result


def _walk(folder: EpisodeFolder, record: list[Any]) -> dict[str, Any]:
    """Fit and stop on every prefix of ``record``, as a run does after each go."""
    estimator = folder.parts["yield_estimator"]
    goes: list[dict[str, Any]] = []
    walked = {"goes": len(record), "fitted_from": None, "stopped_at": None, "wrong": None, "each_go": goes}
    for count in range(1, len(record) + 1):
        try:
            fit_result = _fit_on(folder, record[:count])
        except EpisodeFolderError as error:
            # Each sentence wrongly put ends with a full stop; the messages that quote it add their own.
            walked["wrong"] = f"at go {count}: " + " ".join(error.problems).rstrip(".")
            return walked
        stop = None
        if fit_result["fitted"]:
            if walked["fitted_from"] is None:
                walked["fitted_from"] = count
            try:
                stop = estimator.should_stop(copy.deepcopy(fit_result), folder.settings)
            except Exception as exc:  # the Episode's own code: report it to the designer
                walked["wrong"] = f"at go {count}: should_stop {_raised(exc)}"
                return walked
            if not isinstance(stop, bool):
                walked["wrong"] = f"at go {count}: should_stop returned {stop!r}; it must return True or False"
                return walked
        goes.append({"go": count, "fit": fit_result, "stop": stop})
        if stop:
            walked["stopped_at"] = count
            return walked
    return walked


def _made_up(gains: list[float]) -> list[dict[str, Any]]:
    """A record from credit 0 whose go n gains ``gains[n - 1]``.

    Its outcomes are empty, so an estimator that reads an outcome finds there
    only what a go that reported nothing would give it.
    """
    record: list[dict[str, Any]] = []
    credit = 0.0
    for go, gain in enumerate(gains, start=1):
        record.append({"go": go, "credit_before": credit, "credit_after": credit + gain, "outcome": {}})
        credit += gain
    return record


def _past_the_most(folder: EpisodeFolder, record: list[dict[str, Any]], go: int) -> bool:
    """Whether the made-up credit at go ``go`` of ``record`` is above the most the folder's stop rule declares
    (``stop_rules.declared_most``). No run's credit is, and a rule that refuses it there is right to: the record has
    run past what the rule was declared for, as ``stop_rule_reading`` reads such a refusal."""
    declared = declared_most(folder.settings)
    if declared is None or not 1 <= go <= len(record):
        return False
    most = declared[1]
    return any(_finite(record[go - 1][key]) and record[go - 1][key] > most * (1 + ROUNDING) for key in ("credit_before", "credit_after"))


def _walk_made_up(folder: EpisodeFolder, record: list[dict[str, Any]]) -> dict[str, Any]:
    """``_walk`` of a record this check made up: where the rule went wrong on a made-up credit above its declared
    most, the record ended there (``"past_the_most_at"``), and nothing went wrong."""
    walked = _walk(folder, record)
    at = len(walked["each_go"]) + 1
    if walked["wrong"] is not None and _past_the_most(folder, record, at):
        walked["wrong"] = None
        walked["past_the_most_at"] = at
    return walked


def _longest(records: dict[str, list[Any]]) -> int:
    return max((len(record) for kind_records in records.values() for record in kind_records), default=0)


def _positive_gains(records: dict[str, list[Any]]) -> list[float]:
    """Every gain above nothing in the records given, in the order they stand."""
    return [
        entry["credit_after"] - entry["credit_before"]
        for kind_records in records.values()
        for record in kind_records
        for entry in record
        if isinstance(entry, dict)
        and _finite(entry.get("credit_after"))
        and _finite(entry.get("credit_before"))
        and entry["credit_after"] > entry["credit_before"]
    ]


# The gains of the records whose gains end, as multiples of the smallest gain given: three, far apart, so a
# stop that waits the same after each is not taken for a fit that happens to wait the same after two.
_GAINS_THAT_END = (1, 4, 16)


def _walk_length(records: dict[str, list[Any]]) -> int:
    return max(
        HowFarACheckLooks.goes_without_gain_at_least, HowFarACheckLooks.times_the_longest_record * _longest(records)
    )


def _ended_earning_nothing(go: int) -> str:
    """Where a stop rule ended a record in which nothing is ever gained, in plain words."""
    after = "its first go" if go == 1 else f"its first {go} goes"
    return (
        f"This rule ends an Episode that has earned nothing after {after}: it stops at go {go}, before go {go + 1} "
        "could look again. That is the last go an Episode with this rule makes when its work earns nothing."
    )


def _never_earning(folder: EpisodeFolder, records: dict[str, list[Any]]) -> tuple[dict[str, Any], list[str]]:
    """Whether the stop rule ends an Episode in which no go ever gains anything."""
    length = _walk_length(records)
    walked = _walk(folder, _made_up([0.0] * length))
    seen = {
        "goes_walked": length,
        "fitted_from": walked["fitted_from"],
        "stopped_at": walked["stopped_at"],
        "wrong": walked["wrong"],
    }
    if walked["wrong"] is not None:
        return seen, [f"On a record in which no go gained anything the estimator went wrong {walked['wrong']}."]
    if walked["stopped_at"] is not None:
        return seen, []
    never_fitted = ", and fit never returned fitted True" if walked["fitted_from"] is None else ""
    return seen, [
        f"On a record in which no go gained anything, should_stop did not end it within {length} goes of the walk"
        f"{never_fitted}; {length} goes is as far as this check walks, so whether it ends later is not seen. An "
        "Episode with this rule whose work earns nothing goes on past that. A fit that starts from the gain hoped "
        "for before any go, and lowers it with every go that gains nothing, stops such an Episode too."
    ]


def _after_gains_end(folder: EpisodeFolder, records: dict[str, list[Any]]) -> tuple[list[dict[str, Any]], list[str]]:
    """Whether the stop rule waits after the last gain by how large the gains were, or by a count of goes.

    Three records gain the same amount every go for as many goes as the
    longest record given (at least one) and then gain nothing for as many
    goes as the record without gain is walked; the amounts are 1, 4 and 16
    times the smallest gain given (1 when none gains). A stop that comes the
    same number of goes after the last gain on all three counts goes without
    gain. A stop at or before the last gain is not one after gains end, so it
    counts as None.
    """
    smallest = min(_positive_gains(records), default=1.0)
    gaining = max(1, _longest(records))
    after = _walk_length(records)
    seen: list[dict[str, Any]] = []
    failures: list[str] = []
    for times in _GAINS_THAT_END:
        gain = times * smallest
        walked = _walk_made_up(folder, _made_up([gain] * gaining + [0.0] * after))
        stopped = walked["stopped_at"]
        seen.append(
            {
                "gain": gain,
                "goes_gaining": gaining,
                "stopped_at": stopped,
                "goes_without_gain_to_stop": stopped - gaining if stopped is not None and stopped > gaining else None,
                "wrong": walked["wrong"],
            }
        )
    # The three records differ only in their gains, so what goes wrong on one is said once.
    wrong = next((each for each in seen if each["wrong"] is not None), None)
    if wrong is not None:
        failures.append(
            f"On a record that gained {wrong['gain']} a go for {gaining} goes and then nothing the estimator went "
            f"wrong {wrong['wrong']}."
        )
    waits = [each["goes_without_gain_to_stop"] for each in seen]
    if waits[0] is not None and all(wait == waits[0] for wait in waits):
        named = ", ".join(str(each["gain"]) for each in seen)
        failures.append(
            f"On records that gained {named} a go for {gaining} goes and then nothing, should_stop stopped {waits[0]} "
            f"goes after the last gain on each: the rule stops after {waits[0]} goes without gain however large the "
            "gains before were, which is a count of goes without gain and not a fit to the credits. A fit to the "
            "credits waits longer after large gains than after small ones."
        )
    return seen, failures


def _gains_or_count(folder: EpisodeFolder, records: dict[str, list[Any]]) -> tuple[dict[str, Any], list[str]]:
    """Whether the fit and the stop rule answer to the credits in a record or only to how many goes it has.

    Three records as long as the longest given are tried, each go of one
    gaining the same: nothing, the largest gain in the given records (1 when
    none gains), and ten times that. Their fits are compared at every length,
    and each is walked as a run walks it. A stop rule that stops at the same
    go on all three stops by the count of goes; two would not tell that from a
    rule that happens to stop at the same go for two different reasons.
    """
    length = _longest(records)
    gain = max(_positive_gains(records), default=1.0)
    levels = [0.0, gain, 10 * gain]
    seen: dict[str, Any] = {
        "goes": length,
        "each_go_gaining": levels,
        "same_fit_at_lengths": [],
        "stopped_at": [],
        "fit_answers_only_to_the_count": False,
        "stop_answers_only_to_the_count": False,
    }
    if length == 0:
        return seen, []
    probes = [_made_up([level] * length) for level in levels]
    named = ", ".join(str(level) for level in levels)

    fitted_somewhere = False
    # The fits are compared up to the length at which a made-up credit passes the most the rule declares.
    compared = length
    for count in range(1, length + 1):
        fits = []
        for probe in probes:
            try:
                fits.append(_fit_on(folder, probe[:count]))
            except EpisodeFolderError as error:
                if _past_the_most(folder, probe, count):
                    break
                wrong = f"at go {count}: " + " ".join(error.problems).rstrip(".")
                seen["wrong"] = wrong
                return seen, [f"On the records whose every go gained {named} the estimator went wrong {wrong}."]
        if len(fits) < len(probes):
            compared = count - 1
            break
        fitted_somewhere = fitted_somewhere or any(fit_result["fitted"] for fit_result in fits)
        if all(fit_result == fits[0] for fit_result in fits):
            seen["same_fit_at_lengths"].append(count)
    walks = [_walk_made_up(folder, probe) for probe in probes]
    seen["stopped_at"] = [walked["stopped_at"] for walked in walks]

    failures: list[str] = []
    if fitted_somewhere and compared and len(seen["same_fit_at_lengths"]) == compared:
        seen["fit_answers_only_to_the_count"] = True
        failures.append(
            f"fit gave the same result on records whose every go gained {named}, at every length from 1 to "
            f"{compared} goes: it depends only on how many goes there are, not on the credits in the record."
        )
    failures.extend(
        f"On the record whose every go gained {level} the estimator went wrong {walked['wrong']}."
        for level, walked in zip(levels, walks)
        if walked["wrong"] is not None
    )
    stopped = seen["stopped_at"][0]
    if stopped is not None and all(at == stopped for at in seen["stopped_at"]):
        seen["stop_answers_only_to_the_count"] = True
        failures.append(
            f"should_stop stopped at go {stopped} on each of the records whose every go gained {named}: it stops "
            "after a number of goes, whatever the gains were. A stop rule that fits the credits stops sooner "
            "when nothing comes than when credit keeps coming."
        )
    return seen, failures


def estimator_behaviour(path: str | Path, records: dict[str, list[Any]]) -> dict[str, Any]:
    """Whether the folder's estimator can be fitted and what its stop rule does.

    ``records`` maps a kind of made-up record to a list of records, each a list
    of record entries ``{"go", "credit_before", "credit_after", "outcome"}`` as a
    run makes them. The kinds are ``RECORD_KINDS``. Each record is walked go by
    go as a run would be, fitting after every go and asking the stop rule once
    fitted, until it stops or the record ends.

    It also sees whether the estimator answers to the credits in a record or
    only to how many goes it has: three records as long as the longest given,
    each go of one gaining nothing, of one the largest gain given and of one
    ten times that, must not give the same fit at every length, and the stop
    rule must not stop at the same go on all three. Seen under
    ``"gains_or_count"``, with ``"fit_answers_only_to_the_count"`` and
    ``"stop_answers_only_to_the_count"`` saying which, if either, was found.

    Two more walks, on records the check makes in the same form, tell what the
    stop rule does where a run may never get to see it:

    - ``"never_earning"``: a record in which no go gains anything, as long as
      ``HowFarACheckLooks`` says. A rule that does not stop on it within
      those goes does not pass, and the reason says how far it was walked.
      Seen: ``{"goes_walked", "fitted_from", "stopped_at", "wrong"}``. The
      reason says at which go the rule ended it, passed or not, in plain
      words whatever the go: that is the last go an Episode with this rule
      makes when its work earns nothing, a number for its designer to weigh.
      Which go it is changes nothing about what passes.
    - ``"after_gains_end"``: three records that gain 1, 4 and 16 times the
      smallest gain given every go, for as many goes as the longest record
      given, and then nothing. A rule that stops the same number of goes after
      the last gain on all three counts goes without gain. Seen, one per
      record: ``{"gain", "goes_gaining", "stopped_at",
      "goes_without_gain_to_stop", "wrong"}``.

    Only the folder's own fit and should_stop are called; no go is made.
    """
    tried = {
        "records": {kind: len(given) for kind, given in records.items()},
        "how": "fit and should_stop after each go of each record, with the folder's own SETTINGS, "
        "until the stop rule stops or the record ends; then the same on three records as long as the longest "
        "given, each go of one gaining nothing, of one the largest gain given and of one ten times that; on a "
        f"record in which no go gains anything, {HowFarACheckLooks.times_the_longest_record} times as long as the "
        f"longest given and never shorter than {HowFarACheckLooks.goes_without_gain_at_least} goes, as far as this "
        "check walks; and on three records that gain "
        + ", ".join(map(str, _GAINS_THAT_END))
        + " times the smallest gain given every go, for as many goes as the longest record given, and then "
        "nothing for as many goes as the record in which no go gains anything",
        "kinds": RECORD_KINDS,
    }
    unknown = sorted(kind for kind in records if kind not in RECORD_KINDS)
    if unknown:
        return _result(
            False,
            tried,
            {"unknown_kinds": unknown},
            f"No record was tried: {', '.join(unknown)} is not a kind of record; the kinds are "
            f"{', '.join(RECORD_KINDS)}.",
        )
    return _on_folder(path, tried, lambda folder: _estimator_behaviour(folder, records, tried))


def _estimator_behaviour(folder: EpisodeFolder, records: dict[str, list[Any]], tried: Any) -> dict[str, Any]:
    failures: list[str] = []
    seen: dict[str, Any] = {}
    for kind, given in records.items():
        seen[kind] = []
        for index, record in enumerate(given, start=1):
            walked = _walk(folder, record)
            seen[kind].append(walked)
            name = f"{kind} record {index}"
            if walked["wrong"] is not None:
                failures.append(f"On {name} the estimator went wrong {walked['wrong']}.")
            elif kind == "nothing_coming" and walked["stopped_at"] is None:
                if walked["fitted_from"] is None:
                    failures.append(f"On {name} fit never returned fitted True in {walked['goes']} goes, so it never stopped.")
                else:
                    last = walked["each_go"][-1]["fit"] if walked["each_go"] else None
                    failures.append(
                        f"On {name} it never stopped in {walked['goes']} goes, though nothing was coming; "
                        f"the last fit was {last}."
                    )
            elif kind != "nothing_coming" and walked["stopped_at"] is not None:
                stopped = walked["each_go"][-1]["fit"]
                what = "while credit was still coming" if kind == "credit_still_coming" else "before anything could have been earned"
                failures.append(f"On {name} it stopped at go {walked['stopped_at']} {what}; the fit there was {stopped}.")

    walks = [walked for kind_walks in seen.values() for walked in kind_walks]
    if not walks:
        return _result(False, tried, seen, "No records were given, so nothing about the estimator was seen.")
    if all(walked["fitted_from"] is None for walked in walks):
        failures.insert(0, "fit never returned fitted True on any record given, so the stop rule was never asked.")
    seen["gains_or_count"], counting = _gains_or_count(folder, records)
    failures.extend(counting)
    seen["never_earning"], never_ends = _never_earning(folder, records)
    failures.extend(never_ends)
    seen["after_gains_end"], waits_by_count = _after_gains_end(folder, records)
    failures.extend(waits_by_count)
    ended_at = seen["never_earning"]["stopped_at"]
    if failures:
        if ended_at is not None:
            failures.append(_ended_earning_nothing(ended_at))
        return _result(False, tried, seen, " ".join(failures))
    # Only what the records given asked of the rule is said of it.
    asked = {
        "credit_still_coming": "did not stop where credit was still coming",
        "nothing_earned_yet": "did not stop before anything could have been earned",
        "nothing_coming": "stopped where nothing was coming",
    }
    kept = [words for kind, words in asked.items() if records.get(kind)]
    return _result(
        True,
        tried,
        seen,
        f"The estimator was fitted{''.join(f', {words}' for words in kept)}, and answered to the credits in a "
        "record, not only to how many goes it had; after gains ended it did not wait the same number of goes "
        f"however large they had been. {_ended_earning_nothing(ended_at)}",
    )


def _folder_texts(folder: Path) -> dict[str, str]:
    """Each of the folder's own files that reads as text, by its path inside the folder: not those of the child
    Episode folders inside it, not bytecode caches."""
    children = list(folder_paths_in(folder).values())
    texts = {}
    for file in sorted(folder.rglob("*")):
        if not file.is_file() or "__pycache__" in file.parts or any(file.is_relative_to(child) for child in children):
            continue
        try:
            texts[file.relative_to(folder).as_posix()] = file.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
    return texts


async def built_around_used(
    path: str | Path, situation: list[Any], message: Any = None, outcomes: list[Any] = ()
) -> dict[str, Any]:
    """Whether the folder uses each thing it was asked to be built around, by the mark every use of it holds.

    ``situation`` is the list the parent gave, each ``{"name", "kind", "what",
    "how", "mark"}``, the mark a word or phrase every use of the thing holds
    in a command's text. An item is used when its mark stands in one of the
    folder's own files or, given the made-up ``message`` and ``outcomes``
    a_go_can_be_made takes, in what the same two dry goes handed a tool (a
    command, a file's text, what a model is shown). Passed when every item's
    mark is found. Seen: for each item its name, its mark, the files that
    hold it and whether a trial go handed it on; whether trial goes were
    made; and whether its ACCEPTS names "situation", the list the parent
    hands under "given" in the message of every run (a piece ACCEPTS does not
    name is taken too, so that is not judged).
    """
    items = [item for item in situation if isinstance(item, Mapping)]
    outcomes = list(outcomes)
    tried = {
        "items": len(items),
        "how": "each item's mark looked for in the folder's own files"
        + ("; and in every text the two dry goes a_go_can_be_made makes handed a tool" if message is not None else ""),
    }
    with contextlib.ExitStack() as stack:
        try:
            folder = stack.enter_context(loaded(path))
        except EpisodeFolderError as error:
            return _not_loaded(path, error.problems, tried)
        said: list[str] | None = None
        not_made = None
        if message is not None:
            made = _summaries(folder, message, outcomes)
            if isinstance(made, str):
                not_made = made
            else:
                said = []
                for summary in made:
                    said.extend((await _dry_go(folder, summary))[2].said)
        return _built_around_used(folder, items, said, not_made, tried)


def _built_around_used(
    folder: EpisodeFolder, items: list[Mapping[str, Any]], said: list[str] | None, not_made: str | None, tried: Any
) -> dict[str, Any]:
    texts = _folder_texts(folder.path)
    seen_items = []
    for item in items:
        mark = item.get("mark")
        mark = mark.strip() if isinstance(mark, str) else ""
        files = [file for file, text in texts.items() if mark and mark in text]
        handed = bool(mark) and said is not None and any(mark in text for text in said)
        seen_items.append({"name": str(item.get("name")), "mark": mark, "found_in": files, "handed_on_in_a_trial_go": handed})
    accepts = SITUATION in folder.parts["read_from_parent"].ACCEPTS
    seen = {"items": seen_items, "trial_goes_made": said is not None, "accepts_situation": accepts}
    if not_made is not None:
        seen["trial_goes_not_made"] = not_made
    if not items:
        return _result(False, tried, seen, "No item was given to be built around, so nothing was looked for.")
    missing = [each for each in seen_items if not each["found_in"] and not each["handed_on_in_a_trial_go"]]
    unmarked = [each["name"] for each in seen_items if not each["mark"]]
    where = "the folder's own files" + (" or in what a trial go handed its tools" if said is not None else "")
    if not missing:
        used = (
            f"The mark of every item it was asked to be built around stands in {where}: "
            + "; ".join(f"{each['name']} ({each['mark']!r})" for each in seen_items)
            + "."
        )
        return _result(True, tried, seen, used)
    words = [
        f"The folder does not use {', '.join(each['name'] for each in missing)}: "
        + "; ".join(f"the mark {each['mark']!r} of {each['name']}" for each in missing if each["mark"])
        + f" stands nowhere in {where}."
        if any(each["mark"] for each in missing)
        else f"The folder does not show that it uses {', '.join(each['name'] for each in missing)}."
    ]
    if unmarked:
        words.append(f"{', '.join(unmarked)} was given no mark, so no use of it can be seen.")
    words.append(
        "Build the task around them: its words to its model say what each is and how it is used, and the commands "
        "it runs use it, so every use holds its mark."
    )
    if not_made is not None:
        words.append(f"No trial go was made: {not_made}")
    return _result(False, tried, seen, " ".join(words))


def asked_is_offered(path: str | Path, asked: list[str]) -> dict[str, Any]:
    """Whether every piece a parent would ask of the folder is among what it offers."""
    tried = {"asked": list(asked), "how": "each asked piece against OFFERS in messages/final_to_parent.py"}

    def look(folder: EpisodeFolder) -> dict[str, Any]:
        offers = folder.parts["final_to_parent"].OFFERS
        missing = [piece for piece in asked if piece not in offers]
        seen = {"offered": sorted(offers), "not_offered": missing}
        if missing:
            return _result(
                False,
                tried,
                seen,
                f"{', '.join(missing)} would be asked but {folder.name} does not offer it; "
                f"it offers: {', '.join(sorted(offers)) or 'nothing'}.",
            )
        return _result(True, tried, seen, f"Every asked piece is offered by {folder.name}.")

    return _on_folder(path, tried, look)


def _report_refusals(folder: EpisodeFolder, asked: list[str], report: Any) -> list[str]:
    """Why a run would refuse ``report`` from ``folder``; empty when it takes it."""
    problems = report_problems(folder, asked, report)
    try:
        json.dumps(report, allow_nan=False)
    except (TypeError, ValueError) as exc:
        problems.append(f"The report is not JSON: {exc}.")
    return problems


def _report_seen(folder: EpisodeFolder, summary: Any, asked: list[str]) -> dict[str, Any]:
    """What final_to_parent returned for ``summary`` and, as a run would judge it, what is wrong with it as a report."""
    try:
        report = folder.parts["final_to_parent"].final_to_parent(copy.deepcopy(summary), list(asked))
    except Exception as exc:  # the Episode's own code: report it to the designer
        return {"raised": _raised(exc)}
    parts = sorted(str(part) for part in report) if isinstance(report, dict) else None
    return {"parts": parts, "problems": _report_refusals(folder, asked, report)}


def _report_failure(each: dict[str, Any]) -> str:
    if "raised" in each:
        return f"On summary {each['summary']} final_to_parent {each['raised']}."
    if each["parts"] is None:
        returned = "something that is not a dict"
    elif each["parts"]:
        returned = f"a dict with the parts {', '.join(each['parts'])}"
    else:
        returned = "an empty dict"
    return f"On summary {each['summary']} final_to_parent returned {returned}, which a run would refuse: {' '.join(each['problems'])}"


def report_is_a_report(path: str | Path, summaries: list[Any], asked: list[str]) -> dict[str, Any]:
    """Whether what the folder's final_to_parent returns is a report a run takes from it.

    A summary here is what the folder's ``internal_summary(given, outcomes)``
    would return, as credit_responds takes them; ``asked`` is what a parent
    would ask for. On each summary ``final_to_parent(summary, asked)`` is
    called and what it returns is judged as a run judges a report: exactly
    the parts found, not_settled and needs, every asked piece in found or in
    not_settled, a reason for each piece not settled, each need a "what" and a
    "why", only offered pieces, and JSON throughout. A run whose report is
    refused fails, and its parent's go records it as failed, in words, with
    nothing taken from it.
    """
    summaries = list(summaries)
    tried = {
        "summaries": len(summaries),
        "asked": list(asked),
        "how": "final_to_parent(summary, asked) on each summary given, judged as a run judges a report",
    }

    def look(folder: EpisodeFolder) -> dict[str, Any]:
        seen = [
            {"summary": index, **_report_seen(folder, summary, asked)}
            for index, summary in enumerate(summaries, start=1)
        ]
        seen = _plain(seen)
        if not summaries:
            return _result(False, tried, seen, "No summaries were given, so no report was seen.")
        failures = [_report_failure(each) for each in seen if "raised" in each or each["problems"]]
        if failures:
            return _result(False, tried, seen, " ".join(failures))
        return _result(
            True,
            tried,
            seen,
            f"On each of the {len(summaries)} summaries final_to_parent returned a report a run takes: exactly "
            "found, not_settled and needs, with every asked piece in found or in not_settled.",
        )

    return _on_folder(path, tried, look)


_ROW_FORM = "{" + ", ".join(f'"{key}"' for key in ROW_KEYS) + "}"


def _whole_from_1(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value >= 1


def _not_a_row(form: dict[str, Any], measures: list[Any]) -> str | None:
    """Why a parent counting rows for ``measures`` counts nothing from this row form; None when it may count it.

    A command need not be given (``row_forms`` gives None then); one that is
    given names the command to look in, so it is a whole number from 1 too.
    """
    if form["measure"] not in measures:
        return f"{form['measure']!r} is not one of the parent's measures"
    bad = [] if _whole_from_1(form["go"]) else ["go"]
    if form["command"] is not None and not _whole_from_1(form["command"]):
        bad.append("command")
    if bad:
        named = " and ".join(f"{part} {form[part]!r}" for part in bad)
        return f"{named} {'is not a whole number' if len(bad) == 1 else 'are not whole numbers'} from 1"
    # A parent counts a row only for a number, so a row form holding something else gives it nothing.
    if isinstance(form["value"], bool) or not isinstance(form["value"], (int, float)):
        return f"its value {form['value']!r} is not a number"
    return None


# The keys of a row that gives the sheet a grader filled from the measurements, in place of one value.
SHEET_ROW_KEYS = ("measure", "sheet", "go")


def sheet_rows(value: Any) -> list[dict[str, Any]]:
    """Every object inside ``value`` holding the keys of a sheet row, as {"measure", "sheet", "go", "at"}."""
    found, waiting = [], [(value, ())]
    while waiting:
        item, at = waiting.pop()
        if isinstance(item, Mapping):
            if all(key in item for key in SHEET_ROW_KEYS):
                found.append({**{key: item[key] for key in SHEET_ROW_KEYS}, "at": at})
            waiting.extend((child, at + (key,)) for key, child in reversed(list(item.items())))
        elif isinstance(item, (list, tuple)):
            waiting.extend((child, at + (index,)) for index, child in reversed(list(enumerate(item))))
    return found


def _not_a_sheet_row(form: dict[str, Any], measures: list[Any]) -> str | None:
    """Why a parent counting rows for ``measures`` takes nothing from this sheet row; None when it may take it."""
    if form["measure"] not in measures:
        return f"{form['measure']!r} is not one of the parent's measures"
    if not _whole_from_1(form["go"]):
        return f"go {form['go']!r} is not a whole number from 1"
    sheet = form["sheet"]
    if not isinstance(sheet, Mapping) or not {"test", "value"} <= set(sheet):
        return "its sheet is not a sheet a grader returned, with the test and its value"
    return None


def reports_rows(path: str | Path, summaries: list[Any], asked: list[str], measures: list[str]) -> dict[str, Any]:
    """Whether the folder's report gives a number for one of its parent's measures in row form.

    A parent that counts rows counts a number only where the report writes it
    as ``{"measure", "value", "go"}``, the measure one it named, the value a
    number and the go a whole number from 1; a plain number such as
    ``{"error_on_heldout": 0.142}`` is only written. A row counts only standing
    shown by the command that printed it, as the parent's ``read_report`` takes
    one: "shown_by" {"command", "line"}, its line holding the number worked out
    by that command, not written in the command's own text
    (``report_reading.shown_problem``, the same reading). When it does give
    ``"command"``, that is a whole number from 1 too. On each
    made-up summary ``final_to_parent(summary, asked)`` is called, as
    report_is_a_report calls it, and every row form in what comes back is
    found with ``printed_numbers.row_forms``. A row may instead give the sheet
    a grader returned for measurements a command printed, ``{"measure",
    "sheet", "go"}`` (``SHEET_ROW_KEYS``), so that the parent takes it with
    the certainty the grader stated, its "shown_by" lines holding the
    measurements it was filled from. ``measures`` are the names of the parent's
    measures. Passed when at least one report holds such a row form or sheet row
    for one of them, standing shown. Seen, for each summary: the row forms found,
    each with why it is not shown when it is not, or what final_to_parent raised.
    """
    summaries = list(summaries)
    measures = list(measures)
    tried = {
        "summaries": len(summaries),
        "asked": list(asked),
        "measures": measures,
        "how": f"final_to_parent(summary, asked) on each summary given, and every object written as {_ROW_FORM} "
        "in what it returned",
    }

    # The parent's own reading of whether a row stands shown; imported here, since report_reading imports from
    # episode_folder_checks_work, which imports from this module.
    from gpal.episodic_workflow.episode_support.report_reading import sheet_numbers, shown_problem, value_at

    def look(folder: EpisodeFolder) -> dict[str, Any]:
        seen: list[dict[str, Any]] = []
        for index, summary in enumerate(summaries, start=1):
            try:
                report = folder.parts["final_to_parent"].final_to_parent(copy.deepcopy(summary), list(asked))
            except Exception as exc:  # the Episode's own code: report it to the designer
                seen.append({"summary": index, "raised": _raised(exc)})
                continue
            seen.append({
                "summary": index,
                "row_forms": [{**form, "not_shown": shown_problem(value_at(report, form["at"]), [form["value"]])} for form in row_forms(report)],
                "sheet_rows": [{**form, "not_shown": shown_problem(value_at(report, form["at"]), sheet_numbers(value_at(report, form["at"]) or {}))} for form in sheet_rows(report)],
            })
        seen = _plain(seen)
        if not summaries:
            return _result(False, tried, seen, "No summaries were given, so no report was seen.")
        if not measures:
            return _result(False, tried, seen, "No measures of the parent were given, so no row of its was looked for.")
        counted = [
            (each["summary"], form)
            for each in seen
            for form in each.get("row_forms", [])
            if _not_a_row(form, measures) is None and form.get("not_shown") is None
        ]
        counted += [
            (each["summary"], {**form, "command": None})
            for each in seen
            for form in each.get("sheet_rows", [])
            if _not_a_sheet_row(form, measures) is None and form.get("not_shown") is None
        ]
        if counted:
            index, form = counted[0]
            return _result(
                True,
                tried,
                seen,
                f"On summary {index} final_to_parent wrote {form['measure']!r} in row form"
                + (", with the sheet its grader returned" if "sheet" in form else "")
                + f", with go {form['go']}"
                + ("" if form["command"] is None else f" and command {form['command']}")
                + ', standing shown by the command that printed it under "shown_by".',
            )
        named = ", ".join(repr(measure) for measure in measures)
        measure = json.dumps(measures[0], default=str)
        words = [
            f"A parent that counts rows counts none of the numbers in these reports, because none is written as "
            f"{_ROW_FORM} for one of its measures ({named}) with a number for its value and go a whole number from 1, "
            f'standing shown by the command that printed it, for example {{"measure": {measure}, "value": 0.142, "go": 1, '
            f'"shown_by": {{"command": "python3 score.py", "line": "error: 0.142"}}}}: the line the command printed '
            f"that holds the number. A plain number such as {{{measure}: 0.142}} is only written, and so is a row form "
            f"without what shows it."
        ]
        words.extend(
            f"On summary {each['summary']} the row form at {'/'.join(map(str, form['at'])) or 'the top'} does not "
            f"count: {_not_a_row(form, measures) or form.get('not_shown')}."
            for each in seen
            for form in each.get("row_forms", [])
        )
        words.extend(
            f"On summary {each['summary']} the sheet row at {'/'.join(map(str, form['at'])) or 'the top'} does not "
            f"count: {_not_a_sheet_row(form, measures) or form.get('not_shown')}."
            for each in seen
            for form in each.get("sheet_rows", [])
        )
        words.extend(f"On summary {each['summary']} final_to_parent {each['raised']}." for each in seen if "raised" in each)
        return _result(False, tried, seen, " ".join(words))

    return _on_folder(path, tried, look)


def _raised_in(exc: BaseException, folder: Path) -> tuple[str, int] | None:
    """The file of ``folder``, and the line, where ``exc`` was raised in that folder's own files."""
    found = None
    trace = exc.__traceback__
    while trace is not None:
        file = Path(trace.tb_frame.f_code.co_filename)
        if file.is_relative_to(folder):
            found = (file.relative_to(folder).as_posix(), trace.tb_lineno)
        trace = trace.tb_next
    return found


def _keys(value: Any) -> str:
    return ", ".join(sorted(str(key) for key in value)) or "nothing"


def _said(folder: EpisodeFolder, exc: Exception, file: str) -> str:
    """Which file of the folder, at which line, raised ``exc`` and what it raised."""
    raised = _raised_in(exc, folder.path)
    where = f"{raised[0]} line {raised[1]}{line_said(folder.path / raised[0], raised[1])}" if raised else file
    return f"{where} {_raised(exc)}"


def _broke(folder: EpisodeFolder, exc: Exception, file: str, reads: str, holder: str, value: Any) -> str:
    """``exc``, raised by ``file`` on ``value`` (``reads``, which ``holder`` wrote), in plain words."""
    said = _said(folder, exc, file)
    if isinstance(exc, KeyError) and exc.args and isinstance(value, dict) and exc.args[0] not in value:
        return (
            f"{file} reads '{exc.args[0]}' from {reads}, which {holder} does not write; it writes: {_keys(value)}. "
            f"({said})"
        )
    return f"{said}, on {reads}, which {holder} wrote."


def runs_its_own_chain(
    path: str | Path, message: Any, outcomes_in_order: list[Any], asked: list[str]
) -> dict[str, Any]:
    """Whether each of the folder's files reads what the one before it writes, driven in the order a run drives them.

    ``message`` is a message a parent would send (``{"settle", "for", "asked",
    "given"}``); ``outcomes_in_order`` are made-up outcomes of its goes, in the
    order they would come, each a dict as a run records it (a commissioning
    go's with ``"commissioned"``); ``asked`` is what final_to_parent is asked
    for. As a run does: the message is judged as a run judges it, then
    ``read_from_parent(message)`` gives what the Episode was given; for every k
    from 0 to the number of outcomes, ``internal_summary(given, the first k
    outcomes)`` is made and credit read on it; last, ``final_to_parent(the
    summary of all the outcomes, asked)`` is judged as a run judges a report.
    Seen: each step in order, and where the chain broke. When a file raises on
    a key another file did not write, the reason names both files and the key.
    """
    outcomes = list(outcomes_in_order)
    tried = {
        "outcomes": len(outcomes),
        "asked": list(asked),
        "how": "the message judged as a run judges it, read_from_parent(message), then internal_summary(given, "
        "the first k outcomes) and credit(summary) for every k from 0 to all of them, then "
        "final_to_parent(summary, asked) judged as a run judges a report",
    }
    return _on_folder(path, tried, lambda folder: _runs_its_own_chain(folder, message, outcomes, asked, tried))


def _runs_its_own_chain(
    folder: EpisodeFolder, message: Any, outcomes: list[Any], asked: list[str], tried: Any
) -> dict[str, Any]:
    not_outcomes = [index for index, outcome in enumerate(outcomes, start=1) if not isinstance(outcome, dict)]
    if not_outcomes:
        return _result(
            False,
            tried,
            {"not_dicts": not_outcomes},
            f"No chain was tried: outcome {', '.join(map(str, not_outcomes))} is not a dict, and the outcome of "
            "a go is always a dict.",
        )

    steps: list[dict[str, Any]] = []

    def broke(step: dict[str, Any], why: str) -> dict[str, Any]:
        steps.append({**step, "broke": why})
        return _result(False, tried, _plain({"steps": steps}), f"The chain broke at {step['step']}: {why}")

    refused = message_problems(folder, message)
    if refused:
        return broke({"step": "the message"}, "a run would refuse it: " + " ".join(refused))
    steps.append({"step": "the message", "taken": True})

    try:
        given = folder.parts["read_from_parent"].read_from_parent(copy.deepcopy(message))
    except Exception as exc:  # the Episode's own code: report it to the designer
        why = f"{_said(folder, exc, 'read_from_parent.py')}, on a message a run takes."
        return broke({"step": "read_from_parent"}, why)
    if not isinstance(given, dict):
        return broke({"step": "read_from_parent"}, f"it returned {given!r}; it must return a dict.")
    steps.append({"step": "read_from_parent", "returned": sorted(map(str, given))})

    summary: dict[str, Any] = {}
    for count in range(len(outcomes) + 1):
        stage = {"outcomes": count}
        try:
            summary = folder.parts["internal_summary"].internal_summary(copy.deepcopy(given), copy.deepcopy(outcomes[:count]))
        except Exception as exc:  # the Episode's own code: report it to the designer
            if count == 0:
                why = _broke(folder, exc, "internal_summary.py", "what it was given", "read_from_parent.py", given)
            else:
                why = (
                    f"{_said(folder, exc, 'internal_summary.py')}, on what read_from_parent.py returned (which "
                    f"holds: {_keys(given)}) and the first {count} outcomes."
                )
            return broke({"step": "internal_summary", **stage}, why)
        if not isinstance(summary, dict):
            return broke({"step": "internal_summary", **stage}, f"it returned {summary!r}; it must return a dict.")
        steps.append({"step": "internal_summary", **stage, "wrote": summary})
        try:
            value = folder.parts["credit"].credit(copy.deepcopy(summary))
        except Exception as exc:  # the Episode's own code: report it to the designer
            reads = f"the summary of the first {count} outcomes" if count else "the summary made before any go"
            return broke({"step": "credit", **stage}, _broke(folder, exc, "credit.py", reads, "internal_summary.py", summary))
        if not _finite(value):
            return broke({"step": "credit", **stage}, f"it returned {value!r}, which is not a finite number.")
        steps.append({"step": "credit", **stage, "credit": float(value)})

    try:
        report = folder.parts["final_to_parent"].final_to_parent(copy.deepcopy(summary), list(asked))
    except Exception as exc:  # the Episode's own code: report it to the designer
        reads = f"the summary of all {len(outcomes)} outcomes"
        return broke({"step": "final_to_parent"}, _broke(folder, exc, "final_to_parent.py", reads, "internal_summary.py", summary))
    refused = _report_refusals(folder, asked, report)
    if refused:
        return broke({"step": "final_to_parent", "returned": report}, "a run would refuse the report: " + " ".join(refused))
    steps.append({"step": "final_to_parent", "returned": report})
    return _result(
        True,
        tried,
        _plain({"steps": steps}),
        f"Driven as a run drives it, each file read what the one before it wrote: read_from_parent took the "
        f"message, internal_summary and credit took every stage from no outcome to all {len(outcomes)}, and "
        "final_to_parent returned a report a run takes.",
    )



# The record of the call a stand-in is answering, on which it writes what it saw in the arguments.
_THIS_CALL: contextvars.ContextVar[dict[str, Any]] = contextvars.ContextVar("_THIS_CALL")
# The Rejection the bound ask_model raises: that of the module its copy stands in, so the task catches it as its own.
_REJECTION: contextvars.ContextVar[type] = contextvars.ContextVar("_REJECTION", default=Rejection)
def _command_read(command: Any) -> dict[str, Any]:
    """run_command's stand-in: the command is read and not run, and is answered as one that printed nothing."""
    cannot = cannot_read(command)
    _THIS_CALL.get().update({"reads": True} if cannot is None else {"reads": False, "cannot_read": cannot})
    return {"command": command, "exit_code": 0, "output": ""}


# What a form is, said wherever a call of ask_model does not fit.
_A_FORM = (
    "ask_model's form is the JSON schema of one answer, a dict. It goes to the model service with the question and "
    'says what one answer looks like; for a choice between "look" and "end", for example: {"type": "object", '
    '"properties": {"choice": {"type": "string", "enum": ["look", "end"]}, "why": {"type": "string"}}, '
    '"required": ["choice", "why"]}.'
)


def _asked(role: Any, instructions: Any, text: Any, admit: Any, form: Any) -> Any:
    """ask_model's stand-in: a form no model service could be sent does not fit; any other call meets a refused answer.

    What the real ask_model takes for a form fits here too: a dict, or another mapping, read as a dict.
    """
    call = _THIS_CALL.get()
    wrong = None
    if not isinstance(form, Mapping):
        wrong = f"form is the JSON schema of one answer, a dict; this call gave {given_as(form)}"
    else:
        try:
            json.dumps(dict(form))
        except (TypeError, ValueError) as error:
            wrong = f"form is the JSON schema of one answer, a dict that JSON can carry; JSON cannot carry this one ({error})"
    if wrong is not None:
        call.update(fits=False, why=wrong)
        raise TypeError(wrong)
    raise _REJECTION.get()(
        "unusable_answer",
        "answer",
        "this go was made by a check, which asks no model, so the answer is refused as an answer that cannot be used is",
    )


# A go a check makes reads and changes no file: what the file tools' stand-ins say of the file they were handed.
_NO_FILE = "a go made by a check reads and writes no file"


def _file_read(path: Any, first_line: Any = 1, lines: Any = LINES_AT_ONCE) -> dict[str, Any]:
    """read_file's stand-in: a file that is not there."""
    return {"path": path, "found": False, "text": "", "first_line": first_line, "lines_in_file": None, "cut": False, "error": _NO_FILE}


def _file_written(path: Any, text: Any) -> dict[str, Any]:
    """write_file's stand-in: the whole text taken, nothing written, so nothing was there to test."""
    return {"path": path, "written": len(text) if isinstance(text, str) else None, "error": None, "tested": None}


def _file_patched(path: Any, old: Any, new: Any) -> dict[str, Any]:
    """patch_file's stand-in: nothing changed, so nothing was there to test."""
    return {"path": path, "changed": False, "diff": "", "error": _NO_FILE, "tested": None}


def _files_searched(pattern: Any, path: Any = ".", name: Any = None, most: Any = MATCHES_AT_ONCE) -> dict[str, Any]:
    """search_files's stand-in: no line holds the pattern."""
    return {"pattern": pattern, "matches": [], "count": 0, "error": None}


# The library tools a check never calls, by where the library defines them: the stand-in, which takes the same
# parameters as the real tool (tests compare the two signatures) and gives back, in the form the real tool gives,
# what it makes of the arguments the call bound, writing on the call's record what it saw in them; and that form
# in words.
_STOOD_IN: dict[str, tuple[Callable[..., Any], str]] = {
    key_of(run_command): (_command_read, "run_command gives command, exit_code and output"),
    key_of(ask_model): (_asked, "ask_model raises Rejection when the answer is refused"),
    key_of(read_file): (_file_read, "read_file gives path, found, text, first_line, lines_in_file, cut and error"),
    key_of(write_file): (_file_written, "write_file gives path, written, error and tested"),
    key_of(patch_file): (_file_patched, "patch_file gives path, changed, diff, error and tested"),
    key_of(search_files): (_files_searched, "search_files gives pattern, matches, count and error"),
}


class _NoChildren:
    """``children`` as an Episode that has run no child is given it.

    Its folder is a path under the null device, which does not exist and
    cannot be made, so a go that writes there raises rather than leaving
    anything behind.
    """

    folder = Path(os.devnull, "children")

    def names(self) -> list[str]:
        return []

    def goes(self, name: str) -> list[dict[str, Any]]:
        raise LookupError(f"No child named '{name}' has run to its end: this go was made by a check, which runs no child.")

    def last_run(self, name: str) -> None:
        """No run of any child has ended, so there is no last run: None, as the real one gives for a child never run."""
        return None


def _texts_in(value: Any) -> list[str]:
    """Every text inside ``value``, a container of arguments, walked without recursion."""
    found, waiting = [], [value]
    while waiting:
        item = waiting.pop()
        if isinstance(item, str):
            found.append(item)
        elif isinstance(item, Mapping):
            waiting.extend(item.values())
        elif isinstance(item, (list, tuple)):
            waiting.extend(item)
    return found


class _WalkEnded(BaseException):
    """Raised by a stand-in at the call after the walk of a dry go: not an Exception, so a go that catches
    Exception around its calls is ended all the same."""


class _DryGo:
    """The calls one dry go made, in order, and whether it called again after the last one the walk answers."""

    def __init__(self) -> None:
        self.calls: list[dict[str, Any]] = []
        self.ended = False
        # Every text the go handed a tool, in the order given: a command, a file's text, what a model is shown.
        self.said: list[str] = []


def _signature(tool: Callable[..., Any]) -> inspect.Signature | None:
    try:
        return inspect.signature(tool)
    except (TypeError, ValueError):  # some callables carry no signature to bind a call against, as a run finds
        return None


def _called_from(folder: Path) -> str | None:
    """The file of ``folder``, and the line, that the call being made comes from."""
    frame = inspect.currentframe()
    while frame is not None:
        file = Path(frame.f_code.co_filename)
        if file.is_relative_to(folder):
            return f"{file.relative_to(folder).as_posix()} line {frame.f_lineno}"
        frame = frame.f_back
    return None


def _call_shape(args: tuple, kwargs: dict[str, Any]) -> str:
    """How many arguments a call gave, and by which keywords, in words."""
    words = [f"{len(args)} argument{'' if len(args) == 1 else 's'}"] if args else []
    if kwargs:
        words.append(f"the keyword argument{'' if len(kwargs) == 1 else 's'} {', '.join(kwargs)}")
    return " and ".join(words) or "no arguments"


def _takes(signature: inspect.Signature) -> str:
    """The parameters of ``signature`` in words: "text and toolsets"."""
    stars = {inspect.Parameter.VAR_POSITIONAL: "*", inspect.Parameter.VAR_KEYWORD: "**"}
    names = [stars.get(parameter.kind, "") + name for name, parameter in signature.parameters.items()]
    if not names:
        return "no arguments"
    return names[0] if len(names) == 1 else f"{', '.join(names[:-1])} and {names[-1]}"


def _stand_in(name: str, tool: Callable[..., Any], folder: Path, dry: _DryGo) -> Callable[..., Any]:
    """What a dry go is given under ``name`` in place of ``tool``.

    Every call is entered in ``dry.calls`` and bound to the tool's own
    signature, as a run binds it, so a call the tool could not take raises the
    TypeError the run would raise, and is entered as not fitting even when the
    go catches it. A library run_command, ask_model or file tool is then not
    called: its stand-in, which takes the same parameters, answers as
    ``_STOOD_IN`` says, and writes on the call's record what it saw in the
    arguments (whether a command reads; a form that is no form, which does
    not fit either). A pure function of the library (``_CALLED_FOR_REAL``) is
    called. A tool is known as the library's function it is wherever its copy
    stands (``_kind``): the folder's own support, the library, GPAL's support.
    Any other function is not called and gives back {}: one written elsewhere
    in the folder, one from outside the library (``_origin``), and any other
    of the library's; its call's record says so under ``"not_called"``, and
    under ``"written_in"`` the file of the folder that makes it. Once the go
    has made as many calls as ``HowFarACheckLooks`` answers, its next call
    ends it.
    """
    signature = _signature(tool)
    where, named = _origin(tool, folder)
    kind = _kind(where, named)
    stood_in = _STOOD_IN.get(kind) if kind else None
    called = bool(kind) and kind.startswith(_CALLED_FOR_REAL)
    rejection = kin_of(tool, "Rejection", Rejection)
    if kind:
        not_called = f"{_from_where(where, named)}, which a dry go does not call"
    else:
        not_called = _from_where(where, named)

    @functools.wraps(tool)
    async def stand_in(*args: Any, **kwargs: Any) -> Any:
        if len(dry.calls) >= HowFarACheckLooks.calls_of_a_dry_go:
            dry.ended = True
            raise _WalkEnded
        call: dict[str, Any] = {"tool": name, "at": _called_from(folder)}
        if where == _FOLDER:
            call["written_in"] = named
        dry.calls.append(call)
        dry.said.extend(_texts_in([args, kwargs]))
        try:
            bound = signature.bind(*args, **kwargs) if signature is not None else None
        except TypeError as refusal:
            call.update(fits=False, why=str(refusal), called_with=_call_shape(args, kwargs), takes=_takes(signature))
            raise
        call["fits"] = True
        if stood_in is not None:
            # A library function carries its signature, so the call was bound to it.
            bound.apply_defaults()
            token, refused = _THIS_CALL.set(call), _REJECTION.set(rejection)
            try:
                return stood_in[0](*bound.args, **bound.kwargs)
            finally:
                _THIS_CALL.reset(token)
                _REJECTION.reset(refused)
        if called:
            returned = tool(*args, **kwargs)
            return await returned if inspect.isawaitable(returned) else returned
        call["not_called"] = not_called
        return {}

    return stand_in


def _distinct(calls: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Each different call once, in the order it was first made."""
    kept: list[dict[str, Any]] = []
    keys: set[str] = set()
    for call in calls:
        key = json.dumps(call, sort_keys=True, default=repr)
        if key not in keys:
            keys.add(key)
            kept.append(call)
    return kept


async def _dry_go(folder: EpisodeFolder, summary: dict[str, Any]) -> tuple[dict[str, Any], Any, _DryGo]:
    """One go of the folder's task on ``summary`` with stand-ins for its tools: what was seen, what go returned
    (None when it raised or was ended) and the dry go, whose ``said`` holds every text the go handed a tool.

    When the walk ended the go, ``kept_calling`` holds how many calls it made
    and of which tools, and ``calls`` each different call once.
    """
    dry = _DryGo()
    tools = {name: _stand_in(name, tool, folder.path, dry) for name, tool in folder.parts["episode"].TOOLS.items()}
    seen: dict[str, Any] = {"calls": dry.calls}
    returned: Any = None
    try:
        returned = await folder.parts["task"].go(copy.deepcopy(summary), tools, _NoChildren())
    except _WalkEnded:
        pass
    except Exception as exc:  # the Episode's own code: report it to the designer
        raised = _raised_in(exc, folder.path)
        seen.update(
            raised=f"{type(exc).__name__}: {exc}",
            file=raised[0] if raised else None,
            line=raised[1] if raised else None,
            reads=line_said(folder.path / raised[0], raised[1]) if raised else "",
        )
    else:
        if isinstance(returned, dict):
            seen["returned"] = sorted(str(key) for key in returned)
        else:
            seen["returned_instead"] = f"the {type(returned).__name__} {reprlib.repr(returned)}"
    # A go that caught the end of the walk itself still kept calling.
    if dry.ended:
        tools_called = dict(collections.Counter(call["tool"] for call in dry.calls))
        seen.update(calls=_distinct(dry.calls), kept_calling={"calls": len(dry.calls), "tools": tools_called})
    return seen, (returned if "returned" in seen and not dry.ended else None), dry


async def _one_go(folder: EpisodeFolder, summary: dict[str, Any]) -> dict[str, Any]:
    """What one dry go on ``summary`` was seen to do (``_dry_go``)."""
    return (await _dry_go(folder, summary))[0]


def _summaries(folder: EpisodeFolder, message: Any, outcomes: list[Any]) -> list[Any] | str:
    """The summary a first go is given and the one after ``outcomes``, made with the folder's own files; or why not."""
    try:
        given = folder.parts["read_from_parent"].read_from_parent(copy.deepcopy(message))
    except Exception as exc:  # the Episode's own code: report it to the designer
        return f"{_said(folder, exc, 'messages/read_from_parent.py')}, on the message given."
    if not isinstance(given, dict):
        return f"read_from_parent returned {reprlib.repr(given)}; it must return a dict."
    made = []
    for some in ([], outcomes):
        try:
            summary = folder.parts["internal_summary"].internal_summary(copy.deepcopy(given), copy.deepcopy(some))
        except Exception as exc:  # the Episode's own code: report it to the designer
            said = _said(folder, exc, "messages/internal_summary.py")
            return f"{said}, on what read_from_parent returned and {len(some)} outcomes."
        if not isinstance(summary, dict):
            return f"internal_summary returned {reprlib.repr(summary)}; it must return a dict."
        made.append(summary)
    return made


def _labels(outcomes: list[Any]) -> dict[str, str]:
    """The two dry goes, in words."""
    after = f"the {len(outcomes)} made-up outcome{'' if len(outcomes) == 1 else 's'}" if outcomes else "no made-up outcome"
    return {"first_go": "the first go", "after_outcomes": f"the go after {after}"}


def _misfit(call: dict[str, Any]) -> str:
    """A call that does not fit, in words: by how it was called, or by what it gave for one argument."""
    at = call["at"] or "the task"
    if "takes" in call:
        return (
            f"{at} calls {call['tool']} with {call['called_with']}; {call['tool']} takes {call['takes']}, so the "
            f"call is refused ({call['why']})"
        )
    return f"{at} calls {call['tool']} with what it cannot take, so the call is refused: {call['why']}"


def _go_words(seen: dict[str, Any], labels: dict[str, str], stood_in: dict[str, str], asks: list[str]) -> list[str]:
    """What is wrong with the goes seen, each said once, with the goes it was seen in.

    ``stood_in`` holds, for each bound name a stand-in answered, the form it
    answered in; ``asks`` the bound names that are the library's ask_model.
    When a go raised, the form each stand-in it called answered in is said
    after, once; so are what a form is, when a call of ask_model does not fit,
    how a command was read, when one cannot be, and why a go that waits for
    another Episode never returns.
    """
    said: dict[str, list[str]] = {}
    forms: set[str] = set()
    calls = [call for each in seen.values() for call in each["calls"]]
    for key, each in seen.items():
        wrong = [_misfit(call) for call in each["calls"] if not call["fits"]]
        wrong.extend(
            f"{call['at'] or 'the task'} hands {call['tool']} a command that cannot be read: {call['cannot_read']}"
            for call in each["calls"]
            if call.get("reads") is False
        )
        if "kept_calling" in each:
            kept = each["kept_calling"]
            tools = ", ".join(f"{count} of {tool}" for tool, count in kept["tools"].items())
            wrong.append(
                f"go was still calling its tools after {kept['calls']} calls ({tools}), as far as this check walks a "
                "dry go, so the check ended it at the next call; whether it would have returned later is not seen"
            )
        if "raised" in each:
            at = f"{each['file']} line {each['line']}{each.get('reads', '')}" if each["file"] else "code outside the folder"
            wrong.append(f"go raised {each['raised']} at {at}")
            forms.update(stood_in[call["tool"]] for call in each["calls"] if call["tool"] in stood_in)
        if "returned_instead" in each:
            wrong.append(f"go returned {each['returned_instead']}; a go returns a dict, its outcome")
        for words in wrong:
            said.setdefault(words, []).append(labels[key])
    words = [f"In {' and '.join(where)}, {words}." for words, where in said.items()]
    if any(not call["fits"] and call["tool"] in asks for call in calls):
        words.append(_A_FORM)
    if any(call.get("reads") is False for call in calls):
        words.append(
            "No command was run. Each was read as a shell takes a line in, and every Python program its own text "
            "hands to Python (the word after python3 -c, and a here-document with a quoted tag fed to python3 -) "
            "was given to this machine's Python to compile, which reads a program and never runs it. A shell that "
            "cannot read a command, or a Python that cannot read its program, runs none of it, so a go that "
            "measures with such a command measures nothing."
        )
    if forms:
        words.append(f"The stand-ins answered in the form the real tools answer in: {'; '.join(sorted(forms))}.")
    if any("kept_calling" in each for each in seen.values()):
        words.append(
            "A go that waits for something only another Episode could change, such as a file another Episode is "
            "to write, waits for ever, because nobody answers a running Episode: a go acts and returns what came "
            "of it."
        )
    return words


async def a_go_can_be_made(path: str | Path, message: Any, outcomes: list[Any]) -> dict[str, Any]:
    """Whether a go of the folder's task can be made, with stand-ins for its tools so no tool acts.

    With the folder's own files the summary a first go would be given is made
    (``read_from_parent(message)``, then ``internal_summary(given, [])``) and
    the summary after the made-up ``outcomes`` (``internal_summary(given,
    outcomes)``). On each, one go of the task is made with stand-ins for the
    bound tools (``_stand_in``): every call is bound to the tool's own
    signature; a library run_command, ask_model or file tool, wherever its
    copy stands, is not called but answers in the real one's form (ask_model
    as a refused answer, raising the Rejection beside the bound ask_model);
    the library's printed-number functions, statistical tests and clock, which
    change nothing, are called; and any other function, the folder's own,
    another module's or another of the library's, is not called and gives
    back {}.
    ``children`` has no child, and its ``goes`` raises LookupError. No model,
    terminal or child is reached. A go is answered as many calls as
    ``HowFarACheckLooks`` says, and its next call ends it: a stand-in answers
    the same every time, so a go that calls until something changes would
    otherwise keep the check from returning.

    Two things are looked at in what a call gives, beyond how it is called.
    A call of ask_model fits only when its ``form``, the JSON schema of one
    answer, is a dict that JSON can carry. And each command handed to the
    library's run_command is read without being run (``episode_folder_checks_commands.cannot_read``): as a
    shell line, whose quotes must close, and every Python program the
    command's own text hands to Python, which this machine's Python compiles
    and never runs. Those are the word after ``-c`` where the word before it
    is a Python (``python3 -c "..."``) and a here-document with a quoted tag
    fed to a Python that reads its program from standard input (``python3 -
    <<'PY'``). For example, ``python3 -c "import os; try: ..."`` cannot be
    read, because Python takes try only at the start of a line. Nothing else
    in a command is read, so that a command reads does not say that it works.

    Seen, under ``first_go`` and ``after_outcomes``: the calls made
    (``{"tool", "at", "fits"}``, and ``"why"`` the refusal when a call does not
    fit; ``"not_called"``, where the function comes from in words, when it was
    not called and gave back {}, with ``"written_in"`` the file of the folder
    that makes one of its own; on a call of run_command also ``"reads"``, True, or False with
    ``"cannot_read"``, what could not be read and what the shell or Python
    made of it, in words) and either ``"returned"``, the keys of the dict go
    returned, ``"returned_instead"`` what it returned that is not a dict, or
    ``"raised"`` with the folder's ``"file"`` and ``"line"`` (and ``"reads"``, that line's words). A go the check
    ended has ``"kept_calling"``, ``{"calls", "tools"}``, how many calls it
    made and how many of each tool, and its ``calls`` hold each different call
    once. Passed when in both every call fits, every command reads, and go
    returned a dict without raising and without being ended: a go still
    calling its tools when the check stops walking it does not pass.
    """
    outcomes = list(outcomes)
    tried = {
        "outcomes": len(outcomes),
        "how": "read_from_parent(message), then internal_summary(given, []) and internal_summary(given, outcomes); "
        "one go of task.py on each summary, with stand-ins for the bound tools that take their arguments as the "
        "real tools take them, calling for real only the library's printed-number functions, statistical tests "
        f"and clock, answering {HowFarACheckLooks.calls_of_a_dry_go} calls of a go and ending it at the "
        "next; each command handed to run_command read as a shell line, and every Python program its own "
        "text hands to Python compiled by this machine's Python, never run",
    }
    with contextlib.ExitStack() as stack:
        try:
            folder = stack.enter_context(loaded(path))
        except EpisodeFolderError as error:
            return _not_loaded(path, error.problems, tried)
        return await _a_go_can_be_made(folder, message, outcomes, tried)


async def _a_go_can_be_made(folder: EpisodeFolder, message: Any, outcomes: list[Any], tried: Any) -> dict[str, Any]:
    made = _summaries(folder, message, outcomes)
    if isinstance(made, str):
        return _result(False, tried, {"summary_not_made": made}, f"No go was made, because its summary could not be: {made}")
    seen = {"first_go": await _one_go(folder, made[0]), "after_outcomes": await _one_go(folder, made[1])}
    seen = _plain(seen)
    labels = _labels(outcomes)
    stood_in: dict[str, str] = {}
    asks: list[str] = []
    for name, tool in folder.parts["episode"].TOOLS.items():
        kind = _kind(*_origin(tool, folder.path))
        if kind in _STOOD_IN:
            stood_in[name] = _STOOD_IN[kind][1]
            if kind == key_of(ask_model):
                asks.append(name)
    words = _go_words(seen, labels, stood_in, asks)
    not_called = {call["tool"]: call["not_called"] for each in seen.values() for call in each["calls"] if "not_called" in call}
    if not_called:
        words.append(
            "A dry go calls for real only the library's printed-number functions, statistical tests and clock; "
            "these were not called and gave back {}: "
            + "; ".join(f"{name}, {where}" for name, where in not_called.items())
            + "."
        )
    calls = [call for each in seen.values() for call in each["calls"]]
    passed = all(call["fits"] and call.get("reads", True) for call in calls) and all(
        "returned" in each and "kept_calling" not in each for each in seen.values()
    )
    if passed:
        commands = sum("reads" in call for call in calls)
        read = (
            f" the {commands} command{'' if commands == 1 else 's'} handed to run_command could be read (read, not "
            "run),"
            if commands
            else ""
        )
        words.insert(
            0,
            f"Both goes were made with stand-ins for the bound tools, so no tool acted: they made {len(calls)} "
            f"call{'' if len(calls) == 1 else 's'}, every one fitted what its tool takes,{read} and go returned a "
            "dict each time.",
        )
    return _result(passed, tried, seen, " ".join(words))
