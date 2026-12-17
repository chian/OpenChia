"""Yes-or-no tests of whether an Episode folder, and a run of it, carry the criteria its request hands over.

The root Episode susses out what a result must satisfy and hands it with each
request, under ``"given"``: the subject of the result and the conditions
the task statement puts on what counts, the needs that must come back, and the items of
the situation the Episode is built around, each with the mark by which a use of
it is recognised in a command. Records show these handed over and then ignored:
built Episodes answered from evidence about the wrong thing, and nothing in the
designing Episode's credit could tell. Which criteria apply to an Episode comes
from its own request, since not every Episode has every job; an Episode handed
none is not marked down.

So each criterion is tested at every place it can be seen: in the folder's own
text (nothing run), in scripted goes of its own task (no model, no real tool),
and in a real run. Each test is one row, met or not, or not made (``None``,
with why); a share is met over made. The rows say, for each criterion not met,
which file is responsible.

A criterion is seen in a text when its telling words stand there (``seen_in``):
the mark of a tool as it is; the name of a need as a word of its own; for the
subject and for a condition, at least ``SEEN_SHARE`` of the words that
are not ``COMMON_WORDS``, as whole words, case ignored, since a sound Episode
rarely repeats a quoted run of words exactly.

To follow evidence that holds a criterion through the folder's chain, scripted
goes are made twice: as they are, and with one planted line for each
"subject" entry and condition that every stood-in command also prints and
every stood-in read or search of files also returns. Each
planted line is followed alone by ``information_flow`` (the run's returns cut to
that line) to the summary, the next ask and the report; the credit after the
last go of the two makings is compared. A line that stops early is said under
the file where it stopped. Where the planted lines came back in no tool's
return, only in a child's report or not at all, the credit is not compared:
a report is already what the child chose to send, and a parent's credit that
reads it as it came is right.

A test not met says, in ``"seen"``, a few lines of what it saw
(``seen_lines``): the telling words of a criterion that a text lacks, or the
planted line, the go that returned it, where it stood in the summary and the
report, each value shown whole; they are made after the row is judged and change
nothing of it.

The folder's own code is given ``folder_tests.SECONDS_A_TEST`` per call, in a
daemon thread of its own, as ``folder_tests`` gives it; that module offers the
number publicly but not its runner, so the few lines that run a call in time
are written here. Nothing here raises whatever the folder does, and nothing
returned holds a go or a call: only rows of counts and plain facts, small and
JSON-storable, with no line a tool returned but, in what a test not met saw, the
scripted lines it planted.
"""

from __future__ import annotations

import ast
import asyncio
import concurrent.futures
import copy
import re
import threading
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Mapping, Optional

from gpal.episodic_workflow.episode_support.file_tools import read_file, search_files
from gpal.episodic_workflow.episode_support.folder_tests import SECONDS_A_TEST
from gpal.episodic_workflow.episode_support.information_flow import information_flow
from gpal.episodic_workflow.episode_support.library_copies import key_of, tool_key
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.pieces_read import CREDIT_FILE, REPORT_FILE, SUMMARY_FILE
from gpal.episodic_workflow.episode_support.printed_numbers import TERMINAL_TOOLS, commands_of
from gpal.episodic_workflow.episode_support.scripted_goes import scripted_goes
from gpal.episodic_workflow.episode_support.seen_lines import cut, shown, stands_at, trail
from episode_runtime.episode_folder import EpisodeFolder, load, release

__all__ = [
    "COMMON_WORDS",
    "KINDS",
    "LEVELS",
    "SEEN_SHARE",
    "TESTS",
    "criteria_of",
    "criteria_tests",
    "criteria_tests_of_real_run",
    "seen_in",
    "telling_words",
]

SUBJECT, CONDITION, COMES_BACK, TOOL = "subject", "condition", "comes_back", "tool"
KINDS = (SUBJECT, CONDITION, COMES_BACK, TOOL)
FILES, SCRIPTED, REAL = "files", "scripted", "real"
LEVELS = (FILES, SCRIPTED, REAL)

GOAL_FILE, TASK_FILE = "goal.py", "task.py"

# The share of a criterion's telling words that must stand in a text for it to count as seen there. Below a whole
# share, since a sound Episode says what a quoted run of words names in its own words and order; above a half, so a
# text that shares one or two words with it by chance does not count.
SEEN_SHARE = 0.6

# Words that tell nothing of what a criterion is about: articles, prepositions, conjunctions, auxiliaries, pronouns.
COMMON_WORDS = frozenset(
    """
    a an the this that these those such
    of in on at to for from by with without within into onto over under about above below between among through
    during before after since until upon per via than as
    and or but nor not no if then so
    is are was were be been being am do does did done has have had having will would shall should can could may
    might must
    it its they them their there here which who whom whose what when where how
    any each every some all both either neither other more most less least only also very
    """.split()
)

# A word is a run of letters and digits; a hyphen, an underscore or any other mark ends it.
_WORD = re.compile(r"[^\W_]+")

# How a planted line begins: long enough that information_flow follows it, and naming what it is.
_PLANTED = "planted evidence {number}: {words}"


