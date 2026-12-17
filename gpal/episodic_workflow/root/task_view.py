"""What the root's model is shown at a go, built from the summary: what its next choice needs, and no more.

Every message passes along all that is useful to steering and nothing that is not, and this is the root's message
to itself. However much the model could take, the root is shown, always whole: the task statement; its measures, its
limits with what is left, and its truths; each measure's sheet in compact form (each column's pieces, knowing, latest
piece and what one more piece would add; the measure's knowing, moving, counts, moving_counted, gap, and where it
stands beside its without_work and target, each forecast its trial has answered, and, once a task score the run
worked out reads them, each requirement named with what shows it met, its word, or why it is not shown, never cut; for a
measure held by the judge, what the stand-in judge last read of the judge's file (its value, the lowest and highest score
of its versions and every question answered no) or why the latest content could not be read (``judged_shown``); how far it is established with
the parts it is made of, what the stop reads for it in one line, and whether it is fulfilled, and how, or lacking,
with what it lacks (and where showing its best score's requirements would bring it), a line when it is near the stop
and, when the task names a time, the time left and how many more uses of the way that last moved
it fit in it), and beside the measures the subject and the conditions; its situation, each item with what it is, how
it is used and how many times it was, what it can show for each measure, covers and leaves out, and for one seen in
what a command printed, that go, its command and the file keeping its whole output; its credit, and how many goes and
seconds since it last rose; its work by hand and each way of learning, each with its goes, how many added credit,
what they added to the credit and to each measure's established, and what one more is expected to add and would
cost with its uses left, or that it has not been tried, or that it is closed and why, with the time left; the sheet
of what the Episodes built are worth; and its last go's outcome
(each long text cut to the longest the model takes in one piece, as everywhere). What it has tried, worked out by
task_tried.py: one line for each distinct thing, the latest tried last, with how many times, at which goes, what came
of the latest (for a command, its exit code when it failed, what it asked and spent, how much it printed and the file
that keeps it, the task scores entered from it and the files it wrote; for a run of a built Episode the Episode as
it was sent with, for each asked piece, the found thing or the one word for how it came out) and what its goes
added to the credit; one line for each kind of step with its goes and what they added; and, under "carried_out",
what its commands printed, each whole while they fit a size together (the latest of each distinct command, so the
parts of a file read stay), only the latest cut when it alone does not fit, where the cut says how much it leaves
out, which file holds it whole and that a command over it prints any part; they are put back after every text is
cut so that none is cut twice. Then one line each: a task score (its measure, value, range, test,
way and go), and a built Episode (what it was built
around, its needs, how many times it ran, the measures it is connected to and, for each other measure it brought
task scores for, each score it would register with its run, with how each of its runs ended, how many of its design's checks passed of how many with why each other
did not, for each element how many principles are followed and violations found, each question answered against the
folder with what is wrong and never a quoted line, the share of each level of its design's tests (static, scripted,
real) and what the latest real run its design made of it showed, and its latest run: what it found and what it could not settle,
whole and as they came, never cut by length, what it says it needs, the task scores it brought and the credit that run
added to the root's, and each connected measure it registered nothing for, with why; how that run ended, by its own stop, with the seconds it took and the share
of them after its credit last rose, the two figures a choice of the root turns on; and what its design is worth to the
credit). The
folder of those files stands once, under "saved_in". So a thing tried again costs no line of the view, whatever it
carried, and the root reads more of it with a command when it needs it.

Last, just before the ask, when the yield estimator reads a way or work by hand as having stopped paying: for each,
its goes in a row that added nothing and not to choose it on this go, then what to choose from. The numbers the root
was shown beside its ways steered nothing in real runs; a plain, firm, truthful last line with the way's own count
did. It is written by code from the estimates and refuses nothing: every choice stays admitted as it is.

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

from gpal.episodic_workflow.episode_support import judging, library_entries
from gpal.episodic_workflow.episode_support.model_asking import RefusedByFirewall, RequestRefused
from episode_runtime.episode_folder import EpisodeFolderError, loaded

from . import credit as root_credit
from . import yield_estimator
from .messages.internal_summary import (
    CONNECTED,
    ENDS,
    JUDGING,
    NOT_CONNECTED,
    LEFT_OUT_GOES,
    OWN_STOP,
    READINGS_MADE,
    READINGS_SHOWN,
    REFUSED,
    REFUSED_GOES,
    REQUIREMENTS_HELD,
    TIME_GIVEN,
    limits_left,
)
from .messages.msg_to_child import BUILT_AROUND, DESIGN_CHILD, NEEDS, OWN_CHILDREN, SEEN_IN
from .task_saved import SAVED
from .task_shorter import applied, said_shorter, shortenings
from .task_tried import credit_added, not_shown, tried
from .task_words import NOT_SHOWN, ROOT, RUN_COMMAND

# Where an outcome holds the size the next go's view is brought under, once a refusal of the model service has made
# it smaller than the setting.
VIEW_CHARS = "view_chars"
# The share of what was sent that the view is brought under from the go after the service refused it as too long.
SMALLER = 0.5
# The parts of an outcome that are code's bookkeeping, left out of "last" where the model is shown it: the readings
# of the task read again and what a taking left are shown as what the root holds, beside it (READ_AGAIN_SHOWN), and in
# plain words.
BOOKKEEPING = ("started", VIEW_CHARS, READINGS_MADE, READINGS_SHOWN, REQUIREMENTS_HELD, root_credit.JUDGED)
# Where the view shows the readings of the task read again, beside the subject and conditions the root holds.
READ_AGAIN_SHOWN = "task_read_again"
# How long a text of an older thing is kept, where it is kept short.
SHORT = 300
# What the root is shown of each column of a measure's sheet, of the sheet itself, of an item of its situation, and of
# what one more use of a way is expected to add.
COLUMN_SHOWN = ("pieces", "knowing", "latest", "a_new_piece_adds")
SHEET_SHOWN = ("told_by", "left_out", "knowing", "moving", "counts", "moving_counted", "gap", "stands_at", "without_work", "target")
REQUIREMENTS = "requirements"
ITEM_SHOWN = ("name", "kind", "what", "how", "mark", "spends", "uses")
# What the root is shown, beside an item, of what it can show for each measure, what it covers and what it leaves out.
ITEM_PARTS_SHOWN = (root_credit.CAN_SHOW, root_credit.COVERS, root_credit.LEAVES_OUT)
# What the root is shown of an item's "seen_in", when code kept the command with it: the go, the command and the file
# that keeps its whole output with its size, so the root goes back to the same place; the words it copied, it wrote.
SEEN_SHOWN = ("go", "command", "file", "chars")
ONE_MORE = ("expected_gain", "cost", "uses_left", "seconds_per_use")
# What a way never tried says beside what one more use of it is expected to add: that number is its starting value
# alone, the same for every way, and nothing of its own has moved it yet. Kept short: it stands beside every way not
# tried, in the part of the view that is never shown shorter, and the instructions say the rest.
NOT_TRIED = "not tried yet: this is the starting value, which its own goes will move"
# What a way that cannot be chosen yet says in place of an expectation.
NO_EPISODE_BUILT = "no Episode is built yet, so there is none to run: having one built comes first"
# What the root is shown of where a built Episode's last run stopped: what a choice of its own turns on.
ENDED_SHOWN = ("seconds", "after_last_gain")
# How a built Episode's last run ended, in the root's words, by the system's. The root gives its runs no bound, so each
# ends by its own stop; a record that holds a run its commission's time ended says it as it ended.
ENDED_BY = {OWN_STOP: "its own stop", TIME_GIVEN: "the time given"}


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
                "knows_by_name": dict(reader.ACCEPTS),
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


def _facts(name: str, commissionable: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    """What can be commissioned of one built Episode, with what it was built around and whether it has never run."""

    episode = context.summary["episodes"].get(name, {})
    return {**commissionable, BUILT_AROUND: list(episode.get(BUILT_AROUND, [])), "never_run": not _has_run(context.summary, name)}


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
    """Every text in the value kept to its first and last characters, as ``text`` ({"first", "last"}) says how many."""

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

    standing = record[-1]["credit_after"] if record else root_credit.credit({"measures": [], "rows": [], "truths": []})
    return [*record, {"go": len(record) + 1, "credit_before": standing, "credit_after": standing, "outcome": {"at": at}}]


def timed_record(summary: dict[str, Any], at: float, seconds: dict[int, float]) -> list[dict[str, Any]]:
    """The stop rule's record as of now (``as_of_now``), each go's entry with the seconds the run's record holds for
    it (``seconds``, by go number), as the runner hands them to the stop rule."""

    record = as_of_now(summary["record"], at)
    return [{**entry, "seconds": seconds[entry["go"]]} if entry["go"] in seconds else entry for entry in record]


def _way_shown(way: dict[str, Any]) -> dict[str, Any]:
    """One way's own record as the root is shown it: its goes, how many added credit, what they added to the credit
    and to each measure's established, and what one more is expected to add and would cost; for a way not yet
    tried, that this is its starting value alone; or that it is closed and why, with no expectation."""

    shown = {
        "goes": way["uses"],
        "goes_that_added_credit": way["added_credit"],
        "added": way["credit_added"],
        "added_to_established": way["established_added"],
    }
    if not way["open"]:
        return {**shown, "closed": way["closed_because"]}
    one_more = {part: way[part] for part in ONE_MORE if part in way}
    if not way["uses"]:
        one_more = {"not_tried": NOT_TRIED, **one_more}
    return {**shown, "one_more": one_more}


def _forecast(context: _GoContext, seconds: dict[int, float]) -> dict[str, Any]:
    """The estimator's own fit of the stop rule's record as of now, with the seconds the run's record holds for each
    go: what the stop reads for each measure, and each way's own record with what one more is expected to add and
    would cost, and the time left."""

    record = timed_record(context.summary, context.at, seconds)
    cannot_yet = _cannot_yet(context)
    fitted = yield_estimator.fit(copy.deepcopy(record), copy.deepcopy(yield_estimator.SETTINGS), cannot_yet=frozenset(cannot_yet))
    took = yield_estimator.seconds_taken([entry["outcome"] for entry in record])
    ways = {}
    for way, line in fitted["ways"].items():
        shown = _way_shown(line)
        if way in cannot_yet and "one_more" in shown:
            shown = {**{part: value for part, value in shown.items() if part != "one_more"}, "cannot_yet": cannot_yet[way]}
        ways[way] = {**shown, "seconds": math.fsum(took[way])}
    return {
        "credit": record[-1]["credit_after"],
        "since_credit_rose": yield_estimator.since_credit_rose(record),
        "by_hand": _way_shown(fitted[yield_estimator.BY_HAND]),
        "ways": ways,
        "time_left": fitted["time_left"],
        "measure_lines": fitted["measures"],
        "way_lines": {**fitted["ways"], yield_estimator.BY_HAND: fitted[yield_estimator.BY_HAND]},
        "last_lines": stopped_paying_said(fitted, cannot_yet, _left_to_hand_in(context.summary)),
    }


def _cannot_yet(context: _GoContext) -> dict[str, str]:
    """The ways that cannot be chosen yet, each with why: nothing is to be run before an Episode is built."""

    cannot_yet = {}
    if not context.built:
        cannot_yet[yield_estimator.CHILD] = NO_EPISODE_BUILT
    return cannot_yet


def _left_to_hand_in(summary: dict[str, Any]) -> bool:
    """Whether something the task says must be handed in is named and no entry shows it handed in."""

    shown = {
        name
        for row in summary["rows"]
        for name, reading in (row.get(root_credit.MEETS) or {}).items()
        if isinstance(reading, dict) and "shown_by" in reading
    }
    return any(entry["name"] not in shown for entry in summary[root_credit.HANDED_IN])


# -- what the last lines say of a way that has stopped paying -------------------------------------------------------

# For each way, and work by hand, what the last lines say once it has stopped paying: its goes in a row that added
# nothing, as one go or as N (the count goes in {n}), and not to choose it on this go.
_ENTERED = ("Your last {n} entries by {way} added nothing.", "Your last entry by {way} added nothing.", "Do not enter another score that way on this go.")
STOPPED_PAYING_SAID = {
    yield_estimator.BY_HAND: (
        "Your last {n} goes by hand added nothing.",
        "Your last go by hand added nothing.",
        "Do not carry out another command like those on this go.",
    ),
    yield_estimator.DESIGN: ("Your last {n} designs added nothing.", "Your last design added nothing.", "Do not have another Episode built on this go."),
    yield_estimator.CHILD: (
        "Your last {n} runs of built Episodes added nothing.",
        "Your last run of a built Episode added nothing.",
        "Do not run one again on this go.",
    ),
    yield_estimator.SITUATION: (
        "Your last {n} goes of sussing out added nothing.",
        "Your last go of sussing out added nothing.",
        "Do not note another item on this go.",
    ),
    **{way: _ENTERED for way in (yield_estimator.OBSERVED, yield_estimator.CALCULATED, yield_estimator.SIMULATED)},
}
# What to choose from, in plain words, each with the ways it stands for, in the order they are said. Handing in stands
# for no way: it is said while something to hand in is named and not shown handed in.
HAND_IN_SAID = "handing in the answer your evidence supports"
CHOICES_SAID = (
    ((yield_estimator.OBSERVED, yield_estimator.CALCULATED, yield_estimator.SIMULATED), "entering a score from what you have"),
    ((yield_estimator.DESIGN,), "having an Episode built (design)"),
    ((yield_estimator.CHILD,), "running an Episode you built"),
    ((yield_estimator.SITUATION,), "noting what the task provides"),
    ((yield_estimator.BY_HAND,), "carrying out a command"),
)


def stopped_paying_said(fitted: dict[str, Any], cannot_yet: Any, to_hand_in: bool) -> str | None:
    """The last lines of what the root is shown, from its yield estimator's reading of each way: for each way, and
    work by hand, that has stopped paying, its goes in a row that added nothing and not to choose it on this go; then
    what to choose from, every choice still open that has not stopped paying, a way that cannot be chosen yet never
    among them. None when no way has stopped paying or nothing is left to choose from. Nothing is refused by it."""

    lines = {yield_estimator.BY_HAND: fitted[yield_estimator.BY_HAND], **fitted["ways"]}
    stopped = [way for way, line in lines.items() if line["stopped_paying"]]
    still = {way for way, line in lines.items() if line["open"] and way not in cannot_yet and not line["stopped_paying"]}
    choose = [HAND_IN_SAID] if to_hand_in else []
    choose += [said for ways, said in CHOICES_SAID if still.intersection(ways)]
    if not stopped or not choose:
        return None
    said = []
    for way in stopped:
        many, one, do_not = STOPPED_PAYING_SAID[way]
        count = lines[way]["added_nothing_in_a_row"]
        said.append(f"{(one if count == 1 else many).format(n=count, way=way)} {do_not}")
    return "\n".join((*said, f"Choose one of: {', '.join(choose)}."))


# -- leaving out what a refused request carried ---------------------------------

SEE_DESIGN_AGAIN = "a design revising it is checked, graded and shown whole"


def _facts_left_out(facts: dict[str, Any], go: int) -> dict[str, Any]:
    """What can be commissioned of a built Episode whose design is left out: only the names of its pieces."""

    kept = {part: facts[part] for part in ("episode", "loads", "required", BUILT_AROUND, "never_run") if part in facts}
    for part in ("knows_by_name", "offers"):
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


# How a measure its estimator says stop is fulfilled, in the root's words.
FULFILLED_SAID = {
    yield_estimator.AT_TARGET: "fulfilled: it stands at its target",
    yield_estimator.STOPPED_MOVING: "fulfilled: it has stopped moving for long enough that more is unlikely",
}
ESTABLISHED_SHOWN = ("value", "score", "progress", "weight", "certainty", "requirements_shown", "not_shown")


def _stop_said(line: dict[str, Any]) -> str:
    """What the stop reads for a measure, in one plain line."""

    if not line["known"]:
        return f"what the next go would add to it is not known yet ({line['why_not_known']}), and that is never a stop"
    return (
        f"the next go is expected to add {line['expected_next_gain']:.3g} to how far it is established, at most "
        f"{line['upper']:.3g}, against {line['continuation_cost']:g}, the least worth another go"
    )


def _lacks(sheet: dict[str, Any], handed_in: frozenset[str] = frozenset()) -> list[str]:
    """What a lacking measure lacks, from the parts its established is made of: a better score, more certainty for
    the one it has, evidence that it meets each requirement not shown met, and, for each entry of what must be handed
    in (``handed_in``, by name) not shown met, the result shown handed in; each a different thing to do next."""

    best = sheet["established"]
    if best["score"] is None:
        return ["a task score: none moves it yet"]
    lacks = []
    if best["progress"] < 1.0:
        lacks.append(
            f"a better score: its best, {best['score']:.6g}, is {best['progress']:.3g} of the way from "
            f"{sheet['without_work']:g} to the target {sheet['target']:g}"
        )
    if best["certainty"] < 1.0 and best.get("test") == judging.TEST:
        lacks.append(
            f"more certainty: the stand-in judge gives that score certainty {best['certainty']:.3g}, from how far the "
            "scores of its versions differ"
        )
    elif best["certainty"] < 1.0:
        lacks.append(f"more certainty: its test gives that score certainty {best['certainty']:.3g}; repeat it or test it")
    for name in best["not_shown"]:
        if name in handed_in:
            lacks.append(f"the result shown handed in: its entry does not show it, so it is not shown handed in as {name} asks")
        else:
            lacks.append(f"evidence that it meets {name}: its entry does not show it")
    if "with_all_shown" in best:
        lacks.append(
            f"shown to meet all it names, this would stand at {best['with_all_shown']:.3g} in place of {best['value']:.3g}"
        )
    return lacks


# How near the stop a lacking measure is said to be: when no way of working is left that is still expected to add
# something and the most the next go is expected to add to it is at or under this many times the least worth another
# go, a few more goes that add nothing make it read as no longer moving (in a made-up record the line first showed six
# goes before the stop). Two so the root hears it while one go can still change it; to be tuned. While a way of working
# is left the measure is not read so, and nothing is said.
NEAR_THE_STOP = 2.0
NEAR_THE_STOP_SAID = (
    "after a few more goes that add nothing, this measure will count as no longer moving; when every measure does, "
    "the run ends, and what is handed in then is what is judged"
)


def _near_the_stop(line: dict[str, Any]) -> dict[str, Any]:
    """For a lacking measure with no way of working left whose next go is expected to add at most NEAR_THE_STOP times
    the least worth another go, the plain line that says so; {} otherwise."""

    if line["known"] and not line[yield_estimator.WAYS_LEFT] and line["upper"] <= NEAR_THE_STOP * line["continuation_cost"]:
        return {"near_the_stop": NEAR_THE_STOP_SAID}
    return {}


def _time_said(line: dict[str, Any], ways: dict[str, Any], time_left: float | None) -> dict[str, Any]:
    """For a lacking measure, when the task names a time: the time left and how many more uses of the way that last
    moved the measure fit in it, from that way's own seconds a use; {} when no time is named."""

    if time_left is None:
        return {}
    said: dict[str, Any] = {"time_left": time_left}
    way = line["moved_last_by"]
    if way is None:
        return said
    took = ways[way]["seconds_per_use"]
    named = "work by hand" if way == yield_estimator.BY_HAND else way
    if not took:
        said["uses_that_fit"] = f"how long a use of {named} takes is not known yet"
    elif time_left < took:
        said["uses_that_fit"] = f"no further use of {named} fits in the time left: one has taken {took:.0f} seconds"
    else:
        said["uses_that_fit"] = f"{math.floor(time_left / took)} more uses of {named} fit in the time left, at {took:.0f} seconds a use"
    return said


