"""Which of the library's tests of an Episode folder a change to it triggers, and what they found, by file and by level.

The designing Episode writes an Episode folder one file a go and cannot run what
it writes. The library holds tests of a folder built ahead of time: a static
reading of its files, scripted goes of its own task and the readings made of
them, and the readings of a real run. Making all of them after every go would be
slow and would say again what was already said, so each test is made when
something it reads has changed (``TESTS[name]["reads"]``: a file of the folder
written or patched; for the real tests, a real run coming back) and its needs
are in place (a folder that loads, a run that made a go). A test whose needs are
not in place is not made and says what it needs; so is one that finds nothing to
try in what it was handed (a form that names no choice of step, scripted goes
that ended at a go they cannot follow), since that is no fault of the folder.
One not triggered keeps what it found last time. A test whose share is None
takes no part in its level.

A test is worth what it tells about later success, and that differs by how close
it comes to a real run: a static reading tells little, scripted goes more, what
a real run showed most. So the shares are given by level, and the designing
Episode's credit weighs the levels; this only says the share of each.

What is returned is small and JSON-storable, because the designing Episode's
tool calls are recorded whole: never the goes, the calls or a test's full
reading, only a share, a sentence per file and a few numbers per test, and, for
a test that fails, the lines of what it saw, by file (``seen_lines``): the
thing it planted or handed in, where that stood after the go that returned it,
the same place in the last summary and the piece of the report where it should
have been, each value shown whole. A sentence says what is wrong; those lines say
what the test did, so there is nothing to go looking for. They are made from
the readings the verdict is made of, after it, and change no share. Nothing
here raises, whatever the folder does: the folder's own code runs in a thread of
its own and is given ``SECONDS_A_TEST``, and a test that fails to run or does not
end in its time is an entry not made, with why.
"""

from __future__ import annotations

import asyncio
import concurrent.futures
import copy
import json
import posixpath
import threading
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Optional

from gpal.episodic_workflow.episode_support.answers_shown import answers_shown_written_out
from gpal.episodic_workflow.episode_support.episode_folder_static import static_reading
from gpal.episodic_workflow.episode_support.episode_graders import CRITERIA
from gpal.episodic_workflow.episode_support.failures_reported import NAME as REPORTS_FAILURES
from gpal.episodic_workflow.episode_support.failures_reported import READS as REPORTS_FAILURES_READS
from gpal.episodic_workflow.episode_support.failures_reported import failures_reported_made
from gpal.episodic_workflow.episode_support.failures_said import OUTPUT_READ, REFUSAL_SAID, RETURNS_ON_REFUSAL
from gpal.episodic_workflow.episode_support.failures_said import READS as FAILURES_SAID_READS
from gpal.episodic_workflow.episode_support.failures_said import output_read, refusal_said, refusing_runs, returns_on_refusal
from gpal.episodic_workflow.episode_support.functions_repeat import functions_repeat
from gpal.episodic_workflow.episode_support.information_flow import information_flow
from gpal.episodic_workflow.episode_support.results_kept import BEST, CREDIT_FOR_RESULT, FOUND_HELD, LAST_GO, NotMade, Waits
from gpal.episodic_workflow.episode_support.results_kept import READS as RESULTS_KEPT_READS
from gpal.episodic_workflow.episode_support.results_kept import best_not_latest, credit_for_result, found_held, hand_in_runs, last_go_read
from gpal.episodic_workflow.episode_support.pieces_read import _credit_sentence, _steps, pieces_read_of_folder
from gpal.episodic_workflow.episode_support.scripted_goes import MOST_GOES, scripted_goes
from gpal.episodic_workflow.episode_support.seen_lines import measured, shown
from gpal.episodic_workflow.episode_support.stop_rule_reading import read_stop_rule_robustly
from gpal.episodic_workflow.episode_support.stop_rules import credit_past_most
from gpal.episodic_workflow.episode_support.takes_in import NAME as TAKES_IN
from gpal.episodic_workflow.episode_support.takes_in import READS as TAKES_IN_READS
from gpal.episodic_workflow.episode_support.takes_in import takes_in_made
from gpal.episodic_workflow.episode_support.tells_apart import (
    FAILED_PAIR,
    FOUND_PAIR,
    GOES_PAIR,
    NOT_LOOKED_PAIR,
    PAIRS,
    SURROUNDED_PAIR,
    tells_apart,
)
from gpal.episodic_workflow.episode_support.trial_run_reading import read_trial_run
from episode_runtime.episode_folder import PARTS, SETTINGS_FILE, EpisodeFolder, load, release

__all__ = ["CRITERIA", "LEVELS", "SECONDS_A_TEST", "TESTS", "tests_after_change", "tests_of_real_run"]

LEVELS = ("static", "scripted", "real")
# CRITERIA names the share that is no level: how far the folder meets what its request hands it and tells apart what
# its parent must choose between. The designing Episode's credit keeps a fixed fraction for it (episode_graders'
# SETTINGS["criteria_fraction"]).

TASK, EPISODE, READER, SUMMARY, CREDIT, ESTIMATOR, REPORT, FROM_CHILD = (
    "task.py",
    "episode.py",
    "messages/read_from_parent.py",
    "messages/internal_summary.py",
    "credit.py",
    "yield_estimator.py",
    "messages/final_to_parent.py",
    "messages/read_from_child.py",
)
# What makes the goes of scripted goes: the task, the tools it is handed, and the summary it is handed each go.
_GOES_MADE = (TASK, EPISODE, READER, SUMMARY)
# What makes the report of a scripted run.
_REPORT_MADE = (*_GOES_MADE, REPORT)
_STOP_RULE = (ESTIMATOR, SETTINGS_FILE)

LOADS = "the folder loads"
A_REAL_RUN = "a real run that made at least one go"
CHILD_RUNS = "the runs of its children"

