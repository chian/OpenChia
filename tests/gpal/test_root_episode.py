"""Behaviour of GPAL's root Episode folder taken alone, with made-up outcomes, records and scripted tools.

The root loads as a folder; its credit is nothing before a row is entered, a
number a command of the named go printed raises it and one only written does
not, and a row from the root's own carry_out counts as a result. A report may
name only the go: the row then holds the command code found, the last of that
go that printed the number and whose own text does not hold it. A report that
names a command its go did not run gives no row. Goes, commands and runs are
counted from 1 and every row carries the exit code of the command that printed
it.

The stop: every go is observed, end is an idle go and every other go, a
refused answer included, is a working go. The cases below are walked through
the folder's own files, as a run walks them (read_from_parent, internal_summary
and credit after each go, the record, fit and should_stop), with the settings
the formula was walked with, and each says where the root stops or that it
does not.

A go: a design or run go returns a commission and holds no child; carry_out
runs the model's one command with the bound run_command, unless that command
was begun in a cut-off attempt and nothing came back from it: a go given such
a command keeps it in its outcome whatever it chose, and the first carry_out of
it after that is held back, the next carried out; look_inside shows each chosen
go by its number with the commands the library's terminal tools ran in it; the
directory where Episode folders are written is in the request to design_child
and in nothing the model is shown, and the message to design_child carries the
claims the root has named that the design choice asks rows for (all of them
when it does not say). A claim, an enter or a report row holding a number too
large for a float adds nothing and raises nothing.

A go is made through the library's own ask_model, asking the scripted model of
conftest.py, so each ask is seen as the model service would get it: with the
form of its answer. The form of a choice names exactly the choices the root
carries out, read_task's question goes with the form of an object that holds a
list, and every form is an object at its top. One go is handed a refusal
directly, to see it kept as it was raised.
"""

from __future__ import annotations

import asyncio
import json
import math
import re
import sys
from pathlib import Path

import pytest

from conftest import ScriptedModel
from gpal.config import settings_from
from gpal.episodic_workflow.episode_support.model_asking import Rejection, ask_model
from gpal.episodic_workflow.episode_support.printed_numbers import commands_of
from gpal.episodic_workflow.episode_support.sitting import sitting
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from gpal.episodic_workflow.root import task as root_task
from gpal.episodic_workflow.root.task import ROLE as ROOT_ROLE
from gpal.episodic_workflow.root.messages import read_from_child as root_read
from method_loop import episode_folder_run
from method_loop.episode_folder import loaded, problems
from method_loop.episode_folder_messages import message_problems, report_problems

ROOT = Path(__file__).resolve().parents[2] / "gpal" / "episodic_workflow" / "root"


def _library(function):
    """The name a recorded tool call carries under "library" for a function bound from the library."""

    return f"{function.__module__}.{function.__qualname__}"


SITTING = _library(sitting)
RUN_COMMAND = _library(run_command)

TASK = (
    "In this directory the file todo.txt holds 6 lines. Copy every one of its lines into done.txt. "
    "Report how many lines done.txt holds."
)
CLAIM = {
    "name": "lines_done",
    "meaning": "how many lines done.txt holds",
    "better": "higher",
    "without_work": 0,
    "target": 6,
    "change_that_matters": 1,
    "weight": 1,
    "quoted_from_task": "Copy every one of its lines into done.txt",
}
NAMED = {"choice": "name_claims", "why": "named", "claims": [CLAIM]}


def _commissioned(child, taken, request=None):
    return {"child": child, "request": request or {}, "taken": taken}


DESIGNED = {
    "choice": "design",
    "why": "built",
    "episode": "counter",
    "commissioned": [
        _commissioned(
            "design_child",
            {"found": {"episode": "counter", "checks": {}}, "not_settled": {}, "needs": []},
            {"name": "counter"},
        )
    ],
}


def _row(value, episode="counter", run=1, go=1, command=1, claim=CLAIM["name"], exit_code=0, printed_by="python count.py"):
    return {
        "claim": claim,
        "value": value,
        "episode": episode,
        "run": run,
        "go": go,
        "command": command,
        "exit_code": exit_code,
        "printed_by": printed_by,
    }


def _command(text, output, exit_code=0):
    return {"command": text, "exit_code": exit_code, "output": output}


def _ran(rows, written=(), found=None):
    taken = {"found": found or {}, "not_settled": {}, "needs": [], "rows": list(rows), "written": list(written)}
    return {"choice": "run", "why": "ran", "commissioned": [_commissioned("counter", taken)]}


def _carried_out(output="lines 4\n", command="python step.py", exit_code=0):
    return {"choice": "carry_out", "why": "the step", "command": command, "exit_code": exit_code, "output": output}


def _entered(rows, from_go, written=()):
    return {"choice": "enter", "why": "the numbers", "from_go": from_go, "rows": list(rows), "written": list(written)}


ENDED = {"choice": "end", "why": "nothing further", "nothing_done": True}
REFUSED = {"nothing_done": True, "rejected": {"gave": {"choice": "answer"}, "why": "at choice: no such choice"}}


@pytest.fixture(autouse=True)
def supplies():
    """What a run supplies every Episode of it; the root reads its settings from them."""

    token = episode_folder_run._SUPPLIES.set({"settings": settings_from({})})
    yield
    episode_folder_run._SUPPLIES.reset(token)


@pytest.fixture(scope="module")
def folder():
    with loaded(ROOT) as root:
        yield root


def _given(folder, task=TASK):
    message = {"settle": task, "for": "the benchmark answer", "asked": [], "given": {"task": task}}
    return folder.parts["read_from_parent"].read_from_parent(message)


def _summary(folder, outcomes, task=TASK):
    return folder.parts["internal_summary"].internal_summary(_given(folder, task), outcomes)


def _credit(folder, outcomes):
    return folder.parts["credit"].credit(_summary(folder, outcomes))


def test_folder_loads_with_no_problems(folder):
    assert problems(ROOT) == []
    assert folder.name == ROOT.name


def test_message_given_to_it_is_read_and_checked(folder):
    message = {"settle": TASK, "for": "the benchmark answer", "asked": [], "given": {"task": TASK}}
    assert message_problems(folder, message) == []
    assert folder.parts["read_from_parent"].read_from_parent(message)["task"] == TASK
    assert message_problems(folder, {**message, "given": {}})


