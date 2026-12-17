"""Checks that a folder's credit and stop rule follow its work, and that its own grader behaves, before it ever runs.

These are four more checks of an Episode folder, in the form every check of
``episode_folder_checks`` returns, ``{"passed", "tried", "seen", "reason"}``,
and like them facts for a designer, never a gate:

- ``credit_rises_with_better``: pairs of made-up outcome lists that are the
  same but for one measured number; the second is the better (a lower error,
  a higher count), and the folder's own internal_summary and credit must give
  it more. A credit that only counts that a number exists gives both the same.
- ``stop_holds_while_improving``: a made-up run of goes in which the measured
  result keeps improving; each go's credit is worked out by the folder's own
  credit, and its fit and should_stop must not stop on that record. A stop
  rule that counts goes, or that waits for gains larger than the work makes,
  stops.
- ``work_of_a_command_counts``: one trial go whose commands are answered
  with made-up output that holds a measured result; the outcome it returns
  must give the credit something to rise on. A task that keeps nothing of
  what its command printed leaves nothing.
- ``own_grader_behaves``: a grader of the folder's own, a file beside task.py
  defining grade(measurements), is called on two made-up sets of
  measurements, the second the surer; its sheet must have every part of
  ``OWN_SHEET`` (the parts the root takes such a sheet with), a value that is
  a number, an object of what it was filled from, a certainty from 0 to 1,
  be the same twice, and be more certain of the surer set.

Only the folder's own functions are called, and its tools are the stand-ins of
``episode_folder_checks``: nothing runs. ``_trial_go`` is the one trial go the
checks that need a go that gets something back share: this module's
``work_of_a_command_counts``, ``needs_come_back`` and ``passes_on_what_matters``.
"""

from __future__ import annotations

import contextlib
import copy
import importlib
import inspect
from pathlib import Path
from typing import Any, Callable, Mapping

from gpal.episodic_workflow.episode_support.episode_folder_checks import (
    _CALLED_FOR_REAL,
    _STOOD_IN,
    HowFarACheckLooks,
    _credit_of,
    _finite,
    _folder_texts,
    _NoChildren,
    _not_loaded,
    _kind,
    _origin,
    _plain,
    _qualified,
    _result,
    _said,
    _walk,
    _WalkEnded,
    sheet_rows,
)
from gpal.episodic_workflow.episode_support.episode_graders_questions import own_graders
from gpal.episodic_workflow.episode_support.library_copies import key_of, kin_of
from gpal.episodic_workflow.episode_support.model_asking import Rejection, ask_model
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from episode_runtime.episode_folder import EpisodeFolder, EpisodeFolderError, loaded

__all__ = [
    "OWN_SHEET",
    "credit_rises_with_better",
    "own_grader_behaves",
    "own_graders_in",
    "stop_holds_while_improving",
    "work_of_a_command_counts",
]


def _given(folder: EpisodeFolder, message: Any) -> dict[str, Any] | str:
    """What the folder's read_from_parent gives on ``message``; or why it gives nothing a summary can be made from."""
    try:
        given = folder.parts["read_from_parent"].read_from_parent(copy.deepcopy(message))
    except Exception as exc:  # the Episode's own code: report it to the designer
        return f"{_said(folder, exc, 'messages/read_from_parent.py')}, on the message given."
    return given if isinstance(given, dict) else f"read_from_parent returned {given!r}; it must return a dict."


def _credit_after(folder: EpisodeFolder, given: dict[str, Any], outcomes: list[Any]) -> tuple[float | None, str | None]:
    """The folder's credit of its own summary after ``outcomes``; or what went wrong making it."""
    try:
        summary = folder.parts["internal_summary"].internal_summary(copy.deepcopy(given), copy.deepcopy(outcomes))
    except Exception as exc:  # the Episode's own code: report it to the designer
        return None, f"{_said(folder, exc, 'messages/internal_summary.py')}, on {len(outcomes)} outcomes"
    if not isinstance(summary, dict):
        return None, f"internal_summary returned {summary!r}; it must return a dict"
    value, wrong = _credit_of(folder, summary)
    return value, (None if wrong is None else f"credit {wrong}")


async def _on(path: str | Path, tried: Any, look) -> dict[str, Any]:
    with contextlib.ExitStack() as stack:
        try:
            folder = stack.enter_context(loaded(path))
        except EpisodeFolderError as error:
            return _not_loaded(path, error.problems, tried)
        return await look(folder)


