"""What a real run of an Episode folder showed, tied to the file of the folder whose job each thing is.

The checks of a designed folder call its functions on made-up inputs with
stand-ins for its tools, and folders that passed them did nothing in their real
runs: one wrote the same file five times and never ran it, one looked at the
same data files on six goes, one had its own answer check refuse its model's
answer five times in a row, and each stayed at credit 0 until its own stop rule
ended it. What a folder does in a real go tells far more about how it will do
than what its files say, so a designer that has made a real run of the
folder it wrote reads that run here, and is told which file to fix.

Only what is the same for every Episode is read: the recorded calls (by the
library function each was bound to), what the runner itself wrote of each
child run a go commissioned, the credit before and after each go, the fit, the
stop, the seconds, how the run ended and its report. An outcome is otherwise
whatever the folder's own ``task.py`` returned, its keys the folder's own
invention, so nothing else of it is read: two runs whose outcomes differ only
in their keys read the same. The runner's own key is ``"commissioned"``, which
no task may return: per child named in the go's commission, ``{"child",
"request"}`` with ``"taken"`` (what the parent's ``read_from_child`` took of the
child's report, and ``"ended_by": "time_given"`` or ``"goes_given"`` when the
bound its commission gave it, in seconds or in goes, ended the run) or
``"failed"`` (plain words saying how the child's run failed or
was refused).

A step is one library call that came back, other than asking the model, named
by its library tool and its telling argument (the command text, the path, the
search pattern; for any other tool, all its arguments), with runs of white
space counted as one. A child's run that came back is a step too, since a
child's whole run is one go of its parent: it is named ``commission`` with the
child's name, and two of them are the same step only when the request sent
was the same as well. A child's run that failed or was refused is a step that
did not come back. A refused model answer is recorded as a call to
``ask_model`` that raised ``Rejection``; an ask that raised anything else, or
holds neither a return nor a raise, did not come back.

A parent's credit comes through its children: what a child establishes is
worth something to its parent only when the parent's credit rises on the go
that commissioned it. So the runs of the children can be read too, each the
same way as this run (a child that is itself a parent, with its own children,
to any depth), and the share of the child runs that earned in which this
Episode's credit rose on the commissioning go is said.

A step can differ in its text and bring back nothing new: a run looked at the
same data files on six goes, each with a slightly different command, and
learned nothing after its first go. So what came back is read too: the lines
the library's tools returned (a terminal command's output, a file read's text
without its line numbers, a search's matches) and, for a child's run that came
back, one line per value of what was taken of its report (the child's name, where
the value stands, and the value as JSON), not empty, with runs of white space
counted as one. A go's ``new_lines_share`` is the share of its lines no
earlier go's tools had returned, None when its tools returned no line; the
run's is the share of all returned lines that were new when they came.

A file can be written again and again and never run: a run wrote the same
Python file on five goes and ran nothing. So every file a go wrote or patched
through the library's file tools is followed: the goes that wrote it, and
whether a terminal command after its last write (later in that go, or in a
later go) named it, by its path or by its base name standing as a word of its
own in the command's text.

Every share is from 0 to 1, or None when there is nothing to take a share of.
Nothing a run's record holds makes this raise: a missing or malformed part of a
go is read as not there. No model is asked and nothing is run or written.
"""

from __future__ import annotations

import json
import math
import posixpath
import re
import statistics
from collections import Counter
from collections.abc import Mapping
from typing import Any

from gpal.episodic_workflow.episode_support.file_tools import patch_file, read_file, search_files, write_file
from gpal.episodic_workflow.episode_support.library_copies import key_of, tool_key
from gpal.episodic_workflow.episode_support.model_asking import Rejection, ask_model
from gpal.episodic_workflow.episode_support.printed_numbers import commands_of
from gpal.episodic_workflow.episode_support.settings_replay import held_credit, last_gain
from gpal.episodic_workflow.episode_support.terminal_command import run_command


def _library_name(function: Any) -> str:
    """The key a library function is known by in a record, wherever the copy a folder binds stands."""
    return key_of(function)


_ASK = _library_name(ask_model)
# How a refused answer stands in a recorded call's "raised": the runner writes "<kind>: <words>".
_REFUSED = f"{Rejection.__name__}:"

