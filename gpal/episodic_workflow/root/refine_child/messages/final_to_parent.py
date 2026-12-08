"""What the refining Episode reports to its parent, once, when its own stop rule ends it.

The parent's next choice is to run the tuned Episode again, to leave it as it
was, or to have it designed again. So the report says what came of the whole
tuning, not of each setting tried: under "settings", what changed and what that
does to the run replayed, or one word when no setting tried did better, however
many were tried; and under "about_the_episode", only what would change what the
parent does with the Episode (it earned nothing, it is broken, no setting can
mend its stop rule), each with what shows it, or the one word.

The settings taken are already in the tuned Episode's settings file, so its
next run in this task runs under them. Every try with its replay, and how each
test run ended, stay with this Episode: they are what its own next go reads.
"""

from __future__ import annotations

from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK, NOT_LOOKED, NOTHING_THERE

OFFERS = {
    "settings": (
        'what came of the tuning: found as {"changed": {name: [from, to]}, "effect": what that does to the run '
        'replayed, in words made by code}, or found as "nothing_there" when no setting tried did better than those '
        'it had, however many were tried; not settled, with "could_not_look" and what the failure said, when the '
        'run could not be read or replayed, and with "not_looked" when there was no run to replay or none was tried'
    ),
    "about_the_episode": (
        "only what would change what the parent does with the Episode, each {what, evidence}: that it earned no "
        "credit in the run replayed, so no setting of its stop rule can help; that it is broken; that no setting "
        'stops it after its last gain, so its formula would have to be revised; what its own report said it needs; '
        'or "nothing_there" when nothing of the kind was seen'
    ),
}


def _changed(began_from: dict, now: dict) -> dict:
    return {name: [began_from.get(name), value] for name, value in now.items() if began_from.get(name) != value}


def _go(at) -> str:
    return f"at go {at}" if at is not None else "nowhere as far as was looked"


def effect(standing: dict) -> str:
    """What the settings taken do to the run replayed, in words: where its rule now ends that run and where it did,
    where its last gain was, and what share of its credit and of its time that keeps and saves."""

    kept, saved = standing["kept"], standing["time_saved"]
    keeps = "has no credit to keep" if kept is None else f"keeps {kept:.2f} of its credit"
    saves = "saves a share of its time that was not measured" if saved is None else f"saves {saved:.2f} of its time"
    return (
        f"its rule now ends the run replayed {_go(standing['best_stops_at'])} in place of "
        f"{_go(standing['began_from_stops_at'])} (its last gain was {_go(standing['last_gain'])}), which {keeps} "
        f"and {saves}"
    )


def _formula(summary: dict) -> list[dict]:
    """That the formula would have to be revised, when tries were replayed, none was taken, and there was something
    to gain: no setting tried stopped the run after its last gain and scored better."""

    on, standing = summary["best_on_record"], summary["standing"]
    if summary["taken"] or on is None or not any(each["score"] is not None for each in summary["tries"]):
        return []
    if standing is not None and standing["after_last_gain"] <= standing["began_from"]:
        return []
    return [
        {
            "what": "no setting tried stops it after its last gain and scores better, so the formula of its stop rule "
            "(its yield_estimator.py) would have to be revised, which this Episode does not attempt",
            "evidence": f"in the run replayed the last gain was {_go(on['last_gain'])} and the settings it began from "
            f"stop {_go(on['ran_would_stop_at'])}",
        }
    ]


def _settings(summary: dict) -> tuple[bool, object]:
    """Whether the tuning is settled, with what came of it or why it is not."""

    if summary["taken"] and summary["standing"] is not None:
        return True, {"changed": _changed(summary["began_from"], summary["best"]), "effect": effect(summary["standing"])}
    if summary["record"] is None:
        if summary["run_unread"]:
            return False, f"{COULD_NOT_LOOK}: the record of its last run could not be read: {summary['run_unread']}"
        failed = "every test run failed" if summary["tests"] else "the parent pointed to no run, and no test run was made"
        return False, f"{NOT_LOOKED}: there was no run to replay: {failed}"
    if not any(each["score"] is not None for each in summary["tries"]):
        return False, f"{NOT_LOOKED}: no setting was replayed on the run"
    return True, NOTHING_THERE


def final_to_parent(summary, asked):
    found, not_settled = {}, {}
    settled, came = _settings(summary)
    (found if settled else not_settled)["settings"] = came
    found["about_the_episode"] = [*summary["about"], *_formula(summary)] or NOTHING_THERE
    return {
        "found": {piece: value for piece, value in found.items() if piece in asked},
        "not_settled": {piece: why for piece, why in not_settled.items() if piece in asked},
        "needs": [],
    }
