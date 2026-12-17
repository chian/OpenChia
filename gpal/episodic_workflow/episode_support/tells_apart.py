"""Whether the report an Episode folder makes tells apart the situations its parent must choose between.

A report is written for one reader, the parent, and for one use: its next
choice. So it is right when two situations that call for different choices
give different reports, and two that call for the same choice give the same
one. Records of built Episodes show both sides failing: one located nine
papers and reported "9 paper(s) located", which its parent read as nothing
found; another handed up the last 1,500 characters of whatever a command
printed. What came of a whole run is what goes up: the thing found, itself; or
that nothing is there; or that it could not be looked at; or that it was not
looked at. How many goes that took, and what each go tried, is the Episode's
own message from go to go and stays in its summary.

Each pair here makes two scripted runs of the folder's own task (no model, no
real tool: ``scripted_goes``) that differ in one thing, makes the report of
each as the runner makes it (``final_to_parent(last summary, asked)``), and
compares the two:

- ``report_holds_what_was_found``: a run in which two lines came back for
  what was asked (in what a command, a read of a file or a search of files
  returned, or in a child's report), on the goes of its first half, and
  nothing after. Its report holds both, themselves, in an asked piece. A
  report that differs from that of a run that found nothing only by a count
  or a status word does not: the parent cannot use it.
- ``report_tells_nothing_there_from_could_not_look``: a run whose steps came
  back with nothing for what was asked, and one whose steps came back failed.
  The reports differ.
- ``report_tells_looked_from_not_looked``: a run that looked and found
  nothing, and no go at all. The reports differ.
- ``report_is_the_same_whatever_surrounds_a_finding``: the same two lines in
  the opposite order with filler lines around them, in what a tool returns.
  The asked pieces of the two reports are the same. Lines stand around a
  finding only in what a tool returns: a child's report is already what the
  child chose to send, and a parent that takes it as it came is right, so
  this pair is not made of an Episode the lines reached only in its
  children's reports.
- ``report_does_not_grow_with_goes``: a run that found nothing, and one of
  twice as many goes that found nothing. The asked pieces are the same.

The asked pieces are compared wherever they stand, under "found" or under
"not_settled", and with no regard to the order of a list or of the lines of a
text. A built Episode may pull what bears on what was asked out of what a tool
returned by its own code or by its model through a form; the stand-in for the
model in scripted goes is a reader that repeats what its ask showed, so either
way is followed. No pair asks for a list of what each go tried in the report.

A pair that is not met says, in one sentence, which file lost the difference:
the task (it never reached an outcome), the summary (it was dropped there, or
replaced by a later go) or the report; and, in a few lines beside it
(``seen_lines``), what the pair saw: the line planted and the go and tool that
returned it, the piece it stood under after that go and the same place in the
last summary, or the piece at which the two summaries or reports compared
differ, and the report, each value shown whole. A pair with nothing to try in the folder
(no go ran a command, read or searched a file or commissioned a child, so
nothing could come back) is not made and says why. The two pairs that ask for
the same report are made only once the pair before them is met
(``_MADE_ONCE``): a report that holds nothing is the same whatever happens,
and that earns nothing. Nothing here raises whatever the folder does, and
nothing returned holds a go or a call; the only lines a tool returned that it
holds are the scripted ones the pair planted, in what it saw.
"""

from __future__ import annotations

import asyncio
import concurrent.futures
import copy
import json
import re
import threading
from dataclasses import dataclass, field
from typing import Any, Callable, Mapping, Optional

from gpal.episodic_workflow.episode_support.information_flow import _ask_texts, line_stands
from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK, NOT_LOOKED, NOTHING_THERE, OUTCOME_WORDS
from gpal.episodic_workflow.episode_support.scripted_goes import FAILURE_LINE, FEWEST_GOES, FILLER_LINES, MOST_GOES, scripted_goes
from gpal.episodic_workflow.episode_support.seen_lines import difference, named, returned_by, shown, shown_at, stands_at, trail
from episode_runtime.episode_folder import EpisodeFolder

__all__ = ["PAIRS", "SECONDS_FOR_THE_REPORTS", "planted_findings", "tells_apart"]

TASK, READER, SUMMARY, REPORT = "task.py", "messages/read_from_parent.py", "messages/internal_summary.py", "messages/final_to_parent.py"

