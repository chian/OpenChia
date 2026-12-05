"""The transferred accumulation yield estimator keeps its mathematics and control."""

from dataclasses import dataclass, fields
import hashlib
import json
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
    AccumulationYieldReport,
    accumulation_curve,
    accumulation_yield,
    compose_accumulation_controller,
    estimate_accumulation_yield,
)
from numeric_control_library import accumulation as source_module, accumulation_control


GRAIN = {"score_resolution": 0.025, "initial_expectation": 0.2}
ROOT = {"score_resolution": 0.025, "initial_expectation": 7.5, "weigh_outstanding": True}
LOOP = {"score_resolution": 1.0, "initial_expectation": 4.0}
PATH = (("assessment", "fixture"),)


def _observe(controller, score, outstanding=None):
    return controller.observe(
        "unit", AccumulationObservation(score, outstanding=outstanding), is_root=True
    )


def _gainless_until_stop(controller):
    score = controller.state().score
    while not _observe(controller, score).stop:
        assert controller.state().report.observations < 100000
    return controller.state().report


def test_copied_source_is_byte_identical_to_its_recorded_hash():
    digest = hashlib.sha256(Path(source_module.__file__).read_bytes()).hexdigest()
    assert digest == accumulation_control.SOURCE_SHA256
    assert ACCUMULATION_YIELD.provenance["source_sha256"] == digest


def test_report_states_the_fit_and_nothing_else():
    assert [field.name for field in fields(AccumulationYieldReport)] == [
        "should_yield", "outcome", "score", "max_score", "observations", "gained",
        "exposure", "yield_rate", "yield_expectation", "stop_below",
        "score_resolution", "initial_expectation", "outstanding",
    ]
    report = estimate_accumulation_yield((0.0, 1.0), GRAIN)
    assert set(report.as_record()) == {"estimator", *(field.name for field in fields(report))}


def test_expectation_before_any_observation_is_the_initial_expectation():
    plain = estimate_accumulation_yield((0.0,), GRAIN)
    assert plain.yield_expectation == 0.2 and plain.initial_expectation == 0.2
    assert (plain.observations, plain.gained, plain.exposure) == (0, 0.0, 1.0)
    assert not plain.should_yield and plain.outcome == "continue"
    weighed = estimate_accumulation_yield((0.0,), ROOT, outstanding_history=(1800.0,))
    assert weighed.yield_expectation == pytest.approx(7.5)
    assert weighed.exposure == 1800.0 and not weighed.should_yield
    below = estimate_accumulation_yield(
        (0.0,), {"score_resolution": 1.0, "initial_expectation": 0.5}
    )
    assert not below.should_yield


@pytest.mark.parametrize("parameters", (GRAIN, LOOP, {**GRAIN, "initial_expectation": 0.45}))
def test_record_that_never_gains_reads_initial_over_exposure_until_below_resolution(parameters):
    initial, resolution = parameters["initial_expectation"], parameters["score_resolution"]
    record = [0.0]
    while True:
        record.append(0.0)
        report = estimate_accumulation_yield(record, parameters)
        assert report.gained == 0.0 and report.exposure == len(record)
        assert report.yield_expectation == pytest.approx(initial / len(record))
        assert report.should_yield == (initial / len(record) < resolution)
        if report.should_yield:
            break
        assert len(record) < 1000
    assert report.outcome == "saturated" and report.stop_below == resolution


def test_gain_raises_the_expectation_by_its_size_over_the_exposure():
    before = estimate_accumulation_yield((0, 0, 0), GRAIN)
    without = estimate_accumulation_yield((0, 0, 0, 0), GRAIN)
    gained = estimate_accumulation_yield((0, 0, 0, 1), GRAIN)
    assert without.yield_expectation < before.yield_expectation < gained.yield_expectation
    assert gained.yield_expectation == pytest.approx((0.2 + 1) / 4)
    assert gained.yield_expectation - without.yield_expectation == pytest.approx(1 / 4)
    assert gained.yield_rate == gained.yield_expectation