# What each test is worth in its level's share: settings, to be tuned from records by how often a test's share went
# with a run that earned credit. Today they rest on seven recorded folders and their real runs, all of which earned
# nothing. Of the real tests, those that read the outcome of the run weigh 4; those that read full on every one of
# those failed runs, and say only where to look when the outcome is bad, weigh 1. Of the scripted tests, those that
# found a fault in some of the seven weigh 2; those that read full on all seven weigh 1.
WORTH = {
    "reads_clean": 1.0,
    "form_asks_what_check_requires": 2.0,
    # The model service does not hold a model to its form; in a real run a model shown no answer written out answered
    # with no "choice" 67 times of 74, every go refused, and the run brought back nothing. No scripted test saw it.
    "answers_are_shown_written_out": 2.0,
    "a_go_can_be_made_of_each_choice": 1.0,
    "summary_carries_what_the_task_returns": 2.0,
    "credit_reads_what_the_summary_holds": 2.0,
    "report_is_one_a_run_takes": 2.0,
    "functions_give_the_same_again": 1.0,
    "stop_rule_lets_a_gaining_run_go_on": 1.0,
    # A credit above the most the stop rule declares is refused in a real run, and the run fails there.
    "credit_stays_within_the_declared_most": 2.0,
    "goes_take_steps": 1.0,
    "goes_return_something_new": 1.0,
    "credit_rises_on_working_goes": 4.0,
    "not_ended_before_anything_was_earned": 4.0,
    "what_was_asked_came_back": 4.0,
    "summary_remembers_real_goes": 1.0,
    # It reads the outcome of the run too: for an Episode that works through children, what its children establish
    # reaching its own credit is where its credit comes from.
    "credit_passes_through_children": 4.0,
    # These two give no share, on purpose: how much should get through has two sides, too little kept and too much
    # handed on, and which mix is good is the owner's to decide. Their worth is here so that deciding is one edit.
    "information_flow_in_scripted_goes": 1.0,
    "information_flow_in_the_real_run": 1.0,
    # The pairs (tells_apart). All seven recorded folders that could be tried reported nothing of what a command
    # returned for what was asked, which is what ended their runs with nothing brought back, so that pair weighs
    # most; five of the seven made the same report whether they had looked or not; the two that ask for the same
    # report guard the other side (a report that hands on everything, or grows with its goes); a step that failed
    # told apart from nothing there is the rarest in the records.
    FOUND_PAIR: 3.0,
    FAILED_PAIR: 1.0,
    NOT_LOOKED_PAIR: 2.0,
    SURROUNDED_PAIR: 2.0,
    GOES_PAIR: 2.0,
    # The criteria the request hands over (criteria_tests): said in the folder's text, an easy gate; followed
    # through scripted goes; met by a real run.
    "criteria_said_in_the_files": 1.0,
    "criteria_carried_in_scripted_goes": 2.0,
    "criteria_met_in_the_real_run": 4.0,
    # Whether what a parent passes under names the folder was not told of is taken and put in front of its model
    # (takes_in): roots passed such pieces and had runs refused, or the pieces never reached the model.
    TAKES_IN: 2.0,
    # Whether a way tried that could not be done reaches the report, with what its failure said (failures_reported):
    # a recorded MLE-bench folder twice failed to load a model, found every asked piece by other means, and reported
    # nothing of the failure, so its parent chose its next step without it.
    REPORTS_FAILURES: 2.0,
    # Seven ways real benchmark runs of hand-built designs lost or mispaid what they found, each seen in a run today
    # (results_kept, failures_said): credit paid for evidence with nothing handed in; what the last go returned left out
    # of the report; the latest result reported in place of the best; what was found reported as not settled; an error
    # printed with exit code 0, or JSON objects run together, misread; a refusal of the model dropped. A go that raises
    # on a refusal loses the whole run's report, so that one weighs most.
    CREDIT_FOR_RESULT: 2.0,
    LAST_GO: 2.0,
    BEST: 2.0,
    FOUND_HELD: 2.0,
    OUTPUT_READ: 2.0,
    REFUSAL_SAID: 2.0,
    RETURNS_ON_REFUSAL: 3.0,
}

TESTS: dict[str, dict[str, Any]] = {
    "reads_clean": {
        "level": "static",
        "reads": ("*",),
        "needs": (),
        "about": "Every Python file of the folder read from its text: whether it compiles, the names nothing "
        "defines, the imports not found, and each part against the runner's contract.",
    },
    "form_asks_what_check_requires": {
        "level": "scripted",
        "reads": _GOES_MADE,
        "needs": (LOADS,),
        "about": "Whether the task's own check admits, at the first try, an answer made from what its answer form "
        "requires.",
    },
    "answers_are_shown_written_out": {
        "level": "scripted",
        "reads": (TASK,),
        "needs": (LOADS,),
        "about": "Whether what each ask shows the model holds, for each choice of step, one answer written out whole "
        "as a JSON object that the task's own check admits, and no answer written out that it refuses.",
    },
    "a_go_can_be_made_of_each_choice": {
        "level": "scripted",
        "reads": (*_GOES_MADE, CREDIT, *_STOP_RULE),
        "needs": (LOADS,),
        "about": "Whether a scripted go is made, and returns an outcome, for each choice of step the form offers.",
    },
    "summary_carries_what_the_task_returns": {
        "level": "scripted",
        "reads": _GOES_MADE,
        "needs": (LOADS,),
        "about": "Whether the summary reads what the task returned and keeps a trace of each step a scripted go took.",
    },
    "credit_reads_what_the_summary_holds": {
        "level": "scripted",
        "reads": (*_GOES_MADE, CREDIT),
        "needs": (LOADS,),
        "about": "Whether credit reads only pieces some summary of the scripted goes holds.",
    },
    "report_is_one_a_run_takes": {
        "level": "scripted",
        "reads": (*_GOES_MADE, REPORT),
        "needs": (LOADS,),
        "about": "Whether the report made from the last summary is one a run takes and reads only what that "
        "summary holds.",
    },
    "functions_give_the_same_again": {
        "level": "scripted",
        "reads": (*_GOES_MADE, CREDIT, *_STOP_RULE, REPORT),
        "needs": (LOADS,),
        "about": "Whether the plain functions give the same answer when made again, give what can be stored, and "
        "leave what they are handed alone.",
    },
    "stop_rule_lets_a_gaining_run_go_on": {
        "level": "scripted",
        "reads": (*_GOES_MADE, CREDIT, *_STOP_RULE),
        "needs": (LOADS,),
        "about": "Whether the stop rule lets a run that gains on every go go on, to the end of the look or to the one "
        "level of its credit it stops at whatever the size of the gains (its target), and how long it waits with no gain.",
    },
    "credit_stays_within_the_declared_most": {
        "level": "scripted",
        "reads": (*_GOES_MADE, CREDIT, *_STOP_RULE),
        "needs": (LOADS,),
        "about": "Whether the credit the folder's own credit.py gives on the scripted goes stays within 0 and the most its "
        "stop rule declares (SETTINGS' target or most), which a real run's stop rule refuses to pass.",
    },
    "information_flow_in_scripted_goes": {
        "level": "scripted",
        "reads": (*_GOES_MADE, REPORT),
        "needs": (LOADS,),
        "about": "How much of what the tools returned on the scripted goes gets through the outcome, the summary, the "
        "next ask and the report, and where it stops; shown, not scored.",
    },
    **{name: {"level": "scripted", "reads": _REPORT_MADE, "needs": (LOADS,), "about": about} for name, about in PAIRS.items()},
    REPORTS_FAILURES: {
        "level": "scripted",
        "reads": REPORTS_FAILURES_READS,
        "needs": (LOADS,),
        "about": "Whether the report of a run in which one way tried could not be done (its step came back failed, "
        "printing an error, and the run went on and found the asked pieces by other means) carries that failure, with "
        "the words it printed, under found, not_settled or needs.",
    },
    CREDIT_FOR_RESULT: {
        "level": "scripted",
        "reads": RESULTS_KEPT_READS[CREDIT_FOR_RESULT],
        "needs": (LOADS,),
        "about": "Whether a run with nothing handed in (every write of a file, and every command naming a file its "
        "RESULT names, came back failed) earns no more credit when its tools returned findings and a measurement than "
        "when they returned nothing: credit pays for the result, not the evidence on the way to it.",
    },
    LAST_GO: {
        "level": "scripted",
        "reads": RESULTS_KEPT_READS[LAST_GO],
        "needs": (LOADS,),
        "about": "Whether the report of a run whose findings came back only on its last go, which no later go read, "
        "still holds them.",
    },
    BEST: {
        "level": "scripted",
        "reads": RESULTS_KEPT_READS[BEST],
        "needs": (LOADS,),
        "about": "Whether the report of a run that returned a better result on its first goes and a worse one later, "
        "better by the folder's own credit, carries the better.",
    },
    FOUND_HELD: {
        "level": "scripted",
        "reads": RESULTS_KEPT_READS[FOUND_HELD],
        "needs": (LOADS,),
        "about": "Whether, with nothing handed in, what the last summary holds as found stands under found in the "
        "report and not under not_settled.",
    },
    OUTPUT_READ: {
        "level": "scripted",
        "reads": FAILURES_SAID_READS[OUTPUT_READ],
        "needs": (LOADS,),
        "about": "Whether an error a command printed with exit code 0 reaches the report's needs with could_not_look, "
        "and whether JSON objects a command printed run together are each read as a record where one alone is.",
    },
    REFUSAL_SAID: {
        "level": "scripted",
        "reads": FAILURES_SAID_READS[REFUSAL_SAID],
        "needs": (LOADS,),
        "about": "Whether the words of a refused ask (an answer that could not be used, an ask the model service "
        "refused) stand in the next ask shown to the model and in the report's needs.",
    },
    RETURNS_ON_REFUSAL: {
        "level": "scripted",
        "reads": FAILURES_SAID_READS[RETURNS_ON_REFUSAL],
        "needs": (LOADS,),
        "about": "Whether every go returns an outcome, and none raises, when the model's answer could not be used or "
        "the model service refused the ask.",
    },
    "criteria_said_in_the_files": {
        "level": CRITERIA,
        "reads": ("*",),
        "needs": (),
        "about": "The share of the criteria the request hands over (the subject, the conditions, what must come "
        "back, what it is built around) that the folder's own text carries where it should.",
    },
    "criteria_carried_in_scripted_goes": {
        "level": CRITERIA,
        "reads": (*_REPORT_MADE, CREDIT),
        "needs": (LOADS,),
        "about": "The share of those criteria that scripted goes carry: told to the model, and evidence holding each "
        "followed to the summary, the next ask, the report and the credit.",
    },
    TAKES_IN: {
        "level": CRITERIA,
        "reads": TAKES_IN_READS,
        "needs": (LOADS,),
        "about": "The share of the pieces a run request holds under given that the folder was not told of (an "
        "identifier, a passage found, a hint on a tool, the place of something saved) that are taken and in front of "
        "the model on its first ask.",
    },
    "goes_take_steps": {
        "level": "real",
        "reads": (TASK, EPISODE),
        "needs": (A_REAL_RUN,),
        "about": "The share of the real run's goes that took a step that came back.",
    },
    "goes_return_something_new": {
        "level": "real",
        "reads": (TASK, EPISODE),
        "needs": (A_REAL_RUN,),
        "about": "The share of the lines the real run's tools returned that no earlier go had returned.",
    },
    "credit_rises_on_working_goes": {
        "level": "real",
        "reads": (CREDIT, SUMMARY),
        "needs": (A_REAL_RUN,),
        "about": "The share of the real run's goes that took a step on which credit rose.",
    },
    "not_ended_before_anything_was_earned": {
        "level": "real",
        "reads": _STOP_RULE,
        "needs": (A_REAL_RUN,),
        "about": "Whether the stop rule let the real run go on until credit had risen.",
    },
    "what_was_asked_came_back": {
        "level": "real",
        "reads": (REPORT,),
        "needs": (A_REAL_RUN,),
        "about": "The share of the asked pieces the real run's report holds as found.",
    },
    "summary_remembers_real_goes": {
        "level": "real",
        "reads": (SUMMARY,),
        "needs": (A_REAL_RUN, LOADS),
        "about": "The share of the real run's goes that took a step whose summary after it keeps a trace of it.",
    },
    "credit_passes_through_children": {
        "level": "real",
        "reads": (CREDIT, SUMMARY, FROM_CHILD),
        "needs": (A_REAL_RUN, CHILD_RUNS),
        "about": "Of the child runs in which the child's own credit rose, the share on whose commissioning go this "
        "Episode's credit rose too.",
    },
    "criteria_met_in_the_real_run": {
        "level": "real",
        "reads": (TASK, REPORT),
        "needs": (A_REAL_RUN,),
        "about": "The share of those criteria the real run met: what its commands looked for, what its tools "
        "returned and what its report holds.",
    },
    "information_flow_in_the_real_run": {
        "level": "real",
        "reads": (TASK, READER, SUMMARY, REPORT),
        "needs": (A_REAL_RUN, LOADS),
        "about": "How much of what the tools returned on the real run's goes gets through the outcome, the summary, "
        "the next ask and the run's report, and where it stops; shown, not scored.",
    },
}
TESTS = {name: {**test, "worth": WORTH[name]} for name, test in TESTS.items()}

