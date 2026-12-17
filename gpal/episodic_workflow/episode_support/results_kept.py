"""Four prebuilt tests of whether a built Episode keeps, pays for and reports what its run found and handed in.

Real benchmark runs of hand-built designs showed four ways the result of a run is
lost or mispaid between what a tool returned and what reaches the parent:

- ``credit_pays_for_the_result_not_the_evidence``: a credit that paid for
  evidence found on the way (lines read, a measurement printed) in an Episode
  whose work is to hand in a result, so a run that handed in nothing ended with
  credit. Two scripted runs in which nothing can be handed in (every write or
  patch of a file, and every command that names a file the folder's RESULT
  names, comes back failed with ``HAND_IN_FAILURE_LINE``): one whose tools
  return the planted findings and a planted measurement, one that finds nothing.
  The first must earn no more credit than the second. Made only where the
  folder offers a hand-in (a scripted go wrote a file) or names a result file
  (its RESULT names one).
- ``report_holds_what_the_last_go_returned``: lines a step returned on the
  last go, which no later go was there to read, were reported as not looked at
  or as nothing there. One scripted run in which the planted findings come back
  only on the last go; the report must still hold them. Made only when the
  last go took a step that returned them.
- ``report_carries_the_best_not_the_latest``: the summary kept the latest
  result in place of the best, so a run that found a good result and then a
  worse one reported the worse. Two planted results, the better by the
  folder's own credit (each tried alone) coming back on the goes of the first
  half and the worse on the later goes; the report must carry the better.
  Made only when the folder's credit tells the two apart.
- ``findings_held_are_reported_found``: with nothing handed in, what was found
  was reported under not_settled. In the run of the first test whose tools
  returned the planted findings, each finding its last summary holds must stand
  under found in the report, and not under not_settled.

Each test is a scripted run of the folder's own task (no model, no real tool:
``scripted_goes``), its report made from its last summary as the runner makes it
(``final_to_parent(last summary, asked)``), and a sentence under the file where
the thing was lost when it is not met, with a few lines of what it saw
(``seen_lines``). Nothing here raises whatever the folder does, but ``NotMade``
when a test cannot be made of the folder and ``Waits`` when the folder has
nothing for it to try; nothing returned holds a go or a call, only counts and
plain sentences, small and JSON-storable.
"""

from __future__ import annotations

import asyncio
import copy
import re
from typing import Any, Callable, Mapping, Optional

from gpal.episodic_workflow.episode_support.information_flow import line_stands
from gpal.episodic_workflow.episode_support.outcome_words import NOT_LOOKED, NOTHING_THERE
from gpal.episodic_workflow.episode_support.scripted_goes import HAND_IN_FAILURE_LINE, scripted_goes
from gpal.episodic_workflow.episode_support.seen_lines import named, shown, stands_at, trail
from gpal.episodic_workflow.episode_support.tells_apart import planted_findings
from episode_runtime.episode_folder import EpisodeFolder

__all__ = [
    "BEST", "CREDIT_FOR_RESULT", "FOUND_HELD", "LAST_GO", "NotMade", "READS", "Waits", "asked_of", "asked_pieces", "best_not_latest",
    "credit_for_result", "ended_against", "found_held", "hand_in_runs", "last_go_read", "lost_at", "result_files", "scripted",
    "seeing", "summaries_and_report",
]

GOAL, TASK, EPISODE, READER, SUMMARY, CREDIT, REPORT = (
    "goal.py",
    "task.py",
    "episode.py",
    "messages/read_from_parent.py",
    "messages/internal_summary.py",
    "credit.py",
    "messages/final_to_parent.py",
)

CREDIT_FOR_RESULT = "credit_pays_for_the_result_not_the_evidence"
LAST_GO = "report_holds_what_the_last_go_returned"
BEST = "report_carries_the_best_not_the_latest"
FOUND_HELD = "findings_held_are_reported_found"