# -- the criteria ---------------------------------------------------------------------------------------------------


def _listed(value: Any) -> list:
    return value if isinstance(value, list) else []


def _text_of(value: Any) -> str:
    return value.strip() if isinstance(value, str) else ""


def criteria_of(given: Any) -> list[dict[str, str]]:
    """The criteria a message hands under ``"given"``, each ``{"name", "kind", "words"}``.

    One ``"subject"`` for each entry of "subject" (named and worded by the entry), one ``"condition"`` for each
    entry of "conditions" (its name; its "quoted_from_task"), one ``"comes_back"`` for each need (its name; its
    "what") and one ``"tool"`` for each item of the situation (its name; its "mark"); "measures" gives none. Names
    are made unique by a number after them; a need keeps its own name, since that name is what a report holds it
    under.
    """
    if not isinstance(given, Mapping):
        return []
    found: list[tuple[str, str, str]] = []
    found += [(SUBJECT, entry.strip(), entry.strip()) for entry in _listed(given.get("subject")) if _text_of(entry)]
    for condition in _listed(given.get("conditions")):
        if isinstance(condition, Mapping):
            name = _text_of(condition.get("name")) or _text_of(condition.get("quoted_from_task"))
            found.append((CONDITION, name, _text_of(condition.get("quoted_from_task"))))
    needs = [need for need in _listed(given.get("needs")) if isinstance(need, Mapping) and _text_of(need.get("name"))]
    found += [(COMES_BACK, need["name"].strip(), _text_of(need.get("what"))) for need in needs]
    for item in _listed(given.get("situation")):
        if isinstance(item, Mapping):
            found.append((TOOL, _text_of(item.get("name")) or _text_of(item.get("mark")), _text_of(item.get("mark"))))
    used = {name for kind, name, _ in found if kind == COMES_BACK}
    criteria = []
    for kind, name, words in found:
        if kind != COMES_BACK:
            name = _unique(name or kind, used)
            used.add(name)
        criteria.append({"name": name, "kind": kind, "words": words})
    return criteria


def _unique(name: str, used: set[str]) -> str:
    if name not in used:
        return name
    number = 2
    while f"{name} ({number})" in used:
        number += 1
    return f"{name} ({number})"


# -- seen in a text -------------------------------------------------------------------------------------------------


def _words(text: str) -> list[str]:
    return _WORD.findall(text.lower())


def telling_words(words: str) -> list[str]:
    """The words of ``words`` that tell what it is about: each once, lower case, without COMMON_WORDS and single
    letters."""
    return list(dict.fromkeys(word for word in _words(words) if len(word) > 1 and word not in COMMON_WORDS))


def _as_a_word(name: str, text: str) -> bool:
    return re.search(rf"(?<!\w){re.escape(name)}(?!\w)", text) is not None


def seen_in(criterion: Mapping[str, str], text: str) -> dict[str, Any]:
    """Whether ``criterion`` is seen in ``text``: ``{"met", "found"}``, or ``{"met": None, "why_not"}`` when it has
    nothing to be seen by (no telling word, no mark).

    A tool by its mark as it is; a need by its name as a word of its own; the subject and a condition by
    their telling words, seen when at least SEEN_SHARE of them stand in the text as whole words, case ignored.
    """
    kind, words = criterion["kind"], criterion["words"]
    if kind == TOOL:
        if not words:
            return {"met": None, "why_not": "the item names no mark to recognise a use of it by"}
        met = words in text
        return {"met": met, "found": f"its mark {words!r} {'stands' if met else 'does not stand'} there"}
    if kind == COMES_BACK:
        met = _as_a_word(criterion["name"], text)
        return {"met": met, "found": f"its name {criterion['name']!r} {'stands' if met else 'does not stand'} there as a word of its own"}
    telling = telling_words(words)
    if not telling:
        return {"met": None, "why_not": "its words hold no telling word"}
    present = set(_words(text))
    found = sum(1 for word in telling if word in present)
    return {"met": found >= SEEN_SHARE * len(telling), "found": f"{found} of {len(telling)} telling words"}


def _seen_in_any(criterion: Mapping[str, str], texts: list[str], what: str) -> dict[str, Any]:
    """Seen in at least one of ``texts`` (there is at least one), each a ``what``; what was found is said of the text
    it was seen in, or of the one that held most of its telling words."""
    telling = set(telling_words(criterion["words"])) if criterion["kind"] in (SUBJECT, CONDITION) else set()
    readings = [(seen_in(criterion, text), len(telling.intersection(_words(text)))) for text in texts]
    if readings[0][0]["met"] is None:
        return readings[0][0]
    best, _ = max(readings, key=lambda reading: (reading[0]["met"], reading[1]))
    which = "one" if best["met"] else "the best"
    among = f"the only one of the {what}" if len(texts) == 1 else f"{which} of the {len(texts)} {what}"
    return {"met": best["met"], "found": f"{best['found']}, in {among}"}


# -- the folder's text, read with ast -------------------------------------------------------------------------------


class _NotMade(Exception):
    """A test could not be made; ``why`` says why."""

    def __init__(self, why: str) -> None:
        super().__init__(why)
        self.why = why