# How long the folder's own code is given for one test (and for its load) before the test counts as not made.
SECONDS_A_TEST = 30.0
# How a piece of the library begins the sentence of a file it found nothing against.
_NOTHING_AGAINST = ("nothing was found", "showed nothing against it")
# What is said of a real run that made no go.
_NO_GO = "no go was made, so the run showed nothing about what a go does and earned nothing."
# The shortest outcome, as JSON text, that the stop rule's words are cut of where they quote it; a shorter one would
# match by chance.
_QUOTED_AT_LEAST = 20


class _NotMade(Exception):
    """A test could not be made; ``why`` says why, in words."""

    def __init__(self, why: str) -> None:
        super().__init__(why)
        self.why = why


class _Waiting(Exception):
    """A test with nothing to try in what this call has: not made, as a test whose needs are not in place is not
    made, and ``needs`` say what it waits for. Nothing in it is a fault of the folder."""

    def __init__(self, needs: list[str]) -> None:
        super().__init__("; ".join(needs))
        self.needs = needs


@dataclass
class _State:
    """What the tests of one call read: the folder, and the readings shared by several tests, each made once."""

    path: Path
    message: Any
    folder: Optional[EpisodeFolder] = None
    goes: list = field(default_factory=list)
    report: Any = None
    ended_by: Any = None
    child_runs: Optional[list] = None
    scripted: Optional[dict] = None
    scripted_why: Optional[str] = None
    pairs: Optional[dict] = None
    pairs_why: Optional[str] = None
    criteria: Optional[dict] = None
    criteria_why: Optional[str] = None
    readings: dict[str, tuple[Any, Optional[str]]] = field(default_factory=dict)


_IN_PLACE: dict[str, Callable[[_State], bool]] = {
    LOADS: lambda state: state.folder is not None,
    A_REAL_RUN: lambda state: bool(state.goes),
    CHILD_RUNS: lambda state: state.child_runs is not None,
}


# --- the folder's code, given its time ------------------------------------------------------------------------------


def _started(work: Callable[[], Any]) -> concurrent.futures.Future:
    """``work()`` begun in a daemon thread of its own, so that a loop of the folder's that never ends is left behind."""
    done: concurrent.futures.Future = concurrent.futures.Future()

    def run() -> None:
        try:
            value = work()
        except BaseException as exc:  # the folder's code under a test: handed back to be said, never let loose
            done.set_exception(exc if isinstance(exc, Exception) else RuntimeError(f"{type(exc).__name__}: {exc}"))
        else:
            done.set_result(value)

    threading.Thread(target=run, name="folder test", daemon=True).start()
    return done


_RAN_OVER = f"it did not end within {SECONDS_A_TEST:g} seconds"


async def _awaited(work: Callable[[], Any]) -> Any:
    try:
        return await asyncio.wait_for(asyncio.wrap_future(_started(work)), SECONDS_A_TEST)
    except TimeoutError:
        raise _NotMade(_RAN_OVER) from None


