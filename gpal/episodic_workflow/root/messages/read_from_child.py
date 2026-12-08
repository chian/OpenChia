"""What the root Episode takes from a child Episode's report.

A child sends its report once, when its own stop rule has ended its run, so
every report read here closes one whole run, and ``goes`` are that run's goes
in order, one entry each: {"go": n, "outcome", "calls"}, n counted from 1, with
every tool call the go made and what came back.

From ``design_child`` the root takes what was found as it stands: the name of
the folder that was written, what each code check of it saw, each element's
sheet from its grader and the scoring sheet that combines them, with what
could not be settled and what is needed. Those are the facts the root weighs
before running the folder or having it revised.

From an Episode built during the run it takes what was found, what could not be
settled and why, and what is needed, as the report gives them: the runner has
already checked that every asked piece stands in found or in not_settled. The
library's ``report_reading.read_report`` sorts every number in what was found
into task scores (rows) and numbers only written, each with why, and counts one
measurement once. A child never asks the task's own truth, since the root takes
every step that uses up something itself, so its row is never "observed":
"simulated" when its row form says so, "calculated" otherwise. Beside them it
takes where the run stopped, from its goes: how many there were and the seconds they
took, the last go that gained (``settings_replay.last_gain``), and the share of
the run's time after it, each go counting the same when a go of the run holds
no time; all of it when no go gained. Nothing a child's report or goes hold
makes this raise.

From ``refine_child`` it takes the report as it stands (the settings now and
what changed, the replay, the test runs, and what is relevant about the
Episode) and the credit that Episode ended with, its last go's: the share of
what there was to gain that the settings it took gained.
"""

from __future__ import annotations

from typing import Any, Mapping

from gpal.episodic_workflow.episode_support.report_reading import read_report
from gpal.episodic_workflow.episode_support.settings_replay import last_gain

from ..yield_estimator import STOPPED
from .msg_to_child import DESIGN_CHILD, REFINE_CHILD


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
    """Where a run stopped: its goes, the seconds they took (None when a go holds none), the last go that gained
    (None when none did), and the share of the run's time after that go, each go counting the same when a go holds
    no time, and the whole of it when no go gained."""

    goes = _credited(goes)
    timed = all(_seconds(go) is not None for go in goes)
    took = [_seconds(go) if timed else 1.0 for go in goes]
    gained = last_gain(goes)
    after = sum(spent for go, spent in zip(goes, took) if gained is None or go["go"] > gained)
    whole = sum(took)
    return {
        "goes": len(goes),
        "seconds": whole if timed else None,
        "last_gain": gained,
        "after_last_gain": after / whole if whole > 0 else 0.0,
    }


def read_from_child(child: str, report: Mapping[str, Any], summary: Mapping[str, Any], goes: Any) -> dict[str, Any]:
    """What the root takes from the report of the child Episode named ``child``; for a built Episode, with its task
    scores, what was only written, and where its run stopped; for refine_child, with the credit it ended with. The root's next go keeps a built
    Episode's whole report where its commands can read it (task_saved.py)."""

    taken = {"found": report["found"], "not_settled": report["not_settled"], "needs": report["needs"]}
    if child == DESIGN_CHILD:
        return taken
    if child == REFINE_CHILD:
        return {**taken, "credit": float(goes[-1]["credit_after"]) if goes else 0.0}
    read = read_report(child, report, summary["claims"], goes, _run(child, summary))
    return {**taken, "rows": read["rows"], "written": read["written"], STOPPED: where_it_stopped(goes)}
