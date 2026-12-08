"""Behaviour of the root Episode's choice to have a built Episode refined, and of what it is shown of it.

The cases build the root's summary from made-up outcomes with its own
``internal_summary``, admit and carry out the choice with the root's own
admitter and carrying out, a real built folder (the example ``share_with_needs``
of the checks' tests) standing in the directory where built folders are kept,
and check every message against the real receiving folder with the system's own
``message_problems``. Only ``children``, what the system tells a go of its
children, is made up; the whole-run test drives the same choice through the
real runner.

The contracts: a refine of an Episode that has run is admitted and commissions
refine_child with the Episode, its folder, the message its last run was sent,
that run as the system hands it, the root's own weights and why, and refine_child
accepts that message; a refine of an Episode never run is sent, for its test
runs, exactly the message a run choice of the same entry would send it, and
without "run" it is refused in words saying so; weights that cannot be weighed
(a measure that is none, a weight below 0 or not a number, all 0, none given)
and an Episode not built are refused in words; what refine_child reports is
taken as it stands with the credit it ended with, and the refine stands under
the Episode it named, never as a run of an Episode of its own; and the root is
shown, for each built Episode, how its last run ended and, once refined, the
weights it gave and what they produced, beside the time left.
"""

from __future__ import annotations

import asyncio
import copy
import json
import shutil
from pathlib import Path

import pytest

from gpal.episodic_workflow.episode_support.model_asking import Rejection
from gpal.episodic_workflow.root import task as root_task
from gpal.episodic_workflow.root import task_saved as root_saved
from gpal.episodic_workflow.root import task_view as root_view
from gpal.episodic_workflow.root import yield_estimator
from gpal.episodic_workflow.root.messages.internal_summary import internal_summary
from gpal.episodic_workflow.root.messages.msg_to_child import REFINE_CHILD, msg_to_child
from gpal.episodic_workflow.root.messages.read_from_child import read_from_child
from gpal.episodic_workflow.root.task_admit import _admitter
from gpal.episodic_workflow.root.task_view import _built, _GoContext
from method_loop.episode_folder import loaded
from method_loop.episode_folder_messages import message_problems

TASK = "Count the files that hold the word. The result is judged on the share of files holding it. You have 2 hours."
EXAMPLE = Path(__file__).parent / "episode_support" / "episode_folders" / "share_with_needs"
ROOT_FOLDER = Path(root_task.__file__).parent
NAME = "count_files"
MEASURE = {
    "name": "share",
    "meaning": "the share of files holding the word",
    "better": "higher",
    "without_work": 0.0,
    "target": 1.0,
    "change_that_matters": 0.05,
    "weight": 1,
    "quoted_from_task": "The result is judged on the share of files holding it.",
}
TIME = {"name": "time", "what": "the time allowed", "unit": "seconds", "amount": 7200, "quoted_from_task": "You have 2 hours."}
NAMED = {"choice": "name_measures", "measures": [MEASURE], "limits": [TIME], "truths": [], "at": 0.0, "started": 0.0}
NEEDS = [{"name": "share", "what": "the share", "for": "to weigh it", "measure": "share"}]
DESIGNED = {
    "choice": "design",
    "episode": NAME,
    "commissioned": [
        {
            "child": "design_child",
            "request": {"name": NAME, "needs": NEEDS},
            "taken": {"found": {"episode": NAME, "levels": dict.fromkeys(("static", "scripted", "real", "criteria"), 0.5)}, "not_settled": {}, "needs": []},
        }
    ],
    "at": 10.0,
    "started": 0.0,
}
RUN_ENTRY = {"episode": NAME, "settle": "what share of the files hold the word", "for": "weighing", "given": {"word": "needle"}}
# The goes of a run as the system hands them: credit came in the first two goes, and the last two gained nothing.
GOES = [
    {"go": go, "outcome": {}, "calls": [], "seconds": seconds, "credit_before": before, "credit_after": after, "fit": {}, "stop": go == 4}
    for go, seconds, before, after in ((1, 10.0, 0.0, 1.0), (2, 10.0, 1.0, 2.0), (3, 30.0, 2.0, 2.0), (4, 50.0, 2.0, 2.0))
]
WEIGHTS = {"kept": 0.4, "time_saved": 0.6}
REFINE = {"choice": "refine", "episode": NAME, "refine_for": WEIGHTS}


