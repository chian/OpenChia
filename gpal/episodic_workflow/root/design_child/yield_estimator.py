"""When the Episode that designs a child Episode folder has had enough goes.

Designing a folder is a job with a finite target, not an open search: the
folder is done when every column of its scoring sheet is full. So the estimator
is the library's completion estimator
(``gpal.episodic_workflow.episode_support.completion``), whose forecast of the next gain is
limited by the distance left to the target and is exactly zero at it. An
estimator for an open search, which expects of the next go the average gain per
go so far, ends a design whose every go is one step at a fixed count of goes
whatever it is doing, since one step adds only a few hundredths of the way.

The credit is the scoring sheet's, a product over its columns, so the same
step in one column's share is worth little near the bottom and much near the
top: with epsilon 0.5 and nine columns each of weight 1, four full and five at
nothing give 15 of the most 511, though nearly half the columns are full. The estimator therefore reads the
credit as progress, log(1 + credit) / log(1 + most), where each column adds its
own part: 15 of 511 is log 16 / log 512 = 0.44. "most" is what the library's
``scoring_sheet`` gives as most when every column is there and full, read from
it and not written here. Progress runs from 0 to 1, and 1 is the target.

An action is a go that did something: a write, a patch, a check, a read, a
search, a lookup of examples, a try (a real run of the folder) or a replay of its stop rule over the
recorded runs. Each is observed with the signed rise of progress it made and the real
time it ended, so a quick read weighs as the short time it took and a long
stretch of goes that add nothing wears the forecast down. A go that did nothing
(an answer from the model that could not be used, an ask refused in front of the
model service) added nothing: it is observed as a zero with its time, like every
other go that added nothing, so a design whose answers keep coming to nothing
is fitted and stopped by its estimator like any other.

A credit that falls (a grader whose answer could not be used leaves its column
out, a regraded folder may be judged lower) is observed as the fall it is: it
reopens the distance left.

Time is read in the mean span of one action (``MEAN_SPAN``), not in the span of
the first one, which is the estimator's own default. A design's first action is
often a read or a lookup of a second or two, and its writes take a minute each,
with their tests and graders. Read in units of that first second, eleven goes
looked like seven hundred units with a gain only every seventy: three designs
were stopped on the very go of their largest gain, with required files not yet
written. Replayed in the mean span the same records are not stopped while they
gain, and a design that has gone flat still is.

The forecast is not known when the record holds no usable times (an old record)
or the fit cannot be made: that is not a zero, the run asks no stop of it, and
only reaching the target ends such a design.
"""

from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

from gpal.episodic_workflow.episode_support.episode_graders import ELEMENTS, MEASURED_COLUMNS, scoring_sheet
from gpal.episodic_workflow.episode_support.completion import (
    MEAN_SPAN,
    PROGRESS_TIME_VERSION,
    STATUS_NORMAL,
    CompletionYieldEstimator,
    predicted_gain_upper_bound,
)

FORMULA = (
    "progress p = log(1 + credit) / log(1 + most), where most is the scoring sheet's most with every column there "
    "and full; p runs from 0 (nothing met, no check passed) to 1 (every column full), each column adding its own part, "
    "and 1 is the target. The fit is the library's completion estimator "
    "(gpal.episodic_workflow.episode_support.completion.CompletionYieldEstimator) with the progress before the record's first go as "
    "its initial credit and 1 as its target. Each action (a write, a patch, a check, a read, a search, a lookup, a try or a replay, in order) is "
    "observed with the signed rise of progress it made, p after it minus p before it, a fall included, and with the "
    "seconds from the start of the record's first go to the end of the action as its real time; a go that did "
    "nothing is observed as a go that added nothing, with its time. The estimator fits a declining rate of gain against real time to the whole "
    "history and forecasts the gain of the next action as a band (expected_next_gain, lower, upper) at the "
    "certainty uncertainty_alpha sets, limited by the progress left, remaining = 1 - p, and exactly zero at the "
    "target. Stop when the band is known and its upper bound is at or below continuation_cost; a band that is not "
    "known (no usable times in the record, or a fit that cannot be made) never stops the design. With no action the "
    "record is not fitted. For example, with continuation_cost 0.02 and uncertainty_alpha 0.05: twelve writes a "
    "minute apart that each add 1/30 of the way (p 0.4) expect 0.031 with upper 0.128 and go on; if every write "
    "after them, at the same pace, adds nothing, the upper bound falls, not evenly (0.115 after the first, 0.054 "
    "after the tenth, 0.021 after the seventeenth), and the rule ends the design at the eighteenth flat write, upper "
    "0.019; thirty such gaining writes reach p 1, where the forecast is exactly zero and the rule stops."
)

SETTINGS: dict[str, Any] = {
    # The smallest progress, from 0 to 1, worth one more go: the design is ended when even the upper bound of what the
    # next go is expected to add is at or below it. The forecast is limited by the progress left, so it also ends a
    # design that is within this distance of the target.
    "continuation_cost": 0.02,
    # The estimator's own setting for the certainty of its band: the band is its 1 - uncertainty_alpha band.
    "uncertainty_alpha": 0.05,
}

# What a go did when it did something: only these goes are actions.
ACTIONS = ("write", "patch", "check", "read", "search", "lookup", "try", "replay")
TARGET = 1.0
# Every receipt is of this one record, so its run, Episode and boot are named the same in each.
SAME_CLOCK = "design_child_record"