# -- credit_rises_with_better -----------------------------------------------------------------


def _number(value: Any) -> bool:
    return _finite(value)


def _one_number_apart(first: Any, second: Any, at: tuple = ()) -> list[tuple[tuple, Any, Any]] | str:
    """Where ``first`` and ``second`` differ, as (path, first's value, second's value); or why they are not alike in
    form (a key or an item one has and the other has not, or a value of another kind)."""
    if isinstance(first, Mapping) and isinstance(second, Mapping):
        if set(first) != set(second):
            odd = sorted(str(key) for key in set(first) ^ set(second))
            return f"at {_at(at)} one holds {', '.join(odd)} and the other does not"
        found: list = []
        for key in first:
            inner = _one_number_apart(first[key], second[key], at + (key,))
            if isinstance(inner, str):
                return inner
            found += inner
        return found
    if isinstance(first, list) and isinstance(second, list):
        if len(first) != len(second):
            return f"at {_at(at)} one holds {len(first)} items and the other {len(second)}"
        found = []
        for index, (left, right) in enumerate(zip(first, second)):
            inner = _one_number_apart(left, right, at + (index,))
            if isinstance(inner, str):
                return inner
            found += inner
        return found
    if first == second and type(first) is type(second):
        return []
    return [(at, first, second)]


def _at(at: tuple) -> str:
    return "/".join(map(str, at)) or "the top"


def _pair_form(pair: Any) -> tuple[tuple, Any, Any] | str:
    """The one number in which the second list of a pair differs from the first; or why the pair is not of that form."""
    if not (isinstance(pair, (list, tuple)) and len(pair) == 2 and all(isinstance(side, list) for side in pair)):
        return "it is not two lists of outcomes"
    apart = _one_number_apart(pair[0], pair[1])
    if isinstance(apart, str):
        return f"its two lists are not alike in form: {apart}"
    if len(apart) != 1:
        places = ", ".join(_at(at) for at, _, _ in apart) or "nowhere"
        return f"its two lists differ in {len(apart)} places ({places}), not in one measured number"
    at, before, after = apart[0]
    if not (_number(before) and _number(after)):
        return f"its two lists differ at {_at(at)} in {before!r} and {after!r}, which are not both numbers"
    return apart[0]


async def credit_rises_with_better(path: str | Path, message: Any, better_pairs: list[Any]) -> dict[str, Any]:
    """Whether the folder's credit gives more when one measured result is better, and not only for having one.

    ``message`` is a message a parent would send; ``better_pairs`` are pairs
    ``[outcomes, outcomes]``, two lists of made-up outcomes of goes, in order,
    that are the same but for one number, a measured result that is better in
    the second (a lower error, a higher count). A pair not of that form is not
    tried, and is named. On each pair the folder's own read_from_parent,
    internal_summary and credit are called, as a run calls them. Passed when
    at least one pair was tried and the credit of every second list is above
    that of its first. Seen, per pair: where it differs and how, and the two
    credits; or why it was not tried.
    """
    pairs = list(better_pairs)
    tried = {
        "pairs": len(pairs),
        "how": "read_from_parent(message), then internal_summary(given, outcomes) and credit(summary) on each list "
        "of each pair whose second list differs from the first in one number only",
    }

    async def look(folder: EpisodeFolder) -> dict[str, Any]:
        given = _given(folder, message)
        if isinstance(given, str):
            return _result(False, tried, {"given": given}, f"No pair was tried: {given}")
        seen: list[dict[str, Any]] = []
        for index, pair in enumerate(pairs, start=1):
            form = _pair_form(pair)
            if isinstance(form, str):
                seen.append({"pair": index, "not_tried": form})
                continue
            at, before, after = form
            credits, wrong = [], None
            for side in pair:
                value, wrong = _credit_after(folder, given, side)
                credits.append(value)
                if wrong is not None:
                    break
            entry = {"pair": index, "differs_at": _at(at), "from": before, "to": after, "credit": credits}
            seen.append({**entry, "wrong": wrong} if wrong else entry)
        return _rises(_plain(seen), tried)

    return await _on(path, tried, look)


