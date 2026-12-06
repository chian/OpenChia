"""What the design Episode's work is worth: the checks its folder passes as it stands.

Credit reads the summary's "checks" (what the last check of the folder saw),
so a sitting that changes files earns nothing until the folder is checked,
and a folder that regresses loses credit. Finding that a check fails is not
credited; passing is.
"""

from __future__ import annotations

MEANING = (
    "How many of the checks the folder passes as it stands. Each check is one fact worked out by code about the "
    "folder: that it loads, that its own files run in the order a run uses them, that its credit answers to what "
    "is established, that its yield estimator behaves on records, that what its parent asks for is something it "
    "offers, and that what its final_to_parent returns is a report a run takes. Before any check has been made "
    "the credit is zero. A folder that passes more checks than before is closer to done; one "
    "that passes fewer has lost ground."
)


def credit(summary: dict) -> float:
    return float(sum(1 for result in summary["checks"].values() if result.get("passed") is True))
