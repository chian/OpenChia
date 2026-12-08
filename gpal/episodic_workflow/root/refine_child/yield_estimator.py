"""When the refining Episode has had enough goes.

Its credit is a share from 0 to 1 of what there was to gain, so what is left
to gain after each observation is 1 minus the credit held, and the fit is told
so: the library's accumulation curve, given that ceiling and what is left at
every step, expects of the next go the share still open times the rate at
which the record has filled it. A first try that takes most of what there was
leaves little open, and the rule ends the tuning a few tries later; tries that
never gain lower what is expected go by go until it falls below the smallest
gain worth a go; a try that takes all of it ends the tuning at once.

A go that did nothing (``nothing_done``: no record to replay yet, settings the
replay refused, an answer that could not be used) could not have changed the
credit, so it is no observation: it is left out of the fit, as if it were not
in the record. A try that was replayed and not taken, and a test run, are
observations, whatever they gained.
"""

from __future__ import annotations

from typing import Any

from numeric_control_library.accumulation import accumulation_curve, accumulation_yield

FORMULA = (
    "The observations n = 1, 2, ... are the goes that could have changed the credit: every go but one whose outcome "
    "says nothing_done (a try with no record to replay, a try whose settings the replay refused, an answer that "
    "could not be used), which is left out of every part of the fit. p0 is the credit before observation 1 and p_n "
    "the most credit held after observation n (a credit that falls is held at its best). What is left to gain after "
    "observation k is o_k = max(0, 1 - p_k), since the credit runs from 0 to 1. The fit is the library's "
    "accumulation curve (numeric_control_library.accumulation.accumulation_yield) with max_score 1 and o_0 ... o_n as "
    "the outstanding credit: rate = (initial_expectation + p_n - p0) / (o_0 + o_0 + o_1 + ... + o_(n-1)), and "
    "expected_next_gain = o_n x rate; upper = 1 - p_n. Fitted from the first observation; with none, not fitted. Stop "
    "when p_n reaches 1, when o_n < score_resolution, or when expected_next_gain < score_resolution. With "
    "initial_expectation 0.5 and score_resolution 0.09: tries that never gain expect 0.25, 0.167, 0.125, 0.1, 0.083 "
    "and are ended at the fifth; a first try that takes 0.8 and tries after it that take nothing expect 0.13, 0.118, "
    "0.108, 0.1, 0.093, 0.087 and are ended at the sixth; a first try that takes all of it is ended at once."
)

SETTINGS: dict[str, Any] = {
    # The share of what there was to gain one go is expected to take before any go is seen. A first try on a record
    # often takes most of it, as stop_below 2.5 for 0.35 did on the record the instructions show. With
    # score_resolution it decides when tries that never gain are ended: 0.5 / (n + 1) < 0.09 first at n = 5.
    "initial_expectation": 0.5,
    # The smallest expected gain worth another go, and the least left open worth working on: under a tenth of what
    # there was to gain. A try costs one ask of the model, a test run its time given.
    "score_resolution": 0.09,
}


def observations(record: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The goes that could have changed the credit, in order."""

    return [entry for entry in record if not entry["outcome"].get("nothing_done")]


def fit(record: list[dict[str, Any]], settings: dict[str, Any]) -> dict[str, Any]:
    observed = observations(record)
    if not observed:
        return {"fitted": False, "expected_next_gain": None, "upper": None}
    held = accumulation_curve([observed[0]["credit_before"], *(entry["credit_after"] for entry in observed)])
    report = accumulation_yield(
        held,
        initial_expectation=settings["initial_expectation"],
        max_score=1.0,
        score_resolution=settings["score_resolution"],
        outstanding_history=[max(0.0, 1.0 - credit) for credit in held],
    )
    return {
        "fitted": True,
        "expected_next_gain": report.yield_expectation,
        "upper": max(0.0, 1.0 - report.score),
        "accumulation_report": report.as_record(),
    }


def should_stop(fit_result: dict[str, Any], settings: dict[str, Any]) -> bool:
    return bool(fit_result["accumulation_report"]["should_yield"])