def _rises(seen: list[dict[str, Any]], tried: Any) -> dict[str, Any]:
    tried_pairs = [each for each in seen if "not_tried" not in each]
    words = [
        f"Pair {each['pair']} was not tried: {each['not_tried']}; a pair is two lists of outcomes that are the same "
        "but for one measured result, better in the second."
        for each in seen
        if "not_tried" in each
    ]
    if not tried_pairs:
        words.insert(
            0,
            "No pair was tried, so whether credit rises when the work is better was not seen. Give pairs of outcome "
            "lists that are the same but for one measured result, better in the second, for example an error of "
            "0.142 in the first and 0.131 in the second.",
        )
        return _result(False, tried, {"pairs": seen}, " ".join(words))
    failing = []
    for each in tried_pairs:
        if each.get("wrong"):
            failing.append(f"On pair {each['pair']} {each['wrong']}.")
            continue
        low, high = each["credit"]
        if not high > low:
            how = "the same credit" if high == low else "less credit to the second"
            failing.append(
                f"Pair {each['pair']} changes {each['differs_at']} from {each['from']} to {each['to']}, and credit "
                f"gave {low} and {high}: {how}."
            )
    if failing:
        words = failing + words
        words.append(
            "A credit that only counts that a measured result exists gives both lists of a pair the same. Credit that "
            "reads the value, and gives more as it gets better (less as an error grows, more as a count grows), "
            "rises; change credit.py, or what internal_summary keeps of the result, so that it does."
        )
        return _result(False, tried, {"pairs": seen}, " ".join(words))
    words.insert(
        0,
        f"On each of the {len(tried_pairs)} pairs tried, credit gave more to the list whose measured result is "
        "better: it reads the value of the result, not only that there is one.",
    )
    return _result(True, tried, {"pairs": seen}, " ".join(words))


# -- stop_holds_while_improving ----------------------------------------------------------------


async def stop_holds_while_improving(path: str | Path, message: Any, improving: list[Any]) -> dict[str, Any]:
    """Whether the folder's stop rule holds while the work keeps getting better.

    ``improving`` is a made-up run of goes, their outcomes in order, in which
    a measured result keeps improving. The record a run would make of it is
    built with the folder's own read_from_parent, internal_summary and
    credit (the credit before go 1, then after each go), and fit and
    should_stop are walked over it go by go, as a run walks them. Passed when
    the rule did not stop on it. Seen: the credits, at which go it stopped,
    and what went wrong, if anything did.
    """
    outcomes = list(improving)
    tried = {
        "goes": len(outcomes),
        "how": "the credit of internal_summary(given, the first k outcomes) for every k, as record entries; then fit "
        "and should_stop after each go, with the folder's own SETTINGS",
    }

    async def look(folder: EpisodeFolder) -> dict[str, Any]:
        if len(outcomes) < 2 or not all(isinstance(outcome, dict) for outcome in outcomes):
            return _result(
                False,
                tried,
                {"goes": len(outcomes)},
                "No run was tried: give, as \"improving\", the outcomes of at least two goes, in order, each a dict in "
                "the form the folder's go returns, in which a measured result keeps getting better (an error of "
                "0.0619, then 0.0594, then 0.0578, say).",
            )
        given = _given(folder, message)
        if isinstance(given, str):
            return _result(False, tried, {"given": given}, f"No run was tried: {given}")
        credits = []
        for count in range(len(outcomes) + 1):
            value, wrong = _credit_after(folder, given, outcomes[:count])
            if wrong is not None:
                return _result(False, tried, {"credits": credits, "wrong": wrong}, f"No record could be made: {wrong}.")
            credits.append(value)
        record = [
            {"go": go, "credit_before": credits[go - 1], "credit_after": credits[go], "outcome": outcomes[go - 1]}
            for go in range(1, len(outcomes) + 1)
        ]
        walked = _walk(folder, record)
        seen = _plain({"credits": credits, "stopped_at": walked["stopped_at"], "wrong": walked["wrong"]})
        return _held(seen, len(outcomes), tried)

    return await _on(path, tried, look)


