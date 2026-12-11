"""What the root Episode takes from a child Episode's report.

A child sends its report once, when its own stop rule has ended its run, so
every report read here closes one whole run, and ``goes`` are that run's goes
in order, one entry each: {"go", "outcome", "calls"}, n counted from 1. Of them
the root reads only the credit before and after each go and the time each
took, for where the run stopped; what a go did, and every call it made, stays
with the child.

From ``design_child`` the root takes what came of the whole design: the name of
the folder, whether it is ready to run (under found with what showed it, or
under not_settled with the parts that fail and how, or the word for a folder no
real go was made of), and the share of each level of its tests. Those are what
the root's next choice turns on: to run the folder, to have it revised, or to
do the work itself. ``design_held`` is that report as the root keeps it. What
each check saw and the graders' sheets stay with the designing Episode.

From an Episode built during the run it takes what was found, what could not be
settled and why, and what is needed, as the report gives them: the runner has
already checked that every asked piece stands in found or in not_settled. The
library's ``report_reading.read_report`` sorts every number in what was found
into task scores (rows) and numbers only written, each with why, and counts one
measurement once; it reads what the report itself holds, each task score with
the command and the printed line that show it, and no go of the child. A child never asks the task's own truth, since the root takes
every step that uses up something itself, so its row is never "observed":
"simulated" when its row form says so, "calculated" otherwise. A number reported
for a measure held by the judge is listed as written, with why: code alone
works out that measure's score. Beside them it
takes where the run stopped, from its goes, as two choices of the root turn on
it: the seconds they took, and the share of the run's time after the last go
that gained (``settings_replay.last_gain``), each go counting the same when a
go of the run holds no time; all of it when no go gained. Nothing a child's report or goes hold
makes this raise.
"""

from __future__ import annotations

from typing import Any, Mapping

from gpal.episodic_workflow.episode_support.report_reading import read_report
from gpal.episodic_workflow.episode_support.settings_replay import last_gain

from ..credit import held_by_judge
from ..yield_estimator import STOPPED
from .msg_to_child import DESIGN_CHILD

# Why a number a built Episode reported for a measure held by the judge is not a task score.
HELD_SAID = (
    "the measure is held by the judge: its score is worked out by code, by the stand-in judge's reading of the file the "
    "judge reads, so a number reported for it is not a task score"
)


def _run(child: str, summary: Mapping[str, Any]) -> int:
    """This run's count among the runs of ``child``: the runs the summary has seen end, and this one."""

    return summary["episodes"].get(child, {"runs": 0})["runs"] + 1


def _number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _seconds(go: Mapping[str, Any]) -> float | None:
    return float(go["seconds"]) if _number(go.get("seconds")) else None


def _credited(goes: Any) -> list[Mapping[str, Any]]:
    """The goes that say their number and the credit before and after them, as the system hands every go; what else
    a list of goes may hold is not read."""

    listed = goes if isinstance(goes, list) else []
    return [
        go
        for go in listed
        if isinstance(go, Mapping) and isinstance(go.get("go"), int) and _number(go.get("credit_before")) and _number(go.get("credit_after"))
    ]


def where_it_stopped(goes: Any) -> dict[str, Any]:
    """Where a run stopped, as the root's choices turn on it: the seconds its goes took (None when a go holds none),
    which another run of it is weighed against the time left by, and the share of the run's time after the last go
    that gained, which is what having its stop rule tuned would save; each go counts the same when a go holds no
    time, and the share is the whole of it when no go gained."""

    goes = _credited(goes)
    timed = all(_seconds(go) is not None for go in goes)
    took = [_seconds(go) if timed else 1.0 for go in goes]
    gained = last_gain(goes)
    after = sum(spent for go, spent in zip(goes, took) if gained is None or go["go"] > gained)
    whole = sum(took)
    return {"seconds": whole if timed else None, "after_last_gain": after / whole if whole > 0 else 0.0}


def design_held(taken: Mapping[str, Any]) -> dict[str, Any]:
    """A design's report as the root keeps it: the folder's name and the share of each level of its tests, with
    "ready" (what showed that it is ready to run) or "not_ready" (the parts that fail and how, or why nothing can
    be said of how it runs)."""

    found, not_settled = taken["found"], taken["not_settled"]
    held = {part: found[part] for part in ("episode", "levels") if part in found}
    if "ready" in found:
        held["ready"] = found["ready"]
    elif "ready" in not_settled:
        held["not_ready"] = not_settled["ready"]
    return held


def read_from_child(child: str, report: Mapping[str, Any], summary: Mapping[str, Any], goes: Any) -> dict[str, Any]:
    """What the root takes from the report of the child Episode named ``child``; for a built Episode, with its task
    scores, what was only written, and where its run stopped."""

    taken = {"found": report["found"], "not_settled": report["not_settled"], "needs": report["needs"]}
    if child == DESIGN_CHILD:
        return taken
    read = read_report(child, report, summary["measures"], _run(child, summary))
    held = {measure["name"] for measure in summary["measures"] if held_by_judge(measure)}
    rows = [row for row in read["rows"] if row["measure"] not in held]
    judged = [{"where": row["measure"], "value": row["value"], "why": HELD_SAID} for row in read["rows"] if row["measure"] in held]
    return {**taken, "rows": rows, "written": [*read["written"], *judged], STOPPED: where_it_stopped(goes)}