def test_credit_is_zero_before_anything_is_entered(folder):
    assert _credit(folder, []) == 0.0
    assert _credit(folder, [NAMED, {"choice": "read_task", "found": []}]) == 0.0


def test_a_number_the_named_command_printed_raises_the_credit_and_a_written_one_does_not(folder):
    before = _credit(folder, [NAMED, DESIGNED])
    printed = _credit(folder, [NAMED, DESIGNED, _ran([_row(4)])])
    only_written = _credit(
        folder, [NAMED, DESIGNED, _ran([], written=[{"where": "found.count.value", "value": 6, "why": "never printed"}])]
    )
    assert printed > before
    assert only_written == before


def _counted(output="lines 4\n", exit_code=0):
    """A run of one go whose one sitting, bound from the library, ran the counting command."""

    command = {"command": "python count.py", "exit_code": exit_code, "output": output}
    returned = {"account": "counted", "calls": [], "commands": [command], "failure": None}
    call = {"call": 1, "tool": "sitting", "library": SITTING, "arguments": {"text": "count", "toolsets": ["terminal"]}, "returned": returned}
    return [{"go": 1, "outcome": {"account": "counted"}, "calls": [call]}]


def test_a_report_number_becomes_a_row_only_when_the_command_it_names_printed_it(folder):
    summary = _summary(folder, [NAMED, DESIGNED])
    goes = _counted(exit_code=1)
    named = {"claim": CLAIM["name"], "go": 1, "command": 1}
    report = {"found": {"count": {**named, "value": 4}, "hoped": {**named, "value": 6}}, "not_settled": {}, "needs": []}
    taken = root_read.read_from_child("counter", report, summary, goes)
    assert [(row["value"], row["go"], row["command"], row["exit_code"]) for row in taken["rows"]] == [(4, 1, 1, 1)]
    assert [entry["value"] for entry in taken["written"]] == [6]
    outcome = {"choice": "run", "why": "ran", "commissioned": [_commissioned("counter", taken)]}
    assert _credit(folder, [NAMED, DESIGNED, outcome]) > _credit(folder, [NAMED, DESIGNED])


def _call(number, function, arguments, returned):
    return {"call": number, "tool": function.__name__, "library": _library(function), "arguments": arguments, "returned": returned}


# One go whose library tools ran four commands, counted from 1 across the sitting and the run_commands after it: the
# sitting printed 4 and listed a folder, a run_command printed 4 again, and the last echoed 4 from its own text.
PRINTED_TWICE = [
    {
        "go": 1,
        "outcome": {"account": "counted twice"},
        "calls": [
            _call(
                1,
                sitting,
                {"text": "count", "toolsets": ["file", "terminal"]},
                {
                    "account": "counted",
                    "calls": [],
                    "commands": [_command("python count.py", "lines 4\n"), _command("ls lists", "todo.txt\n")],
                    "failure": None,
                },
            ),
            _call(2, run_command, {"command": "wc -l lists/done.txt"}, _command("wc -l lists/done.txt", "4 lists/done.txt\n", 2)),
            _call(3, run_command, {"command": "echo 4"}, _command("echo 4", "4\n")),
        ],
    }
]


def test_a_report_that_names_only_the_go_becomes_a_row_holding_the_command_code_found(folder):
    summary = _summary(folder, [NAMED, DESIGNED])
    report = {
        "found": {
            "count": {"claim": CLAIM["name"], "value": 4, "go": 1},
            "hoped": {"claim": CLAIM["name"], "value": 6, "go": 1},
            "later": {"claim": CLAIM["name"], "value": 4, "go": 2},
        },
        "not_settled": {},
        "needs": [],
    }
    taken = root_read.read_from_child("counter", report, summary, PRINTED_TWICE)
    commands = commands_of(PRINTED_TWICE[0])
    (row,) = taken["rows"]
    # The command is the last of go 1 that printed 4 and whose own text does not hold it, counted from 1.
    printed = commands[row["command"] - 1]
    assert (row["value"], row["go"], row["printed_by"], row["exit_code"]) == (4, 1, printed["command"], printed["exit_code"])
    assert "4" in printed["output"] and "4" not in printed["command"]
    assert all("4" not in later["output"] or "4" in later["command"] for later in commands[row["command"] :])
    assert row["command"] > 1  # not the first command that printed it
    # 6 was printed by no command of go 1, and the run made no go 2: both only written.
    assert sorted(entry["value"] for entry in taken["written"]) == [4, 6]
    ran = {"choice": "run", "why": "ran", "commissioned": [_commissioned("counter", taken)]}
    assert _credit(folder, [NAMED, DESIGNED, ran]) > _credit(folder, [NAMED, DESIGNED])


def test_a_report_naming_a_command_its_go_did_not_run_is_only_written(folder):
    summary = _summary(folder, [NAMED, DESIGNED])
    beyond = len(commands_of(PRINTED_TWICE[0])) + 1
    report = {"found": {"count": {"claim": CLAIM["name"], "value": 4, "go": 1, "command": beyond}}, "not_settled": {}, "needs": []}
    taken = root_read.read_from_child("counter", report, summary, PRINTED_TWICE)
    assert taken["rows"] == []
    assert [entry["value"] for entry in taken["written"]] == [4]
    ran = {"choice": "run", "why": "ran", "commissioned": [_commissioned("counter", taken)]}
    assert _credit(folder, [NAMED, DESIGNED, ran]) == _credit(folder, [NAMED, DESIGNED])


def test_a_row_from_the_roots_own_carry_out_counts_as_a_result(folder):
    outcomes = [NAMED, _carried_out(), _entered([_row(4, episode="root", run=1, go=2)], from_go=2)]
    assert _credit(folder, outcomes) > _credit(folder, [NAMED, _carried_out()])


def test_a_number_entered_but_not_traced_adds_nothing(folder):
    written = [{"claim": CLAIM["name"], "value": 6, "why": "6 was not printed by the command of go 2"}]
    assert _credit(folder, [NAMED, _carried_out(), _entered([], from_go=2, written=written)]) == _credit(
        folder, [NAMED, _carried_out()]
    )