# For each library tool whose one argument tells its steps apart: that argument, and how a sentence says the step.
_TELLING = {
    _library_name(run_command): ("command", "ran `{}`"),
    _library_name(read_file): ("path", "read {}"),
    _library_name(write_file): ("path", "wrote {}"),
    _library_name(patch_file): ("path", "patched {}"),
    _library_name(search_files): ("pattern", "searched for {}"),
}

# How a child's run that came back is named as a step; it is no library call, so no library name can be it.
_COMMISSION = "commission"

_READ, _SEARCH = _library_name(read_file), _library_name(search_files)
_WRITES = (_library_name(write_file), _library_name(patch_file))
_RUN = _library_name(run_command)
# The files a sentence names when no command followed their last write: those a command could run or read. Every
# written file is measured whatever its suffix; notes and logs are left out of the sentence only.
_RUN_OR_READ = frozenset(
    ".py .sh .bash .r .jl .js .mjs .ts .pl .rb .lua .go .c .cc .cpp .java .ipynb .sql "
    ".json .jsonl .yaml .yml .toml .cfg .ini .csv .tsv .npy .npz .pkl .parquet".split()
)
# The line number read_file puts before each line of a file it reads: the same line read from another place is the
# same line.
_LINE_NUMBER = re.compile(r"^\s*\d+\|")

# The longest a step's argument is quoted in a sentence.
_QUOTED = 80

TASK, CREDIT, YIELD_ESTIMATOR, REPORT = "task.py", "credit.py", "yield_estimator.py", "messages/final_to_parent.py"
# How a run ended: by its own stop rule, or by the bound its commission gave it, in seconds or in goes.
ENDED_BY = ("yield_stop", "time_given", "goes_given")


def read_trial_run(
    goes: Any, report: Any = None, asked: Any = None, ended_by: Any = None, child_runs: Any = None
) -> dict[str, Any]:
    """What one real run of an Episode folder showed, by the file whose job each thing is.

    ``goes`` are the run's goes as the runner hands them to a parent, ``report`` the run's report
    (``{"found", "not_settled", "needs"}``) or None, ``asked`` the names of the pieces that were asked, and
    ``ended_by`` how the run ended: "yield_stop", "time_given", "goes_given" or None. ``child_runs``, when given, are the runs of
    the children this run commissioned that ended, each ``{"go", "child", "goes", "report", "message", "ended_by",
    "child_runs"}``: the go of this run that commissioned it, the child's name, its goes as the runner hands them,
    and, where known, its report (None when it failed), the message it was sent (``asked`` is read from it), how it
    ended, and the runs of its own children in this same shape. A run of the record (``RecordedRun``) holds each:
    ``parent_go``, the last part of ``path``, ``goes``, ``reported["report"]``, ``message``, ``reported["ended_by"]``,
    and the runs whose ``parent_run`` is its ``run``. Returns::

        {"task.py": {"goes", "asked_model", "asked_only", "asked_only_refused", "asked_only_not_back",
                     "asked_only_answered", "goes_with_a_step", "steps", "repeated", "new_steps_share",
                     "returned_lines", "new_lines_share", "files_written", "written_never_run",
                     "commands", "commands_failed", "commissioned", "commissions_not_back"},
         "credit.py": {"rose_at", "rose_share", "first_rise", "end", "most", "goes_before_first_rise"},
         "yield_estimator.py": {"expected_at_first_go", "stopped_at", "ended_by", "last_gain",
                                "goes_after_last_gain", "stopped_before_any_rise"},
         "messages/final_to_parent.py": {"reported", "found", "not_settled", "neither"},
         "time": {"seconds", "median_go_seconds"},
         "by_file": {one plain sentence for each of the four files},
         "children": {"runs", "earned", "passed", "passes_through"}}   # only when child_runs is given

    ``steps`` holds, for each go that took a step, ``{"go", "steps": [{"tool", "argument"}, ...]}``, a child's run
    that came back as ``{"tool": "commission", "argument": <child name>}``.
    ``returned_lines`` holds, for each go that took a step, ``{"go", "lines", "new_lines", "new_lines_share"}``.
    ``files_written`` holds, for each file written or patched, ``{"path", "written_on", "run_after_last_write",
    "run_on"}``, ``run_on`` the goes of the commands after its first write that named it; ``written_never_run`` the
    paths whose last write no later command named. ``asked_only_answered`` counts the goes whose answer came back and that then took no step.
    ``commissioned`` counts the child runs the goes commissioned, and ``commissions_not_back`` those that failed or
    were refused.

    ``children["runs"]`` holds, for each child run, ``{"go", "child", "reading"}``, ``reading`` this same reading of
    that run. ``earned`` counts the child runs in which the child's own credit rose, ``passed`` those of them on whose
    commissioning go this Episode's credit rose too, and ``passes_through`` is ``passed`` over ``earned``. A child run
    that earned while this Episode's credit did not rise on its go is said in the sentence for ``credit.py``.
    """

    read = [_go(entry, place) for place, entry in enumerate(goes if isinstance(goes, list) else [], start=1)]
    task = _task(read)
    credit = _credit(read)
    estimator = _estimator(read, credit, ended_by)
    reported = _report(report, asked)
    seconds = [go["seconds"] for go in read if go["seconds"] is not None]
    children = None if child_runs is None else _children(child_runs, credit)
    reading = {
        TASK: {key: value for key, value in task.items() if not key.startswith("_")},
        CREDIT: {key: value for key, value in credit.items() if not key.startswith("_")},
        YIELD_ESTIMATOR: estimator,
        REPORT: {key: value for key, value in reported.items() if not key.startswith("_")},
        "time": {
            "seconds": sum(seconds) if seconds else None,
            "median_go_seconds": statistics.median(seconds) if seconds else None,
        },
        "by_file": {
            TASK: _task_sentence(task),
            CREDIT: _credit_sentence(task, credit, children["_not_reached"] if children else []),
            YIELD_ESTIMATOR: _estimator_sentence(read, estimator, credit),
            REPORT: _report_sentence(reported),
        },
    }
    if children is not None:
        reading["children"] = {key: value for key, value in children.items() if not key.startswith("_")}
    return reading