def most() -> float:
    """The most credit there is: the scoring sheet's most with every element's sheet, the code checks and every
    measured column full, the tests' levels among them."""

    full = {element: {"share": 1.0, "failed": None} for element in ELEMENTS}
    return float(scoring_sheet(full, 1, 1, measured=dict.fromkeys(MEASURED_COLUMNS, 1.0))["most"])


def progress(credit: float, top: float) -> float:
    """How far up the scoring sheet's scale a credit is, from 0 to 1, each column adding its own part."""

    return math.log1p(credit) / math.log1p(top)


def actions(record: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The goes of the record, in order: every go is observed. A go that did nothing (an answer that could not be
    used, an ask refused) is a go that added nothing, counted as a zero with its time: however a go comes to
    nothing, it is a zero."""

    return list(record)


def _marks(initial: float, done: list[dict[str, Any]], top: float) -> list[float]:
    """Each action's signed rise of progress, kept so that the running sum stays where the estimator can take it."""

    marks: list[float] = []
    for entry in done:
        after = progress(entry["credit_after"], top)
        mark = after - progress(entry["credit_before"], top)
        # The rises add up to the progress after each action, but each difference is rounded, so their sum can leave
        # [0, 1] by a rounding error, which the estimator refuses, or stop a rounding error short of a target the
        # credit has reached. The mark that would do so is corrected by exactly that excess: it becomes the bound less
        # the exact sum before it, rounded once, which fsum then sums to the bound itself (at 0, to just above it).
        total = math.fsum((initial, *marks, mark))
        bound = TARGET if total > TARGET or (after == TARGET and total != TARGET) else 0.0 if total < 0.0 else None
        if bound is not None:
            mark = float(Fraction(bound) - sum(map(Fraction, (initial, *marks))))
            if math.fsum((initial, *marks, mark)) < 0.0:
                mark = math.nextafter(mark, math.inf)
        marks.append(mark)
    return marks


def _seconds(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _receipts(record: list[dict[str, Any]], done: list[dict[str, Any]]) -> list[dict[str, Any]] | None:
    """The progress-time receipt of each action, as the estimator reads them, or None when there is no action or
    any time is missing.

    An action's time is from the start of the record's first go to the end of
    the action, in whole nanoseconds, at least 1 and never before the receipt
    before it (the clock is the wall clock, which can step back). The first
    action's time is the reference every receipt carries: the estimator scales
    real time by it.
    """

    origin = record[0]["outcome"].get("started")
    ends = [entry["outcome"].get("ended") for entry in done]
    if not done or not all(_seconds(value) for value in (origin, *ends)):
        return None
    observed, previous = [], 1
    for end in ends:
        previous = max(previous, round((end - origin) * 1e9))
        observed.append(previous)
    reference = observed[0]
    return [
        {
            "version": PROGRESS_TIME_VERSION,
            "status": "available",
            "point_kind": "progress_receipt",
            "run_id": SAME_CLOCK,
            "episode_id": SAME_CLOCK,
            "boot_id": SAME_CLOCK,
            "origin_monotonic_ns": 0,
            "observed_monotonic_ns": nanoseconds,
            "reference_observation_monotonic_ns": reference,
            "reference_elapsed_seconds": reference / 1e9,
            "elapsed_seconds": nanoseconds / 1e9,
        }
        for nanoseconds in observed
    ]


def _why_not_known(diagnostics: dict[str, Any]) -> str | None:
    """The estimator's reason for a forecast that is not known: its own, or that of its gain or loss part."""

    for part in (diagnostics, *(diagnostics.get(name, {}).get("diagnostics", {}) for name in ("gain_component", "loss_component"))):
        reason = part.get("unavailable_reason") or part.get("fit_status")
        if reason:
            return reason
    return None


def fit(record: list[dict[str, Any]], settings: dict[str, Any]) -> dict[str, Any]:
    """The completion estimator's forecast of the next action's gain of progress, and its stop decision.

    "fitted" is whether the forecast is known: a run asks the stop rule only of
    a fitted record and takes its expected_next_gain and upper as numbers.
    """

    top = most()
    done = actions(record)
    initial = progress(record[0]["credit_before"], top)
    estimator = CompletionYieldEstimator(initial, TARGET, {"uncertainty_alpha": settings["uncertainty_alpha"], "time_unit": MEAN_SPAN})
    receipts = _receipts(record, done) or [None] * len(done)
    for mark, receipt in zip(_marks(initial, done, top), receipts):
        estimator.observe(mark, context=None if receipt is None else {"progress_time": receipt})
    state = estimator.state()
    band = state.expected_next_gain
    known = bool(done) and band.status_code == STATUS_NORMAL
    remaining = state.diagnostics["remaining_deliverable_credit"]
    return {
        "fitted": known,
        "expected_next_gain": band.value if known else None,
        "lower": band.lower if known else None,
        "upper": band.upper if known else None,
        "why_not_known": _why_not_known(state.diagnostics) if done and not known else None,
        "remaining": remaining,
        "reached": remaining == 0.0,
        "actions": len(done),
        "continuation_cost": settings["continuation_cost"],
        "stop": bool(done) and predicted_gain_upper_bound(band, settings["continuation_cost"]).stop,
    }


def should_stop(fit_result: dict[str, Any], settings: dict[str, Any]) -> bool:
    return fit_result["stop"]