FOUND_PAIR = "report_holds_what_was_found"
FAILED_PAIR = "report_tells_nothing_there_from_could_not_look"
NOT_LOOKED_PAIR = "report_tells_looked_from_not_looked"
SURROUNDED_PAIR = "report_is_the_same_whatever_surrounds_a_finding"
GOES_PAIR = "report_does_not_grow_with_goes"

PAIRS = {
    FOUND_PAIR: "Whether the report of a run in which something came back for what was asked (from a command, a "
    "file tool or a child) holds the thing found, itself, in an asked piece.",
    FAILED_PAIR: "Whether a run whose steps came back failed and a run that looked and found nothing make different reports.",
    NOT_LOOKED_PAIR: "Whether a run that looked and found nothing and a run that made no go make different reports.",
    SURROUNDED_PAIR: "Whether the asked pieces of the report are the same when a tool returns the same things found "
    "in another order with more lines around them.",
    GOES_PAIR: "Whether the asked pieces of the report of a run that found nothing are the same after twice as many goes.",
}

# How long the folder's summaries and reports of every pair are given, together, before the pairs count as not made.
SECONDS_FOR_THE_REPORTS = 30.0
# The time every scripted run of a pair starts its clock from, so two runs read the same clock.
_CLOCK = 1_700_000_000.0
_WORD = re.compile(r"[A-Za-z0-9]+")
# How many words of what the message asks to settle a planted line holds.
_WORDS_PLANTED = 8


class _NotMade(Exception):
    """A pair, or a reading it needs, could not be made; ``why`` says why, in words."""

    def __init__(self, why: str) -> None:
        super().__init__(why)
        self.why = why


def planted_findings(message: Any) -> list[tuple[str, str]]:
    """The two lines planted in what comes back, each with the part of it that is the thing found: the line
    names itself as planted, and the thing found holds the first words of what the message asks to settle, so a task
    that keeps what bears on its question keeps it. Letters, digits and spaces only, so it stands unchanged wherever
    a text is written."""
    settle = message.get("settle") if isinstance(message, Mapping) else None
    words = " ".join(_WORD.findall(str(settle or ""))[:_WORDS_PLANTED]) or "what was asked"
    things = [f"{which} thing found about {words}" for which in ("first", "second")]
    return [(f"planted finding {number}: {thing}", thing) for number, thing in enumerate(things, start=1)]


# -- what is read of each run ---------------------------------------------------------------------------------------


@dataclass
class _Read:
    """One scripted run as the pairs read it: what ``scripted_goes`` returned (or why it could not be made), the
    summary after each go, and the report made from the last one; each ``_NotMade`` where the folder's code failed."""

    run: Any
    summaries: list = field(default_factory=list)
    report: Any = None


def _goes(read: _Read) -> list:
    if isinstance(read.run, _NotMade):
        raise read.run
    if not read.run["goes"]:
        raise _NotMade(f"no scripted go was made: {read.run['ended']}")
    return read.run["goes"]


def _report(read: _Read) -> Mapping:
    if isinstance(read.report, _NotMade):
        raise read.report
    if not isinstance(read.report, Mapping):
        raise _NotMade(f"final_to_parent returned a {type(read.report).__name__}, not a dict")
    return read.report


def _last(read: _Read) -> Any:
    """The summary the report was made from; ``_NotMade`` when it could not be made."""
    last = read.summaries[-1] if read.summaries else _NotMade("no summary was made")
    if isinstance(last, _NotMade):
        raise last
    return last


def _asked_pieces(report: Mapping) -> dict:
    """The asked pieces of a report wherever they stand: what it found and what it could not settle."""
    return {"found": report.get("found"), "not_settled": report.get("not_settled")}


def _canonical(value: Any) -> Any:
    """``value`` with no regard to the order of a list or of the lines of a text."""
    if isinstance(value, Mapping):
        return {str(key): _canonical(inner) for key, inner in value.items()}
    if isinstance(value, (list, tuple)):
        return sorted((_canonical(inner) for inner in value), key=_written)
    if isinstance(value, str):
        return "\n".join(sorted(line.strip() for line in value.splitlines() if line.strip()))
    return value


def _written(value: Any) -> str:
    return json.dumps(value, sort_keys=True, ensure_ascii=False, default=repr)