def _held(seen: dict[str, Any], goes: int, tried: Any) -> dict[str, Any]:
    credits = seen["credits"]
    if seen["wrong"] is not None:
        return _result(False, tried, seen, f"On the improving run the estimator went wrong {seen['wrong']}.")
    if seen["stopped_at"] is None:
        return _result(
            True,
            tried,
            seen,
            f"On a run of {goes} goes whose measured result keeps improving the stop rule did not stop: it holds while "
            "the work gets better.",
        )
    words = [
        f"On a run of {goes} goes whose measured result keeps improving the stop rule stopped at go "
        f"{seen['stopped_at']}; the folder's own credit gave {', '.join(f'{value:g}' for value in credits)} before "
        "and after each go."
    ]
    if not credits[-1] > credits[0]:
        words.append(
            "Its credit did not rise along these goes, so the rule saw nothing coming: change the credit first, so "
            "that it reads the measured result's value (see credit_rises_with_better)."
        )
    else:
        words.append(
            "A rule that reads the size of recent gains holds while gains keep coming, however small they are against "
            "the first; one that counts goes, or waits for a gain larger than this work makes, stops it. Change fit "
            "or its SETTINGS (what counts as no gain, say: the size of one step of the measured result) so that it "
            "holds here."
        )
    return _result(False, tried, seen, " ".join(words))


# -- the trial go -----------------------------------------------------------------------------------------------


async def _trial_go(
    folder: EpisodeFolder, summary: dict[str, Any], outputs: list[dict[str, Any]], answers: list[Any]
) -> dict[str, Any]:
    """One go of the folder's task with its tools stood in for, the way ``_dry_go`` stands in for them, with one
    difference: a command is answered with the next made-up output and an ask with the next made-up answer, passed
    through the go's own admit, so the go goes on as a real one would. The file tools answer as their stand-ins do.
    Returns {"outcome" (None when the go gave none), "wrong" (why, or None), "commands" (each as it was answered),
    "shown" (what each ask handed the model), "calls" (the commands as a run records them)}.
    """
    commands: list[dict[str, Any]] = []
    shown: list[list[Any]] = []
    calls: list[dict[str, Any]] = []
    made = 0

    def counted() -> int:
        nonlocal made
        if made >= HowFarACheckLooks.calls_of_a_dry_go:
            raise _WalkEnded
        made += 1
        return made

    def commanded(name: str) -> Callable[..., Any]:
        async def stand_in(command: str) -> dict[str, Any]:
            number = counted()
            given = outputs[len(commands)] if len(commands) < len(outputs) else {"exit_code": 0, "output": ""}
            answered = {"command": command, "exit_code": given["exit_code"], "output": given["output"]}
            commands.append(answered)
            calls.append(
                {"call": number, "tool": name, "library": _qualified(run_command), "arguments": {"command": command}, "returned": dict(answered)}
            )
            return dict(answered)

        return stand_in

    def asking(rejection: type) -> Callable[..., Any]:
        # A refusal is the Rejection beside the bound ask_model, so the task catches it as its own copy's.
        async def asked(role: str, instructions: str, text: str, admit: Callable[[Any], Any], form: Mapping[str, Any]) -> Any:
            counted()
            shown.append([role, instructions, text])
            if len(shown) > len(answers):
                raise rejection(
                    "unusable_answer",
                    "answer",
                    "this go was made by a check, which asks no model and was given no made-up answer for this ask, so "
                    "the answer is refused as an answer that cannot be used is",
                )
            return admit(copy.deepcopy(answers[len(shown) - 1]))

        return asked

    def stood_in(answer: Callable[..., Any]) -> Callable[..., Any]:
        # A run hands every tool so that go awaits it, whether the function is a plain one or an async one.
        async def stand_in(*args: Any, **kwargs: Any) -> Any:
            counted()
            returned = answer(*args, **kwargs)
            return await returned if inspect.isawaitable(returned) else returned

        return stand_in

    async def not_called(*args: Any, **kwargs: Any) -> dict[str, Any]:
        counted()
        return {}

    tools: dict[str, Callable[..., Any]] = {}
    for name, tool in folder.parts["episode"].TOOLS.items():
        kind = _kind(*_origin(tool, folder.path)) or ""
        if kind == key_of(run_command):
            tools[name] = commanded(name)
        elif kind == key_of(ask_model):
            tools[name] = asking(kin_of(tool, "Rejection", Rejection))
        elif kind in _STOOD_IN:
            tools[name] = stood_in(_STOOD_IN[kind][0])
        elif kind.startswith(_CALLED_FOR_REAL):
            tools[name] = stood_in(tool)
        else:
            tools[name] = not_called
    outcome, wrong = None, None
    try:
        returned = await folder.parts["task"].go(copy.deepcopy(summary), tools, _NoChildren())
    except _WalkEnded:
        wrong = f"it was still calling its tools after {HowFarACheckLooks.calls_of_a_dry_go} calls, as far as a check answers"
    except Exception as exc:  # the Episode's own code: report it to the designer
        wrong = _said(folder, exc, "task.py")
    else:
        if isinstance(returned, dict):
            outcome = _plain(returned)
        else:
            wrong = f"go returned {returned!r}; it must return a dict"
    return {"outcome": outcome, "wrong": wrong, "commands": commands, "shown": shown, "calls": calls}