def test_gain_size_matters_for_the_same_rises():
    small_record, large_record = (0, 0.1, 0.1, 0.2, 0.2), (0, 3, 3, 6, 6)
    small = estimate_accumulation_yield(small_record, GRAIN)
    large = estimate_accumulation_yield(large_record, GRAIN)
    assert small.gained == pytest.approx(0.2) and large.gained == 6
    assert small.yield_expectation == pytest.approx((0.2 + 0.2) / 5)
    assert large.yield_expectation == pytest.approx((0.2 + 6) / 5)
    factory = compose_accumulation_controller(epoch="one", parameters=GRAIN)
    stops = []
    for record in (small_record, large_record):
        controller = factory(PATH)
        for score in record[1:]:
            assert not _observe(controller, score).stop
        stops.append(_gainless_until_stop(controller))
    assert stops[1].exposure > stops[0].exposure
    for stop in stops:
        assert stop.yield_expectation < 0.025 <= (0.2 + stop.gained) / (stop.exposure - 1)


def test_weighed_form_fits_one_rate_against_the_credit_on_offer():
    scores = (0, 30, 50, 60)
    offered = (100, 70, 50, 40)
    report = estimate_accumulation_yield(scores, ROOT, outstanding_history=offered)
    assert report.exposure == 100 + (100 + 70 + 50)
    assert report.yield_rate == pytest.approx((7.5 + 60) / 320)
    assert report.yield_expectation == pytest.approx(40 * (7.5 + 60) / 320)
    assert report.outstanding == 40 and not report.should_yield
    less = estimate_accumulation_yield(scores, ROOT, outstanding_history=(100, 70, 50, 4))
    assert less.yield_rate == report.yield_rate
    assert less.yield_expectation == pytest.approx(report.yield_expectation / 10)
    steady = estimate_accumulation_yield((0, 0, 0), ROOT, outstanding_history=(1800,) * 3)
    assert steady.yield_expectation == pytest.approx(7.5 / 3)


def test_nothing_outstanding_or_a_reached_ceiling_completes_at_once():
    complete = estimate_accumulation_yield((0, 5, 30), ROOT, outstanding_history=(30, 25, 0))
    assert complete.should_yield and complete.outcome == "complete"
    start = estimate_accumulation_yield((30,), ROOT, outstanding_history=(0,))
    assert start.should_yield and start.outcome == "complete"
    ceiling = estimate_accumulation_yield((0, 1), {**GRAIN, "max_score": 1.0})
    assert ceiling.should_yield and ceiling.outcome == "complete"
    assert not estimate_accumulation_yield((0, 0.5), {**GRAIN, "max_score": 1.0}).should_yield


def test_outstanding_history_is_one_value_per_score_and_an_unknown_start_is_filled():
    filled = estimate_accumulation_yield(
        (0, 5, 10), ROOT, outstanding_history=(None, 95, 90)
    )
    assert filled == estimate_accumulation_yield(
        (0, 5, 10), ROOT, outstanding_history=(95, 95, 90)
    )
    held = estimate_accumulation_yield((0, 5, 5), ROOT, outstanding_history=(None, 95, None))
    assert held.exposure == 95 + 95 + 95 and held.outstanding == 95
    for unknown in (None, (None, None, None)):
        report = estimate_accumulation_yield((0, 5, 10), ROOT, outstanding_history=unknown)
        assert report.outstanding is None and report.exposure == 3
    unselected = estimate_accumulation_yield((0, 5, 10), GRAIN, outstanding_history=(0, 0, 0))
    assert unselected.outstanding is None and not unselected.should_yield
    for invalid in ((95, 90), (100, 95, -1), (100, 95, float("nan"))):
        with pytest.raises(ValueError):
            estimate_accumulation_yield((0, 5, 10), ROOT, outstanding_history=invalid)
    with pytest.raises(TypeError):
        accumulation_yield((0, 5), initial_expectation=1.0, outstanding=95.0)


