"""How measurements register in the root's credit by themselves: a built Episode once connected, and the root's own
commands that name what they measure.

The built-Episode cases build the root's summary from outcomes made with the root's own admitter, its own carrying out
of connect, ``msg_to_child`` and ``read_from_child``, a real built folder (the example ``share_with_needs`` of the
checks' tests) standing in the directory where built folders are kept; only ``children`` is made up. The carry_out
cases run the real root through the real runner, with a scripted model and real commands (the planner's ``root``).

The contracts: a built Episode's traced task scores move no credit until the root connects it to their measure, and
from then on they count, those its earlier runs brought included, and a later run's count with no further step; until
then the root is shown each score it would register, with its run, and how each run ended. A connected Episode's run
that fails, or whose report holds no traced score for a connected measure, registers nothing for it, and the root is
shown why. A carry_out that names a measure registers, on its own go, the number its command worked out and printed on
a line holding {"measure", "value"}; one that names none registers nothing, and a number written in the command's own
text, or a measure named and not printed, registers nothing with why. Connect is refused for an Episode the root did
not build and for a measure not its own or held by the judge. An enter of the same go and measure as a registered
score stands in its place, counted once.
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
from gpal.episodic_workflow.root import task_view as root_view
from gpal.episodic_workflow.root.messages.internal_summary import internal_summary
from gpal.episodic_workflow.root.messages.msg_to_child import msg_to_child
from gpal.episodic_workflow.root.messages.read_from_child import read_from_child
from gpal.episodic_workflow.root.task_admit import _admitter
from gpal.episodic_workflow.root.task_view import _built, _GoContext
from tests.gpal.test_root_planner import NAMED as PLANNER_NAMED
from tests.gpal.test_root_planner import _carry_out, _enter, root  # noqa: F401  (the planner's fixture)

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
HELD = {**MEASURE, "name": "files_judged", "meaning": "the share of the files the judge counts right", "held_by_judge": True}
JUDGE = {"who": "someone who knows which files hold it", "file": "answer.txt", "said": "inferred", "quoted_from_task": "Count the files"}
NAMED = {"choice": "name_measures", "measures": [MEASURE, HELD], "judge": JUDGE, "truths": [], "at": 0.0, "started": 0.0}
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
# The goes of a run as the system hands them, which the root reads only for where the run stopped.
GOES = [{"go": 1, "outcome": {}, "calls": [], "seconds": 10.0, "credit_before": 0.0, "credit_after": 1.0, "fit": {}, "stop": True}]
FAILED = "The run of count_files failed in task.py: line 3 raised ValueError: no files"


class Children:
    """What the system tells a go of its children: the built folders kept in ``folder``."""

    def __init__(self, folder):
        self.folder = str(folder)

    def names(self):
        return sorted(path.name for path in Path(self.folder).iterdir() if path.is_dir())


def _context(tmp_path, outcomes):
    folder = tmp_path / "built"
    if not folder.exists():
        shutil.copytree(EXAMPLE, folder / NAME, ignore=shutil.ignore_patterns("__pycache__"))
    summary, children = internal_summary({"task": TASK}, outcomes), Children(folder)
    return _GoContext(summary, {}, children, _built(summary, children), 30.0)


def _report(value):
    """A report whose share is a task score traced to the command that printed it."""

    shown_by = {"command": "python3 count.py", "line": f"share of files: {value}"}
    return {"found": {"share": {"measure": "share", "value": value, "go": 1, "shown_by": shown_by}}, "not_settled": {}, "needs": []}


def _ran(tmp_path, outcomes, report=None, failed=None):
    """A run go of the built Episode as the root records it: the message its run choice sends, and what the root took
    from the report, or the plain words of a failed run."""

    context = _context(tmp_path, outcomes)
    chosen = _admitter(context)({"choice": "run", "runs": [RUN_ENTRY]})
    message = msg_to_child(NAME, context.summary, chosen["commission"][0]["request"])
    entry = {"child": NAME, "request": message}
    if failed is not None:
        entry["failed"] = failed
    else:
        entry["taken"] = read_from_child(NAME, report, copy.deepcopy(context.summary), GOES)
    return {"choice": "run", "runs": [RUN_ENTRY], "commissioned": [entry], "at": 20.0, "started": 0.0}


def _connected(tmp_path, outcomes, measures=("share",)):
    """A connect go, admitted by the root's own admitter and carried out by its own task."""

    context = _context(tmp_path, outcomes)
    chosen = _admitter(context)({"choice": "connect", "episode": NAME, "measures": list(measures)})
    return {**asyncio.run(root_task.CARRY["connect"](chosen, context)), "at": 25.0, "started": 0.0}