class Children:
    """What the system tells a go of its children: the built folders kept in ``folder``, and the last ended run of
    each, ``last``, as ``children.last_run`` gives it."""

    def __init__(self, folder, last=None):
        self.folder = str(folder)
        self._last = last

    def names(self):
        return sorted(path.name for path in Path(self.folder).iterdir() if path.is_dir())

    def goes(self, name):
        if self._last is None:
            raise LookupError(name)
        return copy.deepcopy(self._last["goes"])

    def last_run(self, name):
        return copy.deepcopy(self._last)


def _ran(message):
    """A run go of the built Episode, as the root records it after the system ran it with ``message``."""

    taken = read_from_child(NAME, {"found": {}, "not_settled": {"share": "not counted"}, "needs": []}, _summary([NAMED, DESIGNED]), GOES)
    return {"choice": "run", "runs": [RUN_ENTRY], "commissioned": [{"child": NAME, "request": message, "taken": taken}], "at": 20.0, "started": 0.0}


def _summary(outcomes):
    return internal_summary({"task": TASK}, outcomes)


def _context(tmp_path, outcomes, last=None):
    folder = tmp_path / "built"
    if not folder.exists():
        shutil.copytree(EXAMPLE, folder / NAME, ignore=shutil.ignore_patterns("__pycache__"))
    summary, children = _summary(outcomes), Children(folder, last)
    return _GoContext(summary, {}, children, _built(summary, children), 30.0)


def _run_message(context):
    """The message a run choice of RUN_ENTRY sends the built Episode, made by the root's own admitter and msg_to_child."""

    chosen = _admitter(context)({"choice": "run", "runs": [RUN_ENTRY]})
    return msg_to_child(NAME, context.summary, chosen["commission"][0]["request"])


def _refine_child_takes(message):
    with loaded(ROOT_FOLDER / REFINE_CHILD) as folder:
        return message_problems(folder, message)


def test_a_refine_of_an_episode_that_ran_commissions_refine_child_with_where_its_last_run_is_kept_and_the_roots_own_weights(tmp_path, monkeypatch):
    monkeypatch.setattr(root_saved, "supplied", {"state_dir": str(tmp_path / "state")}.__getitem__)
    context = _context(tmp_path, [NAMED, DESIGNED])
    message = _run_message(context)
    last = {"run": "abc", "folder": "hash", "message": message, "settings": {"worth": 0.2}, "goes": GOES}
    context = _context(tmp_path, [NAMED, DESIGNED, _ran(message)], last)
    chosen = _admitter(context)(REFINE)
    outcome = asyncio.run(root_task.CARRY["refine"](chosen, context))
    [commission] = outcome["commission"]
    request = commission["request"]
    assert commission["child"] == REFINE_CHILD and outcome["episode"] == NAME and outcome["refine_for"] == WEIGHTS
    assert request == {
        "episode": NAME,
        "folder": str((tmp_path / "built" / NAME).resolve()),
        "message": message,
        "run": {"record": str(tmp_path / "record.jsonl"), "run": "abc"},
        "refine_for": WEIGHTS,
    }
    # The message says where the run is kept and never holds its goes.
    assert "goes" not in request["run"] and "credit_after" not in json.dumps(request)
    # refine_child takes the message made of it, every piece it offers asked.
    sent = msg_to_child(REFINE_CHILD, context.summary, request)
    assert _refine_child_takes(sent) == [] and sent["given"] == request