# What a trial go is given, said wherever none was.
WHAT_TO_GIVE = (
    'Give "commands", what the commands of one go print, in the order the go runs them, each {"command": text, '
    '"exit_code": a whole number, "output": text}, with output that holds the measured result; and "answers", the '
    "answers the go's model would give, in the order the go asks."
)


def _asks_beyond(trial: dict[str, Any], answers: list[Any]) -> str:
    """What is said when the trial go asked its model more often than answers were given."""
    if len(trial["shown"]) <= len(answers):
        return ""
    return (
        f" The go asked its model {len(trial['shown'])} times and {len(answers)} answers were given; an ask beyond them is "
        'refused as an answer that cannot be used is, so give, as "answers", what its model would answer.'
    )


# -- work_of_a_command_counts ------------------------------------------------------------------


def _commands_form(commands: Any) -> list[dict[str, Any]] | str:
    """The commands as run_command returns them, {"command", "exit_code", "output"}; or why they are not that."""
    if not isinstance(commands, list) or not commands:
        return "no commands were given"
    ran = []
    for index, command in enumerate(commands, start=1):
        if not (isinstance(command, Mapping) and isinstance(command.get("command"), str) and isinstance(command.get("output"), str)):
            return f'command {index} is not {{"command": text, "exit_code": a whole number, "output": text}}'
        code = command.get("exit_code", 0)
        ran.append({"command": command["command"], "exit_code": code if isinstance(code, int) else 0, "output": command["output"]})
    return ran


async def work_of_a_command_counts(path: str | Path, message: Any, commands: list[Any], answers: list[Any] = ()) -> dict[str, Any]:
    """Whether what a go's command printed can raise the credit: the task reads what its command returned and keeps it.

    One trial go (``_trial_go``) is made on the summary a first go is given,
    each command it runs answered with the next of ``commands`` (``{"command",
    "exit_code", "output"}``, made-up output that holds a measured result) and
    each ask of its model with the next of ``answers``. The outcome go returns
    is put after no outcome, and the folder's own credit is read on the summary
    without it and with it. Passed when the credit with it is above the credit
    without it. Seen: how many commands the go ran, how many times it asked its
    model, why it gave no outcome when it gave none, the two credits, and how
    many rows with a sheet the report then holds.
    """
    answers = list(answers)
    tried = {
        "answers": len(answers),
        "how": "one trial go on the first go's summary, each command answered with the made-up output given and each "
        "ask with the made-up answer given; then credit(internal_summary(given, [])) against "
        "credit(internal_summary(given, [that go's outcome]))",
    }

    async def look(folder: EpisodeFolder) -> dict[str, Any]:
        ran = _commands_form(commands)
        if isinstance(ran, str):
            return _result(False, tried, {"commands": ran}, f"No go was tried: {ran}. {WHAT_TO_GIVE}")
        given = _given(folder, message)
        if isinstance(given, str):
            return _result(False, tried, {"given": given}, f"No go was tried: {given}")
        try:
            first = folder.parts["internal_summary"].internal_summary(copy.deepcopy(given), [])
        except Exception as exc:  # the Episode's own code: report it to the designer
            said = f"{_said(folder, exc, 'messages/internal_summary.py')}, on no outcome"
            return _result(False, tried, {"summary": said}, f"No go was tried: {said}.")
        trial = await _trial_go(folder, first, ran, answers)
        seen: dict[str, Any] = {"commands_run": len(trial["commands"]), "asks": len(trial["shown"])}
        if trial["outcome"] is None:
            seen["wrong"] = trial["wrong"]
            return _result(False, tried, seen, f"The go did not return an outcome: {trial['wrong']}.{_asks_beyond(trial, answers)}")
        without, wrong = _credit_after(folder, given, [])
        with_it, wrong_with = (None, None) if wrong else _credit_after(folder, given, [trial["outcome"]])
        seen |= {"credit_without": without, "credit_with": with_it, "rows_with_a_sheet": _sheet_rows_after(folder, given, trial["outcome"], message)}
        if wrong or wrong_with:
            return _result(False, tried, seen, f"The credit could not be read: {wrong or wrong_with}.")
        return _counted(seen, tried, _asks_beyond(trial, answers))

    return await _on(path, tried, look)


