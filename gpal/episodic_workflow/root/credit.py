"""The root Episode's credit: how much its claims now hold.

Nobody commissions the root, so nobody above it says what counts as closer.
Its own claims do: the quantities the task statement says the work is judged
on, named once and then fixed. Numbers reach a claim only as rows, each traced
by code to what a command printed, whether a command of a built Episode or one
the root carried out itself. For each claim, moving is how far the rows have
shown the quantity toward its target, and knowing is how many different results
have shown it at all, each adding less than the one before.
The summary's sheets come from ``sheets`` here, so the credit and what
the root is shown are the same numbers.
"""

from __future__ import annotations

import math
from typing import Any, Mapping, Sequence

MEANING = (
    "How much your claims hold. Each claim you named from the task statement holds two things, each between 0 and 1. "
    "Moving is the furthest any row has shown the quantity from its value with no work done toward its target, as a "
    "share of the way; a value past the target counts as the target. Knowing is 1 - 1/sqrt(1 + n), where n is the "
    "number of different results that showed a row for the claim: a run of a built Episode, or your own carrying "
    "out of a command (the runs of 'root'). A result counts whichever way it came out, and a second number from the "
    "same run adds nothing. Your credit is the sum over claims of "
    "weight * (knowing + moving), so the most it can be is twice the sum of the weights. For example, one claim of "
    "weight 1 with without_work 0 and target 10, and one run that printed 5 for it, holds 1 - 1/sqrt(2) = 0.29 for "
    "knowing and 0.5 for moving: 0.79. A second run that printed 3 raises knowing to 1 - 1/sqrt(3) = 0.42 and leaves "
    "moving at 0.5: 0.92. A number that only stands written somewhere is not a row and holds nothing. Before any "
    "claim is named your credit is 0."
)


def _share(claim: Mapping[str, Any], value: float) -> float:
    """How far ``value`` stands from the claim's value with no work toward its target, between 0 and 1."""

    if math.isnan(value):
        return 0.0
    without_work, target = float(claim["without_work"]), float(claim["target"])
    if target == without_work:
        reached = value >= target if claim["better"] == "higher" else value <= target
        return 1.0 if reached else 0.0
    return min(max((value - without_work) / (target - without_work), 0.0), 1.0)


def sheets(claims: Sequence[Mapping[str, Any]], rows: Sequence[Mapping[str, Any]]) -> dict[str, dict[str, Any]]:
    """For each claim by name: knowing, moving, the value of its latest row (or None) and how many runs showed it.

    ``rows`` are in the order they were entered, so the latest row is the last one for the claim.
    """

    result: dict[str, dict[str, Any]] = {}
    for claim in claims:
        own = [row for row in rows if row["claim"] == claim["name"]]
        runs = len({(row["episode"], row["run"]) for row in own})
        result[claim["name"]] = {
            "knowing": 1.0 - 1.0 / math.sqrt(1.0 + runs),
            "moving": max((_share(claim, float(row["value"])) for row in own), default=0.0),
            "stands_at": own[-1]["value"] if own else None,
            "runs": runs,
        }
    return result


def held(claims: Sequence[Mapping[str, Any]], rows: Sequence[Mapping[str, Any]]) -> float:
    """The sum over claims of weight * (knowing + moving)."""

    shown = sheets(claims, rows)
    return sum((float(claim["weight"]) * (shown[claim["name"]]["knowing"] + shown[claim["name"]]["moving"]) for claim in claims), 0.0)


def most(claims: Sequence[Mapping[str, Any]]) -> float:
    """The most ``held`` can be: twice the sum of the weights."""

    return 2.0 * sum((float(claim["weight"]) for claim in claims), 0.0)


def credit(summary: Mapping[str, Any]) -> float:
    """What the root's claims hold as it stands, from the claims and rows in its summary."""

    return held(summary["claims"], summary["rows"])