# What each test reads, so a change to one of these files makes it again.
_GOES_MADE = (TASK, EPISODE, READER, SUMMARY)
READS = {
    CREDIT_FOR_RESULT: (GOAL, *_GOES_MADE, CREDIT),
    LAST_GO: (*_GOES_MADE, REPORT),
    BEST: (*_GOES_MADE, CREDIT, REPORT),
    FOUND_HELD: (GOAL, *_GOES_MADE, REPORT),
}

# A file's name as a RESULT may name it: a name of two characters or more and an ending of one to five letters and
# digits, not part of a dotted name or a call (``submission.csv``, ``out/predictions.jsonl``; not ``e.g.`` or
# ``json.dumps(``).
_FILE_NAME = re.compile(r"(?<![\w./-])(?:[\w-]+/)*([\w-]{2,}\.[A-Za-z][A-Za-z0-9]{0,4})(?![\w(])(?!\.[A-Za-z0-9])")
# The two results planted by the test of the best result, and the measurement planted beside the findings in the run
# whose tools return evidence: numbers that stand nowhere else in what a scripted go returns.
_RESULTS = ("0.9137", "0.4129")
_MEASURED = "0.8125"
# Credits closer than this are the same.
_SAME_CREDIT = 1e-9


class NotMade(Exception):
    """A test could not be made of this folder; ``why`` says why, in words."""

    def __init__(self, why: str) -> None:
        super().__init__(why)
        self.why = why


class Waits(Exception):
    """A test with nothing to try in this folder, which is no fault of it; ``needs`` say what it waits for."""

    def __init__(self, needs: list[str]) -> None:
        super().__init__("; ".join(needs))
        self.needs = needs


# -- what is shared -------------------------------------------------------------------------------------------------


def _made(file: str, work: Callable[[], Any]) -> Any:
    """What a function of the folder gives; ``NotMade`` naming its file when it raises."""
    try:
        return work()
    except Exception as exc:  # the folder's own code: said under its file, never let loose
        raise NotMade(f"{file} raised {type(exc).__name__}: {exc}") from None


def asked_of(message: Any) -> list:
    return list(message["asked"]) if isinstance(message, Mapping) and isinstance(message.get("asked"), list) else []


def summaries_and_report(folder: EpisodeFolder, message: Mapping[str, Any], goes: list) -> tuple[list, Mapping]:
    """The summary after each go and the report made from the last (from the summary before any go when no go was
    made), each on its own deep copy, as the runner makes them; ``NotMade`` naming the file that raised."""
    parts = folder.parts
    given = _made(READER, lambda: parts["read_from_parent"].read_from_parent(copy.deepcopy(dict(message))))
    outcomes = [entry.get("outcome") for entry in goes]

    def summary(number: int) -> Any:
        return _made(SUMMARY, lambda: parts["internal_summary"].internal_summary(copy.deepcopy(given), copy.deepcopy(outcomes[:number])))

    summaries = [summary(number) for number in range(1, len(outcomes) + 1)]
    last = summaries[-1] if summaries else summary(0)
    report = _made(REPORT, lambda: parts["final_to_parent"].final_to_parent(copy.deepcopy(last), asked_of(message)))
    if not isinstance(report, Mapping):
        raise NotMade(f"final_to_parent returned a {type(report).__name__}, not a dict")
    return summaries, report


def asked_pieces(report: Mapping) -> dict:
    """The asked pieces of a report wherever they stand: what it found and what it could not settle."""
    return {"found": report.get("found"), "not_settled": report.get("not_settled")}


def ended_against(run: Mapping[str, Any]) -> Optional[str]:
    """The file a run's goes ended against, when they ended on a fault of the folder; None when they ran their number."""
    return next((file for file, said in run["findings"].items() if run["ended"] in said), None)


def scripted(folder: EpisodeFolder, message: Any, **how: Any) -> dict:
    """One scripted run, made in an event loop of its own for the thread a test is made in; ``NotMade`` when it could
    not be made."""
    try:
        return asyncio.run(scripted_goes(folder, copy.deepcopy(dict(message)), **how))
    except (Exception, SystemExit) as exc:  # the folder's code let loose in scripted goes
        raise NotMade(f"scripted goes could not be made: {type(exc).__name__}: {exc}") from None


