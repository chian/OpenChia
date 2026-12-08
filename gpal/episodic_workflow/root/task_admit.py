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
from gpal.episodic_workflow.episode_support.report_reading import admitted_needs, need_problems
from gpal.episodic_workflow.episode_support.settings_replay import balance
from gpal.episodic_workflow.episode_support.statistical_tests import TESTS

from . import credit as root_credit
from .credit import ABOUT, CAN_SHOW, CONDITIONS, COVERS, LEAVES_OUT, PARTS_FOUND
from .messages.internal_summary import PARTS_ADDED
from .messages.msg_to_child import BUILT_AROUND, NEEDS, ROWS_FOR
from .task_saved import SAVED
from .task_view import _GoContext, _has_run, _last_goes
from .task_words import (
    ALL,
    CALCULATED,
    CAN_SHOW_FORM,
    CLAIM_FORM,
    CONDITION_FORM,
    HIGHER,
    HOW_HARD,
    HOW_HARD_LEVELS,
    ITEM_FORM,
    ITEM_KINDS,
    LIMIT_FORM,
    LOWER,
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
    TRUTH_FORM,
    USES,
    WHOLE,
)

FOLDER_NAME = re.compile(r"[A-Za-z][A-Za-z0-9_]*\Z")
CLAIM_TEXTS = ("name", "meaning", "quoted_from_task")
CLAIM_NUMBERS = ("without_work", "target", "change_that_matters", "weight")
LIMIT_PARTS = ("name", "what", "unit", "amount", "quoted_from_task")
TRUTH_PARTS = ("name", "what", "claim", "limit", "quoted_from_task")
ITEM_TEXTS = ("name", "what", "how", "mark")
ITEM_PARTS = ("name", "kind", "what", "how", "mark", "quoted_from_task", "seen_in", "spends")
# The parts of an item that say what it can show, cover and leave out, each kept as the model gave it.
SHOWN_PARTS = (CAN_SHOW, COVERS, LEAVES_OUT)
# Where a sussing go's outcome says which items were taken on their words from the statement with their "seen_in" left out.
SEEN_LEFT_OUT = "seen_in_left_out"
# Where a sussing go's or a naming go's outcome says which entries of the parts of an item or a claim are kept but not
# paid for, with why: the words code did not find and where it looked, or what else is wrong with the entry. It holds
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


def _claim_number(value: dict[str, Any], name: str, where: str) -> float:
    """The named part as a float, the form the root's credit and its limits work in."""

    try:
        return float(_number(value, name, where))
    except OverflowError:
        raise Rejection("malformed_part", where, f'"{name}" is a number below {sys.float_info.max:.4g} in size') from None


def _above_zero(value: dict[str, Any], name: str, where: str) -> float:
    number = _claim_number(value, name, where)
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


def _about(value: dict[str, Any], where: str) -> list[Any]:
    """What a claim is about, as given: runs of words of the statement that name the particular thing it concerns; []
    when it gives none."""

    about = _quotes(value.get(ABOUT))
    if about is None:
        raise Rejection("malformed_part", f"{where}.{ABOUT}", f'"{ABOUT}" is a list of runs of words copied from the task statement')
    return about


def _conditions(value: dict[str, Any], where: str) -> list[dict[str, Any]]:
    """Each condition the statement puts on what counts for a claim, named once, with its words as given."""

    named = value.get(CONDITIONS)
    if named is None:
        return []
    if not isinstance(named, list):
        raise Rejection("malformed_part", f"{where}.{CONDITIONS}", f'"{CONDITIONS}" is a list, [] when the statement puts none: {CONDITION_FORM}')
    conditions = []
    for index, condition in enumerate(named):
        at = f"{where}.{CONDITIONS}[{index}]"
        if not isinstance(condition, dict):
            raise Rejection("malformed_part", at, f"a condition is {CONDITION_FORM}")
        conditions.append({"name": _text(condition, "name", f"{at}.name"), "quoted_from_task": condition.get("quoted_from_task")})
    _names_differ(conditions, f"{where}.{CONDITIONS}")
    return conditions


