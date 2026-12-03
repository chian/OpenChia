"""Library bindings for episodic_workflow's unchanged accumulation yield estimator.

The estimator lives beside this file in ``accumulation.py``. It judges an
ordered score record, which cannot be reconstructed from the Chao2 component's
anonymous frequency-of-frequencies state.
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
SOURCE_SHA256 = "ebed5b7b75dc4191eebe6f5a289f1a13f993307e5fbcfccd69e920b684ea85fd"

AccumulationYieldReport = upstream.AccumulationYieldReport
accumulation_curve = upstream.accumulation_curve
accumulation_yield = upstream.accumulation_yield

_REQUIRED = ("score_resolution", "initial_productive", "initial_dry")
_OPTIONAL = ("efficiency_fraction", "max_score", "weigh_outstanding")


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
            "accumulation_yield parameters require score_resolution, "
            "initial_productive and initial_dry, and admit only "
            "efficiency_fraction, max_score and weigh_outstanding besides"
        )
    normalized: dict[str, object] = {}
    for name in _REQUIRED:
        normalized[name] = _finite(parameters[name], name)
        if normalized[name] <= 0.0:
            raise ValueError(f"{name} must be positive")
    fraction = _finite(parameters.get("efficiency_fraction", 0.5), "efficiency_fraction")
    if not 0.0 < fraction <= 1.0:
        raise ValueError("efficiency_fraction must be in (0, 1]")
    normalized["efficiency_fraction"] = fraction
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


def estimate_accumulation_yield(
    score_record: Iterable[float],
    parameters: Mapping[str, object],
    *,
    outstanding: float | None = None,
) -> AccumulationYieldReport:
    """Judge one ordered score record: its starting score, then one score per observation.

    The record may lose credit; ``accumulation_curve`` selects the curve that is
    judged. ``outstanding`` is the credit the goal still offers and is used only
    when the parameters select ``weigh_outstanding``.
    """

    normalized = validate_accumulation_yield_parameters(parameters)
    resolution = normalized["score_resolution"]
    return accumulation_yield(
        accumulation_curve(score_record, score_resolution=resolution),
        max_score=normalized["max_score"],
        score_resolution=resolution,
        efficiency_fraction=normalized["efficiency_fraction"],
        outstanding=outstanding if normalized["weigh_outstanding"] else None,
        initial_productive=normalized["initial_productive"],
        initial_dry=normalized["initial_dry"],
    )


@dataclass(frozen=True)
class AccumulationObservation(ClosedRecord):
    """One completed unit's credit, admitted at the closed-record boundary.

    ``score`` is the credit held after the unit, in the accumulation the
    controller judges; ``outstanding`` is the credit the goal still offers, when
    the caller can state it. Use ``failed()`` for a unit that could not be
    evaluated: it holds the previous score and counts as one dry observation.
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
        self._report = self._judge()

    def _judge(self) -> AccumulationYieldReport:
        return estimate_accumulation_yield(
            self._history, self.parameters, outstanding=self._outstanding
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
        self._report = self._judge()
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
        "initial_productive": {"type": "number", "exclusiveMinimum": 0},
        "initial_dry": {"type": "number", "exclusiveMinimum": 0},
        "efficiency_fraction": {"type": "number", "exclusiveMinimum": 0, "maximum": 1},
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
    "input_contract": "Ordered scores, one per completed unit, after a starting score.",
    "yield_formula": "productive share of observations up to the last productive one, from the stated initial curve",
    "expectation_formula": "geometric dry-stretch probability, or its Beta-Bernoulli form when outstanding credit is weighed",
    "stop_rule": (
        "expectation below efficiency_fraction / (observations + 1) ** 2, or "
        "expectation times outstanding credit below score_resolution"
    ),
    "withdrawn_credit": "most credit held, or the re-earning since a withdrawal",
    "parameter_schema": _PARAMETER_SCHEMA,
}
_SCENARIOS = (
    "empty.record",
    "dry.contraction",
    "gain.restores",
    "rate.sensitivity",
    "outstanding.weighing",
    "withdrawal.reearning",
    "initial.curve",
    "deterministic.repeat",
)


def _dry_until_stop(implementation: Callable, record: list[float], parameters, **kwargs):
    """Extend a record with dry observations until the estimator stops; returns the reports."""

    reports = []
    while not reports or not reports[-1].should_yield:
        record.append(record[-1])
        reports.append(implementation(tuple(record), parameters, **kwargs))
        if len(reports) > 100000:
            raise AssertionError("the expectation did not fall under dry observations")
    return reports