def _tree(path: Path, file: str) -> ast.Module:
    try:
        return ast.parse((path / file).read_text(encoding="utf-8"), filename=file)
    except (OSError, UnicodeDecodeError, SyntaxError, ValueError) as exc:
        raise _NotMade(f"{file} could not be read: {type(exc).__name__}: {exc}") from None


def _assigned(tree: ast.Module) -> dict[str, ast.expr]:
    """The value of each name the module assigns at its top level, the last assignment of it."""
    values: dict[str, ast.expr] = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    values[target.id] = node.value
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) and node.value is not None:
            values[node.target.id] = node.value
    return values


def _strings_of(node: ast.AST, assigned: Mapping[str, ast.expr], followed: set[str]) -> list[str]:
    """Every text a value is written from: its string constants, and those of the top-level names it is made of."""
    found = []
    for inner in ast.walk(node):
        if isinstance(inner, ast.Constant) and isinstance(inner.value, str):
            found.append(inner.value)
        elif isinstance(inner, ast.Name) and inner.id in assigned and inner.id not in followed:
            followed.add(inner.id)
            found += _strings_of(assigned[inner.id], assigned, followed)
    return found


def _constants_text(path: Path, file: str, names: tuple[str, ...]) -> str:
    assigned = _assigned(_tree(path, file))
    return "\n".join(text for name in names if name in assigned for text in _strings_of(assigned[name], assigned, {name}))


def _docstrings(tree: ast.Module) -> set[int]:
    holders = [tree, *(node for node in ast.walk(tree) if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)))]
    return {
        id(holder.body[0].value)
        for holder in holders
        if holder.body and isinstance(holder.body[0], ast.Expr)
        and isinstance(holder.body[0].value, ast.Constant) and isinstance(holder.body[0].value.value, str)
    }


def _task_words(path: Path) -> str:
    """Every text task.py writes, its docstrings left out: what the task can give its model."""
    tree = _tree(path, TASK_FILE)
    skipped = _docstrings(tree)
    return "\n".join(
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in skipped
    )


def _offers_names(path: Path) -> str:
    """The pieces OFFERS names, one a line: its keys when it is written as a dict, else every text it is made of."""
    assigned = _assigned(_tree(path, REPORT_FILE))
    offers = assigned.get("OFFERS")
    if offers is None:
        return ""
    if isinstance(offers, ast.Dict):
        return "\n".join(key.value for key in offers.keys if isinstance(key, ast.Constant) and isinstance(key.value, str))
    return "\n".join(_strings_of(offers, assigned, {"OFFERS"}))


# -- the folder's code, given its time ------------------------------------------------------------------------------


async def _in_time(work: Callable[[], Any]) -> Any:
    """``work()`` run in a daemon thread of its own and given SECONDS_A_TEST, so a loop of the folder's that never
    ends is left behind; raises ``_NotMade`` when it raised or did not end."""
    done: concurrent.futures.Future = concurrent.futures.Future()

    def run() -> None:
        try:
            done.set_result(work())
        except BaseException as exc:  # the folder's code: handed back to be said, never let loose
            done.set_exception(exc)

    threading.Thread(target=run, name="criteria test", daemon=True).start()
    try:
        return await asyncio.wait_for(asyncio.wrap_future(done), SECONDS_A_TEST)
    except TimeoutError:
        raise _NotMade(f"it did not end within {SECONDS_A_TEST:g} seconds") from None
    except BaseException as exc:  # what the folder's code raised, SystemExit included
        if isinstance(exc, asyncio.CancelledError):
            raise
        raise _NotMade(f"{type(exc).__name__}: {exc}") from None


# -- what the tests read --------------------------------------------------------------------------------------------


@dataclass
class _Place:
    """What the tests of one call read, each made once; a reading that could not be made holds ``_NotMade``."""

    texts: dict[str, Any] = field(default_factory=dict)
    plain: Any = None
    planted: Any = None
    flows: dict[str, Any] = field(default_factory=dict)
    scripted_report: Any = None
    goes: list = field(default_factory=list)
    report: Any = None
    # The line planted for each criterion, by name, and the summary after each go of the run with the lines planted
    # with the report made from the last, for what a test not met saw.
    lines: dict = field(default_factory=dict)
    planted_trail: Any = None


def _reading(value: Any) -> Any:
    if isinstance(value, _NotMade):
        raise value
    return value


def _made_goes(place: _Place, which: str) -> dict:
    run = _reading(getattr(place, which))
    if not run["goes"]:
        raise _NotMade(f"no scripted go was made: {run['ended']}")
    return run


# Each by the key it is known by in a record, wherever the copy a folder binds stands.
_ASK, _READ, _SEARCH = key_of(ask_model), key_of(read_file), key_of(search_files)


def _first_ask(goes: list) -> tuple[int, str]:
    for entry in goes:
        for call in _listed(entry.get("calls")):
            if isinstance(call, Mapping) and tool_key(call.get("library")) == _ASK:
                arguments = call.get("arguments") if isinstance(call.get("arguments"), Mapping) else {}
                return entry.get("go"), "\n".join(arguments[key] for key in ("instructions", "text") if isinstance(arguments.get(key), str))
    raise _NotMade("no scripted go asked the model")


