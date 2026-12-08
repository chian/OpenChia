"""What the root's model is shown at a go, built from the summary: what its next choice needs, and no more.

Every message passes along all that is useful to steering and nothing that is not, and this is the root's message
to itself. However much the model could take, the root is shown, always whole: the task statement; its claims, its
limits with what is left, and its truths; each claim's sheet in compact form (each column's pieces, knowing, latest
piece and what one more piece would add; the claim's knowing, moving, counts, moving_counted, gap, and where it
stands beside its without_work and target, and each forecast its trial has answered), each claim with what it is
about and its conditions; its situation, each item with what it is, how it is used and how many times it was, what
it can show for each claim, covers and leaves out, and for one seen in what a command printed, that go, its
command and the file keeping its whole output; its credit, and how many goes and seconds since it last rose;
its work by hand with how many goes, how many added credit, what they added and what one more is expected to add,
and what a way never tried still holds; each way of learning with its uses, what they added, what one more use is
expected to add and would cost, its uses left and whether it is open, with the time left, the "design" line marked
"estimate_only" while it holds the root's own estimate and no Episode has been designed, and the "refine" line
naming the Episode that stands to gain most from one; the sheet of what the Episodes built are worth; and its last
go's outcome
(each long text cut to the longest the model takes in one piece, as everywhere). Recent: the latest KEPT_WHOLE
carried-out commands with what they printed, a long output cut where the cut says which file holds it whole and
that a command over it prints any part. Everything older is one line each: a go (its number, its choice, the start
of its command, its exit code, what it spent, which claims were entered from it, and the file its output is kept in
with its size), a task score (its claim, value, range, test, way and go), and a built Episode (what it was built
around, its needs, how many times it ran, how many of its design's checks passed of how many with why each other
did not, for each element how many principles are followed and violations found, each question answered against the
folder with what is wrong and never a quoted line, the share of each level of its design's tests (static, scripted,
real) and what the latest short real run its design made of it showed, and its latest run: what it found and what it could not settle,
as they came, each long text cut, what it says it needs, the task scores it brought and the file its whole report is
kept in; how that run ended, by its own stop or the time given, with its goes, its seconds, the
last go that gained and the share of its time after it; once refined, the weights the root gave, the settings
changed, where its rule stopped and now stops, the credit kept and the time saved, the refining Episode's credit
and what it found relevant about the Episode; and what its design and its refines are worth to the credit). The
folder of those files stands once, under "saved_in". So an older go costs one
line of the view, whatever it carried, and the root reads more of it with a command when it needs it.

Behind that stand what was built for a request refused: what is left out after something in front of the model
service refused a request for what it carried, and, when even this view is longer than the size it is to be brought
under, the shortenings of task_shorter.py; and how a refusal as too long is told and what size the next view is
brought under. It also holds what one go has in hand and the reads of the summary and the built folders the view is
made from, which the admitters and ``go`` read too. Nothing here asks the model or carries a choice out.
"""

from __future__ import annotations

import copy
import json
import math
import os
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

from gpal.episodic_workflow.episode_support import library_entries
from gpal.episodic_workflow.episode_support.episode_graders_questions import PRINCIPLE
from gpal.episodic_workflow.episode_support.model_asking import RefusedByFirewall, RequestRefused
from method_loop.episode_folder import EpisodeFolderError, loaded

from . import credit as root_credit
from . import yield_estimator
from .messages.internal_summary import LEFT_OUT_GOES, OWN_STOP, PARTS_ADDED, REFUSED, REFUSED_GOES, TIME_GIVEN, limits_left
from .messages.msg_to_child import BUILT_AROUND, DESIGN_CHILD, NEEDS, OWN_CHILDREN, REFINE_CHILD, SEEN_IN
from .task_shorter import applied, said_shorter, shortenings
from .task_saved import SAVED, report_place, report_text
from .task_words import KEPT_WHOLE, NOT_SHOWN, ROOT, RUN_COMMAND, WHOLE

# Where an outcome holds the size the next go's view is brought under, once a refusal of the model service has made
# it smaller than the setting.
VIEW_CHARS = "view_chars"
# The share of what was sent that the view is brought under from the go after the service refused it as too long.
SMALLER = 0.5
# The parts of an outcome that are code's bookkeeping, left out of "last" where the model is shown it.
BOOKKEEPING = ("started", VIEW_CHARS)
# How long a text of an older thing is kept, where it is kept short; and the start of a command in a go's line.
SHORT, COMMAND_START = 300, 120
# How long a question answered against a designed folder is kept, with what is wrong: the longest question of the
# graders and a sentence of why.
AGAINST_SHOWN = 500
# What the root is shown of each column of a claim's sheet, of the sheet itself, of an item of its situation, and of
# what one more use of a way is expected to add.
COLUMN_SHOWN = ("pieces", "knowing", "latest", "a_new_piece_adds")
SHEET_SHOWN = ("told_by", "left_out", "knowing", "moving", "counts", "moving_counted", "gap", "stands_at", "without_work", "target")
ITEM_SHOWN = ("name", "kind", "what", "how", "mark", "spends", "uses")
# What the root is shown, beside an item, of what it can show for each claim, what it covers and what it leaves out.
ITEM_PARTS_SHOWN = (root_credit.CAN_SHOW, root_credit.COVERS, root_credit.LEAVES_OUT)
# What the root is shown of an item's "seen_in", when code kept the command with it: the go, the command and the file
# that keeps its whole output with its size, so the root goes back to the same place; the words it copied, it wrote.
SEEN_SHOWN = ("go", "command", "file", "chars")
ONE_MORE = ("expected_gain", "upper", "cost", "uses_left", "open", "seconds_per_use")
# Where the "design" line says, while no Episode has been designed, that what it expects is the root's own estimate.
ESTIMATE_ONLY = "estimate_only"
ESTIMATE_SAID = "your own estimate from when you named your claims ({how_hard}); no Episode has been designed yet"
# How a built Episode's last run ended, in the root's words, by the system's.
ENDED_BY = {OWN_STOP: "its own stop", TIME_GIVEN: "the time given"}
# What the root is shown of a refine's replay: where the rule stopped before and stops now, what that keeps and saves.
REPLAY_SHOWN = {"began_from_stops_at": "stopped_at", "now_stops_at": "now_stops_at", "kept": "kept", "time_saved": "time_saved"}


