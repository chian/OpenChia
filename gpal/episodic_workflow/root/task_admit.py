"""Admitting what the model answered: each choice of the root, and the reply to read_task's question.

Each check turns an answer that cannot be used as it stands into a ``Rejection`` that says where and why, so the go
does nothing and shows the model what it gave and why it was not taken. It decides what a go may carry out, and is
read and tuned on its own when a choice is refused, so it is a file of its own. Nothing here asks the model or
carries anything out.
"""

from __future__ import annotations

import math
import re
import sys
from typing import Any, Callable

from gpal.episodic_workflow.episode_support.model_asking import Rejection
from gpal.episodic_workflow.episode_support.report_reading import NEED_PARTS, admitted_needs, need_problems
from gpal.episodic_workflow.episode_support.settings_replay import EVEN, balance
from gpal.episodic_workflow.episode_support.statistical_tests import TESTS

from . import credit as root_credit
from .credit import CAN_SHOW, CONDITIONS, COVERS, LEAVES_OUT, PARTS_FOUND, SUBJECT
from .messages.internal_summary import PARTS_ADDED
from .messages.msg_to_child import BUILT_AROUND, NEEDS, SCORES_FOR
from .task_saved import SAVED
from .task_view import _GoContext, _has_run
from .task_words import (
    CALCULATED,
    CAN_SHOW_FORM,
    CONDITION_FORM,
    HIGHER,
    HOW_HARD,
    HOW_HARD_LEVELS,
    ITEM_FORM,
    ITEM_KINDS,
    LIMIT_FORM,
    LOWER,
    MEASURE_FORM,
    NAMED_WAYS,
    OBSERVED,
    ONE_MEASUREMENT,
    READ_PARTS,
    READ_TASK_FORM,
    REFINE_FOR,
    REFINE_FOR_FORM,
    SECONDS,
    SHOWS,
    SIMULATED,
    SUBJECT_FORM,
    TRUTH_FORM,
    USES,
)

FOLDER_NAME = re.compile(r"[A-Za-z][A-Za-z0-9_]*\Z")
MEASURE_TEXTS = ("name", "meaning", "quoted_from_task")
MEASURE_NUMBERS = ("without_work", "target", "change_that_matters", "weight")
LIMIT_PARTS = ("name", "what", "unit", "amount", "quoted_from_task")
TRUTH_PARTS = ("name", "what", "measure", "limit", "quoted_from_task")
ITEM_TEXTS = ("name", "what", "how", "mark")
ITEM_PARTS = ("name", "kind", "what", "how", "mark", "quoted_from_task", "seen_in", "spends")
# The parts of an item that say what it can show, cover and leave out, each kept as the model gave it.
SHOWN_PARTS = (CAN_SHOW, COVERS, LEAVES_OUT)
# Where a sussing go's outcome says which items were taken on their words from the statement with their "seen_in" left out.
SEEN_LEFT_OUT = "seen_in_left_out"
# Where a sussing go's or a naming go's outcome says which entries of the parts of an item, or of the subject and the
# conditions, are kept but not paid for, with why: the words code did not find and where it looked, or what else is wrong with the entry. It holds
# the parts a sussing go added to items sussed out before under PARTS_ADDED.
PARTS_NOT_FOUND = "parts_not_found"


def _spaced(text: str) -> str:
    """Text with every run of spaces and line breaks as one space: a model quoting a sentence rarely keeps its line breaks."""

    return " ".join(text.split())


# -- admitting a choice -------------------------------------------------------


def _text(value: dict[str, Any], name: str, where: str | None = None) -> str:
    text = value.get(name)
    if not isinstance(text, str) or not text.strip():
        raise Rejection("missing_part", where or name, f'"{name}" is non-empty text')
    return text.strip()


def _optional_text(value: dict[str, Any], name: str) -> str | None:
    return None if value.get(name) in (None, "") else _text(value, name)


def _number(value: dict[str, Any], name: str, where: str) -> int | float:
    """The named part as a finite number: an int of any size, or a float that is neither infinite nor NaN."""

    number = value.get(name)
    if isinstance(number, bool) or not isinstance(number, (int, float)) or (isinstance(number, float) and not math.isfinite(number)):
        raise Rejection("malformed_part", where, f'"{name}" is a finite number')
    return number


def _measure_number(value: dict[str, Any], name: str, where: str) -> float:
    """The named part as a float, the form the root's credit and its limits work in."""

    try:
        return float(_number(value, name, where))
    except OverflowError:
        raise Rejection("malformed_part", where, f'"{name}" is a number below {sys.float_info.max:.4g} in size') from None


def _above_zero(value: dict[str, Any], name: str, where: str) -> float:
    number = _measure_number(value, name, where)
    if number <= 0:
        raise Rejection("malformed_part", where, f'"{name}" is above 0')
    return number


def _found(quote: str, where: str, statement: str, says: str) -> str:
    """``quote`` when it stands in the task statement; refused, saying what to copy, when it does not."""

    if _spaced(quote) not in _spaced(statement):
        raise Rejection(
            "quote_not_in_task",
            where,
            f"these words are not in the task statement; copy the words that say {says}, exactly",
        )
    return quote


def _quoted(value: dict[str, Any], where: str, statement: str, says: str) -> str:
    """The quoted words of a part of the planner's choice, found in the task statement."""

    return _found(_text(value, "quoted_from_task", f"{where}.quoted_from_task"), f"{where}.quoted_from_task", statement, says)


def _subject(value: dict[str, Any]) -> list[Any]:
    """The subject, as given: runs of words of the statement that name the particular thing the result concerns; []
    when it gives none."""

    subject = _quotes(value.get(SUBJECT))
    if subject is None:
        raise Rejection("malformed_part", SUBJECT, f'"{SUBJECT}" is a list of runs of words copied from the task statement: {SUBJECT_FORM}')
    return subject


def _conditions(value: dict[str, Any]) -> list[dict[str, Any]]:
    """Each condition the statement puts on what counts, named once, with its words as given."""

    named = value.get(CONDITIONS)
    if named is None:
        return []
    if not isinstance(named, list):
        raise Rejection("malformed_part", CONDITIONS, f'"{CONDITIONS}" is a list, [] when the statement puts none: {CONDITION_FORM}')
    conditions = []
    for index, condition in enumerate(named):
        at = f"{CONDITIONS}[{index}]"
        if not isinstance(condition, dict):
            raise Rejection("malformed_part", at, f"a condition is {CONDITION_FORM}")
        conditions.append({"name": _text(condition, "name", f"{at}.name"), "quoted_from_task": condition.get("quoted_from_task")})
    _names_differ(conditions, CONDITIONS)
    return conditions