def _claim_parts_found(claim: dict[str, Any], statement: str) -> tuple[list[str], list[dict[str, str]]]:
    """The entries of a claim's "about" and "conditions" whose words stand in the task statement, each as
    "<part>[<index>]"; and each other entry, with why."""

    sources = [("the task statement", statement, "")]
    found, not_found = [], []
    words = [(f"{ABOUT}[{index}]", entry) for index, entry in enumerate(claim[ABOUT])]
    words += [(f"{CONDITIONS}[{index}]", condition["quoted_from_task"]) for index, condition in enumerate(claim[CONDITIONS])]
    for part, quote in words:
        why = _found_in(quote, sources)
        if why is None:
            found.append(part)
        else:
            not_found.append({"name": claim["name"], "part": part, "why": why})
    return found, not_found


def _claim(value: Any, where: str, statement: str) -> dict[str, Any]:
    """One claim in its form, with its quote found in the task statement, and what it is about and each condition as given."""

    if not isinstance(value, dict):
        raise Rejection("malformed_part", where, f"a claim is an object: {CLAIM_FORM}")
    claim: dict[str, Any] = {name: _text(value, name, f"{where}.{name}") for name in ("name", "meaning")}
    claim.update({name: _claim_number(value, name, f"{where}.{name}") for name in CLAIM_NUMBERS})
    claim["better"] = value.get("better")
    if claim["better"] not in (HIGHER, LOWER):
        raise Rejection("malformed_part", f"{where}.better", f'"better" is "{HIGHER}" or "{LOWER}"')
    if not (claim["target"] > claim["without_work"] if claim["better"] == HIGHER else claim["target"] < claim["without_work"]):
        raise Rejection(
            "malformed_part", f"{where}.target", f'with "better": "{claim["better"]}" the target is {claim["better"]} than without_work'
        )
    for name in ("change_that_matters", "weight"):
        if claim[name] <= 0:
            raise Rejection("malformed_part", f"{where}.{name}", f'"{name}" is above 0')
    claim["quoted_from_task"] = _quoted(value, where, statement, "the work is judged on this quantity")
    claim[ABOUT] = _about(value, where)
    claim[CONDITIONS] = _conditions(value, where)
    return {name: claim[name] for name in ("name", "meaning", "better", *CLAIM_NUMBERS, "quoted_from_task", ABOUT, CONDITIONS)}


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


def _told_about(value: dict[str, Any], where: str, claims: list[str]) -> str | list[str]:
    """A truth's "claim" as given, one name or a non-empty list of names, once each code has checked that every name
    is one of the claims named with it and that none is given twice."""

    named = value.get("claim")
    if not isinstance(named, str) and not (isinstance(named, list) and named and all(isinstance(name, str) for name in named)):
        raise Rejection("malformed_part", f"{where}.claim", f'"claim" is the name of one of the claims named with it, or a list of their names: {claims}')
    names = root_credit.told_about({"claim": named})
    unknown = [name for name in names if name not in claims]
    if unknown:
        raise Rejection("unknown_claim", f"{where}.claim", f"{unknown} are not claims named with it; the claims: {claims}")
    twice = sorted({name for name in names if names.count(name) > 1})
    if twice:
        raise Rejection("named_twice", f"{where}.claim", f"{twice} are given more than once; name each claim it tells about once")
    return named


def _truth(value: Any, where: str, statement: str, claims: list[str], limits: list[dict[str, Any]]) -> dict[str, Any]:
    """One truth in its form, naming the claims it tells about and a limit of uses named with it, with its quote found
    in the task statement."""

    if not isinstance(value, dict):
        raise Rejection("malformed_part", where, f"a truth is an object: {TRUTH_FORM}")
    truth: dict[str, Any] = {name: _text(value, name, f"{where}.{name}") for name in ("name", "what")}
    truth["claim"] = _told_about(value, where, claims)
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


