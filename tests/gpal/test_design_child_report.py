"""The designing Episode's own messages: its report to the root, and its entry for each thing it tried.

The root runs the folder, has it revised, or does the work itself. So a ready
folder and one that is not make different reports, the one that is not names
the part that fails, and the report is the same however many goes the design
took.
"""

from __future__ import annotations

import copy

import pytest

from gpal.episodic_workflow.episode_support import folder_tests
from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK, NOT_LOOKED, NOTHING_THERE
from gpal.episodic_workflow.root.design_child.messages import final_to_parent as report
from gpal.episodic_workflow.root.design_child.messages.internal_summary import internal_summary
from gpal.episodic_workflow.root.messages.msg_to_child import DESIGN_ASKED
from gpal.episodic_workflow.root.messages.read_from_child import design_held

HEAVY_TEST = next(name for name, test in folder_tests.TESTS.items() if test["worth"] >= report.HEAVY and test["level"] == "scripted")
LIGHT_TEST = next(name for name, test in folder_tests.TESTS.items() if test["worth"] < report.HEAVY and test["level"] == "scripted")


def _entry(share, file=None, sentence=None):
    return {"level": "scripted", "made": True, "kept": False, "needs": [], "share": share, "by_file": {file: sentence} if file else {}, "numbers": {}}


def _summary(results, real_run, goes=3):
    return {
        "given": {"name": "find_timeouts"},
        "files": {"task.py": {"loads": True, "text": "x = 1\n"}},
        "levels": {"static": 1.0, "scripted": 0.8, "real": None if real_run is None else 1.0, "criteria": 0.5},
        "tests": {"results": results},
        "real_run": real_run,
        "goes": [f"go {number}: write task.py" for number in range(1, goes + 1)],
    }


REAL = {"go": 3, "goes": 4, "ended_by": "yield_stop", "changes_since": 0, "results": {}}
MET = {HEAVY_TEST: _entry(1.0)}
FAILING = {HEAVY_TEST: _entry(0.0, "messages/final_to_parent.py", "its report drops what its goes return")}


def _reported(summary):
    return report.final_to_parent(summary, list(DESIGN_ASKED))


def test_a_ready_folder_and_one_that_is_not_make_different_reports_and_the_one_that_is_not_names_the_failing_part():
    ready, not_ready = _reported(_summary(MET, REAL)), _reported(_summary(FAILING, REAL))

    assert "ready" in ready["found"] and ready["not_settled"] == {}
    assert "ready" not in not_ready["found"]
    assert "messages/final_to_parent.py: its report drops what its goes return" in not_ready["not_settled"]["ready"]
    # Both hold every asked piece and nothing else.
    for made in (ready, not_ready):
        assert set(made["found"]) | set(made["not_settled"]) == set(DESIGN_ASKED)


def test_a_folder_no_real_go_was_made_of_is_not_ready_and_says_so_with_the_word_for_it():
    never = _reported(_summary(MET, None))
    changed = _reported(_summary(MET, {**REAL, "changes_since": 2}))
    failed = _reported(_summary(MET, {"go": 3, "failed": "the folder raised at its first go", "changes_since": 0}))

    assert never["not_settled"]["ready"].startswith(NOT_LOOKED)
    assert changed["not_settled"]["ready"].startswith(NOT_LOOKED) and changed != never
    assert failed["not_settled"]["ready"].startswith(COULD_NOT_LOOK) and "the folder raised at its first go" in failed["not_settled"]["ready"]


def test_a_design_that_wrote_no_file_reports_another_thing_than_a_folder_nobody_tried():
    written, nothing = _summary(MET, None), {**_summary({}, None), "files": {}}

    assert _reported(nothing)["not_settled"]["ready"].startswith(NOTHING_THERE)
    assert _reported(written)["not_settled"]["ready"].startswith(NOT_LOOKED)


def _checked_write(folder_loads):
    """A write that saved version 1 of the folder and was checked, cut to what the summary reads of it."""

    saved = {"version": 1, "id": "v1", "new": True, "from": None, "changed": {"said": "write goal.py", "files": {"goal.py": "new"}}, "files": ["goal.py"]}
    wrote = {"wrote": {"goal.py": "GOAL = 'Which runs time out?'\n"}, "loads": {"goal.py": True}}
    return {"did": "write", "file": "goal.py", "error": None, **wrote, "checks": {"folder_loads": folder_loads}, "sheets": {}, "saved": saved, "on_version": 1}


MISSING = "find_timeouts/task.py is missing; it must define go."


def test_a_folder_whose_last_load_check_failed_says_it_does_not_load_in_the_checks_words_where_the_root_keeps_it():
    """Regression: designs whose folder lacked task.py reported "no real go of it was made", as one that loads."""

    failed = {"passed": False, "seen": {"load_problems": [MISSING]}, "reason": f"The folder does not load: {MISSING}"}
    made = _reported(internal_summary({"name": "find_timeouts"}, [_checked_write(failed)]))

    assert MISSING in made["not_settled"]["ready"]
    assert MISSING in design_held(made)["not_ready"]


