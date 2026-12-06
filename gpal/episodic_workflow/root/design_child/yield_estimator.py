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

How many checks there are depends on the design: nine, and a tenth,
reports_rows, when the parent gave claims. The record shows which: every
outcome that holds checks holds those made of the folder, and reports_rows is
among them from the first check go on whenever it is made at all. Before any
check go only folder_loads, binds_library_tools and a_go_can_adjust are made,
so the credit cannot reach nine while the count is still unknown, and taking
nine then never ends an Episode that has a tenth check to pass.
"""

from __future__ import annotations

from typing import Any

from numeric_control_library.accumulation import accumulation_curve, accumulation_yield

# The check made only for a design whose parent gave claims: that a report holds a number for one of them in row form.
ROWS_CHECK = "reports_rows"

FORMULA = (
    "The line through the credit record: the library's accumulation curve "
    "(numeric_control_library.accumulation.accumulation_yield) with no outstanding credit given. Credit is the "
    "number of checks the folder passed when they were last made. max_score is the number of checks there are for "
    "this design: checks (9), plus 1 when the record shows reports_rows made, which happens only when the parent "
    "gave claims and from the first check go on; before any check go at most three checks are made, so 9 is taken. "
    "The scores are s0, the credit before go 1, then s_n, the most credit held after go n (a credit that falls is "
    "held at its best, so earning it back is no new gain). Every go n = 1, 2, ... is one observation, a sitting, a "
    "check or a go whose answer could not be used. After n goes: expected_next_gain = (initial_expectation + s_n - "
    "s0) / (n + 1), the checks one more go is expected to add; upper = max_score - s_n, the checks not yet passed, "
    "which no go can exceed. Fitted from the first go. Stop when s_n >= max_score (every check passes) or when "
    "expected_next_gain < score_resolution (less than half a check expected from another go). For example, with "
    "initial_expectation 3 and score_resolution 0.5, goes that gain nothing give expected gains 1.5, 1, 0.75, 0.6, "
    "0.5, 0.43: it stops after the sixth go; goes that gain one check every second go (credits 0, 1, 1, 2, 2, ...) "
    "never expect less than 0.5 and go on until all nine checks pass, after the eighteenth go; credits 2, 10 with "
    "reports_rows made stop after the second go, every one of the ten checks passing."
)

SETTINGS: dict[str, Any] = {
    # The checks made of every design: folder_loads, binds_library_tools, a_go_can_adjust, a_go_can_be_made,
    # runs_its_own_chain, credit_responds, estimator_behaviour, asked_is_offered, report_is_a_report. reports_rows
    # adds one when the parent gave claims.
    "checks": 9,
    # The checks expected from a go before any go is seen: a sitting on an empty folder is expected to make a few
    # pass. Every go moves the line from here, a gain up by its size and a go without gain down.
    "initial_expectation": 3.0,
    # Credit rises by whole checks, but a design often gains one only every second go, a sitting and then a check go
    # that tries it, so another go is worth making while half a check is expected of it. With a whole check, three
    # goes without gain ended a design before any check go, and one check every second go stopped it at 2 of 9.
    "score_resolution": 0.5,
}


def max_score(record: list[dict[str, Any]], settings: dict[str, Any]) -> float:
    """The checks there are for this design: ``checks``, and one more once the record shows reports_rows made."""

    rows = any(ROWS_CHECK in entry["outcome"].get("checks", {}) for entry in record)
    return float(settings["checks"] + (1 if rows else 0))


def fit(record: list[dict[str, Any]], settings: dict[str, Any]) -> dict[str, Any]:
    """The library's report on the record: its starting credit, then the credit after each go."""

    most = max_score(record, settings)
    held = accumulation_curve([record[0]["credit_before"], *(entry["credit_after"] for entry in record)])
    report = accumulation_yield(
        held,
        initial_expectation=settings["initial_expectation"],
        max_score=most,
        score_resolution=settings["score_resolution"],
    )
    return {
        "fitted": True,
        "expected_next_gain": report.yield_expectation,
        "upper": max(0.0, most - report.score),
        "accumulation_report": report.as_record(),
    }


def should_stop(fit_result: dict[str, Any], settings: dict[str, Any]) -> bool:
    return bool(fit_result["accumulation_report"]["should_yield"])
