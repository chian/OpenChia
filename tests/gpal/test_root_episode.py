"""Behaviour of GPAL's root Episode folder taken alone, with made-up outcomes, records and scripted tools.

The root loads as a folder; its credit is nothing before a row is entered, a
number the named command printed raises it and one only written does not, and a
row from the root's own carry_out counts as a result. A design or run go
returns a commission and holds no child: the system runs the child inside that
same go. Its estimator reads end as an observed zero, a look as no observation,
a go that commissions design_child as an attempt, and can stop a root that
never named a claim.
"""

from __future__ import annotations

import asyncio
from pathlib import Path

import pytest

from gpal.episodic_workflow.episode_support.model_asking import Rejection
from gpal.config import settings_from
from gpal.episodic_workflow.root import task as root_task
from gpal.episodic_workflow.root.messages import read_from_child as root_read
from method_loop import episode_folder_run
from method_loop.episode_folder import load, problems
from method_loop.episode_folder_messages import message_problems, report_problems

ROOT = Path(__file__).resolve().parents[2] / "gpal" / "episodic_workflow" / "root"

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
    "commissioned": [
        _commissioned(
            "design_child",
            {"found": {"episode": "counter", "checks": {}}, "not_settled": {}, "needs": []},
            {"name": "counter"},
        )
    ],
}


def _row(value, episode="counter", run=1, go=0, command=0):
    return {
        "claim": CLAIM["name"],
        "value": value,
        "episode": episode,
        "run": run,
        "go": go,
        "command": command,
        "printed_by": "python count.py",
    }


def _ran(rows, run=1, written=()):
    taken = {"found": {}, "not_settled": {}, "needs": [], "rows": list(rows), "written": list(written)}
    return {"choice": "run", "why": "ran", "commissioned": [_commissioned("counter", taken)]}


def _carried_out(output="lines 4\n"):
    return {"choice": "carry_out", "why": "the step", "command": "python step.py", "exit_code": 0, "output": output}


def _entered(rows, written=()):
    return {"choice": "enter", "why": "the numbers", "from_go": 3, "rows": list(rows), "written": list(written)}


@pytest.fixture(autouse=True)
def supplies():
    """What a run supplies every Episode of it; the root reads its settings from them."""

    token = episode_folder_run._SUPPLIES.set({"settings": settings_from({})})
    yield
    episode_folder_run._SUPPLIES.reset(token)


@pytest.fixture(scope="module")
def folder():
    return load(ROOT)


def _summary(folder, outcomes):
    return folder.parts["internal_summary"].internal_summary({"task": TASK}, outcomes)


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


def test_a_report_number_becomes_a_row_only_when_the_command_it_names_printed_it(folder):
    summary = _summary(folder, [NAMED, DESIGNED])
    goes = [{"commands": [{"command": "python count.py", "output": "lines 4\n", "exit_code": 0}]}]
    named = {"claim": CLAIM["name"], "go": 0, "command": 0}
    report = {"found": {"count": {**named, "value": 4}, "hoped": {**named, "value": 6}}, "not_settled": {}, "needs": []}
    taken = root_read.read_from_child("counter", report, summary, goes)
    assert [row["value"] for row in taken["rows"]] == [4]
    assert [entry["value"] for entry in taken["written"]] == [6]
    outcome = {"choice": "run", "why": "ran", "commissioned": [_commissioned("counter", taken)]}
    assert _credit(folder, [NAMED, DESIGNED, outcome]) > _credit(folder, [NAMED, DESIGNED])


def test_a_row_from_the_roots_own_carry_out_counts_as_a_result(folder):
    outcomes = [NAMED, _carried_out(), _entered([_row(4, episode="root", run=1, go=3)])]
    assert _credit(folder, outcomes) > _credit(folder, [NAMED, _carried_out()])