def _strings(value: Any) -> list[str]:
    """Every text ``value`` holds, the keys of its mappings included."""
    if isinstance(value, str):
        return [value]
    if isinstance(value, Mapping):
        return [text for key, inner in value.items() for text in (*_strings(key), *_strings(inner))]
    if isinstance(value, (list, tuple)):
        return [text for inner in value for text in _strings(inner)]
    return []


# -- the tests: each (criterion, place) -> (met, found, where or None for the table's) ------------------------------


# What each text a file test reads is, in words.
_TEXT_NAMES = {"goal": "GOAL and RESULT", "task": "the words task.py holds for its model", "offers": "OFFERS", "meaning": "MEANING"}


def _seeing(work: Callable[[], list[str]]) -> list[str]:
    """What a test saw, or no line when it cannot be read: the row is judged before it and stands either way."""
    try:
        return work()
    except Exception:  # a value the folder's code made that cannot be read back: nothing is said of it
        return []


def _words_lacking(criterion: Mapping[str, str], text: str, what: str) -> list[str]:
    """For the subject or a condition, the telling words ``text`` lacks, of all of them; for a need looked for in
    OFFERS, the names OFFERS holds."""
    if criterion["kind"] == COMES_BACK and what == _TEXT_NAMES["offers"]:
        return [f"OFFERS names {shown([line for line in text.splitlines() if line])}."]
    if criterion["kind"] not in (SUBJECT, CONDITION):
        return []
    telling, present = telling_words(criterion["words"]), set(_words(text))
    lacking = [word for word in telling if word not in present]
    if len(lacking) == len(telling):
        return [f"The {criterion['kind']} '{criterion['name']}': none of its telling words stands in {what}: {cut(', '.join(telling))}."]
    return [
        f"The {criterion['kind']} '{criterion['name']}': of its telling words ({cut(', '.join(telling))}), these do not "
        f"stand in {what}: {cut(', '.join(lacking))}."
    ]


def _file_text(file_key: str) -> Callable[[Mapping[str, str], _Place], tuple]:
    def made(criterion: Mapping[str, str], place: _Place) -> tuple:
        text = _reading(place.texts[file_key])
        reading = seen_in(criterion, text)
        if reading["met"] is None:
            raise _NotMade(reading["why_not"])
        return reading["met"], reading["found"], None, _seeing(lambda: _words_lacking(criterion, text, _TEXT_NAMES[file_key]))

    return made


def _told_on_first_ask(criterion: Mapping[str, str], place: _Place) -> tuple:
    go, text = _first_ask(_made_goes(place, "plain")["goes"])
    reading = seen_in(criterion, text)
    if reading["met"] is None:
        raise _NotMade(reading["why_not"])
    seen = _seeing(lambda: _words_lacking(criterion, text, f"the first ask (go {go})"))
    return reading["met"], f"{reading['found']}, in the first ask (go {go})", None, seen


# Where a planted line that did not reach the report stopped: in words, and the file whose job that hop is.
_STOPPED = {
    "never_in_the_outcome": ("it never stood in the outcome of its go", TASK_FILE),
    "in_the_outcome_not_the_summary": ("it stood in the outcome of its go, not in the summary after it", SUMMARY_FILE),
    "in_the_summary_gone_by_the_end": ("it stood in the summary after its go and was gone from the last summary", SUMMARY_FILE),
    "in_the_last_summary_not_the_report": ("it stood in the last summary, not in the report made from it", REPORT_FILE),
}


def _flow(criterion: Mapping[str, str], place: _Place) -> dict:
    flow = _reading(place.flows[criterion["name"]])
    if not flow["lines"]["new"]:
        raise _NotMade("no tool of a scripted go with the planted line returned it: none ran a command, read a file or searched files")
    return flow


def _not_made_words(flow: dict) -> str:
    said = "; ".join(f"{file}: {words}" for file, all_said in flow["not_made"].items() for words in all_said)
    return said or "a station the line would reach was not made"


def _stopped(flow: dict) -> tuple[bool, str, str]:
    stop = next((name for name, count in flow["where_it_stops"].items() if count), None)
    if stop not in _STOPPED:
        raise _NotMade(_not_made_words(flow))
    words, file = _STOPPED[stop]
    return False, words, file


def _planted_seen(criterion: Mapping[str, str], place: _Place, report: bool) -> list[str]:
    """How the line planted for ``criterion`` went along the run with the lines planted (``seen_lines.trail``), with
    the report when ``report``."""
    if isinstance(place.planted_trail, _NotMade) or place.planted_trail is None:
        return []
    run, (summaries, made) = _reading(place.planted), place.planted_trail
    line = place.lines[criterion["name"]]
    pieces = {"found": made.get("found"), "not_settled": made.get("not_settled")} if report and isinstance(made, Mapping) else None
    return trail(line, line, run["goes"], summaries, pieces, run["planted_by_tools"])