def test_curve_to_fit_is_the_most_credit_held_so_far():
    assert accumulation_curve([0, 1, 1, 2]) == (0, 1, 1, 2)
    assert accumulation_curve([0, 4, 2]) == (0, 4, 4)
    assert accumulation_curve([0, 4, 2, 3, 1, 1]) == (0, 4, 4, 4, 4, 4)
    assert accumulation_curve([0, 4, 2, 5]) == (0, 4, 4, 5)
    with pytest.raises(ValueError):
        accumulation_curve([])
    with pytest.raises(ValueError):
        accumulation_yield((0, 4, 2), initial_expectation=1.0)


def test_record_that_loses_credit_and_earns_it_back_does_not_stop_at_recovery():
    controller = compose_accumulation_controller(epoch="one", parameters=GRAIN)(PATH)
    expectations = []
    for score in (1, 2, 3, 4):
        step = _observe(controller, score)
        assert step.gain == 1 and not step.stop
    withdrawn = _observe(controller, 1)
    assert withdrawn.gain == -3 and not withdrawn.stop
    expectations.append(withdrawn.report.yield_expectation)
    for score in (2, 3, 4):
        step = _observe(controller, score)
        assert step.gain == 1 and not step.stop
        expectations.append(step.report.yield_expectation)
    state = controller.state()
    assert state.history == (0, 1, 2, 3, 4, 1, 2, 3, 4)
    assert expectations == sorted(expectations, reverse=True)
    assert (state.report.gained, state.report.exposure) == (4, 9)
    assert state.report.yield_expectation == pytest.approx((0.2 + 4) / 9)
    assert state.report == estimate_accumulation_yield((0, 1, 2, 3, 4, 4, 4, 4, 4), GRAIN)
    assert state.report == estimate_accumulation_yield(state.history, GRAIN)
    json.dumps(state.as_record())


def test_initial_expectation_sets_early_patience():
    stops = {}
    for initial in (0.2, 0.45, 7.5):
        controller = compose_accumulation_controller(
            epoch="one", parameters={**GRAIN, "initial_expectation": initial}
        )(PATH)
        stops[initial] = _gainless_until_stop(controller)
        assert stops[initial].outcome == "saturated" and stops[initial].gained == 0
    assert stops[0.2].exposure < stops[0.45].exposure < stops[7.5].exposure
    for initial, stop in stops.items():
        assert initial / stop.exposure < 0.025 <= initial / (stop.exposure - 1)


def test_estimator_is_deterministic():
    arguments = ((0, 30, 50, 60), ROOT)
    first = estimate_accumulation_yield(*arguments, outstanding_history=(100, 70, 50, 40))
    assert first == estimate_accumulation_yield(*arguments, outstanding_history=(100, 70, 50, 40))
    assert first.as_record() == json.loads(json.dumps(first.as_record()))


def test_failed_observation_holds_the_score_and_gains_nothing():
    controller = compose_accumulation_controller(epoch="one", parameters=GRAIN)(PATH)
    _observe(controller, 3)
    step = controller.observe("unit", AccumulationObservation.failed(), is_root=True)
    assert (step.score, step.gain, step.evaluated, step.outcome) == (3, 0, False, "failed_observation")
    state = controller.state()
    assert state.failures == 1 and state.history == (0, 3, 3)
    assert state.report == estimate_accumulation_yield((0, 3, 3), GRAIN)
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