def _subject_and_conditions_found(
    subject: list[Any], conditions: list[dict[str, Any]], statement: str
) -> tuple[list[str], list[dict[str, str]]]:
    """The entries of the subject and the conditions whose words stand in the task statement, each as
    "<part>[<index>]"; and each other entry, with why."""

    sources = [("the task statement", statement, "")]
    found, not_found = [], []
    words = [(f"{SUBJECT}[{index}]", entry) for index, entry in enumerate(subject)]
    words += [(f"{CONDITIONS}[{index}]", condition["quoted_from_task"]) for index, condition in enumerate(conditions)]
    for part, quote in words:
        why = _found_in(quote, sources)
        if why is None:
            found.append(part)
        else:
            not_found.append({"part": part, "why": why})
    return found, not_found


def _measure(value: Any, where: str, statement: str) -> dict[str, Any]:
    """One measure in its form, with its quote found in the task statement."""

    if not isinstance(value, dict):
        raise Rejection("malformed_part", where, f"a measure is an object: {MEASURE_FORM}")
    measure: dict[str, Any] = {name: _text(value, name, f"{where}.{name}") for name in ("name", "meaning")}
    measure.update({name: _measure_number(value, name, f"{where}.{name}") for name in MEASURE_NUMBERS})
    measure["better"] = value.get("better")
    if measure["better"] not in (HIGHER, LOWER):
        raise Rejection("malformed_part", f"{where}.better", f'"better" is "{HIGHER}" or "{LOWER}"')
    if not (measure["target"] > measure["without_work"] if measure["better"] == HIGHER else measure["target"] < measure["without_work"]):
        raise Rejection(
            "malformed_part", f"{where}.target", f'with "better": "{measure["better"]}" the target is {measure["better"]} than without_work'
        )
    for name in ("change_that_matters", "weight"):
        if measure[name] <= 0:
            raise Rejection("malformed_part", f"{where}.{name}", f'"{name}" is above 0')
    measure["quoted_from_task"] = _quoted(value, where, statement, "the work is judged on this quantity")
    return {name: measure[name] for name in ("name", "meaning", "better", *MEASURE_NUMBERS, "quoted_from_task")}


def _limit(value: Any, where: str, statement: str) -> dict[str, Any]:
    """One limit in its form, with its quote found in the task statement."""

    if not isinstance(value, dict):
        raise Rejection("malformed_part", where, f"a limit is an object: {LIMIT_FORM}")
    limit: dict[str, Any] = {name: _text(value, name, f"{where}.{name}") for name in ("name", "what")}
    limit["unit"] = value.get("unit")
    if limit["unit"] not in (USES, SECONDS):
        raise Rejection("malformed_part", f"{where}.unit", f'"unit" is "{USES}" or "{SECONDS}"')
    limit["amount"] = None if value.get("amount") is None else _above_zero(value, "amount", f"{where}.amount")
    limit["quoted_from_task"] = _quoted(value, where, statement, "this is limited")
    return {name: limit[name] for name in LIMIT_PARTS}


def _told_about(value: dict[str, Any], where: str, measures: list[str]) -> str | list[str]:
    """A truth's "measure" as given, one name or a non-empty list of names, once each code has checked that every name
    is one of the measures named with it and that none is given twice."""

    named = value.get("measure")
    if not isinstance(named, str) and not (isinstance(named, list) and named and all(isinstance(name, str) for name in named)):
        raise Rejection(
            "malformed_part", f"{where}.measure", f'"measure" is the name of one of the measures named with it, or a list of their names: {measures}'
        )
    names = root_credit.told_about({"measure": named})
    unknown = [name for name in names if name not in measures]
    if unknown:
        raise Rejection("unknown_measure", f"{where}.measure", f"{unknown} are not measures named with it; the measures: {measures}")
    twice = sorted({name for name in names if names.count(name) > 1})
    if twice:
        raise Rejection("named_twice", f"{where}.measure", f"{twice} are given more than once; name each measure it tells about once")
    return named


def _truth(value: Any, where: str, statement: str, measures: list[str], limits: list[dict[str, Any]]) -> dict[str, Any]:
    """One truth in its form, naming the measures it tells about and a limit of uses named with it, with its quote found
    in the task statement."""

    if not isinstance(value, dict):
        raise Rejection("malformed_part", where, f"a truth is an object: {TRUTH_FORM}")
    truth: dict[str, Any] = {name: _text(value, name, f"{where}.{name}") for name in ("name", "what")}
    truth["measure"] = _told_about(value, where, measures)
    uses = [limit["name"] for limit in limits if limit["unit"] == USES]
    truth["limit"] = value.get("limit")
    if truth["limit"] is not None and truth["limit"] not in uses:
        raise Rejection(
            "unknown_limit", f"{where}.limit", f'"limit" is null or the name of a limit in "{USES}" named with it: {uses}'
        )
    truth["quoted_from_task"] = _quoted(value, where, statement, "the task returns this")
    return {name: truth[name] for name in TRUTH_PARTS}


def _listed(value: dict[str, Any], name: str) -> list[Any]:
    """A list part of the planner's choice: [] when it is left out."""

    listed = value.get(name)
    if listed is None:
        return []
    if not isinstance(listed, list):
        raise Rejection("malformed_part", name, f'"{name}" is a list')
    return listed


def _names_differ(entries: list[dict[str, Any]], part: str) -> None:
    names = [entry["name"] for entry in entries]
    if len(set(names)) != len(names):
        raise Rejection("malformed_part", part, f"within {part} every name differs; these are given: {names}")


def _how_hard(value: dict[str, Any]) -> str:
    """How hard the root judges the task to be: one of HOW_HARD_LEVELS."""

    how_hard = value.get(HOW_HARD)
    if how_hard not in HOW_HARD_LEVELS:
        levels = ", ".join(f'"{level}"' for level in HOW_HARD_LEVELS)
        raise Rejection("missing_part" if how_hard is None else "malformed_part", HOW_HARD, f'"{HOW_HARD}" is one of {levels}: how hard you judge this task to be')
    return how_hard