def evaluate_accumulation_yield_scenarios(
    implementation: Callable[..., AccumulationYieldReport],
    parameters: Mapping[str, object],
) -> FunctionEvaluationReport:
    """Exercise the estimator's invariants on deterministic score records."""

    base = dict(validate_accumulation_yield_parameters(parameters))
    base["max_score"] = None
    plain = {**base, "weigh_outstanding": False}
    weighed = {**base, "weigh_outstanding": True}
    resolution = base["score_resolution"]
    step = 2.0 * resolution
    productive = [index * step for index in range(4)]
    large = 1.0e6 * resolution
    modest = 50.0 * resolution

    empty = implementation((0.0,), plain)
    dry_reports = _dry_until_stop(implementation, list(productive), plain)
    expectations = [report.yield_expectation for report in dry_reports]
    restored = implementation((*productive, *([productive[-1]] * 3), productive[-1] + step), plain)
    frequent = implementation((*(index * step for index in range(9)), *([8 * step] * 3)), plain)
    sparse = implementation((0.0, 0.0, 0.0, 0.0, step, step, step, step), plain)
    complete = implementation((0.0, step), weighed, outstanding=0.0)
    unweighted_dry = len(dry_reports)
    outlasting = implementation(
        (*productive, *([productive[-1]] * unweighted_dry)), weighed, outstanding=large
    )
    weighed_reports = _dry_until_stop(implementation, list(productive), weighed, outstanding=large)
    withdrawn = implementation((0.0, 4 * step, 2 * step, 3 * step), plain)
    exceeded = implementation((0.0, 4 * step, 2 * step, 5 * step), plain)
    patient_parameters = {
        **weighed,
        "initial_productive": base["initial_productive"],
        "initial_dry": 24.0 * base["initial_dry"],
    }
    eager_dry = len(_dry_until_stop(implementation, [0.0], weighed, outstanding=modest))
    patient_dry = len(_dry_until_stop(implementation, [0.0], patient_parameters, outstanding=modest))
    repeated = implementation((0.0,), plain)

    outcomes = (
        (
            "empty.record",
            not empty.should_yield and empty.observations == 0 and empty.yield_expectation == 1.0,
            {"observations": empty.observations, "expectation": empty.yield_expectation},
            "a record with no observation must continue",
        ),
        (
            "dry.contraction",
            all(later < earlier for earlier, later in zip(expectations, expectations[1:]))
            and dry_reports[-1].outcome == "saturated",
            {"dry.until.stop": len(dry_reports), "final.expectation": expectations[-1]},
            "every dry observation must lower the expectation until the record stops",
        ),
        (
            "gain.restores",
            not restored.should_yield and restored.dry_observations == 0
            and restored.yield_expectation == 1.0,
            {"dry": restored.dry_observations, "expectation": restored.yield_expectation},
            "a gain must restore the expectation",
        ),
        (
            "rate.sensitivity",
            frequent.dry_observations == sparse.dry_observations
            and frequent.yielding_rate > sparse.yielding_rate
            and frequent.yield_expectation < sparse.yield_expectation,
            {"frequent.expectation": frequent.yield_expectation,
             "sparse.expectation": sparse.yield_expectation},
            "the same dry stretch must count for more after frequent gains",
        ),
        (
            "outstanding.weighing",
            complete.should_yield and complete.outcome == "complete"
            and not outlasting.should_yield
            and weighed_reports[-1].yield_expectation * large < resolution
            and len(weighed_reports) > unweighted_dry,
            {"unweighted.dry": unweighted_dry, "weighed.dry": len(weighed_reports),
             "final.expected.gain": weighed_reports[-1].yield_expectation * large},
            "outstanding credit must decide: none stops at once, much outlasts a dry stretch",
        ),
        (
            "withdrawal.reearning",
            withdrawn.score == 3 * step and withdrawn.observations == 1
            and exceeded.score == 5 * step and exceeded.observations == 3,
            {"reearning.observations": withdrawn.observations,
             "exceeded.observations": exceeded.observations},
            "re-earned credit must be judged apart from the most credit held",
        ),
        (
            "initial.curve",
            patient_dry > eager_dry,
            {"eager.dry": eager_dry, "patient.dry": patient_dry},
            "a sparser initial curve must take more dry observations to stop",
        ),
        (
            "deterministic.repeat",
            repeated == empty,
            {"equal": float(repeated == empty)},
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
            "Judge an ordered score record by the chance that its present dry "
            "stretch is only a gap at the record's own yielding rate."
        ),
        implementation=FunctionImplementation(__name__, "estimate_accumulation_yield", False),
        input_type="Ordered score record plus the initial curve, score_resolution and optional outstanding credit",
        output_type="AccumulationYieldReport",
        effect="Pure numerical estimation; no identity, window or unit-count state.",
        failure_contract=(
            "Rejects an empty record, negative or non-finite scores and invalid "
            "parameters; a record with no observation continues."
        ),
        evaluation=FunctionEvaluationSpec(
            FunctionImplementation(__name__, "evaluate_accumulation_yield_scenarios", False),
            _SCENARIOS,
            {"score_resolution": 1.0, "initial_productive": 1.0, "initial_dry": 1.0},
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
            "failed observation holds the score and counts as one dry observation."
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
