"""The worked example in the library's examples place: a parent Episode and its child.

The designing Episode's words show excerpts of these files, and a lookup hands a designer the files themselves, so
what they do is what a designer learns. The contracts: both folders load; the child's report holds the lines found,
themselves, and one word when nothing was found, the same word however many goes the run made, and it tells a run
that could not look and a run that did not look from both; what the child tried stays in its summary and is not in
its report; the parent takes one word for a child's whole run, earns credit from what the runs brought and nothing
from a second run where one has come out, and reports one entry for each folder; and the stop rule lets a run that
is gaining go on, ends one that is not, and stops at the target.
"""

from __future__ import annotations

import asyncio
import copy

import pytest

from gpal.episodic_workflow.episode_support import example_lookup, folder_tests, tells_apart
from gpal.episodic_workflow.episode_support.model_asking import Rejection
from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK, FOUND, NOT_LOOKED, NOTHING_THERE, OUTCOME_WORDS
from gpal.episodic_workflow.episode_support.scripted_goes import scripted_goes
from method_loop.episode_folder import load, problems

PARENT = example_lookup.EXAMPLES / "why_jobs_fail"
CHILD = PARENT / "failure_in_logs"
LINES = ["jobs/run3.log:41:TimeoutError: no reply after 300 s", "jobs/run9.log:7:Killed: out of memory"]
TO_CHILD = {
    "settle": "which lines of the logs in jobs say why the nightly import jobs fail",
    "for": "choosing where to look next",
    "asked": ["cause"],
    "given": {"folder": "jobs"},
}


@pytest.fixture(scope="module")
def child():
    return load(CHILD)


@pytest.fixture(scope="module")
def parent():
    return load(PARENT)


def _report(folder, message, **scripted):
    """The report the folder makes of a scripted run, and its last summary."""

    made = asyncio.run(scripted_goes(folder, copy.deepcopy(message), **scripted))
    given = folder.parts["read_from_parent"].read_from_parent(copy.deepcopy(message))
    summary = folder.parts["internal_summary"].internal_summary(given, [go["outcome"] for go in made["goes"]])
    return folder.parts["final_to_parent"].final_to_parent(summary, message["asked"]), summary


def test_both_folders_load_and_read_clean():
    for folder in (PARENT, CHILD):
        assert problems(folder) == []
        assert asyncio.run(folder_tests.tests_after_change(folder, TO_CHILD if folder == CHILD else None, None))["levels"]["static"] == 1.0


def test_the_childs_report_holds_the_lines_found_themselves_and_nothing_of_what_it_tried(child):
    report, summary = _report(child, TO_CHILD, planted=LINES, first_half=True)

    assert sorted(report["found"]["cause"]) == sorted(LINES) and report["not_settled"] == {}
    # What it tried stays in its summary, for its next go, and does not go up.
    assert summary["tried"] and all(entry["what"] not in str(report) for entry in summary["tried"])


def test_a_run_that_found_nothing_sends_one_word_however_many_goes_it_made(child):
    few, _ = _report(child, TO_CHILD, goes=3, empty=True)
    many, _ = _report(child, TO_CHILD, goes=8, empty=True)

    assert few == many and few["found"] == {"cause": NOTHING_THERE}


def test_could_not_look_and_not_looked_are_told_from_nothing_there_and_from_each_other(child):
    failed, _ = _report(child, TO_CHILD, failing=True)
    none_made, _ = _report(child, TO_CHILD, goes=0)

    assert failed["found"] == {} and failed["not_settled"]["cause"].startswith(COULD_NOT_LOOK) and failed["needs"]
    assert none_made["found"] == {} and none_made["not_settled"]["cause"].startswith(NOT_LOOKED)


def test_the_child_meets_every_pair_of_reports(child):
    results = asyncio.run(folder_tests.tests_after_change(CHILD, TO_CHILD, None))["results"]

    assert {name: results[name]["share"] for name in tells_apart.PAIRS} == dict.fromkeys(tells_apart.PAIRS, 1.0)