def test_a_second_run_adds_less_than_the_first(folder):
    start = [NAMED, DESIGNED]
    none = _credit(folder, start)
    one = _credit(folder, [*start, _ran([_row(4, run=1)])])
    two = _credit(folder, [*start, _ran([_row(4, run=1)]), _ran([_row(4, run=2)])])
    assert two > one
    assert two - one < one - none


def test_a_value_past_the_target_moves_no_further_than_the_target(folder):
    at_target = _credit(folder, [NAMED, DESIGNED, _ran([_row(6)])])
    past = _credit(folder, [NAMED, DESIGNED, _ran([_row(60)])])
    assert past == pytest.approx(at_target)


def test_report_gives_every_asked_piece_or_why_not(folder):
    final = folder.parts["final_to_parent"]
    asked = list(final.OFFERS)
    report = final.final_to_parent(_summary(folder, [NAMED, DESIGNED]), asked)
    assert all(piece in report["found"] or piece in report["not_settled"] for piece in asked)
    assert report_problems(folder, asked, report) == []


# The stop, walked through the folder's own files.

# The settings the formula was walked with; the folder's own SETTINGS may be tuned without changing what these cases show.
WALKED = {
    "rate_memory": 0.7,
    "acting_memory": 0.5,
    "imagined_goes": 2.0,
    "imagined_share": 0.25,
    "error_widths": 2.0,
    "stop_below_gains": 0.5,
    "coarsest_gain": 0.1,
}
KNOWING_OF_ONE_RESULT = 1 - 1 / math.sqrt(2)
KNOWING_OF_TWO_RESULTS = 1 - 1 / math.sqrt(3)


def _walk(folder, outcomes, task=TASK):
    """Each go in turn as a run makes it: credit read on the summary after the go, the record entry, the fit and the stop rule.

    Gives the go (counted from 1) at which the stop rule ended the root, or None, and the record up to there.
    """

    estimator = folder.parts["yield_estimator"]
    settings = {**estimator.SETTINGS, **WALKED}
    record = []
    before = _credit(folder, [])
    for number in range(1, len(outcomes) + 1):
        after = folder.parts["credit"].credit(_summary(folder, outcomes[:number], task))
        record.append({"go": number, "credit_before": before, "credit_after": after, "outcome": outcomes[number - 1]})
        before = after
        fitted = estimator.fit(record, settings)
        if fitted["fitted"] and estimator.should_stop(fitted, settings):
            return number, record
    return None, record


def _credits(record):
    return [entry["credit_after"] for entry in record]


LOOKED = {"choice": "look_inside", "why": "see", "episode": "counter", "shown": []}
HELD_BACK = {"choice": "carry_out", "why": "the step", "command": "python step.py", "nothing_done": True, "held_back": "begun before"}
FAILED_RUN = {"choice": "run", "why": "ran", "commissioned": [{"child": "counter", "request": {}, "failed": "its report was refused"}]}

WORKING_GOES_THAT_GAIN_NOTHING = {
    "read_task": {"choice": "read_task", "why": "read", "found": []},
    "look_inside": LOOKED,
    "carry_out": _carried_out("nothing to count\n"),
    "held_back_carry_out": HELD_BACK,
    "refused_answer": REFUSED,
    "failed_run": FAILED_RUN,
    "design": DESIGNED,
}


@pytest.mark.parametrize("working", list(WORKING_GOES_THAT_GAIN_NOTHING), ids=str)
def test_with_no_claim_named_working_goes_that_gain_nothing_stop_the_root_at_go_10(folder, working):
    stopped, record = _walk(folder, [WORKING_GOES_THAT_GAIN_NOTHING[working]] * 40)
    assert set(_credits(record)) == {0.0}
    assert stopped == 10


def test_a_root_that_only_chooses_end_from_the_start_stops_at_go_3(folder):
    stopped, _ = _walk(folder, [ENDED] * 40)
    assert stopped == 3


def test_three_refused_answers_at_the_start_do_not_stop_the_root_where_three_ends_do(folder):
    refused, record = _walk(folder, [REFUSED] * 3)
    ended, _ = _walk(folder, [ENDED] * 3)
    assert len(record) == 3
    assert refused is None
    assert ended == 3


PASS_OR_FAIL_TASK = "The work is judged on whether the check passes."
PASSES = {
    "name": "passes",
    "meaning": "1 when the check passes, 0 when it fails",
    "better": "higher",
    "without_work": 0,
    "target": 1,
    "change_that_matters": 1,
    "weight": 1,
    "quoted_from_task": "judged on whether the check passes",
}


def test_a_pass_or_fail_claim_does_not_stop_the_root_at_its_third_go_but_at_go_11_once_gains_end(folder):
    """The change that matters is the whole way, so every smaller gain is worth waiting for until the goes show none come."""

    named = {"choice": "name_claims", "why": "named", "claims": [PASSES]}
    failed_check = _ran([_row(0, claim="passes", printed_by="python check.py")])
    named_again = {**named, "already_fixed": True}
    nothing = [LOOKED, named_again, {"choice": "read_task", "why": "read", "found": []}, _ran([]), _carried_out("FAIL\n")]
    stopped, record = _walk(folder, [named, DESIGNED, failed_check, *nothing * 8], PASS_OR_FAIL_TASK)
    assert _credits(record)[:3] == pytest.approx([0.0, 0.0, KNOWING_OF_ONE_RESULT])
    assert set(_credits(record)[3:]) == {_credits(record)[2]}
    assert stopped == 11


def test_the_copy_run_stops_at_go_9(folder):
    """Name, design, a run with no row, a run that copied every line, end, carry out the count, enter it, then ends."""

    count = "python count.py"
    outcomes = [
        NAMED,
        DESIGNED,
        _ran([]),
        _ran([_row(6, run=2)]),
        ENDED,
        _carried_out("lines 6\n", command=count),
        _entered([_row(6, episode="root", run=1, go=6, printed_by=count)], from_go=6),
        *[ENDED] * 10,
    ]
    stopped, record = _walk(folder, outcomes)
    one, two = 1 + KNOWING_OF_ONE_RESULT, 1 + KNOWING_OF_TWO_RESULTS
    assert _credits(record) == pytest.approx([0.0, 0.0, 0.0, one, one, one, two, two, two])
    assert stopped == 9


