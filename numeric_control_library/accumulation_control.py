"""Library bindings for episodic_workflow's unchanged accumulation yield estimator.

The estimator lives beside this file in ``accumulation.py``. It fits the curve
of an ordered score record, which cannot be reconstructed from the Chao2
component's anonymous frequency-of-frequencies state.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from numbers import Real
from types import MappingProxyType
from typing import Callable, Iterable, Mapping

from function_library import (
    FunctionEvaluationReport,
    FunctionEvaluationSpec,
    FunctionImplementation,
    FunctionLibrary,
    FunctionScenarioOutcome,
    LibraryFunction,
)
from method_loop import ClosedRecord, ControllerFactory

from . import accumulation as upstream
from .controller import controller_function_library


SOURCE_REPOSITORY = "https://github.com/chian/episode_workflow"
SOURCE_PATH = "credit_assignment/accumulation.py"
SOURCE_SHA256 = "71e29778cbe46b27794c9b1dcdc7aa0091683790f090b864674795409d0159bb"

AccumulationYieldReport = upstream.AccumulationYieldReport
accumulation_curve = upstream.accumulation_curve
accumulation_yield = upstream.accumulation_yield

_REQUIRED = ("score_resolution", "initial_expectation")
_OPTIONAL = ("max_score", "weigh_outstanding")


def _finite(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, Real):
        raise ValueError(f"{name} must be a real number")
    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{name} must be finite")
    return number


def validate_accumulation_yield_parameters(
    parameters: Mapping[str, object],
) -> dict[str, object]:
    if not isinstance(parameters, Mapping):
        raise ValueError("accumulation_yield parameters must be an object")
    missing = set(_REQUIRED) - set(parameters)
    unknown = set(parameters) - set(_REQUIRED) - set(_OPTIONAL)
    if missing or unknown:
        raise ValueError(
            "accumulation_yield parameters require score_resolution and "
            "initial_expectation, and admit only max_score and "
            "weigh_outstanding besides"
        )
    normalized: dict[str, object] = {}
    for name in _REQUIRED:
        normalized[name] = _finite(parameters[name], name)
        if normalized[name] <= 0.0:
            raise ValueError(f"{name} must be positive")
    normalized["max_score"] = None
    if parameters.get("max_score") is not None:
        normalized["max_score"] = _finite(parameters["max_score"], "max_score")
        if normalized["max_score"] <= 0.0:
            raise ValueError("max_score must be positive")
    weigh = parameters.get("weigh_outstanding", False)
    if not isinstance(weigh, bool):
        raise ValueError("weigh_outstanding must be boolean")
    normalized["weigh_outstanding"] = weigh
    return normalized


def _filled_outstanding(
    outstanding_history: Iterable[float | None] | None,
) -> list[float] | None:
    """Outstanding credit at each score; an unknown start takes the first known value."""

    if outstanding_history is None:
        return None
    offered = tuple(outstanding_history)
    known = next((value for value in offered if value is not None), None)
    if known is None:
        return None
    filled = []
    for value in offered:
        known = known if value is None else value
        filled.append(known)
    return filled


def estimate_accumulation_yield(
    score_record: Iterable[float],
    parameters: Mapping[str, object],
    *,
    outstanding_history: Iterable[float | None] | None = None,
) -> AccumulationYieldReport:
    """Fit one ordered score record: its starting score, then one score per observation.

    The record may lose credit; ``accumulation_curve`` gives the curve that is
    fitted. ``outstanding_history`` is the credit the goal still offered at each
    score, one value per score, and is used only when the parameters select
    ``weigh_outstanding``. Values not yet known are ``None``.
    """

    normalized = validate_accumulation_yield_parameters(parameters)
    return accumulation_yield(
        accumulation_curve(score_record),
        initial_expectation=normalized["initial_expectation"],
        max_score=normalized["max_score"],
        score_resolution=normalized["score_resolution"],
        outstanding_history=(
            _filled_outstanding(outstanding_history) if normalized["weigh_outstanding"] else None
        ),
    )


@dataclass(frozen=True)
class AccumulationObservation(ClosedRecord):
    """One completed unit's credit, admitted at the closed-record boundary.

    ``score`` is the credit held after the unit, in the accumulation the
    controller fits; ``outstanding`` is the credit the goal still offers, when
    the caller can state it. Use ``failed()`` for a unit that could not be
    evaluated: it holds the previous score, an observation that gained nothing.
    """

    score: float | None
    outstanding: float | None = None
    evaluated: bool = True

    def __post_init__(self) -> None:
        if not isinstance(self.evaluated, bool):
            raise ValueError("evaluated must be boolean")
        if not self.evaluated:
            if self.score is not None or self.outstanding is not None:
                raise ValueError("a failed observation states no score or outstanding credit")
            return
        for name in ("score", "outstanding"):
            value = getattr(self, name)
            if value is None and name == "outstanding":
                continue
            number = _finite(value, name)
            if number < 0.0:
                raise ValueError(f"{name} must be nonnegative")
            object.__setattr__(self, name, number)

    @classmethod
    def failed(cls) -> "AccumulationObservation":
        return cls(score=None, evaluated=False)

    def as_record(self) -> dict[str, object]:
        return {
            "score": self.score,
            "outstanding": self.outstanding,
            "evaluated": self.evaluated,
        }


@dataclass(frozen=True)
class AccumulationControllerStep:
    report: AccumulationYieldReport
    score: float
    gain: float
    evaluated: bool

    @property
    def stop(self) -> bool:
        return self.report.should_yield

    @property
    def outcome(self) -> str:
        if not self.evaluated and not self.report.should_yield:
            return "failed_observation"
        return self.report.outcome

    @property
    def requests_transition(self) -> bool:
        return False

    def as_record(self) -> dict[str, object]:
        return {
            "stop": self.stop,
            "outcome": self.outcome,
            "score": self.score,
            "gain": self.gain,
            "evaluated": self.evaluated,
            "accumulation": self.report.as_record(),
        }


@dataclass(frozen=True)
class AccumulationControllerState:
    epoch: str
    report: AccumulationYieldReport
    history: tuple[float, ...]
    failures: int
    outstanding: float | None

    @property
    def stop(self) -> bool:
        return self.report.should_yield

    @property
    def requests_transition(self) -> bool:
        return False

    @property
    def score(self) -> float:
        return self.history[-1]

    def as_record(self) -> dict[str, object]:
        return {
            "epoch": self.epoch,
            "stop": self.stop,
            "score": self.score,
            "history": list(self.history),
            "failures": self.failures,
            "outstanding": self.outstanding,
            "accumulation": self.report.as_record(),
        }


class AccumulationYieldController:
    """The method-loop adapter over one Episode path's ordered score record."""

    def __init__(
        self,
        *,
        epoch: str,
        parameters: Mapping[str, object],
        initial_score: float = 0.0,
    ) -> None:
        if not isinstance(epoch, str) or not epoch.strip():
            raise ValueError("epoch must be non-empty text")
        start = _finite(initial_score, "initial_score")
        if start < 0.0:
            raise ValueError("initial_score must be nonnegative")
        self.epoch = epoch
        self.parameters = MappingProxyType(validate_accumulation_yield_parameters(parameters))
        self._initial_score = start
        self._history = [start]
        self._failures = 0
        self._outstanding: float | None = None
        self._offered: list[float | None] = [None]
        self._report = self._fit()

    def _fit(self) -> AccumulationYieldReport:
        return estimate_accumulation_yield(
            self._history, self.parameters, outstanding_history=self._offered
        )

    def observe(
        self,
        unit_label: str,
        value: object,
        *,
        is_root: bool,
    ) -> AccumulationControllerStep:
        del unit_label, is_root
        if not isinstance(value, AccumulationObservation):
            raise TypeError("AccumulationYieldController requires an AccumulationObservation")
        previous = self._history[-1]
        if value.evaluated:
            score = value.score
            if value.outstanding is not None:
                self._outstanding = value.outstanding
        else:
            score = previous
            self._failures += 1
        self._history.append(score)
        self._offered.append(self._outstanding)
        self._report = self._fit()
        return AccumulationControllerStep(
            report=self._report,
            score=score,
            gain=score - previous,
            evaluated=value.evaluated,
        )

    def state(self) -> AccumulationControllerState:
        return AccumulationControllerState(
            epoch=self.epoch,
            report=self._report,
            history=tuple(self._history),
            failures=self._failures,
            outstanding=self._outstanding,
        )

    def transitioned(self, epoch: str) -> "AccumulationYieldController":
        if epoch == self.epoch:
            raise ValueError("a transitioned controller requires a new epoch")
        return AccumulationYieldController(
            epoch=epoch, parameters=self.parameters, initial_score=self._initial_score
        )