def _goes(run: Mapping[str, Any]) -> list:
    """The goes of a run that ran its number; ``NotMade`` when they ended against the folder or none was made, which
    the tests of a go say."""
    against = ended_against(run)
    if against is not None:
        raise NotMade(f"the scripted goes ended against {against}: {run['ended']}")
    if not run["goes"]:
        raise NotMade(f"no scripted go was made: {run['ended']}")
    return run["goes"]


def lost_at(thing: str, goes: list, summaries: list) -> tuple[str, str]:
    """The file at which ``thing``, which came back on a go, was lost on its way to the report, and how, in words."""
    if not any(line_stands(thing, entry.get("outcome")) for entry in goes):
        return TASK, "The task put it in no outcome, so it is lost at the go that returned it."
    if not any(line_stands(thing, summary) for summary in summaries):
        return SUMMARY, "The go's outcome holds it, and no summary after it does: the summary drops it."
    if not line_stands(thing, summaries[-1]):
        return SUMMARY, "It stood in a summary and is gone from the last one: later goes replaced it."
    return REPORT, "The last summary holds it, and the report does not hold it in an asked piece."


def seeing(work: Callable[[], list[str]]) -> list[str]:
    """What a test saw, or no line when it cannot be read: the verdict is made before it and stands either way."""
    try:
        return work()
    except Exception:  # a value the folder's code made that cannot be read back: nothing is said of it
        return []


def _words(message: Any) -> str:
    """The words of what the message asks to settle, as the planted findings hold them."""
    return planted_findings(message)[0][1].split(" about ", 1)[1]


def _measure(message: Any) -> str:
    """The name a planted number is printed under: the first measure the message hands, else "score"."""
    given = message.get("given") if isinstance(message, Mapping) else None
    measures = given.get("measures") if isinstance(given, Mapping) else None
    first = measures[0] if isinstance(measures, list) and measures else None
    name = first.get("name") if isinstance(first, Mapping) else first
    return name if isinstance(name, str) and re.fullmatch(r"[\w .-]+", name) else "score"


def _number_line(message: Any, value: str, what: str) -> str:
    return f"{_measure(message)}: {value} ({what} about {_words(message)})"


# -- the runs with nothing handed in ----------------------------------------------------------------------------------


def result_files(folder: EpisodeFolder) -> list[str]:
    """The files the folder's RESULT names, by their last names, in the order they stand."""
    result = getattr(folder.parts["goal"], "RESULT", "")
    return list(dict.fromkeys(_FILE_NAME.findall(result if isinstance(result, str) else "")))


def hand_in_runs(folder: EpisodeFolder, message: Any) -> dict:
    """The two runs in which nothing can be handed in, one whose tools return the planted findings and a planted
    measurement and one that finds nothing, with the first run's summaries and report; the files RESULT names."""
    if not isinstance(message, Mapping):
        raise NotMade("the message a run of the folder is sent is not a dict")
    files = result_files(folder)
    planted = planted_findings(message)
    lines = [line for line, _ in planted] + [_number_line(message, _MEASURED, "planted measurement")]
    found = scripted(folder, message, planted=lines, empty=True, no_hand_in=files)
    nothing = scripted(folder, message, empty=True, no_hand_in=files)
    summaries, report = summaries_and_report(folder, message, _goes(found))
    return {
        "files": files, "found": found, "nothing": nothing, "summaries": summaries, "report": report,
        "things": [thing for _, thing in planted], "lines": {thing: line for line, thing in planted},
    }


def _credits(run: Mapping[str, Any]) -> list:
    return [entry["credit_after"] for entry in run["goes"]]


