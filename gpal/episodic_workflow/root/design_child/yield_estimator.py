"""When the Episode that designs a child Episode folder has had enough goes.

Designing gains about a check at a time, not a share of what is left: a sitting
that fixes one part makes one more check pass, whatever else is still wrong. So
the library's accumulation curve is fitted with no outstanding credit given,
which makes it the line through the record. It is imported from
``numeric_control_library`` and not written again.

Every go is one observation, scored with the credit after it. A sitting is
checked by code as soon as it ends, so its own gain is known at once; a check
go confirms or changes the credit; a go whose answer from the model could not
be used gained nothing, and its score says so. With every go an observation
and the fit made from the first, a folder that passes every check stops at
once, and an Episode whose goes gain nothing stops by the line through them.
"""

from __future__ import annotations

from typing import Any

from numeric_control_library.accumulation import accumulation_curve, accumulation_yield

FORMULA = (
    "The line through the credit record: the library's accumulation curve "
    "(numeric_control_library.accumulation.accumulation_yield) with no outstanding credit given. Credit is the "
    "number of checks the folder passed when they were last made. The scores are s0, the credit before go 1, then "
    "s_n, the most credit held after go n (a credit that falls is held at its best, so earning it back is no new "
    "gain). Every go n = 1, 2, ... is one observation, a sitting, a check or a go whose answer could not be used. "
    "After n goes: expected_next_gain = (initial_expectation + s_n - s0) / (n + 1), the checks one more go is "
    "expected to add; upper = max_score - s_n, the checks not yet passed, which no go can exceed. Fitted from the "
    "first go. Stop when s_n >= max_score (every check passes) or when expected_next_gain < score_resolution "
    "(less than one check expected from another go). For example, with initial_expectation 3 and score_resolution "
    "1, credits 2, 5, 5, 5, 5, 5, 5, 5 give expected gains 2.5, 2.67, 2, 1.6, 1.33, 1.14, 1, 0.89: it stops after "
    "the eighth go."
)

SETTINGS: dict[str, Any] = {
    # The checks there are: folder_loads, binds_library_tools, runs_its_own_chain, credit_responds,
    # estimator_behaviour, asked_is_offered, report_is_a_report. A folder passing all of them has nothing left to gain.
    "max_score": 7,
    # The checks expected from a go before any go is seen: a sitting on an empty folder is expected to make a few
    # pass. Every go moves the line from here, a gain up by its size and a go without gain down.
    "initial_expectation": 3.0,
    # Credit rises by whole checks, so one check is the smallest gain there is; less than one expected is not
    # worth another go.
    "score_resolution": 1.0,
}


def fit(record: list[dict[str, Any]], settings: dict[str, Any]) -> dict[str, Any]:
    """The library's report on the record: its starting credit, then the credit after each go."""

    held = accumulation_curve([record[0]["credit_before"], *(entry["credit_after"] for entry in record)])
    report = accumulation_yield(
        held,
        initial_expectation=settings["initial_expectation"],
        max_score=settings["max_score"],
        score_resolution=settings["score_resolution"],
    )
    return {
        "fitted": True,
        "expected_next_gain": report.yield_expectation,
        "upper": max(0.0, settings["max_score"] - report.score),
        "accumulation_report": report.as_record(),
    }


def should_stop(fit_result: dict[str, Any], settings: dict[str, Any]) -> bool:
    return bool(fit_result["accumulation_report"]["should_yield"])