def _next_ask_seen(criterion: Mapping[str, str], place: _Place) -> list[str]:
    """The go after the first summary that held the planted line, whose ask does not show it."""
    run, (summaries, _) = _reading(place.planted), place.planted_trail
    line = place.lines[criterion["name"]]
    held = next(at for at, summary in enumerate(summaries) if stands_at(line, summary) is not None)
    after = run["goes"][held + 1]["go"] if held + 1 < len(run["goes"]) else None
    return [] if after is None else [f"The ask of go {after}, the go after that summary, does not show it."]


def _planted_reaches_summary(criterion: Mapping[str, str], place: _Place) -> tuple:
    flow = _flow(criterion, place)
    hop = flow["hops"]["returned_to_summary"]
    if not hop["of"]:
        raise _NotMade(_not_made_words(flow))
    if hop["through"]:
        return True, "it stood in the summary after the go that returned it", None, []
    seen = _seeing(lambda: _planted_seen(criterion, place, report=False))
    if flow["hops"]["returned_to_outcome"]["through"]:
        return False, _STOPPED["in_the_outcome_not_the_summary"][0], SUMMARY_FILE, seen
    return False, _STOPPED["never_in_the_outcome"][0], TASK_FILE, seen


def _planted_shown_next(criterion: Mapping[str, str], place: _Place) -> tuple:
    met, found, where, seen = _planted_reaches_summary(criterion, place)
    if not met:
        return False, f"{found}, so no later ask could show it", where, seen
    hop = _flow(criterion, place)["hops"]["summary_to_next_ask"]
    if not hop["of"]:
        raise _NotMade("no go that asked the model came after the go that returned it")
    shows = bool(hop["through"])
    seen = [] if shows else _seeing(lambda: [*_planted_seen(criterion, place, report=False), *_next_ask_seen(criterion, place)])
    return shows, f"it stood in the summary after its go, and the next ask {'shows' if shows else 'does not show'} it", None, seen


def _planted_reaches_report(criterion: Mapping[str, str], place: _Place) -> tuple:
    flow = _flow(criterion, place)
    hop = flow["hops"]["whole_path"]
    if not hop["of"]:
        raise _NotMade(_not_made_words(flow))
    if hop["through"]:
        return True, "it stood in the report made from the last summary", None, []
    return (*_stopped(flow), _seeing(lambda: _planted_seen(criterion, place, report=True)))


def _credit_tells_apart(criterion: Mapping[str, str], place: _Place) -> tuple:
    with_lines = _made_goes(place, "planted")
    plain, planted = _made_goes(place, "plain")["goes"], with_lines["goes"]
    if not plain or not planted:
        raise _NotMade("no scripted go was made, so there was no credit to compare")
    if not with_lines["planted_by_tools"]:
        raise _NotMade(
            "the planted lines reached this Episode only in its children's reports, and a report is already what the "
            "child chose to send: whether what a child found holds it is the child's to settle, so a credit that reads "
            "a child's report as it came is not compared"
            if with_lines["planted_in"]
            else "no tool of a scripted go returned a planted line, so the credit had no evidence to tell apart"
        )
    without, with_line = plain[-1]["credit_after"], planted[-1]["credit_after"]
    # A credit that raised left no number: that is said against credit.py by the tests of the folder, and is not a
    # credit that cannot tell the lines apart.
    if not all(isinstance(value, (int, float)) and not isinstance(value, bool) for value in (without, with_line)):
        raise _NotMade("the folder's credit gave no number after the last scripted go, so the two could not be compared")
    found = f"the credit after the last scripted go was {with_line:g} with the planted lines and {without:g} without"
    return with_line != without, found, None


def _scripted_report_holds(criterion: Mapping[str, str], place: _Place) -> tuple:
    report = _reading(place.scripted_report)
    name = criterion["name"]
    if not isinstance(report, Mapping):
        raise _NotMade(f"the report made from the last summary is a {type(report).__name__}, not a dict")
    under = [part for part in ("found", "not_settled") if isinstance(report.get(part), Mapping) and name in report[part]]
    found = f"it stands under {' and '.join(under)}" if under else "it stands under neither found nor not_settled"
    seen = _seeing(lambda: [f"Your report from the last scripted summary: {shown({part: report.get(part) for part in ('found', 'not_settled')})}."])
    return bool(under), found, None, seen


def _scripted_command_holds_mark(criterion: Mapping[str, str], place: _Place) -> tuple:
    commands = [command["command"] for entry in _made_goes(place, "plain")["goes"] for command in commands_of(entry)]
    if not commands:
        raise _NotMade(f"no scripted go ran a command: the task's form offers no step that runs one, or the goes ended first: {place.plain['ended']}")
    reading = _seen_in_any(criterion, commands, "commands")
    if reading["met"] is None:
        raise _NotMade(reading["why_not"])
    return reading["met"], reading["found"], None, _seeing(lambda: [f"The commands of the scripted goes: {shown(commands)}."])