def _waited(work: Callable[[], Any]) -> Any:
    try:
        return _started(work).result(timeout=SECONDS_A_TEST)
    except TimeoutError:
        raise _NotMade(_RAN_OVER) from None


def _error(exc: BaseException) -> str:
    return exc.why if isinstance(exc, _NotMade) else f"{type(exc).__name__}: {exc}"


def _once(state: _State, key: str, work: Callable[[], Any]) -> Any:
    """A reading several tests share, made once in a call; raises ``_NotMade`` when it could not be made.

    It is marked as not ended before it begins, so a reading whose thread was left behind is not begun again by the
    next test that asks for it.
    """
    if key not in state.readings:
        state.readings[key] = (None, f"{key} {_RAN_OVER}")
        try:
            state.readings[key] = (work(), None)
        except Exception as exc:  # the folder's code, or a reading it could not be made of
            state.readings[key] = (None, f"{key}: {_error(exc)}")
    value, why = state.readings[key]
    if why is not None:
        raise _NotMade(why)
    return value


# --- shared readings -------------------------------------------------------------------------------------------------


def _scripted(state: _State) -> dict:
    if state.scripted is None:
        raise _NotMade(state.scripted_why or "no scripted goes were made")
    return state.scripted


def _asked(state: _State) -> list:
    """The pieces the message asks for; none when it names none, so a test that reads only the goes is still made."""
    asked = state.message.get("asked") if isinstance(state.message, dict) else None
    return list(asked) if isinstance(asked, list) else []


def _given(state: _State) -> Any:
    reader = state.folder.parts["read_from_parent"].read_from_parent
    return _once(state, "read_from_parent(message)", lambda: reader(copy.deepcopy(state.message)))


def _pieces(state: _State, goes: list) -> dict:
    return _once(state, "pieces_read", lambda: pieces_read_of_folder(state.folder, _given(state), _asked(state), goes))


def _trial(state: _State) -> dict:
    return _once(
        state,
        "read_trial_run",
        lambda: read_trial_run(state.goes, state.report, _asked(state), state.ended_by, state.child_runs),
    )


def _against(file: str, sentence: str) -> bool:
    """Whether a piece's sentence for ``file`` says something against its job."""
    return not sentence.startswith(tuple(f"{file}: {nothing}" for nothing in _NOTHING_AGAINST))


def _share(part: int, whole: int) -> Optional[float]:
    return part / whole if whole else None


def _shown(value: Any) -> str:
    return json.dumps(value, sort_keys=True, default=repr)


def _seeing(work: Callable[[], list[str]]) -> list[str]:
    """What a test saw, or no line when it cannot be read: its share is made before it and stands either way."""
    try:
        return work()
    except Exception:  # a value the folder's code made that cannot be read back: nothing is said of it
        return []


# --- the tests, each made from the readings ----------------------------------------------------------------------------
# Each returns (share, {file: sentence}, {name: number}), and a test that can show what it saw a fourth, {file: [line]},
# made after the share from the same readings.


def _reads_clean(state: _State) -> tuple:
    seen = static_reading(state.path)
    by_file = {}
    for file, problems in seen["problems"].items():
        # The same problem at several lines is one entry that carries all its lines.
        lines: dict[str, list[int]] = {}
        for p in problems:
            held = lines.setdefault(p["what"], [])
            if p["line"] is not None:
                held.append(p["line"])
        said = [
            (f"{'lines' if len(at) > 1 else 'line'} {', '.join(map(str, at))}: " if at else "") + what
            for what, at in lines.items()
        ]
        by_file[file] = " ".join(said)
    numbers = {"files_read": seen["files_read"], "files_with_a_problem": len(seen["problems"])}
    # A folder that cannot load is a zero however many of its files read clean: its copied tools would otherwise
    # outnumber a missing part, and a folder nothing can run would stand most of the way up this level.
    return (seen["share_clean"] if seen["loads"] else 0.0), by_file, numbers


def _form_asks(state: _State) -> tuple:
    run = _scripted(state)
    asks = [ask for each in run["scripted"] for ask in each["asks"]]
    first = sum(1 for ask in asks if ask.get("at_try") == 1)
    share = _share(first, len(asks))
    by_file = {}
    if share is not None and share < 1.0:
        said = [words for words in run["findings"].get(TASK, []) if words != run["ended"]]
        if said:
            by_file[TASK] = " ".join(said)
    return share, by_file, {"asks": len(asks), "admitted_at_first_try": first}


def _answers_shown(state: _State) -> tuple:
    run = _scripted(state)
    if not run["shown"]:
        raise _Waiting([f"a scripted go that asks the model; {run['ended']}"])
    read = answers_shown_written_out(run["shown"])
    return read["share"], ({TASK: read["said"]} if read["said"] else {}), read["numbers"]


def _ended_against_the_folder(run: dict) -> bool:
    """Whether scripted goes ended on a finding against the folder: their ``ended`` is then one of the findings."""
    return any(run["ended"] in said for said in run["findings"].values())


def _ended_at_a_limit(run: dict) -> bool:
    """Whether scripted goes ended where they cannot follow a go (it reached ``children.folder``, or a bound tool with
    no stand-in): a go was begun and not made, and why is no finding against the folder."""
    return not _ended_against_the_folder(run) and len(run["scripted"]) > len(run["goes"])


def _each_choice(state: _State) -> tuple:
    run = _scripted(state)
    against, at_limit = _ended_against_the_folder(run), _ended_at_a_limit(run)
    made = {entry["go"] for entry in run["goes"]}
    if at_limit and not made:
        raise _Waiting([f"a go scripted goes can follow; {run['ended']}"])
    if not run["choices"] and not against:
        raise _Waiting(["an answer form that names choices of step"])
    taken = {
        _shown(ask["choice"])
        for each in run["scripted"]
        if each["go"] in made
        for ask in each["asks"]
        if ask.get("admitted") and ask.get("choice") is not None
    }
    if run["choices"]:
        # Scripted goes take the choices in turn, as many goes as there are choices up to MOST_GOES; when they ended
        # at a limit, only the choices whose turn came on a go that was made are wanted.
        wanted = list(dict.fromkeys(_shown(choice) for choice in run["choices"]))[:MOST_GOES]
        if at_limit:
            turned = {_shown(ask["choice"]) for each in run["scripted"] if each["go"] in made for ask in each["asks"]}
            wanted = [choice for choice in wanted if choice in turned]
        if not wanted:
            raise _Waiting([f"a go scripted goes can follow that asks for a choice; {run['ended']}"])
        made_of = len(taken.intersection(wanted))
        share = made_of / len(wanted)
    else:
        made_of = None
        share = _share(len(run["goes"]), len(run["scripted"])) or 0.0
    by_file = {file: run["ended"] for file, said in run["findings"].items() if run["ended"] in said}
    numbers = {"choices": len(run["choices"] or ()), "choices_made": made_of, "goes_made": len(run["goes"])}
    return share, by_file, numbers


