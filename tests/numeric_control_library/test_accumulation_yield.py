"""The transferred accumulation yield estimator keeps its mathematics and control."""

from dataclasses import dataclass
import hashlib
import json
import math
from pathlib import Path

import pytest

from method_loop import (
    ClosedRecord,
    Context,
    Episode,
    EpisodeGoal,
    EpisodeRequest,
    EpisodeTree,
    Grain,
    Leaf,
)
from numeric_control_library import (
    ACCUMULATION_YIELD,
    COMPOSE_ACCUMULATION_CONTROLLER,
    AccumulationObservation,
    accumulation_curve,
    accumulation_yield,
    compose_accumulation_controller,
    estimate_accumulation_yield,
)
from numeric_control_library import accumulation as source_module, accumulation_control


UNIT = {"score_resolution": 1.0, "initial_productive": 1.0, "initial_dry": 1.0}
ROOT = {
    "score_resolution": 0.025,
    "initial_productive": 12.0,
    "initial_dry": 288.0,
    "weigh_outstanding": True,
}
PATH = (("assessment", "fixture"),)


def _dry_until_stop(controller):
    score = controller.state().score
    dry = 0
    while not controller.observe("dry", AccumulationObservation(score), is_root=True).stop:
        dry += 1
        assert dry < 100000
    return dry + 1


def test_copied_source_is_byte_identical_to_its_recorded_hash():
    digest = hashlib.sha256(Path(source_module.__file__).read_bytes()).hexdigest()
    assert digest == accumulation_control.SOURCE_SHA256
    assert ACCUMULATION_YIELD.provenance["source_sha256"] == digest


def test_default_form_matches_its_formula():
    report = accumulation_yield((0, 1, 1, 2, 2, 2), score_resolution=1.0)
    assert (report.observations, report.productive_observations, report.dry_observations) == (5, 2, 2)
    assert report.yielding_rate == pytest.approx(3 / 5)
    assert report.yield_expectation == pytest.approx((2 / 5) ** 2)
    assert report.stop_below == pytest.approx(0.5 / 36)
    assert not report.should_yield and report.outcome == "continue"


def test_weighed_form_is_the_beta_bernoulli_dry_stretch_probability():
    report = accumulation_yield(
        (0, 1, 2, 3, 3, 3, 3), score_resolution=0.025, outstanding=1800.0
    )
    yielded, missed, dry = 4.0, 1.0, 3
    expected = math.prod((missed + index) / (yielded + missed + index) for index in range(dry))
    assert report.yield_expectation == pytest.approx(expected)
    assert report.stop_below == pytest.approx(0.025 / 1800.0)


def test_source_repository_cases_are_reproduced():
    record = (0, 1, 2) + (2,) * 8
    assert accumulation_yield(record, score_resolution=0.025).should_yield
    weighed = accumulation_yield(record, score_resolution=0.025, outstanding=1800.0)
    assert not weighed.should_yield
    complete = accumulation_yield((0, 5, 30), score_resolution=0.025, outstanding=0.0)
    assert complete.should_yield and complete.outcome == "complete"

    long_dry = (0, 1, 2) + (2,) * 100
    weak = accumulation_yield(long_dry, score_resolution=0.025, outstanding=1800.0)
    sparse = accumulation_yield(
        long_dry, score_resolution=0.025, outstanding=1800.0,
        initial_productive=12.0, initial_dry=288.0,
    )
    assert weak.should_yield and not sparse.should_yield
    assert sparse.yielding_rate < weak.yielding_rate

    start = accumulation_yield(
        (0,), score_resolution=0.025, outstanding=1800.0,
        initial_productive=12.0, initial_dry=288.0,
    )
    gained = accumulation_yield(
        tuple(range(31)), score_resolution=0.025, outstanding=1800.0,
        initial_productive=12.0, initial_dry=288.0,
    )
    assert start.yielding_rate == pytest.approx(12 / 300)
    assert gained.yielding_rate == pytest.approx(42 / 330)


def test_never_productive_root_stops_where_the_source_repository_does():
    controller = compose_accumulation_controller(epoch="root", parameters=ROOT)(PATH)
    dry = 0
    while True:
        dry += 1
        step = controller.observe(
            "dry", AccumulationObservation(0.0, outstanding=1800.0), is_root=True
        )
        if step.stop:
            break
        assert dry < 1000
    assert dry == 452
    assert step.outcome == "saturated"