def test_a_number_entered_but_not_traced_adds_nothing(folder):
    written = [{"where": "claims[0]", "value": 6, "why": "6 was never printed by a command that ran"}]
    assert _credit(folder, [NAMED, _carried_out(), _entered([], written=written)]) == _credit(folder, [NAMED, _carried_out()])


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


def test_what_the_root_is_shown_holds_expected_and_actual_side_by_side(folder):
    summary = _summary(folder, [NAMED, _carried_out("lines 4\n"), _entered([_row(4, episode="root", go=3)])])
    assert summary["rows"][0]["value"] == 4
    assert summary["sheets"][CLAIM["name"]]["stands_at"] == 4


def test_report_gives_every_asked_piece_or_why_not(folder):
    final = folder.parts["final_to_parent"]
    asked = list(final.OFFERS)
    report = final.final_to_parent(_summary(folder, [NAMED, DESIGNED]), asked)
    assert all(piece in report["found"] or piece in report["not_settled"] for piece in asked)
    assert report_problems(folder, asked, report) == []


# The estimator.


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
    return estimator.fit(record, estimator.SETTINGS)


def _stops(folder, record):
    estimator = folder.parts["yield_estimator"]
    result = estimator.fit(record, estimator.SETTINGS)
    return result["fitted"] and estimator.should_stop(result, estimator.SETTINGS)


def test_estimator_is_not_fitted_on_goes_that_are_no_observation(folder):
    record = [_entry(1, NAMED, 0.0, 0.0)]
    for choice in ("read_task", "look_inside", "read_task", "look_inside", "read_task"):
        record = _then(record, {"choice": choice})
    assert _fit(folder, record)["fitted"] is False


def test_a_look_is_no_observation(folder):
    base = _attempts(0.4, 0.3, 0.2)
    looked = [base[0]]
    for entry in base[1:]:
        looked = _then(looked, {"choice": "look_inside", "episode": "counter", "shown": []})
        looked.append(entry)
    looked = _then(looked, {"choice": "read_task", "found": []})
    plain, seen = _fit(folder, base), _fit(folder, looked)
    assert plain["fitted"] and seen["fitted"]
    assert seen["expected_next_gain"] == pytest.approx(plain["expected_next_gain"])
    assert seen["upper"] == pytest.approx(plain["upper"])


def test_end_is_an_observed_zero(folder):
    base = _attempts(0.4, 0.3, 0.2)
    ended = _then(base, {"choice": "end", "why": "nothing further", "nothing_done": True})
    plain, seen = _fit(folder, base), _fit(folder, ended)
    assert seen["fitted"]
    assert seen["expected_next_gain"] < plain["expected_next_gain"]


def test_a_root_that_never_named_a_claim_and_only_chose_end_is_observed_and_can_be_stopped(folder):
    ending = {"choice": "end", "why": "nothing further", "nothing_done": True}
    record, fits = [], []
    for go in range(1, 31):
        record = [*record, _entry(go, ending, 0.0, 0.0)]
        fits.append(_fit(folder, record))
    fitted = [fit for fit in fits if fit["fitted"]]
    assert fitted
    gains = [fit["expected_next_gain"] for fit in fitted]
    assert gains == sorted(gains, reverse=True)
    assert _stops(folder, record)


def test_a_root_that_only_keeps_designing_is_observed_as_attempts_that_earned_nothing(folder):
    designing = {"choice": "design", "why": "again", "commissioned": DESIGNED["commissioned"]}
    base = _attempts(0.4, 0.3, 0.2)
    keeps_designing = base
    for _ in range(3):
        keeps_designing = _then(keeps_designing, designing)
    looking = base
    for _ in range(3):
        looking = _then(looking, {"choice": "look_inside", "episode": "counter", "shown": []})
    designed, looked, plain = _fit(folder, keeps_designing), _fit(folder, looking), _fit(folder, base)
    assert designed["fitted"]
    assert designed["expected_next_gain"] < looked["expected_next_gain"] == pytest.approx(plain["expected_next_gain"])