# -- one go, as far as it is the same for every Episode -------------------------------------------------------------


def _number(value: Any) -> float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    return float(value) if math.isfinite(value) else None


def _plain(text: str) -> str:
    return " ".join(text.split())


def _telling(library: str, arguments: Any) -> str:
    """The argument that tells a step of this tool apart from another, as text with runs of white space as one."""

    key = _TELLING.get(library, (None,))[0]
    if key is not None and isinstance(arguments, Mapping) and isinstance(arguments.get(key), str):
        return _plain(arguments[key])
    try:
        return _plain(json.dumps(arguments, sort_keys=True, default=repr))
    except (TypeError, ValueError, RecursionError):
        return _plain(repr(arguments))


def _returned_lines(calls: list[Mapping[str, Any]], commands: list[dict[str, Any]]) -> list[str]:
    """The lines a go's library tools returned, as text with runs of white space as one, empty lines left out."""

    texts = [command["output"] for command in commands]
    for call in calls:
        returned = call.get("returned")
        if not isinstance(returned, Mapping):
            continue
        if tool_key(call.get("library")) == _READ and isinstance(returned.get("text"), str):
            texts.append("\n".join(_LINE_NUMBER.sub("", line) for line in returned["text"].splitlines()))
        elif tool_key(call.get("library")) == _SEARCH and isinstance(returned.get("matches"), list):
            texts.extend(
                f"{match.get('path')}:{match.get('line')}: {match['text']}"
                for match in returned["matches"]
                if isinstance(match, Mapping) and isinstance(match.get("text"), str)
            )
    return [plain for text in texts for plain in map(_plain, text.splitlines()) if plain]


def _taken_lines(child: str, taken: Any) -> list[str]:
    """One line per value in what was taken of a child's report: the child, where the value stands, and the value as
    JSON; an empty dict or list is a value of its own."""

    lines = []
    waiting: list[tuple[str, Any]] = [("", taken)]
    while waiting:
        where, value = waiting.pop()
        if isinstance(value, Mapping) and value:
            inside = [(f"{where}.{key}" if where else str(key), item) for key, item in value.items()]
        elif isinstance(value, list) and value:
            inside = [(f"{where}[{index}]", item) for index, item in enumerate(value)]
        else:
            lines.append(f"{child} {where}: {json.dumps(value, sort_keys=True, default=repr)}")
            continue
        waiting.extend(reversed(inside))
    return lines


def _request(entry: Mapping[str, Any]) -> str:
    """The request a commission sent the child, as text, so two runs are the same step only when it was the same;
    "" when the runner's entry holds none."""

    if "request" not in entry:
        return ""
    try:
        return json.dumps(entry["request"], sort_keys=True, default=repr)
    except (TypeError, ValueError, RecursionError):
        return repr(entry["request"])