def test_expectation_falls_until_the_expected_gain_is_below_resolution():
    record, seen = [0, 1, 2, 3], []
    while True:
        record.append(3)
        report = accumulation_yield(record, score_resolution=0.025, outstanding=1800.0)
        seen.append(report.yield_expectation)
        if report.should_yield:
            break
    assert seen == sorted(seen, reverse=True)
    assert seen[-1] * 1800.0 < 0.025 < seen[-2] * 1800.0


def test_withdrawn_credit_selects_the_curve_that_is_judged():
    assert accumulation_curve([0, 1, 1, 2]) == (0, 1, 1, 2)
    assert accumulation_curve([0, 4, 2]) == (2,)
    assert accumulation_curve([0, 4, 2, 3]) == (2, 3)
    assert accumulation_curve([0, 4, 2, 3, 1, 1]) == (1, 1)
    assert accumulation_curve([0, 4, 2, 3, 4, 4]) == (0, 4, 4, 4, 4, 4)
    assert accumulation_curve([0, 4, 2, 5]) == (0, 4, 4, 5)
    with pytest.raises(ValueError):
        accumulation_curve([])


def test_controller_judges_its_own_record_and_reearned_credit_is_not_new_yield():
    controller = compose_accumulation_controller(epoch="one", parameters=UNIT)(PATH)
    for score in (1, 2, 3, 4):
        step = controller.observe("unit", AccumulationObservation(score), is_root=True)
        assert step.gain == 1 and not step.stop
    withdrawn = controller.observe("unit", AccumulationObservation(2), is_root=False)
    assert withdrawn.gain == -2 and not withdrawn.stop
    assert controller.state().report.observations == 0
    controller.observe("unit", AccumulationObservation(3), is_root=False)
    assert controller.state().report.productive_observations == 1
    controller.observe("unit", AccumulationObservation(4), is_root=False)
    state = controller.state()
    assert state.history == (0, 1, 2, 3, 4, 2, 3, 4)
    assert state.report == accumulation_yield((0, 1, 2, 3, 4, 4, 4, 4), score_resolution=1.0)
    assert state.report.dry_observations == 3
    assert state.report == estimate_accumulation_yield(state.history, UNIT)
    json.dumps(state.as_record())


def test_stop_is_not_one_number_of_units():
    stops = set()
    for gains in range(0, 12, 3):
        controller = compose_accumulation_controller(epoch="one", parameters=UNIT)(PATH)
        for score in range(1, gains + 1):
            controller.observe("unit", AccumulationObservation(score), is_root=True)
        stops.add(_dry_until_stop(controller))
    assert len(stops) > 1


def test_failed_observation_holds_the_score_and_counts_as_dry():
    controller = compose_accumulation_controller(epoch="one", parameters=UNIT)(PATH)
    controller.observe("unit", AccumulationObservation(3), is_root=True)
    step = controller.observe("unit", AccumulationObservation.failed(), is_root=True)
    assert (step.score, step.gain, step.evaluated, step.outcome) == (3, 0, False, "failed_observation")
    state = controller.state()
    assert state.failures == 1 and state.report.dry_observations == 1
    for invalid in (
        lambda: AccumulationObservation(None),
        lambda: AccumulationObservation(1.0, evaluated=False),
        lambda: AccumulationObservation(-1.0),
        lambda: AccumulationObservation(1.0, outstanding=-1.0),
        lambda: AccumulationObservation(float("nan")),
        lambda: AccumulationObservation(True),
    ):
        with pytest.raises(ValueError):
            invalid()
    with pytest.raises(TypeError):
        controller.observe("unit", {"score": 1.0}, is_root=True)


def test_outstanding_credit_is_used_only_when_selected_and_once_stated():
    weighed = compose_accumulation_controller(epoch="one", parameters=ROOT)(PATH)
    plain = compose_accumulation_controller(
        epoch="one", parameters={**ROOT, "weigh_outstanding": False}
    )(PATH)
    for controller in (weighed, plain):
        controller.observe("unit", AccumulationObservation(5.0), is_root=True)
    assert weighed.state().report.outstanding is None
    done = AccumulationObservation(30.0, outstanding=0.0)
    assert weighed.observe("unit", done, is_root=True).outcome == "complete"
    assert not plain.observe("unit", done, is_root=True).stop
    assert plain.state().report.outstanding is None