def _sheet_rows_after(folder: EpisodeFolder, given: dict[str, Any], outcome: dict[str, Any], message: Any) -> int | None:
    """How many rows with a sheet the folder's report holds after the trial go's outcome; None when no report is made."""
    asked = message.get("asked") if isinstance(message, Mapping) else None
    try:
        summary = folder.parts["internal_summary"].internal_summary(copy.deepcopy(given), [_plain(outcome)])
        report = folder.parts["final_to_parent"].final_to_parent(summary, list(asked or []))
    except Exception:  # the Episode's own code: this count is a fact beside the check, and its other checks say why
        return None
    return len(sheet_rows(report))


def _counted(seen: dict[str, Any], tried: Any, asks_beyond: str) -> dict[str, Any]:
    if seen["credit_with"] > seen["credit_without"]:
        return _result(
            True,
            tried,
            seen,
            "With what its command printed in the go's outcome, the credit rose: the task reads what its command "
            "returned and keeps it.",
        )
    if not seen["commands_run"]:
        return _result(False, tried, seen, f"The go ran no command, so what a command printed never reached it.{asks_beyond}")
    return _result(
        False,
        tried,
        seen,
        f"The go ran {seen['commands_run']} command{'' if seen['commands_run'] == 1 else 's'} answered with a measured "
        f"result, yet the credit with the go's outcome ({seen['credit_with']:g}) is not above the credit without it "
        f"({seen['credit_without']:g}): the outcome keeps nothing of what the command printed. Read the \"output\" "
        f"run_command returns and keep the measured result, with the lines it stands on, in the outcome.{asks_beyond}",
    )


# -- own_grader_behaves ------------------------------------------------------------------------

# The parts of the sheet a folder's own grader returns, the form of the library's tests' sheets with a certainty:
# what the root takes a sheet of an Episode's own grader with (read_from_child reads these parts).
OWN_SHEET = ("test", "measured", "value", "certainty", "certainty_how", "assumptions")


def own_graders_in(path: str | Path) -> list[str]:
    """The folder's own graders: Python files at its top that are no part of an Episode folder and define grade()."""
    return own_graders(_folder_texts(Path(path)))


def _sheet_of(grade: Any, measurements: Any) -> tuple[Any, str | None]:
    try:
        return grade(copy.deepcopy(measurements)), None
    except Exception as exc:  # the Episode's own code: report it to the designer
        return None, f"grade raised {type(exc).__name__}: {exc}"


def _certainty(sheet: Any) -> float | None:
    value = sheet.get("certainty") if isinstance(sheet, Mapping) else None
    return float(value) if _finite(value) and 0.0 <= value <= 1.0 else None


def _tried_grader(module: Any, less_sure: Any, surer: Any) -> dict[str, Any]:
    """What one grader of the folder's own did on the two sets of measurements, as code sees it."""
    grade = getattr(module, "grade")
    seen: dict[str, Any] = {}
    first, raised = _sheet_of(grade, less_sure)
    if raised:
        return {"raised": raised}
    seen["missing_parts"] = [part for part in OWN_SHEET if not isinstance(first, Mapping) or part not in first]
    seen["certainty_from_0_to_1"] = _certainty(first) is not None
    seen["says_how"] = isinstance(first, Mapping) and isinstance(first.get("certainty_how"), str) and bool(first["certainty_how"].strip())
    seen["value_is_a_number"] = isinstance(first, Mapping) and _finite(first.get("value"))
    seen["measured_is_an_object"] = isinstance(first, Mapping) and isinstance(first.get("measured"), Mapping)
    again, raised = _sheet_of(grade, less_sure)
    seen["same_twice"] = raised is None and _plain(again) == _plain(first)
    second, raised = _sheet_of(grade, surer)
    if raised:
        return {**seen, "raised": raised}
    seen["certainty"] = [_certainty(first), _certainty(second)]
    seen["surer_is_more_certain"] = None not in seen["certainty"] and seen["certainty"][1] > seen["certainty"][0]
    if isinstance(less_sure, list) and len(less_sure) > 1:
        turned, raised = _sheet_of(grade, list(reversed(less_sure)))
        seen["order_does_not_matter"] = raised is None and _certainty(turned) == _certainty(first)
    else:
        seen["order_does_not_matter"] = None
    return _plain(seen)


