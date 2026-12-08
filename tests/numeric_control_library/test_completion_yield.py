"""Behaviour of the library's completion yield estimator, credit toward a finite target.

Each test relates two things the estimator gives: the forecast and the distance
left, the forecast and the stop rule, or the forecasts after two histories.
"""

from __future__ import annotations

import pytest

from numeric_control_library.completion import (
    PROGRESS_TIME_VERSION,
    STATUS_NORMAL,
    CompletionYieldEstimator,
    predicted_gain_upper_bound,
)

COST = 0.02


def _receipts(times: list[float]) -> list[dict]:
    """One progress receipt per time in seconds, the first time the reference every receipt carries."""

    observed = [round(seconds * 1e9) for seconds in times]
    reference = observed[0]
    return [
        {
            "progress_time": {
                "version": PROGRESS_TIME_VERSION,
                "status": "available",
                "point_kind": "progress_receipt",
                "run_id": "run",
                "episode_id": "episode",
                "boot_id": "boot",
                "origin_monotonic_ns": 0,
                "observed_monotonic_ns": nanoseconds,
                "reference_observation_monotonic_ns": reference,
                "reference_elapsed_seconds": reference / 1e9,
                "elapsed_seconds": nanoseconds / 1e9,
            }
        }
        for nanoseconds in observed
    ]


def _estimate(marks: list[float], *, timed: bool = True, initial: float = 0.0, target: float = 1.0):
    """The estimator's band after ``marks``, one a minute, with receipts or without."""

    estimator = CompletionYieldEstimator(initial, target)
    contexts = _receipts([60.0 * (index + 1) for index in range(len(marks))]) if timed else [None] * len(marks)
    for mark, context in zip(marks, contexts):
        estimator.observe(mark, context=context)
    return estimator.state()


def test_at_the_target_the_forecast_is_exactly_zero_and_the_rule_stops():
    for timed in (True, False):
        band = _estimate([0.25] * 4, timed=timed).expected_next_gain

        assert band.status_code == STATUS_NORMAL and (band.value, band.lower, band.upper) == (0.0, 0.0, 0.0)
        assert predicted_gain_upper_bound(band, COST).stop


def test_credit_above_the_target_raises():
    estimator = CompletionYieldEstimator(0.0, 1.0)
    estimator.observe(0.75, context=_receipts([60.0])[0])

    with pytest.raises(ValueError):
        estimator.observe(0.5, context=None)


@pytest.mark.parametrize("marks", [[0.3, 0.3, 0.3], [0.1] * 9, [0.45, 0.45]])
def test_the_upper_bound_is_never_above_the_distance_left(marks):
    state = _estimate(marks)
    band = state.expected_next_gain

    assert band.status_code == STATUS_NORMAL
    assert band.upper <= state.diagnostics["remaining_deliverable_credit"]


def test_without_receipts_the_forecast_is_not_known_and_the_rule_does_not_stop():
    band = _estimate([0.05] * 6 + [0.0] * 30, timed=False).expected_next_gain

    assert band.status_code != STATUS_NORMAL
    assert not predicted_gain_upper_bound(band, COST).stop


def test_steady_gains_with_receipts_do_not_stop_at_a_small_cost():
    for count in range(1, 21):
        band = _estimate([1 / 30] * count).expected_next_gain

        assert band.status_code == STATUS_NORMAL
        assert not predicted_gain_upper_bound(band, COST).stop, count


def test_more_flat_actions_after_the_same_history_lower_the_upper_bound():
    history = [1 / 30] * 12
    few = _estimate(history + [0.0] * 2).expected_next_gain
    many = _estimate(history + [0.0] * 20).expected_next_gain

    assert many.upper < few.upper
    assert predicted_gain_upper_bound(many, COST).stop and not predicted_gain_upper_bound(few, COST).stop


def test_a_correction_leaves_more_distance_than_before_it():
    before = _estimate([0.2, 0.2, 0.2])
    after = _estimate([0.2, 0.2, 0.2, -0.1])

    assert (
        after.diagnostics["remaining_deliverable_credit"] > before.diagnostics["remaining_deliverable_credit"]
    )
