"""Behaviour of where the root Episode stands, of what it takes from a child's rows, and of its report.

The outcomes, reports and goes here are made up, in the forms the root's go
records them. The contracts: what is left of a "uses" limit falls only by what
carried-out steps whose command exited 0 spent; what is left of the "seconds"
limit is its amount less the latest go's "at"; each way of learning is given
the goes of that way, the credit those goes added as the credit reads the
summary before and after each, and the seconds from the end of the observed go
before each to its own end, a go ending when the next begins, so a looking go
adds its time to the attempt it leads up to and to nothing else; the record
the summary holds is the stop rule's own, the estimator fitting it as it fits
the whole outcomes; a child's rows are calculated
unless they say simulated, and never observed; what the root takes from a
built Episode's report holds what it found and could not settle as it came; a child's row counts a small
count a long script of its worked out and printed, and a number its command
only repeated from its own text is written with a reason that says so and what
would count; a run recorded before limits,
truths and "at" existed still makes a summary and a report; the report offers
every piece it offered before and the new ones, each as the summary holds it.
"""

from __future__ import annotations

import pytest

from gpal.episodic_workflow.episode_support import printed_numbers
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from gpal.episodic_workflow.episode_support.statistical_tests import single_measurement
from gpal.episodic_workflow.root import credit as root_credit
from gpal.episodic_workflow.root import yield_estimator as root_estimator
from gpal.episodic_workflow.root.messages import final_to_parent as root_report
from gpal.episodic_workflow.root.messages import internal_summary as root_summary
from gpal.episodic_workflow.root.messages import read_from_child as root_read

TASK = (
    "The result is judged on accuracy on the held-out cases. Three submissions to the scorer are allowed, and the "
    "scorer prints the accuracy of each. The work must finish within one hour."
)
CLAIM = {
    "name": "accuracy",
    "meaning": "the accuracy of the chosen model on the held-out cases",
    "better": "higher",
    "without_work": 0.5,
    "target": 0.9,
    "change_that_matters": 0.01,
    "weight": 1.0,
    "quoted_from_task": "accuracy on the held-out cases",
}
SUBMISSIONS = {
    "name": "submissions",
    "what": "submissions to the scorer",
    "unit": "uses",
    "amount": 3,
    "quoted_from_task": "Three submissions to the scorer are allowed",
}
HOUR = {"name": "time", "what": "the time the work may take", "unit": "seconds", "amount": 3600, "quoted_from_task": "within one hour"}
SCORER = {
    "name": "scorer",
    "what": "the accuracy of a submission",
    "claim": "accuracy",
    "limit": "submissions",
    "quoted_from_task": "the scorer prints the accuracy of each",
}


def _named(limits=(SUBMISSIONS, HOUR), truths=(SCORER,), at=0.0):
    return {"choice": "name_claims", "why": "named", "claims": [CLAIM], "limits": list(limits), "truths": list(truths), "at": at}


def _carry_out(command, exit_code=0, output="", truth=None, spends=None, at=0.0):
    outcome = {"choice": "carry_out", "why": "a step", "command": command, "exit_code": exit_code, "output": output, "at": at}
    if truth is not None:
        outcome["truth"] = truth
    if spends is not None:
        outcome["spends"] = spends
    return outcome


def _row(value, way, go, run, truth=None):
    """A row as an enter go makes one from a carried-out step: through its test's grader, stamped with its way."""

    sheet = single_measurement(value)
    return {
        "claim": "accuracy",
        "value": sheet["value"],
        "lower": sheet["lower"],
        "upper": sheet["upper"],
        "test": "single_measurement",
        "sheet": sheet,
        "way": way,
        "truth": truth,
        "episode": "root",
        "run": run,
        "go": go,
        "command": 1,
        "exit_code": 0,
        "printed_by": "python measure.py",
    }


def _enter(way, rows, at):
    return {"choice": "enter", "why": "entered", "from_go": rows[0]["go"] if rows else 1, "way": way, "rows": rows, "written": [], "at": at}


