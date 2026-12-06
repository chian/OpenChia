"""When the Episode that designs a child Episode folder has had enough goes.

Designing is getting better until another sitting adds nothing, so there is no
known total to work off. The accumulation yield estimator of
``numeric_control_library`` is fitted to the credit record; it is imported and
not written again.

What it is fitted to. Credit is the checks the folder passed when it was last
checked, so what a sitting did is seen only at the check after it. Each sitting
is one observation (a sitting that changed nothing too, which gained nothing), and
its score is the credit read at the first check that followed it; a sitting no
check has followed yet scores the credit as it stands, which is all that is
known of it so far, and is scored again once a check follows, since the whole
record is fitted afresh after every go. A go whose answer from the model could
not be used is an observation too, an attempt that gained nothing: it scores
what the observation before it scored, so a model whose answers are refused go
after go is seen to be adding nothing. A check is no observation: it changes
nothing in the folder. The starting score is what the folder passed at the last
check made before the first sitting (a revision starts as a copy that may
already pass some), and zero when no check came first. What is outstanding is
the number of checks less the score. The number of checks is the base
``credit_ceiling``, or the number the last check made when that is more: a
check that makes more checks than the base raises the ceiling to what it made.
"""

from __future__ import annotations

import inspect
from typing import Any

from numeric_control_library import accumulation
from numeric_control_library.accumulation import accumulation_curve, accumulation_yield

FORMULA = (
    "The accumulation yield estimator, fitted against the credit still outstanding, as its own description states it "
    "below. Here the score is the most checks the folder has passed so far, its ceiling is the number of checks "
    "(credit_ceiling, or the number the last check made when that is more), and the outstanding credit is the ceiling "
    "less the score. One observation is one sitting, scored with the credit read at the first check after it, or "
    "with the credit as it stands while no check has followed it; a go whose answer from the model was refused is an "
    "observation that gained nothing, scored as the observation before it; a go that only checks the folder is no "
    "observation. The starting score is the credit of the last "
    'check made before the first sitting, or zero. "expected_next_gain" is the estimator\'s yield expectation, the '
    'outstanding credit times the fitted rate; "upper" is the outstanding credit, the most another sitting can add, '
    "since this estimator gives an expectation and no bound of its own. The Episode stops when the estimator's own "
    "report says it should yield.\n" + inspect.cleandoc(accumulation.__doc__)
)

SETTINGS: dict[str, Any] = {
    # The checks of gpal.episodic_workflow.episode_support.episode_folder_checks: folder_loads, runs_its_own_chain, credit_responds,
    # estimator_behaviour, asked_is_offered, report_is_a_report. A check that makes more than this many raises
    # the ceiling to what it made.
    "credit_ceiling": 6,
    # The credit expected from the first sitting, in checks. None is the estimator's own default, the whole
    # ceiling: every check is expected to pass after the first sitting.
    "initial_expectation": None,
    # The expected gain below which another sitting is not worth it: half a check. A score rises by whole
    # checks, so one check is the smallest gain there is; at 1.0 the last outstanding check would never be
    # worth another sitting, since one check at a rate below 1 is always expected to give less than one.
    "score_resolution": 0.5,
}


_PENDING = "pending"  # a sitting no check has followed yet
_REFUSED = "refused"  # a go whose answer from the model could not be used: it scores what came before it


def _scores(record: list[dict[str, Any]]) -> list[float]:
    """The starting score, then one score per observation: each sitting and each refused go, in order."""

    start = float(record[0]["credit_before"]) if record else 0.0
    observed: list[float | str] = []
    sat = False
    for entry in record:
        did = entry["outcome"].get("did")
        if did == "sitting":
            observed.append(_PENDING)
            sat = True
        elif did == "nothing":
            observed.append(_REFUSED)
        elif did == "check":
            if not sat:
                start = float(entry["credit_after"])
            observed = [float(entry["credit_after"]) if score == _PENDING else score for score in observed]
    now = float(record[-1]["credit_after"]) if record else start
    scores = [start]
    for score in observed:
        scores.append(now if score == _PENDING else scores[-1] if score == _REFUSED else score)
    return scores


def _ceiling(record: list[dict[str, Any]], settings: dict[str, Any]) -> float:
    """The checks there are: the base number, or what the last check made when that is more."""

    made = [len(entry["outcome"]["checks"]) for entry in record if entry["outcome"].get("did") == "check"]
    return float(max(settings["credit_ceiling"], made[-1] if made else 0))


def fit(record: list[dict[str, Any]], settings: dict[str, Any]) -> dict[str, Any]:
    """The library's report on the record. Fitted once more sittings are held than there is a rate to fit."""

    held = accumulation_curve(_scores(record))
    ceiling = _ceiling(record, settings)
    report = accumulation_yield(
        held,
        initial_expectation=settings["initial_expectation"],
        max_score=ceiling,
        score_resolution=settings["score_resolution"],
        outstanding_history=[max(0.0, ceiling - score) for score in held],
    )
    fitted = report.observations > 1
    return {
        "fitted": fitted,
        "yield_rate": report.yield_rate if fitted else None,
        "expected_next_gain": report.yield_expectation if fitted else None,
        "upper": report.outstanding if fitted else None,
        "accumulation_report": report.as_record(),
    }


def should_stop(fit_result: dict[str, Any], settings: dict[str, Any]) -> bool:
    return bool(fit_result["accumulation_report"]["should_yield"])