# -- what one go has in hand --------------------------------------------------


@dataclass(frozen=True)
class _GoContext:
    """What one go has in hand: the summary, the tools bound by name, the children, the folders built so far, and
    the seconds from the start of the run's first go to the start of this one."""

    summary: dict[str, Any]
    tools: dict[str, Callable[..., Any]]
    children: Any
    built: dict[str, dict[str, Any]]
    at: float


def _commissionable(name: str, path: Path) -> dict[str, Any]:
    """What can be commissioned of one built Episode, read from its folder.

    The folder is loaded only for this and released at once, so a long run does
    not pile up a load of every built folder at every go.
    """

    try:
        with loaded(path) as folder:
            reader = folder.parts["read_from_parent"]
            return {
                "episode": name,
                "loads": True,
                "goal": folder.parts["goal"].GOAL,
                "result": folder.parts["goal"].RESULT,
                "accepts": dict(reader.ACCEPTS),
                "required": list(reader.REQUIRED),
                "offers": dict(folder.parts["final_to_parent"].OFFERS),
            }
    except EpisodeFolderError as error:
        return {"episode": name, "loads": False, "problems": list(error.problems)}


def _built(summary: dict[str, Any], children: Any) -> dict[str, dict[str, Any]]:
    """Each Episode folder a design go of this root wrote, by name, with what can be commissioned of it.

    A folder in children.folder that no design go reported, as one left by a
    go cut short before the record was continued, keeps its name taken and is not offered.
    """

    found = {}
    for name in children.names():
        path = Path(children.folder) / name
        if name in summary["episodes"] and path.is_dir():
            found[name] = _commissionable(name, path)
    return found


def _has_run(summary: dict[str, Any], name: Any) -> bool:
    episode = summary["episodes"].get(name) if isinstance(name, str) else None
    return bool(episode) and episode.get("last_run") is not None


def _last_goes(children: Any, name: str) -> list[dict[str, Any]] | None:
    """The goes of the Episode's last run, or None when the system holds no run of it for this run of the root."""

    try:
        return children.goes(name)
    except LookupError:
        return None