def _child_row(value, way, run=1):
    return {
        "claim": "accuracy",
        "value": value,
        "test": "single_measurement",
        "way": way,
        "truth": None,
        "episode": "built",
        "run": run,
        "go": 1,
        "command": 1,
        "exit_code": 0,
        "printed_by": "python evaluate.py",
    }


def _designed(at):
    taken = {"found": {"episode": "built", "checks": {}}, "not_settled": {}, "needs": []}
    return {"choice": "design", "why": "built", "episode": "built", "commissioned": [{"child": "design_child", "request": {"name": "built"}, "taken": taken}], "at": at}


def _ran(rows, at):
    taken = {"found": {}, "not_settled": {}, "needs": [], "rows": rows, "written": []}
    return {"choice": "run", "why": "ran", "commissioned": [{"child": "built", "request": {}, "taken": taken}], "at": at}


def _looked(at):
    return {"choice": "look_inside", "why": "what went wrong", "episode": "built", "shown": [], "at": at}


def _summary(outcomes):
    return root_summary.internal_summary({"task": TASK}, outcomes)


def _limit(summary, name):
    return next(limit for limit in summary["limits"] if limit["name"] == name)


# -- what is left of a limit --------------------------------------------------


SPENDING_STEPS = {
    "asks the scorer and fails": (_carry_out("python submit.py a", exit_code=1, truth="scorer"), 0),
    "asks the scorer and exits 0": (_carry_out("python submit.py a", truth="scorer"), 1),
    "names what it spends and exits 0": (_carry_out("python submit.py a b", truth="scorer", spends={"limit": "submissions", "amount": 2}), 2),
    "names what it spends and fails": (_carry_out("python submit.py a b", exit_code=2, truth="scorer", spends={"limit": "submissions", "amount": 2}), 0),
    "asks no truth": (_carry_out("python split_score.py"), 0),
}


@pytest.mark.parametrize("step", sorted(SPENDING_STEPS))
def test_what_is_left_of_a_uses_limit_falls_only_by_what_steps_that_exited_0_spent(step):
    outcome, amount = SPENDING_STEPS[step]
    before = _summary([_named(), _carry_out("ls")])
    after = _summary([_named(), _carry_out("ls"), outcome])
    assert _limit(after, "submissions")["spent"] - _limit(before, "submissions")["spent"] == amount
    assert _limit(before, "submissions")["left"] - _limit(after, "submissions")["left"] == amount
    assert after["ways"]["observed"]["uses_left"] == _limit(after, "submissions")["left"]


def test_what_is_left_of_a_uses_limit_never_falls_below_0_and_an_unstated_amount_leaves_nothing_to_say():
    spent = [_carry_out(f"python submit.py {n}", truth="scorer") for n in range(5)]
    assert _limit(_summary([_named(), *spent]), "submissions")["left"] == 0
    unstated = {**SUBMISSIONS, "amount": None}
    summary = _summary([_named(limits=(unstated,)), *spent])
    assert (_limit(summary, "submissions")["spent"], _limit(summary, "submissions")["left"]) == (5, None)
    assert summary["ways"]["observed"]["uses_left"] is None


def test_observed_uses_left_is_the_least_left_of_the_limits_its_truths_spend():
    other_limit = {**SUBMISSIONS, "name": "checks", "amount": 10}
    other_truth = {**SCORER, "name": "checker", "limit": "checks"}
    summary = _summary([_named(limits=(SUBMISSIONS, other_limit), truths=(SCORER, other_truth)), _carry_out("python submit.py", truth="scorer")])
    lefts = [limit["left"] for limit in summary["limits"]]
    assert summary["ways"]["observed"]["uses_left"] == min(lefts)