def compose_accumulation_controller(
    *,
    epoch: str,
    parameters: Mapping[str, object],
    initial_score: float | Callable[[tuple[tuple[str, str], ...]], float] = 0.0,
) -> ControllerFactory:
    """Bind the accumulation yield estimator to ``Grain.controller``.

    Each invocation of the returned factory opens an independent, path-scoped
    score record. ``initial_score`` is the credit already held when a path
    opens: a number, or a callable of the path for Episodes that open under
    credit earned elsewhere. This composition consumes AccumulationObservation,
    not CreditObservation.
    """

    if not isinstance(epoch, str) or not epoch.strip():
        raise ValueError("epoch must be non-empty text")
    frozen = MappingProxyType(validate_accumulation_yield_parameters(parameters))
    if not callable(initial_score):
        _finite(initial_score, "initial_score")

    def open_controller(
        path: tuple[tuple[str, str], ...],
    ) -> AccumulationYieldController:
        if not isinstance(path, tuple) or not path:
            raise ValueError("controller path must be a non-empty tuple")
        return AccumulationYieldController(
            epoch=epoch,
            parameters=frozen,
            initial_score=initial_score(path) if callable(initial_score) else initial_score,
        )

    return open_controller


_PARAMETER_SCHEMA = {
    "type": "object",
    "properties": {
        "score_resolution": {"type": "number", "exclusiveMinimum": 0},
        "initial_expectation": {"type": "number", "exclusiveMinimum": 0},
        "max_score": {"type": "number", "exclusiveMinimum": 0},
        "weigh_outstanding": {"type": "boolean"},
    },
    "required": list(_REQUIRED),
    "additionalProperties": False,
}
_PROVENANCE = {
    "source_repository": SOURCE_REPOSITORY,
    "source_path": SOURCE_PATH,
    "source_sha256": SOURCE_SHA256,
    "input_contract": (
        "Ordered scores, one per completed unit, after a starting score; "
        "optionally the outstanding credit at each score."
    ),
    "exposure_formula": (
        "observations + 1, or, when outstanding credit is weighed, the credit "
        "outstanding at the start plus the credit outstanding before each observation"
    ),
    "rate_formula": "(initial_expectation + credit gained) / exposure",
    "expectation_formula": (
        "the rate, or, when outstanding credit is weighed, the credit now "
        "outstanding times the rate"
    ),
    "stop_rule": (
        "after an observation, expectation below score_resolution; at once when "
        "nothing is outstanding or the score has reached max_score"
    ),
    "withdrawn_credit": (
        "the most credit held so far is fitted; credit earned back is not a new "
        "gain and the observations it took are still exposure"
    ),
    "parameter_schema": _PARAMETER_SCHEMA,
}
_SCENARIOS = (
    "initial.expectation",
    "gainless.decay",
    "gain.raises",
    "gain.size",
    "outstanding.weighing",
    "withdrawal.recovery",
    "initial.patience",
    "deterministic.repeat",
)


