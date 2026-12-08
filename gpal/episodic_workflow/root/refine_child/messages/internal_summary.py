"""Where the tuning of one Episode's stop rule stands, as the next choice needs it.

The record replayed is the latest there is: the run the parent gave, then each
test run that came back with goes. The best settings start as those the first
record ran under and become those of each try taken, whatever record it was
taken on. A try is measured on the record it was made on; the scores of the
best taken on the latest record that has one are what credit reads.

A replay's own walk, go by go, is left out of every outcome: what a try
showed is where it stops, what it keeps and saves, and its score.
"""

from __future__ import annotations

import json

from gpal.episodic_workflow.episode_support.settings_replay import held_credit

from ..credit import scores_of, share
from .read_from_parent import RUN_UNREAD

# The record the parent gave is named 0; a test run's record is named by the go that made it.
GIVEN_RUN = 0
# How a run ended, in the runner's words: its own stop, the time it was given, or a failure.
OWN_STOP, TIME_GIVEN, FAILED = "yield_stop", "time_given", "failed"


def _number(value) -> str:
    return "none" if value is None else f"{value:.4g}" if isinstance(value, float) else str(value)


def _settings(value) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def changed(before: dict | None, after: dict) -> str:
    """Each setting of ``after`` that differs from ``before``, as "name from -> to"."""

    return ", ".join(
        f"{name} {_settings(before[name]) if before and name in before else 'not held'} -> {_settings(value)}"
        for name, value in after.items()
        if not before or before.get(name) != value
    ) or "nothing"


def _stops(at) -> str:
    return f"stops at go {at}" if at is not None else "does not stop as far as was looked"


def _try(number: int, outcome: dict, over: dict | None) -> dict:
    """One try as the next choice and the report see it: its go, its line, its score and whether it was taken."""

    head = f"go {number}: try {changed(over, outcome.get('settings') or {})}"
    replay = outcome.get("replay")
    if replay is None:
        return {"go": number, "line": f"{head}: nothing done, {outcome['not_taken']}", "score": None, "taken": False}
    line = (
        f"{head}: {_stops(replay['stopped_at'])}, kept {_number(replay['kept'])}, time saved "
        f"{_number(replay['time_saved'])}, score {_number(replay['score'])}; "
        + ("taken" if outcome["taken"] else f"not taken: {outcome['not_taken']}")
    )
    return {"go": number, "line": line, "score": replay["score"], "taken": bool(outcome["taken"])}


def _test(number: int, outcome: dict) -> dict:
    """One test run: its go, the settings it ran under, how it ended and, when it came back, its goes and needs."""

    entry = (outcome.get("commissioned") or [{}])[0]
    run = {"go": number, "ran": outcome.get("ran"), "seconds_given": outcome.get("seconds")}
    if "failed" in entry:
        return run | {"ended_by": FAILED, "failed": entry["failed"], "goes": []}
    taken = entry.get("taken") or {}
    return run | {"ended_by": entry.get("ended_by", OWN_STOP), "goes": taken.get("goes") or [], "needs": taken.get("needs") or []}


def test_line(run: dict) -> str:
    if run["ended_by"] == FAILED:
        return f"go {run['go']}: the test run failed: {run['failed']}"
    goes = run["goes"]
    ended = "by the time given" if run["ended_by"] == TIME_GIVEN else "by its own stop"
    if not goes:
        return f"go {run['go']}: the test run ended {ended} after no go"
    return (
        f"go {run['go']}: the test run ended {ended} after {len(goes)} goes, credit {_number(goes[0]['credit_before'])} "
        f"at the start and at most {_number(held_credit(goes)[-1])}"
    )


def record_lines(goes: list) -> list[str]:
    """Each go of a record in one line: credit before and after, the most held so far, seconds, what the rule
    expected and whether it stopped."""

    lines = []
    for go, most in zip(goes, held_credit(goes)):
        expected = (go.get("fit") or {}).get("expected_next_gain")
        stop = {True: "stopped", False: "went on", None: "not fitted"}[go.get("stop")]
        seconds = go.get("seconds")
        lines.append(
            f"go {go['go']}: credit {_number(go['credit_before'])} -> {_number(go['credit_after'])}, most held "
            f"{_number(most)}, {'?' if seconds is None else f'{seconds:.1f}'} s, expected {_number(expected)}, {stop}"
        )
    return lines


def _earned_nothing(goes: list) -> bool:
    return bool(goes) and held_credit(goes)[-1] <= goes[0]["credit_before"]


