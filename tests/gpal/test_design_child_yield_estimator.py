"""Behaviour of the designing Episode's yield estimator.

The records here are made up. A go of the designing Episode is a write or a
patch on the folder, a read or a search of a file, a check go, or a go that did
nothing (an answer from the model that could not be used). Every outcome holds
when its go started and ended, as a real go's does; the records here make one go
a minute. The contracts: a design that gains on every go is not stopped short of
the target however many goes it makes, and one that reaches the target is
stopped; a go that did nothing leaves the fit exactly as it is without it; a
record with no times is not stopped short of the target; of two records the
same up to a point, the one whose goes then add nothing is stopped and the one
that keeps gaining is not; a design that is behind is not stopped sooner than
one that is ahead.
"""

from __future__ import annotations

import math

import pytest

from gpal.episodic_workflow.root.design_child import yield_estimator
from episode_runtime.episode_folder_run import check_fit

SETTINGS = yield_estimator.SETTINGS
TOP = yield_estimator.most()
MINUTE = 60.0
UNUSABLE = {"did": "nothing", "nothing_done": True, "rejected": {"gave": "not JSON", "why": "the answer is not JSON"}}


def _credit(progress: float) -> float:
    """The credit whose progress is ``progress``."""

    return math.expm1(progress * math.log1p(TOP))


def _record(steps: list[tuple[str, float]], timed: bool = True) -> list[dict]:
    """A record from (kind, progress it adds) pairs, one go a minute; a go that did nothing adds nothing."""

    record, progress = [], 0.0
    for number, (kind, gain) in enumerate(steps, start=1):
        after = progress if kind == "nothing" else progress + gain
        outcome = dict(UNUSABLE) if kind == "nothing" else {"did": kind, "nothing_done": False}
        if timed:
            outcome |= {"started": MINUTE * (number - 1), "ended": MINUTE * number}
        record.append({"go": number, "credit_before": _credit(progress), "credit_after": _credit(after), "outcome": outcome})
        progress = after
    return record


def _fit(record: list[dict]) -> dict:
    fit = yield_estimator.fit(record, dict(SETTINGS))
    check_fit(fit, "design_child")
    return fit


def _stop_at(record: list[dict]) -> int | None:
    """The go, from 1, after which a run asking the estimator after every go first stops, or None."""

    for end in range(1, len(record) + 1):
        fit = _fit(record[:end])
        if fit["fitted"] and yield_estimator.should_stop(fit, dict(SETTINGS)):
            return end
    return None


KINDS = ("write", "patch", "check", "read", "search")


@pytest.mark.parametrize("gain", [1 / 30, 1 / 40])
def test_a_design_that_gains_on_every_go_is_not_stopped_short_of_the_target(gain):
    goes = math.floor(0.95 / gain)
    record = _record([(KINDS[number % len(KINDS)], gain) for number in range(goes)])

    assert goes > 15
    assert _stop_at(record) is None
    assert _fit(record)["remaining"] > 0


@pytest.mark.parametrize("timed", [True, False], ids=["with times", "without times"])
def test_a_design_that_reaches_the_target_is_stopped(timed):
    record = _record([("write", 0.25)] * 4, timed=timed)
    fit = _fit(record)

    assert fit["reached"] and fit["remaining"] == 0
    assert fit["fitted"] and yield_estimator.should_stop(fit, dict(SETTINGS))
    assert _stop_at(record) == len(record)


STEPS = {
    "gains": [("write", 0.1), ("check", 0.05), ("read", 0.0), ("patch", 0.1)],
    "gains then nothing": [("write", 0.1), ("check", 0.1)] + [("write", 0.0)] * 20,
    "a credit that falls": [("write", 0.2), ("check", 0.1), ("write", -0.15), ("check", 0.1)],
}
PLACES = {"between every go": "every", "at the end": "end", "many after the first": "first"}


def _with_nothing(steps: list[tuple[str, float]], place: str) -> list[tuple[str, float]]:
    """The same steps with goes that did nothing put in, never in front of the first."""

    if place == "end":
        return steps + [("nothing", 0.0)] * 6
    if place == "first":
        return steps[:1] + [("nothing", 0.0)] * 6 + steps[1:]
    return [step for each in steps for step in (each, ("nothing", 0.0), ("nothing", 0.0))]