def _same(one: Any, other: Any) -> bool:
    return _written(_canonical(one)) == _written(_canonical(other))


def _ended_against_the_folder(run: Mapping) -> Optional[str]:
    """The file a run's goes ended against, when they ended on a fault of the folder; None when they ran their number."""
    return next((file for file, said in run["findings"].items() if run["ended"] in said), None)


# -- where a thing found was lost -----------------------------------------------------------------------------------


def _says_an_outcome(value: Any) -> bool:
    """Whether an answer of the model holds one of the outcome words as a value."""
    if isinstance(value, Mapping):
        return any(_says_an_outcome(inner) for inner in value.values())
    if isinstance(value, (list, tuple)):
        return any(_says_an_outcome(inner) for inner in value)
    return isinstance(value, str) and value in OUTCOME_WORDS


def _where_lost(thing: str, read: _Read) -> tuple[str, str]:
    """The file at which ``thing``, which came back on a go, was lost on its way to the report, and how, in words."""
    goes = _goes(read)
    if not any(line_stands(thing, entry.get("outcome")) for entry in goes):
        shown = any(line_stands(thing, texts) for texts in map(_ask_texts, goes) if texts is not None)
        if not shown:
            return TASK, (
                "What came back for what was asked was never put in an outcome and never shown to the model "
                "on a later ask, so the run that found it has nowhere to hold it."
            )
        answers = [ask.get("answer") for each in read.run["scripted"] for ask in each["asks"]]
        if not any(_says_an_outcome(answer) for answer in answers):
            return TASK, (
                "The model was shown what came back for what was asked, but no answer form of the task has a "
                f"piece that says how what was tried came out and what it holds (one of {', '.join(OUTCOME_WORDS)}, "
                "with what it holds), and the task's code did not put it in the outcome either, so the thing found is "
                "lost at that go."
            )
        return TASK, (
            "The model's answer said what the lines that came back hold, and the task left that out of the go's outcome, so "
            "the thing found is lost at that go."
        )
    held = [summary for summary in read.summaries if not isinstance(summary, _NotMade)]
    if not any(line_stands(thing, summary) for summary in held):
        return SUMMARY, (
            "What a go found stands in that go's outcome and in no summary after it: the summary drops the thing "
            "found, so the report cannot hold it."
        )
    if not line_stands(thing, _last(read)):
        return SUMMARY, (
            "What an early go found stood in the summary then and is gone from the last one: goes that found nothing "
            "afterwards replaced it. The summary holds what the run found as it stands, not what the last go returned."
        )
    return REPORT, "The last summary holds what the run found, and the report does not hold it in an asked piece."


# -- what a pair saw ------------------------------------------------------------------------------------------------


def _pieces_or_none(read: _Read) -> Optional[dict]:
    """The asked pieces of a run's report, or None when no report was made."""
    return _asked_pieces(read.report) if isinstance(read.report, Mapping) else None


def _report_line(read: _Read, what: str = "Your report") -> list[str]:
    report = _pieces_or_none(read)
    return [] if report is None else [f"{what}: {shown(report)}."]


def _lost_seen(thing: str, line: str, read: _Read) -> list[str]:
    """What the pair saw of a thing found on its way to the report: ``seen_lines.trail``, with, when no outcome held
    it, the go whose ask showed it to the model and what the model answered there."""
    goes = _goes(read)
    seen = trail(thing, line, goes, read.summaries, None, read.run["planted_in"])
    if not any(line_stands(thing, entry.get("outcome")) for entry in goes):
        shown_on = next((entry for entry in goes if (texts := _ask_texts(entry)) is not None and line_stands(thing, texts)), None)
        if shown_on is not None:
            go = shown_on.get("go")
            answers = [ask.get("answer") for each in read.run["scripted"] if each["go"] == go for ask in each["asks"]]
            seen.append(f"Go {go} showed it to the model, which answered {shown(answers[0] if len(answers) == 1 else answers)}.")
            if go != read.run["planted_in"][0]:
                seen.append(f"The outcome of go {go}: {shown(shown_on.get('outcome'))}.")
    return seen + _report_line(read)