def _facts(name: str, commissionable: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    """What can be commissioned of one built Episode, with what it was built around, whether it has never run, and
    how many goes its last run made when it has run."""

    episode = context.summary["episodes"].get(name, {})
    ran = _has_run(context.summary, name)
    facts = {**commissionable, BUILT_AROUND: list(episode.get(BUILT_AROUND, [])), "never_run": not ran}
    goes = _last_goes(context.children, name) if ran else None
    if goes is None or not commissionable["loads"]:
        return facts
    return {**facts, "goes_in_last_run": len(goes)}


def _cut_off_here(summary: dict[str, Any]) -> list[dict[str, Any]]:
    """The commands earlier attempts at this go began that never came back with a return, each {"command"}, with "raised" when it raised.

    The system lists every call of those attempts that never came back, and
    each that raised a failure that stopped the run; an ask of the model that
    never came back gave nothing and changed nothing, so only a command, which
    may have been carried out, bears on the next choice.
    """

    cut = []
    for call in summary.get("interrupted", ()):
        if call["tool"] == RUN_COMMAND:
            entry = {"command": call["arguments"]["command"]}
            if "raised" in call:
                entry["raised"] = call["raised"]
            cut.append(entry)
    return cut


def _cut_off(summary: dict[str, Any]) -> list[dict[str, Any]]:
    """Every cut-off command the root has not yet dealt with: those its summary keeps from earlier goes, then this go's own."""

    kept = list(summary.get("cut_off", ()))
    listed = {entry["command"] for entry in kept}
    return kept + [entry for entry in _cut_off_here(summary) if entry["command"] not in listed]


def _unseen(value: Any, hidden: tuple[str, ...]) -> Any:
    """The value with the directory where Episode folders are written taken out of every text, and any entry that is only it left out.

    Every Episode acts in the run's working folder; a path to that directory,
    seen and handed on, would send a built Episode to work in the wrong place.
    """

    if isinstance(value, str):
        for folder in hidden:
            value = value.replace(folder + os.sep, "").replace(folder, "")
        return value
    if isinstance(value, dict):
        return {key: _unseen(item, hidden) for key, item in value.items() if item not in hidden}
    if isinstance(value, list):
        return [_unseen(item, hidden) for item in value]
    return value


def _trimmed(value: Any, text: Any) -> Any:
    """Every text in the value as asked to be seen: whole, or its first and last characters."""

    if text == WHOLE:
        return value
    if isinstance(value, str):
        first, last = text["first"], text["last"]
        if len(value) <= first + last:
            return value
        end = value[len(value) - last :] if last else ""
        return f"{value[:first]}[... {len(value) - first - last} characters left out ...]{end}"
    if isinstance(value, dict):
        return {key: _trimmed(item, text) for key, item in value.items()}
    if isinstance(value, list):
        return [_trimmed(item, text) for item in value]
    return value


def _within_reach(value: Any, longest: int | None) -> Any:
    """The value with every text cut to ``longest``, the longest the model takes in one piece, its first and last parts kept."""

    if longest is None:
        return value
    return _trimmed(value, {"first": longest // 2, "last": longest - longest // 2})


# -- what the yield estimator expects, as of now------------------------------------------------


def as_of_now(record: list[dict[str, Any]], at: float) -> list[dict[str, Any]]:
    """The stop rule's record with this go added as begun at ``at``: a go that has done nothing, no observation, whose
    one part the estimator reads is its time. The credit is where the root stands, the last go's credit after."""

    standing = record[-1]["credit_after"] if record else root_credit.credit({"claims": [], "rows": [], "truths": []})
    return [*record, {"go": len(record) + 1, "credit_before": standing, "credit_after": standing, "outcome": {"at": at}}]


def _forecast(context: _GoContext) -> dict[str, Any]:
    """Each way of learning with its uses, what they added and the seconds they took, and what one more use of it is
    forecast to add and to cost, its uses left and whether it is open; and the time left: the estimator's own fit of
    the stop rule's record as of now."""

    record = as_of_now(context.summary["record"], context.at)
    fitted = yield_estimator.fit(copy.deepcopy(record), copy.deepcopy(yield_estimator.SETTINGS))
    took = yield_estimator.seconds_taken([entry["outcome"] for entry in record])
    ways = {}
    for way, so_far in context.summary["ways"].items():
        one_more = fitted["ways"].get(way)
        ways[way] = {
            "uses": so_far["uses"],
            "added": so_far["credit_added"],
            "seconds": math.fsum(took[way]),
            "one_more": None if one_more is None else {part: one_more[part] for part in ONE_MORE},
        }
        # The refine line names the built Episode that stands to gain most from one.
        if one_more is not None and one_more.get("episode"):
            ways[way]["one_more"]["episode"] = one_more["episode"]
    # Until an Episode has been designed, what the "design" line expects is only the root's own estimate, and it is
    # told so.
    design = ways[yield_estimator.DESIGN]
    if not design["uses"] and design["one_more"]["expected_gain"] is not None:
        design["one_more"][ESTIMATE_ONLY] = ESTIMATE_SAID.format(how_hard=context.summary[yield_estimator.HOW_HARD])
    hand = fitted[yield_estimator.BY_HAND]
    by_hand = {
        "goes": hand["uses"],
        "goes_that_added_credit": hand["added_credit"],
        "added": hand["credit_added"],
        "expected_gain": hand["expected_gain"],
        "upper": hand["upper"],
    }
    return {
        "credit": record[-1]["credit_after"],
        "since_credit_rose": yield_estimator.since_credit_rose(record),
        "by_hand": by_hand,
        # What an open way never tried is still taken to hold: worn down by end goes and by attempts of other ways
        # that added nothing, never by work by hand.
        "untried_holds": fitted.get("untried_upper"),
        "ways": ways,
        "time_left": fitted["time_left"],
    }


# -- leaving out what a refused request carried ---------------------------------

HAVE_IT_AGAIN = "carry out a command that prints it again; what you wrote yourself, say in other words"
SEE_DESIGN_AGAIN = "a design revising it is checked, graded and shown whole"


def not_shown(go: int, again: str = HAVE_IT_AGAIN) -> str:
    """The line that stands in place of what ``go`` added."""

    return (
        f"what go {go} added is not shown here: the model service refused a request that carried it. What go {go} "
        f"did still happened and is whole in the record. To have what is needed of it again, {again}."
    )


def _step_left_out(step: dict[str, Any]) -> dict[str, Any]:
    """A carried-out step without its command and output: what it asked, spent and exited with stay."""

    kept = {part: step[part] for part in ("go", "exit_code", "truth", "spends", "spent") if part in step}
    return {**kept, NOT_SHOWN: not_shown(step["go"])}


def _facts_left_out(facts: dict[str, Any], go: int) -> dict[str, Any]:
    """What can be commissioned of a built Episode whose design is left out: only the names of its pieces."""

    kept = {part: facts[part] for part in ("episode", "loads", "required", BUILT_AROUND, "never_run", "goes_in_last_run") if part in facts}
    for part in ("accepts", "offers"):
        if part in facts:
            kept[part] = sorted(facts[part])
    again = f"{SEE_DESIGN_AGAIN}; its goal, its result and what each of its pieces means are not shown, only their names"
    return {**kept, NOT_SHOWN: not_shown(go, again)}


def _built_shown(context: _GoContext) -> list[dict[str, Any]]:
    """What can be commissioned of each built Episode, as the root is shown it."""

    left = set(context.summary[LEFT_OUT_GOES])
    brought = context.summary["brought_by"]["episodes"]
    shown = []
    for name, commissionable in context.built.items():
        facts = _facts(name, commissionable, context)
        go = brought.get(name, {}).get("design")
        shown.append(_facts_left_out(facts, go) if go in left else facts)
    return shown


def next_left_out(summary: dict[str, Any]) -> int | None:
    """The go to leave out when this go's ask is refused: the latest earlier go not yet left out whose own ask was
    not refused (such a go added nothing); None when there is none."""

    this = len(summary["record"]) + 1
    passed = set(summary[LEFT_OUT_GOES]) | set(summary[REFUSED_GOES])
    return next((go for go in range(this - 1, 0, -1) if go not in passed), None)


def _refused_in_front(refusal: RefusedByFirewall, summary: dict[str, Any]) -> dict[str, Any]:
    """A go that did nothing because what the root was to be shown was refused in front of the model service, with
    the goes left out from now on; with no go left to leave out, the root's run fails."""

    go = next_left_out(summary)
    if go is None:
        raise RefusedByFirewall(
            f"{refusal} Every go before this one is already left out of what the root is shown, or added nothing to "
            "it, so the model service refuses the root's request with nothing left to leave out."
        ) from refusal
    return {
        "nothing_done": True,
        REFUSED: (
            f"what you were to be shown at this go was refused: {refusal} So you were not asked and nothing was done. "
            f"From the next go on, what go {go} added is not shown, each place saying so; what it did still happened "
            "and is whole in the record."
        ),
        LEFT_OUT_GOES: sorted({*summary[LEFT_OUT_GOES], go}),
    }


# -- the compact parts of what the root is shown --------------------------------


def _short(text: Any, longest: int = SHORT) -> str:
    """A text, or a value written as JSON, kept to its first ``longest`` characters, saying how many more there are."""

    said = text if isinstance(text, str) else json.dumps(text)
    said = " ".join(said.split())
    return said if len(said) <= longest else f"{said[:longest]}[... {len(said) - longest} more characters]"


def _sheet_shown(sheet: dict[str, Any]) -> dict[str, Any]:
    """A claim's sheet with what steering needs of it: each column's pieces, knowing, latest piece and what one more
    piece would add, and the claim's knowing, moving, counts, moving_counted, gap and where it stands."""

    columns = {way: {part: column[part] for part in COLUMN_SHOWN} for way, column in sheet["columns"].items()}
    return {"columns": columns, **{part: sheet[part] for part in SHEET_SHOWN}}


def _item_shown(item: dict[str, Any]) -> dict[str, Any]:
    """An item of the situation as the root is shown it: ITEM_SHOWN, what it can show for each claim, covers and leaves
    out when it holds them, and, when code kept the command it was seen in, SEEN_SHOWN of its "seen_in"."""

    shown = {part: item[part] for part in ITEM_SHOWN} | {part: item[part] for part in ITEM_PARTS_SHOWN if item.get(part)}
    seen = item.get(SEEN_IN)
    if isinstance(seen, dict) and "command" in seen:
        shown[SEEN_IN] = {part: seen[part] for part in SEEN_SHOWN if part in seen}
    return shown


def _row_line(row: dict[str, Any]) -> str:
    """A task score as one line: its claim, value, range, test, way and go, and the Episode and run it came by."""

    ranged = f" [{row['lower']:.4g}, {row['upper']:.4g}]" if row.get("lower") is not None and row.get("upper") is not None else ""
    value = row["value"] if not isinstance(row["value"], float) else float(f"{row['value']:.6g}")
    came = "" if row.get("episode") == ROOT else f" of {row.get('episode')} run {row.get('run')}"
    truth = f", from {row['truth']}" if row.get("truth") else ""
    certain = f", certainty {row['certainty']:.3g}" if isinstance(row.get("certainty"), (int, float)) else ""
    graded = f", graded by {row['graded_by']}" if row.get("graded_by") else ""
    return f"{row['claim']} {value}{ranged}, {row.get('test')}{certain}{graded}, {row.get('way')}{truth}, go {row.get('go')}{came}"


def _command_start(command: str) -> str:
    said = " ".join(command.split())
    return repr(said if len(said) <= COMMAND_START else f"{said[:COMMAND_START]}...")


def _carried_line(outcome: dict[str, Any], entered: list[str], left: bool) -> str:
    if "held_back" in outcome:
        return "carry_out held back, since it may already have run in a go that was cut off"
    command = "" if left else f" {_command_start(outcome['command'])}"
    asked = f", asked {outcome['truth']}" if outcome.get("truth") else ""
    spent = f", spent {outcome['spent']} of {outcome['spends']['limit']}" if outcome.get("spent") else ""
    first = f", first use of {', '.join(outcome['first_use_of'])}" if outcome.get("first_use_of") else ""
    claims = f"; entered for {', '.join(dict.fromkeys(entered))}" if entered else ""
    return f"carry_out{command} exited {outcome.get('exit_code')}{asked}{spent}{first}{claims}{_output_at(outcome)}"


def _output_at(outcome: dict[str, Any]) -> str:
    """Where a carried-out command's whole output is kept, by its file in the folder shown under "saved_in", and its size."""

    saved = outcome.get(SAVED)
    return f"; output {saved['chars']} characters in {Path(saved['path']).name}" if isinstance(saved, dict) else ""


def _enter_line(outcome: dict[str, Any]) -> str:
    claims = ", ".join(dict.fromkeys(row["claim"] for row in outcome.get("rows", ())))
    written = f", {len(outcome['written'])} written" if outcome.get("written") else ""
    return f"enter from go {outcome.get('from_go')}, {outcome.get('way')}: {len(outcome.get('rows', ()))} rows{' for ' + claims if claims else ''}{written}"


def _design_line(outcome: dict[str, Any]) -> str:
    entries = outcome.get("commissioned", ())
    request = entries[0]["request"] if entries else {}
    around = f", built around {', '.join(request[BUILT_AROUND])}" if request.get(BUILT_AROUND) else ""
    revise = f", revising {request['revise']}" if request.get("revise") else ""
    failed = ", its design failed" if any("failed" in entry for entry in entries) else ""
    return f"design {outcome.get('episode')}{revise}{around}{failed}"


def _run_line(outcome: dict[str, Any]) -> str:
    said = [f"{entry['child']}{' (failed)' if 'failed' in entry else ''}" for entry in outcome.get("commissioned", ())]
    return f"run {', '.join(said)}"


def _refine_line(outcome: dict[str, Any]) -> str:
    weights = ", ".join(f"{name} {weight}" for name, weight in (outcome.get("refine_for") or {}).items())
    failed = ", it failed" if any("failed" in entry for entry in outcome.get("commissioned", ())) else ""
    return f"refine {outcome.get('episode')} for {weights}{failed}"


def _note_line(outcome: dict[str, Any]) -> str:
    noted = ", ".join(item["name"] for item in outcome.get("noted", ()))
    added = ", ".join(each["name"] for each in outcome.get(PARTS_ADDED, ()))
    refused = ", ".join(each["name"] for each in outcome.get("not_noted", ()))
    return f"note: sussed out {noted}" + (f"; parts added to {added}" if added else "") + (f"; not taken {refused}" if refused else "")


# How a go of each choice is shown as one line, from its outcome and the claims entered from it.
LINE_OF: dict[str, Callable[[dict[str, Any], list[str], bool], str]] = {
    "name_claims": lambda outcome, entered, left: "name_claims" + (" (already fixed)" if outcome.get("already_fixed") else ""),
    "note": lambda outcome, entered, left: _note_line(outcome),
    "read_task": lambda outcome, entered, left: "read_task",
    "design": lambda outcome, entered, left: _design_line(outcome),
    "run": lambda outcome, entered, left: _run_line(outcome),
    "refine": lambda outcome, entered, left: _refine_line(outcome),
    "carry_out": _carried_line,
    "enter": lambda outcome, entered, left: _enter_line(outcome),
    "look_inside": lambda outcome, entered, left: f"look_inside {outcome.get('episode')}",
    "end": lambda outcome, entered, left: "end",
}


def _go_line(number: int, outcome: dict[str, Any], entered: list[str], left: bool) -> str:
    """One go as one line: its number and choice, and for a step its command's start, exit code, what it asked and
    spent and the claims entered from it; a go whose content is left out says so in place of its text."""

    choice = outcome.get("choice")
    if choice in LINE_OF:
        line = f"go {number}: {LINE_OF[choice](outcome, entered, left)}"
    else:
        why = next((part for part in ("rejected", "too_long", REFUSED) if part in outcome), None)
        line = f"go {number}: nothing done" + (f" ({why})" if why else "")
    return f"{line}; {not_shown(number)}" if left else line


def _go_lines(summary: dict[str, Any], left: set[int]) -> list[str]:
    """Every go before the last as one line, oldest first."""

    outcomes = summary["outcomes"]
    entered: dict[int, list[str]] = {}
    for outcome in outcomes:
        if outcome.get("choice") == "enter":
            entered.setdefault(outcome.get("from_go"), []).extend(row["claim"] for row in outcome.get("rows", ()))
    return [_go_line(number, outcome, entered.get(number, []), number in left) for number, outcome in enumerate(outcomes[:-1], start=1)]


def _counted(sheet: dict[str, Any]) -> str:
    """An element's sheet in one line: how many principles the folder follows and how many violations were found."""

    if sheet.get("failed") is not None:
        return "not judged: its grader's answer could not be used, so its column is left out of the design's credit"
    principles, violations = sheet.get("principles") or {}, sheet.get("violations") or {}
    return (
        f"{principles.get('followed')} of {principles.get('of')} principles followed, "
        f"{violations.get('found')} of {violations.get('of')} violations found"
    )


def _against(element: str, each: dict[str, Any]) -> str:
    """A question answered against the folder, with what is wrong: never the lines it quoted."""

    if each.get("kind") == PRINCIPLE:
        wrong = "not followed" if each.get("answer") == "no" else "answered yes, but the lines it quoted are not in the folder"
    else:
        wrong = "found"
    return _short(f"{element}: {each.get('question')} {wrong}: {each.get('why')}", AGAINST_SHOWN)


def _design_shown(design: Any) -> Any:
    """A design as steering needs it: how many checks passed of how many and each check not passed with why; for each
    element how many principles are followed and how many violations were found; and each question answered against
    the folder with what is wrong. Not the questions answered its way, no quoted line, and no number of the design's
    own; whether the Episode has run, and what it was built around, stand beside it."""

    if not isinstance(design, dict):
        return design
    if "failed" in design:
        return {"failed": _short(design["failed"])}
    shown: dict[str, Any] = {}
    checks = design.get("checks")
    if isinstance(checks, dict):
        passed = [name for name, seen in checks.items() if isinstance(seen, dict) and seen.get("passed")]
        shown["checks_passed"] = f"{len(passed)} of {len(checks)}"
        not_passed = {
            name: _short(seen.get("reason") if isinstance(seen, dict) else seen) for name, seen in checks.items() if name not in passed
        }
        if not_passed:
            shown["not_passed"] = not_passed
    sheets = {element: sheet for element, sheet in (design.get("sheets") or {}).items() if isinstance(sheet, dict)}
    if sheets:
        shown["elements"] = {element: _counted(sheet) for element, sheet in sheets.items()}
        against = [
            _against(element, each)
            for element, sheet in sheets.items()
            for each in sheet.get("questions") or ()
            if isinstance(each, dict) and not each.get("counts")
        ]
        if against:
            shown["against"] = against
    tests = design.get("tests")
    if isinstance(tests, dict):
        shown["tests"] = _tests_shown(tests)
    return shown


# How a level of a design's tests is shown when none of its tests was made.
LEVEL_NOT_MADE = "not made"


def _tests_shown(tests: dict[str, Any]) -> list[str]:
    """A design's tests in a few lines: the share of each level, then what the latest real run the design made of the
    folder showed, by file, or that none was made."""

    levels = tests.get("levels") or {}
    lines = [", ".join(f"{level} {LEVEL_NOT_MADE if share is None else f'{share:.2f}'}" for level, share in levels.items())]
    real = tests.get("real_run")
    if not isinstance(real, dict):
        return [*lines, "no real run of it was made while it was designed"]
    if "failed" in real:
        return [*lines, _short(f"its real run failed: {real['failed']}")]
    ended = ENDED_BY.get(real.get("ended_by"), real.get("ended_by"))
    lines.append(f"its real run made {real.get('goes')} goes and ended by {ended}, {real.get('changes_since')} changes before the design ended")
    return [*lines, *(_short(f"{file}: {sentence}") for file, sentences in (real.get("by_file") or {}).items() for sentence in sentences)]


def _report_shown(last: dict[str, Any], rows: list[str], place: Path | None) -> dict[str, Any]:
    """A built Episode's latest run as steering needs it: what it found and what it could not settle, as they came,
    each long text cut, what it says it needs, the task scores it brought, and where the whole report is kept with its
    size; or how it failed."""

    if "failed" in last:
        return {"failed": _short(last["failed"])}
    shown: dict[str, Any] = {"found": {piece: _short(value) for piece, value in last["found"].items()}}
    if last["not_settled"]:
        shown["not_settled"] = {piece: _short(why) for piece, why in last["not_settled"].items()}
    if last["needs"]:
        shown["it_needs"] = [_short(f"{need.get('what')}: {need.get('why')}") if isinstance(need, dict) else _short(need) for need in last["needs"]]
    shown["task_scores"] = rows
    if place is not None:
        shown["whole_report"] = f"{place.name}, {len(report_text(last))} characters"
    return shown


def _ended_shown(last: dict[str, Any]) -> dict[str, Any] | None:
    """How a built Episode's last run ended, in a few numbers: by its own stop or the time given, its goes and
    seconds, the last go that gained, and the share of its time after that go; None for a run that failed."""

    stopped = last.get(yield_estimator.STOPPED)
    if stopped is None:
        return None
    return {"by": ENDED_BY.get(last.get("ended_by"), last.get("ended_by")), **stopped}


def _refined_shown(refine: dict[str, Any]) -> dict[str, Any]:
    """A built Episode's latest refine, in a few numbers: the weights the root gave, the settings changed, where its
    rule stopped the run replayed and where it now stops, the credit kept and the time saved, the refining Episode's
    own credit, and anything relevant it reported about the Episode; or how it failed, or why nothing was taken."""

    shown: dict[str, Any] = {"go": refine["go"], "refine_for": refine["refine_for"]}
    if "failed" in refine:
        return {**shown, "failed": _short(refine["failed"])}
    found, not_settled = refine["found"], refine["not_settled"]
    settings = found.get("settings")
    if isinstance(settings, dict):
        shown["changed"] = settings.get("changed")
    elif "settings" in not_settled:
        shown["nothing_taken"] = _short(not_settled["settings"])
    replay = found.get("replay")
    if isinstance(replay, dict):
        shown.update({said: replay.get(part) for part, said in REPLAY_SHOWN.items()})
    shown["credit"] = refine["credit"]
    if found.get("about_the_episode"):
        shown["about_the_episode"] = [_short(f"{each.get('what')}: {each.get('evidence')}") for each in found["about_the_episode"]]
    return shown


def _episodes_shown(summary: dict[str, Any], left: set[int], saved_in: Path) -> dict[str, Any]:
    """Each built Episode as one entry: what it was built around, its needs by name, how many times it ran,
    its design and its latest report as steering needs them, how its last run ended, its latest refine, and what its
    design and its refines are worth to the credit; what a left-out go brought says so in its place."""

    brought = summary["brought_by"]["episodes"]
    worth = {episode["name"]: episode for episode in summary["built"]}
    shown = {}
    for name, episode in summary["episodes"].items():
        by = brought.get(name, {})
        entry: dict[str, Any] = {BUILT_AROUND: episode.get(BUILT_AROUND, []), "runs": episode["runs"], "never_run": episode["runs"] == 0}
        if episode.get(NEEDS):
            entry[NEEDS] = [f"{need['name']}{' (for ' + need['claim'] + ')' if need.get('claim') else ''}" for need in episode[NEEDS]]
        design = _design_shown(episode["design"])
        if by.get("design") in left and isinstance(design, dict):
            kept = {"failed": True} if "failed" in design else {part: design[part] for part in ("checks_passed", "elements") if part in design}
            design = {**kept, NOT_SHOWN: not_shown(by["design"], SEE_DESIGN_AGAIN)}
        entry["design"] = design
        last = episode["last_run"]
        if last is not None:
            if by.get("last_run") in left:
                entry["last_run"] = {NOT_SHOWN: not_shown(by["last_run"])}
            else:
                rows = [_row_line(row) for row in summary["rows"] if row.get("episode") == name and row.get("run") == episode["runs"]]
                entry["last_run"] = _report_shown(last, rows, report_place(saved_in, by["last_run"], name) if "failed" not in last else None)
            ended = _ended_shown(last)
            if ended is not None:
                entry["last_run_ended"] = ended
        if episode["refines"]:
            refined = by.get("refine") in left
            entry["refined"] = {NOT_SHOWN: not_shown(by["refine"])} if refined else _refined_shown(episode["refines"][-1])
        if name in worth:
            entry["worth"] = {part: worth[name][part] for part in ("designed", "refined")}
        shown[name] = entry
    return shown


# Where the last go's design is shown, in its place under "last".
DESIGN_STANDS = 'shown under "episodes", "{name}"'
RUN_STANDS = 'shown under "episodes", "{name}", "last_run"'
REFINE_STANDS = 'shown under "episodes", "{name}", "refined"'


def _commissioned_shown(entry: dict[str, Any], outcome: dict[str, Any]) -> dict[str, Any]:
    """What came of one child the last go commissioned, as steering needs it: where its design, its refine or its
    report is shown."""

    shown: dict[str, Any] = {"child": entry["child"]}
    request = entry.get("request")
    if isinstance(request, dict):
        shown["request"] = {key: _short(value) for key, value in request.items()}
    if "failed" in entry:
        return {**shown, "failed": entry["failed"]}
    taken = entry["taken"]
    if entry["child"] == DESIGN_CHILD:
        # The design stands under "episodes", as steering needs it, from this go on; it is not said twice.
        return {**shown, "design": DESIGN_STANDS.format(name=taken["found"].get("episode"))}
    if entry["child"] == REFINE_CHILD:
        # Of the request, what the root gave: the run and message code added for refine_child steer nothing here.
        given = {part: request[part] for part in ("episode", "refine_for") if isinstance(request, dict) and part in request}
        return {**shown, "request": given, "refine": REFINE_STANDS.format(name=outcome.get("episode"))}
    # The report stands under "episodes" as the Episode's latest, from this go on; it is not said twice.
    return {**shown, "report": RUN_STANDS.format(name=entry["child"])}


def _last_shown(summary: dict[str, Any], left: set[int]) -> Any:
    """The last go's outcome whole but for code's bookkeeping and the output it saved (the latest carried-out
    commands show it), a child's report standing as steering needs it."""

    last = summary["last"]
    if last is None:
        return None
    shown = {key: value for key, value in last.items() if key not in BOOKKEEPING}
    if last.get("choice") == "carry_out" and "output" in last:
        shown["output"] = f'shown under "carried_out", go {len(summary["outcomes"])}'
    if "commissioned" in last:
        shown["commissioned"] = [_commissioned_shown(entry, last) for entry in last["commissioned"]]
    return shown


def _cut_off_shown(summary: dict[str, Any], left: set[int]) -> list[dict[str, Any]]:
    return [{"go": entry["go"], NOT_SHOWN: not_shown(entry["go"])} if entry.get("go") in left else entry for entry in _cut_off(summary)]


def library_facts(summary: dict[str, Any]) -> dict[str, Any]:
    """The plain facts about what the root holds that the library's entries are tested against
    (``library_entries.FACTS``), so that an entry is shown on the go after the thing it bears on and on no other.
    Nothing is read from what a command printed."""

    rows, last = summary["rows"], summary["last"] or {}
    singles: dict[str, int] = {}
    if last.get("choice") == "enter":
        added = {row["claim"] for row in last.get("rows", ()) if row.get("test") == "single_measurement"}
        for claim in sorted(added):
            singles[claim] = sum(1 for row in rows if row["claim"] == claim and row.get("test") == "single_measurement")
    unused = []
    for entry in last.get("commissioned", ()):
        taken = entry.get("taken")
        if entry["child"] in OWN_CHILDREN or not isinstance(taken, dict):
            continue
        # Numbers not taken that stood together in one list: a result of several measurements.
        together: dict[str, int] = {}
        for written in taken.get("written") or ():
            if written.get("counted_once"):
                continue
            where = re.sub(r"\[\d+\]$", "", str(written.get("where", "")))
            together[where] = together.get(where, 0) + 1
        most = max(together.values(), default=0)
        if most >= 2:
            unused.append({"episode": entry["child"], "numbers": most})
    shares = [
        claim["name"] for claim in summary["claims"] if all(0.0 <= float(claim[end]) <= 1.0 for end in ("without_work", "target"))
    ]
    used = sorted({row["test"] for row in rows if row.get("episode") == ROOT and row.get("test")})
    return {"last_enter_singles": singles, "last_report_unused": unused, "share_claims": shares, "used": used}


# What a long output of a command the root carried out says where it is cut.
OUTPUT_CUT = (
    "[... {left} characters left out here; the whole output, {chars} characters, is in {path}: a command over that "
    "file, such as grep -n 'word' or sed -n '120,180p', prints any part of it ...]"
)


def _output_cut(step: dict[str, Any], longest: int | None) -> dict[str, Any]:
    """A carried-out step with its output cut to ``longest``, its first and last parts kept, the cut saying where the
    whole output is kept and how a command prints any part of it."""

    output, saved = step.get("output"), step.get(SAVED)
    if longest is None or not isinstance(output, str) or len(output) <= longest or not isinstance(saved, dict):
        return step
    first, last = longest // 2, longest - longest // 2
    said = OUTPUT_CUT.format(left=len(output) - first - last, chars=saved["chars"], path=saved["path"])
    return {**step, "output": output[:first] + said + output[len(output) - last :]}


def _standing(context: _GoContext, longest: int | None, saved_in: Path) -> dict[str, Any]:
    """Where the root stands, as it is shown: what its next choice needs, and no more."""

    summary = context.summary
    left = set(summary[LEFT_OUT_GOES])
    standing: dict[str, Any] = {
        "claims": summary["claims"],
        "situation": [_item_shown(item) for item in summary["situation"]],
        "situation_sheet": summary["situation_sheet"],
        "episodes_sheet": summary["episodes_sheet"],
        "limits": limits_left(summary["limits"], summary["carried_out"], context.at),
        "truths": summary["truths"],
        "sheets": {name: _sheet_shown(sheet) for name, sheet in summary["sheets"].items()},
        "claims_held": summary["claims_held"],
        "held": summary["held"],
        "most": summary["most"],
        "elapsed": context.at,
        **_forecast(context),
        "saved_in": str(saved_in),
        "carried_out": [
            _step_left_out(step) if step["go"] in left else _output_cut(step, longest) for step in summary["carried_out"][-KEPT_WHOLE:]
        ],
        "goes": _go_lines(summary, left),
        "task_scores": [_row_line(row) for row in summary["rows"]],
        "episodes": _episodes_shown(summary, left, saved_in),
    }
    library = library_entries.relevant(library_facts(summary))
    if library:
        standing["library"] = library
    if summary["not_weighed"]:
        standing["not_weighed"] = [f"{_row_line({**row, 'value': 'too large'})}: {row['why']}" for row in summary["not_weighed"]]
    cut_off = _cut_off_shown(summary, left)
    if cut_off:
        standing["cut_off"] = cut_off
    standing["last"] = _last_shown(summary, left)
    return standing


class View:
    """What the root's model is shown at one go, brought under a size by task_shorter's shortenings when even the
    compact view is longer.

    ``under(size)`` is the view brought under ``size`` characters, or as near as it comes when every shortening
    leaves it longer; ``shortest`` is how long it is with every shortening made. Each text is first cut to the
    longest the model takes in one piece.
    """

    def __init__(self, context: _GoContext, longest_text: int | None, saved_in: Path) -> None:
        folder = Path(context.children.folder)
        # Longest first, so a path that holds the other is taken out whole.
        hidden = tuple(sorted({str(folder.absolute()), str(folder.resolve())}, key=len, reverse=True))
        self._task = context.summary["task"]
        self._standing = _unseen(_standing(context, longest_text, saved_in), hidden)
        self._episodes = json.dumps(_within_reach(_unseen(_built_shown(context), hidden), longest_text), indent=1)
        self._longest = longest_text
        self._shortenings = shortenings(self._standing)

    def _text(self, count: int, size: int | None) -> str:
        made = self._shortenings[:count]
        standing = applied(self._standing, made)
        said = (said_shorter(made, size),) if made and size is not None else ()
        return "\n\n".join(
            (
                f"THE TASK STATEMENT\n{self._task}",
                f"WHERE YOU STAND\n{json.dumps(_within_reach(standing, self._longest), indent=1)}",
                "THE EPISODES YOU HAVE BUILT, AS THEIR FOLDERS SAY THEY CAN BE COMMISSIONED\n" + self._episodes,
                *said,
                "Make your next choice.",
            )
        )

    def under(self, size: int | None) -> str:
        """The view with the fewest shortenings, made in their order, that bring it under ``size``; all of them when none do."""

        whole = self._text(0, size)
        if size is None or len(whole) <= size:
            return whole
        low, high = 1, len(self._shortenings)
        while low < high:
            middle = (low + high) // 2
            if len(self._text(middle, size)) <= size:
                high = middle
            else:
                low = middle + 1
        # The words that say what was shortened grow a little with it, so the count found is taken on until it fits.
        while low < len(self._shortenings) and len(self._text(low, size)) > size:
            low += 1
        return self._text(low, size)

    def shortest(self, size: int | None) -> int:
        """How long the view is, as ``under(size)`` words it, with every shortening made."""

        return len(self._text(len(self._shortenings), size))


def view(summary: dict[str, Any], children: Any, at: float, longest_text: int | None, saved_in: Path) -> View:
    """What the root's model is shown at a go that begins ``at`` seconds into the run, with ``children`` as the go is
    handed them, its outputs and reports kept in ``saved_in``."""

    return View(_GoContext(summary, {}, children, _built(summary, children), at), longest_text, saved_in)


# A refusal that says the request was too long: the service's status 413, carried in the words of the failure, or
# words services use for it. RequestRefused carries the status only in its words.
TOO_LONG_STATUS = re.compile(r"\bHTTP 413\b")
TOO_LONG_WORDS = ("too long", "too large", "context length", "context window", "maximum context", "too many tokens", "exceed")
# Where ask_model's own words, which say what such a refusal most often is, begin after what the service said.
_REFUSAL_EXPLAINED = ". The service refused the request itself"


def too_long(refusal: RequestRefused, sent: int, size: int | None) -> bool:
    """Whether the service refused the root's ask as too long.

    It did when the refusal carries the status 413 or says the request is too
    long, and is taken to have when the view sent was longer than a quarter of
    the size the view is brought under: a status that is not 413 may still be a
    service's answer to a request too long, and a form the service cannot take
    is refused whatever the view, so a view that is short refused again fails
    the run as before.
    """

    said = str(refusal).split(_REFUSAL_EXPLAINED, 1)[0]
    if TOO_LONG_STATUS.search(said) or any(words in said.lower() for words in TOO_LONG_WORDS):
        return True
    return size is not None and sent > size / 4


def _refused_as_too_long(refusal: RequestRefused, sent: int) -> dict[str, Any]:
    """A go that did nothing because the service refused what the root was to be shown as too long."""

    smaller = int(sent * SMALLER)
    said = str(refusal).split(_REFUSAL_EXPLAINED, 1)[0]
    return {
        "nothing_done": True,
        "too_long": (
            f"what you were to be shown at this go, {sent} characters, was refused by the model service as too long "
            f"({said}), so you were not asked and nothing was done; from the next go on what you are shown is brought "
            f"under {smaller} characters, older material shown shorter"
        ),
        VIEW_CHARS: smaller,
    }


def _view_size(summary: dict[str, Any], setting: int | None) -> int | None:
    """The size this go's view is brought under: the setting, or less when a refusal made it smaller."""

    smaller = None if summary["last"] is None else summary["last"].get(VIEW_CHARS)
    if smaller is None:
        return setting
    return smaller if setting is None else min(setting, smaller)