@pytest.mark.parametrize("latest_at", [0.0, 125.5, 3600.0, 5000.0])
def test_what_is_left_of_the_seconds_limit_is_its_amount_less_the_latest_at(latest_at):
    summary = _summary([_named(), _looked(at=latest_at / 2), _looked(at=latest_at)])
    assert summary["elapsed"] == latest_at
    assert _limit(summary, "time")["spent"] == latest_at
    assert _limit(summary, "time")["left"] == max(HOUR["amount"] - latest_at, 0.0)


# -- each way of learning -----------------------------------------------------


def _run_of_every_way():
    """Goes of every way, an end among them, with looking goes between, each with its "at"."""

    return [
        _named(at=0.0),
        {"choice": "read_task", "why": "look", "found": [], "at": 4.0},
        _carry_out("python split_score.py", output="accuracy 0.71\n", at=9.0),
        _enter("calculated", [_row(0.71, "calculated", go=3, run=1)], at=31.0),
        _designed(at=40.0),
        _ran([_child_row(0.68, "simulated")], at=55.0),
        _looked(at=230.0),
        _carry_out("python submit.py", output="accuracy 0.74\n", truth="scorer", at=236.0),
        _enter("observed", [_row(0.74, "observed", go=8, run=2, truth="scorer")], at=251.0),
        {"choice": "end", "why": "nothing further", "nothing_done": True, "at": 260.0},
        _looked(at=270.0),
        _enter("simulated", [_row(0.70, "simulated", go=3, run=1)], at=290.0),
        _ran([_child_row(0.72, "calculated", run=2)], at=300.0),
        {"nothing_done": True, "rejected": {"gave": "?", "why": "x"}, "at": 420.0},
    ]


def _attempted(outcome):
    """The way a go of these runs is an attempt of: an enter's own, "child" for a run, "design" for a design."""

    return {"enter": outcome.get("way"), "run": "child", "design": "design"}.get(outcome.get("choice"))


def _end(outcomes, index):
    """When a go ended: when the next began; the run began at 0, and the last go's end is not yet known."""

    if index < 0:
        return 0.0
    return outcomes[index + 1]["at"] if index + 1 < len(outcomes) else None


def test_each_way_is_given_its_goes_the_credit_they_added_and_the_seconds_from_the_end_of_the_observed_go_before_each_to_its_end():
    outcomes = _run_of_every_way()
    summary = _summary(outcomes)
    credits = [root_credit.credit(_summary(outcomes[:count])) for count in range(len(outcomes) + 1)]
    expected = {way: {"uses": 0, "credit_added": 0.0, "seconds": 0.0} for way in summary["ways"]}
    before = -1
    for count, outcome in enumerate(outcomes, start=1):
        way = _attempted(outcome)
        if way is not None:
            expected[way]["uses"] += 1
            expected[way]["credit_added"] += credits[count] - credits[count - 1]
            if _end(outcomes, count - 1) is not None:
                expected[way]["seconds"] += _end(outcomes, count - 1) - _end(outcomes, before)
        if way is not None or outcome.get("choice") == "end":
            before = count - 1
    for way, shown in summary["ways"].items():
        assert shown["uses"] == expected[way]["uses"], way
        assert shown["credit_added"] == pytest.approx(expected[way]["credit_added"]), way
        assert shown["seconds"] == pytest.approx(expected[way]["seconds"]), way
    assert all(summary["ways"][way]["uses"] for way in ("observed", "calculated", "simulated", "child", "design"))
    # Goes that only looked added nothing, so the ways together added all the credit there is.
    assert sum(shown["credit_added"] for shown in summary["ways"].values()) == pytest.approx(summary["held"])
    assert summary["held"] == pytest.approx(root_credit.credit(summary))


