"""What the root is shown of how a built Episode's last run ended, beside the time left.

The case builds the root's summary from made-up outcomes with its own ``internal_summary``, makes the run's message
with the root's own admitter and ``msg_to_child``, and reads the run's goes with the root's own ``read_from_child``,
a real built folder (the example ``share_with_needs`` of the checks' tests) standing in the directory where built
folders are kept. Only ``children``, what the system tells a go of its children, is made up.

The contract: for a built Episode that has run, the root is shown how that run ended and the two figures its next
choice turns on, the seconds the run took and the share of them after its credit last rose, worked out from the
run's goes; beside them the time the task still allows, and what the Episode's design is worth to the credit.
"""

from __future__ import annotations

import copy
import json
import shutil
from pathlib import Path

import pytest

from gpal.episodic_workflow.root import task_view as root_view
from gpal.episodic_workflow.root.messages.internal_summary import internal_summary
from gpal.episodic_workflow.root.messages.msg_to_child import msg_to_child
from gpal.episodic_workflow.root.messages.read_from_child import read_from_child
from gpal.episodic_workflow.root.task_admit import _admitter
from gpal.episodic_workflow.root.task_view import _built, _GoContext

TASK = "Count the files that hold the word. The result is judged on the share of files holding it. You have 2 hours."
EXAMPLE = Path(__file__).parent / "episode_support" / "episode_folders" / "share_with_needs"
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
# The goes of a run as the system hands them: credit came in the first two goes, and the last two, 80 of its 100
# seconds, gained nothing.
GOES = [
    {"go": go, "outcome": {}, "calls": [], "seconds": seconds, "credit_before": before, "credit_after": after, "fit": {}, "stop": go == 4}
    for go, seconds, before, after in ((1, 10.0, 0.0, 1.0), (2, 10.0, 1.0, 2.0), (3, 30.0, 2.0, 2.0), (4, 50.0, 2.0, 2.0))
]


class Children:
    """What the system tells a go of its children: the built folders kept in ``folder``, and no ended run."""

    def __init__(self, folder):
        self.folder = str(folder)

    def names(self):
        return sorted(path.name for path in Path(self.folder).iterdir() if path.is_dir())

    def goes(self, name):
        raise LookupError(name)

    def last_run(self, name):
        return None


def _summary(outcomes):
    return internal_summary({"task": TASK}, outcomes)


def _context(tmp_path, outcomes):
    folder = tmp_path / "built"
    if not folder.exists():
        shutil.copytree(EXAMPLE, folder / NAME, ignore=shutil.ignore_patterns("__pycache__"))
    summary, children = _summary(outcomes), Children(folder)
    return _GoContext(summary, {}, children, _built(summary, children), 30.0)


def _ran(tmp_path):
    """A run go of the built Episode, as the root records it after the system ran it with the message a run choice
    of RUN_ENTRY sends."""

    context = _context(tmp_path, [NAMED, DESIGNED])
    chosen = _admitter(context)({"choice": "run", "runs": [RUN_ENTRY]})
    message = msg_to_child(NAME, context.summary, chosen["commission"][0]["request"])
    taken = read_from_child(NAME, {"found": {}, "not_settled": {"share": "not counted"}, "needs": []}, copy.deepcopy(context.summary), GOES)
    return {"choice": "run", "runs": [RUN_ENTRY], "commissioned": [{"child": NAME, "request": message, "taken": taken}], "at": 20.0, "started": 0.0}


def test_the_root_is_shown_how_a_built_episodes_last_run_ended_beside_the_time_left(tmp_path):
    context = _context(tmp_path, [NAMED, DESIGNED, _ran(tmp_path)])
    text = root_view.view(context.summary, context.children, 50.0, None, tmp_path / "saved").under(None)
    standing = json.loads(text.split("WHERE YOU STAND\n", 1)[1].split("\n\nTHE EPISODES YOU HAVE BUILT", 1)[0])
    entry = standing["episodes"][NAME]
    # Of where the run stopped, only what a choice of the root turns on: the seconds its goes took and the share of
    # them after its last gain, both worked out from the goes.
    seconds = sum(go["seconds"] for go in GOES)
    after = sum(go["seconds"] for go in GOES if go["go"] > 2) / seconds
    assert entry["last_run_ended"] == {"by": "its own stop", "seconds": seconds, "after_last_gain": pytest.approx(after)}
    assert standing["time_left"] == TIME["amount"] - 50.0
    assert entry["worth"]["designed"] == pytest.approx(0.5)
    [ran] = [line for line in standing["tried"] if line.startswith(f"- run {NAME}:")]
    assert "once (go 3); count_files (needle): " in ran and ran.endswith("; added nothing")
