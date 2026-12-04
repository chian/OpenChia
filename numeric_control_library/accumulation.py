"""Accumulation yield estimator: fit the episode's accumulation curve and stop when it expects no gain.

The estimator reads the whole accumulation record: the starting score, then one
score per observation. There is no window, no step count and no tally of
productive or dry steps; what it uses is how much credit was gained and over
how much exposure.

The fitted curve. With the credit still on offer known (``outstanding_history``)
each observation is taken to find each outstanding credit at one rate, so the
accumulation is the saturating curve that rate draws against what is on offer.
The rate is fitted to the record by maximum likelihood:

    rate = (initial_expectation + credit gained) / exposure
    exposure = outstanding at the start + outstanding before each observation

and the yield expectation is what the fitted curve gives the next observation:

    yield_expectation = outstanding now * rate

With nothing known about what is on offer the fitted curve is the line through
the record, and the yield expectation is its slope:

    yield_expectation = (initial_expectation + credit gained) / (observations + 1)

``initial_expectation`` is the yield expectation before the first observation,
in credit per observation. It is the starting value of this one number, not a
multiplier on it: every observation moves it, a gain up by its size and a dry
observation down, so a record with no gain reads
``initial_expectation / (observations + 1)``.

The episode stops when the yield expectation falls below the score resolution,
the smallest credit that counts, or at once when nothing is outstanding or the
score has reached its ceiling.

Credit can be withdrawn. ``accumulation_curve`` gives the curve to fit for a
record whose score may fall: the most credit held so far. Credit earned back
is not a new gain, and the observations it took are still exposure.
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
    gained: float
    exposure: float
    yield_rate: float
    yield_expectation: float
    stop_below: float
    score_resolution: float
    initial_expectation: float
    outstanding: float | None = None

    def as_record(self) -> dict:
        return {
            "estimator": "accumulation_yield",
            "should_yield": self.should_yield,
            "outcome": self.outcome,
            "score": self.score,
            "max_score": self.max_score,
            "observations": self.observations,
            "gained": self.gained,
            "exposure": self.exposure,
            "yield_rate": self.yield_rate,
            "yield_expectation": self.yield_expectation,
            "stop_below": self.stop_below,
            "score_resolution": self.score_resolution,
            "initial_expectation": self.initial_expectation,
            "outstanding": self.outstanding,
        }


def accumulation_curve(score_record: Iterable[float]) -> tuple[float, ...]:
    """Return the non-decreasing curve to fit for a record that may lose credit."""

    scores = tuple(float(score) for score in score_record)
    if not scores:
        raise ValueError("score_record must contain at least one score")
    held = [scores[0]]
    for score in scores[1:]:
        held.append(max(held[-1], score))
    return tuple(held)


def accumulation_yield(
    score_history: Iterable[float],
    *,
    initial_expectation: float | None = None,
    max_score: float | None = None,
    score_resolution: float = 1.0,
    outstanding_history: Iterable[float] | None = None,
) -> AccumulationYieldReport:
    """Fit one accumulation curve: its starting score, then one score per observation.

    ``outstanding_history`` is the credit the goal still offered at the start
    and after each observation, one value per score. ``initial_expectation``
    defaults to ``max_score``: an episode with a ceiling and no stated start
    expects its whole ceiling from its first observation.
    """

    scores = tuple(float(score) for score in score_history)
    if not scores:
        raise ValueError("score_history must contain at least one score")
    if max_score is not None and (not math.isfinite(max_score) or max_score <= 0.0):
        raise ValueError("max_score must be finite and positive")
    if not math.isfinite(score_resolution) or score_resolution <= 0.0:
        raise ValueError("score_resolution must be finite and positive")
    if any(not math.isfinite(score) or score < 0.0 for score in scores):
        raise ValueError("score_history values must be finite and nonnegative")
    if any(later < earlier for earlier, later in zip(scores, scores[1:])):
        raise ValueError("score_history cannot decrease")
    if initial_expectation is None:
        initial_expectation = max_score
    if initial_expectation is None:
        raise ValueError("an episode without a ceiling must state its initial expectation")
    if not math.isfinite(initial_expectation) or initial_expectation <= 0.0:
        raise ValueError("initial_expectation must be finite and positive")
    outstanding = None
    if outstanding_history is not None:
        offered = tuple(float(value) for value in outstanding_history)
        if len(offered) != len(scores):
            raise ValueError("outstanding_history must hold one value per score")
        if any(not math.isfinite(value) or value < 0.0 for value in offered):
            raise ValueError("outstanding_history values must be finite and nonnegative")
        outstanding = offered[-1]

    observations = len(scores) - 1
    score = scores[-1]
    gained = score - scores[0]
    if outstanding is None:
        exposure = float(observations + 1)
        yield_rate = (initial_expectation + gained) / exposure
        expectation = yield_rate
        nothing_left = False
    else:
        exposure = offered[0] + sum(offered[:-1])
        nothing_left = outstanding < score_resolution or exposure <= 0.0
        yield_rate = 0.0 if exposure <= 0.0 else (initial_expectation + gained) / exposure
        expectation = outstanding * yield_rate
    if max_score is not None and score >= max_score:
        nothing_left = True
    if nothing_left:
        should_yield, outcome = True, "complete"
    elif observations and expectation < score_resolution:
        should_yield, outcome = True, "saturated"
    else:
        should_yield, outcome = False, "continue"
    return AccumulationYieldReport(
        should_yield=should_yield,
        outcome=outcome,
        score=score,
        max_score=max_score,
        observations=observations,
        gained=gained,
        exposure=exposure,
        yield_rate=yield_rate,
        yield_expectation=expectation,
        stop_below=score_resolution,
        score_resolution=score_resolution,
        initial_expectation=initial_expectation,
        outstanding=outstanding,
    )