def _admit_name_claims(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    summary = context.summary
    if summary["claims"]:
        return {
            "claims": list(summary["claims"]),
            "limits": [{part: limit[part] for part in LIMIT_PARTS} for limit in summary.get("limits", [])],
            "truths": [{part: truth[part] for part in TRUTH_PARTS} for truth in summary.get("truths", [])],
            HOW_HARD: summary.get(HOW_HARD),
            "already_fixed": True,
        }
    statement = summary["task"]
    named = value.get("claims")
    if not isinstance(named, list) or not named:
        raise Rejection("missing_part", "claims", "claims is a list of at least one claim")
    claims = [_claim(entry, f"claims[{index}]", statement) for index, entry in enumerate(named)]
    _names_differ(claims, "claims")
    not_found = []
    for claim in claims:
        found, missed = _claim_parts_found(claim, statement)
        claim |= {PARTS_FOUND: found} if found else {}
        not_found += missed
    how_hard = _how_hard(value)
    limits = [_limit(entry, f"limits[{index}]", statement) for index, entry in enumerate(_listed(value, "limits"))]
    _names_differ(limits, "limits")
    timed = [limit["name"] for limit in limits if limit["unit"] == SECONDS]
    if len(timed) > 1:
        raise Rejection("malformed_part", "limits", f'at most one limit is in "{SECONDS}", the time the task allows; these are: {timed}')
    names = [claim["name"] for claim in claims]
    truths = [_truth(entry, f"truths[{index}]", statement, names, limits) for index, entry in enumerate(_listed(value, "truths"))]
    _names_differ(truths, "truths")
    return {"claims": claims, "limits": limits, "truths": truths, HOW_HARD: how_hard, **({PARTS_NOT_FOUND: not_found} if not_found else {})}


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
    if value.get(ROWS_FOR) is not None:
        chosen[ROWS_FOR] = _rows_for(value[ROWS_FOR], context)
    if value.get(BUILT_AROUND) is not None:
        chosen[BUILT_AROUND] = _built_around(value[BUILT_AROUND], context)
    chosen[NEEDS] = _needs(value.get(NEEDS), chosen.get(ROWS_FOR), context)
    return chosen


def _needs(needs: Any, rows_for: list[str] | None, context: _GoContext) -> list[dict[str, Any]]:
    """The needs of a design choice as the library admits them: a need's "claim" names one of the claims the new
    Episode's report is to hold rows for."""

    claims = [claim["name"] for claim in context.summary["claims"]] if rows_for is None else rows_for
    problems = need_problems(needs, claims)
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


def _rows_for(named: Any, context: _GoContext) -> list[str]:
    """The claims a design choice names for the new Episode's report to hold rows for, in the order the claims were named."""

    claims = [claim["name"] for claim in context.summary["claims"]]
    if not isinstance(named, list) or any(name not in claims for name in named):
        raise Rejection("unknown_claim", ROWS_FOR, f'"{ROWS_FOR}" is a list of names of the claims you named: {claims}')
    return [name for name in claims if name in named]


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


def _can_show_problem(entry: Any, claims: list[str], sources: list[tuple[str, str, str]]) -> str | None:
    """Why one entry of an item's "can_show" is not paid for; None when it is."""

    if not isinstance(entry, dict):
        return f"an entry is {CAN_SHOW_FORM}"
    if entry.get("claim") not in claims:
        return f'"claim" is the name of one of your claims: {claims}' if claims else "no claim is named yet; name your claims first"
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
    claims = [claim["name"] for claim in context.summary["claims"]]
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
            why = _can_show_problem(entry, claims, sources) if part == CAN_SHOW else _found_in(entry, sources)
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


def _entry(entry: Any, where: str, claims: list[str]) -> dict[str, Any]:
    """One entry of an enter choice: its claim, its test, and each of that test's measurements, a finite number or a
    non-empty list of them. Whether the test's grader can take them is the grader's to say."""

    if not isinstance(entry, dict):
        raise Rejection("malformed_part", where, 'each entry is {"claim": <claim name>, "test": <a test>, <its measurements>}')
    if entry.get("claim") not in claims:
        raise Rejection("unknown_claim", f"{where}.claim", f"the claims you named: {claims}")
    test = entry.get("test") or ONE_MEASUREMENT
    if test not in TESTS:
        raise Rejection("unknown_test", f"{where}.test", f'"test" is left out or one of: {", ".join(TESTS)}')
    admitted = {"claim": entry["claim"], "test": test}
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
        raise Rejection("missing_part", "entries", '"entries" is a list of at least one {"claim", "test", <its measurements>}')
    claims = [claim["name"] for claim in context.summary["claims"]]
    return {
        "from_go": from_go,
        "way": way,
        "truth": truth,
        "entries": [_entry(entry, f"entries[{index}]", claims) for index, entry in enumerate(entries)],
    }


def _admit_look_inside(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    name = value.get("episode")
    if not _has_run(context.summary, name):
        ran = sorted(episode for episode in context.summary["episodes"] if _has_run(context.summary, episode))
        raise Rejection("not_run", "episode", f"the Episodes you have run: {ran}")
    held = _last_goes(context.children, name)
    if held is None:
        raise Rejection(
            "run_not_kept",
            "episode",
            f"no goes of the last run of {name} are held for this run of yours, so it cannot be looked inside; "
            "running it again makes a run that can",
        )
    count = len(held)
    goes = value.get("goes")
    if goes == ALL:
        goes = list(range(1, count + 1))
    elif not isinstance(goes, list) or any(
        isinstance(go, bool) or not isinstance(go, int) or not 1 <= go <= count for go in goes
    ):
        raise Rejection("malformed_part", "goes", f'"goes" is "{ALL}" or a list of go numbers from 1; its last run made {count} goes')
    text = value.get("text")
    if text != WHOLE and not (
        isinstance(text, dict)
        and set(text) == {"first", "last"}
        and all(isinstance(n, int) and not isinstance(n, bool) and n >= 0 for n in text.values())
    ):
        raise Rejection("malformed_part", "text", f'"text" is "{WHOLE}" or {{"first": n, "last": m}} with whole numbers from 0')
    return {"episode": name, "goes": list(goes), "text": text}


ADMIT: dict[str, Callable[[dict[str, Any], _GoContext], dict[str, Any]]] = {
    "name_claims": _admit_name_claims,
    "note": _admit_note,
    "read_task": _admit_nothing,
    "design": _admit_design,
    "run": _admit_run,
    "refine": _admit_refine,
    "carry_out": _admit_carry_out,
    "enter": _admit_enter,
    "look_inside": _admit_look_inside,
    "end": _admit_nothing,
}

# The form of a choice as a JSON schema, which goes to the model service with each ask. Asked only for a JSON
# object, a model that opens every reply with a sentence about what it will do next gave that sentence as the
# object, and no choice; asked the same questions with a form like this one, it gave a choice every time. The
# names are ADMIT's own, so the form names exactly the choices the admitter takes. It holds the two parts every
# choice opens with and forbids no other: the further parts of each are the admitter's. The one exception is
# name_claims's "how_hard": it is required, and the service is told so, with its three values, by the branch of
# "anyOf" that name_claims falls in; every other choice falls in the other branch, which asks nothing more.
CHOICE_SCHEMA = {
    "type": "object",
    "properties": {"choice": {"type": "string", "enum": list(ADMIT)}, "why": {"type": "string"}},
    "required": ["choice", "why"],
    "anyOf": [
        {
            "properties": {"choice": {"enum": ["name_claims"]}, HOW_HARD: {"type": "string", "enum": list(HOW_HARD_LEVELS)}},
            "required": [HOW_HARD],
        },
        {"properties": {"choice": {"enum": [choice for choice in ADMIT if choice != "name_claims"]}}},
    ],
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
