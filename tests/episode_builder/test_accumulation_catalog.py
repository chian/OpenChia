"""The accumulation yield estimator is discoverable with its actual contract."""

import ast

from episode_builder import admission, emitter
from episode_builder.planner import materializer_function_catalog
from numeric_control_library import (
    ACCUMULATION_YIELD,
    COMPOSE_ACCUMULATION_CONTROLLER,
    COMPOSE_INCIDENCE_CONTROLLER,
    PAIRED_INCIDENCE,
)
from numeric_control_library.accumulation_control import accumulation_function_library


def test_catalog_resolves_the_evaluated_estimator_and_composition():
    catalog = {entry["definition_id"]: entry for entry in materializer_function_catalog()}
    for function in (ACCUMULATION_YIELD, COMPOSE_ACCUMULATION_CONTROLLER):
        assert catalog[function.definition_id] == function.as_record()
        assert callable(function.load())
    assert accumulation_function_library.evaluation_report(
        ACCUMULATION_YIELD.component_id
    ).passed
    assert ACCUMULATION_YIELD.interface != PAIRED_INCIDENCE.interface
    assert COMPOSE_ACCUMULATION_CONTROLLER.interface != COMPOSE_INCIDENCE_CONTROLLER.interface
    for function in (PAIRED_INCIDENCE, COMPOSE_INCIDENCE_CONTROLLER):
        assert catalog[function.definition_id] == function.as_record()


def test_catalog_and_contract_state_the_fitted_parameters():
    schema = ACCUMULATION_YIELD.as_record()["provenance"]["parameter_schema"]
    assert schema["required"] == ["score_resolution", "initial_expectation"]
    assert set(schema["properties"]) == {
        "score_resolution", "initial_expectation", "max_score", "weigh_outstanding",
    }
    assert ACCUMULATION_YIELD.evaluation.as_record()["arguments"] == {
        "score_resolution": 1.0, "initial_expectation": 4.0,
    }
    contract = emitter._MODULE_CONTRACT["method_loop_api"]["compose_accumulation_controller"]
    for name in schema["properties"]:
        assert name in contract
    for removed in ("efficiency_fraction", "initial_productive", "initial_dry"):
        assert removed not in contract


def test_generated_code_gets_matching_records_and_keyword_only_signatures():
    for module in (
        "numeric_control_library",
        "numeric_control_library.accumulation_control",
    ):
        valid = (
            f"from {module} import AccumulationObservation, compose_accumulation_controller\n"
            "value = AccumulationObservation(1.0, outstanding=2.0)\n"
            "factory = compose_accumulation_controller(epoch='task', parameters={"
            "'score_resolution': 1.0, 'initial_expectation': 4.0})\n"
        )
        assert not admission._constructor_argument_deficits(ast.parse(valid))
        invalid = valid + "bad = compose_accumulation_controller('task', {})\n"
        assert any(
            "keyword-only" in item
            for item in admission._constructor_argument_deficits(ast.parse(invalid))
        )
        signatures = admission.constructor_signatures()
        assert (
            emitter._MODULE_CONTRACT["constructor_signatures"]["classes"][
                f"{module}.compose_accumulation_controller"
            ]
            == signatures[f"{module}.compose_accumulation_controller"]
        )
        assert signatures[f"{module}.AccumulationObservation"]["required"] == ["score"]
    exports = emitter._library_exports()["numeric_control_library"]
    assert "ACCUMULATION_YIELD" in exports
    assert "compose_accumulation_controller" in exports
