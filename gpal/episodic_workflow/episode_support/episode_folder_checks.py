"""Checks of an Episode folder, for whoever builds or revises one.

Each check tries the folder's own files on what the caller gives and returns
``{"passed", "tried", "seen", "reason"}``: what was tried, what came back, and
in plain words why that passes or not. The results are facts for a designer to
act on; nothing here refuses, runs or changes a folder. Only a_go_can_be_made
makes a go, and its tools stand in for the bound ones, so nothing real runs: a
command the go hands run_command is read, as a shell and Python read it, and
never run.

A file that raises while being tried is something seen, not a crash of the
check, so a designer learns which file failed and how. Every check loads the
folder only for as long as it looks and releases it after, so checking a folder
again and again during a long run leaves no modules behind.
"""

from __future__ import annotations

import ast
import collections
import contextlib
import copy
import functools
import inspect
import json
import math
import os
import re
import reprlib
import shlex
import sys
import warnings
from pathlib import Path
from typing import Any, Callable, Mapping

from gpal.episodic_workflow.episode_support.model_asking import Rejection, ask_model
from gpal.episodic_workflow.episode_support.printed_numbers import ROW_KEYS, row_forms
from gpal.episodic_workflow.episode_support.sitting import sitting
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from method_loop.episode_folder import EpisodeFolder, EpisodeFolderError, folder_paths_in, loaded
# The same rules a run applies to a message, a report and a fit result, so a
# designer is told exactly what a run would refuse.
from method_loop.episode_folder_messages import message_problems, report_problems
from method_loop.episode_folder_run import check_fit, library_name

__all__ = [
    "RECORD_KINDS",
    "a_go_can_adjust",
    "a_go_can_be_made",
    "asked_is_offered",
    "binds_library_tools",
    "credit_responds",
    "estimator_behaviour",
    "folder_loads",
    "report_is_a_report",
    "reports_rows",
    "runs_its_own_chain",
]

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


# The library tools through which a go can show a model what came back and let it choose what to do next.
_MODEL_TOOLS = {_qualified(sitting), _qualified(ask_model)}


def _origin(tool: Callable[..., Any], folder: Path) -> tuple[str | None, str | None]:
    """Where ``tool`` comes from: its library name and None, or None and the file of ``folder`` that makes it.

    A tool is the library's only when nothing that calling it passes through
    (partials, bound methods, wrappers) is written in the folder's own files
    and it is the very object the library holds under its name, as a run tells
    it (``library_name``). Any other is the folder's own, whatever it wraps or
    is named; its file is the first of those written in the folder, and
    episode.py, whose TOOLS binds it, when none is seen to be (code made with
    exec, a module name set by hand).
    """
    # A wrapper written in the folder runs the folder's code first, whatever it wraps.
    files = (_written_in(layer, folder) for layer in _layers(tool))
    written = next((where for where in files if where is not None), None)
    library = library_name(tool, folder) if written is None else None
    if library is not None:
        return library, None
    return None, written or "episode.py"


def _where_tools_come_from(folder: EpisodeFolder) -> tuple[dict[str, str], list[str], list[str]]:
    """Where each tool in TOOLS comes from, the ones that are the folder's own, and the bound names that reach a model.

    Where a tool comes from is told as ``_origin`` tells it.
    """
    tools: dict[str, str] = {}
    written_here: list[str] = []
    reach: list[str] = []
    for name, tool in folder.parts["episode"].TOOLS.items():
        library, written = _origin(tool, folder.path)
        if library is None:
            tools[name] = f"defined in this folder ({written})"
            written_here.append(f"{name} ({written})")
            continue
        tools[name] = library
        if library in _MODEL_TOOLS:
            reach.append(name)
    return tools, written_here, reach


def binds_library_tools(path: str | Path) -> dict[str, Any]:
    """Whether the folder's TOOLS are the library's and bind every tool its task names.

    A tool counts as the library's only when it is the very object the
    library holds under its name and is not written in the folder
    (``_origin``), as a run tells it.
    Every ``tools["name"]`` with a literal name in the folder's own files must
    be bound in TOOLS. Seen: where each bound tool comes from, the names used
    but not bound, and which bound names are the library's sitting or
    ask_model (whether a go can adjust is a_go_can_adjust's to say).
    """
    tried = {
        "how": "whether each function in TOOLS of episode.py is the very object the library holds under its name, "
        "and every tools[\"name\"] with a literal name in the folder's own files, read with ast"
    }

    def look(folder: EpisodeFolder) -> dict[str, Any]:
        tools, written_here, reach = _where_tools_come_from(folder)
        named = _named_tools(folder.path)
        unbound = sorted(name for name in named if name not in tools)
        seen = {"tools": tools, "named_but_not_bound": unbound, "reach_a_model": reach}

        words: list[str] = []
        if written_here:
            words.append(
                f"TOOLS binds functions written in this folder: {', '.join(written_here)}. A tool is the library's "
                "only when it is the very function the library holds; one made in the folder is the folder's own, "
                "whatever name, module or wrapper it is given. It does not act through the run's terminal, and "
                "nothing it returns is a command of the run, so no number from it can become a row. Bind the "
                "library's tools instead, each function "
                f"imported from the module that defines it, for example: from {sitting.__module__} import sitting, "
                f"from {run_command.__module__} import run_command, and "
                'TOOLS = {"sitting": sitting, "run_command": run_command}.'
            )
        if unbound:
            words.append(
                "The task names tools TOOLS does not bind, so a go that calls one fails: "
                + "; ".join(f"tools[{name!r}] in {', '.join(named[name])}" for name in unbound)
                + "."
            )
        if not words:
            words.append("Every tool in TOOLS comes from outside this folder, and every tool the task names is bound.")
        return _result(not written_here and not unbound, tried, seen, " ".join(words))

    return _on_folder(path, tried, look)