def _admit_name_measures(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    summary = context.summary
    if summary["measures"]:
        return {
            "measures": list(summary["measures"]),
            SUBJECT: list(summary[SUBJECT]),
            CONDITIONS: list(summary[CONDITIONS]),
            **({PARTS_FOUND: list(summary[PARTS_FOUND])} if summary[PARTS_FOUND] else {}),
            "limits": [{part: limit[part] for part in LIMIT_PARTS} for limit in summary.get("limits", [])],
            "truths": [{part: truth[part] for part in TRUTH_PARTS} for truth in summary.get("truths", [])],
            HOW_HARD: summary.get(HOW_HARD),
            "already_fixed": True,
        }
    statement = summary["task"]
    named = value.get("measures")
    if not isinstance(named, list) or not named:
        raise Rejection("missing_part", "measures", "measures is a list of at least one measure")
    measures = [_measure(entry, f"measures[{index}]", statement) for index, entry in enumerate(named)]
    _names_differ(measures, "measures")
    subject = _subject(value)
    conditions = _conditions(value)
    found, not_found = _subject_and_conditions_found(subject, conditions, statement)
    how_hard = _how_hard(value)
    limits = [_limit(entry, f"limits[{index}]", statement) for index, entry in enumerate(_listed(value, "limits"))]
    _names_differ(limits, "limits")
    timed = [limit["name"] for limit in limits if limit["unit"] == SECONDS]
    if len(timed) > 1:
        raise Rejection("malformed_part", "limits", f'at most one limit is in "{SECONDS}", the time the task allows; these are: {timed}')
    names = [measure["name"] for measure in measures]
    truths = [_truth(entry, f"truths[{index}]", statement, names, limits) for index, entry in enumerate(_listed(value, "truths"))]
    _names_differ(truths, "truths")
    return {
        "measures": measures,
        SUBJECT: subject,
        CONDITIONS: conditions,
        "limits": limits,
        "truths": truths,
        HOW_HARD: how_hard,
        **({PARTS_FOUND: found} if found else {}),
        **({PARTS_NOT_FOUND: not_found} if not_found else {}),
    }


def _admit_nothing(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    return {}


def _admit_design(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    name = _text(value, "name")
    if not FOLDER_NAME.match(name):
        raise Rejection("malformed_part", "name", "a folder name is a letter followed by letters, digits and _")
    taken = context.children.names()
    if name in taken:
        raise Rejection("name_in_use", "name", f"{name!r} is taken; a new or revised Episode gets a name of its own. Taken: {taken}")
    chosen = {"name": name, **{piece: _text(value, piece) for piece in ("settle", "known")}}
    revise = _optional_text(value, "revise")
    if revise is not None:
        if revise not in context.built:
            raise Rejection("unknown_episode", "revise", f"the Episodes you have built: {sorted(context.built)}")
        chosen["revise"] = revise
    went_wrong = _optional_text(value, "went_wrong")
    if went_wrong is not None:
        chosen["went_wrong"] = went_wrong
    if value.get(SCORES_FOR) is not None:
        chosen[SCORES_FOR] = _scores_for(value[SCORES_FOR], context)
    if value.get(BUILT_AROUND) is not None:
        chosen[BUILT_AROUND] = _built_around(value[BUILT_AROUND], context)
    chosen[NEEDS] = _needs(value.get(NEEDS), chosen.get(SCORES_FOR), context)
    return chosen


def _needs(needs: Any, scores_for: list[str] | None, context: _GoContext) -> list[dict[str, Any]]:
    """The needs of a design choice as the library admits them: a need's "measure" names one of the measures the new
    Episode's report is to hold task scores for."""

    measures = [measure["name"] for measure in context.summary["measures"]] if scores_for is None else scores_for
    problems = need_problems(needs, measures)
    if problems:
        raise Rejection("malformed_part", NEEDS, "; ".join(problems))
    return admitted_needs(needs)


def _built_around(named: Any, context: _GoContext) -> list[str]:
    """The items of the situation a design choice names for the new Episode to be built around, each once, in the order named.

    An item that uses up something limited stays with the root, which does the spending itself: it is refused.
    """

    noted = {item["name"]: item for item in context.summary.get("situation", ())}
    if not isinstance(named, list) or any(not isinstance(name, str) or name not in noted for name in named):
        raise Rejection("unknown_item", BUILT_AROUND, f'"{BUILT_AROUND}" is a list of names of items in your situation: {sorted(noted)}')
    spending = [name for name in named if noted[name]["spends"] is not None]
    if spending:
        raise Rejection(
            "spends_a_limit",
            BUILT_AROUND,
            f"{spending} use up something limited with every use, and a step that uses up something limited is yours to "
            "take, never a child's; build the Episode around the items that spend nothing, and have it report the exact "
            "step that would use the others",
        )
    return list(dict.fromkeys(named))


def _scores_for(named: Any, context: _GoContext) -> list[str]:
    """The measures a design choice names for the new Episode's report to hold task scores for, in the order the
    measures were named."""

    measures = [measure["name"] for measure in context.summary["measures"]]
    if not isinstance(named, list) or any(name not in measures for name in named):
        raise Rejection("unknown_measure", SCORES_FOR, f'"{SCORES_FOR}" is a list of names of the measures you named: {measures}')
    return [name for name in measures if name in named]


def _message(entry: Any, where: str, context: _GoContext) -> tuple[str, dict[str, Any]]:
    """One entry of a run choice: the built Episode it names and the message the model wrote for it, in its form.

    Whether the Episode accepts that message is checked by the system when the
    commission is carried out; here only its form is, so msg_to_child can
    shape it.
    """

    if not isinstance(entry, dict):
        raise Rejection("malformed_part", where, 'each run is {"episode", "settle", "for", "given"}, and "asked" when it asks fewer than every need')
    name = entry.get("episode")
    if name not in context.built:
        raise Rejection("unknown_episode", f"{where}.episode", f"the Episodes you have built: {sorted(context.built)}")
    asked, given = entry.get("asked"), entry.get("given", {})
    if asked is not None and (not isinstance(asked, list) or any(not isinstance(piece, str) for piece in asked)):
        raise Rejection("malformed_part", f"{where}.asked", '"asked" is left out, asking for every need, or a list of the names of pieces it offers')
    if not isinstance(given, dict):
        raise Rejection("malformed_part", f"{where}.given", '"given" is an object: {"<a piece it accepts>": <its value>}')
    message = {"settle": _text(entry, "settle", f"{where}.settle"), "for": _text(entry, "for", f"{where}.for"), "given": given}
    return name, message if asked is None else {**message, "asked": asked}


def _item_problem(value: Any, context: _GoContext, taken: set[str]) -> str | None:
    """Why one item of a note cannot be taken, in one sentence that ends with what would count; None when it can."""

    if not isinstance(value, dict):
        return f"an item is an object: {ITEM_FORM}"
    for part in ITEM_TEXTS:
        if not isinstance(value.get(part), str) or not value[part].strip():
            return f'"{part}" is non-empty text; give it as {ITEM_FORM}'
    if value["name"].strip() in taken:
        return f'"{value["name"].strip()}" is already in your situation, and an item is fixed once sussed out; a different thing is sussed out under a name of its own'
    if value.get("kind") not in ITEM_KINDS:
        return f'"kind" is one of {", ".join(ITEM_KINDS)}'
    if value["mark"].strip() not in value["how"]:
        return '"mark" is words that every use of it holds in the command\'s text, so they stand in "how"; give a mark that "how" holds'
    quoted, seen = value.get("quoted_from_task"), value.get("seen_in")
    if quoted is None and seen is None:
        return 'name where it comes from: "quoted_from_task", the words of the task statement, or "seen_in", the words a command you carried out printed'
    if quoted is not None and (not isinstance(quoted, str) or _spaced(quoted) not in _spaced(context.summary["task"])):
        return '"quoted_from_task" is not in the task statement as written; copy the words that say the task provides it, exactly'
    if seen is not None:
        problem = _seen_problem(seen, context)
        if problem is not None:
            return problem
    uses = [limit["name"] for limit in context.summary.get("limits", []) if limit["unit"] == USES]
    if value.get("spends") is not None and value["spends"] not in uses:
        return f'"spends" is null or the name of a limit in "{USES}" you named, each use taking one of it: {uses}'
    return None


def _seen_problem(seen: Any, context: _GoContext) -> str | None:
    """Why a "seen_in" does not show the item was printed, in one sentence that ends with what would count."""

    carried = {step["go"]: step for step in context.summary["carried_out"]}
    if not isinstance(seen, dict) or set(seen) != {"go", "text"} or not isinstance(seen["text"], str) or not seen["text"].strip():
        return '"seen_in" is {"go": <the go of a command you carried out>, "text": "<words it printed, copied exactly>"}'
    step = carried.get(seen["go"]) if isinstance(seen["go"], int) and not isinstance(seen["go"], bool) else None
    if step is None:
        return f'"seen_in.go" is the go of a command you carried out: {sorted(carried)}'
    text = _spaced(seen["text"])
    if text not in _spaced(step["output"]):
        return f'the command of go {seen["go"]} did not print these words; copy words it printed, exactly'
    if text in _spaced(step["command"]):
        return (
            f'these words stand in the command of go {seen["go"]} itself, so it printed what it was given; copy words '
            "it printed that its own text does not hold, such as a whole line of what it listed"
        )
    return None


def _seen_with_its_go(seen: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    """A "seen_in" that holds, with what code already knows of its go: the command carried out there, and the file
    its whole output is kept in with its size in characters, so the item can be gone back to wherever it is handed.

    A go recorded before outputs were kept has no file, and gives only its command.
    """

    step = next(step for step in context.summary["carried_out"] if step["go"] == seen["go"])
    kept = step.get(SAVED)
    place = {"file": kept["path"], "chars": kept["chars"]} if isinstance(kept, dict) else {}
    return {"go": seen["go"], "text": seen["text"], "command": step["command"], **place}


def _sources(context: _GoContext, goes: list[int]) -> list[tuple[str, str, str]]:
    """Where the words of an item's parts are looked for: the task statement, and what the command of each go in
    ``goes`` printed, each as (how it is named, its text, the command's own text, which words that printed are not)."""

    carried = {step["go"]: step for step in context.summary["carried_out"]}
    printed = [
        (f'the output of the command of go {go}, which its "seen_in" names', carried[go]["output"], carried[go]["command"])
        for go in dict.fromkeys(goes)
        if go in carried
    ]
    return [("the task statement", context.summary["task"], ""), *printed]


def _found_in(words: Any, sources: list[tuple[str, str, str]]) -> str | None:
    """Why ``words`` were not found in one of ``sources``, saying where code looked; None when they were."""

    if not isinstance(words, str) or not words.strip():
        return "it gives no words to look for"
    spaced = _spaced(words)
    if any(spaced in _spaced(text) and (not command or spaced not in _spaced(command)) for _, text, command in sources):
        return None
    named = " and in ".join(name for name, _, _ in sources)
    return f"code looked for these words in {named}, and did not find them there"


def _can_show_problem(entry: Any, measures: list[str], sources: list[tuple[str, str, str]]) -> str | None:
    """Why one entry of an item's "can_show" is not paid for; None when it is."""

    if not isinstance(entry, dict):
        return f"an entry is {CAN_SHOW_FORM}"
    if entry.get("measure") not in measures:
        return f'"measure" is the name of one of your measures: {measures}' if measures else "no measure is named yet; name your measures first"
    if entry.get("shows") not in SHOWS:
        return f'"shows" is one of {", ".join(SHOWS)}'
    return _found_in(entry.get("quoted"), sources)


def _quotes(value: Any) -> list[Any] | None:
    """A part given as one run of words or a list of them, as a list; None when it is neither."""

    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    return value if isinstance(value, list) else None


def _shown_parts(
    item: dict[str, Any], context: _GoContext, goes: list[int], held: dict[str, Any]
) -> tuple[dict[str, list[Any]], list[str], list[dict[str, str]]]:
    """The parts of an item that say what it can show, cover and leave out, each as given but for an entry the item
    already holds (``held``); the entries whose words stand in the statement or in what the command of one of
    ``goes`` printed, each as "<part>[<index>]", its place on the item; and each part not kept for not being a list,
    and each entry whose words were not found, with why. Nothing here refuses the item."""

    name = item["name"].strip()
    sources = _sources(context, goes)
    measures = [measure["name"] for measure in context.summary["measures"]]
    kept: dict[str, list[Any]] = {}
    found: list[str] = []
    not_found: list[dict[str, str]] = []
    for part in SHOWN_PARTS:
        entries = ([] if item.get(part) is None else item[part]) if part == CAN_SHOW else _quotes(item.get(part))
        if not isinstance(entries, list):
            form = f"each entry {CAN_SHOW_FORM}" if part == CAN_SHOW else 'each a run of words copied exactly from the statement or from what the "seen_in" command printed'
            not_found.append({"name": name, "part": part, "why": f'"{part}" is a list, {form}'})
            continue
        holds = list(held.get(part) or ())
        new = [entry for at, entry in enumerate(entries) if entry not in holds and entry not in entries[:at]]
        if not new:
            continue
        kept[part] = new
        for index, entry in enumerate(new, start=len(holds)):
            why = _can_show_problem(entry, measures, sources) if part == CAN_SHOW else _found_in(entry, sources)
            if why is None:
                found.append(f"{part}[{index}]")
            else:
                not_found.append({"name": name, "part": f"{part}[{index}]", "why": why})
    return kept, found, not_found


def _seen_go(item: Any, context: _GoContext) -> list[int]:
    """The go of an item's "seen_in", when it holds; [] when it names none or one that does not hold."""

    seen = item.get("seen_in") if isinstance(item, dict) else None
    return [seen["go"]] if seen is not None and _seen_problem(seen, context) is None else []


def _admit_note(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    """The items of a note that can be taken, and each that cannot with why; refused when none can.

    Each new item's parts that say what it can show, cover and leave out are kept as given, and PARTS_FOUND names
    the entries whose words code found; the others are listed under PARTS_NOT_FOUND with why. An item already
    sussed out in an earlier go is fixed: naming it again adds only such parts it does not hold yet, under
    PARTS_ADDED.
    """

    items = value.get("items")
    if not isinstance(items, list) or not items:
        raise Rejection("missing_part", "items", f'"items" is a list of at least one item: {ITEM_FORM}')
    held = {item["name"]: dict(item) for item in context.summary.get("situation", ())}
    taken = set(held)
    noted, not_noted, seen_left_out, parts_not_found, parts_added = [], [], [], [], []
    for index, item in enumerate(items):
        name = item.get("name").strip() if isinstance(item, dict) and isinstance(item.get("name"), str) else f"items[{index}]"
        if name in held:
            existing = held[name]
            goes = [*([existing["seen_in"]["go"]] if isinstance(existing.get("seen_in"), dict) else []), *_seen_go(item, context)]
            parts, found, missed = _shown_parts(item, context, goes, existing)
            if not parts:
                whys = "; ".join(f'{each["part"]}: {each["why"]}' for each in missed)
                not_noted.append(
                    {
                        "name": name,
                        "why": f'"{name}" is already in your situation, and an item is fixed once sussed out; naming it '
                        f"again adds only the parts it does not hold yet ({', '.join(SHOWN_PARTS)}), and it gives none"
                        + (f": {whys}" if whys else ""),
                    }
                )
                continue
            parts_added.append({"name": name, **parts, **({PARTS_FOUND: found} if found else {})})
            parts_not_found += missed
            for part, entries in parts.items():
                existing[part] = [*(existing.get(part) or ()), *entries]
            existing[PARTS_FOUND] = [*(existing.get(PARTS_FOUND) or ()), *found]
            continue
        # An item whose words from the statement are found is taken on those; a "seen_in" beside them that does not
        # hold is left out of it, with why, rather than refusing the item for a second pointer.
        quoted = item.get("quoted_from_task") if isinstance(item, dict) else None
        seen = item.get("seen_in") if isinstance(item, dict) else None
        wrong = None
        if isinstance(quoted, str) and quoted.strip() and _spaced(quoted) in _spaced(context.summary["task"]) and seen is not None:
            wrong = _seen_problem(seen, context)
            if wrong is not None:
                item = {**item, "seen_in": None}
        problem = _item_problem(item, context, taken)
        if problem is not None:
            not_noted.append({"name": name, "why": problem})
            continue
        taken.add(item["name"].strip())
        kept = {part: item[part].strip() if part in ITEM_TEXTS else item.get(part) for part in ITEM_PARTS}
        if kept["seen_in"] is not None:
            kept["seen_in"] = _seen_with_its_go(kept["seen_in"], context)
        parts, found, missed = _shown_parts(item, context, [kept["seen_in"]["go"]] if kept["seen_in"] else [], {})
        kept |= {**parts, **({PARTS_FOUND: found} if found else {})}
        parts_not_found += missed
        noted.append(kept)
        if wrong is not None:
            seen_left_out.append({"name": name, "why": f'its "seen_in" was left out, and it was taken on its words from the task statement: {wrong}'})
    if not noted and not parts_added:
        raise Rejection("not_noted", "items", "no item could be taken: " + "; ".join(f'{each["name"]}: {each["why"]}' for each in not_noted))
    return {
        "noted": noted,
        "not_noted": not_noted,
        **({PARTS_ADDED: parts_added} if parts_added else {}),
        **({PARTS_NOT_FOUND: parts_not_found} if parts_not_found else {}),
        **({SEEN_LEFT_OUT: seen_left_out} if seen_left_out else {}),
    }


def _admit_run(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    runs = value.get("runs")
    if not isinstance(runs, list) or not runs:
        raise Rejection("missing_part", "runs", '"runs" is a list of at least one {"episode", "settle", "for", "given"}')
    commission = []
    for index, entry in enumerate(runs):
        name, message = _message(entry, f"runs[{index}]", context)
        if any(earlier["child"] == name for earlier in commission):
            raise Rejection(
                "named_twice",
                f"runs[{index}].episode",
                f"{name} is named twice; each run in one go is a run of its own Episode, and its rows are counted as "
                "that Episode's next run, so a second run of the same Episode is made in a later go",
            )
        commission.append({"child": name, "request": message})
    return {"commission": commission}


def _admit_refine(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    """The built Episode to refine, the weights the root gives (refused in the words of ``settings_replay.balance``
    when they cannot be weighed), and, for an Episode that has never run, the message its test run is sent, made
    from "run" as a run choice's is; refused, saying so, when it has never run and "run" is left out."""

    name = value.get("episode")
    if name not in context.built:
        raise Rejection("unknown_episode", "episode", f"the Episodes you have built: {sorted(context.built)}")
    weights = value.get(REFINE_FOR)
    if not isinstance(weights, dict):
        raise Rejection("missing_part" if weights is None else "malformed_part", REFINE_FOR, f'"{REFINE_FOR}" is {REFINE_FOR_FORM}')
    try:
        balance(weights)
    except ValueError as error:
        raise Rejection("malformed_part", REFINE_FOR, f"{error}; {REFINE_FOR} is {REFINE_FOR_FORM}") from None
    chosen: dict[str, Any] = {"episode": name, REFINE_FOR: dict(weights)}
    if context.children.last_run(name) is None:
        if value.get("run") is None:
            raise Rejection(
                "never_run",
                "run",
                f"{name} has never run, so there is no message of its last run for its test run to be sent; give "
                '"run", what one entry of a run choice holds ({"settle", "for", "given"}, and "asked" when it asks '
                "fewer than every need)",
            )
        chosen["run"] = _message({**value["run"], "episode": name} if isinstance(value["run"], dict) else value["run"], "run", context)[1]
    return chosen


def _admit_carry_out(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    """The one command, the truth it asks (None for none) and what it spends of a limit of uses (None for nothing).

    A step that asks a truth with a limit and names no "spends" spends 1 of that limit.
    """

    truths = {truth["name"]: truth for truth in context.summary.get("truths", [])}
    truth = value.get("truth")
    if truth is not None and truth not in truths:
        raise Rejection("unknown_truth", "truth", f'"truth" is left out or the name of a truth you named: {sorted(truths)}')
    spends = value.get("spends")
    if spends is not None:
        uses = [limit["name"] for limit in context.summary.get("limits", []) if limit["unit"] == USES]
        if not isinstance(spends, dict) or spends.get("limit") not in uses:
            raise Rejection(
                "malformed_part", "spends", f'"spends" is left out or {{"limit": <a limit in "{USES}" you named: {uses}>, "amount": <above 0>}}'
            )
        spends = {"limit": spends["limit"], "amount": _above_zero(spends, "amount", "spends.amount")}
    elif truth is not None and truths[truth]["limit"] is not None:
        spends = {"limit": truths[truth]["limit"], "amount": 1}
    return {"command": _text(value, "command"), "truth": truth, "spends": spends}


def _measurement(value: Any) -> bool:
    """A finite number, of the kinds _number takes."""

    return not isinstance(value, bool) and isinstance(value, (int, float)) and not (isinstance(value, float) and not math.isfinite(value))


def _entry(entry: Any, where: str, measures: list[str]) -> dict[str, Any]:
    """One entry of an enter choice: its measure, its test, and each of that test's measurements, a finite number or a
    non-empty list of them. Whether the test's grader can take them is the grader's to say."""

    if not isinstance(entry, dict):
        raise Rejection("malformed_part", where, 'each entry is {"measure": <measure name>, "test": <a test>, <its measurements>}')
    if entry.get("measure") not in measures:
        raise Rejection("unknown_measure", f"{where}.measure", f"the measures you named: {measures}")
    test = entry.get("test") or ONE_MEASUREMENT
    if test not in TESTS:
        raise Rejection("unknown_test", f"{where}.test", f'"test" is left out or one of: {", ".join(TESTS)}')
    admitted = {"measure": entry["measure"], "test": test}
    for name in TESTS[test].measures:
        measured = entry.get(name)
        if not (_measurement(measured) or (isinstance(measured, list) and measured and all(map(_measurement, measured)))):
            raise Rejection("malformed_part", f"{where}.{name}", f'the test "{test}" takes "{name}", a finite number or a list of them')
        admitted[name] = measured
    return admitted


def _asked_by(summary: dict[str, Any], go: int) -> list[str]:
    """The truths asked by a carried-out step whose exit code was 0, at or before ``go``, in the order first asked."""

    asked = [step["truth"] for step in summary["carried_out"] if step["go"] <= go and step.get("truth") is not None and step["exit_code"] == 0]
    return list(dict.fromkeys(asked))


def _way_and_truth(value: dict[str, Any], step: dict[str, Any], summary: dict[str, Any]) -> tuple[str, str | None]:
    """The way of an enter from ``step`` and the truth its rows hold.

    Observed, with the truth's name, when the step asked a truth, or when the enter names a truth whose returned
    results the step's command read: one named at the start that a step with exit code 0 asked at or before it. Any
    other enter is calculated or simulated, as it says, and holds no truth. Refused, with what would be taken, when it
    names a truth not named at the start or not asked by then, or says observed and names no truth for a step that
    asked none.
    """

    go, named = step["go"], value.get("truth")
    if named is not None and named != step.get("truth"):
        truths = [truth["name"] for truth in summary.get("truths", [])]
        if named not in truths:
            raise Rejection("unknown_truth", "truth", f'"truth" is left out or the name of a truth you named: {truths}')
        if named not in _asked_by(summary, go):
            raise Rejection(
                "truth_not_asked",
                "truth",
                f'no step that asked the truth "{named}" and exited 0 was carried out at or before go {go}, so the '
                f"command of go {go} read nothing it returned; the truths asked by then: {_asked_by(summary, go)}",
            )
        return OBSERVED, named
    if step.get("truth") is not None:
        return OBSERVED, step["truth"]
    way = value.get("way") or CALCULATED
    if way == OBSERVED:
        raise Rejection(
            "not_observed",
            "way",
            f'"{OBSERVED}" is the way of what one of the task\'s truths returned; the command of go {go} asked none, and '
            f'the enter names none. If that command read what a truth returned, name it in "truth" (asked by go {go}: '
            f'{_asked_by(summary, go)}); a number worked out from anything else is "{CALCULATED}" or "{SIMULATED}"',
        )
    if way not in NAMED_WAYS:
        raise Rejection("malformed_part", "way", f'"way" is left out, "{CALCULATED}" or "{SIMULATED}"')
    return way, None


def _admit_enter(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    carried = {step["go"]: step for step in context.summary["carried_out"]}
    from_go = value.get("from_go")
    if isinstance(from_go, bool) or not isinstance(from_go, int) or from_go not in carried:
        raise Rejection("not_carried_out", "from_go", f'"from_go" is the go number of a command you carried out: {list(carried)}')
    way, truth = _way_and_truth(value, carried[from_go], context.summary)
    entries = value.get("entries")
    if not isinstance(entries, list) or not entries:
        raise Rejection("missing_part", "entries", '"entries" is a list of at least one {"measure", "test", <its measurements>}')
    measures = [measure["name"] for measure in context.summary["measures"]]
    return {
        "from_go": from_go,
        "way": way,
        "truth": truth,
        "entries": [_entry(entry, f"entries[{index}]", measures) for index, entry in enumerate(entries)],
    }


ADMIT: dict[str, Callable[[dict[str, Any], _GoContext], dict[str, Any]]] = {
    "name_measures": _admit_name_measures,
    "note": _admit_note,
    "read_task": _admit_nothing,
    "design": _admit_design,
    "run": _admit_run,
    "refine": _admit_refine,
    "carry_out": _admit_carry_out,
    "enter": _admit_enter,
    "end": _admit_nothing,
}

# -- the form of a choice -----------------------------------------------------

# The form of each kind of piece, as the JSON schema gives it, stating what the admitter requires of its shape.
_TEXT = {"type": "string", "minLength": 1}  # as _text reads it: text that is not empty
_ANY_TEXT = {"type": "string"}
_TEXT_OR_NULL = {"type": ["string", "null"]}
# The name of something the run holds (an Episode built, a measure, a truth, a limit, an item): none is empty.
_NAME = _TEXT
_NAME_OR_NULL = {"type": ["string", "null"], "minLength": 1}
_NAMES = {"type": "array", "items": _NAME}
_TEXTS = {"type": "array", "items": _ANY_TEXT}
_NUMBER = {"type": "number"}


def _object_schema(pieces: dict[str, Any], optional: tuple[str, ...] = ()) -> dict[str, Any]:
    """The form of an object that holds ``pieces``, each with its form, every one required but those in ``optional``."""

    required = [name for name in pieces if name not in optional]
    return {"type": "object", "properties": dict(pieces), **({"required": required} if required else {})}


def _list_schema(entry: dict[str, Any], fewest: int = 0) -> dict[str, Any]:
    """The form of a list of entries in the form ``entry``, at least ``fewest`` of them."""

    return {"type": "array", **({"minItems": fewest} if fewest else {}), "items": entry}


_MEASURE_SCHEMA = _object_schema(
    {
        "name": _TEXT,
        "meaning": _TEXT,
        "better": {"type": "string", "enum": [HIGHER, LOWER]},
        **{name: _NUMBER for name in MEASURE_NUMBERS},
        "quoted_from_task": _TEXT,
    }
)
_CONDITION_SCHEMA = _object_schema({"name": _TEXT, "quoted_from_task": _ANY_TEXT}, optional=("quoted_from_task",))
_LIMIT_SCHEMA = _object_schema(
    {
        "name": _TEXT,
        "what": _TEXT,
        "unit": {"type": "string", "enum": [USES, SECONDS]},
        "amount": {"type": ["number", "null"]},
        "quoted_from_task": _TEXT,
    },
    optional=("amount",),
)
_TRUTH_SCHEMA = _object_schema(
    {
        "name": _TEXT,
        "what": _TEXT,
        # One measure's name, or a list of at least one.
        "measure": {"type": ["string", "array"], "minLength": 1, "minItems": 1, "items": _NAME},
        "limit": _NAME_OR_NULL,
        "quoted_from_task": _TEXT,
    },
    optional=("limit",),
)
_ITEM_SCHEMA = _object_schema(
    {
        "name": _TEXT,
        "kind": {"type": "string", "enum": list(ITEM_KINDS)},
        "what": _TEXT,
        "how": _TEXT,
        "mark": _TEXT,
        "quoted_from_task": _TEXT_OR_NULL,
        "seen_in": {"type": ["object", "null"], "properties": {"go": {"type": "integer"}, "text": _TEXT}, "required": ["go", "text"]},
        "spends": _NAME_OR_NULL,
        CAN_SHOW: _list_schema(
            _object_schema(
                {"measure": _ANY_TEXT, "shows": {"type": "string", "enum": list(SHOWS)}, "quoted": _ANY_TEXT},
                optional=("measure", "shows", "quoted"),
            )
        ),
        COVERS: _TEXTS,
        LEAVES_OUT: _TEXTS,
    },
    optional=("quoted_from_task", "seen_in", "spends", *SHOWN_PARTS),
)
_NEED_SCHEMA = _object_schema({**{part: _TEXT for part in NEED_PARTS}, "measure": _NAME_OR_NULL}, optional=("measure",))
# What one entry of a run choice holds beside the Episode it names, which a refine's "run" holds too.
_RUN_PIECES = {"settle": _TEXT, "for": _TEXT, "asked": _TEXTS, "given": {"type": "object"}}
_RUN_OPTIONAL = ("asked", "given")
# A measurement of a test: a number, or a list of at least one. Which of them an entry needs turns on its test,
# which the keywords the form is written in cannot say inside a list, so each is named and none required.
_MEASUREMENTS = {
    name: {"type": ["number", "array"], "minItems": 1, "items": _NUMBER}
    for name in dict.fromkeys(name for test in TESTS.values() for name in test.measures)
}
_ENTRY_SCHEMA = _object_schema(
    {"measure": _NAME, "test": {"type": "string", "enum": list(TESTS)}, **_MEASUREMENTS}, optional=("test", *_MEASUREMENTS)
)

# What each choice holds beyond "choice" and "why", in the order the words show it: each piece with its form, and
# the pieces its admitter does without.
CHOICE_PIECES: dict[str, tuple[dict[str, Any], tuple[str, ...]]] = {
    "name_measures": (
        {
            "measures": _list_schema(_MEASURE_SCHEMA, fewest=1),
            SUBJECT: _TEXTS,
            CONDITIONS: _list_schema(_CONDITION_SCHEMA),
            "limits": _list_schema(_LIMIT_SCHEMA),
            "truths": _list_schema(_TRUTH_SCHEMA),
            HOW_HARD: {"type": "string", "enum": list(HOW_HARD_LEVELS)},
        },
        (SUBJECT, CONDITIONS, "limits", "truths"),
    ),
    "note": ({"items": _list_schema(_ITEM_SCHEMA, fewest=1)}, ()),
    "read_task": ({}, ()),
    "design": (
        {
            "name": _TEXT,
            "settle": _TEXT,
            NEEDS: _list_schema(_NEED_SCHEMA, fewest=1),
            "known": _TEXT,
            "revise": _ANY_TEXT,
            "went_wrong": _ANY_TEXT,
            SCORES_FOR: _NAMES,
            BUILT_AROUND: _NAMES,
        },
        ("revise", "went_wrong", SCORES_FOR, BUILT_AROUND),
    ),
    "run": ({"runs": _list_schema(_object_schema({"episode": _NAME, **_RUN_PIECES}, optional=_RUN_OPTIONAL), fewest=1)}, ()),
    "refine": (
        {
            "episode": _NAME,
            REFINE_FOR: _object_schema({name: _NUMBER for name in EVEN}, optional=tuple(EVEN)),
            "run": _object_schema(_RUN_PIECES, optional=_RUN_OPTIONAL),
        },
        ("run",),
    ),
    "carry_out": (
        {"command": _TEXT, "truth": _NAME, "spends": _object_schema({"limit": _NAME, "amount": _NUMBER})},
        ("truth", "spends"),
    ),
    "enter": (
        {
            "from_go": {"type": "integer"},
            "way": {"type": "string", "enum": list(NAMED_WAYS)},
            "truth": _NAME,
            "entries": _list_schema(_ENTRY_SCHEMA, fewest=1),
        },
        ("way", "truth"),
    ),
    "end": ({}, ()),
}


def _branch(choice: str) -> dict[str, Any]:
    """The branch of the form one choice falls in: its pieces, and those its admitter cannot do without required."""

    pieces, optional = CHOICE_PIECES[choice]
    required = [name for name in pieces if name not in optional]
    return {"properties": {"choice": {"enum": [choice]}, **pieces}, **({"required": required} if required else {})}


# The form of a choice as a JSON schema, which goes to the model service with each ask. Asked only for a JSON
# object, a model that opens every reply with a sentence about what it will do next gave that sentence as the
# object, and no choice; asked the same questions with a form like this one, it gave a choice every time. The
# names are ADMIT's own, so the form names exactly the choices the admitter takes. Every choice opens with "choice"
# and "why"; what else a choice holds is said by the branch of "anyOf" it falls in, one branch a choice, which
# states what that choice's admitter requires of an answer's shape: the pieces it cannot do without, text that is
# not empty, the fewest entries of a list, what an entry holds, the words a piece is one of. A form that left that
# to the admitter let the service answer a run with no "runs", which the admitter refused for what the form never
# said. Further keys are not forbidden.
# What only the run can tell stays the admitter's: whether a quote is in the statement, an Episode built, a go
# carried out. So does what the keywords the form is written in cannot say: text that is more than spaces, a
# number above 0, a name in its pattern or its own within a list, an object with no key but those named, and what
# one piece requires of another (a measure's target of its without_work, a truth's measure and limit of those named
# with it, a need's measure of "scores_for", an entry's measurements of its test, an item's "mark" of its "how",
# and its "quoted_from_task" or "seen_in", one of which it gives).
CHOICE_SCHEMA = {
    "type": "object",
    "properties": {"choice": {"type": "string", "enum": list(ADMIT)}, "why": {"type": "string"}},
    "required": ["choice", "why"],
    "anyOf": [_branch(choice) for choice in ADMIT],
}


def _admitter(context: _GoContext) -> Callable[[Any], dict[str, Any]]:
    def admit(value: Any) -> dict[str, Any]:
        if not isinstance(value, dict) or value.get("choice") not in ADMIT:
            raise Rejection("unknown_choice", "choice", f'"choice" is one of: {", ".join(ADMIT)}')
        why = value.get("why")
        chosen = ADMIT[value["choice"]](value, context)
        return {"choice": value["choice"], "why": why.strip() if isinstance(why, str) else "", **chosen}

    return admit


def refused(rejection: Rejection) -> dict[str, Any]:
    """What a model answer that could not be used leaves in a go that did nothing: what was given, and why it was not taken."""

    return {"gave": rejection.rejected, "why": f"at {rejection.where}: {rejection.detail}"}


# -- reading the task statement -----------------------------------------------


def _read_unit(entry: dict[str, Any], name: str, where: str) -> str:
    if entry.get(name) not in (USES, SECONDS):
        raise Rejection("malformed_part", where, f'"{name}" is "{USES}" or "{SECONDS}"')
    return entry[name]


def _read_amount(entry: dict[str, Any], name: str, where: str) -> int | float | None:
    return None if entry.get(name) is None else _number(entry, name, where)


def _read_text_or_null(entry: dict[str, Any], name: str, where: str) -> str | None:
    return _optional_text(entry, name)


# How each part of an entry of read_task's reply is read: (entry, part name, where) -> its value, or Rejection.
READ_PART_READERS: dict[str, Callable[[dict[str, Any], str, str], Any]] = {
    "quantity": _text,
    "what": _text,
    "about": _text,
    "sentence": _text,
    "unit": _read_unit,
    "amount": _read_amount,
    "uses_up": _read_text_or_null,
}


def _read_entry(entry: Any, part: str, where: str) -> dict[str, Any]:
    """One entry of one list of the reply to read_task's question."""

    if not isinstance(entry, dict):
        raise Rejection("malformed_part", where, f"the reply is {READ_TASK_FORM}")
    return {name: READ_PART_READERS[name](entry, name, f"{where}.{name}") for name in READ_PARTS[part]}


def _read(value: Any) -> dict[str, list[dict[str, Any]]]:
    """The three lists of the reply to read_task's question, each entry with the sentence it quotes."""

    if not isinstance(value, dict) or any(not isinstance(value.get(part), list) for part in READ_PARTS):
        raise Rejection("malformed_part", "reply", f"the reply is {READ_TASK_FORM}")
    return {
        part: [_read_entry(entry, part, f"{part}[{index}]") for index, entry in enumerate(value[part])] for part in READ_PARTS
    }


def marked(entries: list[dict[str, Any]], statement: str) -> list[dict[str, Any]]:
    """Each entry with whether the sentence it quotes is in the statement, a run of spaces and line breaks counting as one space."""

    said = _spaced(statement)
    return [{**entry, "quoted_sentence_found": _spaced(entry["sentence"]) in said} for entry in entries]