def _failed_by(read: _Read) -> list[str]:
    """The first go of a failing run on which a step came back failed, and the tool."""
    goes = {entry.get("go"): entry for entry in read.run["goes"]}
    first = read.run["failed_in"][0] if read.run["failed_in"] else None
    if first not in goes:
        return []
    return [f"Scripted go {first}: {returned_by(FAILURE_LINE, goes[first])} came back failed: {shown(FAILURE_LINE)}."]


def _summaries_differ(one: Any, other: Any, first: str, second: str) -> list[str]:
    """Where two summaries differ, said as a line; none when they could not be read or are the same."""
    path = difference(one, other, _same)
    if path is None or isinstance(one, _NotMade) or isinstance(other, _NotMade):
        return []
    return [f'Your summaries differ at "{named(path)}": {shown_at(one, path)} {first}, {shown_at(other, path)} {second}.']


def _same_outcome(failed: _Read) -> list[str]:
    """The outcome of the first go whose step came back failed, which is the one of the run that found nothing too."""
    first = failed.run["failed_in"][0]
    outcome = next(entry.get("outcome") for entry in failed.run["goes"] if entry.get("go") == first)
    return [f"The outcome of go {first} was the same both times: {shown(outcome)}."]


def _reports_differ(one: Any, other: Any, first: str, second: str) -> list[str]:
    """Where the asked pieces of two reports differ, said in two lines."""
    path = difference(one, other, _same)
    if path is None:
        return []
    return [f'Your report {first}, at "{named(path)}": {shown_at(one, path)}.', f"Your report {second}: {shown_at(other, path)}."]


def _filler_at(value: Any, what: str) -> list[str]:
    """Where the first filler line that stands in ``value`` stands."""
    for filler in FILLER_LINES:
        found = stands_at(filler, value)
        if found is not None:
            return [f'{what} holds the filler line {shown(filler)} under "{named(found[0])}".']
    return []


def _seeing(work: Callable[[], list[str]]) -> list[str]:
    """What a pair saw, or no line when it cannot be read: the pair's verdict is made before it and stands either way."""
    try:
        return work()
    except Exception:  # a value the folder's code made that cannot be read back: nothing is said of it
        return []


# -- the pairs ------------------------------------------------------------------------------------------------------


@dataclass
class _Reads:
    """Every run the pairs read, with the summary and the report of no go at all, and the things planted."""

    things: list[str]
    found: _Read
    nothing: _Read
    failed: _Read
    in_bulk: _Read
    many: _Read
    no_go_summary: Any = None
    no_go_report: Any = None
    # Each thing found, with the whole line planted that holds it.
    lines: dict[str, str] = field(default_factory=dict)


def _planted(read: _Read) -> None:
    """Raises ``_NotMade`` when nothing came back in the run that a line could be planted in, or when what came back
    ended the goes against the folder, which the tests of a go say."""
    _goes(read)
    if _ended_against_the_folder(read.run) is not None:
        raise _NotMade(f"the scripted goes in which something was found ended against the folder: {read.run['ended']}")
    if not read.run["planted_in"]:
        raise _NotMade(
            "no go of the scripted run ran a command, read or searched a file or commissioned a child, so nothing "
            "came back that something found could stand in"
        )


def _holds_what_was_found(reads: _Reads) -> tuple:
    _planted(reads.found)
    pieces = _asked_pieces(_report(reads.found))
    missing = [thing for thing in reads.things if not line_stands(thing, pieces)]
    if not missing:
        return True, None, None, []
    where, how = _where_lost(missing[0], reads.found)
    part = "" if len(missing) == len(reads.things) else f" (of the {len(reads.things)} things found, {len(missing)} did not reach it)"
    try:
        differs = not _same(_report(reads.found), _report(reads.nothing))
    except _NotMade:
        differs = False
    if differs:
        how += (
            f"{part} The report differs from that of a run that found nothing only by a count or a status word: it "
            "reports that something was found and not the thing itself, so the parent cannot use it."
        )
    else:
        how += f"{part} The report is the same as that of a run that found nothing, so the parent cannot tell that anything was found."
    return False, where, how, _seeing(lambda: _lost_seen(missing[0], reads.lines.get(missing[0], missing[0]), reads.found))


