"""The checks tried on made-up inputs, in words the designing Episode's own model is shown.

A check go tries the folder on inputs and outcomes this Episode makes up, and
what that trial produced (a credit, a report holding an invented number) is no
fact about the task. So each such check is said as what was tried and what was
or was not seen, never as a value the trial produced. The reasons of the checks
made on the folder alone (whether it loads, whether its tools are the
library's) hold nothing made up and are kept, cut to two sentences. These words
stay inside this Episode: its report says only whether the folder is ready.
"""

from __future__ import annotations

import re
from typing import Any

# For each check tried on made-up inputs: what was tried, what passing shows, and what not passing shows.
TRIED: dict[str, tuple[str, str, str]] = {
    "a_go_can_adjust": (
        "Trial goes of the task were made with stand-ins for its tools.",
        "A go calls the library's ask_model, so it can look at what came back and adjust.",
        "No trial go called the library's ask_model with a call that fits, so every go is fixed code.",
    ),
    "runs_its_own_chain": (
        "The folder's files were driven in the order a run drives them, on a made-up message and outcomes.",
        "Each file read what the one before it wrote, and the report is one a run takes.",
        "One file did not read what another wrote, or the report is one a run refuses.",
    ),
    "a_go_can_be_made": (
        "Trial goes of the task were made with stand-ins for its tools, its commands read and not run.",
        "Every call fitted what its tool takes, every command could be read, and go returned a dict.",
        "A call did not fit what its tool takes, a command could not be read, or go did not return a dict.",
    ),
    "credit_responds": (
        "Credit was read on made-up summaries, from less established to more, and on pairs that differ only in what "
        "the goal is not about.",
        "Credit rose with what is established and ignored the rest.",
        "Credit did not rise with what is established, or moved with what the goal is not about.",
    ),
    "credit_rises_with_better": (
        "Credit was read on made-up outcomes that differ only in one measured result, better in the second.",
        "Credit gave more to every better result.",
        "Credit did not give more to a better result, or no such pair was tried.",
    ),
    "work_of_a_command_counts": (
        "A trial go was made whose commands were answered with made-up output that holds a measured result.",
        "The credit rose on that go's outcome: the task reads what its command returned and keeps it.",
        "The credit did not rise on that go's outcome: the task keeps nothing of what its command printed, or the go "
        "did not reach its command.",
    ),
    "estimator_behaviour": (
        "The stop rule was walked over made-up records and over records code makes.",
        "It stops when nothing more comes and not before, and answers to the credits, not to a count of goes.",
        "It stopped where credit was coming, did not stop where nothing came, or answered only to a count of goes.",
    ),
    "stop_holds_while_improving": (
        "The stop rule was walked over a made-up run of goes whose measured result keeps improving.",
        "It did not stop while the work kept improving.",
        "It stopped while the work was still improving, or no such run was tried.",
    ),
    "asked_is_offered": (
        "The pieces a parent would ask for were compared with OFFERS.",
        "Every such piece is offered.",
        "A piece a parent would ask for is not offered.",
    ),
    "report_is_a_report": (
        "final_to_parent was called on made-up summaries, and what it returned judged as a run judges a report.",
        "Every return is a report a run takes.",
        "A return is one a run would refuse.",
    ),
    "reports_rows": (
        "final_to_parent was called on made-up summaries, and what it returned read for rows of the parent's measures.",
        "A report holds a row for one of the measures.",
        "No report holds a row for one of the parent's measures.",
    ),
    "needs_come_back": (
        "The message the root's own code builds for a run was tried on the folder, and the report after a trial go "
        "was judged as a run judges one.",
        "The message was taken and the report holds every asked need in found or in not_settled.",
        "The message was refused, or the report after the trial go is one a run refuses.",
    ),
    "credit_rises_with_needs": (
        "Credit was read on made-up summaries whose reports differ by one more need filled.",
        "Credit gave more to every summary that fills one more need.",
        "Credit did not give more to a summary that fills one more need, or no such pair was tried.",
    ),
    "own_grader_behaves": (
        "The folder's own grader was called on made-up measurements.",
        "It returned a whole sheet, the same twice on the same measurements, and was more certain of the surer ones.",
        "Its sheet lacked a part, changed between two calls on the same measurements, or was not more certain of the "
        "surer ones.",
    ),
}


def _two_sentences(text: str) -> str:
    return " ".join(re.split(r"(?<=[.!?])\s+", text.strip())[:2])


def reported(name: str, found: dict[str, Any]) -> dict[str, Any]:
    """A check in words: whether it passed, and a reason that holds no value of made-up inputs."""

    passed = found.get("passed") is True
    if name in TRIED:
        tried, shows, does_not = TRIED[name]
        return {"passed": passed, "reason": f"{tried} {shows if passed else does_not}"}
    return {"passed": passed, "reason": _two_sentences(str(found.get("reason") or "No reason was recorded."))}