def _standing(tmp_path, outcomes):
    """WHERE YOU STAND, as the root is shown it at the next go."""

    context = _context(tmp_path, outcomes)
    text = root_view.view(context.summary, context.children, 50.0, None, tmp_path / "saved").under(None)
    return json.loads(text.split("WHERE YOU STAND\n", 1)[1].split("\n\nTHE EPISODES YOU HAVE BUILT", 1)[0])


def _shares(summary):
    return [(row["value"], row["run"]) for row in summary["rows"] if row.get("episode") == NAME]


# -- a built Episode --------------------------------------------------------------------------------------------------


def test_a_built_episodes_traced_scores_move_no_credit_until_it_is_connected_and_then_count_its_earlier_runs_too(tmp_path):
    outcomes = [NAMED, DESIGNED]
    outcomes.append(_ran(tmp_path, outcomes, _report(0.5)))
    outcomes.append(_ran(tmp_path, outcomes, _report(0.75)))
    before = _context(tmp_path, outcomes).summary

    # Two runs brought a traced share each; neither moves the measure's part of the credit, and both are kept.
    assert _shares(before) == [] and before["measures_held"] == _context(tmp_path, outcomes[:2]).summary["measures_held"]
    assert [(row["value"], row["run"]) for row in before["not_connected"]] == [(0.5, 1), (0.75, 2)]
    shown = _standing(tmp_path, outcomes)["episodes"][NAME]
    assert shown["not_connected"] == {"share": ["0.5 (run 1)", "0.75 (run 2)"]} and "connected" not in shown
    assert shown["runs_ended"] == ["run 1 (go 3): its own stop", "run 2 (go 4): its own stop"]

    # Connected, both count from that go on, the earlier run's included.
    outcomes.append(_connected(tmp_path, outcomes))
    after = _context(tmp_path, outcomes).summary
    assert _shares(after) == [(0.5, 1), (0.75, 2)] and after["not_connected"] == []
    assert after["measures_held"] > before["measures_held"]
    assert len(outcomes[-1]["registered_now"]) == 2
    shown = _standing(tmp_path, outcomes)["episodes"][NAME]
    assert shown["connected"] == ["share"] and "not_connected" not in shown

    # A later run's share counts with no further step.
    outcomes.append(_ran(tmp_path, outcomes, _report(0.9)))
    assert _shares(_context(tmp_path, outcomes).summary) == [(0.5, 1), (0.75, 2), (0.9, 3)]


def test_a_connected_episodes_run_that_fails_or_brings_no_traced_score_registers_nothing_and_the_root_is_shown_why(tmp_path):
    outcomes = [NAMED, DESIGNED]
    outcomes.append(_connected(tmp_path, outcomes))
    held = _context(tmp_path, outcomes).summary["measures_held"]

    outcomes.append(_ran(tmp_path, outcomes, failed=FAILED))
    assert _context(tmp_path, outcomes).summary["measures_held"] == held
    last = _standing(tmp_path, outcomes)["episodes"][NAME]["last_run"]
    assert last["registered_nothing"] == {"share": root_view.FAILED_REGISTERS_NOTHING}

    outcomes.append(_ran(tmp_path, outcomes, {"found": {}, "not_settled": {"share": "no file could be read"}, "needs": []}))
    assert _context(tmp_path, outcomes).summary["measures_held"] == held
    last = _standing(tmp_path, outcomes)["episodes"][NAME]["last_run"]
    assert last["registered_nothing"] == {"share": root_view.NO_SCORE_REGISTERS_NOTHING}

    # A run that brings one registers it, and nothing is said of what it registered.
    outcomes.append(_ran(tmp_path, outcomes, _report(0.5)))
    assert _context(tmp_path, outcomes).summary["measures_held"] > held
    assert "registered_nothing" not in _standing(tmp_path, outcomes)["episodes"][NAME]["last_run"]


REFUSED_CONNECTS = {
    "an Episode not built": ({"episode": "never_built", "measures": ["share"]}, "episode", NAME),
    "a measure not the root's": ({"episode": NAME, "measures": ["speed"]}, "measures", "share"),
    "a measure held by the judge": ({"episode": NAME, "measures": ["files_judged"]}, "measures", "files_judged"),
    "no measure": ({"episode": NAME, "measures": []}, "measures", "share"),
}