def test_end_after_one_working_go_that_gained_is_fitted_and_does_not_stop_the_root(folder):
    stopped, record = _walk(folder, [NAMED, DESIGNED, _ran([_row(1)]), ENDED])
    estimator = folder.parts["yield_estimator"]
    settings = {**estimator.SETTINGS, **WALKED}
    fitted = estimator.fit(record, settings)
    assert _credits(record)[2] > 0
    assert fitted["fitted"]
    assert stopped is None


FINE_TASK = "The work is judged on how many of the 100 items are sorted."
ITEMS = {
    "name": "items",
    "meaning": "how many of the 100 items are sorted",
    "better": "higher",
    "without_work": 0,
    "target": 100,
    "change_that_matters": 1,
    "weight": 1,
    "quoted_from_task": "how many of the 100 items are sorted",
}
LAST_GAIN = 120


def _one_more_item_every_third_go(goes):
    """Name the claim, carry out the count, then every third go enter one more sorted item from it, up to LAST_GAIN; look between."""

    count = "python sort.py"
    outcomes = [{"choice": "name_claims", "why": "named", "claims": [ITEMS]}, _carried_out("sorted items\n", command=count)]
    for number in range(3, goes + 1):
        if number % 3 == 0 and number <= LAST_GAIN:
            outcomes.append(_entered([_row(number // 3, claim="items", episode="root", go=2, printed_by=count)], from_go=2))
        else:
            outcomes.append(LOOKED)
    return outcomes


def test_one_change_that_matters_every_third_go_keeps_the_root_working_and_it_stops_soon_after_the_gains_end(folder):
    stopped, record = _walk(folder, _one_more_item_every_third_go(LAST_GAIN + 40), FINE_TASK)
    gains = [entry["credit_after"] - entry["credit_before"] for entry in record]
    assert [number for number, gain in enumerate(gains, start=1) if gain > 0][-1] == LAST_GAIN
    assert stopped is not None
    assert LAST_GAIN + 3 < stopped <= LAST_GAIN + 12


def _entry(go, outcome, before, after):
    return {"go": go, "credit_before": before, "credit_after": after, "outcome": outcome}


def _attempts(*gains):
    """A record: claims named, then one run per gain."""

    record, credit = [_entry(1, NAMED, 0.0, 0.0)], 0.0
    for gain in gains:
        record.append(_entry(len(record) + 1, {"choice": "run", "commissioned": []}, credit, credit + gain))
        credit += gain
    return record


def _then(record, outcome):
    credit = record[-1]["credit_after"]
    return [*record, _entry(len(record) + 1, outcome, credit, credit)]


def _fit(folder, record):
    estimator = folder.parts["yield_estimator"]
    return estimator.fit(record, {**estimator.SETTINGS, **WALKED})


def test_end_is_an_idle_go_and_lowers_what_the_next_go_is_expected_to_earn(folder):
    base = _attempts(0.4, 0.3, 0.2)
    ended = _then(base, ENDED)
    plain, seen = _fit(folder, base), _fit(folder, ended)
    assert seen["fitted"]
    assert seen["expected_next_gain"] < plain["expected_next_gain"]


def test_stop_follows_what_is_left_to_earn(folder):
    estimator = folder.parts["yield_estimator"]
    settings = {**estimator.SETTINGS, **WALKED}
    nearly_all_left = _fit(folder, _attempts(0.02, 0.02, 0.02))
    nothing_left = _fit(folder, _attempts(1.0, 0.6, 0.4))
    assert nearly_all_left["fitted"] and nothing_left["fitted"]
    assert not estimator.should_stop(nearly_all_left, settings)
    assert estimator.should_stop(nothing_left, settings)
    assert nothing_left["upper"] <= nearly_all_left["upper"]


def test_a_run_that_failed_reads_as_a_working_go_that_gained_nothing(folder):
    base = _attempts(0.4, 0.3, 0.2)
    failed = _then(base, FAILED_RUN)
    nothing = _then(base, {"choice": "run", "commissioned": [_commissioned("counter", {"rows": []})]})
    plain, seen, flat = _fit(folder, base), _fit(folder, failed), _fit(folder, nothing)
    assert seen["fitted"] and seen["expected_next_gain"] < plain["expected_next_gain"]
    assert seen["expected_next_gain"] == pytest.approx(flat["expected_next_gain"])


# A go commissions; it never holds a child. The system runs the child inside that same go.

BUILT_GOAL = "Count the lines of todo.txt."
BUILT_FILES = {
    "goal.py": f'GOAL = "{BUILT_GOAL}"\nRESULT = "The count."\n',
    "task.py": "async def go(summary, tools, children):\n    return {'nothing_done': True}\n",
    "credit.py": 'MEANING = "How many lines are counted."\n\n\ndef credit(summary):\n    return 0.0\n',
    "yield_estimator.py": (
        'FORMULA = "none"\nSETTINGS = {}\n\n\n'
        'def fit(record, settings):\n    return {"fitted": False, "expected_next_gain": None, "upper": None}\n\n\n'
        "def should_stop(fit_result, settings):\n    return True\n"
    ),
    "episode.py": "TOOLS = {}\n",
    "messages/read_from_parent.py": (
        'ACCEPTS = {"folder": "where the files are, inside the working folder"}\nREQUIRED = ("folder",)\n\n\n'
        'def read_from_parent(message):\n    return {"folder": message["given"]["folder"]}\n'
    ),
    "messages/internal_summary.py": "def internal_summary(given, outcomes):\n    return {}\n",
    "messages/final_to_parent.py": (
        'OFFERS = {"count": "the count"}\n\n\n'
        "def final_to_parent(summary, asked):\n"
        '    return {"found": {}, "not_settled": {piece: "nothing counted" for piece in asked}, "needs": []}\n'
    ),
}


# The last run of counter: go 1 a sitting that ran two commands and a function of counter's own folder that ran
# nothing through the run's terminal; go 2 the library's run_command.
COUNTER_GOES = [
    {
        "go": 1,
        "outcome": {"account": "looked and counted"},
        "calls": [
            {
                "call": 1,
                "tool": "sitting",
                "library": SITTING,
                "arguments": {"text": "count", "toolsets": ["file", "terminal"]},
                "returned": {
                    "account": "looked and counted",
                    "calls": [],
                    "commands": [_command("ls lists", "todo.txt\n"), _command("python count.py", "lines 4\n")],
                    "failure": None,
                },
            },
            {"call": 2, "tool": "own_count", "library": None, "arguments": {}, "returned": _command("own", "lines 6\n")},
        ],
    },
    {
        "go": 2,
        "outcome": {"account": "counted again"},
        "calls": [
            {
                "call": 1,
                "tool": "run_command",
                "library": RUN_COMMAND,
                "arguments": {"command": "wc -l lists/done.txt"},
                "returned": _command("wc -l lists/done.txt", "4 lists/done.txt\n", exit_code=0),
            }
        ],
    },
]


class _Children:
    """What a root go receives as ``children``: information only. It has no way to run, start, wait for, stop or reach a child."""

    def __init__(self, directory):
        self.folder = directory

    def names(self):
        return sorted(path.name for path in Path(self.folder).iterdir())

    def goes(self, name):
        return COUNTER_GOES


@pytest.fixture
def children(tmp_path):
    for name, text in BUILT_FILES.items():
        path = tmp_path / "counter" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    assert problems(tmp_path / "counter") == []
    return _Children(tmp_path)


class _Scripted:
    """The root's tools for one go: the library's own ask_model, and a run_command that keeps each command it is
    called with.

    ``model`` is the scripted model that go asks. It gives ``answer`` as the root's choice and, when the choice is
    read_task, ``judged`` as what the task statement was read to say; it keeps what each ask showed and the form
    each carried.
    """

    def __init__(self, answer, printed=lambda command: _command(command, "lines 4\n"), judged=None):
        scripts = {ROOT_ROLE: [answer]}
        if judged is not None:
            scripts[root_task.READ_TASK_ROLE] = [judged]
        self.model = ScriptedModel(scripts)
        self.printed = printed
        self.commands = []

    @property
    def shown(self):
        """What the root's model was shown at each ask of a choice."""

        return self.model.texts(ROOT_ROLE)

    async def run_command(self, command):
        self.commands.append(command)
        return self.printed(command)

    def tools(self):
        return {"ask_model": ask_model, "run_command": self.run_command}


def _go(summary, scripted, children):
    """One go of the root on ``summary``, its scripted model supplied as a run supplies the model."""

    token = episode_folder_run._SUPPLIES.set({**episode_folder_run._SUPPLIES.get(), "model_transport": scripted.model})
    try:
        return asyncio.run(root_task.go(summary, scripted.tools(), children))
    finally:
        episode_folder_run._SUPPLIES.reset(token)


def _run_answer(given=None):
    run = {
        "episode": "counter",
        "settle": "count the lines",
        "for": "to enter the count",
        "asked": ["count"],
        "given": {"folder": "lists"} if given is None else given,
    }
    return {"choice": "run", "why": "see the count", "runs": [run]}


def _commissions(done):
    return {commission["child"]: commission["request"] for commission in done["commission"]}


def test_a_run_go_returns_a_commission_of_the_built_episode_and_holds_no_child(folder, children):
    done = _go(_summary(folder, [NAMED, DESIGNED]), _Scripted(_run_answer()), children)
    request = _commissions(done)["counter"]
    assert list(_commissions(done)) == ["counter"]
    assert request["given"] == {"folder": "lists"} and request["asked"] == ["count"]
    assert "commissioned" not in done and "taken" not in done


def test_a_design_go_commissions_design_child_with_the_directory_the_model_never_sees(folder, children):
    """The only absolute path the root's model could hand a child is the one it is shown, so it is shown none."""

    directory = str(Path(children.folder).resolve())
    checked = {"folder_loads": {"passed": True, "reason": f"{directory}/counter loads"}}
    designed_there = {
        **DESIGNED,
        "commissioned": [
            _commissioned(
                "design_child",
                {"found": {"episode": "counter", "checks": checked}, "not_settled": {}, "needs": []},
                {"name": "counter", "settle": "a count", "directory": directory},
            )
        ],
    }
    answer = {"choice": "design", "why": "build it", "name": "tally", "settle": "a count", "parent_needs": "the count", "known": "lists/"}
    scripted = _Scripted(answer)
    done = _go(_summary(folder, [NAMED, designed_there]), scripted, children)
    request = _commissions(done)["design_child"]
    assert list(_commissions(done)) == ["design_child"]
    assert (request["name"], request["settle"], request["known"]) == ("tally", "a count", "lists/")
    assert request["directory"] == directory
    assert BUILT_GOAL in scripted.shown[0]
    assert directory not in scripted.shown[0]


DESIGN = {"choice": "design", "why": "build it", "name": "tally", "settle": "a count", "parent_needs": "the count", "known": "lists/"}


def _design_message(folder, outcomes, children, **chosen):
    """The message the root sends design_child for a design go, with ``chosen`` added to its answer, made on the
    summary of ``outcomes``."""

    request = _commissions(_go(_summary(folder, outcomes), _Scripted({**DESIGN, **chosen}), children))["design_child"]
    return folder.parts["msg_to_child"].msg_to_child("design_child", _summary(folder, outcomes), request)


def test_the_message_to_design_child_carries_the_claims_the_root_named_and_none_before_it_names_any(folder, children):
    with loaded(ROOT / "design_child") as design:
        named = _design_message(folder, [NAMED], children)
        unnamed = _design_message(folder, [], children)
        # design_child takes both messages, and reads the claims of the first as the root named them.
        assert message_problems(design, named) == [] and message_problems(design, unnamed) == []
        read = design.parts["read_from_parent"].read_from_parent(named)
        assert [(claim["name"], claim["meaning"]) for claim in read["claims"]] == [(CLAIM["name"], CLAIM["meaning"])]
    assert "claims" not in unnamed["given"]


OTHER = {**CLAIM, "name": "lines_left", "meaning": "how many lines of todo.txt are not yet in done.txt", "better": "lower", "without_work": 6, "target": 0}
NAMED_TWO = {"choice": "name_claims", "why": "named", "claims": [CLAIM, OTHER]}


def test_rows_for_gives_design_child_exactly_the_claims_it_names_and_none_when_it_names_none(folder, children):
    """A planning Episode reports no measurement: rows_for [] sends design_child no claims, so it checks no rows."""

    with loaded(ROOT / "design_child") as design:
        every = _design_message(folder, [NAMED_TWO], children)
        one = _design_message(folder, [NAMED_TWO], children, rows_for=[OTHER["name"]])
        planning = _design_message(folder, [NAMED_TWO], children, rows_for=[])
        for message in (every, one, planning):
            assert message_problems(design, message) == []
        read = design.parts["read_from_parent"].read_from_parent
        assert [claim["name"] for claim in read(every)["claims"]] == [CLAIM["name"], OTHER["name"]]
        assert [claim["name"] for claim in read(one)["claims"]] == [OTHER["name"]]
    assert "claims" not in planning["given"]


def test_rows_for_naming_a_claim_not_named_is_a_go_that_did_nothing_and_says_why(folder, children):
    done = _go(_summary(folder, [NAMED_TWO]), _Scripted({**DESIGN, "rows_for": ["lines_moved"]}), children)
    assert done["nothing_done"] is True and "commission" not in done
    assert done["rejected"]["why"].strip()


def test_what_a_report_needed_is_met_by_what_is_commissioned_next(folder, children):
    needed = {"found": {}, "not_settled": {}, "needs": [{"what": "a bigger folder", "why": "the files ran out"}]}
    first = {"choice": "run", "why": "ran", "commissioned": [_commissioned("counter", {**needed, "rows": [], "written": []})]}
    done = _go(_summary(folder, [NAMED, DESIGNED, first]), _Scripted(_run_answer(given={"folder": "big"})), children)
    assert _commissions(done)["counter"]["given"] == {"folder": "big"}


def test_a_run_that_failed_is_shown_to_the_next_choice_and_holds_nothing(folder, children):
    words = "root/counter: messages/final_to_parent.py: its report was refused"
    failed = {"choice": "run", "why": "ran", "commissioned": [{"child": "counter", "request": {}, "failed": words}]}
    outcomes = [NAMED, DESIGNED, failed]
    assert _credit(folder, outcomes) == _credit(folder, [NAMED, DESIGNED])
    scripted = _Scripted({"choice": "end", "why": "seen"})
    done = _go(_summary(folder, outcomes), scripted, children)
    assert words in scripted.shown[0]
    assert done["nothing_done"] is True


def test_what_the_root_is_shown_holds_what_a_child_expected_beside_what_its_own_step_printed(folder, children):
    """The child prepared the step and wrote what it expects as a plain number; the root carried the step out at go 4."""

    step = {"command": "python step.py", "expected_lines": 6}
    printed = "copied lines: 4 of 6\n"
    prepared = _ran([], written=[{"where": "step.expected_lines", "value": 6, "why": "only written"}], found={"step": step})
    outcomes = [
        NAMED,
        DESIGNED,
        prepared,
        _carried_out(printed, command=step["command"], exit_code=0),
        _entered([_row(4, episode="root", go=4, printed_by=step["command"])], from_go=4),
    ]
    summary = _summary(folder, outcomes)
    assert summary["episodes"]["counter"]["last_run"]["found"]["step"] == step
    assert summary["carried_out"] == [{"go": 4, "command": step["command"], "exit_code": 0, "output": printed}]
    assert [row["value"] for row in summary["rows"]] == [4]
    scripted = _Scripted({"choice": "end", "why": "seen"})
    _go(summary, scripted, children)
    assert f'"expected_lines": {step["expected_lines"]}' in scripted.shown[0]
    assert json.dumps(printed) in scripted.shown[0]


def test_a_choice_the_root_does_not_have_is_a_go_that_did_nothing_and_carries_what_the_model_gave(folder, children):
    unknown = {"choice": "guess", "why": "no reason", "episode": "counter"}
    done = _go(_summary(folder, [NAMED, DESIGNED]), _Scripted(unknown), children)
    assert done["nothing_done"] is True and "commission" not in done
    assert json.loads(done["rejected"]["gave"]) == unknown


def test_carry_out_runs_the_models_one_command_once_and_the_outcome_holds_what_it_printed(folder, children):
    answer = {"choice": "carry_out", "why": "the step", "command": "python step.py --all"}
    returned = []

    def printed(command):
        returned.append(_command(command, f"ran {command}: lines 4\n", exit_code=3))
        return returned[-1]

    scripted = _Scripted(answer, printed)
    done = _go(_summary(folder, [NAMED, DESIGNED]), scripted, children)
    assert scripted.commands == [answer["command"]]
    assert (done["command"], done["exit_code"], done["output"]) == tuple(returned[0][part] for part in ("command", "exit_code", "output"))
    assert "commission" not in done


def _interrupted(command):
    return [{"tool": "run_command", "library": RUN_COMMAND, "arguments": {"command": command}}]


def test_carry_out_of_a_command_begun_in_a_cut_off_attempt_at_this_go_is_held_back(folder, children):
    command = "python submit.py models/b.pt"
    answer = {"choice": "carry_out", "why": "the step", "command": command}
    summary = _summary(folder, [NAMED, DESIGNED])
    held, other, plain = _Scripted(answer), _Scripted(answer), _Scripted(answer)
    done = _go({**summary, "interrupted": _interrupted(command)}, held, children)
    _go({**summary, "interrupted": _interrupted("python submit.py models/a.pt")}, other, children)
    _go(summary, plain, children)
    assert held.commands == []
    assert done["nothing_done"] is True and done["command"] == command and done["held_back"]
    assert other.commands == plain.commands == [command]


SUBMIT = "python submit.py models/b.pt"


@pytest.mark.parametrize(
    "interrupted",
    [_interrupted(SUBMIT)[0], {**_interrupted(SUBMIT)[0], "raised": "RuntimeError: the terminal went away"}],
    ids=["nothing_came_back", "raised"],
)
@pytest.mark.parametrize("answer", [{"choice": "end", "why": "seen"}, {"choice": "guess", "why": "no reason"}], ids=["end", "refused"])
def test_a_command_cut_off_is_kept_until_a_later_carry_out_of_it_is_held_back_and_then_it_is_carried_out(folder, children, interrupted, answer):
    """The go given "interrupted" chooses something else; it keeps the cut-off command whatever it chose."""

    asked = {"tool": "ask_model", "library": "the library's ask_model", "arguments": {"role": ROOT_ROLE}}
    start = [NAMED, DESIGNED]
    made_again = _Scripted(answer)
    passed_over = _go({**_summary(folder, start), "interrupted": [asked, interrupted]}, made_again, children)
    assert made_again.commands == []
    assert passed_over["cut_off"] == [
        {"command": SUBMIT, **({"raised": interrupted["raised"]} if "raised" in interrupted else {})}
    ]

    # Goes later, with other goes between, a carry_out of that command is held back and sends nothing ...
    looked = [*start, passed_over, _carried_out("todo.txt\n", command="ls lists"), ENDED]
    chosen = {"choice": "carry_out", "why": "the step", "command": SUBMIT}
    held, other = _Scripted(chosen), _Scripted({**chosen, "command": "python submit.py models/a.pt"})
    held_back = _go(_summary(folder, looked), held, children)
    _go(_summary(folder, looked), other, children)
    assert held.commands == [] and other.commands == ["python submit.py models/a.pt"]
    assert held_back["nothing_done"] is True and held_back["command"] == SUBMIT and held_back["held_back"]
    assert SUBMIT in held.shown[0]

    # ... and once held back, choosing it again carries it out.
    again = _Scripted(chosen)
    carried = _go(_summary(folder, [*looked, held_back, ENDED]), again, children)
    assert again.commands == [SUBMIT]
    assert carried["command"] == SUBMIT and "held_back" not in carried


def test_enter_makes_a_row_of_the_carried_out_go_its_one_command_and_its_exit_code(folder, children):
    outcomes = [NAMED, _carried_out("lines 4\n", command="python step.py", exit_code=3)]
    answer = {
        "choice": "enter",
        "why": "the count",
        "from_go": 2,
        "numbers": [{"claim": CLAIM["name"], "value": 4}, {"claim": CLAIM["name"], "value": 6}],
    }
    done = _go(_summary(folder, outcomes), _Scripted(answer), children)
    step = outcomes[1]
    assert [(row["value"], row["episode"], row["run"], row["go"], row["command"]) for row in done["rows"]] == [(4, "root", 1, 2, 1)]
    assert (done["rows"][0]["exit_code"], done["rows"][0]["printed_by"]) == (step["exit_code"], step["command"])
    assert [entry["value"] for entry in done["written"]] == [6]
    assert _credit(folder, [*outcomes, done]) > _credit(folder, outcomes)


HUGE = 10**400  # an int of any size is a finite number; nothing raises on one


@pytest.mark.parametrize("part", ["without_work", "target", "change_that_matters", "weight"])
def test_a_claim_holding_a_huge_number_makes_a_go_that_did_nothing(folder, children, part):
    claim = {**CLAIM, part: HUGE}
    done = _go(_summary(folder, []), _Scripted({**NAMED, "claims": [claim]}), children)
    assert done["nothing_done"] is True
    if "rejected" in done:
        assert done["rejected"]["why"].strip()
    assert _credit(folder, [done]) == _credit(folder, [])


@pytest.mark.parametrize("printed", ["lines 4\n", f"{HUGE}\n"], ids=["not_printed", "printed"])
def test_an_enter_holding_a_huge_number_adds_nothing_and_a_refusal_says_why(folder, children, printed):
    outcomes = [NAMED, _carried_out(printed, command="python count.py")]
    answer = {"choice": "enter", "why": "the count", "from_go": 2, "numbers": [{"claim": CLAIM["name"], "value": HUGE}]}
    done = _go(_summary(folder, outcomes), _Scripted(answer), children)
    assert all(row["value"] != HUGE for row in done.get("rows", []))
    if "rejected" in done:
        assert done["rejected"]["why"].strip()
    assert _credit(folder, [*outcomes, json.loads(json.dumps(done))]) == _credit(folder, outcomes)
    # The next go is made on a summary holding it, and shows it.
    after = _Scripted({"choice": "end", "why": "seen"})
    _go(_summary(folder, [*outcomes, done]), after, children)
    assert str(HUGE) in after.shown[0]


@pytest.mark.parametrize("printed", [10**300, HUGE], ids=["a_float_holds_it", "past_a_float"])
def test_a_report_row_counts_exactly_when_a_float_holds_its_value_and_one_past_that_stands_apart_with_why(folder, children, printed):
    before = [NAMED, DESIGNED]
    report = {"found": {"count": {"claim": CLAIM["name"], "value": printed, "go": 1, "command": 1}}, "not_settled": {}, "needs": []}
    taken = root_read.read_from_child("counter", report, _summary(folder, before), _counted(output=f"{printed}\n"))
    assert [row["value"] for row in taken["rows"]] == [printed]
    outcomes = [*before, json.loads(json.dumps({"choice": "run", "why": "ran", "commissioned": [_commissioned("counter", taken)]}))]
    summary = _summary(folder, outcomes)
    weighed = printed <= sys.float_info.max
    assert [row["value"] for row in summary["rows"]] == ([printed] if weighed else [])
    assert [entry["value"] for entry in summary["not_weighed"]] == ([] if weighed else [printed])
    assert all(entry["why"].strip() for entry in summary["not_weighed"])
    assert (_credit(folder, outcomes) > _credit(folder, before)) is weighed
    # The next go is made on that summary, and shows the number.
    after = _Scripted({"choice": "end", "why": "seen"})
    _go(summary, after, children)
    assert str(printed) in after.shown[0]


def test_look_inside_shows_each_chosen_go_by_its_number_with_the_commands_the_library_ran(folder, children):
    ran = _ran([])
    answer = {"choice": "look_inside", "why": "see", "episode": "counter", "goes": [2, 1], "text": "whole"}
    done = _go(_summary(folder, [NAMED, DESIGNED, ran]), _Scripted(answer), children)
    by_number = {entry["go"]: entry for entry in COUNTER_GOES}
    assert [shown["go"] for shown in done["shown"]] == [2, 1]
    for shown in done["shown"]:
        assert shown["outcome"] == by_number[shown["go"]]["outcome"]
        assert shown["commands"] == commands_of(by_number[shown["go"]])
    assert "lines 6\n" not in [command["output"] for shown in done["shown"] for command in shown["commands"]]
    every = _go(_summary(folder, [NAMED, DESIGNED, ran]), _Scripted({**answer, "goes": "all"}), children)
    assert [shown["go"] for shown in every["shown"]] == [entry["go"] for entry in COUNTER_GOES]


def test_a_refused_model_answer_is_a_go_that_did_nothing_and_carries_what_the_model_gave_and_why(folder, children):
    gave = '{"choice": "answer"}'

    async def refuses(role, instructions, text, admit, form):
        raise Rejection("malformed_part", "choice", "no such choice", gave)

    done = asyncio.run(root_task.go(_summary(folder, [NAMED]), {"ask_model": refuses}, children))
    assert done["nothing_done"] is True
    assert done["rejected"]["gave"] == gave
    assert "no such choice" in done["rejected"]["why"]


def _private_loads():
    return sorted(name for name in sys.modules if name.startswith("_episode_folder_"))


def test_goes_that_read_a_built_folder_leave_no_load_of_it_behind(folder, children):
    summary = _summary(folder, [NAMED, DESIGNED])
    before = _private_loads()
    shown = []
    for _ in range(3):
        scripted = _Scripted({"choice": "end", "why": "nothing further"})
        _go(summary, scripted, children)
        shown.extend(scripted.shown)
    assert all(BUILT_GOAL in text for text in shown)
    assert _private_loads() == before


# The form of the answer, which goes to the model service with each ask.

READ = {"choice": "read_task", "why": "see what the statement says the work is judged on"}
JUDGED = {"quantity": "lines in done.txt", "sentence": "Report how many lines done.txt holds."}


def _listing(entries):
    """A reply to read_task's question that lists ``entries``, written to the form that goes with the question."""

    (part,) = root_task.READ_TASK_SCHEMA["required"]
    return {part: entries}


def _replies_shown():
    """Every whole reply the words of read_task's question show its model, each on a line of its own."""

    return [json.loads(line) for line in root_task.READ_TASK_INSTRUCTIONS.splitlines() if line.startswith("{")]


def _choice_names(scripted):
    """The choices the form of the root's one ask of a choice names."""

    (form,) = scripted.model.forms(ROOT_ROLE)
    return form["properties"]["choice"]["enum"]


def _refused_as_no_choice(done):
    return done.get("rejected", {}).get("why", "").startswith("at choice:")


def _parts_in_words(name):
    """The parts, in order, of the form the root's words give its model for the choice ``name``."""

    opening = f'{{"choice": "{name}"'
    assert opening in root_task.CHOICES, f"the root's words give no form for the choice {name}"
    form = root_task.CHOICES[root_task.CHOICES.index(opening) :].splitlines()[0]
    return re.findall(r'"(\w+)": ', form)


def test_every_ask_the_root_makes_carries_the_form_of_its_answer(folder, children):
    """A go that chooses read_task asks twice, its choice and then its question to the statement, each with a form."""

    scripted = _Scripted(READ, judged=_listing([JUDGED]))
    done = _go(_summary(folder, []), scripted, children)
    assert [entry["quantity"] for entry in done["found"]] == [JUDGED["quantity"]]
    assert [ask["role"] for ask in scripted.model.asks] == [ROOT_ROLE, root_task.READ_TASK_ROLE]
    # Every Responses service takes an object at the top of a form, where some refuse a list there, and a request
    # the service refuses fails the root's run: so every form is one, the form of a reply that is a list too.
    assert [ask["form"]["type"] for ask in scripted.model.asks] == ["object"] * len(scripted.model.asks)


def test_the_form_of_a_choice_names_exactly_the_choices_the_root_carries_out_and_its_words_give_each_its_form(folder, children):
    scripted = _Scripted({"choice": "end", "why": "seen"})
    _go(_summary(folder, [NAMED, DESIGNED]), scripted, children)
    (form,) = scripted.model.forms(ROOT_ROLE)
    names = _choice_names(scripted)
    assert sorted(names) == sorted(root_task.CARRY)
    # The form holds the parts every reply opens with: each is required, and the words open every choice with them.
    required = form["required"]
    assert list(form["properties"]) == required
    for name in names:
        assert _parts_in_words(name)[: len(required)] == required, name


def test_a_reply_naming_a_choice_of_the_form_is_taken_as_that_choice_and_any_other_name_is_refused_as_no_choice(folder, children):
    """A choice named with none of its further parts may be refused for the missing part, never as no choice."""

    summary = _summary(folder, [NAMED, DESIGNED])
    asked = _Scripted({"choice": "end", "why": "seen"})
    _go(summary, asked, children)
    names = _choice_names(asked)
    for name in names:
        done = _go(summary, _Scripted({"choice": name, "why": "try it"}, judged=_listing([])), children)
        assert not _refused_as_no_choice(done), name
        assert done.get("choice", name) == name
    unnamed = "_".join(names) + "_"
    assert _refused_as_no_choice(_go(summary, _Scripted({"choice": unnamed, "why": "try it"}), children))


def test_read_task_asks_for_an_object_holding_a_list_whose_entries_must_hold_exactly_what_it_refuses_an_entry_without(folder, children):
    def read(reply):
        scripted = _Scripted(READ, judged=reply)
        return _go(_summary(folder, []), scripted, children), scripted.model.forms(root_task.READ_TASK_ROLE)

    done, (form,) = read(_listing([JUDGED]))
    # The form requires one part, a list. A reply written to it is read, one whose list is empty too.
    (part,) = form["required"]
    assert form["properties"][part]["type"] == "array"
    assert [{name: entry[name] for name in JUDGED} for entry in done["found"]] == [JUDGED]
    assert read(_listing([]))[0]["found"] == []
    # The list standing alone is not the form, nor is one entry that stands in no list: each is refused.
    for reply in ([JUDGED], JUDGED, _listing(JUDGED)):
        assert read(reply)[0]["nothing_done"] is True, reply
    without = {name: _listing([{kept: text for kept, text in JUDGED.items() if kept != name}]) for name in JUDGED}
    required = form["properties"][part]["items"]["required"]
    assert set(required) == {name for name, reply in without.items() if "rejected" in read(reply)[0]}
    # The reply the words show the model is written to the form, and is read.
    shown = _replies_shown()
    assert shown and all(part in reply and "rejected" not in read(reply)[0] for reply in shown)
