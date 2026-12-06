"""The root Episode's yield estimator and stop rule.

Every go of the root is observed, because every go is a choice the root made
and each says something about whether more work will bring more credit. A go
is idle when the root chose end, and working otherwise: reading the task,
naming claims, designing, running, carrying out, entering, looking inside. A
model answer that could not be used is a working go that gained nothing: the
root tried. So a root that keeps working without gaining is seen to gain
nothing, and a root that keeps choosing end is seen to stop working; neither
is hidden from the fit.

Two things are fitted. How much of what is left a working go earns, from what
each working go gained against what was left before it. And how often a go is
working at all. Their product with what is left now is what the next go is
expected to earn.

What there is to earn comes from the claims the root named: its credit (held)
can reach twice the sum of their weights. With no claims named, what is left
is taken as one whole. The stop compares the hopeful end of that expectation
with the smallest gain worth having: one change that matters on the claim
where that is least, but never more than a coarse share of the whole limit, so
a claim that is only pass or fail does not make every small gain look too
small to wait for.
"""

from __future__ import annotations

import math
from typing import Any

FORMULA = (
    "Every go is observed. A go is idle when its choice was end, and working otherwise; an answer that could not "
    "be used is a working go that gained nothing. limit is twice the sum of the weights of the claims named (1 "
    "while none is named), and left_to_earn is limit minus the credit now. share_earned_per_working_go is fitted "
    "by least squares through the origin over all working goes, gain(go) = share_earned_per_working_go * (what "
    "was left before it), each working go weighing rate_memory times the one after it, starting from "
    "imagined_goes imagined working goes that each gained imagined_share of the limit. share_of_goes_working is "
    "the mean of 1 for a working go and 0 for an idle one over all goes, each weighing acting_memory times the "
    "one after it, starting from imagined_goes imagined working goes. expected_next_gain = share_of_goes_working "
    "* max(share_earned_per_working_go, 0) * left_to_earn, and upper = share_of_goes_working * "
    "max(share_earned_per_working_go + error_widths * its standard error, 0) * left_to_earn. It is fitted once "
    "more than 2 goes are held. smallest_gain is one change that matters on the claim where that is smallest, "
    "weight * change_that_matters / |target - without_work| (1 while no claim is named). Stop when upper < "
    "stop_below_gains * min(smallest_gain, coarsest_gain * limit)."
)

SETTINGS = {
    "rate_memory": 0.7,
    "acting_memory": 0.5,
    "imagined_goes": 2.0,
    "imagined_share": 0.25,
    "error_widths": 2.0,
    "stop_below_gains": 0.5,
    "coarsest_gain": 0.1,
}

FITTED_PARAMETERS = 2


def _claims(record: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The claims as first named; they are fixed once named."""

    return next(
        (
            list(entry["outcome"]["claims"])
            for entry in record
            if entry["outcome"].get("choice") == "name_claims" and entry["outcome"].get("claims")
        ),
        [],
    )


def _working(outcome: dict[str, Any]) -> bool:
    return outcome.get("choice") != "end"


def _credit_limit(claims: list[dict[str, Any]]) -> float:
    if not claims:
        return 1.0
    return 2.0 * math.fsum(float(claim["weight"]) for claim in claims)


def _smallest_gain(claims: list[dict[str, Any]]) -> float:
    """One change that matters on a claim moves its sheet by this much of held."""

    if not claims:
        return 1.0
    return min(
        float(claim["weight"]) * float(claim["change_that_matters"]) / abs(float(claim["target"]) - float(claim["without_work"]))
        for claim in claims
    )


def _share_earned(working: list[dict[str, Any]], limit: float, settings: dict[str, Any]) -> tuple[float, float]:
    """The share of what is left that a working go earns, and its standard error."""

    gains = [float(entry["credit_after"]) - float(entry["credit_before"]) for entry in working]
    left_before = [max(limit - float(entry["credit_before"]), 0.0) for entry in working]
    count = len(working)
    weights = [settings["rate_memory"] ** (count - 1 - index) for index in range(count)]
    imagined_weight = settings["imagined_goes"] * settings["rate_memory"] ** count
    imagined_gain = settings["imagined_share"] * limit
    squares = imagined_weight * limit * limit + math.fsum(w * left * left for w, left in zip(weights, left_before))
    products = imagined_weight * limit * imagined_gain + math.fsum(
        w * left * gain for w, left, gain in zip(weights, left_before, gains)
    )
    share = products / squares
    spread = imagined_weight * (imagined_gain - share * limit) ** 2 + math.fsum(
        w * (gain - share * left) ** 2 for w, left, gain in zip(weights, left_before, gains)
    )
    # The imagined goes count as observations, so the fit has some freedom even before any go is working.
    freedom = max(imagined_weight + math.fsum(weights) - 1.0, 1e-9)
    return share, math.sqrt(spread / freedom / squares)


def _share_working(record: list[dict[str, Any]], settings: dict[str, Any]) -> float:
    """The weighted mean of 1 for a working go and 0 for an idle one, recent goes weighing most."""

    total = len(record)
    weights = [settings["acting_memory"] ** (total - 1 - index) for index in range(total)]
    imagined = settings["imagined_goes"] * settings["acting_memory"] ** total
    working = math.fsum(w for w, entry in zip(weights, record) if _working(entry["outcome"]))
    return (imagined + working) / (imagined + math.fsum(weights))


def fit(record: list[dict[str, Any]], settings: dict[str, Any]) -> dict[str, Any]:
    """Fit FORMULA to the record of the root's goes."""

    if len(record) <= FITTED_PARAMETERS:
        return {"fitted": False, "expected_next_gain": None, "upper": None, "observed_goes": len(record)}
    claims = _claims(record)
    limit = _credit_limit(claims)
    working = [entry for entry in record if _working(entry["outcome"])]
    share, share_error = _share_earned(working, limit, settings)
    acting = _share_working(record, settings)
    left_now = max(limit - float(record[-1]["credit_after"]), 0.0)
    return {
        "fitted": True,
        "expected_next_gain": acting * max(share, 0.0) * left_now,
        "upper": acting * max(share + settings["error_widths"] * share_error, 0.0) * left_now,
        "share_earned_per_working_go": share,
        "share_of_goes_working": acting,
        "left_to_earn": left_now,
        "limit": limit,
        "smallest_gain": _smallest_gain(claims),
        "observed_goes": len(record),
    }


def should_stop(fit_result: dict[str, Any], settings: dict[str, Any]) -> bool:
    worth_having = min(fit_result["smallest_gain"], settings["coarsest_gain"] * fit_result["limit"])
    return fit_result["upper"] < settings["stop_below_gains"] * worth_having
