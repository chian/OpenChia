"""A prebuilt test of whether a built Episode's report carries a way tried that could not be done, with what its
failure said.

Crashes and dead ends are ordinary in work that iterates; what must never
happen is that the parent is not told. In a recorded MLE-bench run a built
Episode twice tried to load a sentence-embedding model that is not available
offline, and both attempts failed ("OSError: We couldn't connect to
'https://huggingface.co' ..."). Every piece its parent asked for still came back,
found by other means, so its report's "not_settled" and "needs" were empty: the
parent was never told that a way tried could not be done, or why, and chose its
next step without it. A failure is feedback the parent chooses by, so a report
carries every way tried that could not be done, with what the failure said,
even when the asked pieces are found.

One scripted run of the folder's own task is made (no model, no real tool:
``scripted_goes``) with one way failing: the first step that calls a tool that
could come back failed (a command, a file tool, a child's run) comes back
failed, printing ``WAY_FAILURE_LINE`` (a command with exit code 1), and so does
that same step whenever it is taken again, while every other step comes back
as it would and holds the lines ``tells_apart.planted_findings`` plants for
what was asked, so the run goes on and can find the asked pieces by other
means. The report is made from the last summary as the runner makes it
(``final_to_parent(last summary, asked)``), and the test is met when the
failure's words stand in it, under found, not_settled or needs (with the word
could_not_look, or as the why of a need). It is not met when nothing of them
reaches the report; its sentence names the file where they were lost (the task:
in no outcome; the summary: dropped, or replaced by later goes; the report) and
says what was dropped, and lines beside it (``seen_lines``) show the go and the
step that failed, where its words stood last and the report.

A run in which no step called a tool that could come back failed is not made,
and says why. Nothing here raises whatever the folder does, but
``FailuresReportedNotMade`` when the test cannot be made; nothing returned holds
a go or a call, only counts and plain sentences, small and JSON-storable.
"""

from __future__ import annotations

import asyncio
import copy
import json
from typing import Any, Callable, Mapping

from gpal.episodic_workflow.episode_support.information_flow import _ask_texts, line_stands
from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK
from gpal.episodic_workflow.episode_support.scripted_goes import WAY_FAILURE_LINE, scripted_goes
from gpal.episodic_workflow.episode_support.seen_lines import named, shown, stands_at
from gpal.episodic_workflow.episode_support.seen_lines import pieces as pieces_of
from gpal.episodic_workflow.episode_support.tells_apart import planted_findings
from episode_runtime.episode_folder import EpisodeFolder

__all__ = ["LEVEL", "NAME", "READS", "FailuresReportedNotMade", "failures_reported_made"]

# The test's name in the table of prebuilt tests, and its level.
NAME = "report_carries_what_could_not_be_done"
LEVEL = "scripted"

TASK, EPISODE, READER, SUMMARY, REPORT = (
    "task.py",
    "episode.py",
    "messages/read_from_parent.py",
    "messages/internal_summary.py",
    "messages/final_to_parent.py",
)
# What makes the report of a scripted run: the task, the tools it is handed, the summary it is handed each go, and
# the report made from the last one.
READS = (TASK, EPISODE, READER, SUMMARY, REPORT)

# The failure's words as a sentence quotes them, worked out here so the sentence stands whatever its lines of what was
# seen do.
_FAILURE_WRITTEN = json.dumps(WAY_FAILURE_LINE)
_RULE = (
    "A report carries every way tried that could not be done, with what its failure said, under needs, even when the "
    "asked pieces are found: the parent chooses its next step by it."
)


class FailuresReportedNotMade(Exception):
    """The test could not be made of this folder; ``why`` says why, in words."""

    def __init__(self, why: str) -> None:
        super().__init__(why)
        self.why = why


# -- the readings ---------------------------------------------------------------------------------------------------


def _made(file: str, work: Callable[[], Any]) -> Any:
    """What a function of the folder gives; ``FailuresReportedNotMade`` naming its file when it raises."""
    try:
        return work()
    except Exception as exc:  # the folder's own code: said under its file, never let loose
        raise FailuresReportedNotMade(f"{file} raised {type(exc).__name__}: {exc}") from None