def _commissioned(outcome: Any) -> tuple[list[Mapping[str, Any]], list[Mapping[str, Any]]]:
    """The runner's entries of the child runs a go commissioned: those that came back, and those that failed."""

    listed = outcome.get("commissioned") if isinstance(outcome, Mapping) else None
    entries = [item for item in listed if isinstance(item, Mapping) and isinstance(item.get("child"), str)] if isinstance(listed, list) else []
    return [item for item in entries if "taken" in item], [item for item in entries if "taken" not in item and "failed" in item]


def _written_and_run(calls: list[Mapping[str, Any]], commands: list[dict[str, Any]]) -> list[tuple[str, str]]:
    """A go's writes and commands in the order its calls were made: ("wrote", path) or ("ran", command text).

    A write counts when the call came back without an error; a command is each of ``commands_of`` the go, taken in
    turn by the calls it was read from.
    """

    ran = iter(commands)
    done = []
    for call in calls:
        returned, arguments = call.get("returned"), call.get("arguments")
        if tool_key(call.get("library")) == _RUN and isinstance(call, dict) and isinstance(returned, dict):
            command = next(ran, None)
            if command is not None:
                done.append(("ran", command["command"]))
        elif (
            tool_key(call.get("library")) in _WRITES
            and isinstance(returned, Mapping)
            and not returned.get("error")
            and isinstance(arguments, Mapping)
            and isinstance(arguments.get("path"), str)
            and arguments["path"].strip()
        ):
            done.append(("wrote", posixpath.normpath(arguments["path"].strip())))
    return done


def _go(entry: Any, place: int) -> dict[str, Any]:
    entry = entry if isinstance(entry, Mapping) else {}
    number = entry.get("go")
    listed = entry.get("calls") if isinstance(entry.get("calls"), list) else []
    calls = [call for call in listed if isinstance(call, Mapping)]
    asks = [call for call in calls if tool_key(call.get("library")) == _ASK]
    # A step is (library, telling argument, what else must be the same for it to be the same step).
    steps = []
    for call in calls:
        library = tool_key(call.get("library"))
        if isinstance(library, str) and library != _ASK and "returned" in call:
            steps.append((library, _telling(library, call.get("arguments")), ""))
    came_back, not_back = _commissioned(entry.get("outcome"))
    steps.extend((_COMMISSION, _plain(item["child"]), _request(item)) for item in came_back)
    fit = entry.get("fit") if isinstance(entry.get("fit"), Mapping) else {}
    commands = commands_of(dict(entry))
    seconds = _number(entry.get("seconds"))
    taken = [line for item in came_back for line in _taken_lines(item["child"], item["taken"])]
    return {
        "go": number if isinstance(number, int) and not isinstance(number, bool) else place,
        "asks": asks,
        "steps": steps,
        "not_back": [(item["child"], item["failed"]) for item in not_back],
        "commands": commands,
        "written_and_run": _written_and_run(calls, commands),
        "lines": _returned_lines(calls, commands) + [plain for line in taken if (plain := _plain(line))],
        "before": _number(entry.get("credit_before")),
        "after": _number(entry.get("credit_after")),
        "expected": _number(fit.get("expected_next_gain")),
        "stop": entry.get("stop") is True,
        "seconds": seconds if seconds is not None and seconds >= 0 else None,
    }


def _share(part: int, whole: int) -> float | None:
    return part / whole if whole else None


# -- task.py: what a go does ----------------------------------------------------------------------------------------


def _ask_ended(asks: list[Mapping[str, Any]]) -> str:
    """How a go's asks ended when the go took no step: "answered", "refused" or "not_back"."""

    if any("returned" in ask for ask in asks):
        return "answered"
    if any(isinstance(ask.get("raised"), str) and ask["raised"].startswith(_REFUSED) for ask in asks):
        return "refused"
    return "not_back"


