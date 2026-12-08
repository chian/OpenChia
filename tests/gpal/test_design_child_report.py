"""The designing Episode's own messages: its report to the root, and its line for each go it made.

The root runs the folder, has it revised, or does the work itself. So a ready
folder and one that is not make different reports, the one that is not names
the part that fails, and the report is the same however many goes the design
took.
"""

from __future__ import annotations

import copy

from gpal.episodic_workflow.episode_support import folder_tests
from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK, NOT_LOOKED, NOTHING_THERE
from gpal.episodic_workflow.root.design_child.messages import final_to_parent as report
from gpal.episodic_workflow.root.design_child.messages.internal_summary import internal_summary
from gpal.episodic_workflow.root.messages.msg_to_child import DESIGN_ASKED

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


# -- from go to go: one line for each step, with what its tests newly show and the credit it added ---------------------


def _write(results, scripted):
    """A write's outcome cut to what the summary reads of it: the tests it triggered and the levels they give."""

    tests = {"results": results, "levels": {"static": 1.0, "scripted": scripted, "criteria": 0.0}, "by_file": {}}
    return {"did": "write", "file": "task.py", "error": None, "wrote": {"task.py": "x = 1\n"}, "loads": {}, "tests": tests}


READ = {"did": "read", "file": "task.py", "where": "folder", "read": {"found": True, "text": "x = 1"}}


def test_each_go_line_says_what_its_tests_newly_show_and_the_credit_it_added_and_a_step_that_added_none_says_so():
    first = _write({"carries": _entry(1.0), "reports": _entry(0.0, "messages/final_to_parent.py", "drops it")}, 0.5)
    fixed = _write({"carries": _entry(1.0), "reports": _entry(1.0)}, 1.0)
    broke = _write({"carries": _entry(0.0, "task.py", "lost"), "reports": _entry(1.0)}, 0.5)

    lines = internal_summary({}, [first, READ, fixed, broke])["goes"]

    # The first time, how many tests are met and which fail; a step that raised the credit says by how much.
    assert "tests met 1 of 2, failing: reports" in lines[0] and "credit +" in lines[0]
    # A step that changed nothing the credit reads says so.
    assert lines[1].startswith("go 2: read task.py") and lines[1].endswith("added no credit")
    # After that, only what the tests show that they did not before, by name.
    assert "newly met: reports" in lines[2] and "newly failing" not in lines[2] and "credit +" in lines[2]
    assert "newly failing: carries" in lines[3] and "newly met" not in lines[3] and "credit -" in lines[3]