def _summary_carries(state: _State) -> tuple:
    run = _scripted(state)
    read = _pieces(state, run["goes"])
    found, shares = read["findings"][SUMMARY], read["shares"]
    parts = []
    if any(isinstance(entry.get("outcome"), dict) and entry["outcome"] for entry in run["goes"]):
        parts.append(0.0 if found["read_nothing_the_task_returned"] else 1.0)
    if shares["remembered_share"] is not None:
        parts.append(shares["remembered_share"])
    sentence = read["by_file"][SUMMARY]
    by_file = {SUMMARY: sentence} if _against(SUMMARY, sentence) else {}
    numbers = {"remembered_share": shares["remembered_share"], "carried_share": shares["carried_share"]}
    return (sum(parts) / len(parts) if parts else None), by_file, numbers, {SUMMARY: _seeing(lambda: _summary_seen(run["goes"], read))}


def _summary_seen(goes: list, read: dict) -> list[str]:
    """What the summary test saw: the pieces of the first outcome the task returned, each with its size, beside the
    summary after it, when the summary read nothing the task returned; else the first go whose summary kept no trace
    of its step, with the size of what that step returned. What was returned is said by its pieces and their sizes:
    which piece to read is what the summary's writer acts on, and its content is as long as the tool made it."""
    found, summaries = read["findings"][SUMMARY], read["summaries"]
    if found["read_nothing_the_task_returned"]:
        at = next((at for at, entry in enumerate(goes) if isinstance(entry.get("outcome"), dict) and entry["outcome"]), None)
        if at is None:
            return []
        go = goes[at]["go"]
        return [f"The outcome of scripted go {go} holds {measured(goes[at]['outcome'])}.", f"Your summary after go {go}: {shown(summaries[at + 1])}."]
    if found["no_trace"]:
        go = found["no_trace"][0]["go"]
        at = next(at for at, entry in enumerate(goes) if entry["go"] == go)
        step = _steps(goes[at])[0]
        returned = next((text for text in step["returned"] if text.strip()), "")
        return [f"Scripted go {go} {step['step']}, which returned {measured(returned)}.", f"Your summary after go {go}: {shown(summaries[at + 1])}."]
    return []


def _credit_reads(state: _State) -> tuple:
    run = _scripted(state)
    found = _pieces(state, run["goes"])["findings"][CREDIT]
    by_file = {}
    if found["raised"] or found["not_a_number"] or found["changed_what_it_was_handed"] or found["read_never_held"]:
        numbers = [entry["go"] for entry in run["goes"]]

        def where(k: int) -> str:
            return "before any go" if k == 0 else f"after go {numbers[k - 1]}"

        # Credit does not rise on what scripted goes return, so whether it moved is left out of what is said.
        by_file[CREDIT] = _credit_sentence({**found, "moved": None}, where)
    return (0.0 if found["read_never_held"] else 1.0), by_file, {"pieces_read": len(found["read"])}


def _report(state: _State) -> tuple:
    run = _scripted(state)
    read = _pieces(state, run["goes"])
    found = read["findings"][REPORT]
    if found["on_summary"] is None:
        share = None
    else:
        share = 0.0 if found["raised"] or found["report_problems"] or found["read_not_held"] else 1.0
    sentence = read["by_file"][REPORT]
    return share, ({REPORT: sentence} if _against(REPORT, sentence) else {}), {}


def _functions_repeat(state: _State) -> tuple:
    read = functions_repeat(state.folder, state.message, _scripted(state)["goes"])
    by_file = {file: read["by_file"][file] for file, found in read["findings"].items() if found}
    return read["repeats_share"], by_file, {}


def _number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _least_and_most(spread: Any) -> dict:
    return {"least": spread["least"], "most": spread["most"]} if isinstance(spread, dict) else {"least": None, "most": None}


def _stop_rule(state: _State) -> tuple:
    """1 when the rule lets a run gaining the gain the reading made its records of go on, through the look or until
    its credit reaches the one level the rule ends a run at whatever the size of its gains (a stop at what the credit
    can reach, the right stop for a job with a finite target); 0 when it ends such a run at no level; no share when
    no outcome of a scripted go was counted by the estimator, since then nothing could be read, which is no fault of
    the folder."""
    goes = _scripted(state)["goes"]
    stepped = [entry for entry in goes if _steps(entry)]
    if not stepped:
        raise _Waiting(["a scripted go that took a step, whose outcome the made-up goes of the stop rule carry"])
    rises = [
        entry["credit_after"] - entry["credit_before"]
        for entry in goes
        if _number(entry["credit_before"]) and _number(entry["credit_after"])
        and entry["credit_after"] > entry["credit_before"]
    ]
    start = goes[0]["credit_before"] if _number(goes[0]["credit_before"]) else 0.0
    read = read_stop_rule_robustly(
        state.folder.parts["yield_estimator"], state.folder.settings, [entry["outcome"] for entry in stepped], start, rises
    )
    numbers = {
        "waits_at_start": _least_and_most(read["waits_at_start"]),
        "expected_at_start": _least_and_most(read["expected_at_start"]),
    }
    if not read["readable"]:
        return None, {ESTIMATOR: read["words"]}, numbers
    size = read["gain"]["size"]
    stops = read["at_the_gain"]["ends_a_gaining_run"]
    words = read["words"]
    # The outcomes are scripted ones, which tell the designer nothing: where the words quote one, it is named instead.
    for entry in stepped:
        outcome = entry["outcome"]
        for quoted in {json.dumps(outcome, sort_keys=True, default=repr), json.dumps(outcome, default=repr), repr(outcome)}:
            if len(quoted) >= _QUOTED_AT_LEAST:
                words = words.replace(quoted, f"the outcome of scripted go {entry['go']}")
    seen = _seeing(lambda: _stop_seen(read, stepped, state.folder.settings))
    return (0.0 if stops else 1.0), {ESTIMATOR: words}, {**numbers, "gain": size}, {ESTIMATOR: seen}


def _stop_seen(read: dict, stepped: list, settings: Any) -> list[str]:
    """Where the stop rule ended the made-up run that gained on every go: the go, the credit then, what its fit
    expected of the next go there, and the settings it ran under."""
    by = read["at_the_gain"]["stopped_by"]
    if by is None:
        return []
    expected = "gave no number for the next go" if by["expected_next_gain"] is None else f"expected {by['expected_next_gain']:g} of the next go"
    return [
        f"A made-up run from credit {read['start']:g} gaining {read['gain']['size']:g} on every go, each go carrying the "
        f"outcome of scripted go {stepped[by['outcome'] - 1]['go']}: at go {by['go']} (credit {by['credit']:g}) your "
        f"fit {expected}, and should_stop returned True.",
        f"The settings a run gives it: {shown(settings)}.",
    ]


def _credit_within_most(state: _State) -> tuple:
    """1 when the credit of every scripted go stays within 0 and the most the stop rule declares, 0 when one does not
    (``stop_rules.credit_past_most``); not made when the stop rule declares no most."""
    read = credit_past_most(_scripted(state)["goes"], state.folder.settings)
    if read["declared"] is None:
        raise _Waiting(["a stop rule whose SETTINGS declare the most the credit can be, as target or most"])
    numbers = {"declared_most": read["declared"], "first_go_past": read["first"]["go"] if read["first"] else None}
    return read["share"], ({CREDIT: read["said"]} if read["said"] else {}), numbers, ({CREDIT: read["lines"]} if read["lines"] else {})


def _real_sentence(trial: dict, file: str) -> dict[str, str]:
    sentence = trial["by_file"][file]
    return {file: sentence} if _against(file, sentence) else {}


