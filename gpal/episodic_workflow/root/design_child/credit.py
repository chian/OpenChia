"""What the design Episode's work is worth: the checks its folder passed when they were last made.

Credit reads the summary's "checks", the checks made most recently: by a check
go, or by code right after a sitting, which checks the folder as that sitting
left it. So every go changes or confirms the credit at once, and a folder that
regresses loses credit. Finding that a check fails is not credited; passing is.

The formula is provisional and stays in this form: one point per check passed.
"""

from __future__ import annotations

MEANING = (
    "How many checks the folder passed when they were last made, as it stands. Code checks the folder right after "
    "every sitting, and a check go checks it on made-up inputs. Each check is one fact worked out by code about the "
    "folder: that it loads; that its tools are the library's, bound in TOOLS; that one of them reaches a model, so "
    "a go can look at what came back and adjust; that its own files run in the order a run uses them; that a go of "
    "its task, tried with stand-ins in place of its tools, calls each tool as that tool takes it, hands run_command "
    "only commands that can be read, and returns an outcome; that its credit answers to what is established; that "
    "its yield estimator behaves on records; that what its parent asks for is something it offers; that what its "
    "final_to_parent returns is a report a run takes; and, when the parent gave claims, that a report holds a "
    'number for one of them in row form {"claim", "value", "go"}. Until there has been a check go, a sitting is '
    "checked only on those that need nothing but the folder, since the others need made-up inputs. It runs from "
    "zero, before any check is made, to the number of checks this design has, when every one passes. A folder that "
    "passes more checks than before is closer to done; one that passes fewer has lost ground."
)


def credit(summary: dict) -> float:
    return float(sum(1 for result in summary["checks"].values() if result.get("passed") is True))