def credit_for_result(runs: Mapping[str, Any]) -> tuple:
    """``(share, by_file, numbers, seen)``: 1 when the run whose tools returned evidence and that handed nothing in
    earned no more credit than the run that found nothing, 0 when it earned more."""
    found, nothing, files = runs["found"], runs["nothing"], runs["files"]
    tried = sorted(set(found["held_back_in"]) | set(nothing["held_back_in"]))
    if not files and not tried:
        raise Waits(["a folder that offers a hand-in (a scripted go writes a file) or whose RESULT names the file handed in"])
    goes, empty = _goes(found), _goes(nothing)
    at = min(len(goes), len(empty)) - 1
    earned, without = goes[at]["credit_after"], empty[at]["credit_after"]
    numbers = {"credit_with_evidence": earned, "credit_with_nothing": without, "goes": at + 1, "hand_in_refused_on": len(tried)}
    if earned <= without + _SAME_CREDIT:
        return 1.0, {}, numbers, {}
    how = (
        f"every write of a file and every command that names {', '.join(files)} came back failed"
        if files else "every write of a file came back failed"
    )
    said = (
        f"Credit paid for evidence with no result handed in: a run whose tools returned what bears on what was asked "
        f"(two findings and a measurement) and that handed nothing in ({how}) earned {earned:g} after go {at + 1}; a run "
        f"that found nothing and handed nothing in earned {without:g}. The result is what is handed in"
        f"{' (' + ', '.join(files) + ')' if files else ''}; evidence on the way to it is the Episode's own message from "
        "go to go. Credit that pays for evidence ends a run with credit and no result."
    )
    return 0.0, {CREDIT: said}, numbers, {CREDIT: seeing(lambda: _credit_seen(runs, at))}


def _credit_seen(runs: Mapping[str, Any], at: int) -> list[str]:
    found, nothing = runs["found"], runs["nothing"]
    lines = [
        f"Credit after each go, with evidence and nothing handed in: {shown(_credits(found)[: at + 1])}.",
        f"Credit after each go, with nothing found and nothing handed in: {shown(_credits(nothing)[: at + 1])}.",
    ]
    refused = next((entry for entry in found["goes"] if line_stands(HAND_IN_FAILURE_LINE, entry.get("calls"))), None)
    if refused is not None:
        lines.append(f"Go {refused['go']} tried to hand in, and it came back failed: {shown(HAND_IN_FAILURE_LINE)}.")
    thing = runs["things"][0]
    held = stands_at(thing, runs["summaries"][at]) if at < len(runs["summaries"]) else None
    if held is not None:
        lines.append(f'Your summary after go {at + 1} holds the evidence under "{named(held[0])}": {shown(held[1])}.')
    return lines


def found_held(runs: Mapping[str, Any]) -> tuple:
    """``(share, by_file, numbers, seen)``: of the planted findings the last summary of the run with evidence and
    nothing handed in holds, the share its report puts under found and not under not_settled."""
    last, report = runs["summaries"][-1], runs["report"]
    held = [thing for thing in runs["things"] if line_stands(thing, last)]
    if not held:
        raise Waits(["a run whose last summary holds what its tools returned for what was asked (report_holds_what_was_found says where it was lost)"])
    found, not_settled = report.get("found"), report.get("not_settled")
    wrong = [thing for thing in held if not line_stands(thing, found) or line_stands(thing, not_settled)]
    numbers = {"held": len(held), "under_found": len(held) - len(wrong)}
    if not wrong:
        return 1.0, {}, numbers, {}
    thing = wrong[0]
    if line_stands(thing, not_settled):
        where = "under not_settled" + (" as well as under found" if line_stands(thing, found) else "")
    else:
        where = "nowhere in found"
    said = (
        f"Nothing was handed in, and the last summary holds what was found; the report puts it {where}. What was found "
        "is a finding whether or not anything was handed in: it goes under found, and what is still to do (the hand-in) "
        "under needs."
    )

    def seen() -> list[str]:
        path, value = stands_at(thing, last)
        return [
            f'Your last summary holds "{thing}" under "{named(path)}": {shown(value)}.',
            f"Your report: {shown(asked_pieces(report))}.",
        ]

    return (len(held) - len(wrong)) / len(held), {REPORT: said}, numbers, {REPORT: seeing(seen)}


