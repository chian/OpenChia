"""Behaviour of GPAL's own copy of the completion yield estimator, credit toward a finite target.

Each test relates two things the estimator gives: the forecast and the distance
left, the forecast and the stop rule, or the forecasts after two histories.
"""

from __future__ import annotations

import pytest

from gpal.episodic_workflow.episode_support.completion import (
    FIRST_SPAN,
    MEAN_SPAN,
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


def _timed(marks: list[float], ends: list[float], time_unit: str):
    """The estimator's state after each of ``marks``, observed at the ends in seconds ``ends``, read in ``time_unit``."""

    estimator = CompletionYieldEstimator(0.0, 1.0, {"time_unit": time_unit})
    return [estimator.observe(mark, context=context) for mark, context in zip(marks, _receipts(ends))]


def _first_stop(states) -> int | None:
    """The count of observations after which the rule first stops, or None."""

    return next((count for count, state in enumerate(states, start=1) if predicted_gain_upper_bound(state.expected_next_gain, COST).stop), None)


def test_with_observations_of_equal_length_both_time_units_give_the_same_estimate():
    marks, ends = [0.0, 0.0, 0.2, 0.1, 0.0], [30.0, 60.0, 90.0, 120.0, 150.0]
    first, mean = _timed(marks, ends, FIRST_SPAN)[-1], _timed(marks, ends, MEAN_SPAN)[-1]

    assert first.expected_next_gain == mean.expected_next_gain
    assert (first.diagnostics["time_unit"], mean.diagnostics["time_unit"]) == (FIRST_SPAN, MEAN_SPAN)


def test_an_unknown_time_unit_is_refused():
    with pytest.raises(ValueError):
        CompletionYieldEstimator(0.0, 1.0, {"time_unit": "per_go"})


def _gain_then_flat_hours(first: float, flat: int) -> tuple[list[float], list[float]]:
    """A first go of ``first`` seconds, a go of 20, one of 1800 that adds nothing, one of 3600 that adds 0.3, then
    ``flat`` goes of an hour that add nothing."""

    ends = [first, first + 20.0, first + 1820.0, first + 5420.0]
    return [0.0, 0.0, 0.0, 0.3] + [0.0] * flat, ends + [ends[-1] + 3600.0 * hour for hour in range(1, flat + 1)]


def test_in_the_mean_unit_the_stop_after_flat_hours_does_not_rest_on_how_long_the_first_go_took():
    stops = {first: _first_stop(_timed(*_gain_then_flat_hours(first, 30), MEAN_SPAN)) for first in (10.0, 600.0)}
    in_first_span = {first: _first_stop(_timed(*_gain_then_flat_hours(first, 30), FIRST_SPAN)) for first in (10.0, 600.0)}

    assert stops[10.0] is not None and stops[10.0] == stops[600.0]
    # Read in the span of the first go, the same record is stopped far sooner when that go was short.
    assert in_first_span[10.0] < stops[10.0]


def test_in_the_mean_unit_a_measure_rising_a_tenth_an_hour_is_forecast_near_a_tenth_whatever_the_first_go_took():
    forecasts = []
    for first in (10.0, 600.0):
        ends = [first] + [first + 3600.0 * hour for hour in range(1, 5)]
        forecasts.append(_timed([0.0, 0.1, 0.1, 0.1, 0.1], ends, MEAN_SPAN)[-1].expected_next_gain.value)

    assert all(0.05 < forecast < 0.15 for forecast in forecasts)
    assert forecasts[0] == pytest.approx(forecasts[1], rel=0.05)