def _task(read: list[dict[str, Any]]) -> dict[str, Any]:
    asked_only: dict[str, list[int]] = {"answered": [], "refused": [], "not_back": []}
    seen: set[tuple[str, str]] = set()
    stepped, new, repeated, nothing_new = [], [], [], []
    # For each step a go that took nothing new took again, those goes.
    again: dict[tuple[str, str], list[int]] = {}
    shown = []
    lines_seen: set[str] = set()
    returned = []
    for go in read:
        # A go whose commissioned child failed did more than ask: it is said with the runs that did not come back.
        if go["asks"] and not go["steps"] and not go["not_back"]:
            asked_only[_ask_ended(go["asks"])].append(go["go"])
        if not go["steps"]:
            continue
        stepped.append(go["go"])
        taken = list(dict.fromkeys(go["steps"]))
        before = [step for step in taken if step in seen]
        if len(before) < len(taken):
            new.append(go["go"])
        else:
            nothing_new.append(go["go"])
            for step in before:
                again.setdefault(step, []).append(go["go"])
        if before:
            repeated.append(go["go"])
        seen.update(taken)
        fresh = sum(1 for line in go["lines"] if line not in lines_seen)
        lines_seen.update(go["lines"])
        returned.append({"go": go["go"], "lines": len(go["lines"]), "new_lines": fresh,
                         "new_lines_share": _share(fresh, len(go["lines"]))})
        shown.append({"go": go["go"], "steps": [{"tool": library.rsplit(".", 1)[-1], "argument": argument} for library, argument, _ in taken]})
    commands = [command for go in read for command in go["commands"]]
    not_back = [(go["go"], child, words) for go in read for child, words in go["not_back"]]
    return {
        "goes": len(read),
        "asked_model": sum(1 for go in read if go["asks"]),
        "asked_only": sum(len(goes) for goes in asked_only.values()),
        "asked_only_refused": len(asked_only["refused"]),
        "asked_only_not_back": len(asked_only["not_back"]),
        "asked_only_answered": len(asked_only["answered"]),
        "goes_with_a_step": len(stepped),
        "steps": shown,
        "repeated": len(repeated),
        "new_steps_share": _share(len(new), len(stepped)),
        "returned_lines": returned,
        "new_lines_share": _share(sum(go["new_lines"] for go in returned), sum(go["lines"] for go in returned)),
        "commands": len(commands),
        **_files(read),
        "commands_failed": sum(1 for command in commands if command["exit_code"] not in (None, 0)),
        "commissioned": sum(1 for go in read for library, _, _ in go["steps"] if library == _COMMISSION) + len(not_back),
        "commissions_not_back": len(not_back),
        "_asked_only": asked_only,
        "_stepped": stepped,
        "_nothing_new": nothing_new,
        "_again": again,
        "_no_call_back": [go["go"] for go in read if not go["asks"] and not go["steps"] and not go["not_back"]],
        "_not_back": not_back,
    }


def _named_in(path: str, command: str) -> bool:
    """Whether a command's text names the file: its path, or its base name as a word of its own."""

    return any(
        re.search(r"(?<![\w.\-])" + re.escape(name) + r"(?![\w\-]|\.\w)", command)
        for name in {path, posixpath.basename(path)}
    )


def _files(read: list[dict[str, Any]]) -> dict[str, Any]:
    """Every file the goes wrote, with whether a command named it after its last write."""

    order = [(place, go["go"], done) for place, go in enumerate(read) for done in go["written_and_run"]]
    files: dict[str, dict[str, Any]] = {}
    for at, (_, number, (did, what)) in enumerate(order):
        if did != "wrote":
            continue
        file = files.setdefault(what, {"path": what, "written_on": [], "_first": at, "_last_place": 0})
        if number not in file["written_on"]:
            file["written_on"].append(number)
        file["_last"], file["_last_place"] = at, order[at][0]
    for file in files.values():
        named = [(at, number) for at, (_, number, (did, what)) in enumerate(order) if did == "ran" and _named_in(file["path"], what)]
        file["run_on"] = list(dict.fromkeys(number for at, number in named if at > file["_first"]))
        file["run_after_last_write"] = any(at > file["_last"] for at, _ in named)
    shown = [{key: file[key] for key in ("path", "written_on", "run_after_last_write", "run_on")} for file in files.values()]
    return {
        "files_written": shown,
        "written_never_run": [file["path"] for file in shown if not file["run_after_last_write"]],
        # Files whose last write came before the run's last go: a command could have followed it.
        "_not_run_since": [file for file in files.values() if not file["run_after_last_write"] and file["_last_place"] < len(read) - 1],
    }


def _files_clauses(not_run: list[dict[str, Any]]) -> list[str]:
    clauses = []
    for file in not_run:
        if posixpath.splitext(file["path"])[1].lower() not in _RUN_OR_READ:
            continue
        said = f"{file['path']} was written on {_goes_named(file['written_on'])}"
        if file["run_on"]:
            said += f", named by a command on {_goes_named(file['run_on'])}, and by none after its last write"
        else:
            said += " and no command named it afterwards"
        clauses.append(said)
    return clauses