def _grader_faults(file: str, seen: dict[str, Any]) -> list[str]:
    if "raised" in seen:
        return [f"{file}: {seen['raised']}."]
    faults = []
    if seen["missing_parts"]:
        faults.append(f"{file}: the sheet grade returns lacks {', '.join(seen['missing_parts'])}.")
    if not seen["certainty_from_0_to_1"]:
        faults.append(f"{file}: its certainty is not a number from 0 to 1.")
    if not seen["says_how"]:
        faults.append(f"{file}: its certainty_how is not a sentence saying how the certainty was reached.")
    if not seen["value_is_a_number"]:
        faults.append(f"{file}: its value is not a number.")
    if not seen["measured_is_an_object"]:
        faults.append(f"{file}: its measured is not an object of what it was filled from, each by name.")
    if not seen["same_twice"]:
        faults.append(f"{file}: called twice on the same measurements it gave two different sheets; a grader is pure.")
    if not seen.get("surer_is_more_certain"):
        faults.append(f"{file}: on the surer measurements its certainty was not higher ({seen.get('certainty')}).")
    if seen.get("order_does_not_matter") is False:
        faults.append(f"{file}: the same measurements in another order gave another certainty.")
    return faults


def own_grader_behaves(path: str | Path, measurements: Any) -> dict[str, Any]:
    """Whether each grader of the folder's own fills a sheet a parent can take, and grows surer with surer results.

    A folder's own grader is a file at its top, beside task.py, that is no
    part of an Episode folder and defines ``grade(measurements)``, returning a
    sheet with the parts ``OWN_SHEET``, the parts the root takes such a
    sheet with: which test it is, what it was filled from (an object, each
    measurement by name), the value (a number), its certainty from 0 to 1, in
    ``certainty_how`` one sentence saying how the certainty was reached, and
    what it assumes. ``measurements`` is
    ``{"less_sure": ..., "surer": ...}``, two made-up sets of measurements of
    the grader's kind, the second the surer. Tried by code, on each grader:
    the sheet has every part; its value is a number and its measured an
    object; its certainty is from 0 to 1; called twice on
    the same measurements it gives the same sheet; on the surer set its
    certainty is higher; and, when the measurements are a list, the same list
    in another order gives the same certainty. Passed when every grader does.
    """
    tried = {
        "how": "grade(measurements) of each grader of the folder's own, on the less sure set twice, on the surer set, "
        "and on the less sure set turned round when it is a list",
        "parts": list(OWN_SHEET),
    }
    given = measurements if isinstance(measurements, Mapping) else {}
    if not {"less_sure", "surer"} <= set(given):
        return _result(
            False,
            tried,
            {"measurements": "not given"},
            'No grader was tried: give, as "grader_measurements", {"less_sure": ..., "surer": ...}, two made-up sets '
            "of what the folder's commands print for its grader, the second the surer (for agreement between two "
            "rankings, say, more cases ranked and fewer disagreements).",
        )
    with contextlib.ExitStack() as stack:
        try:
            folder = stack.enter_context(loaded(path))
        except EpisodeFolderError as error:
            return _not_loaded(path, error.problems, tried)
        package = folder.parts["task"].__name__.rpartition(".")[0]
        seen: dict[str, Any] = {}
        for file in own_graders_in(folder.path):
            try:
                module = importlib.import_module(f"{package}.{file[: -len('.py')]}")
            except Exception as exc:  # the Episode's own code: report it to the designer
                seen[file] = {"raised": f"it could not be loaded: {type(exc).__name__}: {exc}"}
                continue
            seen[file] = _tried_grader(module, given["less_sure"], given["surer"])
    if not seen:
        return _result(False, tried, seen, "The folder holds no grader of its own: no file beside task.py defines grade().")
    faults = [fault for file, each in seen.items() for fault in _grader_faults(file, each)]
    if faults:
        faults.append(
            "A grader of the folder's own takes only what the commands printed, reads nothing else, and returns "
            f"a sheet with {', '.join(OWN_SHEET)}, its certainty higher the surer the result."
        )
        return _result(False, tried, seen, " ".join(faults))
    return _result(
        True,
        tried,
        seen,
        f"{', '.join(seen)} returned a whole sheet with a certainty from 0 to 1, the same sheet twice on the same "
        "measurements, and a higher certainty on the surer ones.",
    )