def _gainless_until_stop(implementation: Callable, record: list[float], parameters):
    """Extend a record with observations that gain nothing until it stops; returns the reports."""

    reports = []
    while not reports or not reports[-1].should_yield:
        record.append(record[-1])
        reports.append(implementation(tuple(record), parameters))
        if len(reports) > 10000:
            raise AssertionError("the expectation did not fall without gain")
    return reports


def evaluate_accumulation_yield_scenarios(
    implementation: Callable[..., AccumulationYieldReport],
    parameters: Mapping[str, object],
) -> FunctionEvaluationReport:
    """Exercise the fitted curve's invariants on deterministic score records."""

    base = dict(validate_accumulation_yield_parameters(parameters))
    base["max_score"] = None
    plain = {**base, "weigh_outstanding": False}
    weighed = {**base, "weigh_outstanding": True}
    resolution = base["score_resolution"]
    initial = base["initial_expectation"]
    step = 3.0 * max(initial, resolution)
    offer = 10.0 * step

    def close(left: float, right: float) -> bool:
        return math.isclose(left, right, rel_tol=1e-12)

    unobserved = implementation((0.0,), plain)
    unobserved_weighed = implementation((0.0,), weighed, outstanding_history=(offer,))

    gainless = _gainless_until_stop(implementation, [0.0], plain)

    before_gain = implementation((0.0, 0.0, 0.0), plain)
    without_gain = implementation((0.0, 0.0, 0.0, 0.0), plain)
    with_gain = implementation((0.0, 0.0, 0.0, step), plain)

    small_rises = [index * resolution for index in range(4)]
    large_rises = [10.0 * score for score in small_rises]
    small = implementation(tuple(small_rises), plain)
    large = implementation(tuple(large_rises), plain)
    small_stop = _gainless_until_stop(implementation, small_rises, plain)[-1]
    large_stop = _gainless_until_stop(implementation, large_rises, plain)[-1]

    scores = tuple(index * step for index in range(4))
    offered = tuple(offer - score for score in scores)
    drawn = implementation(scores, weighed, outstanding_history=offered)
    halved = implementation(
        scores, weighed, outstanding_history=(*offered[:-1], offered[-1] / 2.0)
    )
    exposure = offered[0] + sum(offered[:-1])
    complete = implementation(
        (0.0, offer), weighed, outstanding_history=(offer, 0.0)
    )

    lost = tuple(score * step for score in (0, 1, 2, 3, 4, 1, 2, 3, 4))
    recovery = [implementation(lost[:length], plain) for length in range(6, len(lost) + 1)]
    held = implementation(tuple(score * step for score in (0, 1, 2, 3, 4, 4, 4, 4, 4)), plain)

    patient_parameters = {**plain, "initial_expectation": step}
    eager = _gainless_until_stop(implementation, [0.0], plain)[-1]
    patient = _gainless_until_stop(implementation, [0.0], patient_parameters)[-1]

    repeated = implementation(scores, weighed, outstanding_history=offered)

    outcomes = (
        (
            "initial.expectation",
            not unobserved.should_yield and not unobserved_weighed.should_yield
            and unobserved.yield_expectation == initial
            and close(unobserved_weighed.yield_expectation, initial),
            {"expectation": unobserved.yield_expectation,
             "weighed.expectation": unobserved_weighed.yield_expectation},
            "before any observation the expectation must be the initial expectation",
        ),
        (
            "gainless.decay",
            all(
                close(report.yield_expectation, initial / (report.observations + 1))
                and report.should_yield == (report.yield_expectation < resolution)
                for report in gainless
            )
            and gainless[-1].outcome == "saturated",
            {"final.expectation": gainless[-1].yield_expectation,
             "final.exposure": gainless[-1].exposure},
            "a record that never gains must read initial / (observations + 1) "
            "and stop when that is below the resolution",
        ),
        (
            "gain.raises",
            with_gain.yield_expectation > without_gain.yield_expectation
            and with_gain.yield_expectation > before_gain.yield_expectation
            and close(with_gain.yield_expectation, (initial + step) / 4.0),
            {"before": before_gain.yield_expectation,
             "without.gain": without_gain.yield_expectation,
             "with.gain": with_gain.yield_expectation},
            "a gain must raise the expectation by its size over the exposure",
        ),
        (
            "gain.size",
            close(large.gained, 10.0 * small.gained)
            and close(small.yield_expectation, (initial + small.gained) / 4.0)
            and close(large.yield_expectation, (initial + large.gained) / 4.0)
            and large.yield_expectation > small.yield_expectation
            and large_stop.exposure > small_stop.exposure,
            {"small.expectation": small.yield_expectation,
             "large.expectation": large.yield_expectation,
             "small.stop.exposure": small_stop.exposure,
             "large.stop.exposure": large_stop.exposure},
            "the same rises must count for more when they are larger",
        ),
        (
            "outstanding.weighing",
            close(drawn.exposure, exposure)
            and close(drawn.yield_rate, (initial + drawn.gained) / exposure)
            and close(drawn.yield_expectation, offered[-1] * drawn.yield_rate)
            and close(halved.yield_expectation, drawn.yield_expectation / 2.0)
            and not drawn.should_yield
            and complete.should_yield and complete.outcome == "complete",
            {"exposure": drawn.exposure, "rate": drawn.yield_rate,
             "expectation": drawn.yield_expectation,
             "halved.expectation": halved.yield_expectation},
            "the expectation must be the outstanding credit times the fitted "
            "rate, and nothing outstanding must stop at once",
        ),
        (
            "withdrawal.recovery",
            not any(report.should_yield for report in recovery)
            and all(
                later.yield_expectation < earlier.yield_expectation
                for earlier, later in zip(recovery, recovery[1:])
            )
            and recovery[-1] == held
            and close(held.gained, 4.0 * step),
            {"gained": recovery[-1].gained, "exposure": recovery[-1].exposure,
             "expectation": recovery[-1].yield_expectation},
            "credit earned back must not be a new gain, and recovery must not stop the record",
        ),
        (
            "initial.patience",
            patient.exposure > eager.exposure,
            {"eager.stop.exposure": eager.exposure,
             "patient.stop.exposure": patient.exposure},
            "a larger initial expectation must take more exposure without gain to stop",
        ),
        (
            "deterministic.repeat",
            repeated == drawn,
            {"equal": float(repeated == drawn)},
            "identical records must produce identical reports",
        ),
    )
    return FunctionEvaluationReport(
        tuple(
            FunctionScenarioOutcome(
                scenario_id=name,
                passed=bool(passed),
                measurements=measurements,
                failure="" if passed else failure,
            )
            for name, passed, measurements, failure in outcomes
        )
    )


