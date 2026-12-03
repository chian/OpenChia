"""Accumulation yield estimator: stop when the episode's own record says to expect no more.

There is no window and no step count. The estimator reads one accumulation
curve, one score per observation since the accumulation began:

* a *productive* observation raised the score by at least the score resolution;
* the curve starts from ``initial_productive`` productive and ``initial_dry`` dry
  observations (default 1 and 1); every real observation is added to them, so
  the start sets the first expectation and the episode's own record takes over
  as it grows;
* the *yielding rate* is the productive share of observations up to the last
  productive one, counting the initial values;
* the *yield expectation* is the chance that the present dry stretch is only a
  gap at that rate. Every further dry observation multiplies it down.

Without ``outstanding`` the episode stops when the expectation falls below
``efficiency_fraction / (observations + 1) ** 2``. With ``outstanding`` (the
credit the goal still offers) the expected further gain is the expectation times
that credit, and the episode stops when it is below the score resolution, or at
once when nothing is outstanding. A gain restores the expectation.

Credit can be withdrawn. ``accumulation_curve`` turns a record whose score may
fall into the curve the estimator reads: the most credit ever held, or, while
withdrawn credit is still outstanding, the re-earning since the withdrawal.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class AccumulationYieldReport:
    should_yield: bool
    outcome: str
    score: float
    max_score: float | None
    observations: int
    productive_observations: int
    dry_observations: int
    yielding_rate: float
    yield_expectation: float
    stop_below: float
    score_resolution: float
    efficiency_fraction: float
    outstanding: float | None = None
    initial_productive: float = 1.0
    initial_dry: float = 1.0

    def as_record(self) -> dict:
        return {
            "estimator": "accumulation_yield",
            "should_yield": self.should_yield,
            "outcome": self.outcome,
            "score": self.score,
            "max_score": self.max_score,
            "observations": self.observations,
            "productive_observations": self.productive_observations,
            "dry_observations": self.dry_observations,
            "yielding_rate": self.yielding_rate,
            "yield_expectation": self.yield_expectation,
            "stop_below": self.stop_below,
            "score_resolution": self.score_resolution,
            "efficiency_fraction": self.efficiency_fraction,
            "outstanding": self.outstanding,
            "initial_productive": self.initial_productive,
            "initial_dry": self.initial_dry,
        }


def accumulation_curve(
    score_record: Iterable[float], *, score_resolution: float = 1.0
) -> tuple[float, ...]:
    """Return the non-decreasing curve to judge for a record that may lose credit."""

    scores = tuple(float(score) for score in score_record)
    if not scores:
        raise ValueError("score_record must contain at least one score")
    held = [scores[0]]
    reearning: list[float] | None = None
    for score in scores[1:]:
        held.append(max(held[-1], score))
        if held[-1] - score < score_resolution:
            reearning = None
        elif reearning is None or score < reearning[-1]:
            reearning = [score]
        else:
            reearning.append(score)
    return tuple(held if reearning is None else reearning)


def accumulation_yield(
    score_history: Iterable[float],
    *,
    max_score: float | None = None,
    score_resolution: float = 1.0,
    efficiency_fraction: float = 0.5,
    outstanding: float | None = None,
    initial_productive: float = 1.0,
    initial_dry: float = 1.0,
) -> AccumulationYieldReport:
    """Judge one accumulation curve: its starting score, then one score per observation.

    With ``outstanding`` (the credit the goal still offers) the expected further
    gain is the yield expectation times that credit, and the episode stops when
    it is below the score resolution: at once when nothing is outstanding.

    ``initial_productive`` and ``initial_dry`` are where the yield curve starts:
    the productive and dry observations the episode is taken to have before its
    first unit. Every real observation is added to them, so the start sets the
    first expectation and how slowly early dry observations lower it, and the
    episode's own record takes over as it grows.
    """

    scores = tuple(float(score) for score in score_history)
    if not scores:
        raise ValueError("score_history must contain at least one score")
    if max_score is not None and (not math.isfinite(max_score) or max_score <= 0.0):
        raise ValueError("max_score must be finite and positive")
    if not math.isfinite(score_resolution) or score_resolution <= 0.0:
        raise ValueError("score_resolution must be finite and positive")
    if not math.isfinite(efficiency_fraction) or not 0.0 < efficiency_fraction <= 1.0:
        raise ValueError("efficiency_fraction must be in (0, 1]")
    if any(not math.isfinite(score) or score < 0.0 for score in scores):
        raise ValueError("score_history values must be finite and nonnegative")
    if any(later < earlier for earlier, later in zip(scores, scores[1:])):
        raise ValueError("score_history cannot decrease")
    if outstanding is not None and (not math.isfinite(outstanding) or outstanding < 0.0):
        raise ValueError("outstanding must be finite and nonnegative")
    if any(not math.isfinite(value) or value <= 0.0 for value in (initial_productive, initial_dry)):
        raise ValueError("the initial yield curve must be finite and positive")

    gains = [later - earlier for earlier, later in zip(scores, scores[1:])]
    observations = len(gains)
    productive = [index for index, gain in enumerate(gains) if gain >= score_resolution]
    dry = observations - (productive[-1] + 1) if productive else observations
    yielded = len(productive) + initial_productive
    missed = observations - dry - len(productive) + initial_dry
    yielding_rate = yielded / (yielded + missed)
    score = scores[-1]
    if outstanding is None:
        expectation = (1.0 - yielding_rate) ** dry
        stop_below = efficiency_fraction / (observations + 1) ** 2
        nothing_left = max_score is not None and score >= max_score
    else:
        expectation = math.exp(math.lgamma(missed + dry) - math.lgamma(missed)
                               - math.lgamma(yielded + missed + dry) + math.lgamma(yielded + missed))
        nothing_left = outstanding < score_resolution
        stop_below = math.inf if nothing_left else score_resolution / outstanding
    if nothing_left:
        should_yield, outcome = True, "complete"
    elif dry and expectation < stop_below:
        should_yield, outcome = True, "saturated"
    else:
        should_yield, outcome = False, "continue"
    return AccumulationYieldReport(
        should_yield=should_yield,
        outcome=outcome,
        score=score,
        max_score=max_score,
        observations=observations,
        productive_observations=len(productive),
        dry_observations=dry,
        yielding_rate=yielding_rate,
        yield_expectation=expectation,
        stop_below=stop_below,
        score_resolution=score_resolution,
        efficiency_fraction=efficiency_fraction,
        outstanding=outstanding,
        initial_productive=initial_productive,
        initial_dry=initial_dry,
    )