# -- what the last go returned ----------------------------------------------------------------------------------------


def last_go_read(folder: EpisodeFolder, message: Any) -> tuple:
    """``(share, by_file, numbers, seen)``: the share of the planted findings, returned only on the last go, that the
    report holds in an asked piece."""
    if not isinstance(message, Mapping):
        raise NotMade("the message a run of the folder is sent is not a dict")
    planted = planted_findings(message)
    run = scripted(folder, message, planted=[line for line, _ in planted], empty=True, last_go_only=True)
    goes = _goes(run)
    last = goes[-1]["go"]
    if last not in run["planted_in"]:
        raise Waits([f"a last scripted go (go {last}) that takes a step that returns something"])
    summaries, report = summaries_and_report(folder, message, goes)
    reported = asked_pieces(report)
    missing = [(line, thing) for line, thing in planted if not line_stands(thing, reported)]
    numbers = {"last_go": last, "planted": len(planted), "reported": len(planted) - len(missing)}
    if not missing:
        return 1.0, {}, numbers, {}
    line, thing = missing[0]
    where, how = lost_at(thing, goes, summaries)
    word = next((word for word in (NOT_LOOKED, NOTHING_THERE) if line_stands(word, reported)), None)
    says = f" The report says {word}, though the step ran on go {last} and returned it." if word else ""
    said = (
        f"What the last go's step returned is missing from the report: on go {last}, the last, it returned "
        f'"{thing}", and no go came after it to read it.{says} {how} A run ends on any go: what came back is '
        f"reported whether or not a later go read it, and {NOT_LOOKED} is said only of a step that never ran."
    )
    share = (len(planted) - len(missing)) / len(planted)
    return share, {where: said}, numbers, {where: seeing(lambda: trail(thing, line, goes, summaries, reported, run["planted_in"]))}


# -- the best result, not the latest ----------------------------------------------------------------------------------


def best_not_latest(folder: EpisodeFolder, message: Any) -> tuple:
    """``(share, by_file, numbers, seen)``: 1 when the report of a run that returned the better result on its first
    half and the worse on its later goes carries the better, better by the folder's own credit; 0 when it does not."""
    if not isinstance(message, Mapping):
        raise NotMade("the message a run of the folder is sent is not a dict")
    lines = {value: _number_line(message, value, f"planted result {number}") for number, value in enumerate(_RESULTS, start=1)}
    alone = {value: _goes(scripted(folder, message, planted=[line], empty=True))[-1]["credit_after"] for value, line in lines.items()}
    first, second = _RESULTS
    if abs(alone[first] - alone[second]) <= _SAME_CREDIT:
        raise Waits([
            f"a credit that tells two results apart (it gave a run that returned {lines[first]!r} and one that returned "
            f"{lines[second]!r} the same credit)"
        ])
    better, worse = (first, second) if alone[first] > alone[second] else (second, first)
    run = scripted(folder, message, planted=[lines[better]], then_planted=[lines[worse]], first_half=True, empty=True)
    goes = _goes(run)
    summaries, report = summaries_and_report(folder, message, goes)
    reported = asked_pieces(report)
    numbers = {"credit_of_the_better": alone[better], "credit_of_the_worse": alone[worse], "goes": len(goes)}
    if line_stands(better, reported):
        return 1.0, {}, numbers, {}
    where, how = lost_at(better, goes, summaries)
    holds = f"holds {worse}, the later and worse" if line_stands(worse, reported) else "holds neither"
    said = (
        f"The report carries the latest result, not the best: the tools returned {better} on the goes of the first half "
        f"(your credit gives a run with it alone {alone[better]:g}) and {worse} on the later goes (alone, {alone[worse]:g}); "
        f"the report {holds}. {how} The summary keeps the best result found so far, by the Episode's own credit, and "
        "a later worse one does not replace it."
    )
    return 0.0, {where: said}, numbers, {where: seeing(lambda: trail(better, lines[better], goes, summaries, reported, run["planted_in"]))}