def test_paths_epochs_and_initial_scores_are_independent():
    opened = []

    def initial(path):
        opened.append(path)
        return 500.0 if len(path) > 1 else 0.0

    factory = compose_accumulation_controller(
        epoch="first", parameters=UNIT, initial_score=initial
    )
    parent = factory(PATH)
    child_path = PATH + (("reader", "two"),)
    child = factory(child_path)
    assert opened == [PATH, child_path]
    parent.observe("child-return", AccumulationObservation(500.0), is_root=True)
    held = child.observe("leaf", AccumulationObservation(500.0), is_root=False)
    assert held.gain == 0 and child.state().report.productive_observations == 0
    assert parent.state().report.productive_observations == 1
    assert len(child.state().history) == 2 and len(parent.state().history) == 2
    transitioned = child.transitioned("second")
    assert transitioned.epoch == "second" and transitioned.state().history == (500.0,)
    with pytest.raises(ValueError):
        child.transitioned("second").transitioned("second")
    with pytest.raises(ValueError):
        factory(())


@pytest.mark.parametrize(
    "parameters",
    (
        {},
        {"score_resolution": 1.0, "initial_productive": 1.0},
        {**UNIT, "window": 4},
        {**UNIT, "score_resolution": 0.0},
        {**UNIT, "initial_dry": -1.0},
        {**UNIT, "efficiency_fraction": 1.5},
        {**UNIT, "max_score": 0.0},
        {**UNIT, "weigh_outstanding": 1},
        {**UNIT, "initial_productive": True},
    ),
)
def test_invalid_parameters_are_rejected(parameters):
    with pytest.raises(ValueError):
        estimate_accumulation_yield((0.0,), parameters)
    with pytest.raises(ValueError):
        compose_accumulation_controller(epoch="one", parameters=parameters)
    with pytest.raises(ValueError):
        ACCUMULATION_YIELD.admit_arguments(parameters)


def test_registered_estimator_passes_its_admission_scenarios():
    report = accumulation_control.accumulation_function_library.evaluation_report(
        ACCUMULATION_YIELD.component_id
    )
    assert report.passed
    assert len(report.outcomes) == 8
    assert ACCUMULATION_YIELD.load() is estimate_accumulation_yield
    assert COMPOSE_ACCUMULATION_CONTROLLER.load() is compose_accumulation_controller


@dataclass(frozen=True)
class _Result(ClosedRecord):
    units: int

    def as_record(self):
        return {"units": self.units}


class _Source:
    """Four units that gain, then units that do not; it never ends on its own."""

    def __init__(self):
        self.index = 0

    def next(self, view):
        index = self.index
        self.index += 1
        return Leaf(
            unit=index,
            extract=lambda value: value,
            result=lambda unit, value: AccumulationObservation(float(min(value + 1, 4))),
            label=f"unit:{index}",
        )


def test_registered_composition_stops_the_real_episode_loop():
    factory = COMPOSE_ACCUMULATION_CONTROLLER.load()(epoch="actual-loop", parameters=UNIT)
    grain = Grain("assessment", "one evidence acquisition", "credited findings", factory)
    goal = EpisodeGoal.for_grain(grain, objective={"task": "fixture"})
    episode = Episode(
        grain=grain,
        key="fixture",
        source=_Source(),
        request=EpisodeRequest(goal, _Result(0)),
        build_result=lambda record: _Result(record.units_consumed),
    )
    record = episode.run(Context(tree=EpisodeTree(grain), run_id="accumulation-loop"))
    expected_dry = _dry_until_stop(_gained(4))
    assert record.ended_by == "yield_stop"
    assert record.units_consumed == 4 + expected_dry
    state = record.controller_state
    assert state.report.outcome == "saturated"
    assert state.report.productive_observations == 4
    assert state.report.dry_observations == expected_dry
    assert all(isinstance(unit.controller_input, ClosedRecord) for unit in record.unit_records)
    json.dumps(record.as_record())


def _gained(count):
    controller = compose_accumulation_controller(epoch="reference", parameters=UNIT)(PATH)
    for score in range(1, count + 1):
        controller.observe("unit", AccumulationObservation(float(score)), is_root=True)
    return controller