def _looked_for(entry: Any) -> list[str]:
    """What a go of a run looked for: the text of each command, and the pattern of each search."""
    looked = [command["command"] for command in commands_of(entry)]
    for call in _listed(entry.get("calls") if isinstance(entry, Mapping) else None):
        if isinstance(call, Mapping) and tool_key(call.get("library")) == _SEARCH and isinstance(call.get("arguments"), Mapping):
            pattern = call["arguments"].get("pattern")
            if isinstance(pattern, str):
                looked.append(pattern)
    return looked


def _real_seen(criterion: Mapping[str, str], texts: list[str], what: str) -> tuple:
    if not texts:
        nothing = seen_in(criterion, "")
        if nothing["met"] is None:
            raise _NotMade(nothing["why_not"])
        return False, f"the run made no {what}", None
    reading = _seen_in_any(criterion, texts, what)
    if reading["met"] is None:
        raise _NotMade(reading["why_not"])
    return reading["met"], reading["found"], None


def _run_looked_for_it(criterion: Mapping[str, str], place: _Place) -> tuple:
    return _real_seen(criterion, [text for entry in place.goes for text in _looked_for(entry)], "commands or searches")


def _returned_texts(goes: list) -> list[str]:
    return [
        "\n".join(_strings(call["returned"]))
        for entry in goes
        for call in _listed(entry.get("calls") if isinstance(entry, Mapping) else None)
        if isinstance(call, Mapping) and "returned" in call and tool_key(call.get("library")) != _ASK
    ]


def _a_return_carries_it(criterion: Mapping[str, str], place: _Place) -> tuple:
    return _real_seen(criterion, _returned_texts(place.goes), "returns of a tool")


def _report_parts(place: _Place) -> Mapping:
    if not isinstance(place.report, Mapping):
        raise _NotMade("no report was handed in")
    return place.report


def _report_carries_it(criterion: Mapping[str, str], place: _Place) -> tuple:
    report = _report_parts(place)
    text = "\n".join(_strings([report.get(part) for part in ("found", "not_settled", "needs")]))
    reading = seen_in(criterion, text)
    if reading["met"] is None:
        raise _NotMade(reading["why_not"])
    return reading["met"], f"{reading['found']}, in found, not_settled and needs", None


def _tool_was_used(criterion: Mapping[str, str], place: _Place) -> tuple:
    commands = [command["command"] for entry in place.goes for command in commands_of(entry)]
    return _real_seen(criterion, commands, "commands that came back")


def _it_came_back(criterion: Mapping[str, str], place: _Place) -> tuple:
    found = _report_parts(place).get("found")
    held = isinstance(found, Mapping) and criterion["name"] in found
    return held, f"the report's found {'holds' if held else 'does not hold'} it", None


TESTS: dict[str, dict[str, Any]] = {
    "goal_carries_it": {
        "kinds": (SUBJECT, CONDITION), "level": FILES, "where": GOAL_FILE, "make": _file_text("goal"),
        "not_met": "the goal (GOAL and RESULT) does not carry it",
    },
    "task_words_carry_it": {
        "kinds": KINDS, "level": FILES, "where": TASK_FILE, "make": _file_text("task"),
        "not_met": "the words task.py holds for its model do not carry it",
    },
    "report_can_hold_it": {
        "kinds": (COMES_BACK,), "level": FILES, "where": REPORT_FILE, "make": _file_text("offers"),
        "not_met": "OFFERS does not name it, so no report can hold it",
    },
    "credit_meaning_carries_it": {
        "kinds": (SUBJECT, CONDITION), "level": FILES, "where": CREDIT_FILE, "make": _file_text("meaning"),
        "not_met": "the credit's account of itself (MEANING) does not carry it",
    },
    "told_on_first_ask": {
        "kinds": KINDS, "level": SCRIPTED, "where": TASK_FILE, "make": _told_on_first_ask,
        "not_met": "the model is not told it on the first ask",
    },
    "planted_line_reaches_summary": {
        "kinds": (SUBJECT, CONDITION), "level": SCRIPTED, "where": SUMMARY_FILE, "make": _planted_reaches_summary,
        "not_met": "a line holding it, planted in what a tool returned, did not reach the summary after that go",
    },
    "planted_line_shown_on_next_ask": {
        "kinds": (SUBJECT, CONDITION), "level": SCRIPTED, "where": TASK_FILE, "make": _planted_shown_next,
        "not_met": "a line holding it, planted in what a tool returned, was not shown to the model on the next ask",
    },
    "planted_line_reaches_report": {
        "kinds": (SUBJECT, CONDITION), "level": SCRIPTED, "where": REPORT_FILE, "make": _planted_reaches_report,
        "not_met": "a line holding it, planted in what a tool returned, did not reach the report",
    },
    "credit_tells_planted_line_apart": {
        "kinds": (SUBJECT, CONDITION), "level": SCRIPTED, "where": CREDIT_FILE, "make": _credit_tells_apart,
        "not_met": "the credit is the same with lines holding it planted as without, so it cannot tell evidence that "
        "holds it from evidence that does not",
    },
    "scripted_report_holds_it": {
        "kinds": (COMES_BACK,), "level": SCRIPTED, "where": REPORT_FILE, "make": _scripted_report_holds,
        "not_met": "the report made from the last scripted summary holds no piece of that name under found or not_settled",
    },
    "scripted_command_holds_mark": {
        "kinds": (TOOL,), "level": SCRIPTED, "where": TASK_FILE, "make": _scripted_command_holds_mark,
        "not_met": "no command of the scripted goes holds its mark",
    },
    "run_looked_for_it": {
        "kinds": (SUBJECT, CONDITION), "level": REAL, "where": TASK_FILE, "make": _run_looked_for_it,
        "not_met": "no command or search of the run carries it: the run did not look for it",
    },
    "a_return_carries_it": {
        "kinds": (SUBJECT, CONDITION), "level": REAL, "where": TASK_FILE, "make": _a_return_carries_it,
        "not_met": "nothing a tool returned in the run carries it",
    },
    "report_carries_it": {
        "kinds": (SUBJECT, CONDITION), "level": REAL, "where": REPORT_FILE, "make": _report_carries_it,
        "not_met": "the run's report does not carry it in found, not_settled or needs",
    },
    "tool_was_used": {
        "kinds": (TOOL,), "level": REAL, "where": TASK_FILE, "make": _tool_was_used,
        "not_met": "no command of the run that came back holds its mark: the tool was not used",
    },
    "it_came_back": {
        "kinds": (COMES_BACK,), "level": REAL, "where": REPORT_FILE, "make": _it_came_back,
        "not_met": "the run's report does not hold it under found",
    },
}