def _goes_named(numbers: list[int]) -> str:
    """Go numbers in words: go 3; go 2 to go 6 when they follow on; goes 1, 3 and 5 otherwise."""

    if len(numbers) == 1:
        return f"go {numbers[0]}"
    if numbers == list(range(numbers[0], numbers[0] + len(numbers))):
        return f"go {numbers[0]} to go {numbers[-1]}"
    return "goes " + ", ".join(map(str, numbers[:-1])) + f" and {numbers[-1]}"


def _quoted(text: str) -> str:
    return text if len(text) <= _QUOTED else text[: _QUOTED - 3] + "..."


def _step_said(step: tuple[str, str, str]) -> str:
    library, argument, _ = step
    if library == _COMMISSION:
        return f"commissioned {_quoted(argument)}"
    if library in _TELLING:
        return _TELLING[library][1].format(_quoted(argument))
    return f"called {library.rsplit('.', 1)[-1]} with {_quoted(argument)}"


def _lines(count: int) -> str:
    return f"{count} line" if count == 1 else f"{count} lines"


def _lines_clauses(returned: list[dict[str, Any]]) -> list[str]:
    """What the goes after the first that returned lines brought back that was new, when some of it was not."""

    came = [go for go in returned if go["lines"]]
    if len(came) < 2 or all(go["new_lines"] == go["lines"] for go in came):
        return []
    first, later = came[0], came[1:]
    clauses = []
    seen_only = [go["go"] for go in later if not go["new_lines"]]
    if seen_only:
        clauses.append(f"{_goes_named(seen_only)} returned only lines an earlier go had returned")
    total, fresh = sum(go["lines"] for go in came), sum(go["new_lines"] for go in came)
    clauses.append(
        f"{_goes_named([go['go'] for go in later])} returned {sum(go['new_lines'] for go in later)} new lines of "
        f"{sum(go['lines'] for go in later)}; go {first['go']} returned {_lines(first['lines'])}; "
        f"{fresh} of the {_lines(total)} returned were new when they came"
    )
    return clauses


def _task_sentence(task: dict[str, Any]) -> str:
    goes = task["goes"]
    if not goes:
        return f"{TASK}: no go was made, so the run showed nothing about what a go does."
    clauses = []
    if not task["goes_with_a_step"]:
        clauses.append(f"none of the {goes} goes took a step that came back")
    asked_only = task["_asked_only"]
    if task["asked_only"]:
        parts = [
            f"{how} on {_goes_named(asked_only[key])}"
            for key, how in (
                ("refused", "the task's own check refused the model's answer"),
                ("not_back", "the ask did not come back"),
                ("answered", "the answer came back and no step followed"),
            )
            if asked_only[key]
        ]
        clauses.append(f"{task['asked_only']} of the {goes} goes did nothing but ask the model: " + ", ".join(parts))
    if task["_no_call_back"]:
        clauses.append(f"{_goes_named(task['_no_call_back'])} called no library tool that came back")
    if task["_not_back"]:
        named = "; ".join(
            f"{child} on go {number} ({_quoted(_plain(words)) if isinstance(words, str) else 'no words'})"
            for number, child, words in task["_not_back"]
        )
        clauses.append(
            f"{task['commissions_not_back']} of the {task['commissioned']} child runs commissioned failed or were "
            f"refused, so nothing of them came back: {named}"
        )
    nothing_new = task["_nothing_new"]
    if nothing_new:
        counted = Counter({step: len(numbers) for step, numbers in task["_again"].items()})
        step, times = counted.most_common(1)[0]
        took = f"each {_step_said(step)}" if times == len(nothing_new) else f"most often {_step_said(step)} ({times} of them)"
        clauses.append(
            f"{len(nothing_new)} of the {task['goes_with_a_step']} goes that took a step repeated only steps an earlier "
            f"go had taken: {_goes_named(nothing_new)} {took}"
        )
    if task["commands_failed"]:
        clauses.append(f"{task['commands_failed']} of the {task['commands']} commands run exited other than 0")
    clauses.extend(_files_clauses(task["_not_run_since"]))
    clauses.extend(_lines_clauses(task["returned_lines"]))
    if not clauses:
        return (
            f"{TASK}: showed nothing against it: all {goes} goes took a step, each a step not taken before, "
            f"and every command run exited 0."
        )
    return f"{TASK}: " + "; ".join(clauses) + "."