def a_go_can_adjust(path: str | Path) -> dict[str, Any]:
    """Whether TOOLS binds a library tool that reaches a model: the library's sitting or ask_model.

    Where a tool comes from is told as binds_library_tools tells it, so a
    function written in the folder that wraps one of them or takes its name is
    the folder's own and does not count. Seen: ``reach_a_model``, the bound
    names that do, and ``tools``, every bound name.
    """
    tried = {"how": "where each function in TOOLS of episode.py comes from, as binds_library_tools finds it"}

    def look(folder: EpisodeFolder) -> dict[str, Any]:
        tools, written_here, reach = _where_tools_come_from(folder)
        seen = {"reach_a_model": reach, "tools": list(tools)}
        if reach:
            return _result(
                True,
                tried,
                seen,
                f"TOOLS binds {', '.join(reach)}, the library's sitting or ask_model, through which a go reaches a "
                "model, so a go can look at what came back and choose what to do next.",
            )
        words = [
            f"TOOLS binds {', '.join(tools) or 'nothing'} and no library tool that reaches a model, so every go of "
            "this Episode is fixed code: nothing in it can look at what came back and adjust. A go that is a "
            "sitting, or that asks the model what to do next (ask_model), can. A finished program held as text in "
            "task.py and run step by step is a script, not an Episode."
        ]
        if written_here:
            words.append(
                "Written in this folder, and so its own even where it wraps the library's or takes its name: "
                f"{', '.join(written_here)}."
            )
        return _result(False, tried, seen, " ".join(words))

    return _on_folder(path, tried, look)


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
        fit_result = estimator.fit(copy.deepcopy(record), copy.deepcopy(estimator.SETTINGS))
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
                stop = estimator.should_stop(copy.deepcopy(fit_result), copy.deepcopy(estimator.SETTINGS))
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


# A record without gain is walked for this many times the longest record given, and never for fewer than
# the least below: long enough that a fit which lowers its hope a little with every go without gain gets
# below what it waits for, so a rule that does not stop there would not stop at all. It is how long the check
# looks, not a limit on any Episode.
_TIMES_THE_LONGEST = 4
_LEAST_WALKED = 60

# The gains of the records whose gains end, as multiples of the smallest gain given: three, far apart, so a
# stop that waits the same after each is not taken for a fit that happens to wait the same after two.
_GAINS_THAT_END = (1, 4, 16)