def _without_nothing(record: list[dict]) -> list[dict]:
    """The record with its goes that did nothing taken out, every other go as it was, its times included."""

    return [entry for entry in record if entry["outcome"]["did"] != "nothing"]


@pytest.mark.parametrize("place", list(PLACES.values()), ids=list(PLACES))
@pytest.mark.parametrize("steps", list(STEPS.values()), ids=list(STEPS))
def test_a_go_that_did_nothing_is_observed_as_a_go_that_added_nothing(steps, place):
    record = _record(_with_nothing(steps, place))
    without = _without_nothing(record)

    # However a go comes to nothing, it is a zero: every go of the record is observed.
    assert len(record) > len(without)
    assert _fit(record)["actions"] == len(record) > _fit(without)["actions"]


def test_a_record_of_only_goes_that_did_nothing_is_fitted_and_stopped_like_any_other():
    record = _record([("nothing", 0.0)] * 30)

    assert _fit(record)["fitted"] is True
    assert _stop_at(record) is not None


def test_a_record_whose_outcomes_hold_no_times_is_not_stopped_short_of_the_target():
    record = _record([("write", 0.05)] * 6 + [("write", 0.0)] * 40, timed=False)
    fit = _fit(record)

    assert fit["why_not_known"] and fit["remaining"] > 0
    assert _stop_at(record) is None
    # The same record with its times is stopped: it is the times, not the record, that leave the forecast unknown.
    assert _stop_at(_record([("write", 0.05)] * 6 + [("write", 0.0)] * 40)) is not None


@pytest.mark.parametrize("kind", ["write", "read"])
def test_of_two_records_the_same_up_to_a_point_the_one_that_goes_flat_is_stopped(kind):
    same = [("write", 1 / 40)] * 12
    flat = _record(same + [(kind, 0.0)] * 25)
    gaining = _record(same + [(kind, 1 / 40)] * 25)

    stopped = _stop_at(flat)
    assert stopped is not None and stopped > len(same)
    assert _stop_at(gaining) is None


def test_a_design_that_is_behind_is_not_stopped_sooner_than_one_that_is_ahead():
    goes = 38
    ahead = _record([("write", 1 / 20)] * 20 + [("write", 0.0)] * (goes - 20))
    late = _record([("write", 1 / 40)] * goes)

    ahead_stop, late_stop = _stop_at(ahead), _stop_at(late)
    assert ahead_stop is not None
    assert late_stop is None or late_stop >= ahead_stop


def _record_taking(steps: list[tuple[str, float, float]]) -> list[dict]:
    """A record from (kind, progress it adds, seconds it took) triples, each go starting where the last ended."""

    record, progress, clock = [], 0.0, 0.0
    for number, (kind, gain, took) in enumerate(steps, start=1):
        outcome = {"did": kind, "nothing_done": False, "started": clock, "ended": clock + took}
        record.append({"go": number, "credit_before": _credit(progress), "credit_after": _credit(progress + gain), "outcome": outcome})
        progress, clock = progress + gain, clock + took
    return record


@pytest.mark.parametrize("first_took", [1.0, MINUTE, 10 * MINUTE])
def test_a_design_that_keeps_gaining_is_not_stopped_however_short_its_first_go_was(first_took):
    # Three real designs opened with a read of a second, made writes of a minute each, and were stopped on the go
    # of their largest gain: time was read in units of that first second.
    steps = [("read", 0.0, first_took), *[("write", 0.04, MINUTE)] * 12]

    assert _stop_at(_record_taking(steps)) is None


def test_how_long_the_first_go_took_hardly_moves_the_go_a_flat_design_is_stopped_at():
    def stopped_at(first_took: float) -> int | None:
        steps = [("read", 0.0, first_took), *[("write", 0.05, MINUTE)] * 4, *[("read", 0.0, MINUTE)] * 60]
        return _stop_at(_record_taking(steps))

    quick, slow = stopped_at(1.0), stopped_at(MINUTE)

    assert quick is not None and slow is not None
    assert abs(quick - slow) <= 2