accumulation_function_library = FunctionLibrary(
    evaluated_interfaces=("rarefaction.accumulation_curve",),
)
ACCUMULATION_YIELD = accumulation_function_library.register(
    LibraryFunction(
        library="rarefaction",
        function_id="accumulation_yield_v1",
        interface="rarefaction.accumulation_curve",
        description=(
            "Fit the accumulation curve of an ordered score record from a "
            "stated initial expectation and stop when the next observation is "
            "expected to gain less than the score resolution."
        ),
        implementation=FunctionImplementation(__name__, "estimate_accumulation_yield", False),
        input_type=(
            "Ordered score record plus initial_expectation, score_resolution "
            "and the optional outstanding credit at each score"
        ),
        output_type="AccumulationYieldReport",
        effect="Pure numerical estimation over the whole record; no identity state and no window.",
        failure_contract=(
            "Rejects an empty record, negative or non-finite scores, an "
            "outstanding history that is not one value per score and invalid "
            "parameters; a record with no observation continues unless nothing "
            "is left to earn."
        ),
        evaluation=FunctionEvaluationSpec(
            FunctionImplementation(__name__, "evaluate_accumulation_yield_scenarios", False),
            _SCENARIOS,
            {"score_resolution": 1.0, "initial_expectation": 4.0},
        ),
        provenance=_PROVENANCE,
    )
)