def _goes_take_steps(state: _State) -> tuple:
    trial = _trial(state)
    task = trial[TASK]
    numbers = {"goes": task["goes"], "goes_with_a_step": task["goes_with_a_step"], "repeated": task["repeated"]}
    numbers.update({key: task[key] for key in ("commissioned", "commissions_not_back") if key in task})
    return _share(task["goes_with_a_step"], task["goes"]), _real_sentence(trial, TASK), numbers


def _goes_return_something_new(state: _State) -> tuple:
    task = _trial(state)[TASK]
    lines = sum(go["lines"] for go in task["returned_lines"])
    return task["new_lines_share"], {}, {"lines": lines, "new_steps_share": task["new_steps_share"]}


def _credit_rises(state: _State) -> tuple:
    trial = _trial(state)
    credit = trial[CREDIT]
    numbers = {"first_rise": credit["first_rise"], "end": credit["end"]}
    # It reads the outcome of the run: when no go took a step that came back, nothing was earned.
    share = credit["rose_share"] if credit["rose_share"] is not None else 0.0
    return share, _real_sentence(trial, CREDIT), numbers


def _not_ended_early(state: _State) -> tuple:
    """0 when the run's own stop rule ended it before credit ever rose, 1 when credit rose; no share when it was
    ended otherwise (by the time it was given, in a record from before every run was ended only by its own stop rule, or nobody knows how) with credit never rising, since then the stop rule
    did not end it and the run says nothing about it."""
    trial = _trial(state)
    estimator = trial[ESTIMATOR]
    early = estimator["stopped_before_any_rise"] or (
        state.ended_by == "yield_stop" and trial[CREDIT]["first_rise"] is None
    )
    if early:
        share = 0.0
    elif trial[CREDIT]["first_rise"] is not None:
        share = 1.0
    else:
        share = None
    numbers = {
        "stopped_at": estimator["stopped_at"],
        "expected_at_first_go": estimator["expected_at_first_go"],
        "goes_after_last_gain": estimator["goes_after_last_gain"],
    }
    # Only an end before anything was earned is said here; whether credit rose is said by credit's own test.
    return share, (_real_sentence(trial, ESTIMATOR) if early else {}), numbers


def _asked_came_back(state: _State) -> tuple:
    trial = _trial(state)
    asked = _asked(state)
    found = trial[REPORT]["found"]
    return _share(len(found), len(asked)), _real_sentence(trial, REPORT), {"asked": len(asked), "found": len(found)}


def _summary_remembers(state: _State) -> tuple:
    read = _pieces(state, state.goes)
    sentence = read["by_file"][SUMMARY]
    by_file = {SUMMARY: sentence} if _against(SUMMARY, sentence) else {}
    if read["findings"][CREDIT]["read_never_held"]:
        by_file[CREDIT] = read["by_file"][CREDIT]
    return read["shares"]["remembered_share"], by_file, {"carried_share": read["shares"]["carried_share"]}


def _credit_passes(state: _State) -> tuple:
    """The share of the child runs that earned on whose go this Episode's credit rose; none when no child earned."""
    trial = _trial(state)
    children = trial["children"]
    # The reading's credit sentence names the child runs that earned with this Episode's credit not moving.
    by_file = {CREDIT: trial["by_file"][CREDIT]} if children["passed"] < children["earned"] else {}
    return children["passes_through"], by_file, {"earned": children["earned"], "passed": children["passed"]}


# Which file each hop of the flow is the job of, and at which file a line that stops there stopped; a line stopped
# before a station a function could not make is said under that function's file. The hop all the way through is the
# chain's as a whole, said by where its lines stop.
_HOP_FILE = {
    "returned_to_outcome": TASK,
    "summary_to_next_ask": TASK,
    "returned_to_summary": SUMMARY,
    "kept_to_the_end": SUMMARY,
    "summary_to_report": REPORT,
}
_STOP_FILE = {
    "never_in_the_outcome": TASK,
    "in_the_outcome_not_the_summary": SUMMARY,
    "in_the_summary_gone_by_the_end": SUMMARY,
    "in_the_last_summary_not_the_report": REPORT,
}
# The files whose sentence the flow gives; a station read_from_parent could not make is said in the summary's.
_FLOW_FILE = {TASK: TASK, READER: SUMMARY, SUMMARY: SUMMARY, REPORT: REPORT}


def _flow(state: _State, goes: list, report: Any) -> tuple:
    """No share, on purpose (see WORTH). A sentence for each file the flow says something against, decided from its
    counts: a hop of that file where lines came and none got through, or lines that stopped at it."""
    flow = information_flow(state.folder, state.message, goes, report)
    hops, stops = flow["hops"], flow["where_it_stops"]
    against = {file for hop, file in _HOP_FILE.items() if hops[hop]["of"] and not hops[hop]["through"]}
    against |= {file for stop, file in _STOP_FILE.items() if stops[stop]}
    against |= {_FLOW_FILE[file] for file in flow["not_made"] if file in _FLOW_FILE}
    # A hop no line came to says nothing, so it is left out.
    numbers = {
        "hops": {hop: dict(counts) for hop, counts in hops.items() if counts["of"]},
        "sizes": flow["sizes"],
    }
    return None, {file: flow["by_file"][file] for file in sorted(against)}, numbers


def _flow_in_scripted_goes(state: _State) -> tuple:
    return _flow(state, _scripted(state)["goes"], None)


def _flow_in_the_real_run(state: _State) -> tuple:
    return _flow(state, state.goes, state.report)


def _said_as_a_test(work: Callable[[], Any]) -> Any:
    """What ``work`` gives, with the waiting and the not made of ``results_kept`` and ``failures_said`` said as a test
    of this table says them."""
    try:
        return work()
    except Waits as waits:
        raise _Waiting(waits.needs) from None
    except NotMade as not_made:
        raise _NotMade(not_made.why) from None


def _hand_in_runs(state: _State) -> dict:
    return _once(state, "the runs with nothing handed in", lambda: _said_as_a_test(lambda: hand_in_runs(state.folder, state.message)))


def _refusing_runs(state: _State) -> dict:
    return _once(state, "the runs with every ask refused", lambda: _said_as_a_test(lambda: refusing_runs(state.folder, state.message)))


# The tests of results_kept and failures_said, each from the scripted runs it makes or shares.
_SAID_ELSEWHERE: dict[str, Callable[[_State], tuple]] = {
    CREDIT_FOR_RESULT: lambda state: _said_as_a_test(lambda: credit_for_result(_hand_in_runs(state))),
    FOUND_HELD: lambda state: _said_as_a_test(lambda: found_held(_hand_in_runs(state))),
    LAST_GO: lambda state: _said_as_a_test(lambda: last_go_read(state.folder, state.message)),
    BEST: lambda state: _said_as_a_test(lambda: best_not_latest(state.folder, state.message)),
    OUTPUT_READ: lambda state: _said_as_a_test(lambda: output_read(state.folder, state.message)),
    REFUSAL_SAID: lambda state: _said_as_a_test(lambda: refusal_said(state.folder, state.message, _refusing_runs(state))),
    RETURNS_ON_REFUSAL: lambda state: _said_as_a_test(lambda: returns_on_refusal(_refusing_runs(state))),
}


