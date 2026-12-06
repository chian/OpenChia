"""Behaviour of the root Episode's credit and of its reading of a built Episode's report.

The claims, rows, reports and goes here are made up. The contracts: a number
traced to what a command printed raises the credit and one only written does
not; a row from the root's own carry_out counts as a result like any other; a
result counts toward knowing whichever way it came out; a second run adds less
than the first and a second number of the same run adds nothing to knowing;
the target is as far as moving goes; the credit stays within twice the sum of
the weights.
"""

from __future__ import annotations

import math

import pytest

from gpal.episodic_workflow.root import credit as root_credit
from gpal.episodic_workflow.root.messages import internal_summary as root_summary
from gpal.episodic_workflow.root.messages import read_from_child as root_read

TASK = "The work is judged on accuracy on the held-out cases and on the seconds one run takes."


def _claim(name="accuracy", better="higher", without_work=0.5, target=0.9, weight=1.0):
    return {
        "name": name,
        "meaning": f"the {name} of the result",
        "better": better,
        "without_work": without_work,
        "target": target,
        "change_that_matters": 0.01,
        "weight": weight,
        "quoted_from_task": "accuracy on the held-out cases",
    }


def _row(value, run=1, claim="accuracy", episode="built", go=0, command=0):
    return {"claim": claim, "value": value, "episode": episode, "run": run, "go": go, "command": command}


def _held(claims, rows):
    return root_credit.credit({"task": TASK, "claims": claims, "rows": rows})


def test_no_rows_hold_nothing():
    assert _held([_claim()], []) == 0


def test_a_traced_row_raises_the_credit():
    assert _held([_claim()], [_row(0.7)]) > _held([_claim()], [])


def test_a_row_from_the_roots_own_carry_out_counts_as_a_result():
    claim = _claim()
    own = _held([claim], [_row(0.7, episode="root", run=1)])
    built = _held([claim], [_row(0.7, episode="built", run=1)])
    assert own > 0
    assert own == pytest.approx(built)


def test_the_roots_own_run_and_a_built_episodes_run_are_different_runs():
    claim = _claim()
    built_only = _held([claim], [_row(0.7, episode="built", run=1)])
    both = _held([claim], [_row(0.7, episode="built", run=1), _row(0.7, episode="root", run=1)])
    assert both > built_only


def test_a_result_that_came_out_badly_adds_as_much_to_knowing_as_one_that_came_out_well():
    claim = _claim()
    bad = _held([claim], [_row(0.5)])
    worse_than_nothing = _held([claim], [_row(0.3)])
    good = _held([claim], [_row(0.9)])
    knowing_of_one_run = 1 - 1 / math.sqrt(2)
    assert bad > 0
    assert bad == pytest.approx(worse_than_nothing)
    assert bad == pytest.approx(knowing_of_one_run)
    assert good - bad == pytest.approx(1.0)


def test_a_second_run_adds_less_than_the_first():
    claim = _claim()
    none = _held([claim], [])
    one = _held([claim], [_row(0.7, run=1)])
    two = _held([claim], [_row(0.7, run=1), _row(0.7, run=2)])
    assert two > one
    assert two - one < one - none


def test_a_second_number_from_the_same_run_adds_nothing_to_knowing():
    claim = _claim()
    one = _held([claim], [_row(0.7, run=1, command=0)])
    two = _held([claim], [_row(0.7, run=1, command=0), _row(0.6, run=1, command=1)])
    assert two == pytest.approx(one)


def test_runs_of_different_built_episodes_are_different_runs():
    claim = _claim()
    same_episode = _held([claim], [_row(0.7, episode="a", run=1)])
    two_episodes = _held([claim], [_row(0.7, episode="a", run=1), _row(0.7, episode="b", run=1)])
    assert two_episodes > same_episode


def test_a_value_past_the_target_moves_as_far_as_the_target():
    claim = _claim()
    at_target = _held([claim], [_row(0.9)])
    past = _held([claim], [_row(0.99)])
    assert past == pytest.approx(at_target)


def test_past_the_target_for_a_claim_where_lower_is_better():
    claim = _claim("seconds", better="lower", without_work=100.0, target=20.0)
    at_target = _held([claim], [_row(20.0, claim="seconds")])
    past = _held([claim], [_row(5.0, claim="seconds")])
    halfway = _held([claim], [_row(60.0, claim="seconds")])
    assert past == pytest.approx(at_target)
    assert halfway < at_target


def test_moving_is_the_furthest_row_not_the_latest():
    claim = _claim()
    furthest_first = _held([claim], [_row(0.8, run=1), _row(0.6, run=2)])
    furthest_last = _held([claim], [_row(0.6, run=1), _row(0.8, run=2)])
    assert furthest_first == pytest.approx(furthest_last)