def test_a_refine_of_an_episode_never_run_is_sent_what_a_run_choice_would_send_and_without_run_is_refused(tmp_path):
    context = _context(tmp_path, [NAMED, DESIGNED])
    chosen = _admitter(context)({**REFINE, "run": {key: value for key, value in RUN_ENTRY.items() if key != "episode"}})
    request = asyncio.run(root_task.CARRY["refine"](chosen, context))["commission"][0]["request"]
    assert "run" not in request and request["message"] == _run_message(context)
    with loaded(context.children.folder + f"/{NAME}") as built:
        assert message_problems(built, request["message"]) == []
    assert _refine_child_takes(msg_to_child(REFINE_CHILD, context.summary, request)) == []
    with pytest.raises(Rejection) as refused:
        _admitter(context)(REFINE)
    assert refused.value.where == "run" and "never run" in refused.value.detail and '"run"' in refused.value.detail


@pytest.mark.parametrize(
    "weights, said",
    [
        ({"kept": 1, "speed": 1}, "no measure named speed"),
        ({"kept": -0.5, "time_saved": 1}, "0 or more"),
        ({"kept": "a lot", "time_saved": 1}, "0 or more"),
        ({"kept": 0, "time_saved": 0}, "all 0"),
        (None, "refine_for"),
        ([0.5, 0.5], "refine_for"),
    ],
    ids=["no_such_measure", "below_0", "not_a_number", "all_0", "left_out", "not_an_object"],
)
def test_weights_that_cannot_be_weighed_are_refused_in_words(tmp_path, weights, said):
    context = _context(tmp_path, [NAMED, DESIGNED])
    choice = {**REFINE, "run": RUN_ENTRY}
    if weights is None:
        del choice["refine_for"]
    else:
        choice["refine_for"] = weights
    with pytest.raises(Rejection) as refused:
        _admitter(context)(choice)
    assert refused.value.where == "refine_for" and said in refused.value.detail and "kept" in refused.value.detail


def test_a_refine_of_an_episode_not_built_is_refused_naming_those_built(tmp_path):
    context = _context(tmp_path, [NAMED, DESIGNED])
    with pytest.raises(Rejection) as refused:
        _admitter(context)({**REFINE, "episode": "design_child", "run": RUN_ENTRY})
    assert refused.value.where == "episode" and NAME in refused.value.detail


REPORT = {
    "found": {
        "settings": {
            "changed": {"worth": [0.2, 1.2]},
            "effect": "its rule now ends the run replayed at go 3 in place of at go 12 (its last gain was at go 2), which keeps 1.00 of its credit and saves 0.90 of its time",
        },
        "about_the_episode": "nothing_there",
    },
    "not_settled": {},
    "needs": [],
}
REFINE_GOES = [{"go": 1, "credit_before": 0.0, "credit_after": 0.7}, {"go": 2, "credit_before": 0.7, "credit_after": 0.85}]


def _refined(message, report=REPORT):
    taken = read_from_child(REFINE_CHILD, report, _summary([NAMED, DESIGNED]), REFINE_GOES)
    entry = {"child": REFINE_CHILD, "request": {"episode": NAME, "message": message, "refine_for": WEIGHTS}, "taken": taken}
    return {**REFINE, "commissioned": [entry], "at": 40.0, "started": 0.0}


def test_a_refines_report_is_taken_as_it_stands_and_recorded_under_its_episode_never_as_a_run(tmp_path):
    taken = read_from_child(REFINE_CHILD, REPORT, _summary([NAMED, DESIGNED]), REFINE_GOES)
    assert {part: taken[part] for part in REPORT} == REPORT and taken["credit"] == REFINE_GOES[-1]["credit_after"]
    message = _run_message(_context(tmp_path, [NAMED, DESIGNED]))
    before, after = _summary([NAMED, DESIGNED, _ran(message)]), _summary([NAMED, DESIGNED, _ran(message), _refined(message)])
    assert set(after["episodes"]) == {NAME} and after["episodes"][NAME]["runs"] == before["episodes"][NAME]["runs"] == 1
    [refine] = after["episodes"][NAME]["refines"]
    assert refine["go"] == 4 and refine["refine_for"] == WEIGHTS and refine["credit"] == taken["credit"]
    assert after["ways"]["refine"]["uses"] == 1 and after["ways"]["child"]["uses"] == 1 and after["rows"] == before["rows"]
    assert after["built"][0]["refined"] == taken["credit"] and after["held"] > before["held"]