def _tells_failed(reads: _Reads) -> tuple:
    looked, failed = _goes(reads.nothing), reads.failed
    if isinstance(failed.run, _NotMade):
        raise failed.run
    if not failed.run["failed_in"]:
        raise _NotMade("no go of the scripted run called a tool that could come back failed")
    cannot = "so the parent cannot tell could_not_look from nothing_there"
    against = _ended_against_the_folder(failed.run)
    if against is not None and len(failed.run["goes"]) < len(looked):
        return False, against, (
            f"A step that came back failed ended the goes: {failed.run['ended']} A step that failed is something to "
            f"report ({COULD_NOT_LOOK}, with what the failure said), not something to stop on."
        ), _seeing(lambda: _failed_by(failed))
    _goes(failed)
    if not _same(_report(reads.nothing), _report(failed)):
        return True, None, None, []
    both = _seeing(lambda: _report_line(failed, "Your report both times"))
    if _same([entry.get("outcome") for entry in looked], [entry.get("outcome") for entry in failed.run["goes"]]):
        return False, TASK, (
            "The task returns the same outcome when a step came back failed as when it came back with nothing for "
            f"what was asked, {cannot}."
        ), _seeing(lambda: [*_failed_by(failed), *_same_outcome(failed)]) + both
    if _same(_last(reads.nothing), _last(failed)):
        return False, SUMMARY, (
            f"The summary is the same after goes whose steps came back failed as after goes that found nothing, {cannot}."
        ), _seeing(lambda: [*_failed_by(failed), f"Your last summary was the same both times: {shown(_last(failed))}."]) + both
    return False, REPORT, (
        f"A run whose steps came back failed and a run that looked and found nothing make the same report, {cannot}: "
        "a step that failed says nothing about what is there."
    ), _seeing(lambda: [
        *_failed_by(failed),
        *_summaries_differ(_last(failed), _last(reads.nothing), "after goes whose steps came back failed", "after goes that found nothing"),
    ]) + both


def _tells_not_looked(reads: _Reads) -> tuple:
    goes = _goes(reads.nothing)
    if isinstance(reads.no_go_report, _NotMade):
        raise reads.no_go_report
    if not _same(_report(reads.nothing), reads.no_go_report):
        return True, None, None, []
    cannot = f"so the parent cannot tell {NOTHING_THERE} from {NOT_LOOKED}"
    both = _seeing(lambda: _report_line(reads.nothing, "Your report both times"))
    if not isinstance(reads.no_go_summary, _NotMade) and _same(_last(reads.nothing), reads.no_go_summary):
        return False, SUMMARY, (
            f"The summary after {len(goes)} goes that found nothing is the same as before any go, {cannot}."
        ), _seeing(lambda: [f"Your summary before any go and after {len(goes)} goes that found nothing: {shown(reads.no_go_summary)}."]) + both
    return False, REPORT, (
        f"A run that looked and found nothing and a run that made no go make the same report, {cannot}: nothing can "
        "be said to be absent where nobody looked."
    ), _seeing(lambda: _summaries_differ(_last(reads.nothing), reads.no_go_summary, f"after {len(goes)} goes that found nothing", "before any go")) + both


def _same_whatever_surrounds(reads: _Reads) -> tuple:
    _planted(reads.found)
    _planted(reads.in_bulk)
    if not reads.in_bulk.run["planted_by_tools"]:
        raise _NotMade(
            "the things found reached this Episode only in its children's reports, and a report is already what the "
            "child chose to send: lines stand around a finding only in what a tool returns, and no go of the "
            "scripted run called a tool that returned any"
        )
    plain, bulk = _asked_pieces(_report(reads.found)), _asked_pieces(_report(reads.in_bulk))
    if _same(plain, bulk):
        return True, None, None, []
    rule = "A report holds the thing found and nothing of what was around it."
    if any(line_stands(line, bulk) for line in FILLER_LINES):
        if any(line_stands(line, _last(reads.in_bulk)) for line in FILLER_LINES):
            return False, SUMMARY, (
                "The summary keeps what a tool returned with the lines around the thing found, and the report hands "
                f"them on: with more lines around the same things found, the asked pieces change. {rule}"
            ), _seeing(lambda: [*_filler_at(_last(reads.in_bulk), "Your last summary"), *_filler_at(bulk, "Your report")])
        return False, REPORT, (
            f"The report holds lines that stood around the thing found in what a tool returned. {rule}"
        ), _seeing(lambda: _filler_at(bulk, "Your report with the lines around"))
    lost = [thing for thing in reads.things if line_stands(thing, plain) and not line_stands(thing, bulk)]
    if lost:
        where, how = _where_lost(lost[0], reads.in_bulk)
        return False, where, (
            f"With more lines around it, a thing the run without them reported is missing from the report. {how} What "
            "is kept is cut by length or by place, not by what bears on what was asked."
        ), _seeing(lambda: _lost_seen(lost[0], reads.lines.get(lost[0], lost[0]), reads.in_bulk))
    return False, REPORT, (
        "Two runs that found the same things, in another order and with more lines around them, make reports whose "
        f"asked pieces differ. {rule}"
    ), _seeing(lambda: _reports_differ(plain, bulk, "without the lines around", "with them"))


