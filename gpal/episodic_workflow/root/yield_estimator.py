"""The root Episode's yield estimator and stop rule.

The root's go is one choice, and only some choices bear on what is left to
earn. An attempt is a go that goes after rows: a run of built Episodes, an
enter that names numbers from a carried-out step's output, or a design that
commissions design_child (what it earns shows in the runs that follow, so a
root that only keeps designing is observed too). What each attempt earned says
how much of what is left an attempt earns. An attempt that failed brought no
row, so it earned nothing.
A go that did nothing, a chosen end or a model answer that was refused, is an
observed zero: it says nothing about what an attempt earns, so it is fitted
apart as how often a go attempts at all. It counts from the first go, before
any claim is named. Every other go (reading the task, naming claims, carrying
out a step, looking inside) is no observation.

What there is to earn comes from the claims the root named: its credit (held)
can reach twice the sum of their weights. With no claims named, what is left
is taken as one whole.
"""

from __future__ import annotations

import math
from typing import Any

from .messages.msg_to_child import DESIGN_CHILD

FORMULA = (
    "expected credit of the next go = share_of_goes_attempting * share_earned_per_attempt * left_to_earn. "
    "left_to_earn is the limit, twice the sum of the weights of the claims named (1 while none is named), minus "
    "the credit now. An attempt is a go whose choice was run or enter, or a design that commissioned "
    "design_child; an attempt that failed gained nothing. share_earned_per_attempt is fitted by least squares "
    "through the origin to the attempts, gain(attempt) = share_earned_per_attempt * (what was left before it), "
    "each attempt weighing rate_memory times the one after it, starting from imagined_goes imagined attempts "
    "that each gained imagined_share of the whole limit. share_of_goes_attempting is the mean of 1 for an "
    "attempt and 0 for a go that did nothing (chose end, or was refused), over those goes, each weighing acting_memory times the one after "
    "it, starting from imagined_goes imagined attempts. Other goes are not observed. "
    "upper = share_of_goes_attempting * (share_earned_per_attempt + error_widths * its standard error) * "
    "left_to_earn. Stop when upper < stop_below_gains * smallest_gain, where smallest_gain is one change that "
    "matters on the claim where that is smallest: weight * change_that_matters / |target - without_work| (1 while no claim is named)."
)

SETTINGS = {
    "rate_memory": 0.7,
    "acting_memory": 0.5,
    "imagined_goes": 2.0,
    "imagined_share": 0.25,
    "error_widths": 2.0,
    "stop_below_gains": 0.5,
}

ATTEMPTS = ("run", "enter")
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


def _is_attempt(outcome: dict[str, Any]) -> bool:
    if outcome.get("nothing_done"):
        return False
    if outcome.get("choice") == "design":
        return any(item.get("child") == DESIGN_CHILD for item in outcome.get("commissioned", []))
    return outcome.get("choice") in ATTEMPTS


def _observed(outcome: dict[str, Any]) -> bool:
    return bool(outcome.get("nothing_done")) or _is_attempt(outcome)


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


def _not_fitted(observed: int) -> dict[str, Any]:
    return {"fitted": False, "expected_next_gain": None, "upper": None, "observed_goes": observed}


def fit(record: list[dict[str, Any]], settings: dict[str, Any]) -> dict[str, Any]:
    """Fit FORMULA to the record of the root's goes."""

    claims = _claims(record)
    observed = [entry for entry in record if _observed(entry["outcome"])]
    if len(observed) <= FITTED_PARAMETERS:
        return _not_fitted(len(observed))
    limit, smallest_gain = _credit_limit(claims), _smallest_gain(claims)
    attempts = [entry for entry in observed if _is_attempt(entry["outcome"])]
    left_now = max(limit - float(record[-1]["credit_after"]), 0.0)

    gains = [float(entry["credit_after"]) - float(entry["credit_before"]) for entry in attempts]
    left_before = [max(limit - float(entry["credit_before"]), 0.0) for entry in attempts]
    count = len(attempts)
    weights = [settings["rate_memory"] ** (count - 1 - index) for index in range(count)]
    imagined_weight = settings["imagined_goes"] * settings["rate_memory"] ** count
    imagined_gain = settings["imagined_share"] * limit
    squares = imagined_weight * limit * limit + math.fsum(w * left * left for w, left in zip(weights, left_before))
    products = imagined_weight * limit * imagined_gain + math.fsum(w * left * gain for w, left, gain in zip(weights, left_before, gains))
    share = products / squares
    spread = imagined_weight * (imagined_gain - share * limit) ** 2 + math.fsum(
        w * (gain - share * left) ** 2 for w, left, gain in zip(weights, left_before, gains)
    )
    freedom = max(imagined_weight + math.fsum(weights) - 1.0, 1e-9)
    share_error = math.sqrt(spread / freedom / squares)

    total = len(observed)
    go_weights = [settings["acting_memory"] ** (total - 1 - index) for index in range(total)]
    imagined_acting = settings["imagined_goes"] * settings["acting_memory"] ** total
    attempting = (
        imagined_acting + math.fsum(w for w, entry in zip(go_weights, observed) if _is_attempt(entry["outcome"]))
    ) / (imagined_acting + math.fsum(go_weights))

    return {
        "fitted": True,
        "expected_next_gain": attempting * max(share, 0.0) * left_now,
        "upper": attempting * max(share + settings["error_widths"] * share_error, 0.0) * left_now,
        "share_earned_per_attempt": share,
        "share_of_goes_attempting": attempting,
        "left_to_earn": left_now,
        "smallest_gain": smallest_gain,
        "observed_goes": total,
    }


def should_stop(fit_result: dict[str, Any], settings: dict[str, Any]) -> bool:
    return fit_result["upper"] < settings["stop_below_gains"] * fit_result["smallest_gain"]