COMPOSE_ACCUMULATION_CONTROLLER = controller_function_library.register(
    LibraryFunction(
        library="controller_composition",
        function_id="compose_accumulation_controller",
        interface="controller.compose_accumulation_yield",
        description=(
            "Bind the accumulation yield estimator to one ordered score record "
            "per Episode path."
        ),
        implementation=FunctionImplementation(__name__, "compose_accumulation_controller", False),
        input_type="epoch, the estimator's parameters and the optional initial score",
        output_type="ControllerFactory producing AccumulationYieldController",
        effect="Opens independent ordered score records at the existing Grain.controller boundary.",
        failure_contract=(
            "Requires AccumulationObservation values and valid parameters; a "
            "failed observation holds the score and is an observation that gained nothing."
        ),
        provenance=_PROVENANCE,
    )
)


__all__ = [
    "ACCUMULATION_YIELD",
    "COMPOSE_ACCUMULATION_CONTROLLER",
    "AccumulationControllerState",
    "AccumulationControllerStep",
    "AccumulationObservation",
    "AccumulationYieldController",
    "AccumulationYieldReport",
    "accumulation_curve",
    "accumulation_function_library",
    "accumulation_yield",
    "compose_accumulation_controller",
    "estimate_accumulation_yield",
    "evaluate_accumulation_yield_scenarios",
    "validate_accumulation_yield_parameters",
]