def test_the_credit_never_exceeds_twice_the_sum_of_the_weights():
    claims = [_claim(weight=3.0), _claim("seconds", better="lower", without_work=100.0, target=20.0, weight=0.5)]
    rows = [_row(0.99, run=run, episode=f"e{run}") for run in range(1, 60)]
    rows += [_row(1.0, run=run, claim="seconds", episode=f"e{run}") for run in range(1, 60)]
    held = _held(claims, rows)
    assert held <= 2 * (3.0 + 0.5)
    assert held > 0.9 * 2 * (3.0 + 0.5)


def test_each_claim_counts_by_its_weight():
    light = _held([_claim(weight=1.0)], [_row(0.7)])
    heavy = _held([_claim(weight=4.0)], [_row(0.7)])
    assert heavy == pytest.approx(4 * light)


# Reading a built Episode's report: only a number the command it names printed becomes a row.

CLAIM = _claim()


def _commissioned(child, request, taken):
    return {"child": child, "request": request, "taken": taken}


def _summary_after(*runs):
    """The root's summary after it named its claim, had "built" designed, and commissioned it once for each of ``runs`` (its rows)."""

    named = {"choice": "name_claims", "why": "named", "claims": [CLAIM]}
    designed = {
        "choice": "design",
        "why": "built",
        "commissioned": [
            _commissioned("design_child", {"name": "built"}, {"found": {"episode": "built", "checks": {}}, "not_settled": {}, "needs": []})
        ],
    }
    ran = [
        {
            "choice": "run",
            "why": "ran",
            "commissioned": [
                _commissioned("built", {}, {"found": {}, "not_settled": {}, "needs": [], "rows": list(rows), "written": []})
            ],
        }
        for rows in runs
    ]
    return root_summary.internal_summary({"task": TASK}, [named, designed, *ran])


def _goes(output="accuracy: 0.8123\n", command="python evaluate.py"):
    return [{"commands": [{"command": command, "output": output, "exit_code": 0}]}]


def _report(**found):
    return {"found": found, "not_settled": {}, "needs": []}


def _piece(value, go=0, command=0):
    return {"claim": "accuracy", "value": value, "go": go, "command": command}


def test_a_number_the_named_command_printed_becomes_a_row_and_is_not_listed_as_written():
    read = root_read.read_from_child("built", _report(measured=_piece(0.8123)), _summary_after(), _goes())
    assert [row["value"] for row in read["rows"]] == [0.8123]
    row = read["rows"][0]
    assert (row["claim"], row["episode"], row["go"], row["command"]) == ("accuracy", "built", 0, 0)
    assert row["printed_by"] == "python evaluate.py"
    assert read["written"] == []


def test_a_row_is_stamped_with_that_episodes_count_of_runs_this_one_included():
    first = root_read.read_from_child("built", _report(measured=_piece(0.8123)), _summary_after(), _goes())
    second_summary = _summary_after([{**first["rows"][0]}])
    second = root_read.read_from_child("built", _report(measured=_piece(0.8123)), second_summary, _goes())
    assert (first["rows"][0]["run"], second["rows"][0]["run"]) == (1, 2)


def test_a_number_only_written_in_the_report_is_listed_and_raises_no_credit():
    read = root_read.read_from_child("built", _report(measured=_piece(0.8765)), _summary_after(), _goes())
    assert read["rows"] == []
    assert [entry["value"] for entry in read["written"]] == [0.8765]
    assert _held([CLAIM], read["rows"]) == _held([CLAIM], [])


def test_a_number_the_command_printed_raises_the_credit_and_the_same_number_it_only_echoed_does_not():
    printed = root_read.read_from_child("built", _report(measured=_piece(0.8123)), _summary_after(), _goes())
    echoed = root_read.read_from_child(
        "built", _report(measured=_piece(0.8123)), _summary_after(), _goes(output="0.8123\n", command="echo 0.8123")
    )
    assert echoed["rows"] == []
    assert _held([CLAIM], printed["rows"]) > _held([CLAIM], echoed["rows"])


def test_a_number_another_command_printed_does_not_count_for_the_command_named():
    goes = [
        {
            "commands": [
                {"command": "python other.py", "output": "accuracy: 0.8123\n", "exit_code": 0},
                {"command": "python evaluate.py", "output": "done\n", "exit_code": 0},
            ]
        }
    ]
    read = root_read.read_from_child("built", _report(measured=_piece(0.8123, go=0, command=1)), _summary_after(), goes)
    assert read["rows"] == []
    assert "command 1 of go 0" in read["written"][0]["why"]


def test_a_go_that_does_not_exist_is_written_with_why():
    read = root_read.read_from_child("built", _report(measured=_piece(0.8123, go=5)), _summary_after(), _goes())
    assert read["rows"] == []
    assert "no go 5" in read["written"][0]["why"]


def test_traced_and_written_numbers_of_one_report_are_separated():
    read = root_read.read_from_child(
        "built", _report(measured=_piece(0.8123), hoped=_piece(0.95)), _summary_after(), _goes()
    )
    assert [row["value"] for row in read["rows"]] == [0.8123]
    assert [entry["value"] for entry in read["written"]] == [0.95]