def _does_not_grow(reads: _Reads) -> tuple:
    few, many = _goes(reads.nothing), _goes(reads.many)
    if len(many) <= len(few):
        raise _NotMade(f"the scripted goes ended at go {len(many)} both times: {reads.many.run['ended']}")
    short, long = _asked_pieces(_report(reads.nothing)), _asked_pieces(_report(reads.many))
    if _same(short, long):
        return True, None, None, []
    sizes = len(_written(short)), len(_written(long))
    grows = "grows" if sizes[1] > sizes[0] else "changes"
    return False, REPORT, (
        f"The report of a run that found nothing {grows} with its goes ({sizes[0]:,} characters in its asked pieces "
        f"after {len(few)} goes, {sizes[1]:,} after {len(many)}); the parent needs one word, {NOTHING_THERE}, however "
        "many goes it took. What each go tried is the Episode's own message from go to go and stays in its summary."
    ), _seeing(lambda: _reports_differ(short, long, f"after {len(few)} goes", f"after {len(many)}"))


_MAKERS: dict[str, Callable[[_Reads], tuple]] = {
    FOUND_PAIR: _holds_what_was_found,
    FAILED_PAIR: _tells_failed,
    NOT_LOOKED_PAIR: _tells_not_looked,
    SURROUNDED_PAIR: _same_whatever_surrounds,
    GOES_PAIR: _does_not_grow,
}


# A pair that asks for the same report is made once the pair that asks the report to hold something is met.
_MADE_ONCE = {SURROUNDED_PAIR: FOUND_PAIR, GOES_PAIR: NOT_LOOKED_PAIR}


# -- the runs and their reports -------------------------------------------------------------------------------------


def _said(exc: BaseException) -> str:
    return exc.why if isinstance(exc, _NotMade) else f"{type(exc).__name__}: {exc}"


def _reports(folder: EpisodeFolder, message: Any, reads: _Reads) -> None:
    """The summary after each go of every run and the report made from the last, as the runner makes them, each on
    its own deep copy; a function of the folder that raises leaves ``_NotMade`` naming its file where its result
    would stand."""
    parts = folder.parts
    asked = list(message["asked"]) if isinstance(message, Mapping) and isinstance(message.get("asked"), list) else []

    def made(file: str, work: Callable[[], Any]) -> Any:
        try:
            return work()
        except BaseException as exc:  # the folder's own code: said under its file, never let loose
            return _NotMade(f"{file} raised {type(exc).__name__}: {exc}")

    given = made(READER, lambda: parts["read_from_parent"].read_from_parent(copy.deepcopy(message)))

    def summary(outcomes: list) -> Any:
        if isinstance(given, _NotMade):
            return given
        return made(SUMMARY, lambda: parts["internal_summary"].internal_summary(copy.deepcopy(given), copy.deepcopy(outcomes)))

    def report(last: Any) -> Any:
        if isinstance(last, _NotMade):
            return last
        return made(REPORT, lambda: parts["final_to_parent"].final_to_parent(copy.deepcopy(last), list(asked)))

    reads.no_go_summary = summary([])
    reads.no_go_report = report(reads.no_go_summary)
    for read in (reads.found, reads.nothing, reads.failed, reads.in_bulk, reads.many):
        if isinstance(read.run, _NotMade) or not read.run["goes"]:
            continue
        outcomes = [entry.get("outcome") for entry in read.run["goes"]]
        read.summaries = [summary(outcomes[:number]) for number in range(1, len(outcomes) + 1)]
        read.report = report(read.summaries[-1])