def test_end_alone_after_one_attempt_does_not_stop_the_root(folder):
    record = _then(_attempts(0.02), {"choice": "end", "why": "x", "nothing_done": True})
    assert not _stops(folder, record)


def test_stop_follows_what_is_left_to_earn(folder):
    estimator = folder.parts["yield_estimator"]
    nearly_all_left = _fit(folder, _attempts(0.02, 0.02, 0.02))
    nothing_left = _fit(folder, _attempts(1.0, 0.6, 0.4))
    assert nearly_all_left["fitted"] and nothing_left["fitted"]
    assert not estimator.should_stop(nearly_all_left, estimator.SETTINGS)
    assert estimator.should_stop(nothing_left, estimator.SETTINGS)
    assert nothing_left["upper"] <= nearly_all_left["upper"]


def test_the_estimator_reads_a_run_that_failed_as_an_attempt_that_added_nothing(folder):
    base = _attempts(0.4, 0.3, 0.2)
    failed = _then(base, {"choice": "run", "commissioned": [{"child": "counter", "request": {}, "failed": "its report was refused"}]})
    nothing = _then(base, {"choice": "run", "commissioned": [_commissioned("counter", {"rows": []})]})
    plain, seen, flat = _fit(folder, base), _fit(folder, failed), _fit(folder, nothing)
    assert seen["fitted"] and seen["expected_next_gain"] < plain["expected_next_gain"]
    assert seen["expected_next_gain"] == pytest.approx(flat["expected_next_gain"])


# A go commissions; it never holds a child. The system runs the child inside that same go.

BUILT_FILES = {
    "goal.py": 'GOAL = "Count the lines."\nRESULT = "The count."\n',
    "task.py": "async def go(summary, tools, children):\n    return {'nothing_done': True}\n",
    "credit.py": 'MEANING = "How many lines are counted."\n\n\ndef credit(summary):\n    return 0.0\n',
    "yield_estimator.py": (
        'FORMULA = "none"\nSETTINGS = {}\n\n\n'
        'def fit(record, settings):\n    return {"fitted": False, "expected_next_gain": None, "upper": None}\n\n\n'
        "def should_stop(fit_result, settings):\n    return True\n"
    ),
    "episode.py": "TOOLS = {}\n",
    "messages/read_from_parent.py": (
        'ACCEPTS = {"directory": "where the files are"}\nREQUIRED = ("directory",)\n\n\n'
        'def read_from_parent(message):\n    return {"directory": message["given"]["directory"]}\n'
    ),
    "messages/internal_summary.py": "def internal_summary(given, outcomes):\n    return {}\n",
    "messages/final_to_parent.py": (
        'OFFERS = {"count": "the count"}\n\n\n'
        "def final_to_parent(summary, asked):\n"
        '    return {"found": {}, "not_settled": {piece: "nothing counted" for piece in asked}, "needs": []}\n'
    ),
}


class _Children:
    """What a root go receives as ``children``: information only. It has no way to run, start, wait for, stop or reach a child."""

    def __init__(self, directory):
        self.folder = directory

    def names(self):
        return sorted(path.name for path in Path(self.folder).iterdir())

    def goes(self, name):
        return [{"commands": [{"command": "python count.py", "output": "lines 4\n", "exit_code": 0}]}]


@pytest.fixture
def children(tmp_path):
    for name, text in BUILT_FILES.items():
        path = tmp_path / "counter" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    assert problems(tmp_path / "counter") == []
    return _Children(tmp_path)


def _choosing(answer):
    """Tools whose ask_model puts one answer through the root's own admission, as the model's choice would be."""

    async def ask_model(role, instructions, text, admit):
        return admit(answer)

    async def run_command(command):
        return {"command": command, "exit_code": 0, "output": "lines 4\n"}

    return {"ask_model": ask_model, "run_command": run_command}


def _run_answer(given=None):
    run = {
        "episode": "counter",
        "settle": "count the lines",
        "for": "to enter the count",
        "asked": ["count"],
        "given": {"directory": "."} if given is None else given,
    }
    return {"choice": "run", "why": "see the count", "runs": [run]}