def test_a_looking_go_adds_its_time_to_the_attempt_it_leads_up_to_and_nothing_else():
    outcomes = _run_of_every_way()
    took = 17.0
    before = _summary(outcomes)["ways"]
    for index, outcome in enumerate(outcomes):
        way = _attempted(outcome)
        if way is None:
            continue
        later = [{**later, "at": later["at"] + took} for later in outcomes[index:]]
        longer = [*outcomes[:index], _looked(at=outcome["at"]), *later]
        after = _summary(longer)["ways"]
        for name, shown in after.items():
            assert (shown["uses"], shown["credit_added"]) == (before[name]["uses"], pytest.approx(before[name]["credit_added"]))
            assert shown["seconds"] == pytest.approx(before[name]["seconds"] + (took if name == way else 0.0)), (index, name)


def test_the_record_is_the_stop_rules_record_kept_to_what_the_estimator_reads():
    outcomes = _run_of_every_way()
    record = _summary(outcomes)["record"]
    credits = [root_credit.credit(_summary(outcomes[:count])) for count in range(len(outcomes) + 1)]
    whole = [
        {"go": number, "credit_before": credits[number - 1], "credit_after": credits[number], "outcome": outcome}
        for number, outcome in enumerate(outcomes, start=1)
    ]
    assert [(entry["go"], entry["credit_before"], entry["credit_after"]) for entry in record] == [
        (entry["go"], entry["credit_before"], entry["credit_after"]) for entry in whole
    ]
    settings = dict(root_estimator.SETTINGS)
    for count in range(1, len(outcomes) + 1):
        assert root_estimator.fit(record[:count], settings) == root_estimator.fit(whole[:count], settings)


# -- a child's rows -----------------------------------------------------------


def _goes_printing(*values):
    return _goes_running({"command": "python evaluate.py", "exit_code": 0, "output": "".join(f"score {value}\n" for value in values)})


def _goes_running(*commands):
    """One go that ran these commands through run_command, one call each, each {"command", "exit_code", "output"}."""

    calls = [
        {
            "call": number,
            "tool": "run_command",
            "library": f"{run_command.__module__}.{run_command.__qualname__}",
            "arguments": {"command": command["command"]},
            "returned": command,
        }
        for number, command in enumerate(commands, start=1)
    ]
    return [{"go": 1, "outcome": {}, "calls": calls}]


def test_a_childs_rows_are_calculated_unless_they_say_simulated_and_never_observed():
    said = {"plain": (0.81, None), "simulated": (0.82, "simulated"), "observed": (0.83, "observed"), "calculated": (0.84, "calculated")}
    found = {
        piece: {"claim": "accuracy", "value": value, "go": 1, **({"way": way} if way else {})} for piece, (value, way) in said.items()
    }
    summary = _summary([_named(), _designed(at=1.0)])
    read = root_read.read_from_child("built", {"found": found, "not_settled": {}, "needs": []}, summary, _goes_printing(0.81, 0.82, 0.83, 0.84))
    ways = {row["value"]: row["way"] for row in read["rows"]}
    assert ways == {0.81: "calculated", 0.82: "simulated", 0.83: "calculated", 0.84: "calculated"}
    assert all((row["test"], row["truth"], "sheet" in row) == ("single_measurement", None, False) for row in read["rows"])
    # Taken into the summary, a child's rows stand in their own columns and never in the observed one.
    after = _summary([_named(), _designed(at=1.0), _ran(read["rows"], at=2.0)])
    columns = after["sheets"]["accuracy"]["columns"]
    assert columns["observed"]["pieces"] == 0
    assert (columns["calculated"]["pieces"], columns["simulated"]["pieces"]) == (3, 1)



def test_what_the_root_takes_from_a_built_episodes_report_holds_what_it_found_and_could_not_settle_as_it_came():
    report = {
        "found": {"score": {"claim": "accuracy", "value": 0.81, "go": 1}, "account": ["any", {"shape": 1}]},
        "not_settled": {"plot": "no plotting tool"},
        "needs": [{"what": "a plotting tool", "why": "to draw it"}],
    }
    summary = _summary([_named(), _designed(at=1.0)])
    read = root_read.read_from_child("built", report, summary, _goes_printing(0.81))
    assert {part: read[part] for part in ("found", "not_settled", "needs")} == report
    assert [row["value"] for row in read["rows"]] == [0.81]