def about(tests: list, given_run: dict | None = None) -> list[dict]:
    """What is relevant about the Episode, each with its evidence: that the run the parent pointed to earned no
    credit, so no setting of its stop rule can help; and of each test run, that it failed, that it earned no credit,
    and each need its own report named. Only what would change what the parent does with the Episode, and nothing
    it found about its task."""

    said = []
    if given_run is not None and _earned_nothing(given_run["goes"]):
        goes = given_run["goes"]
        said.append(
            {
                "what": "it earned no credit in the run replayed, so no setting of its stop rule can help",
                "evidence": f"that run made {len(goes)} goes and its credit never rose above {_number(goes[0]['credit_before'])}",
            }
        )
    for run in tests:
        where = f"the test run of go {run['go']}"
        if run["ended_by"] == FAILED:
            said.append({"what": "the Episode is broken: its run failed", "evidence": f"{where}: {run['failed']}"})
            continue
        goes = run["goes"]
        if _earned_nothing(goes):
            given = run["ended_by"] == TIME_GIVEN
            seconds = sum(go.get("seconds") or 0.0 for go in goes)
            said.append(
                {
                    "what": "it earned no credit" + (f" in the {_number(run['seconds_given'])} seconds given" if given else ""),
                    "evidence": f"{where} made {len(goes)} goes in {seconds:.0f} seconds, ended "
                    + ("by the time given" if given else "by its own stop")
                    + f", and its credit never rose above {_number(goes[0]['credit_before'])}",
                }
            )
        for need in run.get("needs") or []:
            said.append({"what": f"it needs: {need['what']}", "evidence": f"its own report of {where}: {need['why']}"})
    return said


def _standing(records: list, measured: dict, weigh: dict) -> dict | None:
    """The scores credit reads, on the latest record on which the best taken has a score; None when none has."""

    for record in reversed(records):
        found = measured.get(record["from"])
        if not found or found["best"] is None or found["best"]["score"] is None:
            continue
        best = found["best"]
        scores = scores_of(record["goes"], best["ran_would_stop_at"], weigh)
        return {
            "record": record["from"],
            **scores,
            "best": best["score"],
            "share": share(scores["began_from"], scores["after_last_gain"], best["score"]),
            "began_from_stops_at": best["ran_would_stop_at"],
            "best_stops_at": best["stopped_at"],
            "last_gain": best["last_gain"],
            "kept": best["kept"],
            "time_saved": best["time_saved"],
        }
    return None


def internal_summary(given, outcomes):
    """What it was given; the records there are and the latest, the settings the first ran under ("began_from")
    and the best taken; the best's replay on the latest record (None before one is made); the scores credit reads;
    every try and every test run; what is relevant about the Episode; why the run the parent pointed to could not
    be read, when it could not; the settings file last written; and, when the last go's answer could not be used,
    why."""

    records = []
    if "run" in given:
        goes = given["run"]["goes"]
        ended = OWN_STOP if goes[-1].get("stop") else None
        records.append({"from": GIVEN_RUN, "settings": given["run"]["settings"], "goes": goes, "ended_by": ended})
    best = records[0]["settings"] if records else None
    measured: dict = {}
    taken, tries, tests = [], [], []
    written = None
    for number, outcome in enumerate(outcomes, start=1):
        if outcome.get("did") == "try":
            on = outcome.get("on_record")
            if outcome.get("bar"):
                measured[on] = {"best": outcome["bar"]}
            tries.append(_try(number, outcome, best))
            if outcome.get("taken"):
                best = outcome["replay"]["settings"]
                measured[on] = {"best": outcome["replay"]}
                taken.append(number)
                written = outcome["written"]
        elif outcome.get("did") == "test":
            run = _test(number, outcome)
            tests.append(run)
            if run["goes"]:
                records.append({"from": number, "settings": run["ran"], "goes": run["goes"], "ended_by": run["ended_by"]})
                best = best if best is not None else run["ran"]
    record = records[-1] if records else None
    last = outcomes[-1] if outcomes else {}
    return {
        "given": given,
        "records": records,
        "record": record,
        "began_from": records[0]["settings"] if records else None,
        "best": best,
        "best_on_record": (measured.get(record["from"]) or {}).get("best") if record else None,
        "standing": _standing(records, measured, given["refine_for"]),
        "taken": taken,
        "tries": tries,
        "tests": tests,
        "about": about(tests, records[0] if records and records[0]["from"] == GIVEN_RUN else None),
        "run_unread": given.get(RUN_UNREAD),
        "written": written,
        "rejected": last.get("rejected") if last.get("did") == "nothing" else None,
    }