def _pair(name: str) -> Callable[[_State], tuple]:
    """One pair of ``tells_apart`` as a test: met or not, with the sentence under the file that lost the difference."""

    def made(state: _State) -> tuple:
        if state.pairs is None:
            raise _NotMade(state.pairs_why or "the pairs were not made")
        found = state.pairs["pairs"][name]
        if found["met"] is None:
            raise _NotMade(found["why_not"])
        if found["met"]:
            return 1.0, {}, {}
        return 0.0, {found["where"]: found["said"]}, {}, {found["where"]: found.get("seen") or []}

    return made


_NO_CRITERIA = "a request that hands criteria: a subject, conditions, needs or what the Episode is built around"


def _criteria_rows(result: dict, level: str) -> tuple:
    """The rows of one level of the criteria tests as a test: the share met of those made, a sentence per file for
    those not met, and the counts."""
    # criteria_tests reads this module's SECONDS_A_TEST, so it is imported where it is used.
    from gpal.episodic_workflow.episode_support.criteria_tests import TESTS as criteria_rows

    if not result["criteria"]:
        raise _Waiting([_NO_CRITERIA])
    rows = [row for row in result["tests"] if row["level"] == level]
    counted = result["by_level"][level]
    if counted["share"] is None:
        raise _NotMade(next((row["why_not"] for row in rows if row.get("why_not")), "no criteria test of this level could be made"))
    # Per file and per test not met, the criteria it is not met for: one clause a test, the criteria by name.
    said: dict[str, dict[str, list[str]]] = {}
    for row in rows:
        if row["met"] is False:
            said.setdefault(row["where"], {}).setdefault(row["test"], []).append(f"{row['kind']} '{row['criterion']}'")
    by_file = {}
    for file, tests in said.items():
        clauses = []
        for test, names in tests.items():
            clauses.append(f"for {', '.join(names)}, {criteria_rows[test]['not_met']}")
        by_file[file] = "Of what the request hands over: " + "; ".join(clauses) + "."
    # What the rows not met saw, file by file, in the order the rows stand, each line once.
    seen: dict[str, list[str]] = {}
    for row in rows:
        if row["met"] is False:
            held = seen.setdefault(row["where"], [])
            held += [line for line in row.get("seen") or () if line not in held]
    return counted["share"], by_file, {"met": counted["met"], "made": counted["made"]}, seen


def _criteria(level: str) -> Callable[[_State], tuple]:
    def made(state: _State) -> tuple:
        if state.criteria is None:
            raise _NotMade(state.criteria_why or "the criteria tests were not made")
        return _criteria_rows(state.criteria, level)

    return made


def _criteria_in_the_real_run(state: _State) -> tuple:
    # criteria_tests reads this module's SECONDS_A_TEST, so it is imported where it is called.
    from gpal.episodic_workflow.episode_support.criteria_tests import criteria_tests_of_real_run

    return _criteria_rows(criteria_tests_of_real_run(state.path, state.message, state.goes, state.report), "real")


_MAKERS: dict[str, Callable[[_State], tuple]] = {
    "reads_clean": _reads_clean,
    "form_asks_what_check_requires": _form_asks,
    "answers_are_shown_written_out": _answers_shown,
    "a_go_can_be_made_of_each_choice": _each_choice,
    "summary_carries_what_the_task_returns": _summary_carries,
    "credit_reads_what_the_summary_holds": _credit_reads,
    "report_is_one_a_run_takes": _report,
    "functions_give_the_same_again": _functions_repeat,
    "stop_rule_lets_a_gaining_run_go_on": _stop_rule,
    "credit_stays_within_the_declared_most": _credit_within_most,
    "information_flow_in_scripted_goes": _flow_in_scripted_goes,
    **{name: _pair(name) for name in PAIRS},
    REPORTS_FAILURES: lambda state: failures_reported_made(state.folder, state.message),
    **_SAID_ELSEWHERE,
    "criteria_said_in_the_files": _criteria("files"),
    "criteria_carried_in_scripted_goes": _criteria("scripted"),
    "criteria_met_in_the_real_run": _criteria_in_the_real_run,
    TAKES_IN: lambda state: takes_in_made(state.folder, state.message),
    "goes_take_steps": _goes_take_steps,
    "goes_return_something_new": _goes_return_something_new,
    "credit_rises_on_working_goes": _credit_rises,
    "not_ended_before_anything_was_earned": _not_ended_early,
    "what_was_asked_came_back": _asked_came_back,
    "summary_remembers_real_goes": _summary_remembers,
    "credit_passes_through_children": _credit_passes,
    "information_flow_in_the_real_run": _flow_in_the_real_run,
}


# --- entries ---------------------------------------------------------------------------------------------------------


def _small(value: Any) -> Any:
    if isinstance(value, dict):
        return {key: _small(inner) for key, inner in value.items()}
    return round(value, 4) if isinstance(value, float) else value


def _said(file: str, sentence: str) -> str:
    """A sentence as kept under ``file``, whole: without the file's name before it."""
    if sentence.startswith(f"{file}: "):
        sentence = sentence[len(file) + 2 :]
    return sentence


def _entry(
    name: str, made: bool, needs: list[str], share: Any = None, by_file: Any = None, numbers: Any = None, seen: Any = None
) -> dict:
    """A test's entry. What it saw is kept only for a test that fails (a share under 1), and only under a file it
    says a sentence of: nothing is shown for a test that passes."""
    said = {file: _said(file, sentence) for file, sentence in (by_file or {}).items() if sentence}
    failing = _number(share) and share < 1.0
    return {
        "level": TESTS[name]["level"],
        "made": made,
        "kept": False,
        "needs": needs,
        "share": _small(share) if _number(share) else None,
        "by_file": said,
        "numbers": {key: _small(value) for key, value in (numbers or {}).items()},
        "seen": {
            file: list(lines)
            for file, lines in (seen or {}).items()
            if failing and file in said and lines
        },
    }


def _failed(name: str, why: str) -> dict:
    return {**_entry(name, False, []), "why": why}


def _missing(name: str, state: _State) -> list[str]:
    return [need for need in TESTS[name]["needs"] if not _IN_PLACE[need](state)]


async def _made_now(name: str, state: _State) -> dict:
    try:
        made = await _awaited(lambda: _MAKERS[name](state))
    except _Waiting as waiting:
        return _entry(name, False, waiting.needs)
    except Exception as exc:  # a test that could not be made of this folder: an entry that says why
        return _failed(name, _error(exc))
    return _entry(name, True, [], *made)


def _made_waiting(name: str, state: _State) -> dict:
    try:
        made = _waited(lambda: _MAKERS[name](state))
    except _Waiting as waiting:
        return _entry(name, False, waiting.needs)
    except Exception as exc:  # a test that could not be made of this folder: an entry that says why
        return _failed(name, _error(exc))
    return _entry(name, True, [], *made)


def _returned(results: dict[str, dict], levels: tuple[str, ...]) -> dict:
    by_file: dict[str, list[str]] = {}
    for entry in results.values():
        if entry["made"] or entry["kept"]:
            for file, sentence in entry["by_file"].items():
                said = by_file.setdefault(file, [])
                if sentence not in said:
                    said.append(sentence)
    shares = {}
    for level in levels:
        # A test with no share takes no part; the others count by what they are worth.
        counted = [
            (TESTS[name]["worth"], entry["share"])
            for name, entry in results.items()
            if entry["level"] == level and (entry["made"] or entry["kept"]) and entry["share"] is not None
        ]
        weight = sum(worth for worth, _ in counted)
        shares[level] = _small(sum(worth * share for worth, share in counted) / weight) if counted else None
    not_made = {
        name: entry["needs"] or [entry["why"]]
        for name, entry in results.items()
        if not entry["made"] and not entry["kept"]
    }
    return {"results": results, "by_file": by_file, "levels": shares, "not_made": not_made}