COUNTING_SCRIPT = """python3 - <<'PY'
values = [1.5, 2.7, 3.1, 0.25]
first = values[:2]
print('mean of the first two:', round(sum(first) / len(first), 2))
print('count above 2.0:', sum(1 for value in values if value > 2.0))
PY"""


def test_a_childs_row_counts_a_small_count_its_script_worked_out_and_not_one_its_command_only_repeated():
    goes = _goes_running(
        {"command": COUNTING_SCRIPT, "exit_code": 0, "output": "mean of the first two: 2.1\ncount above 2.0: 2\n"},
        {"command": "echo 'count above 1.0: 3'", "exit_code": 0, "output": "count above 1.0: 3\n"},
    )
    found = {
        "worked_out": {"claim": "accuracy", "value": 2, "go": 1},
        "repeated": {"claim": "accuracy", "value": 3, "go": 1},
    }
    summary = _summary([_named(), _designed(at=1.0)])

    read = root_read.read_from_child("built", {"found": found, "not_settled": {}, "needs": []}, summary, goes)

    assert [(row["value"], row["command"]) for row in read["rows"]] == [(2, 1)]
    [written] = read["written"]
    assert (written["where"], written["value"]) == ("repeated.value", 3)
    assert "command 2" in written["why"] and "stands whole in its own text" in written["why"]
    assert written["why"].endswith(printed_numbers.WHAT_COUNTS)


# -- a run recorded before limits, truths and "at" ----------------------------


def _recorded_before():
    old_row = {"claim": "accuracy", "value": 0.7, "episode": "root", "run": 1, "go": 2, "command": 1, "exit_code": 0, "printed_by": "python m.py"}
    child_row = {"claim": "accuracy", "value": 0.72, "episode": "built", "run": 1, "go": 1, "command": 1, "exit_code": 0, "printed_by": "python e.py"}
    taken = {"found": {}, "not_settled": {}, "needs": [], "rows": [child_row], "written": []}
    return [
        {"choice": "name_claims", "why": "named", "claims": [CLAIM]},
        {"choice": "carry_out", "why": "measure", "command": "python m.py", "exit_code": 0, "output": "0.7\n"},
        {"choice": "enter", "why": "entered", "from_go": 2, "rows": [old_row], "written": []},
        {"choice": "run", "why": "ran", "commissioned": [{"child": "built", "request": {}, "taken": taken}]},
    ]


def test_a_run_recorded_with_no_limits_truths_or_at_still_makes_a_summary_and_a_report():
    summary = _summary(_recorded_before())
    assert (summary["limits"], summary["truths"], summary["elapsed"]) == ([], [], 0.0)
    assert all(row["way"] == "calculated" for row in summary["rows"])
    assert all(shown["seconds"] == 0 for shown in summary["ways"].values())
    assert (summary["ways"]["calculated"]["uses"], summary["ways"]["child"]["uses"]) == (1, 1)
    assert summary["ways"]["observed"]["uses_left"] is None
    assert summary["held"] > 0
    assert [step["spent"] for step in summary["carried_out"]] == [0]
    report = root_report.final_to_parent(summary, list(root_report.OFFERS))
    assert report["not_settled"] == {}


# -- the report ---------------------------------------------------------------

# What the report offered before limits, truths and ways of learning were named.
OFFERED_BEFORE = ("claims", "held", "episodes_built", "carried_out", "held_back", "cut_off", "unsettled")


def test_the_report_holds_every_piece_it_offered_before_and_the_limits_truths_time_and_ways_as_the_summary_holds_them():
    summary = _summary(_run_of_every_way())
    report = root_report.final_to_parent(summary, list(root_report.OFFERS))
    assert set(OFFERED_BEFORE) <= set(root_report.OFFERS)
    assert set(report["found"]) == set(root_report.OFFERS)
    assert report["not_settled"] == {}
    found = report["found"]
    assert (found["limits"], found["truths"], found["elapsed"], found["ways"]) == (
        summary["limits"],
        summary["truths"],
        summary["elapsed"],
        summary["ways"],
    )
    assert all("spent" in limit and "left" in limit for limit in found["limits"])
    assert {claim["name"]: claim["stands"] for claim in found["claims"]} == summary["sheets"]
    assert [step["spent"] for step in found["carried_out"]] == [step["spent"] for step in summary["carried_out"]]