# -- credit.py: what is now established -----------------------------------------------------------------------------


def _credit(read: list[dict[str, Any]]) -> dict[str, Any]:
    rose = [go["go"] for go in read if go["before"] is not None and go["after"] is not None and go["after"] > go["before"]]
    stepped = {go["go"] for go in read if go["steps"]}
    afters = [go["after"] for go in read if go["after"] is not None]
    first = rose[0] if rose else None
    return {
        "rose_at": rose,
        "rose_share": _share(len(stepped.intersection(rose)), len(stepped)),
        "first_rise": first,
        "end": afters[-1] if afters else None,
        "most": held_credit([{"credit_after": after} for after in afters])[-1] if afters else None,
        "goes_before_first_rise": len(read) if first is None else next(i for i, go in enumerate(read) if go["go"] == first),
        "_rose_on_a_step": len(stepped.intersection(rose)),
    }


def _said_number(value: float) -> str:
    return f"{value:.3g}"


def _children(child_runs: Any, credit: dict[str, Any]) -> dict[str, Any]:
    """Each child run read as this run is, and the share of those that earned on whose go this Episode's credit rose.

    A run whose commissioning go is not known is read and listed, and left out of the share.
    """

    runs = []
    for entry in child_runs if isinstance(child_runs, list) else []:
        if not isinstance(entry, Mapping):
            continue
        go, child = entry.get("go"), entry.get("child")
        message = entry.get("message") if isinstance(entry.get("message"), Mapping) else {}
        runs.append({
            "go": go if isinstance(go, int) and not isinstance(go, bool) else None,
            "child": child if isinstance(child, str) else None,
            "reading": read_trial_run(
                entry.get("goes"), entry.get("report"), message.get("asked"), entry.get("ended_by"), entry.get("child_runs")
            ),
        })
    earned = [run for run in runs if run["go"] is not None and run["reading"][CREDIT]["first_rise"] is not None]
    passed = [run for run in earned if run["go"] in credit["rose_at"]]
    return {
        "runs": runs,
        "earned": len(earned),
        "passed": len(passed),
        "passes_through": _share(len(passed), len(earned)),
        "_not_reached": [run for run in earned if run not in passed],
    }


def _not_reached_said(runs: list[dict[str, Any]]) -> str:
    named = [f"the child {run['child'] or 'without a name'} earned credit in its run commissioned on go {run['go']}" for run in runs]
    if len(named) == 1:
        return (
            f"{named[0]} and this Episode's credit did not rise on that go: what the child established did not reach "
            "this Episode's credit"
        )
    return (
        f"{', and '.join(named)}, and this Episode's credit did not rise on those goes: what the children established "
        "did not reach this Episode's credit"
    )


def _credit_sentence(task: dict[str, Any], credit: dict[str, Any], not_reached: list[dict[str, Any]]) -> str:
    sentence = _own_credit_sentence(task, credit)
    if not not_reached:
        return sentence
    rest = sentence.removeprefix(f"{CREDIT}: ").removeprefix("showed nothing against it: ")
    return f"{CREDIT}: {_not_reached_said(not_reached)}; {rest}"


def _own_credit_sentence(task: dict[str, Any], credit: dict[str, Any]) -> str:
    goes, stepped = task["goes"], task["goes_with_a_step"]
    if not goes:
        return f"{CREDIT}: no go was made, so the run showed nothing about what is established."
    if credit["first_rise"] is None:
        if stepped:
            return f"{CREDIT}: credit did not rise on any of the {stepped} goes that took a step, in {goes} goes."
        return f"{CREDIT}: credit did not rise on any of the {goes} goes, and no go took a step it could credit."
    said = (
        f"credit rose on {_goes_named(credit['rose_at'])}, on {credit['_rose_on_a_step']} of the {stepped} goes that "
        f"took a step, first at go {credit['first_rise']}"
    )
    if credit["end"] is not None and credit["most"] is not None and credit["end"] < credit["most"]:
        return f"{CREDIT}: {said}, but it fell back from the {_said_number(credit['most'])} it held to {_said_number(credit['end'])}."
    end = f", ending at {_said_number(credit['end'])}" if credit["end"] is not None else ""
    return f"{CREDIT}: showed nothing against it: {said}{end}."


# -- yield_estimator.py: when to stop -------------------------------------------------------------------------------