# The tests that make the criteria share: the criteria tests made without a real run, the pairs, and whether what a
# parent passes is taken in.
_IN_THE_CRITERIA_SHARE = ("criteria_said_in_the_files", "criteria_carried_in_scripted_goes", *PAIRS, TAKES_IN)


def _criteria_share(results: dict[str, dict]) -> Optional[float]:
    """How far the folder meets what its request hands it and tells apart what its parent must choose between: the
    tests of ``_IN_THE_CRITERIA_SHARE`` that have a share, each by what it is worth; None when none has one."""
    counted = [
        (TESTS[name]["worth"], results[name]["share"])
        for name in _IN_THE_CRITERIA_SHARE
        if name in results and (results[name]["made"] or results[name]["kept"]) and results[name]["share"] is not None
    ]
    weight = sum(worth for worth, _ in counted)
    return _small(sum(worth * share for worth, share in counted) / weight) if counted else None


# --- what changed, and what it triggers ------------------------------------------------------------------------------


def _triggers(file: str, reads: tuple[str, ...]) -> bool:
    """Whether a change to ``file`` triggers a test that reads ``reads``. A Python file that is no part may be
    imported by any part, so it triggers every test."""
    return "*" in reads or file in reads or (file.endswith(".py") and file not in PARTS)


def _keeps(name: str, changed: Optional[set[str]], kept: dict) -> Optional[dict]:
    """The entry ``name`` keeps from ``kept`` when nothing it reads changed, or None when it is to be made."""
    before = kept.get(name)
    if changed is None or not isinstance(before, dict) or not (before.get("made") or before.get("kept")):
        return None
    if any(_triggers(file, TESTS[name]["reads"]) for file in changed):
        return None
    return {**copy.deepcopy(before), "made": False, "kept": True}


async def _load_awaited(path: Path) -> Optional[EpisodeFolder]:
    try:
        return await _awaited(lambda: load(path))
    except Exception:  # a folder that does not load, or whose load does not end: the tests that need it say so
        return None


def _load_waiting(path: Path) -> Optional[EpisodeFolder]:
    try:
        return _waited(lambda: load(path))
    except Exception:  # a folder that does not load, or whose load does not end: the tests that need it say so
        return None


async def tests_after_change(path: Any, message: Any, changed: Optional[list[str]], kept: Optional[dict] = None) -> dict:
    """The static and scripted tests of the folder at ``path`` that a change to the files ``changed`` triggers.

    ``message`` is what a run of the folder is sent (``{"settle", "for", "asked", "given"}``); ``changed`` the files
    of the folder the change touched, by their names in it (``"messages/internal_summary.py"``), or None for every
    file; ``kept`` the ``"results"`` this returned last time. A test not triggered keeps its entry from ``kept``,
    marked ``"kept": True``; a test whose needs are not in place is not made and names them. One call of scripted
    goes serves every scripted test made but the pairs, ``failures_reported`` and the tests of ``results_kept`` and
    ``failures_said``, which make their own. Returns ``{"results": {test: {"level",
    "made", "kept", "needs", "share", "by_file", "numbers", "seen"}}, "by_file": {file: [sentence]}, "levels": {"static",
    "scripted", "criteria"}, "not_made": {test: [what it needs, or why it failed]}}``; an entry that failed to run
    also holds ``"why"``. ``"seen"`` holds, for a test that fails, every line of what it saw, by file.
    ``"criteria"`` among the levels is no level: it is the share of the criteria tests and the
    pairs (``_criteria_share``), which the designing Episode's credit keeps a fixed fraction for.
    """
    names = [name for name, test in TESTS.items() if test["level"] != "real"]
    touched = None if changed is None else {posixpath.normpath(str(file)) for file in changed}
    kept = kept if isinstance(kept, dict) else {}
    state = _State(Path(path), message, await _load_awaited(Path(path)))
    results: dict[str, dict] = {}
    try:
        to_make = []
        for name in names:
            missing = _missing(name, state)
            if missing:
                results[name] = _entry(name, False, missing)
            elif (keeps := _keeps(name, touched, kept)) is not None:
                results[name] = keeps
            else:
                to_make.append(name)
        # The pairs, the test of a way that could not be done and those of results_kept and failures_said make
        # scripted runs of their own.
        if any(TESTS[name]["level"] == "scripted" and name not in (*PAIRS, REPORTS_FAILURES, *_SAID_ELSEWHERE) for name in to_make):
            try:
                state.scripted = await scripted_goes(state.folder, message)
            except (Exception, SystemExit) as exc:  # the folder's code let loose in scripted goes
                state.scripted_why = f"scripted goes could not be made: {_error(exc)}"
        if any(name in PAIRS for name in to_make):
            try:
                state.pairs = await tells_apart(state.folder, message, SECONDS_A_TEST)
            except (Exception, SystemExit) as exc:  # the folder's code let loose in scripted goes
                state.pairs_why = f"the pairs could not be made: {_error(exc)}"
        if any(TESTS[name]["level"] == CRITERIA for name in to_make):
            # criteria_tests reads this module's SECONDS_A_TEST, so it is imported where it is called.
            from gpal.episodic_workflow.episode_support.criteria_tests import criteria_tests

            try:
                state.criteria = await criteria_tests(state.path, message)
            except (Exception, SystemExit) as exc:  # the folder's code let loose in scripted goes
                state.criteria_why = f"the criteria tests could not be made: {_error(exc)}"
        for name in to_make:
            results[name] = await _made_now(name, state)
    finally:
        if state.folder is not None:
            release(state.folder)
    returned = _returned({name: results[name] for name in names}, ("static", "scripted"))
    returned["levels"][CRITERIA] = _criteria_share(returned["results"])
    return returned


def tests_of_real_run(path: Any, message: Any, goes: Any, report: Any, ended_by: Any, child_runs: Any = None) -> dict:
    """The real tests of a run of the folder at ``path`` that has ended.

    ``message`` is what the run was sent, ``goes`` its goes as the runner hands them to a parent, ``report`` its
    report (or None) and ``ended_by`` how it ended; ``child_runs``, when known, the runs of the children it
    commissioned, in the shape ``trial_run_reading.read_trial_run`` takes them. The tests that read only the goes are
    made whether or not the folder still loads. Returns what ``tests_after_change`` returns, with ``"levels":
    {"real"}`` and ``"goes"``: how many goes the run made.
    """
    names = [name for name, test in TESTS.items() if test["level"] == "real"]
    state = _State(
        Path(path), message, _load_waiting(Path(path)), goes if isinstance(goes, list) else [], report, ended_by,
        child_runs if isinstance(child_runs, list) else None,
    )
    results: dict[str, dict] = {}
    try:
        for name in names:
            missing = _missing(name, state)
            results[name] = _entry(name, False, missing) if missing else _made_waiting(name, state)
    finally:
        if state.folder is not None:
            release(state.folder)
    returned = _returned(results, ("real",))
    if not state.goes:
        # A run that made no go earned nothing: its level is 0, not left without a share.
        returned["levels"]["real"] = 0.0
        returned["by_file"][TASK] = [_NO_GO]
    return {**returned, "goes": len(state.goes)}