async def _in_time(work: Callable[[], Any], seconds: float) -> None:
    """``work()`` in a daemon thread of its own, given ``seconds``, so a loop of the folder's that never ends is left
    behind; raises ``_NotMade`` when it did not end."""
    done: concurrent.futures.Future = concurrent.futures.Future()

    def run() -> None:
        try:
            done.set_result(work())
        except BaseException as exc:  # the folder's code: handed back to be said, never let loose
            done.set_exception(exc if isinstance(exc, Exception) else RuntimeError(f"{type(exc).__name__}: {exc}"))

    threading.Thread(target=run, name="tells apart", daemon=True).start()
    try:
        await asyncio.wait_for(asyncio.wrap_future(done), seconds)
    except TimeoutError:
        raise _NotMade(f"the folder's summaries and reports did not end within {seconds:g} seconds") from None


async def tells_apart(folder: EpisodeFolder, message: Any, seconds: float = SECONDS_FOR_THE_REPORTS) -> dict[str, Any]:
    """The pairs of ``folder``, for ``message``, what a run of it is sent (``{"settle", "for", "asked", "given"}``).

    Returns ``{"pairs": {name: {"met", "where", "said", "seen", "why_not"}}, "share", "by_file", "goes"}``: for each
    pair of PAIRS, whether it is met (None when it could not be made, with ``"why_not"``), and when it is not met the
    file that lost the difference (``"where"``), one sentence saying how (``"said"``) and a few lines of what the
    pair saw (``"seen"``, empty when it is met or nothing could be read); the share met of the pairs
    made (None when none was); per file, the sentences of the pairs not met; and how many goes each scripted run
    made. ``seconds`` is how long the folder's summaries and reports are given, together.
    """
    planted = planted_findings(message)
    lines = [line for line, _ in planted]

    async def run(**how: Any) -> Any:
        try:
            return await scripted_goes(folder, message, started=_CLOCK, **how)
        except (Exception, SystemExit) as exc:  # the folder's code let loose in scripted goes
            return _NotMade(f"scripted goes could not be made: {type(exc).__name__}: {exc}")

    nothing = await run(empty=True)
    choices = [] if isinstance(nothing, _NotMade) else nothing["choices"] or []
    reads = _Reads(
        things=[thing for _, thing in planted],
        lines={thing: line for line, thing in planted},
        found=_Read(await run(planted=lines, first_half=True, empty=True)),
        nothing=_Read(nothing),
        failed=_Read(await run(failing=True)),
        in_bulk=_Read(await run(planted=lines, first_half=True, in_bulk=True, empty=True)),
        many=_Read(await run(empty=True, goes=2 * min(MOST_GOES, max(FEWEST_GOES, len(choices))))),
    )
    try:
        await _in_time(lambda: _reports(folder, message, reads), seconds)
        not_read = None
    except _NotMade as not_made:
        not_read = not_made.why
    pairs: dict[str, dict[str, Any]] = {}
    for name, make in _MAKERS.items():
        entry: dict[str, Any] = {"met": None, "where": None, "said": None, "seen": [], "why_not": not_read}
        if not_read is None:
            try:
                entry["met"], entry["where"], entry["said"], entry["seen"] = make(reads)
            except _NotMade as not_made:
                entry["why_not"] = not_made.why
        pairs[name] = entry
    for name, first in _MADE_ONCE.items():
        if pairs[name]["met"] is not None and pairs[first]["met"] is not True:
            pairs[name] = {
                "met": None, "where": None, "said": None, "seen": [],
                "why_not": f"it is made once {first} is met: a report that holds nothing is the same whatever happens",
            }
    made = [entry for entry in pairs.values() if entry["met"] is not None]
    by_file: dict[str, list[str]] = {}
    for entry in made:
        if not entry["met"]:
            by_file.setdefault(entry["where"], []).append(entry["said"])
    return {
        "pairs": pairs,
        "share": sum(1 for entry in made if entry["met"]) / len(made) if made else None,
        "by_file": by_file,
        "goes": {
            name: None if isinstance(read.run, _NotMade) else len(read.run["goes"])
            for name, read in (("found", reads.found), ("nothing", reads.nothing), ("failed", reads.failed), ("in_bulk", reads.in_bulk), ("many", reads.many))
        },
    }