# -- rows and shares ------------------------------------------------------------------------------------------------


def _row(name: str, criterion: Mapping[str, str], place: _Place) -> dict[str, Any]:
    test = TESTS[name]
    row = {"test": name, "criterion": criterion["name"], "kind": criterion["kind"], "level": test["level"], "where": test["where"]}
    try:
        met, found, where, *seen = test["make"](criterion, place)
    except _NotMade as not_made:
        return {**row, "met": None, "found": None, "seen": [], "why_not": not_made.why}
    return {**row, "where": where or test["where"], "met": bool(met), "found": found, "seen": [] if met or not seen else list(seen[0])}


def _share(rows: list[dict]) -> dict[str, Any]:
    made = [row for row in rows if row["met"] is not None]
    met = sum(1 for row in made if row["met"])
    return {"met": met, "made": len(made), "share": met / len(made) if made else None}


def _result(criteria: list[dict], rows: list[dict], levels: tuple[str, ...]) -> dict[str, Any]:
    by_file: dict[str, list[str]] = {}
    for row in rows:
        if row["met"] is False:
            said = (
                f"The {row['kind']} criterion '{row['criterion']}': {TESTS[row['test']]['not_met']} ({row['found']})."
            )
            by_file.setdefault(row["where"], []).append(said)
    return {
        "criteria": criteria,
        "tests": rows,
        "share": _share(rows)["share"],
        "by_level": {level: _share([row for row in rows if row["level"] == level]) for level in levels},
        "by_criterion": {
            criterion["name"]: _share([row for row in rows if row["criterion"] == criterion["name"]]) for criterion in criteria
        },
        "by_file": by_file,
    }


def _rows(criteria: list[dict], levels: tuple[str, ...], place: _Place) -> list[dict]:
    return [
        _row(name, criterion, place)
        for criterion in criteria
        for name, test in TESTS.items()
        if test["level"] in levels and criterion["kind"] in test["kinds"]
    ]


def _given(message: Any) -> Any:
    return message.get("given") if isinstance(message, Mapping) else None


# -- the two functions ----------------------------------------------------------------------------------------------


def _file_readings(path: Path) -> dict[str, Any]:
    makers = {
        "goal": lambda: _constants_text(path, GOAL_FILE, ("GOAL", "RESULT")),
        "task": lambda: _task_words(path),
        "offers": lambda: _offers_names(path),
        "meaning": lambda: _constants_text(path, CREDIT_FILE, ("MEANING",)),
    }
    readings = {}
    for key, make in makers.items():
        try:
            readings[key] = make()
        except _NotMade as not_made:
            readings[key] = not_made
    return readings


# Where each tool that a line is planted in holds its text: under this key of what it returned.
_RETURNS_TEXT = {**dict.fromkeys(map(tool_key, TERMINAL_TOOLS), "output"), _READ: "text"}


def _only_the_line(goes: list, line: str) -> list:
    """The goes with every tool return cut to ``line`` alone (where a command printed it, a read held it or a search
    matched it) and the asks kept, so ``information_flow`` follows that one line."""
    cut = copy.deepcopy(goes)
    for entry in cut:
        for call in entry["calls"]:
            library, returned = tool_key(call.get("library")), call.get("returned")
            if library in _RETURNS_TEXT and isinstance(returned, dict):
                text = returned.get(_RETURNS_TEXT[library])
                returned[_RETURNS_TEXT[library]] = line if isinstance(text, str) and line in text else ""
            elif library == _SEARCH and isinstance(returned, dict):
                returned["matches"] = [match for match in _listed(returned.get("matches")) if isinstance(match, dict) and match.get("text") == line]
            elif library != _ASK:
                call.pop("returned", None)
    return cut