def test_controller_keeps_the_outstanding_credit_at_every_observation():
    weighed = compose_accumulation_controller(epoch="one", parameters=ROOT)(PATH)
    plain = compose_accumulation_controller(
        epoch="one", parameters={**ROOT, "weigh_outstanding": False}
    )(PATH)
    for controller in (weighed, plain):
        _observe(controller, 5.0)
    assert weighed.state().report.outstanding is None
    assert weighed.state().report == plain.state().report
    for controller in (weighed, plain):
        _observe(controller, 10.0, outstanding=90.0)
        controller.observe("unit", AccumulationObservation.failed(), is_root=True)
        _observe(controller, 30.0, outstanding=70.0)
    state = weighed.state()
    assert state.outstanding == 70.0
    assert state.report == estimate_accumulation_yield(
        (0, 5, 10, 10, 30), ROOT, outstanding_history=(90, 90, 90, 90, 70)
    )
    assert state.report.exposure == 90 + 4 * 90
    assert state.report.yield_expectation == pytest.approx(70 * (7.5 + 30) / 450)
    assert plain.state().report.outstanding is None
    assert plain.state().report.exposure == 5
    done = AccumulationObservation(100.0, outstanding=0.0)
    assert weighed.observe("unit", done, is_root=True).outcome == "complete"
    assert not plain.observe("unit", done, is_root=True).stop


def test_paths_epochs_and_initial_scores_are_independent():
    opened = []

    def initial(path):
        opened.append(path)
        return 500.0 if len(path) > 1 else 0.0

    factory = compose_accumulation_controller(
        epoch="first", parameters=GRAIN, initial_score=initial
    )
    parent = factory(PATH)
    child_path = PATH + (("reader", "two"),)
    child = factory(child_path)
    assert opened == [PATH, child_path]
    parent.observe("child-return", AccumulationObservation(500.0), is_root=True)
    held = child.observe("leaf", AccumulationObservation(500.0), is_root=False)
    assert held.gain == 0 and child.state().report.gained == 0
    assert parent.state().report.gained == 500
    assert len(child.state().history) == 2 and len(parent.state().history) == 2
    transitioned = child.transitioned("second")
    assert transitioned.epoch == "second" and transitioned.state().history == (500.0,)
    assert transitioned.state().report.yield_expectation == 0.2
    with pytest.raises(ValueError):
        child.transitioned("second").transitioned("second")
    with pytest.raises(ValueError):
        factory(())


@pytest.mark.parametrize(
    "parameters",
    (
        {},
        {"score_resolution": 1.0},
        {"initial_expectation": 1.0},
        {**GRAIN, "window": 4},
        {**GRAIN, "efficiency_fraction": 0.5},
        {**GRAIN, "initial_productive": 1.0},
        {**GRAIN, "initial_dry": 1.0},
        {**GRAIN, "score_resolution": 0.0},
        {**GRAIN, "initial_expectation": 0.0},
        {**GRAIN, "initial_expectation": -1.0},
        {**GRAIN, "initial_expectation": float("inf")},
        {**GRAIN, "initial_expectation": True},
        {**GRAIN, "max_score": 0.0},
        {**GRAIN, "weigh_outstanding": 1},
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
    assert [outcome.scenario_id for outcome in report.outcomes] == [
        "initial.expectation",
        "gainless.decay",
        "gain.raises",
        "gain.size",
        "outstanding.weighing",
        "withdrawal.recovery",
        "initial.patience",
        "deterministic.repeat",
    ]
    for parameters in (GRAIN, ROOT, {"score_resolution": 1.0, "initial_expectation": 0.5}):
        assert accumulation_control.evaluate_accumulation_yield_scenarios(
            estimate_accumulation_yield, parameters
        ).passed
    assert ACCUMULATION_YIELD.load() is estimate_accumulation_yield
    assert COMPOSE_ACCUMULATION_CONTROLLER.load() is compose_accumulation_controller
    assert ACCUMULATION_YIELD.admit_arguments(GRAIN) is not None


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
    factory = COMPOSE_ACCUMULATION_CONTROLLER.load()(epoch="actual-loop", parameters=LOOP)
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
    assert record.ended_by == "yield_stop"
    report = record.controller_state.report
    assert report.outcome == "saturated" and report.gained == 4
    assert record.units_consumed == report.observations == report.exposure - 1
    assert report.yield_expectation == pytest.approx((4.0 + 4) / report.exposure)
    assert report.yield_expectation < 1.0 <= (4.0 + 4) / (report.exposure - 1)
    assert all(isinstance(unit.controller_input, ClosedRecord) for unit in record.unit_records)
    json.dumps(record.as_record())