def _estimator(read: list[dict[str, Any]], credit: dict[str, Any], ended_by: Any) -> dict[str, Any]:
    stopped = next((go["go"] for go in read if go["stop"]), None)
    credited = [
        {"go": go["go"], "credit_before": go["before"], "credit_after": go["after"]}
        for go in read
        if go["before"] is not None and go["after"] is not None
    ]
    gained = last_gain(credited)
    places = [go["go"] for go in read]
    return {
        "expected_at_first_go": read[0]["expected"] if read else None,
        "stopped_at": stopped,
        "ended_by": ended_by if ended_by in ENDED_BY else None,
        "last_gain": gained,
        "goes_after_last_gain": len(places) - 1 - places.index(gained) if gained in places else None,
        "stopped_before_any_rise": stopped is not None and (credit["first_rise"] is None or credit["first_rise"] > stopped),
    }


def _estimator_sentence(read: list[dict[str, Any]], estimator: dict[str, Any], credit: dict[str, Any]) -> str:
    if not read:
        return f"{YIELD_ESTIMATOR}: no go was made, so the run showed nothing about when to stop."
    expected = estimator["expected_at_first_go"]
    first = read[0]["go"]
    hoped = (
        f"it expected {_said_number(expected)} at go {first}"
        if expected is not None
        else f"it gave no number it expected at go {first}"
    )
    stopped = estimator["stopped_at"]
    if estimator["stopped_before_any_rise"]:
        return f"{YIELD_ESTIMATOR}: ended the run at go {stopped} before credit ever rose; {hoped}."
    if stopped is not None:
        after = estimator["goes_after_last_gain"]
        since = f", {after} goes after the last gain at go {estimator['last_gain']}" if after is not None else ""
        return f"{YIELD_ESTIMATOR}: showed nothing against it: ended the run at go {stopped}{since}; {hoped}."
    if estimator["ended_by"] == "time_given":
        ended = f"its stop rule did not say stop in the {len(read)} goes made before the time given ran out"
    elif estimator["ended_by"] == "goes_given":
        ended = f"its stop rule did not say stop in the {len(read)} goes given"
    else:
        ended = f"its stop rule did not say stop on any of the {len(read)} goes"
    rose = "" if credit["first_rise"] is not None else ", though credit never rose"
    return f"{YIELD_ESTIMATOR}: {ended}{rose}; {hoped}."


# -- messages/final_to_parent.py: what comes back -------------------------------------------------------------------


def _names(part: Any) -> list[str]:
    if isinstance(part, Mapping):
        return [name for name in part if isinstance(name, str)]
    if isinstance(part, list):
        return [name for name in part if isinstance(name, str)]
    return []


def _report(report: Any, asked: Any) -> dict[str, Any]:
    if not isinstance(report, Mapping):
        return {"reported": False, "found": [], "not_settled": [], "neither": [], "_why": {}}
    found, not_settled = _names(report.get("found")), _names(report.get("not_settled"))
    pieces = _names(asked) or list(dict.fromkeys(found + not_settled))
    why = report.get("not_settled") if isinstance(report.get("not_settled"), Mapping) else {}
    return {
        "reported": True,
        "found": [piece for piece in pieces if piece in found],
        "not_settled": [piece for piece in pieces if piece in not_settled and piece not in found],
        "neither": [piece for piece in pieces if piece not in found and piece not in not_settled],
        "_why": {piece: why[piece] for piece in pieces if isinstance(why.get(piece), str)},
    }


def _report_sentence(reported: dict[str, Any]) -> str:
    if not reported["reported"]:
        return f"{REPORT}: no report came back."
    clauses = []
    if reported["not_settled"]:
        named = [
            f"{piece} ({_quoted(_plain(reported['_why'][piece]))})" if piece in reported["_why"] else piece
            for piece in reported["not_settled"]
        ]
        clauses.append("not settled: " + "; ".join(named))
    if reported["neither"]:
        clauses.append("in neither found nor not settled: " + ", ".join(reported["neither"]))
    found = "found: " + ", ".join(reported["found"]) if reported["found"] else "nothing asked was found"
    if not reported["found"] and not clauses:
        return f"{REPORT}: a report came back that names no piece."
    if not clauses:
        return f"{REPORT}: showed nothing against it: every asked piece stands in found ({', '.join(reported['found'])})."
    return f"{REPORT}: " + "; ".join([found, *clauses]) + "."