def _walk_length(records: dict[str, list[Any]]) -> int:
    return max(_LEAST_WALKED, _TIMES_THE_LONGEST * _longest(records))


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
    never_fitted = " and fit never returned fitted True" if walked["fitted_from"] is None else ""
    return seen, [
        f"On a record in which no go gained anything, walked for {length} goes, should_stop never stopped"
        f"{never_fitted}: an Episode with this rule that never earned anything would never end. A fit that starts "
        "from the gain hoped for before any go, and lowers it with every go that gains nothing, stops such an "
        "Episode too."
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
        walked = _walk(folder, _made_up([gain] * gaining + [0.0] * after))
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
    for count in range(1, length + 1):
        try:
            fits = [_fit_on(folder, probe[:count]) for probe in probes]
        except EpisodeFolderError as error:
            wrong = f"at go {count}: " + " ".join(error.problems).rstrip(".")
            seen["wrong"] = wrong
            return seen, [f"On the records whose every go gained {named} the estimator went wrong {wrong}."]
        fitted_somewhere = fitted_somewhere or any(fit_result["fitted"] for fit_result in fits)
        if all(fit_result == fits[0] for fit_result in fits):
            seen["same_fit_at_lengths"].append(count)
    walks = [_walk(folder, probe) for probe in probes]
    seen["stopped_at"] = [walked["stopped_at"] for walked in walks]

    failures: list[str] = []
    if fitted_somewhere and len(seen["same_fit_at_lengths"]) == length:
        seen["fit_answers_only_to_the_count"] = True
        failures.append(
            f"fit gave the same result on records whose every go gained {named}, at every length from 1 to "
            f"{length} goes: it depends only on how many goes there are, not on the credits in the record."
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

    - ``"never_earning"``: a record in which no go gains anything, four times
      as long as the longest given and never shorter than 60 goes. A rule that
      never stops on it would never end an Episode that never earns anything.
      Seen: ``{"goes_walked", "fitted_from", "stopped_at", "wrong"}``. The
      reason says at which go the rule ended it, passed or not: that is the
      last go an Episode with this rule makes when its work never earns
      anything, a number for its designer to weigh. Which go it is changes
      nothing about what passes.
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
        f"record in which no go gains anything, {_TIMES_THE_LONGEST} times as long as the longest given and never "
        f"shorter than {_LEAST_WALKED} goes; and on three records that gain "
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
            failures.append(
                f"On a record in which no go gained anything it stopped at go {ended_at}: that is the last go an "
                "Episode with this rule makes when its work never earns anything."
            )
        return _result(False, tried, seen, " ".join(failures))
    return _result(
        True,
        tried,
        seen,
        "The estimator was fitted, did not stop where credit was still coming or nothing could have been "
        "earned yet, stopped where nothing was coming, and answered to the credits in a record, not only to "
        f"how many goes it had; it ended a record in which nothing was ever gained at go {ended_at}, the last go "
        "an Episode with this rule makes when its work never earns anything; and after gains ended it did not "
        "wait the same number of goes however large they had been.",
    )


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


def _not_a_row(form: dict[str, Any], claims: list[Any]) -> str | None:
    """Why a parent counting rows for ``claims`` counts nothing from this row form; None when it may count it.

    A command need not be given (``row_forms`` gives None then); one that is
    given names the command to look in, so it is a whole number from 1 too.
    """
    if form["claim"] not in claims:
        return f"{form['claim']!r} is not one of the parent's claims"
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


def reports_rows(path: str | Path, summaries: list[Any], asked: list[str], claims: list[str]) -> dict[str, Any]:
    """Whether the folder's report gives a number for one of its parent's claims in row form.

    A parent that counts rows counts a number only where the report writes it
    as ``{"claim", "value", "go"}``, the claim one it named, the value a
    number and the go a whole number from 1; a plain number such as
    ``{"undamaged_rows": 240}`` is only written. A row form need not name a
    command: code finds the command of that go that printed the value. When
    it does give ``"command"``, that is a whole number from 1 too. On each
    made-up summary ``final_to_parent(summary, asked)`` is called, as
    report_is_a_report calls it, and every row form in what comes back is
    found with ``printed_numbers.row_forms``. ``claims`` are the names of the
    parent's claims. Passed when at least one report holds such a row form
    for one of them. Seen, for each summary: the row forms found, or what
    final_to_parent raised. Whether a command printed the value is the
    parent's to judge from the run's record; nothing here can see that.
    """
    summaries = list(summaries)
    claims = list(claims)
    tried = {
        "summaries": len(summaries),
        "asked": list(asked),
        "claims": claims,
        "how": f"final_to_parent(summary, asked) on each summary given, and every object written as {_ROW_FORM} "
        "in what it returned",
    }

    def look(folder: EpisodeFolder) -> dict[str, Any]:
        seen: list[dict[str, Any]] = []
        for index, summary in enumerate(summaries, start=1):
            try:
                report = folder.parts["final_to_parent"].final_to_parent(copy.deepcopy(summary), list(asked))
            except Exception as exc:  # the Episode's own code: report it to the designer
                seen.append({"summary": index, "raised": _raised(exc)})
                continue
            seen.append({"summary": index, "row_forms": row_forms(report)})
        seen = _plain(seen)
        if not summaries:
            return _result(False, tried, seen, "No summaries were given, so no report was seen.")
        if not claims:
            return _result(False, tried, seen, "No claims of the parent were given, so no row of its was looked for.")
        counted = [
            (each["summary"], form)
            for each in seen
            for form in each.get("row_forms", [])
            if _not_a_row(form, claims) is None
        ]
        if counted:
            index, form = counted[0]
            return _result(
                True,
                tried,
                seen,
                f"On summary {index} final_to_parent wrote {form['claim']!r} in row form, with go {form['go']}"
                + ("" if form["command"] is None else f" and command {form['command']}")
                + ": a parent that counts rows looks in the commands of that go for the one that printed the value.",
            )
        named = ", ".join(repr(claim) for claim in claims)
        claim = json.dumps(claims[0], default=str)
        words = [
            f"A parent that counts rows counts none of the numbers in these reports, because none is written as "
            f"{_ROW_FORM} for one of its claims ({named}) with a number for its value and go a whole number from 1, "
            f'for example {{"claim": {claim}, "value": 240, "go": 1}}; code finds the command of that go that '
            f"printed the value. A plain number such as {{{claim}: 240}} is only written."
        ]
        words.extend(
            f"On summary {each['summary']} the row form at {'/'.join(map(str, form['at'])) or 'the top'} does not "
            f"count: {_not_a_row(form, claims)}."
            for each in seen
            for form in each.get("row_forms", [])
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
    return f"{f'{raised[0]} line {raised[1]}' if raised else file} {_raised(exc)}"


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


def _given(value: Any) -> str:
    """What a call gave, by its type, in words: "a str", "an int", "None"."""
    if value is None:
        return "None"
    name = type(value).__name__
    return f"{'an' if name[0] in 'aeiou' else 'a'} {name}"


# What ends a word of a shell line without being part of it.
_ENDS_A_WORD = " \t\n;&|()<>"


def _quote_closes(command: str, at: int) -> int:
    """Where the quote that opens at ``at`` closes, or -1 when it never does.

    Inside double quotes a backslash takes the next character with it, so ``\\"`` closes nothing.
    """
    quote = command[at]
    at += 1
    while at < len(command) and command[at] != quote:
        at += 2 if quote == '"' and command[at] == "\\" else 1
    return at if at < len(command) else -1


def _here_tag(command: str, at: int) -> tuple[str, bool, int] | None:
    """The tag written at ``at``, after ``<<`` or ``<<-``: the tag, whether any of it is quoted, and where it ends.

    None when no tag stands there, so that the ``<<`` starts no here-document.
    Quotes and backslashes in a tag are followed as ``_ShellLine`` follows
    them.
    """
    while command.startswith((" ", "\t"), at):
        at += 1
    tag, quoted = "", False
    while at < len(command) and command[at] not in _ENDS_A_WORD:
        char = command[at]
        if char in "'\"":
            close = _quote_closes(command, at)
            if close < 0:
                return None
            tag, quoted, at = tag + command[at + 1 : close], True, close + 1
        elif char == "\\":
            if at + 1 == len(command):
                break
            # A backslash that ends the line joins the next line to the tag and is no part of it.
            if command[at + 1] != "\n":
                tag, quoted = tag + command[at + 1], True
            at += 2
        else:
            tag, at = tag + char, at + 1
    return (tag, quoted, at) if tag else None


def _here_body(command: str, at: int, tag: str, quoted: bool, tabs: bool) -> tuple[str, int]:
    """The lines of a here-document that start at ``at``, and where the text after it starts.

    They end at a line that is only ``tag`` or, as a shell takes it, with the
    command. ``tabs`` is whether it was written ``<<-``, which takes the tabs
    off the front of every line. Under a tag that is not ``quoted`` a
    backslash that ends a line joins the next line to it, so that next line
    ends nothing.
    """
    lines: list[str] = []
    joined = False
    while at < len(command):
        end = command.find("\n", at)
        end = len(command) if end < 0 else end
        text, at = command[at:end], end + 1
        if tabs:
            text = text.lstrip("\t")
        if text == tag and not joined:
            break
        lines.append(text)
        joined = not quoted and (len(text) - len(text.rstrip("\\"))) % 2 == 1
    return "\n".join(lines), at


class _ShellLine:
    """A command as a shell takes it in, written so that shlex splits it into the same words.

    ``text`` is the text whose words are the command's. Comments and the
    lines of here-documents are not words, so an apostrophe in one opens no
    quote, and they are left out, as is a backslash that ends a line, with
    that line end. Inside double quotes, ``$( ... )`` holds words and quotes
    of its own, which shlex does not follow: the double quotes are written as
    closed before it and opened again after it, so ``"rows $(wc -l "$f")"``
    becomes ``"rows "$(wc -l "$f")""``. What stands between backquotes is a
    command a shell reads apart, later, with quotes of its own: it is left
    out, and the two backquotes kept. A sum, ``$(( ... ))``, and a
    ``${ ... }`` hold no words: they are left out too, and ``$(())`` and
    ``${}`` kept.

    Where shells do not agree on how far something reaches, or this reader
    does not follow it, the command is read only up to there, so that nothing
    is said of a command some shell takes: a sum or a ``${ ... }`` that holds
    a quote character or a backslash, ``$'...'`` that holds a backslash, a
    here-document whose tag holds ``$`` or a backquote, a ``#`` straight
    after a closing bracket, and a line joined to the next in the middle of
    ``$(``, ``$$`` or ``<<``.

    ``quoted_documents`` holds every here-document whose tag is written in
    quotes, which a shell hands on exactly as written, as (``text`` before
    its ``<<``, its tag, its lines): for ``python3 - <<'PY'`` and the lines
    after it down to a line that is only ``PY``, that is
    ``("python3 - ", "PY", those lines)``.

    ``unclosed`` is where in the command a quote opens that never closes;
    None when every quote closes. shlex takes ``text``, and any of it up to a
    ``<<``, whenever it is None.
    """

    def __init__(self, command: str) -> None:
        self._command = command
        self._kept: list[str] = []
        # What is open, innermost last, each with where it opened: a quote, "$(" for a command substitution
        # inside double quotes, "(" for a bracket inside one.
        self._open: list[tuple[str, int]] = []
        # The here-documents begun on the line being read: the text before each, its tag, whether the tag is
        # quoted, and whether it was written <<-.
        self._waiting: list[tuple[str, str, bool, bool]] = []
        self.quoted_documents: list[tuple[str, str, str]] = []
        # What a character does outside quotes, and inside double quotes; any other is kept as it stands.
        outside = {
            "'": self._quote_opens,
            '"': self._quote_opens,
            "(": self._bracket_opens,
            ")": self._bracket_closes,
            "#": self._comment,
            "`": self._backquoted,
            "$": self._dollar,
            "<": self._here_document,
            "\n": self._line_ends,
        }
        in_double_quotes = {'"': self._quote_closes, "$": self._dollar, "`": self._backquoted}
        at = 0
        while at < len(command):
            inside = self._inside()
            if inside == "'":
                at = self._quote_closes(at) if command[at] == "'" else self._keep(at)
            elif command[at] == "\\":
                at = self._backslash(at)
            else:
                at = (in_double_quotes if inside == '"' else outside).get(command[at], self._keep)(at)
        self.text = "".join(self._kept)
        self.unclosed = self._open[-1][1] if self._inside() in ("'", '"') else None

    def _inside(self) -> str:
        return self._open[-1][0] if self._open else ""

    def _keep(self, at: int, taken: int = 1) -> int:
        self._kept.append(self._command[at : at + taken])
        return at + taken

    def _backslash(self, at: int) -> int:
        # A backslash that ends the command escapes nothing: a shell runs such a command, and shlex would refuse
        # to split it.
        if at + 1 == len(self._command) and self._inside() != '"':
            return at + 1
        # A backslash that ends a line joins the next line to it; shlex would keep the line end as a character.
        if self._command.startswith("\n", at + 1):
            # Joined after a $ or a <, the next line may go on a $( or a << that this reader would not see.
            if self._kept and self._kept[-1][-1] in "$<":
                return self._read_no_further()
            return at + 2
        return self._keep(at, 2)

    def _quote_closes(self, at: int) -> int:
        self._open.pop()
        return self._keep(at)

    def _read_no_further(self) -> int:
        """Where the command ends, having closed for shlex the double quotes it stands in and left nothing open."""
        if self._inside() == '"':
            self._kept.append('"')
        self._open.clear()
        return len(self._command)

    def _dollar(self, at: int) -> int:
        command = self._command
        if command.startswith("$$", at):
            return self._keep(at, 2)  # the shell's own number: its second $ starts nothing
        if command.startswith("$((", at):
            return self._bracketed(at, "()", 2, "$(())")
        if command.startswith("${", at):
            return self._bracketed(at, "{}", 1, "${}")
        if command.startswith("$(", at) and self._inside() == '"':
            self._open.append(("$(", at))
            self._kept.append('"$(')
            return at + 2
        if command.startswith("$'", at) and self._inside() != '"':
            # Some shells take a backslash in $'...' together with the character after it, and some know no
            # $'...': where one that holds a backslash closes is not known.
            close = command.find("'", at + 2)
            if "\\" in command[at : len(command) if close < 0 else close]:
                return self._read_no_further()
        return self._keep(at)

    def _bracketed(self, at: int, brackets: str, depth: int, kept: str) -> int:
        """Leave out a sum, ``$(( ... ))``, or a ``${ ... }``, which opens ``depth`` of ``brackets`` at ``at``.

        It ends where those brackets close, and ``kept`` is kept for it.
        Shells do not agree on what a quote character or a backslash does in
        one, so the command is read no further than one that holds either.
        """
        close = at + 1 + depth
        while close < len(self._command) and depth:
            depth += {brackets[0]: 1, brackets[1]: -1}.get(self._command[close], 0)
            close += 1
        self._kept.append(kept)
        if set("'\"`\\") & set(self._command[at:close]):
            return self._read_no_further()
        return close

    def _backquoted(self, at: int) -> int:
        # What stands between backquotes a shell reads apart, later, so a quote in it opens nothing here.
        close = at + 1
        while close < len(self._command) and self._command[close] != "`":
            close += 2 if self._command[close] == "\\" else 1
        self._kept.append("``")
        return close + 1

    def _quote_opens(self, at: int) -> int:
        self._open.append((self._command[at], at))
        return self._keep(at)

    def _bracket_opens(self, at: int) -> int:
        # Brackets are followed only inside a substitution that double quotes hold, to find where it ends.
        if self._open:
            self._open.append(("(", at))
        return self._keep(at)

    def _bracket_closes(self, at: int) -> int:
        if self._open and self._open.pop()[0] == "$(":
            self._kept.append(')"')
            return at + 1
        return self._keep(at)

    def _comment(self, at: int) -> int:
        # A # starts a comment only at the start of a word; the comment runs to the end of its line. What was
        # kept last tells: a character that ends a word, unless a backslash made it part of one.
        last = self._kept[-1] if self._kept else "\n"
        if last[0] == "\\" or last[-1] not in _ENDS_A_WORD:
            return self._keep(at)
        # After a closing bracket a word goes on if the bracket closed a $( ... ), and does not if it closed ( ... ).
        if last[-1] == ")":
            return self._read_no_further()
        end = self._command.find("\n", at)
        return len(self._command) if end < 0 else end

    def _here_document(self, at: int) -> int:
        command = self._command
        if command.startswith("<<<", at):
            return self._keep(at, 3)  # a here-string: its text is a word of this line, and no lines follow for it
        tabs = command.startswith("<<-", at)
        found = _here_tag(command, at + 2 + tabs) if command.startswith("<<", at) else None
        if found is None:
            return self._keep(at)
        tag, quoted, end = found
        if set("$`") & set(tag):
            return self._read_no_further()
        self._waiting.append(("".join(self._kept), tag, quoted, tabs))
        return self._keep(at, end - at)

    def _line_ends(self, at: int) -> int:
        # The lines of the here-documents begun on this line follow it, one document after another.
        after = at + 1
        for before, tag, quoted, tabs in self._waiting:
            body, after = _here_body(self._command, after, tag, quoted, tabs)
            if quoted:
                self.quoted_documents.append((before, tag, body))
        self._waiting = []
        self._keep(at)
        return after


def _words(line: str) -> list[str]:
    """The words of the text of a ``_ShellLine``, with what joins commands (; & | ( ) < >) kept apart.

    Kept apart, so that in ``(cd data && python3 -c "...")`` the program is
    the quoted text and not that text with a bracket after it.
    """
    lexer = shlex.shlex(line, posix=True, punctuation_chars=True)
    lexer.whitespace_split = True
    lexer.commenters = ""  # a shell takes # for a comment only at the start of a word; those are already out
    return list(lexer)


def _is_python(word: str) -> bool:
    """Whether ``word`` names a Python as a command does: python, python3 or python3.12, with or without a path."""
    return re.fullmatch(r"python(3(\.\d+)?)?", word.rsplit("/", 1)[-1]) is not None


# How much of a line is shown on each side of the place a reader stopped at.
_SHOWN = 40

# The statements Python takes only at the start of a line, so that none can follow a semicolon.
_START_A_LINE = ("async", "class", "def", "for", "if", "try", "while", "with")


def _python_said(program: str) -> str | None:
    """What this machine's Python says when it cannot read ``program``, with the line it stopped at; None when it can.

    The program is compiled and never run.
    """
    try:
        with warnings.catch_warnings():
            # A warning, as for "\d" in a string, is no refusal to read, and must not reach the run's own output.
            warnings.simplefilter("ignore")
            # dont_inherit: read as a program of its own, not under this module's __future__ import.
            compile(program, "<the program>", "exec", dont_inherit=True)
    except ValueError as error:  # what no program text can hold: before Python 3.12, a null byte
        return f"{type(error).__name__}: {error}"
    except SyntaxError as error:
        said = f"{type(error).__name__}: {error.msg}"
        if error.lineno is None or error.text is None:
            return said
        text = error.text.rstrip("\n")
        at = max((error.offset or 1) - 1, 0)
        before, reached = text[:at], text[at:]
        said += f", at line {error.lineno} of the program"
        if reached:
            said += f", where it reached {reached[:_SHOWN] + '…' * (len(reached) > _SHOWN)!r}"
        if before.strip():
            said += f"{' after' if reached else ', at the end of'} {'…' * (len(before) > _SHOWN) + before[-_SHOWN:]!r}"
        word = re.match(r"\w+", reached)
        if word is not None and word[0] in _START_A_LINE and before.rstrip().endswith(";"):
            said += f". Python takes {word[0]} only at the start of a line, never after a semicolon"
        return said
    return None


def _cannot_read(command: Any) -> str | None:
    """Why ``command`` cannot be read, in plain words; None when all that is read in it reads. Nothing is run.

    Read: the command as a shell line, which a quote that never closes keeps
    a shell from splitting into words; and every Python program the command's
    own text hands to Python, which this machine's Python compiles and never
    runs. Those programs are the word after ``-c`` where the word before
    ``-c`` is a Python (``python3 -c "..."``), and the lines of a
    here-document with a quoted tag where the words before its ``<<`` are a
    Python that reads its program from standard input (``python3 - <<'PY'``,
    ``python3 <<'PY'``). A word after ``-c`` that holds ``$`` or a backquote
    is not read: a shell may put something else there before Python sees it,
    so its text is not the program. Nothing else in a command is read, and a
    command is read only as far as ``_ShellLine`` follows it, so that a
    command reads does not say that it works.
    """
    if not isinstance(command, str):
        return f"run_command takes its command as text, one shell line; this call gave {_given(command)}"
    line = _ShellLine(command)
    if line.unclosed is not None:
        before = "…" * (line.unclosed > _SHOWN) + command[max(line.unclosed - _SHOWN, 0) : line.unclosed]
        where = f"after {before!r}" if before else "it begins with"
        return (
            f"a shell cannot split it into words: the {command[line.unclosed]} {where} opens a quote that never closes"
        )
    words = _words(line.text)
    programs = [
        (f"the program after {words[index - 1]} -c", words[index + 1])
        for index in range(1, len(words) - 1)
        if words[index] == "-c" and _is_python(words[index - 1]) and not set("$`") & set(words[index + 1])
    ]
    for before, tag, body in line.quoted_documents:
        fed = _words(before)[-2:]
        if fed and _is_python(fed[-1]):
            programs.append((f"the program in the here-document {tag} fed to {fed[-1]}", body))
        elif len(fed) == 2 and fed[1] == "-" and _is_python(fed[0]):
            programs.append((f"the program in the here-document {tag} fed to {fed[0]} -", body))
    version = ".".join(map(str, sys.version_info[:3]))
    refused = [(what, said) for what, said in ((what, _python_said(program)) for what, program in programs) if said]
    if refused:
        return "; and ".join(f"this machine's Python {version} cannot read {what}. It said {said}" for what, said in refused)
    return None


def _sat(arguments: dict[str, Any], call: dict[str, Any]) -> dict[str, Any]:
    return {"account": "", "calls": [], "commands": [], "failure": None}


def _command_read(arguments: dict[str, Any], call: dict[str, Any]) -> dict[str, Any]:
    """run_command's stand-in: the command is read and not run, and is answered as one that printed nothing."""
    cannot = _cannot_read(arguments["command"])
    call.update({"reads": True} if cannot is None else {"reads": False, "cannot_read": cannot})
    return {"command": arguments["command"], "exit_code": 0, "output": ""}


# What a form is, said wherever a call of ask_model does not fit.
_A_FORM = (
    "ask_model's form is the JSON schema of one answer, a dict. It goes to the model service with the question and "
    'says what one answer looks like; for a choice between "look" and "end", for example: {"type": "object", '
    '"properties": {"choice": {"type": "string", "enum": ["look", "end"]}, "why": {"type": "string"}}, '
    '"required": ["choice", "why"]}.'
)


def _asked(arguments: dict[str, Any], call: dict[str, Any]) -> Any:
    """ask_model's stand-in: a form no model service could be sent does not fit; any other call meets a refused answer.

    What the real ask_model takes for a form fits here too: a dict, or another mapping, read as a dict.
    """
    form = arguments["form"]
    wrong = None
    if not isinstance(form, Mapping):
        wrong = f"form is the JSON schema of one answer, a dict; this call gave {_given(form)}"
    else:
        try:
            json.dumps(dict(form))
        except (TypeError, ValueError) as error:
            wrong = f"form is the JSON schema of one answer, a dict that JSON can carry; JSON cannot carry this one ({error})"
    if wrong is not None:
        call.update(fits=False, why=wrong)
        raise TypeError(wrong)
    raise Rejection(
        "unusable_answer",
        "answer",
        "this go was made by a check, which asks no model, so the answer is refused as an answer that cannot be used is",
    )


# The library tools a check never calls, by where the library defines them: what each stand-in gives back from
# the arguments the call bound, in the form the real tool gives, writing on the call's record what it saw in
# them; and that form in words.
_STOOD_IN: dict[str, tuple[Callable[[dict[str, Any], dict[str, Any]], Any], str]] = {
    _qualified(sitting): (_sat, "sitting gives account, calls, commands and failure"),
    _qualified(run_command): (_command_read, "run_command gives command, exit_code and output"),
    _qualified(ask_model): (_asked, "ask_model raises Rejection when the answer is refused"),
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


# How many calls the check's walk of one dry go answers; the next call ends that go. A stand-in answers the same
# every time, so a go that calls its tools again and again until something changes would keep the check from ever
# returning. It is how far the check walks, not a limit on any Episode.
_CALLS_A_DRY_GO_IS_ANSWERED = 200


class _WalkEnded(BaseException):
    """Raised by a stand-in at the call after the walk of a dry go: not an Exception, so a go that catches
    Exception around its calls is ended all the same."""


class _DryGo:
    """The calls one dry go made, in order, and whether it called again after the last one the walk answers."""

    def __init__(self) -> None:
        self.calls: list[dict[str, Any]] = []
        self.ended = False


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
    """What a go made by a_go_can_be_made is given under ``name`` in place of ``tool``.

    Every call is entered in ``dry.calls`` and bound to the tool's own
    signature, as a run binds it, so a call the tool could not take raises the
    TypeError the run would raise, and is entered as not fitting even when the
    go catches it. A library sitting, run_command or ask_model is then not
    called: its stand-in answers as ``_STOOD_IN`` says, and writes on the
    call's record what it saw in the arguments (whether a command reads; a
    form that is no form, which does not fit either). A function that is not
    the library's (``_origin``) is not called either; it gives back {}. Any
    other library function only works things out, so it is called. Once the
    go has made as many calls as the walk answers, its next call ends it.
    """
    signature = _signature(tool)
    library, written = _origin(tool, folder)
    stood_in = _STOOD_IN.get(library) if library is not None else None

    @functools.wraps(tool)
    async def stand_in(*args: Any, **kwargs: Any) -> Any:
        if len(dry.calls) >= _CALLS_A_DRY_GO_IS_ANSWERED:
            dry.ended = True
            raise _WalkEnded
        call: dict[str, Any] = {"tool": name, "at": _called_from(folder)}
        if written is not None:
            call["written_in"] = written
        dry.calls.append(call)
        try:
            bound = signature.bind(*args, **kwargs) if signature is not None else None
        except TypeError as refusal:
            call.update(fits=False, why=str(refusal), called_with=_call_shape(args, kwargs), takes=_takes(signature))
            raise
        call["fits"] = True
        if written is not None:
            return {}
        if stood_in is not None:
            # A library function carries its signature, so the call was bound to it.
            bound.apply_defaults()
            return stood_in[0](dict(bound.arguments), call)
        returned = tool(*args, **kwargs)
        return await returned if inspect.isawaitable(returned) else returned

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


async def _one_go(folder: EpisodeFolder, summary: dict[str, Any]) -> dict[str, Any]:
    """One go of the folder's task on ``summary`` with stand-ins for its tools: the calls made and what go did.

    When the walk ended the go, ``kept_calling`` holds how many calls it made
    and of which tools, and ``calls`` each different call once.
    """
    dry = _DryGo()
    tools = {name: _stand_in(name, tool, folder.path, dry) for name, tool in folder.parts["episode"].TOOLS.items()}
    seen: dict[str, Any] = {"calls": dry.calls}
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
    return seen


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
    how a command was read, when one cannot be, and why a go that kept calling
    never returns.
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
                f"go kept calling its tools without returning: it made {kept['calls']} calls ({tools}), and the "
                "check ended that go at the next call"
            )
        if "raised" in each:
            at = f"{each['file']} line {each['line']}" if each["file"] else "code outside the folder"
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
    """Whether a go of the folder's task can be made, with stand-ins for its tools so nothing real runs.

    With the folder's own files the summary a first go would be given is made
    (``read_from_parent(message)``, then ``internal_summary(given, [])``) and
    the summary after the made-up ``outcomes`` (``internal_summary(given,
    outcomes)``). On each, one go of the task is made with stand-ins for the
    bound tools (``_stand_in``): every call is bound to the tool's own
    signature, a library sitting, run_command or ask_model is not called but
    answers in the real one's form (ask_model as a refused answer), a function
    that is not the library's gives back {}, and any other library function is
    called. ``children`` has no child, and its ``goes`` raises LookupError.
    No model, terminal or child is reached. A go is answered 200 calls, and
    its next call ends it: a stand-in answers the same every time, so a go
    that calls until something changes would otherwise never return.

    Two things are looked at in what a call gives, beyond how it is called.
    A call of ask_model fits only when its ``form``, the JSON schema of one
    answer, is a dict that JSON can carry. And each command handed to the
    library's run_command is read without being run (``_cannot_read``): as a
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
    fit; on a call of run_command also ``"reads"``, True, or False with
    ``"cannot_read"``, what could not be read and what the shell or Python
    made of it, in words) and either ``"returned"``, the keys of the dict go
    returned, ``"returned_instead"`` what it returned that is not a dict, or
    ``"raised"`` with the folder's ``"file"`` and ``"line"``. A go the check
    ended has ``"kept_calling"``, ``{"calls", "tools"}``, how many calls it
    made and how many of each tool, and its ``calls`` hold each different call
    once. Passed when in both every call fits, every command reads, and go
    returned a dict without raising and without being ended.
    """
    outcomes = list(outcomes)
    tried = {
        "outcomes": len(outcomes),
        "how": "read_from_parent(message), then internal_summary(given, []) and internal_summary(given, outcomes); "
        "one go of task.py on each summary, with stand-ins for the bound tools that take their arguments as the "
        f"real tools take them and run nothing, answering {_CALLS_A_DRY_GO_IS_ANSWERED} calls of a go and ending it "
        "at the next; each command handed to run_command read as a shell line, and every Python program its own "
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
    after = f"the {len(outcomes)} made-up outcome{'' if len(outcomes) == 1 else 's'}" if outcomes else "no made-up outcome"
    labels = {"first_go": "the first go", "after_outcomes": f"the go after {after}"}
    stood_in: dict[str, str] = {}
    asks: list[str] = []
    written_here: list[str] = []
    for name, tool in folder.parts["episode"].TOOLS.items():
        library, written = _origin(tool, folder.path)
        if library is None:
            written_here.append(f"{name} ({written})")
        elif library in _STOOD_IN:
            stood_in[name] = _STOOD_IN[library][1]
            if library == _qualified(ask_model):
                asks.append(name)
    words = _go_words(seen, labels, stood_in, asks)
    if written_here:
        words.append(
            f"TOOLS binds functions written in this folder, which were not called and gave back {{}}: "
            f"{', '.join(written_here)}."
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
            f"Both goes were made with stand-ins for the bound tools, which ran nothing: they made {len(calls)} "
            f"call{'' if len(calls) == 1 else 's'}, every one fitted what its tool takes,{read} and go returned a "
            "dict each time.",
        )
    return _result(passed, tried, seen, " ".join(words))