def test_a_folder_that_loads_and_was_never_run_is_told_apart_from_one_that_does_not_load():
    failed = {"passed": False, "seen": {"load_problems": [MISSING]}, "reason": f"The folder does not load: {MISSING}"}
    loads = {"passed": True, "seen": {"parts": ["goal"]}, "reason": "The folder loads."}
    broken, untried = (_reported(internal_summary({"name": "find_timeouts"}, [_checked_write(check)])) for check in (failed, loads))

    assert untried["not_settled"]["ready"].startswith(NOT_LOOKED) and MISSING not in untried["not_settled"]["ready"]
    assert broken["not_settled"]["ready"] != untried["not_settled"]["ready"]
    assert not broken["not_settled"]["ready"].startswith(NOT_LOOKED)


def test_a_light_test_that_fails_does_not_keep_a_folder_from_being_ready():
    light = {**MET, LIGHT_TEST: _entry(0.0, "task.py", "a light fault")}

    assert "ready" in _reported(_summary(light, REAL))["found"]


def test_at_most_the_stated_number_of_failing_parts_are_named_heaviest_first():
    by_worth = sorted((name for name, test in folder_tests.TESTS.items() if test["worth"] >= report.HEAVY), key=lambda name: folder_tests.TESTS[name]["worth"])
    results = {name: _entry(0.0, f"file_{number}.py", f"fault {number}") for number, name in enumerate(by_worth)}
    said = _reported(_summary(results, REAL))["not_settled"]["ready"]

    named = [number for number in range(len(by_worth)) if f"file_{number}.py: fault {number}" in said]
    heaviest = folder_tests.TESTS[by_worth[-1]]["worth"]
    assert len(named) == report.PARTS_SAID
    assert all(folder_tests.TESTS[by_worth[number]]["worth"] == heaviest for number in named)


def test_the_report_is_the_same_however_many_goes_the_design_took():
    few, many = _summary(FAILING, REAL, goes=3), _summary(copy.deepcopy(FAILING), dict(REAL), goes=30)

    assert _reported(few) == _reported(many)


# -- from go to go: one entry for each thing tried, with what its latest tests newly show and the credit it added ------


def _write(results, scripted, file="task.py"):
    """A write's outcome cut to what the summary reads of it: the tests it triggered and the levels they give."""

    tests = {"results": results, "levels": {"static": 1.0, "scripted": scripted, "criteria": 0.0}, "by_file": {}}
    return {"did": "write", "file": file, "error": None, "wrote": {file: "x = 1\n"}, "loads": {}, "tests": tests}


READ = {"did": "read", "file": "task.py", "where": "folder", "read": {"found": True, "text": "x = 1", "first_line": 1}}


def test_each_thing_tried_says_what_its_latest_tests_newly_show_and_the_credit_its_goes_added():
    first = _write({"carries": _entry(1.0), "reports": _entry(0.0, "messages/final_to_parent.py", "drops it")}, 0.5)
    fixed = _write({"carries": _entry(1.0), "reports": _entry(1.0)}, 1.0, file="credit.py")
    broke = _write({"carries": _entry(0.0, "task.py", "lost"), "reports": _entry(1.0)}, 0.5)
    outcomes = [first, READ, fixed, broke]

    summary = internal_summary({}, outcomes)
    tried = {entry["tried"]: entry for entry in summary["tried"]}

    # One entry for each thing, the one tried latest last; two writes of task.py are one entry tried twice.
    assert list(tried) == ["read task.py in the folder", "write credit.py", "write task.py"]
    assert tried["write task.py"]["times"] == 2 and tried["write credit.py"]["times"] == 1
    # Of the latest try, only what its tests show that they did not before, by name, and what still fails.
    assert "newly met: reports" in tried["write credit.py"]["came"] and "newly failing" not in tried["write credit.py"]["came"]
    assert "newly failing: carries" in tried["write task.py"]["came"] and "newly met" not in tried["write task.py"]["came"]
    # A read of a file of the folder, which is shown whole, adds nothing and keeps no copy.
    assert tried["read task.py in the folder"]["added"] == 0 and tried["read task.py in the folder"]["returned"] is None
    # What the entries added is all the credit moved, and each kind of step adds what its entries added.
    moved = summary["scoring"]["credit"] - internal_summary({}, [])["scoring"]["credit"]
    assert sum(entry["added"] for entry in summary["tried"]) == pytest.approx(moved)
    kinds = {kind["kind"]: kind for kind in summary["kinds"]}
    assert kinds["write"]["goes"] == 3 and kinds["read"]["goes"] == 1
    assert kinds["write"]["added"] == pytest.approx(tried["write task.py"]["added"] + tried["write credit.py"]["added"])
