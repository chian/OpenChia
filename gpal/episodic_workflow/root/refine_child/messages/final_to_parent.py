"""What the refining Episode reports to its parent, once, when its own stop rule ends it.

The settings it took are already in the tuned Episode's settings file, so the
next run of that Episode in this task runs under them: the report says which
file, what changed, and what the replay showed. Of a test run it reports only
how it ended and what is relevant about the Episode (that it is broken, that it
earned nothing, what it needs), never what it found about its task.
"""

from __future__ import annotations

from .internal_summary import FAILED, test_line

OFFERS = {
    "settings": (
        'the settings of the tuned Episode\'s stop rule: {"ran": the settings its first record ran under, "now": the '
        'best taken, "changed": {name: [from, to]}, "written": the path of the settings file written, or None}'
    ),
    "replay": (
        "what the replay of the latest record shows: where the settings it began from stop it, where the settings now "
        "stop it, what that keeps and saves, the last go that gained, and the score before and now"
    ),
    "tests": "how many test runs were made, and how each ended: by its own stop, by the time given, or failed",
    "about_the_episode": (
        "only what is relevant, each {what, evidence} from the record: that the Episode is broken, that it earned no "
        "credit in the time given, or what its own report said it needs"
    ),
}


def _changed(began_from: dict, now: dict) -> dict:
    return {name: [began_from.get(name), value] for name, value in now.items() if began_from.get(name) != value}


def _record_name(record: int) -> str:
    return "the run the parent gave" if record == 0 else f"the test run of go {record}"


def _closest(summary: dict) -> str:
    """Why nothing was taken, with the try that scored highest."""

    if summary["record"] is None:
        return "there was no record to replay: the parent gave no run, and no test run came back with goes"
    replayed = [each for each in summary["tries"] if each["score"] is not None]
    if not replayed:
        return "no try was replayed on the record"
    closest = max(replayed, key=lambda each: each["score"])
    return f"no try was taken; the closest was {closest['line']}"


def _formula_need(summary: dict, episode: str) -> list[dict]:
    """A revision of the formula, when tries were replayed, none was taken, and there was something to gain."""

    on = summary["best_on_record"]
    if summary["taken"] or on is None or not any(each["score"] is not None for each in summary["tries"]):
        return []
    standing = summary["standing"]
    if standing is not None and standing["after_last_gain"] <= standing["began_from"]:
        return []
    return [
        {
            "what": f"a revision of the formula of {episode}'s stop rule (its yield_estimator.py), which this Episode "
            "does not attempt",
            "why": f"on {_record_name(summary['record']['from'])} the last gain was at go {on['last_gain']} and the "
            f"settings it began from stop at go {on['ran_would_stop_at']}; no settings tried stopped after the last "
            f"gain and scored better: {_closest(summary)}",
        }
    ]


def final_to_parent(summary, asked):
    given = summary["given"]
    found, not_settled = {}, {}
    if summary["taken"]:
        found["settings"] = {
            "ran": summary["began_from"],
            "now": summary["best"],
            "changed": _changed(summary["began_from"], summary["best"]),
            "written": summary["written"],
        }
    else:
        not_settled["settings"] = _closest(summary)
    standing = summary["standing"]
    if standing is not None:
        found["replay"] = {
            "record": _record_name(standing["record"]),
            "began_from_stops_at": standing["began_from_stops_at"],
            "now_stops_at": standing["best_stops_at"],
            "kept": standing["kept"],
            "time_saved": standing["time_saved"],
            "last_gain": standing["last_gain"],
            "score_before": standing["began_from"],
            "score_now": standing["best"],
        }
    else:
        not_settled["replay"] = "no record was replayed"
    found["tests"] = {
        "made": len(summary["tests"]),
        "runs": [
            {"go": run["go"], "ended_by": run["ended_by"], "goes": len(run["goes"]), "line": test_line(run)}
            | ({"failed": run["failed"]} if run["ended_by"] == FAILED else {})
            for run in summary["tests"]
        ],
    }
    if summary["about"]:
        found["about_the_episode"] = summary["about"]
    else:
        not_settled["about_the_episode"] = (
            "nothing relevant was seen: no test run failed, earned nothing or came back needing something"
            if summary["tests"]
            else "no test run was made"
        )
    needs = _formula_need(summary, given["episode"])
    if summary["record"] is None:
        needs.append(
            {
                "what": f"a run of {given['episode']} to replay: its last ended run under \"run\", or a test run",
                "why": "without a record there is nothing to replay; " + ("every test run failed" if summary["tests"] else "no test run was made"),
            }
        )
    return {
        "found": {piece: value for piece, value in found.items() if piece in asked},
        "not_settled": {piece: why for piece, why in not_settled.items() if piece in asked},
        "needs": needs,
    }