def _sheet_shown(
    sheet: dict[str, Any],
    line: dict[str, Any] | None = None,
    ways: dict[str, Any] | None = None,
    time_left: float | None = None,
    handed_in: frozenset[str] = frozenset(),
    judged: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """A measure's sheet with what steering needs of it: each column's pieces, knowing, latest piece and what one more
    piece would add, and the measure's knowing, moving, counts, moving_counted, gap and where it stands; for a measure
    held by the judge, what the stand-in judge read (``judged``); how far it is established with its parts; and, with
    ``line``, what the stop reads for it and whether it is fulfilled or lacking, with what it lacks and what the time
    left allows."""

    columns = {way: {part: column[part] for part in COLUMN_SHOWN} for way, column in sheet["columns"].items()}
    # Each requirement named, with what shows it met or its word, once a task score the run worked out reads it.
    required = {REQUIREMENTS: sheet[REQUIREMENTS]} if sheet[REQUIREMENTS] else {}
    established = {part: sheet["established"][part] for part in ESTABLISHED_SHOWN if part in sheet["established"]}
    read = {root_credit.JUDGED: judged} if judged is not None else {}
    shown = {"columns": columns, **{part: sheet[part] for part in SHEET_SHOWN}, **required, **read, "established": established}
    if line is None:
        return shown
    shown["stop_reads"] = _stop_said(line)
    if line["fulfilled"] is not None:
        return {**shown, "fulfilled": FULFILLED_SAID[line["fulfilled"]]}
    return {**shown, "lacking": _lacks(sheet, handed_in), **_near_the_stop(line), **_time_said(line, ways or {}, time_left)}


def judged_shown(summary: dict[str, Any]) -> dict[str, Any]:
    """What the root is shown, on a measure held by the judge, of what the stand-in judge read of the judge's file: the
    go of the latest reading made, its value, the lowest and highest score of its versions, and every question answered
    no, those most versions ask first, so its next choice can go where the file falls short; and, when the file's latest
    content could not be judged, why. Nothing
    else of the versions."""

    state, judge = summary.get(JUDGING), summary.get(root_credit.JUDGE) or {}
    if state is None:
        return {"not_judged_yet": f"{judge.get('file')} has held no content at the end of any go of yours since the judge was named"}
    shown: dict[str, Any] = {}
    made = state["latest_made"]
    if made is not None:
        sheet = made["sheet"]
        scores, noes = sheet["measured"]["scores"], sheet["answered_no"]
        shown = {
            "read_at_go": made["go"],
            "value": sheet["value"],
            "lowest_version": min(scores),
            "highest_version": max(scores),
            # Every question the judge answered no, those most versions ask first: each is what the file lacks, and
            # what the next go can mend.
            "answered_no": [{"question": no["question"], "asked_by_versions": no["versions"]} for no in noes],
        }
    if state["latest_failed"] is not None:
        failed = state["latest_failed"]
        shown["not_made"] = f"the content the file held at the end of go {failed['go']}: {failed['failed']}"
    return shown


def _item_shown(item: dict[str, Any]) -> dict[str, Any]:
    """An item of the situation as the root is shown it: ITEM_SHOWN, what it can show for each measure, covers and leaves
    out when it holds them, and, when code kept the command it was seen in, SEEN_SHOWN of its "seen_in"."""

    shown = {part: item[part] for part in ITEM_SHOWN} | {part: item[part] for part in ITEM_PARTS_SHOWN if item.get(part)}
    seen = item.get(SEEN_IN)
    if isinstance(seen, dict) and "command" in seen:
        shown[SEEN_IN] = {part: seen[part] for part in SEEN_SHOWN if part in seen}
    return shown


def _row_line(row: dict[str, Any]) -> str:
    """A task score as one line: its measure, value, range, test, way and go, and the Episode and run it came by."""

    ranged = f" [{row['lower']:.4g}, {row['upper']:.4g}]" if row.get("lower") is not None and row.get("upper") is not None else ""
    value = row["value"] if not isinstance(row["value"], float) else float(f"{row['value']:.6g}")
    came = "" if row.get("episode") == ROOT else f" of {row.get('episode')} run {row.get('run')}"
    truth = f", from {row['truth']}" if row.get("truth") else ""
    certain = f", certainty {row['certainty']:.3g}" if isinstance(row.get("certainty"), (int, float)) else ""
    graded = f", graded by {row['graded_by']}" if row.get("graded_by") else ""
    readings = row.get(root_credit.MEETS) or {}
    shown = sum(1 for reading in readings.values() if "shown_by" in reading)
    met = f", requirements shown met {shown} of {len(readings)}" if readings else ""
    return f"{row['measure']} {value}{ranged}, {row.get('test')}{certain}{graded}, {row.get('way')}{truth}, go {row.get('go')}{came}{met}"


LEVEL_NOT_MADE = "not made"


def _levels_said(levels: dict[str, Any]) -> str:
    return ", ".join(f"{level} {LEVEL_NOT_MADE if share is None else f'{share:.2f}'}" for level, share in levels.items())


def _design_shown(design: Any) -> Any:
    """A design as steering needs it: the share of each level of its tests, and whether the folder is ready to run,
    whole as the design's report said it: "ready" with what showed it, or "not_ready" with the parts that fail and
    how (what a revision would be told) or why nothing can be said of how it runs. Whether the Episode has run, and
    what it was built around, stand beside it."""

    if not isinstance(design, dict):
        return design
    if "failed" in design:
        return {"failed": _short(design["failed"])}
    shown: dict[str, Any] = {}
    if isinstance(design.get("levels"), dict):
        shown["levels"] = _levels_said(design["levels"])
    return shown | {part: design[part] for part in ("ready", "not_ready") if part in design}


# The parts of a built Episode's shown report that stand whole whatever their length: the pieces the root asked for,
# and what the Episode says it needs.
REPORT_WHOLE = ("found", "not_settled", "it_needs")


def _report_shown(last: dict[str, Any], rows: list[str], added: float | None = None) -> dict[str, Any]:
    """A built Episode's latest run as steering needs it: what it found and what it could not settle, whole and as
    they came, what it says it needs, the task scores it brought, and the credit that run added to the root's
    (``added``); or how it failed.

    No asked piece is cut by its length: code that cuts cannot see which part the root's next choice turns on."""

    if "failed" in last:
        return {"failed": _short(last["failed"]), **({} if added is None else {"credit_added": added})}
    shown: dict[str, Any] = {"found": dict(last["found"])}
    if last["not_settled"]:
        shown["not_settled"] = dict(last["not_settled"])
    if last["needs"]:
        shown["it_needs"] = [f"{need.get('what')}: {need.get('why')}" if isinstance(need, dict) else need for need in last["needs"]]
    shown["task_scores"] = rows
    if added is not None:
        shown["credit_added"] = added
    return shown


def _reports_whole(shown: dict[str, Any], standing: dict[str, Any]) -> dict[str, Any]:
    """``shown``, the standing with its long texts cut, with each built Episode's latest report as it stands in
    ``standing``: its REPORT_WHOLE parts are never cut by length."""

    episodes = dict(shown["episodes"])
    for name, episode in standing["episodes"].items():
        last = episode.get("last_run") if isinstance(episode, dict) else None
        if isinstance(last, dict) and isinstance(episodes.get(name), dict) and isinstance(episodes[name].get("last_run"), dict):
            whole = {part: last[part] for part in REPORT_WHOLE if part in last}
            episodes[name] = {**episodes[name], "last_run": {**episodes[name]["last_run"], **whole}}
    return {**shown, "episodes": episodes}


def _reasons_whole(shown: dict[str, Any], standing: dict[str, Any]) -> dict[str, Any]:
    """``shown``, the standing with its long texts cut, with each requirement's reason on a measure's sheet as it
    stands in ``standing``: what repeated trouble showing it might mean is said at its end, and is never cut."""

    sheets = dict(shown["sheets"])
    for name, sheet in standing["sheets"].items():
        if REQUIREMENTS in sheet:
            required = dict(sheets[name][REQUIREMENTS])
            for requirement, reading in sheet[REQUIREMENTS].items():
                if "not_shown" in reading:
                    required[requirement] = {**required[requirement], "not_shown": reading["not_shown"]}
            sheets[name] = {**sheets[name], REQUIREMENTS: required}
    return {**shown, "sheets": sheets}


def _outputs_whole(shown: dict[str, Any], standing: dict[str, Any]) -> dict[str, Any]:
    """``shown``, the standing with its long texts cut, with each output under "carried_out" as it stands in
    ``standing``: an output already cut where its own words say how much is left out and which file keeps it, or shown
    shorter, is not cut again, which would leave out those words and say a wrong count."""

    printed = list(shown["carried_out"])
    for place, step in enumerate(standing["carried_out"]):
        if isinstance(step, dict) and SAVED in step and "output" in step:
            printed[place] = {**printed[place], "output": step["output"]}
    return {**shown, "carried_out": printed}


def _ended_shown(last: dict[str, Any]) -> dict[str, Any] | None:
    """How a built Episode's last run ended, as two choices of the root turn on it: by its own stop, since the root
    gives its runs no bound; the seconds it took, which another run of it is weighed against the time left by; and
    the share of those seconds after its credit last rose, which a stop rule that ended the run at its last gain
    would have saved. None for a run that failed."""

    stopped = last.get(yield_estimator.STOPPED)
    if stopped is None:
        return None
    return {"by": ENDED_BY.get(last.get("ended_by"), last.get("ended_by")), **{part: stopped[part] for part in ENDED_SHOWN if part in stopped}}


# Why a connected Episode's last run registered nothing for a measure it is connected to.
FAILED_REGISTERS_NOTHING = "the run failed, so it registered nothing for it"
NO_SCORE_REGISTERS_NOTHING = "its report holds no traced score for it, so it registered nothing for it"


def _ended_said(ended: dict[str, Any]) -> str:
    """How one run of a built Episode ended, in a line: by its own stop, or failed with the words that say why."""

    if "failed" in ended:
        return f"run {ended['run']} (go {ended['go']}): failed: {ended['failed']}"
    return f"run {ended['run']} (go {ended['go']}): {ENDED_BY.get(ended.get('ended_by'), ended.get('ended_by'))}"


def _trust_shown(name: str, episode: dict[str, Any], summary: dict[str, Any]) -> dict[str, Any]:
    """What the root judges whether to connect a built Episode by, worked out by code: the measures it is connected to;
    and, for each measure it brought traced scores for and is not connected to, each score it would register (its
    value and run), with how each of its runs ended."""

    shown: dict[str, Any] = {}
    connected = summary[CONNECTED].get(name, [])
    if connected:
        shown[CONNECTED] = list(connected)
    waiting: dict[str, list[str]] = {}
    for row in summary[NOT_CONNECTED]:
        if row.get("episode") == name:
            waiting.setdefault(row["measure"], []).append(f"{row['value']} (run {row['run']})")
    if waiting:
        shown[NOT_CONNECTED] = waiting
        shown["runs_ended"] = [_ended_said(ended) for ended in episode.get(ENDS, ())]
    return shown


def _registered_nothing(name: str, episode: dict[str, Any], summary: dict[str, Any]) -> dict[str, str]:
    """For each measure a built Episode is connected to that its last run registered nothing for, why: the run failed,
    or its report held no traced score for it."""

    last = episode["last_run"]
    traced = {
        row["measure"] for row in (*summary["rows"], *summary["not_weighed"]) if row.get("episode") == name and row.get("run") == episode["runs"]
    }
    why = FAILED_REGISTERS_NOTHING if "failed" in last else NO_SCORE_REGISTERS_NOTHING
    return {measure: why for measure in summary[CONNECTED].get(name, []) if measure not in traced}


# Where a built Episode's entry says what each commission of its folder as it stands added, and holds the design
# choice that sends it back to be revised with what its reports said when they added nothing.
AS_IT_STANDS, SEND_BACK = "as_it_stands", "send_back"
# What is said of a report that added nothing yet left no asked piece unsettled and named no need.
NOTHING_UNSETTLED = "its report left no asked piece unsettled and named no need"


def _said_lines(entry: dict[str, Any]) -> list[str]:
    """Each line one commission's report said of what it did not bring: every asked piece not settled with why, every
    need with why, or how it failed."""

    if "failed" in entry:
        return [f"failed: {entry['failed']}"]
    taken = entry["taken"]
    lines = [f"{piece}: {why if isinstance(why, str) else json.dumps(why)}" for piece, why in (taken.get("not_settled") or {}).items()]
    lines += [f"{need.get('what')}: {need.get('why')}" if isinstance(need, dict) else str(need) for need in taken.get("needs") or ()]
    return lines or [NOTHING_UNSETTLED]


def _as_it_stands(name: str, summary: dict[str, Any], left: set[int]) -> dict[str, Any] | None:
    """Every commission of a built Episode's folder since the go that designed it (a changed Episode is a new one, so
    the folder is the same through all of them): the credit each of their goes added, and of those that added nothing
    how many and at which goes, with every line their reports said, each once with how many of them said it, the most
    said first; None while it has not been commissioned. Commissions on one go share what that go added."""

    designed = summary["brought_by"]["episodes"].get(name, {}).get("design", 0)
    added: list[float] = []
    nothing: list[int] = []
    said: dict[str, int] = {}
    for number, outcome in enumerate(summary["outcomes"][designed:], start=designed + 1):
        for entry in outcome.get("commissioned", ()):
            if entry["child"] != name:
                continue
            gain = credit_added(summary, number)
            added.append(gain)
            if gain > 0:
                continue
            nothing.append(number)
            for line in dict.fromkeys([not_shown(number)] if number in left else _said_lines(entry)):
                said[line] = said.get(line, 0) + 1
    if not added:
        return None
    stands: dict[str, Any] = {"designed_at_go": designed or None, "added_each_time": added}
    if nothing:
        lines = sorted(said.items(), key=lambda item: -item[1])
        stands["added_nothing"] = {"times": len(nothing), "goes": nothing, "said": [{"line": line, "times": times} for line, times in lines]}
    return stands


def _send_back(name: str, stands: dict[str, Any]) -> dict[str, Any]:
    """The design choice that sends a built Episode back to be revised, holding in "went_wrong" how many times its
    folder as it stands was commissioned, how many of those added nothing, and every line their reports said with how
    many said it; the new name, what to settle, the needs and what is known are the root's to add."""

    nothing = stands["added_nothing"]
    lines = "; ".join(f"({each['times']}) {each['line']}" for each in nothing["said"])
    went_wrong = (
        f"{name}, unchanged since it was designed, was commissioned {len(stands['added_each_time'])} times and "
        f"{nothing['times']} of those added nothing to the credit. What their reports said, each with how many of them "
        f"said it: {lines}"
    )
    return {"choice": "design", "revise": name, "went_wrong": went_wrong}


def _tallies_whole(shown: dict[str, Any], standing: dict[str, Any]) -> dict[str, Any]:
    """``shown``, the standing with its long texts cut, with each built Episode's AS_IT_STANDS and SEND_BACK as they
    stand in ``standing``: what its reports said is never cut by length."""

    episodes = dict(shown["episodes"])
    for name, episode in standing["episodes"].items():
        if isinstance(episode, dict) and isinstance(episodes.get(name), dict):
            episodes[name] = {**episodes[name], **{part: episode[part] for part in (AS_IT_STANDS, SEND_BACK) if part in episode}}
    return {**shown, "episodes": episodes}


def _episodes_shown(summary: dict[str, Any], left: set[int], saved_in: Path) -> dict[str, Any]:
    """Each built Episode as one entry: what it was built around, its needs by name, how many times it ran, the
    measures it is connected to and what it would register for the others (``_trust_shown``), its design and its
    latest report as steering needs them, with each connected measure that report registered nothing for and why, how
    its last run ended, and what its design is worth to the credit; what a left-out go brought says so in its place."""

    brought = summary["brought_by"]["episodes"]
    worth = {episode["name"]: episode for episode in summary["built"]}
    shown = {}
    for name, episode in summary["episodes"].items():
        by = brought.get(name, {})
        entry: dict[str, Any] = {BUILT_AROUND: episode.get(BUILT_AROUND, []), "runs": episode["runs"], "never_run": episode["runs"] == 0}
        entry.update(_trust_shown(name, episode, summary))
        if episode.get(NEEDS):
            entry[NEEDS] = [f"{need['name']}{' (for ' + need['measure'] + ')' if need.get('measure') else ''}" for need in episode[NEEDS]]
        design = _design_shown(episode["design"])
        if by.get("design") in left and isinstance(design, dict):
            kept = {"failed": True} if "failed" in design else {part: design[part] for part in ("levels",) if part in design} | {"is_ready": "ready" in design}
            design = {**kept, NOT_SHOWN: not_shown(by["design"], SEE_DESIGN_AGAIN)}
        entry["design"] = design
        last = episode["last_run"]
        if last is not None:
            if by.get("last_run") in left:
                entry["last_run"] = {NOT_SHOWN: not_shown(by["last_run"])}
            else:
                rows = [_row_line(row) for row in summary["rows"] if row.get("episode") == name and row.get("run") == episode["runs"]]
                entry["last_run"] = _report_shown(last, rows, credit_added(summary, by["last_run"]))
                nothing = _registered_nothing(name, episode, summary)
                if nothing:
                    entry["last_run"]["registered_nothing"] = nothing
            ended = _ended_shown(last)
            if ended is not None:
                entry["last_run_ended"] = ended
        stands = _as_it_stands(name, summary, left)
        if stands is not None:
            entry[AS_IT_STANDS] = stands
            if "added_nothing" in stands:
                entry[SEND_BACK] = _send_back(name, stands)
        if name in worth:
            entry["worth"] = {part: worth[name][part] for part in ("designed",)}
        shown[name] = entry
    return shown


# Where the last go's design is shown, in its place under "last".
DESIGN_STANDS = 'shown under "episodes", "{name}"'
RUN_STANDS = 'shown under "episodes", "{name}", "last_run"'


def _commissioned_shown(entry: dict[str, Any]) -> dict[str, Any]:
    """What came of one child the last go commissioned, as steering needs it: where its design or its report is
    shown."""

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
        shown["commissioned"] = [_commissioned_shown(entry) for entry in last["commissioned"]]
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
        added = {row["measure"] for row in last.get("rows", ()) if row.get("test") == "single_measurement"}
        for measure in sorted(added):
            singles[measure] = sum(1 for row in rows if row["measure"] == measure and row.get("test") == "single_measurement")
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
        measure["name"] for measure in summary["measures"] if all(0.0 <= float(measure[end]) <= 1.0 for end in ("without_work", "target"))
    ]
    used = sorted({row["test"] for row in rows if row.get("episode") == ROOT and row.get("test")})
    return {"last_enter_singles": singles, "last_report_unused": unused, "share_measures": shares, "used": used}