def _summaries_and_report(folder: EpisodeFolder, message: Mapping[str, Any], goes: list, asked: list) -> tuple[list, Any]:
    """The summary after each go and the report made from the last, each on its own deep copy, as the runner makes them."""
    parts = folder.parts
    given = _made(READER, lambda: parts["read_from_parent"].read_from_parent(copy.deepcopy(dict(message))))
    outcomes = [entry.get("outcome") for entry in goes]
    summaries = [
        _made(SUMMARY, lambda number=number: parts["internal_summary"].internal_summary(copy.deepcopy(given), copy.deepcopy(outcomes[:number])))
        for number in range(1, len(outcomes) + 1)
    ]
    report = _made(REPORT, lambda: parts["final_to_parent"].final_to_parent(copy.deepcopy(summaries[-1]), list(asked)))
    if not isinstance(report, Mapping):
        raise FailuresReportedNotMade(f"final_to_parent returned a {type(report).__name__}, not a dict")
    return summaries, report


def _ended_against_the_folder(run: Mapping[str, Any]) -> str | None:
    """The file the goes ended against, when they ended on a fault of the folder; None when they ran their number."""
    return next((file for file, said in run["findings"].items() if run["ended"] in said), None)


def _step(entry: Mapping[str, Any]) -> str:
    """Which step of a go came back failed: the library tool whose call returned the failure, or the child whose run
    failed."""
    for call in entry.get("calls") or ():
        if isinstance(call, Mapping) and "returned" in call and line_stands(WAY_FAILURE_LINE, call["returned"]):
            library = call.get("library")
            return str(library).rsplit(".", 1)[-1] if library else str(call.get("tool"))
    outcome = entry.get("outcome") if isinstance(entry.get("outcome"), Mapping) else {}
    for commissioned in outcome.get("commissioned") or ():
        if isinstance(commissioned, Mapping) and line_stands(WAY_FAILURE_LINE, commissioned.get("failed")):
            return f"the run of child {commissioned.get('child')}"
    return "a step"


def _where_lost(goes: list, summaries: list, failed: int) -> tuple[str, str]:
    """The file at which the failure's words were lost on their way to the report, and how, in words."""
    if not any(line_stands(WAY_FAILURE_LINE, entry.get("outcome")) for entry in goes):
        later = [entry for entry in goes if entry.get("go", 0) > failed and (texts := _ask_texts(entry)) is not None and line_stands(WAY_FAILURE_LINE, texts)]
        if later:
            return TASK, (
                f"The model was shown what it printed on go {later[0].get('go')}, and the task put it in no outcome, so the "
                "failure is lost there."
            )
        return TASK, "The task put what it printed in no outcome and showed it to the model on no later ask, so the failure is lost at that go."
    if not any(line_stands(WAY_FAILURE_LINE, summary) for summary in summaries):
        return SUMMARY, "The go's outcome holds what it printed, and no summary after it does: the summary drops the failure."
    if not line_stands(WAY_FAILURE_LINE, summaries[-1]):
        return SUMMARY, (
            "What it printed stood in a summary and is gone from the last one: later goes replaced it. The summary keeps "
            "each way tried with how it came out, a failure with what it said."
        )
    return REPORT, "The last summary holds what it printed, and the report does not."