def test_the_childs_form_and_its_check_agree_on_the_words_and_the_line(child):
    task = child.parts["task"]
    answer = {"why": "an error would say so", "pattern": "Error", "lines_shown": FOUND, "line": LINES[0]}
    listed = task.FORM["properties"]["lines_shown"]["enum"]

    assert task.admit(dict(answer))["line"] == LINES[0]
    # The form lists exactly the words the check admits, and they are outcome words: found among them.
    assert FOUND in listed and set(listed) <= set(OUTCOME_WORDS)
    for word in [*OUTCOME_WORDS, "perhaps"]:
        if word in listed:
            assert task.admit({**answer, "lines_shown": word})["lines_shown"] == word
        else:
            with pytest.raises(Rejection) as other_word:
                task.admit({**answer, "lines_shown": word})
            assert other_word.value.where == "lines_shown" and all(each in other_word.value.detail for each in listed)
    with pytest.raises(Rejection) as no_line:
        task.admit({key: value for key, value in answer.items() if key != "line"})
    assert no_line.value.where == "line"


def _commissioned(folder, taken=None, failed=None):
    entry = {"child": "failure_in_logs", "request": {"folder": folder}}
    return {"started": 0.0, "ended": 1.0, "why": "next", "commissioned": [entry | ({"failed": failed} if failed else {"taken": taken})]}


def test_the_parent_takes_one_word_for_a_childs_whole_run_and_its_credit_reads_what_the_runs_brought(parent):
    read = parent.parts["read_from_child"].read_from_child
    given = {"settle": "why the jobs fail", "for": "fixing them", "folders": ["jobs", "jobs/archive"]}
    nothing = read("failure_in_logs", {"found": {"cause": NOTHING_THERE}, "not_settled": {}, "needs": []}, {}, [])
    found = read("failure_in_logs", {"found": {"cause": LINES}, "not_settled": {}, "needs": []}, {}, [])
    failed = read("failure_in_logs", {"found": {}, "not_settled": {"cause": f"{COULD_NOT_LOOK}: no such folder"}, "needs": []}, {}, [])

    assert nothing == {"outcome": NOTHING_THERE} and found == {"outcome": FOUND, "holds": LINES}
    assert failed == {"outcome": COULD_NOT_LOOK, "holds": "no such folder"}
    summary, credit = parent.parts["internal_summary"].internal_summary, parent.parts["credit"].credit
    once = [_commissioned("jobs", nothing)]
    # A second run where one has come out earns nothing; a run that brought the lines settles it.
    assert 0 < credit(summary(given, once)) == credit(summary(given, once * 2)) < credit(summary(given, once + [_commissioned("jobs/archive", found)])) == 1.0


def test_the_parents_report_holds_one_entry_for_each_folder_never_one_for_each_run(parent):
    given = {"settle": "why the jobs fail", "for": "fixing them", "folders": ["jobs", "jobs/archive", "jobs/old"]}
    outcomes = [_commissioned("jobs", {"outcome": NOTHING_THERE})] * 3 + [_commissioned("jobs/old", failed="the run failed: no such folder")]
    summary = parent.parts["internal_summary"].internal_summary(given, outcomes)
    report = parent.parts["final_to_parent"].final_to_parent(summary, ["cause", "folders"])

    assert [(entry["what"], entry["outcome"]) for entry in report["found"]["folders"]] == [
        ("jobs", NOTHING_THERE),
        ("jobs/archive", NOT_LOOKED),
        ("jobs/old", COULD_NOT_LOOK),
    ]
    # A folder not looked in and one that could not be looked in settle nothing, and the reason names both.
    assert "cause" not in report["found"] and NOT_LOOKED in report["not_settled"]["cause"] and COULD_NOT_LOOK in report["not_settled"]["cause"]


def _record(credits, seconds=30.0):
    """A record as the runner hands it to fit: each go's credits and the seconds it took, beside an outcome that holds
    no time."""
    return [
        {"go": go + 1, "credit_before": before, "credit_after": after, "outcome": {}, "seconds": seconds}
        for go, (before, after) in enumerate(zip(credits, credits[1:]))
    ]


def _stops_at(estimator, credits):
    for count in range(1, len(credits)):
        fitted = estimator.fit(_record(credits[: count + 1]), dict(estimator.SETTINGS))
        if fitted["fitted"] and estimator.should_stop(fitted, dict(estimator.SETTINGS)):
            return count
    return None


@pytest.mark.parametrize("folder", ["child", "parent"])
def test_the_stop_rule_lets_a_gaining_run_go_on_ends_a_flat_one_and_stops_at_the_target(folder, request):
    estimator = request.getfixturevalue(folder).parts["yield_estimator"]
    gaining = [0.1 * step for step in range(8)]

    assert _stops_at(estimator, gaining) is None
    flat = _stops_at(estimator, [0.0] * 40)
    assert flat is not None and flat > 3
    assert _stops_at(estimator, [0.0, 0.25, 0.375, estimator.TARGET]) == 3