@pytest.mark.parametrize("case", sorted(REFUSED_CONNECTS))
def test_connect_is_refused_for_an_episode_not_built_or_a_measure_not_the_roots_and_says_what_would_be_admitted(tmp_path, case):
    given, where, named = REFUSED_CONNECTS[case]
    context = _context(tmp_path, [NAMED, DESIGNED])
    with pytest.raises(Rejection) as refused:
        _admitter(context)({"choice": "connect", **given})
    assert refused.value.where == where and named in refused.value.detail
    # A carry_out naming a measure the root may not register is refused the same way.
    if where == "measures" and given["measures"]:
        with pytest.raises(Rejection):
            _admitter(context)({"choice": "carry_out", "command": "ls", "measures": given["measures"]})


# -- the root's own commands ------------------------------------------------------------------------------------------

MEASURED = "error_on_heldout"
# A command that works the error out and prints it on a line holding {"measure", "value"}, with another key beside.
WORKS_IT_OUT = f"""python3 -c 'import json; print("fitting"); print(json.dumps({{"measure": "{MEASURED}", "value": 23/100, "folds": 5}}))'"""
# A command whose line stands whole in its own text: written there, not worked out.
ECHOES_IT = f"""echo '{{"measure": "{MEASURED}", "value": 0.31}}'"""
PRINTS_NO_LINE = "python3 -c 'print(2 + 2)'"


def _planner_summary(outcomes):
    return internal_summary({"task": "t"}, outcomes)


def test_a_carry_out_naming_a_measure_registers_what_its_command_worked_out_on_that_go_and_nothing_else_does(root):
    root.run(
        [
            PLANNER_NAMED,
            _carry_out(WORKS_IT_OUT, measures=[MEASURED]),
            _carry_out(WORKS_IT_OUT),
            _carry_out(ECHOES_IT, measures=[MEASURED]),
            _carry_out(PRINTS_NO_LINE, measures=[MEASURED]),
        ]
    )
    outcomes = root.outcomes()
    held = [_planner_summary(outcomes[:count])["measures_held"] for count in range(1, len(outcomes) + 1)]

    # Named, the worked-out number registers on its own go, with no enter.
    [row] = outcomes[1]["rows"]
    assert (row["measure"], row["value"], row["go"], row["way"]) == (MEASURED, 0.23, 2, "calculated")
    assert outcomes[1]["not_registered"] == [] and held[1] > held[0]
    assert [(row["value"], row["go"]) for row in _planner_summary(outcomes[:2])["rows"]] == [(0.23, 2)]
    # Not named, the same line registers nothing.
    assert "rows" not in outcomes[2] and held[2] == held[1]
    # Written in the command's own text, or not printed, nothing registers, and the go says why.
    assert outcomes[3]["rows"] == [] and held[3] == held[2]
    [written] = outcomes[3]["not_registered"]
    assert written["measure"] == MEASURED and "stands whole in its own text" in written["why"]
    assert outcomes[4]["rows"] == [] and held[4] == held[3]
    assert outcomes[4]["not_registered"] == [{"measure": MEASURED, "why": root_task.NOT_PRINTED.format(name=MEASURED)}]


# A command that prints a line for the measure after each fold and one for the mean last.
PRINTS_FOLDS_THEN_MEAN = (
    "python3 -c 'import json; "
    f"[print(json.dumps({{\"measure\": \"{MEASURED}\", \"value\": v / 100}})) for v in (21, 25)]; "
    f"print(json.dumps({{\"measure\": \"{MEASURED}\", \"value\": 46 / 200}}))'"
)


def test_of_several_lines_for_one_measure_the_last_registers_and_each_earlier_one_is_listed_with_why(root):
    root.run([PLANNER_NAMED, _carry_out(PRINTS_FOLDS_THEN_MEAN, measures=[MEASURED])])
    outcome = root.outcomes()[1]

    assert [row["value"] for row in outcome["rows"]] == [0.23]
    assert [(entry["value"], entry["why"]) for entry in outcome["not_registered"]] == [
        (0.21, root_task.LATER_LINE.format(name=MEASURED)),
        (0.25, root_task.LATER_LINE.format(name=MEASURED)),
    ]


def test_an_enter_of_the_same_go_and_measure_as_a_registered_score_stands_in_its_place_counted_once(root):
    root.run([PLANNER_NAMED, _carry_out(WORKS_IT_OUT, measures=[MEASURED]), _enter(2, [{"measure": MEASURED, "value": 0.23}])])
    outcomes = root.outcomes()
    registered, entered = _planner_summary(outcomes[:2]), _planner_summary(outcomes)

    assert [(row["value"], row["go"]) for row in entered["rows"]] == [(0.23, 2)]
    assert entered["brought_by"]["rows"] == [3]
    assert entered["measures_held"] == registered["measures_held"]
    # The registered score is still where its go put it.
    assert [row["value"] for row in outcomes[1]["rows"]] == [0.23]