# -- the situation, and what a built Episode is handed ------------------------------------------------------------

from gpal.episodic_workflow.root.messages import msg_to_child as root_messages  # noqa: E402

COUNTER = {"name": "counter", "kind": "tool", "what": "counts words", "how": "wc -w <file>", "mark": "wc -w", "quoted_from_task": "accuracy", "seen_in": None, "spends": None}
CASES = {**COUNTER, "name": "cases", "kind": "data", "what": "the cases", "how": "data/cases.csv", "mark": "data/cases.csv"}


def _noted(*items):
    return {"choice": "note", "why": "provided", "noted": list(items), "not_noted": [], "at": 1.0}


def _designed_around(names, found=None):
    request = {"name": "built", "built_around": list(names), "time": {"allowed": 3600, "elapsed": 2.0}}
    taken = {"found": found or {"episode": "built", "checks": {"loads": {"passed": True, "reason": "it loads"}}, "never_run": True}, "not_settled": {}, "needs": []}
    return {"choice": "design", "why": "built", "episode": "built", "commissioned": [{"child": "design_child", "request": request, "taken": taken}], "at": 3.0}


def test_an_item_is_tried_by_each_carried_out_command_that_held_its_mark_and_exited_0():
    summary = _summary([_named(), _noted(COUNTER), _carry_out("wc -w a.txt"), _carry_out("wc -w b.txt", exit_code=1), _carry_out("ls"), _carry_out("wc -w c.txt")])
    [counter] = summary["situation"]
    assert (counter["tried"], counter["uses"]) == ([3, 6], 2)
    assert summary["held"] == pytest.approx(root_credit.credit(summary)) and summary["held"] > root_credit.credit({**summary, "situation": []})


def test_a_run_of_an_episode_built_around_items_is_handed_them_again_by_code():
    summary = _summary([_named(), _noted(COUNTER, CASES), _designed_around(["cases", "counter"])])
    written = {"settle": "count", "for": "to know", "asked": ["count"], "given": {"files": "data/"}}
    message = root_messages.msg_to_child("built", summary, written)

    assert message["given"]["files"] == "data/"
    assert message["given"]["situation"] == [{part: item[part] for part in root_messages.SITUATION_PARTS} for item in (COUNTER, CASES)]
    assert summary["episodes"]["built"]["built_around"] == ["cases", "counter"]
    # An Episode built around nothing is handed nothing more.
    plain = _summary([_named(), _noted(COUNTER), _designed_around([])])
    assert "situation" not in root_messages.msg_to_child("built", plain, written)["given"]


def test_a_designs_report_puts_no_number_anywhere_and_an_episode_not_run_shows_never_run():
    numbers = {"episode": "built", "checks": {"loads": {"passed": True, "reason": "it loads"}}, "never_run": True,
               "estimate": {"claim": "accuracy", "value": 0.95, "go": 1}, "credit": 0.8}
    before = _summary([_named(), _noted(COUNTER)])
    after = _summary([_named(), _noted(COUNTER), _designed_around([], numbers)])

    assert after["rows"] == before["rows"] == [] and after["held"] == pytest.approx(before["held"])
    assert after["sheets"] == before["sheets"] and after["episodes"]["built"]["never_run"] is True
    report = root_report.final_to_parent(after, list(root_report.OFFERS))
    assert {"episode": "built", "why": "built but never run"} in [{"episode": each["what"], "why": each["why"]} for each in report["found"]["unsettled"]]
    assert report["found"]["situation"]["items"] == after["situation"]
