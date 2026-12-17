"""Admitting what the model answered: each choice of the root, and the replies to read_task's and read_requirements's questions;
and what the readings of the task read again are, and what taking one makes the root hold.

Each check turns an answer that cannot be used as it stands into a ``Rejection`` that says where and why, so the go
does nothing and shows the model what it gave and why it was not taken. It decides what a go may carry out, and is
read and tuned on its own when a choice is refused, so it is a file of its own. Nothing here asks the model or
carries anything out.
"""

from __future__ import annotations

import itertools
import json
import math
import re
import sys
from typing import Any, Callable

from gpal.episodic_workflow.episode_support.judging import typed_in
from gpal.episodic_workflow.episode_support.model_asking import Rejection
from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK, NOT_LOOKED, NOTHING_THERE
from gpal.episodic_workflow.episode_support.report_reading import NEED_PARTS, PASS_IN, admitted_needs, need_problems
from gpal.episodic_workflow.episode_support.statistical_tests import TESTS

from . import credit as root_credit
from .credit import CAN_SHOW, CONDITIONS, COVERS, HANDED_IN, HELD_BY_JUDGE, JUDGE, LEAVES_OUT, PARTS_FOUND, SUBJECT, held_by_judge
from .messages.internal_summary import NAMED_FIRST, PARTS_ADDED, READ_AT, READINGS_MADE, READINGS_SHOWN, REQUIREMENTS_HELD
from .messages.msg_to_child import BUILT_AROUND, NEEDS, SCORES_FOR
from .task_saved import SAVED
from .task_view import READ_AGAIN_SHOWN, _GoContext, _has_run
from .task_words import (
    CALCULATED,
    CAN_SHOW_FORM,
    CONDITION_FORM,
    HIGHER,
    ITEM_FORM,
    ITEM_KINDS,
    JUDGE_FORM,
    JUDGE_SAID,
    LIMIT_FORM,
    LOWER,
    MEASURE_FORM,
    NAMED_WAYS,
    OBSERVED,
    ONE_MEASUREMENT,
    READ_PARTS,
    READ_REQUIREMENTS_FORM,
    READ_TASK_FORM,
    READING_FORM,
    READINGS,
    SECONDS,
    SHOWS,
    SIMULATED,
    SUBJECT_FORM,
    TRUTH_FORM,
    USES,
    parts_said,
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


def _conditions(value: dict[str, Any], part: str = CONDITIONS) -> list[dict[str, Any]]:
    """Each condition the statement puts on what counts, or with ``part`` HANDED_IN each entry of what it says must be
    handed in, named once, with its words as given: the two are read alike."""

    named = value.get(part)
    if named is None:
        return []
    if not isinstance(named, list):
        raise Rejection("malformed_part", part, f'"{part}" is a list, [] when the statement names none: {CONDITION_FORM}')
    conditions = []
    for index, condition in enumerate(named):
        at = f"{part}[{index}]"
        if not isinstance(condition, dict):
            raise Rejection("malformed_part", at, f"an entry of {part} is {CONDITION_FORM}")
        conditions.append({"name": _text(condition, "name", f"{at}.name"), "quoted_from_task": condition.get("quoted_from_task")})
    _names_differ(conditions, part)
    return conditions


def _requirements_differ(conditions: list[dict[str, Any]], handed_in: list[dict[str, Any]]) -> None:
    """Every requirement is named by its own name in an entry's "meets": no entry of handed_in shares a condition's
    name, and none is called "subject"."""

    names = [entry["name"] for entry in conditions]
    shared = [entry["name"] for entry in handed_in if entry["name"] in names or entry["name"] == SUBJECT]
    if shared:
        raise Rejection("malformed_part", HANDED_IN, f'each entry of {HANDED_IN} has a name of its own, no condition\'s and not "{SUBJECT}"; these are not: {shared}')


def _subject_and_conditions_found(
    subject: list[Any], conditions: list[dict[str, Any]], statement: str, handed_in: list[dict[str, Any]] = ()
) -> tuple[list[str], list[dict[str, str]]]:
    """The entries of the subject, the conditions and what must be handed in whose words stand in the task statement,
    each as "<part>[<index>]"; and each other entry, with why."""

    sources = [("the task statement", statement, "")]
    found, not_found = [], []
    words = [(f"{SUBJECT}[{index}]", entry) for index, entry in enumerate(subject)]
    words += [(f"{CONDITIONS}[{index}]", condition["quoted_from_task"]) for index, condition in enumerate(conditions)]
    words += [(f"{HANDED_IN}[{index}]", entry["quoted_from_task"]) for index, entry in enumerate(handed_in)]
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
    held = value.get(HELD_BY_JUDGE)
    if held is not None and not isinstance(held, bool):
        raise Rejection("malformed_part", f"{where}.{HELD_BY_JUDGE}", f'"{HELD_BY_JUDGE}" is true, false or left out')
    if held and not (measure["better"] == HIGHER and 0.0 <= measure["without_work"] and measure["target"] <= 1.0):
        raise Rejection(
            "malformed_part",
            where,
            "a measure held by the judge is a share from 0 to 1 of what the judge would count: \"better\": "
            f'"{HIGHER}", without_work 0 or more and a target of at most 1 (1 is all of it)',
        )
    measure["quoted_from_task"] = _quoted(value, where, statement, "how the work is judged, or what it asks for that is judged")
    kept = {name: measure[name] for name in ("name", "meaning", "better", *MEASURE_NUMBERS, "quoted_from_task")}
    return {**kept, HELD_BY_JUDGE: True} if held else kept


def _judge(value: dict[str, Any], statement: str) -> dict[str, Any] | None:
    """The judge as named, its words found in the task statement; None when none is named."""

    judge = value.get(JUDGE)
    if judge is None:
        return None
    if not isinstance(judge, dict):
        raise Rejection("malformed_part", JUDGE, f"the judge is left out or {JUDGE_FORM}")
    named = {part: _text(judge, part, f"{JUDGE}.{part}") for part in ("who", "file")}
    if judge.get("said") not in JUDGE_SAID:
        raise Rejection("malformed_part", f"{JUDGE}.said", f'"said" is one of: {", ".join(JUDGE_SAID)}')
    says = "how the work is scored" if judge["said"] == JUDGE_SAID[0] else "what this reading of the judge is inferred from"
    return {**named, "said": judge["said"], "quoted_from_task": _quoted(judge, JUDGE, statement, says)}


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


def _admit_name_measures(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    summary = context.summary
    if summary["measures"]:
        return {
            "measures": list(summary["measures"]),
            SUBJECT: list(summary[SUBJECT]),
            CONDITIONS: list(summary[CONDITIONS]),
            HANDED_IN: list(summary[HANDED_IN]),
            **({PARTS_FOUND: list(summary[PARTS_FOUND])} if summary[PARTS_FOUND] else {}),
            "limits": [{part: limit[part] for part in LIMIT_PARTS} for limit in summary.get("limits", [])],
            "truths": [{part: truth[part] for part in TRUTH_PARTS} for truth in summary.get("truths", [])],
            **({JUDGE: dict(summary[JUDGE])} if summary.get(JUDGE) else {}),
            "already_fixed": True,
        }
    statement = summary["task"]
    named = value.get("measures")
    if not isinstance(named, list) or not named:
        raise Rejection("missing_part", "measures", "measures is a list of at least one measure")
    measures = [_measure(entry, f"measures[{index}]", statement) for index, entry in enumerate(named)]
    _names_differ(measures, "measures")
    judge = _judge(value, statement)
    held = [measure["name"] for measure in measures if held_by_judge(measure)]
    if held and judge is None:
        raise Rejection("missing_part", JUDGE, f"{held} are held by the judge, so the judge is named beside them: {JUDGE_FORM}")
    subject = _subject(value)
    conditions = _conditions(value)
    handed_in = _conditions(value, HANDED_IN)
    _requirements_differ(conditions, handed_in)
    found, not_found = _subject_and_conditions_found(subject, conditions, statement, handed_in)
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
        HANDED_IN: handed_in,
        "limits": limits,
        "truths": truths,
        **({JUDGE: judge} if judge is not None else {}),
        **({PARTS_FOUND: found} if found else {}),
        **({PARTS_NOT_FOUND: not_found} if not_found else {}),
    }


def _admit_nothing(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    return {}


def _admit_read_requirements(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    """Nothing to take: refused, saying why, before the measures are named (there is nothing yet to correct) and once
    the task has been read again, which is done once in a run: its readings stand, and the root moves among them."""

    if not context.summary["measures"]:
        raise Rejection(
            "nothing_named", "choice", "the task is read again to correct the subject and conditions you named with your measures; name your measures first"
        )
    read_at = context.summary[READ_AT]
    if read_at is not None:
        raise Rejection(
            "read_already", "choice", f'the task was read again at go {read_at}, and its readings stand: they are chosen between with "take_reading"'
        )
    return {}


def _admit_take_reading(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    """The number of a reading of the task read again, or 0 for what the root named at its first go: refused, saying
    why, while no reading has been made and when the number names none."""

    read_at, readings = context.summary[READ_AT], context.summary[READINGS_MADE]
    if read_at is None:
        raise Rejection(
            "not_read", "choice", 'the task has not been read again, so there is no reading to take: having it read again ("read_requirements") comes first'
        )
    number = value.get("reading")
    if isinstance(number, bool) or not isinstance(number, int) or not 0 <= number <= len(readings):
        raise Rejection(
            "unknown_reading",
            "reading",
            f'"reading" is the number of a reading of the task read again at go {read_at}, 1 to {len(readings)}, or 0 for what you named at your first go',
        )
    return {"reading": number}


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
    passed = value.get(PASS_IN)
    if passed is not None:
        if not isinstance(passed, dict):
            raise Rejection(
                "malformed_part", PASS_IN, f'"{PASS_IN}" is an object of piece name to value, as you would give it under "given" when you run the Episode'
            )
        chosen[PASS_IN] = dict(passed)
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


# The parts of one entry of a run choice; any other piece the model wrote there goes under "given".
RUN_ENTRY_PARTS = ("episode", "settle", "for", "asked", "given")


def _message(entry: Any, where: str, context: _GoContext) -> tuple[str, dict[str, Any]]:
    """One entry of a run choice: the built Episode it names and the message the model wrote for it, in its form.

    Whether the Episode takes that message (every piece it requires given, every piece asked offered) is checked
    by the system when the commission is carried out; here only its form is, so msg_to_child can shape it. A piece
    the model wrote beside the entry's own parts goes under "given", so nothing it wrote is dropped without a word;
    one whose name "given" already holds is kept there under that name with "_outside_given".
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
        raise Rejection("malformed_part", f"{where}.given", '"given" is an object: {"<a piece it knows by name, or a name of your own>": <its value>}')
    outside = {
        (f"{piece}_outside_given" if piece in given else piece): value for piece, value in entry.items() if piece not in RUN_ENTRY_PARTS
    }
    message = {"settle": _text(entry, "settle", f"{where}.settle"), "for": _text(entry, "for", f"{where}.for"), "given": {**outside, **given}}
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


def _printed_problem(seen: Any, context: _GoContext) -> str | None:
    """Why a "seen_in" does not name words a command the root carried out printed, in one sentence that ends with what
    would count; None when it does."""

    carried = {step["go"]: step for step in context.summary["carried_out"]}
    if not isinstance(seen, dict) or set(seen) != {"go", "text"} or not isinstance(seen["text"], str) or not seen["text"].strip():
        return '"seen_in" is {"go": <the go of a command you carried out>, "text": "<words it printed, copied exactly>"}'
    step = carried.get(seen["go"]) if isinstance(seen["go"], int) and not isinstance(seen["go"], bool) else None
    if step is None:
        return f'"seen_in.go" is the go of a command you carried out: {sorted(carried)}'
    if _spaced(seen["text"]) not in _spaced(step["output"]):
        return f'the command of go {seen["go"]} did not print these words; copy words it printed, exactly'
    return None


def _seen_problem(seen: Any, context: _GoContext) -> str | None:
    """Why a "seen_in" does not show the item was printed, in one sentence that ends with what would count."""

    printed = _printed_problem(seen, context)
    if printed is not None:
        return printed
    step = next(step for step in context.summary["carried_out"] if step["go"] == seen["go"])
    if _spaced(seen["text"]) in _spaced(step["command"]):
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


def _scored_measures(named: Any, where: str, context: _GoContext, fewest: int) -> list[str]:
    """The measures a choice names whose task scores code registers, each once, in the order named: each one of the
    root's measures not held by the judge, whose score code alone works out. Refused, saying which would be admitted,
    when ``named`` is no list of at least ``fewest`` such names."""

    admitted = [measure["name"] for measure in context.summary["measures"] if not held_by_judge(measure)]
    if not isinstance(named, list) or len(named) < fewest or any(name not in admitted for name in named):
        held = [measure["name"] for measure in context.summary["measures"] if held_by_judge(measure)]
        judged = f"; {held} are held by the judge, whose score code alone works out" if held else ""
        form = "a list of at least one" if fewest else "left out, or a list"
        raise Rejection("unknown_measure", where, f'"{where}" is {form} of names of your measures: {admitted}{judged}')
    return list(dict.fromkeys(named))


def _admit_connect(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    """The built Episode connected and the measures it is connected to: an Episode the root built, and measures of
    the root's not held by the judge. A measure it is connected to already may be named again."""

    episode = value.get("episode")
    if episode not in context.built:
        raise Rejection("unknown_episode", "episode", f'"episode" is the name of an Episode you built: {sorted(context.built)}')
    return {"episode": episode, "measures": _scored_measures(value.get("measures"), "measures", context, 1)}


def _admit_carry_out(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    """The one command, the truth it asks (None for none), what it spends of a limit of uses (None for nothing), and
    the measures it measures ([] for none), whose task scores code registers from what it prints.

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
    measures = [] if value.get("measures") is None else _scored_measures(value["measures"], "measures", context, 0)
    return {"command": _text(value, "command"), "truth": truth, "spends": spends, "measures": measures}


def _measurement(value: Any) -> bool:
    """A finite number, of the kinds _number takes."""

    return not isinstance(value, bool) and isinstance(value, (int, float)) and not (isinstance(value, float) and not math.isfinite(value))


# The words an entry's "meets" may give for a requirement in place of where its evidence shows it met.
MEETS_WORDS = (NOTHING_THERE, NOT_LOOKED, COULD_NOT_LOOK)
# Where an entry keeps what code read of its "meets", and what the model gave there, as given.
MEETS, MEETS_SAID = "meets", "meets_said"
MEETS_FORM = (
    '{"subject": <where it is shown met>, "<a condition\'s or a handed_in entry\'s name>": <where it is shown met>, ...}, each either '
    '{"go": <the go of a command you carried out>, "text": "<words it printed, copied exactly>"} or one of '
    + ", ".join(f'"{word}"' for word in MEETS_WORDS)
)


def requirements(summary: dict[str, Any]) -> list[str]:
    """The names of what the root named a task score must meet: "subject" when a subject is named, each condition by
    its name, and each entry of what must be handed in by its name."""

    return root_credit.requirement_names(summary)


NOTHING_THERE_MEANS = f'if nothing found says so, the word to give is "{NOTHING_THERE}", which means this evidence does not meet what was asked'
# What shows a requirement met, by its kind: for the subject and a condition, what the run found; for what is handed in,
# the thing itself printed back.
WOULD_COUNT = {
    SUBJECT: (
        "what shows this requirement met is a line that a search, a paper or a measurement of the run returned, saying "
        "the evidence is drawn from what the subject names ({words}); " + NOTHING_THERE_MEANS
    ),
    CONDITIONS: (
        "what shows this requirement met is a line that a search, a paper or a measurement of the run returned, saying "
        "the evidence keeps to the condition ({words}); " + NOTHING_THERE_MEANS
    ),
    HANDED_IN: "what shows this requirement met is a line of a command's output that prints the thing handed in, such as the file's content read back",
}


# What trouble showing the subject or a condition again and again might mean, said after the reason it is refused
# from the second time on: the evidence may not bear on it (TROUBLE_SAID), or the requirement was named wrongly at the
# first go (NAMED_WRONGLY), which the task read again for the different ways it can be read lets the root correct.
TROUBLE_SAID = {
    SUBJECT: (
        'This is the {nth} time "{name}" was not shown. Trouble showing it again and again means one of two things. '
        f'Your evidence may not be about it: then look for evidence that is, or give "{NOTHING_THERE}". '
    ),
    CONDITIONS: (
        'This is the {nth} time "{name}" was not shown. Trouble showing it again and again means one of two things. '
        f'Your evidence may not meet it: then look for evidence that does, or give "{NOTHING_THERE}". '
    ),
}
READ_AGAIN_SAID = (
    'have the task read again for the different ways it can be read ("read_requirements"), which can be done once, '
    "and choose between them."
)
NAMED_WRONGLY = {
    SUBJECT: (
        "Or it may have been named wrongly at your first go: a subject is the particular thing the task restricts your "
        f"result to, and a title or a label is not one. If that is so, no line will show it: {READ_AGAIN_SAID}"
    ),
    CONDITIONS: (
        "Or it may have been named wrongly at your first go: a condition restricts what the result is drawn from or "
        "which cases count, and the answer's form or where it goes is not one. If that is so, no line will show it: "
        f"{READ_AGAIN_SAID}"
    ),
}
# Once the task was read again at go {go}: when some reading does not hold the requirement, it may be read wrongly,
# and {which} says by code which readings hold it; when every reading holds it, it is the evidence.
READ_WRONGLY = (
    'Or it may be read wrongly: the task was read again at go {go}, and {which}. Choose between them ("take_reading"), '
    "or look for evidence that meets it."
)
EVERY_READING_SAID = (
    'This is the {nth} time "{name}" was not shown. The task was read again at go {go} and every one of its readings '
    f'holds this requirement, so it is your evidence that does not meet it: look for evidence that does, or give "{NOTHING_THERE}".'
)
ORDINALS = ("first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth")


def _ordinal(count: int) -> str:
    if count <= len(ORDINALS):
        return ORDINALS[count - 1]
    ending = "th" if count % 100 in (11, 12, 13) else {1: "st", 2: "nd", 3: "rd"}.get(count % 10, "th")
    return f"{count}{ending}"


def _refused(refused: dict[str, int], readings: dict[str, dict[str, Any]]) -> None:
    """Takes one more entry's readings into ``refused``: a requirement it shows met starts again from none, and one it
    gave something for that was not taken as shown is refused once more."""

    for name, reading in readings.items():
        if "shown_by" in reading:
            refused[name] = 0
        elif "said" in reading:
            refused[name] = refused.get(name, 0) + 1


def _refused_so_far(summary: dict[str, Any]) -> dict[str, int]:
    """For each requirement, how many of the run's entries since the latest that showed it met gave something for it
    that was not taken as shown, read from the rows and written entries of every enter go."""

    refused: dict[str, int] = {}
    for outcome in summary["outcomes"]:
        if outcome.get("choice") == "enter":
            for entry in (*outcome["rows"], *outcome["written"]):
                _refused(refused, entry.get(MEETS) or {})
    return refused


def _kind(name: str, summary: dict[str, Any]) -> tuple[str, str]:
    """The kind of the requirement named ``name`` (SUBJECT, CONDITIONS or HANDED_IN) and the task's words for it."""

    if name == SUBJECT:
        return SUBJECT, " and ".join(f'"{words}"' for words in summary.get(SUBJECT) or ())
    for kind in (CONDITIONS, HANDED_IN):
        entry = next((entry for entry in summary.get(kind) or () if entry["name"] == name), None)
        if entry is not None:
            return kind, f'"{entry.get("quoted_from_task") or name}"'
    raise KeyError(name)


def typed_texts(summary: dict[str, Any]) -> list[str]:
    """The texts the root typed itself, in the order ``_planted`` names them: the command of each go it carried out,
    then the task statement."""

    return [*(step["command"] for step in summary["carried_out"]), summary["task"]]


def _planted(seen: dict[str, Any], context: _GoContext) -> str | None:
    """Why the words a "seen_in" names show nothing of the evidence because the root put them there: they stand in the
    text of a command it carried out, or they are words of the task statement; None when neither. The library's
    ``judging.typed_in`` is the one reading of it, which the stand-in judge reads a passage by too."""

    carried = context.summary["carried_out"]
    place = typed_in(seen["text"], typed_texts(context.summary))
    if place is None:
        return None
    if place < len(carried):
        return (
            f"these are words you typed yourself: they stand in the text of the command of go {carried[place]['go']}, "
            "so a command printing them shows nothing of the evidence"
        )
    return "these are the task's own words, so a command printing them shows nothing of the evidence"


def _met(said: Any, name: str, context: _GoContext, refused_before: int) -> dict[str, Any]:
    """What code reads of what one entry said for the requirement ``name``: "shown_by", the go, the words, the command
    and the file of a "seen_in" whose words code found in what that command printed; "word", one of MEETS_WORDS as
    said; or, for anything else, what was said with why it shows nothing and what would.

    For the subject and a condition the words must be what the run found: words that stand in a command the root
    carried out, or in the task statement, it put there itself. For what is handed in, the thing printed back is what
    shows it, so words the named go printed count even when its own command holds them. When the subject or a
    condition was refused ``refused_before`` times already since it was last shown, the reason goes on with what that
    trouble might mean (``_trouble``)."""

    kind, words = _kind(name, context.summary)
    would = WOULD_COUNT[kind].format(words=words)
    if isinstance(said, str) and said in MEETS_WORDS:
        return {"word": said}
    if not isinstance(said, dict):
        why = f'it is {{"go": <the go of a command you carried out>, "text": "<words it printed>"}}, or one of {", ".join(MEETS_WORDS)}'
    else:
        why = _printed_problem(said, context)
        if why is None and kind != HANDED_IN:
            why = _planted(said, context)
        if why is None:
            return {"shown_by": _seen_with_its_go(said, context)}
    trouble = f". {_trouble(kind, name, refused_before + 1, context.summary)}" if refused_before and kind in TROUBLE_SAID else ""
    return {"said": said, "why": f"{why}; {would}{trouble}"}


def _trouble(kind: str, name: str, count: int, summary: dict[str, Any]) -> str:
    """What the ``count``-th refusal in a row of the subject or the condition ``name`` might mean: before the task is
    read again, the evidence or a requirement named wrongly, which the readings correct; after, the evidence when every
    reading holds the requirement, and otherwise the evidence or a reading held wrongly, with which readings hold it."""

    nth, read_at = _ordinal(count), summary[READ_AT]
    if read_at is None:
        return TROUBLE_SAID[kind].format(nth=nth, name=name) + NAMED_WRONGLY[kind]
    readings = summary[READINGS_MADE]
    holding = _holding(name, readings, summary)
    if len(holding) == len(readings):
        return EVERY_READING_SAID.format(nth=nth, name=name, go=read_at)
    return TROUBLE_SAID[kind].format(nth=nth, name=name) + READ_WRONGLY.format(go=read_at, which=_which_hold(holding, len(readings)))


def _which_hold(holding: list[int], count: int) -> str:
    """Which of ``count`` readings hold a requirement, ``holding`` being those that do and some reading not."""

    left = [number for number in range(1, count + 1) if number not in holding]
    if not holding:
        return "no reading of it holds this requirement"
    lacks = f"{_numbered(left)} {'does' if len(left) == 1 else 'do'} not hold this requirement"
    return f"{lacks} while {_numbered(holding)} {'does' if len(holding) == 1 else 'do'}"


def _meets(meets: dict[str, Any], context: _GoContext, refused: dict[str, int]) -> dict[str, dict[str, Any]]:
    """Each requirement the root named with what code reads of what the entry said for it, ``refused`` holding how
    many times each was refused before since it was last shown; one it left out is "not_looked", written by code."""

    return {
        name: _met(meets[name], name, context, refused.get(name, 0)) if name in meets else {"word": NOT_LOOKED, "left_out": True}
        for name in requirements(context.summary)
    }


def _measured(value: Any) -> bool:
    """A measurement as an entry gives it: a finite number, or a non-empty list of them."""

    return _measurement(value) or (isinstance(value, list) and bool(value) and all(map(_measurement, value)))


def _parts_refused(entry: dict[str, Any], test: str) -> str:
    """Why an entry for ``test`` that lacks one of the test's measurements is refused: the names the test takes, the
    parts of the entry that hold measurements under other names, and the entry under the test's names when code can
    write it without guessing: as many such parts as names lacking, and every way of putting those parts under the
    names lacking giving the same entry.

    Told only the one name lacking, the model wrote its other part under a new name the next go ("count" and
    "out_of", then "passed" and "tried_total", then "tried" and "found"): one root lost seven goes in a row so.
    """

    names = TESTS[test].measures
    lacking = [name for name in names if not _measured(entry.get(name))]
    other = {name: value for name, value in entry.items() if name not in ("measure", "test", MEETS, *names) and _measured(value)}
    each, under = ("each a", "those names") if len(names) > 1 else ("a", "that name")
    said = f'the test "{test}" takes {parts_said(test)}, {each} finite number or a list of them, under {under} and no other'
    if other:
        said += "; " + " and ".join(f'"{name}"' for name in other) + (" is no name it takes" if len(other) == 1 else " are no names it takes")
    readings = {json.dumps(order) for order in itertools.permutations(other.values())} if len(other) == len(lacking) else set()
    if len(readings) != 1:
        return said
    placed = dict(zip(lacking, json.loads(readings.pop())))
    meets = {MEETS: entry[MEETS]} if isinstance(entry.get(MEETS), dict) else {}
    written = {"measure": entry["measure"], "test": test, **{name: placed.get(name, entry.get(name)) for name in names}, **meets}
    return f"{said}. Your entry under those names: {json.dumps(written)}"


def _entry(entry: Any, where: str, measures: list[str], context: _GoContext, refused: dict[str, int]) -> dict[str, Any]:
    """One entry of an enter choice: its measure, its test, and each of that test's measurements, a finite number or a
    non-empty list of them, with what code reads of its "meets" for each requirement named, and that "meets" as given.
    Whether the test's grader can take the measurements is the grader's to say; nothing said under "meets" refuses
    the entry."""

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
        if not _measured(measured):
            raise Rejection("malformed_part", f"{where}.{name}", _parts_refused(entry, test))
        admitted[name] = measured
    meets = entry.get(MEETS)
    if meets is not None and not isinstance(meets, dict):
        raise Rejection("malformed_part", f"{where}.{MEETS}", f'"{MEETS}" is left out or {MEETS_FORM}')
    admitted[MEETS] = _meets(meets or {}, context, refused)
    if meets:
        admitted[MEETS_SAID] = dict(meets)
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


HELD_SAID = (
    '"{name}" is held by the judge: its truth is with the judge and is not returned during the work, so no score you '
    "enter for it is taken. Its score is worked out by code outside you: at the end of each of your goes code reads "
    "{file}, and when it holds content not judged yet a stand-in judge reads it, and its reading stands on the "
    'measure\'s sheet under "judged". Enter scores for your other measures; this one rises as the file answers yes to '
    "more of what the stand-in judge checks"
)


def _held_said(name: str, summary: dict[str, Any]) -> str:
    judge = summary.get(JUDGE) or {}
    return HELD_SAID.format(name=name, file=judge.get("file", "the file the judge reads"))


def _admit_enter(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    carried = {step["go"]: step for step in context.summary["carried_out"]}
    from_go = value.get("from_go")
    if isinstance(from_go, bool) or not isinstance(from_go, int) or from_go not in carried:
        raise Rejection("not_carried_out", "from_go", f'"from_go" is the go of a command you carried out, any go "tried" names: {list(carried)}')
    way, truth = _way_and_truth(value, carried[from_go], context.summary)
    entries = value.get("entries")
    if not isinstance(entries, list) or not entries:
        raise Rejection("missing_part", "entries", '"entries" is a list of at least one {"measure", "test", <its measurements>}')
    measures = [measure["name"] for measure in context.summary["measures"]]
    held = [measure["name"] for measure in context.summary["measures"] if held_by_judge(measure)]
    # An entry earlier in this enter counts as an earlier entry of the run.
    refused, admitted = _refused_so_far(context.summary), []
    for index, entry in enumerate(entries):
        if isinstance(entry, dict) and entry.get("measure") in held:
            raise Rejection("held_by_judge", f"entries[{index}].measure", _held_said(entry["measure"], context.summary))
        admitted.append(_entry(entry, f"entries[{index}]", measures, context, refused))
        _refused(refused, admitted[-1][MEETS])
    return {"from_go": from_go, "way": way, "truth": truth, "entries": admitted}


ADMIT: dict[str, Callable[[dict[str, Any], _GoContext], dict[str, Any]]] = {
    "name_measures": _admit_name_measures,
    "note": _admit_note,
    "read_task": _admit_nothing,
    "read_requirements": _admit_read_requirements,
    "take_reading": _admit_take_reading,
    "design": _admit_design,
    "run": _admit_run,
    "carry_out": _admit_carry_out,
    "enter": _admit_enter,
    "connect": _admit_connect,
}

# -- the form of a choice -----------------------------------------------------

# The form of each kind of piece, as the JSON schema gives it, stating what the admitter requires of its shape.
# One thing the admitter requires is left unsaid: that a text is not empty. Sent "minLength", the model service let
# no double quote into that text: asked to copy asta-tool snippet_search '{"query": "x", "limit": 1}' it gave
# asta-tool snippet_search '{ ONLY?}, and the same form without the keyword gave the command whole. In five runs
# the root made 40 to 67 goes each without one command that held a JSON argument.
_TEXT = {"type": "string"}  # as _text reads it: text that is not empty, which the admitter alone says
_ANY_TEXT = {"type": "string"}
_TEXT_OR_NULL = {"type": ["string", "null"]}
# The name of something the run holds (an Episode built, a measure, a truth, a limit, an item): none is empty.
_NAME = _TEXT
_NAME_OR_NULL = {"type": ["string", "null"]}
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
        HELD_BY_JUDGE: {"type": "boolean"},
    },
    optional=(HELD_BY_JUDGE,),
)
_JUDGE_SCHEMA = _object_schema(
    {"who": _TEXT, "file": _TEXT, "said": {"type": "string", "enum": list(JUDGE_SAID)}, "quoted_from_task": _TEXT}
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
        "measure": {"type": ["string", "array"], "minItems": 1, "items": _NAME},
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
# What one entry of a run choice holds beside the Episode it names.
_RUN_PIECES = {"settle": _TEXT, "for": _TEXT, "asked": _TEXTS, "given": {"type": "object"}}
_RUN_OPTIONAL = ("asked", "given")
# A measurement of a test: a number, or a list of at least one.
_MEASUREMENT = {"type": ["number", "array"], "minItems": 1, "items": _NUMBER}
# What an entry says each requirement named (the subject, each condition by its name) is shown met by: where the words
# stand in what a command printed, or one word. The names are the run's own, so they are no piece the form can name.
_MET_SCHEMA = {
    "anyOf": [
        _object_schema({"go": {"type": "integer"}, "text": _TEXT}),
        {"type": "string", "enum": list(MEETS_WORDS)},
    ]
}
# An entry is one branch a test, as a choice is one branch of CHOICE_SCHEMA: its measure, the test, the test's own
# measurements under the names TESTS gives them, in that order and each required, and what shows each requirement
# met; the test may be left out only in the branch of the one an entry goes through when it names none. A form that
# named every test's measurements in one object, none required, never said which names a test takes, and the
# model wrote "out_of", "passed" or "found" beside "count" again and again.
_ENTRY_SCHEMA = {
    "anyOf": [
        _object_schema(
            {
                "measure": _NAME,
                "test": {"type": "string", "enum": [test]},
                **{name: _MEASUREMENT for name in TESTS[test].measures},
                MEETS: {"type": "object", "additionalProperties": _MET_SCHEMA},
            },
            optional=(*(("test",) if test == ONE_MEASUREMENT else ()), MEETS),
        )
        for test in TESTS
    ]
}

# What each choice holds beyond "choice", in the order the words show it: each piece with its form, and
# the pieces its admitter does without.
CHOICE_PIECES: dict[str, tuple[dict[str, Any], tuple[str, ...]]] = {
    "name_measures": (
        {
            "measures": _list_schema(_MEASURE_SCHEMA, fewest=1),
            SUBJECT: _TEXTS,
            CONDITIONS: _list_schema(_CONDITION_SCHEMA),
            HANDED_IN: _list_schema(_CONDITION_SCHEMA),
            "limits": _list_schema(_LIMIT_SCHEMA),
            "truths": _list_schema(_TRUTH_SCHEMA),
            JUDGE: _JUDGE_SCHEMA,
        },
        (SUBJECT, CONDITIONS, HANDED_IN, "limits", "truths", JUDGE),
    ),
    "note": ({"items": _list_schema(_ITEM_SCHEMA, fewest=1)}, ()),
    "read_task": ({}, ()),
    "read_requirements": ({}, ()),
    "take_reading": ({"reading": {"type": "integer"}}, ()),
    "design": (
        {
            "name": _TEXT,
            "settle": _TEXT,
            NEEDS: _list_schema(_NEED_SCHEMA, fewest=1),
            "known": _TEXT,
            "revise": _ANY_TEXT,
            "went_wrong": _ANY_TEXT,
            PASS_IN: {"type": "object"},
            SCORES_FOR: _NAMES,
            BUILT_AROUND: _NAMES,
        },
        ("revise", "went_wrong", PASS_IN, SCORES_FOR, BUILT_AROUND),
    ),
    "run": ({"runs": _list_schema(_object_schema({"episode": _NAME, **_RUN_PIECES}, optional=_RUN_OPTIONAL), fewest=1)}, ()),
    "carry_out": (
        {"command": _TEXT, "truth": _NAME, "spends": _object_schema({"limit": _NAME, "amount": _NUMBER}), "measures": _NAMES},
        ("truth", "spends", "measures"),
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
    "connect": ({"episode": _NAME, "measures": _list_schema(_NAME, fewest=1)}, ()),
}


def _branch(choice: str) -> dict[str, Any]:
    """The branch of the form one choice falls in: its pieces, and those its admitter cannot do without required."""

    pieces, optional = CHOICE_PIECES[choice]
    required = [name for name in pieces if name not in optional]
    return {"properties": {"choice": {"enum": [choice]}, **pieces}, **({"required": required} if required else {})}


# The form of a choice as a JSON schema, which goes to the model service with each ask. Asked only for a JSON
# object, a model that opens every reply with a sentence about what it will do next gave that sentence as the
# object, and no choice; asked the same questions with a form like this one, it gave a choice every time. The
# names are ADMIT's own, so the form names exactly the choices the admitter takes. Every choice opens with "choice";
# what else a choice holds is said by the branch of "anyOf" it falls in, one branch a choice, which
# states what that choice's admitter requires of an answer's shape: the pieces it cannot do without, text that is
# not empty, the fewest entries of a list, what an entry holds, the words a piece is one of. A form that left that
# to the admitter let the service answer a run with no "runs", which the admitter refused for what the form never
# said. Further keys are not forbidden.
# What only the run can tell stays the admitter's: whether a quote is in the statement, an Episode built, a go
# carried out, a reading made. So does what the keywords the form is written in cannot say: text that is more than spaces, a
# number above 0, a name in its pattern or its own within a list, an object with no key but those named, and what
# one piece requires of another (a measure's target of its without_work, a truth's measure and limit of those named
# with it, a need's measure of "scores_for", an item's "mark" of its "how",
# and its "quoted_from_task" or "seen_in", one of which it gives).
CHOICE_SCHEMA = {
    "type": "object",
    "properties": {"choice": {"type": "string", "enum": list(ADMIT)}},
    "required": ["choice"],
    "anyOf": [_branch(choice) for choice in ADMIT],
}


def _admitter(context: _GoContext) -> Callable[[Any], dict[str, Any]]:
    def admit(value: Any) -> dict[str, Any]:
        if not isinstance(value, dict) or value.get("choice") not in ADMIT:
            raise Rejection("unknown_choice", "choice", f'"choice" is one of: {", ".join(ADMIT)}')
        return {"choice": value["choice"], **ADMIT[value["choice"]](value, context)}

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


# -- the task read again for the ways it can be read --------------------------

# What a reading restricts: the subject and the conditions. What is handed in is no reading's: it stays as named.
READING_PARTS = (SUBJECT, CONDITIONS)
# What the root is told on the go the task was read again, and of the entries it made before it took a reading.
READ_SAID = (
    f'nothing you hold has changed: the readings stand under "{READ_AGAIN_SHOWN}", beside your subject and conditions, '
    'and you hold one from the go you take it ("take_reading")'
)
# A reading is offered whole or not at all; a reply that leaves none is a go that did nothing, and the run's one
# reading is still to be made.
LEFT_OUT_SAID = 'quoted words that are not in the task statement, and such a reading is not offered: what it quoted is under "not_taken"'
NO_READING_OFFERED = (
    "every reading given quoted words that are not in the task statement, so none is offered and the task is still to "
    "be read again: this did not use up its one reading"
)
ENTRIES_NOW_WEIGHED = (
    "the task scores you already entered are weighed against these from now on: one left out no longer counts for or "
    'against them, and one added stands on them as "not_looked" until an entry shows it'
)
# What the view says the root holds while it holds what it named itself.
NAMED_HELD = "what you named at your first go (0)"


def read_requirements_reply(value: Any) -> list[dict[str, list[Any]]]:
    """The readings of the reply to read_requirements's question, in the order given, each with its subject and
    conditions in the forms name_measures gives them, one it leaves out []. Refused only for its shape, which the
    service does not hold a model to: a reply that is no object with a list of at least one reading, or a reading
    that is no object or holds a part in no such form. Whether its words stand in the statement is readings_made's."""

    readings = value.get(READINGS) if isinstance(value, dict) else None
    if not isinstance(readings, list) or not readings:
        raise Rejection("malformed_part", "reply", f"the reply is {READ_REQUIREMENTS_FORM}")
    return [_reading_read(reading, f"{READINGS}[{index}]") for index, reading in enumerate(readings)]


def _reading_read(reading: Any, where: str) -> dict[str, list[Any]]:
    if not isinstance(reading, dict):
        raise Rejection("malformed_part", where, f"a reading is {READING_FORM}")
    try:
        return {SUBJECT: _subject(reading), CONDITIONS: _conditions(reading)}
    except Rejection as rejection:
        raise Rejection(rejection.code, f"{where}.{rejection.where}", rejection.detail) from None


def _words(entry: Any) -> Any:
    """The quoted words of a requirement: a subject entry is its words, a condition quotes them."""

    return entry.get("quoted_from_task") if isinstance(entry, dict) else entry


def _spans(words: Any, statement: str) -> list[tuple[int, int]]:
    """Each place ``words`` stand in the statement, from its first character to the one after its last, a run of
    spaces and line breaks counting as one space and letter case ignored in both; [] when they stand nowhere."""

    if not isinstance(words, str) or not words.strip():
        return []
    said, looked = _spaced(statement).casefold(), _spaced(words).casefold()
    spans, at = [], said.find(looked)
    while at != -1:
        spans.append((at, at + len(looked)))
        at = said.find(looked, at + 1)
    return spans


def _overlap(one: Any, other: Any, statement: str) -> bool:
    """Whether two runs of words of the statement share a stretch of it, by the places code finds them at."""

    return any(start < other_end and other_start < end for start, end in _spans(one, statement) for other_start, other_end in _spans(other, statement))


def _holds(entries: list[Any], entry: Any, statement: str) -> bool:
    """Whether one of ``entries`` shares a stretch of the statement with ``entry``."""

    return any(_overlap(_words(each), _words(entry), statement) for each in entries)


def _same(one: dict[str, list[Any]], other: dict[str, list[Any]], statement: str) -> bool:
    """Whether two readings restrict the same: in each kind, every entry of either shares a stretch of the statement
    with an entry of the other."""

    return all(
        all(_holds(other[part], entry, statement) for entry in one[part]) and all(_holds(one[part], entry, statement) for entry in other[part])
        for part in READING_PARTS
    )


def readings_made(read: list[dict[str, list[Any]]], statement: str) -> tuple[list[dict[str, list[Any]]], list[dict[str, Any]], int, int]:
    """The readings offered, in the order given: each reading every entry of which code finds in the statement; each
    entry it does not find, kept apart with why; how many readings restricted the same as an earlier one, each of which
    is shown once; and how many were left out for holding such an entry. A reading is offered whole or not at all: with
    its unfound entry dropped it would restrict less than the reader said, and on real statements that turned a
    reading whose subject was paraphrased into one with no subject."""

    made: list[dict[str, list[Any]]] = []
    not_taken: list[dict[str, Any]] = []
    same = left_out = 0
    for index, reading in enumerate(read, start=1):
        unfound = [
            {"part": f"reading {index} as given, {part}[{place}]", "gave": entry, "why": why}
            for part in READING_PARTS
            for place, entry in enumerate(reading[part])
            if (why := _found_in(_words(entry), [("the task statement", statement, "")])) is not None
        ]
        if unfound:
            not_taken += unfound
            left_out += 1
        elif any(_same(reading, earlier, statement) for earlier in made):
            same += 1
        else:
            made.append({part: list(reading[part]) for part in READING_PARTS})
    return made, not_taken, same, left_out


def _distinct(name: str, taken: set[str]) -> str:
    count = 2
    distinct = name
    while distinct in taken:
        distinct, count = f"{name}_{count}", count + 1
    return distinct


def _applied(held: dict[str, list[Any]], reading: dict[str, list[Any]], statement: str, taken: set[str]) -> dict[str, dict[str, list[Any]]]:
    """What holding ``reading`` makes of the subject and conditions ``held``, in each kind: "kept", each held entry
    an entry of the reading shares a stretch of the statement with, under its own name and words, so nothing an entry
    showed for it is lost; "left_out", each other held entry; and "added", each entry of the reading that shares none,
    a condition under its own name made distinct from the names ``taken``."""

    kept = {part: [entry for entry in held[part] if _holds(reading[part], entry, statement)] for part in READING_PARTS}
    names = set(taken)
    added: dict[str, list[Any]] = {part: [] for part in READING_PARTS}
    for part in READING_PARTS:
        for found in reading[part]:
            if _holds(held[part], found, statement) or any(_words(found) == _words(each) for each in added[part]):
                continue
            if part == CONDITIONS:
                found = {"name": _distinct(found["name"], names), "quoted_from_task": found["quoted_from_task"]}
                names.add(found["name"])
            added[part].append(found)
    left_out = {part: [entry for entry in held[part] if entry not in kept[part]] for part in READING_PARTS}
    return {"kept": kept, "left_out": left_out, "added": added}


def _joined(said: list[str]) -> str:
    return said[0] if len(said) == 1 else f"{', '.join(said[:-1])} and {said[-1]}"


def _numbered(numbers: list[int]) -> str:
    return f"reading {numbers[0]}" if len(numbers) == 1 else f"readings {_joined([str(number) for number in numbers])}"


def _called(part: str, entry: Any) -> str:
    """A requirement as a line names it: the subject by its words, a condition by its name."""

    return f'the subject "{entry}"' if part == SUBJECT else entry["name"]


def _described(part: str, entry: Any) -> str:
    """A requirement in plain words, with the words of the statement it quotes."""

    named = "the subject" if part == SUBJECT else f'the condition "{entry["name"]}"'
    return f'{named}, quoted "{_words(entry)}"'


def _reading_line(number: int, reading: dict[str, list[Any]], held: dict[str, list[Any]], statement: str) -> str:
    """One reading in one line: its subject and conditions in their quoted words, and against what the root holds,
    what it keeps, leaves out and adds, or that it is what the root holds."""

    subject = "subject " + ", ".join(f'"{words}"' for words in reading[SUBJECT]) if reading[SUBJECT] else "no subject"
    conditions = (
        "conditions " + ", ".join(f'{entry["name"]} "{entry["quoted_from_task"]}"' for entry in reading[CONDITIONS])
        if reading[CONDITIONS]
        else "no conditions"
    )
    against = _applied(held, reading, statement, set())
    said = [
        f"{verb} {_joined([_called(part, entry) for part in READING_PARTS for entry in against[kind][part]])}"
        for kind, verb in (("kept", "keeps"), ("left_out", "leaves out"), ("added", "adds"))
        if any(against[kind].values())
    ]
    if not any(against["left_out"].values()) and not any(against["added"].values()):
        return f"{number}: {subject}; {conditions}. This is what you hold."
    return f"{number}: {subject}; {conditions}. It {'; '.join(said)}."


def _which_said(numbers: list[int], count: int) -> str:
    if not numbers:
        return "no reading"
    return "every reading" if len(numbers) == count else _numbered(numbers)


def readings_shown(readings: list[dict[str, list[Any]]], held: dict[str, list[Any]], taken: int | None, read_at: int, statement: str) -> dict[str, Any]:
    """What the root's view shows of the readings of the task read again at go ``read_at`` while it holds ``held``,
    having taken reading ``taken`` (None while it has taken none): which it holds, each reading in one line, and for
    each subject entry and condition it holds, which readings hold it. All of it is worked out by code."""

    return {
        "read_at_go": read_at,
        "holding": NAMED_HELD if not taken else f"reading {taken}",
        "readings": [_reading_line(number, reading, held, statement) for number, reading in enumerate(readings, start=1)],
        "held_by": {
            _called(part, entry): _which_said(
                [number for number, reading in enumerate(readings, start=1) if _holds(reading[part], entry, statement)], len(readings)
            )
            for part in READING_PARTS
            for entry in held[part]
        },
    }


def _holding(name: str, readings: list[dict[str, list[Any]]], summary: dict[str, Any]) -> list[int]:
    """The numbers of the readings that hold the requirement ``name`` the root holds: the subject, held when a
    reading's subject shares a stretch of the statement with one of its entries, or the condition of that name."""

    part = SUBJECT if name == SUBJECT else CONDITIONS
    held = summary[SUBJECT] if part == SUBJECT else [entry for entry in summary[CONDITIONS] if entry["name"] == name]
    return [number for number, reading in enumerate(readings, start=1) if any(_holds(reading[part], entry, summary["task"]) for entry in held)]


def read_again(summary: dict[str, Any], read: list[dict[str, list[Any]]]) -> dict[str, Any]:
    """What the task read again for the ways it can be read leaves, by code: nothing the root holds changes. The
    outcome holds the readings as they stand (READINGS_MADE), what the view shows of them (READINGS_SHOWN), how many
    were shown once for restricting the same as an earlier one, and each entry not taken, with why."""

    statement = summary["task"]
    made, not_taken, same, left_out = readings_made(read, statement)
    if not made:
        return {"nothing_done": True, "rejected": {"gave": read, "why": NO_READING_OFFERED}, "not_taken": not_taken}
    held = {part: summary[part] for part in READING_PARTS}
    return {
        "said": READ_SAID,
        **({"shown_once": f"{same} of the readings given restricted the same as an earlier one, and each is shown once"} if same else {}),
        **({"left_out": f"{left_out} of the readings given {LEFT_OUT_SAID}", "not_taken": not_taken} if not_taken else {}),
        READINGS_MADE: made,
        READINGS_SHOWN: readings_shown(made, held, None, len(summary["outcomes"]) + 1, statement),
    }


def take_reading(summary: dict[str, Any], number: int) -> dict[str, Any]:
    """What taking reading ``number`` (0, what the root named at its first go) makes the root hold, by code and always
    against what it named at its first go, so that moving among the readings holds each time what taking that one
    first would: a requirement it named that the reading holds is kept, one the reading does not hold is left out, and
    one the reading adds is added under the reading's name made distinct from every name the root named. What is
    handed in stays as named. The outcome says each in plain words, holds under REQUIREMENTS_HELD what the root holds
    from then on, with the entries whose words code found (PARTS_FOUND), and what the view shows of the readings now."""

    statement, named, readings = summary["task"], summary[NAMED_FIRST], summary[READINGS_MADE]
    reading = named if number == 0 else readings[number - 1]
    taken = {SUBJECT, *(entry["name"] for part in (CONDITIONS, HANDED_IN) for entry in named[part])}
    applied = _applied(named, reading, statement, taken)
    now = {part: applied["kept"][part] + applied["added"][part] for part in READING_PARTS}
    handed_in = list(named[HANDED_IN])
    found, _ = _subject_and_conditions_found(now[SUBJECT], now[CONDITIONS], statement, handed_in)
    return {
        "now_held": [_described(part, entry) for part in READING_PARTS for entry in now[part]] or "no subject and no conditions",
        "left_out": [_described(part, entry) for part in READING_PARTS for entry in applied["left_out"][part]],
        "added": [_described(part, entry) for part in READING_PARTS for entry in applied["added"][part]],
        "entries": ENTRIES_NOW_WEIGHED,
        REQUIREMENTS_HELD: {**now, HANDED_IN: handed_in, PARTS_FOUND: found},
        READINGS_SHOWN: readings_shown(readings, now, number, summary[READ_AT], statement),
    }