def test_the_root_is_shown_how_each_built_episodes_last_run_ended_and_what_its_refine_produced_beside_the_time_left(tmp_path):
    message = _run_message(_context(tmp_path, [NAMED, DESIGNED]))
    for outcomes, refined in (([NAMED, DESIGNED, _ran(message)], False), ([NAMED, DESIGNED, _ran(message), _refined(message)], True)):
        context = _context(tmp_path, outcomes)
        text = root_view.view(context.summary, context.children, 50.0, None, tmp_path / "saved").under(None)
        standing = json.loads(text.split("WHERE YOU STAND\n", 1)[1].split("\n\nTHE EPISODES YOU HAVE BUILT", 1)[0])
        entry = standing["episodes"][NAME]
        # The run's credit came in its first two goes; its last two goes, 80 of its 100 seconds, came after.
        # Of where the run stopped, only what a choice of the root turns on: the seconds it took and the share after its last gain.
        assert entry["last_run_ended"] == {"by": "its own stop", "seconds": 100.0, "after_last_gain": 0.8}
        assert standing["time_left"] == TIME["amount"] - 50.0
        assert entry["worth"]["designed"] == pytest.approx(0.5)
        refine_line = standing["ways"][yield_estimator.REFINE]["one_more"]
        if not refined:
            # Never refined, but its Episode has run: the refine way can be chosen, has not been tried, and is
            # expected to add the starting share of what is left to earn.
            assert "refined" not in entry and entry["worth"]["refined"] == 0.0
            fitted = yield_estimator.fit(root_view.as_of_now(context.summary["record"], 50.0), dict(yield_estimator.SETTINGS))
            assert refine_line["not_tried"] == root_view.NOT_TRIED
            assert refine_line["expected_gain"] == pytest.approx(yield_estimator.SETTINGS["first_share"] * fitted["left_to_earn"])
            continue
        # What came of the tuning is shown whole, as its report said it: what changed and what that does to the run.
        assert entry["refined"] == {"go": 4, "refine_for": WEIGHTS, "settings": REPORT["found"]["settings"], "credit": 0.85}
        assert entry["worth"]["refined"] == 0.85
        # Refined once, and that refine added credit: one more is expected to add something, from its own go.
        assert standing["ways"][yield_estimator.REFINE]["goes"] == 1 and refine_line["expected_gain"] > 0
        [ran] = [line for line in standing["tried"] if line.startswith("- run count_files:")]
        assert "once (go 3); count_files (needle): " in ran and ran.endswith("; added nothing")
        assert standing["last"]["commissioned"][0] == {
            "child": REFINE_CHILD,
            "request": {"episode": NAME, "refine_for": WEIGHTS},
            "refine": root_view.REFINE_STANDS.format(name=NAME),
        }


def test_what_the_refining_episode_says_is_relevant_about_the_episode_is_shown_with_its_evidence(tmp_path):
    broken = {"what": "the Episode is broken: its run failed", "evidence": "the test run of go 2: task.py raised"}
    report = {**REPORT, "found": {**REPORT["found"], "about_the_episode": [broken]}, "not_settled": {}}
    message = _run_message(_context(tmp_path, [NAMED, DESIGNED]))
    context = _context(tmp_path, [NAMED, DESIGNED, _ran(message), _refined(message, report)])
    text = root_view.view(context.summary, context.children, 50.0, None, tmp_path / "saved").under(None)
    standing = json.loads(text.split("WHERE YOU STAND\n", 1)[1].split("\n\nTHE EPISODES YOU HAVE BUILT", 1)[0])
    assert standing["episodes"][NAME]["refined"]["about_the_episode"] == [f"{broken['what']}: {broken['evidence']}"]