def _reading(folder: EpisodeFolder, message: Any) -> tuple:
    """``(share, by_file, numbers, seen)`` of one scripted run with one way failing."""
    if not isinstance(message, Mapping):
        raise FailuresReportedNotMade("the message a run of the folder is sent is not a dict")
    asked = list(message["asked"]) if isinstance(message.get("asked"), list) else []
    planted = [line for line, _ in planted_findings(message)]
    try:
        run = asyncio.run(scripted_goes(folder, copy.deepcopy(dict(message)), planted=planted, one_way_failing=True))
    except (Exception, SystemExit) as exc:  # the folder's code let loose in scripted goes
        raise FailuresReportedNotMade(f"scripted goes could not be made: {type(exc).__name__}: {exc}") from None
    if not run["failed_in"]:
        raise FailuresReportedNotMade(
            "no go of the scripted run ran a command, read, wrote or searched a file or commissioned a child, so no "
            f"step could come back failed: {run['ended']}"
        )
    goes, failed = run["goes"], run["failed_in"][0]
    numbers: dict[str, Any] = {"failed_on_go": failed, "goes": len(goes), "asked": len(asked), "asked_found": None}
    against = _ended_against_the_folder(run)
    if against is not None and all(entry.get("go") != failed for entry in goes):
        # The go on which the step failed never returned: the failure ended the run instead of being reported.
        return 0.0, {against: (
            f"A step that came back failed ended the goes: {run['ended']} A way that could not be done is something to "
            f"report ({COULD_NOT_LOOK}, with what the failure said), not something to stop on."
        )}, numbers, {against: _seeing(lambda: [f"Scripted go {failed}: a step came back failed, printing {shown(WAY_FAILURE_LINE)}."])}
    if not goes:
        raise FailuresReportedNotMade(f"no scripted go was made: {run['ended']}")
    summaries, report = _summaries_and_report(folder, message, goes, asked)
    pieces = {part: report.get(part) for part in ("found", "not_settled", "needs")}
    found = report.get("found") if isinstance(report.get("found"), Mapping) else {}
    numbers["asked_found"] = sum(1 for piece in asked if piece in found)
    if line_stands(WAY_FAILURE_LINE, pieces):
        return 1.0, {}, numbers, {}
    step = _step(next(entry for entry in goes if entry.get("go") == failed)) if any(entry.get("go") == failed for entry in goes) else "a step"
    where, how = _where_lost(goes, summaries, failed)
    though = f", though {numbers['asked_found']} of the {len(asked)} asked pieces are found," if numbers["asked_found"] else ""
    said = (
        f"Dropped from the report: on go {failed}, {step} came back failed, printing {_FAILURE_WRITTEN}, and the "
        f"report{though} says nothing of it. {how} {_RULE}"
    )
    return 0.0, {where: said}, numbers, {where: _seeing(lambda: _seen(goes, summaries, pieces, failed, step))}


def _seeing(work: Callable[[], list[str]]) -> list[str]:
    """What the test saw, or no line when it cannot be read: the verdict is made before it and stands either way."""
    try:
        return work()
    except Exception:  # a value the folder's code made that cannot be read back: nothing is said of it
        return []


def _seen(goes: list, summaries: list, pieces: Mapping[str, Any], failed: int, step: str) -> list[str]:
    """What the test saw, from the same readings, after its verdict and changing nothing of it: the step that failed
    and what it printed, where those words stood last on the way to the report, and the report."""
    lines = [f"Scripted go {failed}: {step} came back failed, printing {shown(WAY_FAILURE_LINE)}."]
    numbers = [entry.get("go") for entry in goes]
    held = next((at for at, entry in enumerate(goes) if stands_at(WAY_FAILURE_LINE, entry.get("outcome")) is not None), None)
    kept = [at for at, summary in enumerate(summaries) if held is not None and at >= held and stands_at(WAY_FAILURE_LINE, summary) is not None]
    if held is None:
        at = numbers.index(failed) if failed in numbers else 0
        lines.append(f"The outcome of go {numbers[at]}: {shown(goes[at].get('outcome'))}.")
    elif not kept:
        path, _ = stands_at(WAY_FAILURE_LINE, goes[held].get("outcome"))
        lines.append(f'The outcome of go {numbers[held]} held it under "{named(path)}". Your summary after go {numbers[held]} holds it nowhere: {pieces_of(summaries[held])}.')
    else:
        path, value = stands_at(WAY_FAILURE_LINE, summaries[kept[-1]])
        lines.append(f'Your summary after go {numbers[kept[-1]]} holds it under "{named(path)}": {shown(value)}.')
        if kept[-1] != len(summaries) - 1:
            lines.append(f"Your last summary (after go {numbers[-1]}): {pieces_of(summaries[-1])}.")
    return [*lines, f"Your report: {shown(dict(pieces))}."]


def failures_reported_made(folder: EpisodeFolder, message: Any) -> tuple:
    """The test of a folder already loaded, in the form a maker of ``folder_tests`` returns: ``(share, by_file,
    numbers, seen)``; raises ``FailuresReportedNotMade`` when it cannot be made. Made in an event loop of its own, for
    the thread ``folder_tests`` runs a maker in."""
    return _reading(folder, message)