def _commissions(done):
    return {commission["child"]: commission["request"] for commission in done["commission"]}


def test_a_run_go_returns_a_commission_of_the_built_episode_and_holds_no_child(folder, children):
    summary = _summary(folder, [NAMED, DESIGNED])
    done = asyncio.run(root_task.go(summary, _choosing(_run_answer()), children))
    request = _commissions(done)["counter"]
    assert list(_commissions(done)) == ["counter"]
    assert request["given"] == {"directory": "."} and request["asked"] == ["count"]
    assert "commissioned" not in done and "taken" not in done


def test_a_design_go_returns_a_commission_of_design_child_and_holds_no_child(folder, children):
    answer = {"choice": "design", "why": "build it", "name": "tally", "settle": "a count", "parent_needs": "the count", "known": "lists/"}
    done = asyncio.run(root_task.go(_summary(folder, [NAMED]), _choosing(answer), children))
    request = _commissions(done)["design_child"]
    assert list(_commissions(done)) == ["design_child"]
    assert request["name"] == "tally" and request["settle"] == "a count"
    assert Path(request["directory"]).is_absolute()


def test_what_a_report_needed_is_met_by_what_is_commissioned_next(folder, children):
    needed = {"found": {}, "not_settled": {}, "needs": [{"what": "a bigger directory", "why": "the files ran out"}]}
    first = {
        "choice": "run",
        "why": "ran",
        "commissioned": [_commissioned("counter", {**needed, "rows": [], "written": []})],
    }
    summary = _summary(folder, [NAMED, DESIGNED, first])
    done = asyncio.run(root_task.go(summary, _choosing(_run_answer(given={"directory": "big"})), children))
    assert _commissions(done)["counter"]["given"] == {"directory": "big"}


def test_a_run_that_failed_is_shown_to_the_next_choice_and_holds_nothing(folder, children):
    failed = {
        "choice": "run",
        "why": "ran",
        "commissioned": [
            {"child": "counter", "request": {}, "failed": "root/counter: messages/final_to_parent.py: its report was refused"}
        ],
    }
    outcomes = [NAMED, DESIGNED, failed]
    assert _credit(folder, outcomes) == _credit(folder, [NAMED, DESIGNED])
    shown = []

    async def ask_model(role, instructions, text, admit):
        shown.append(text)
        return admit({"choice": "end", "why": "seen"})

    done = asyncio.run(root_task.go(_summary(folder, outcomes), {"ask_model": ask_model}, children))
    assert "its report was refused" in shown[0]
    assert done["nothing_done"] is True


def test_a_choice_the_root_does_not_have_is_a_go_that_did_nothing_and_commissions_nothing(folder, children):
    unknown = {"choice": "guess", "why": "no reason", "episode": "counter"}
    done = asyncio.run(root_task.go(_summary(folder, [NAMED, DESIGNED]), _choosing(unknown), children))
    assert done["nothing_done"] is True and "commission" not in done and done["rejected"]["why"]


def test_carry_out_runs_one_exact_command_itself_and_the_outcome_holds_what_it_printed(folder, children):
    answer = {"choice": "carry_out", "why": "the step", "command": "python step.py"}
    done = asyncio.run(root_task.go(_summary(folder, [NAMED, DESIGNED]), _choosing(answer), children))
    assert (done["command"], done["exit_code"], done["output"]) == ("python step.py", 0, "lines 4\n")
    assert "commission" not in done


def test_a_refused_model_answer_is_a_go_that_did_nothing_and_says_what_was_refused(folder, children):
    async def ask_model(role, instructions, text, admit):
        raise Rejection("malformed_part", "choice", "no such choice", {"choice": "answer"})

    done = asyncio.run(root_task.go(_summary(folder, [NAMED]), {"ask_model": ask_model}, children))
    assert done["nothing_done"] is True and done["rejected"]["why"]