def _standing(
    context: _GoContext, longest: int | None, saved_in: Path, seconds: dict[int, float], working: Path | None
) -> tuple[dict[str, Any], str | None]:
    """Where the root stands, as it is shown: what its next choice needs, and no more, with what it has tried worked
    out against the working folder ``working`` (``task_tried.tried``); and the last lines, what the yield estimator
    reads as no longer paying (``stopped_paying_said``), or None."""

    summary = context.summary
    left = set(summary[LEFT_OUT_GOES])
    done = tried(summary, saved_in, working, longest)
    forecast = _forecast(context, seconds)
    lines, way_lines, last_lines = forecast.pop("measure_lines"), forecast.pop("way_lines"), forecast.pop("last_lines")
    handed_in = frozenset(entry["name"] for entry in summary[root_credit.HANDED_IN])
    held = {measure["name"] for measure in summary["measures"] if root_credit.held_by_judge(measure)}
    judged = judged_shown(summary) if held and summary.get(root_credit.JUDGE) else None
    sheets = {
        name: _sheet_shown(sheet, lines.get(name), way_lines, forecast["time_left"], handed_in, judged if name in held else None)
        for name, sheet in summary["sheets"].items()
    }
    standing: dict[str, Any] = {
        "measures": summary["measures"],
        "subject": summary["subject"],
        "conditions": summary["conditions"],
        **({root_credit.HANDED_IN: summary[root_credit.HANDED_IN]} if summary[root_credit.HANDED_IN] else {}),
        **({root_credit.JUDGE: summary[root_credit.JUDGE]} if summary.get(root_credit.JUDGE) else {}),
        **({root_credit.PARTS_FOUND: summary[root_credit.PARTS_FOUND]} if summary[root_credit.PARTS_FOUND] else {}),
        **({READ_AGAIN_SHOWN: summary[READINGS_SHOWN]} if summary[READINGS_SHOWN] is not None else {}),
        "situation": [_item_shown(item) for item in summary["situation"]],
        "situation_sheet": summary["situation_sheet"],
        "episodes_sheet": summary["episodes_sheet"],
        "limits": limits_left(summary["limits"], summary["carried_out"], context.at),
        "truths": summary["truths"],
        "sheets": sheets,
        "measures_held": summary["measures_held"],
        "held": summary["held"],
        "most": summary["most"],
        "elapsed": context.at,
        **forecast,
        "saved_in": str(saved_in),
        "tried": done.lines,
        "kinds": done.kinds,
        "carried_out": done.printed,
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
    return standing, last_lines


class View:
    """What the root's model is shown at one go, brought under a size by task_shorter's shortenings when even the
    compact view is longer.

    ``under(size)`` is the view brought under ``size`` characters, or as near as it comes when every shortening
    leaves it longer; ``shortest`` is how long it is with every shortening made. Each text is first cut to the
    longest the model takes in one piece. The last lines, what the yield estimator reads as no longer paying
    (``stopped_paying_said``), stand just before "Make your next choice." and are never shortened or left out.
    """

    def __init__(
        self,
        context: _GoContext,
        longest_text: int | None,
        saved_in: Path,
        seconds: dict[int, float] | None = None,
        working: Path | None = None,
    ) -> None:
        folder = Path(context.children.folder)
        # Longest first, so a path that holds the other is taken out whole.
        hidden = tuple(sorted({str(folder.absolute()), str(folder.resolve())}, key=len, reverse=True))
        self._task = context.summary["task"]
        standing, last_lines = _standing(context, longest_text, saved_in, seconds or {}, working)
        self._standing = _unseen(standing, hidden)
        self._last_lines = () if last_lines is None else (last_lines,)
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
                f"WHERE YOU STAND\n{json.dumps(_tallies_whole(_outputs_whole(_reasons_whole(_reports_whole(_within_reach(standing, self._longest), standing), standing), standing), standing), indent=1)}",
                "THE EPISODES YOU HAVE BUILT, AS THEIR FOLDERS SAY THEY CAN BE COMMISSIONED\n" + self._episodes,
                *said,
                *self._last_lines,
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


def view(
    summary: dict[str, Any],
    children: Any,
    at: float,
    longest_text: int | None,
    saved_in: Path,
    seconds: dict[int, float] | None = None,
    working: Path | None = None,
) -> View:
    """What the root's model is shown at a go that begins ``at`` seconds into the run, with ``children`` as the go is
    handed them, its outputs and reports kept in ``saved_in``, ``seconds``, by go number, the seconds the run's
    record holds for each go made (none when left out), and ``working``, the run's working folder when it is on this
    machine (None: no file a command names can be told, and every command is its own thing)."""

    return View(_GoContext(summary, {}, children, _built(summary, children), at), longest_text, saved_in, seconds, working)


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