async def _scripted_readings(folder: EpisodeFolder, message: Any, criteria: list[dict], place: _Place) -> None:
    planted_for = {
        criterion["name"]: _PLANTED.format(number=number, words=criterion["words"])
        for number, criterion in enumerate((c for c in criteria if c["kind"] in (SUBJECT, CONDITION)), start=1)
    }
    makings = (("plain", None), ("planted", list(planted_for.values()))) if planted_for else (("plain", None),)
    place.lines = planted_for
    for which, planted in makings:
        try:
            setattr(place, which, await scripted_goes(folder, message, planted=planted))
        except (Exception, SystemExit) as exc:  # the folder's code let loose in scripted goes
            setattr(place, which, _NotMade(f"scripted goes could not be made: {type(exc).__name__}: {exc}"))
    for name, line in planted_for.items():
        try:
            goes = _made_goes(place, "planted")["goes"]
            place.flows[name] = await _in_time(lambda goes=goes, line=line: information_flow(folder, message, _only_the_line(goes, line)))
        except _NotMade as not_made:
            place.flows[name] = not_made
    try:
        outcomes = [entry["outcome"] for entry in _made_goes(place, "plain")["goes"]]
        asked = _listed(message.get("asked"))
        parts = folder.parts

        def report() -> Any:
            given = parts["read_from_parent"].read_from_parent(copy.deepcopy(message))
            summary = parts["internal_summary"].internal_summary(given, copy.deepcopy(outcomes))
            return parts["final_to_parent"].final_to_parent(summary, list(asked))

        place.scripted_report = await _in_time(report)
    except _NotMade as not_made:
        place.scripted_report = not_made
    # Only what a test not met saw is read from it, so it is made only when a planted line stopped on its way.
    if any(isinstance(flow, dict) and not flow["hops"]["whole_path"]["through"] for flow in place.flows.values()):
        try:
            planted = [entry["outcome"] for entry in _made_goes(place, "planted")["goes"]]
            place.planted_trail = await _in_time(lambda: _summaries_and_report(folder, message, planted))
        except _NotMade as not_made:
            place.planted_trail = not_made


def _summaries_and_report(folder: EpisodeFolder, message: Any, outcomes: list) -> tuple[list, Any]:
    """The summary after each go of a run, and the report made from the last, as the runner makes them."""
    parts, asked = folder.parts, _listed(message.get("asked"))
    given = parts["read_from_parent"].read_from_parent(copy.deepcopy(message))
    summaries = [
        parts["internal_summary"].internal_summary(copy.deepcopy(given), copy.deepcopy(outcomes[:k])) for k in range(1, len(outcomes) + 1)
    ]
    return summaries, parts["final_to_parent"].final_to_parent(copy.deepcopy(summaries[-1]), list(asked))


async def criteria_tests(path: Any, message: Any) -> dict[str, Any]:
    """The "files" and "scripted" criteria tests of the folder at ``path``, for ``message``, what a run of it is sent.

    Returns ``{"criteria", "tests", "share", "by_level", "by_criterion", "by_file"}``: the criteria of the message's
    "given" (``criteria_of``); one row per test of TESTS that applies to a criterion's kind, ``{"test", "criterion",
    "kind", "level", "where", "met", "found"}``, with ``"why_not"`` when it could not be made (``"met": None``); the
    share met of the tests made (None when none was); the same by level and by criterion as ``{"met", "made",
    "share"}``; and per file, a sentence for each test not met that the file is responsible for. The file tests read
    the folder's text and are made even for a folder that does not load. A message that hands no criterion gives no
    rows and a share of None.
    """
    criteria = criteria_of(_given(message))
    levels = (FILES, SCRIPTED)
    if not criteria:
        return _result([], [], levels)
    path = Path(path)
    place = _Place(texts=_file_readings(path))
    folder: Optional[EpisodeFolder] = None
    try:
        folder = await _in_time(lambda: load(path))
    except _NotMade as not_made:
        place.plain = place.planted = place.scripted_report = _NotMade(f"the folder does not load: {not_made.why}")
        place.flows = dict.fromkeys((c["name"] for c in criteria), place.plain)
    try:
        if folder is not None:
            await _scripted_readings(folder, message, criteria, place)
        return _result(criteria, _rows(criteria, levels, place), levels)
    finally:
        if folder is not None:
            release(folder)


def criteria_tests_of_real_run(path: Any, message: Any, goes: Any, report: Any) -> dict[str, Any]:
    """The "real" criteria tests of a run of the folder at ``path``: what its commands looked for, what its tools
    returned and what its report holds, against the criteria ``message`` handed it.

    ``goes`` are the run's goes as the runner hands them to a parent, ``report`` its report (or None). Nothing of the
    folder is run or read: the run alone shows these, so ``path`` only names whose run it was. Returns what
    ``criteria_tests`` returns, for the level "real".
    """
    criteria = criteria_of(_given(message))
    levels = (REAL,)
    place = _Place(goes=[entry for entry in _listed(goes) if isinstance(entry, Mapping)], report=report)
    return _result(criteria, _rows(criteria, levels, place), levels)
