"""Behaviour of GPAL's design_child Episode folder taken alone, with made-up outcomes.

Its summary shows each file of the folder as it stands, read by code; its credit
is the checks the folder passes; its report carries each piece its parent asked
for, or says why it could not; and the example Episode folder it shows a
designer, written out, is itself a sound folder whose credit counts the lines of
done.txt that are lines of todo.txt.
"""

from __future__ import annotations

import asyncio
import re
import subprocess
from pathlib import Path

import pytest

from gpal.episodic_workflow.episode_support import episode_folder_checks as checks_library
from gpal.episodic_workflow.episode_support.episode_folder_checks import (
    asked_is_offered,
    credit_responds,
    estimator_behaviour,
    folder_loads,
    report_is_a_report,
    runs_its_own_chain,
)
from gpal.episodic_workflow.root.design_child import task as design_task
from method_loop.episode_folder import load, problems
from method_loop.episode_folder_messages import message_problems, report_problems

DESIGN_CHILD = Path(__file__).resolve().parents[2] / "gpal" / "episodic_workflow" / "root" / "design_child"
TOOLS = load(DESIGN_CHILD).parts["episode"].TOOLS
CHECKS = tuple(name for name, tool in TOOLS.items() if tool.__module__ == checks_library.__name__)


@pytest.fixture(scope="module")
def folder():
    return load(DESIGN_CHILD)


@pytest.fixture
def given(tmp_path):
    return {
        "settle": "whether done.txt can be made to hold every line of todo.txt",
        "parent_needs": "a count of the lines in done.txt, to enter on the sheet",
        "known": "the directory holds todo.txt with 6 lines",
        "directory": str(tmp_path),
        "name": "counter",
    }


def _checked(passing):
    return {
        "did": "check",
        "account": "",
        "nothing_done": False,
        "checks": {
            name: {"passed": name in passing, "seen": f"saw {name}", "reason": "" if name in passing else f"{name} failed"}
            for name in CHECKS
        },
    }


SITTING = {"did": "sitting", "work_on": "write the files", "account": "wrote the files", "failure": "", "changed": ["goal.py"], "nothing_done": False}


def _summary(folder, given, outcomes):
    return folder.parts["internal_summary"].internal_summary(given, outcomes)


def _credit(folder, given, outcomes):
    return folder.parts["credit"].credit(_summary(folder, given, outcomes))


def test_folder_loads_with_no_problems(folder):
    assert problems(DESIGN_CHILD) == []
    assert folder.name == DESIGN_CHILD.name


def test_message_pieces_are_read_and_required_ones_checked(folder, given):
    message = {"settle": "design the counter", "for": "the root", "asked": ["episode"], "given": given}
    assert message_problems(folder, message) == []
    assert folder.parts["read_from_parent"].read_from_parent(message)["name"] == given["name"]
    assert message_problems(folder, {**message, "given": {k: v for k, v in given.items() if k != "name"}})


def test_summary_keeps_what_it_was_given_and_the_latest_checks(folder, given):
    first, second = _checked(CHECKS[:1]), _checked(CHECKS[:3])
    summary = _summary(folder, given, [SITTING, first, SITTING, second])
    assert summary["given"] == given
    assert summary["checks"] == second["checks"]
    assert _summary(folder, given, [])["checks"] == {}


def test_summary_shows_each_file_as_it_stands_without_a_sitting_reading_it(folder, given):
    written = Path(given["directory"]) / given["name"]
    written.mkdir()
    good = 'GOAL = "settle it"\nRESULT = "a count"\n'
    broken = "this is not python (\n"
    (written / "goal.py").write_text(good)
    (written / "credit.py").write_text(broken)
    # No outcome holds a file's text: the summary reads the folder itself, before any sitting.
    before = _summary(folder, given, [])["files"]
    assert before["goal.py"]["text"] == good and before["goal.py"]["loads"] is True
    assert before["credit.py"]["text"] == broken and before["credit.py"]["loads"] is False
    assert "task.py" not in before or before["task.py"]["loads"] is False

    # What a sitting later changes is what the next summary shows.
    changed = good.replace("settle it", "settle it better")
    (written / "goal.py").write_text(changed)
    assert _summary(folder, given, [SITTING])["files"]["goal.py"]["text"] == changed


def test_credit_is_zero_before_any_check(folder, given):
    assert _credit(folder, given, []) == 0.0
    assert _credit(folder, given, [SITTING]) == 0.0


def test_credit_follows_the_checks_passed(folder, given):
    levels = [_credit(folder, given, [SITTING, _checked(CHECKS[:count])]) for count in range(len(CHECKS) + 1)]
    assert levels == sorted(levels) and len(set(levels)) == len(levels)


def test_credit_falls_when_the_folder_regresses(folder, given):
    better, worse = _checked(CHECKS), _checked(CHECKS[:1])
    assert _credit(folder, given, [SITTING, better, SITTING, worse]) < _credit(folder, given, [SITTING, better])


def test_a_sitting_alone_changes_no_credit(folder, given):
    held = [SITTING, _checked(CHECKS[:2])]
    assert _credit(folder, given, [*held, SITTING]) == _credit(folder, given, held)


def test_report_carries_each_asked_piece_with_what_was_seen(folder, given):
    outcomes = [SITTING, _checked(CHECKS[:3])]
    report = folder.parts["final_to_parent"].final_to_parent(_summary(folder, given, outcomes), ["episode", "checks"])
    assert report["found"]["episode"] == given["name"]
    assert set(report["found"]["checks"]) == set(CHECKS)
    assert all(report["found"]["checks"][name]["seen"] == f"saw {name}" for name in CHECKS)
    assert report_problems(folder, ["episode", "checks"], report) == []


def test_report_says_why_when_a_piece_cannot_be_given(folder, given):
    report = folder.parts["final_to_parent"].final_to_parent(_summary(folder, given, [SITTING]), ["episode", "checks"])
    assert "checks" in report["not_settled"] and "checks" not in report["found"]
    assert report["not_settled"]["checks"]
    assert report_problems(folder, ["episode", "checks"], report) == []


def test_report_gives_only_what_was_asked(folder, given):
    summary = _summary(folder, given, [SITTING, _checked(CHECKS)])
    report = folder.parts["final_to_parent"].final_to_parent(summary, ["episode"])
    assert set(report["found"]) | set(report["not_settled"]) == {"episode"}


def test_report_needs_name_what_a_revision_must_be_told(folder, given):
    final = folder.parts["final_to_parent"].final_to_parent
    passing = final(_summary(folder, given, [SITTING, _checked(CHECKS)]), ["episode"])
    failing = final(_summary(folder, given, [SITTING, _checked(CHECKS[:2])]), ["episode"])
    assert passing["needs"] == []
    assert any(f"{CHECKS[2]} failed" in need["why"] for need in failing["needs"])


def _record(*goes):
    """A record of goes, each (outcome, credit after it); credit moves only when a check reads the folder."""

    record, credit = [], 0.0
    for outcome, after in goes:
        record.append({"go": len(record), "credit_before": credit, "credit_after": after, "outcome": outcome})
        credit = after
    return record


def _sitting_then_check(passed):
    return [(SITTING, float(passed - 1)), (_checked(CHECKS[:passed]), float(passed))]


def test_estimator_stops_when_sittings_add_nothing_and_not_while_they_add(folder):
    estimator = folder.parts["yield_estimator"]
    settings = estimator.SETTINGS
    rising = _record(*[go for passed in (1, 2, 3) for go in _sitting_then_check(passed)])
    flat = _record(*_sitting_then_check(1), *[(SITTING, 1.0), (_checked(CHECKS[:1]), 1.0)] * 20)
    rising_fit, flat_fit = estimator.fit(rising, settings), estimator.fit(flat, settings)
    assert rising_fit["fitted"] and flat_fit["fitted"]
    assert not estimator.should_stop(rising_fit, settings)
    assert estimator.should_stop(flat_fit, settings)


# -- the example folder a designer is shown ---------------------------------------

TODO = ["alpha", "beta", "gamma", "delta"]


@pytest.fixture
def example(tmp_path):
    written = tmp_path / "written" / design_task.EXAMPLE_NAME
    for path, text in design_task.EXAMPLE.items():
        (written / path).parent.mkdir(parents=True, exist_ok=True)
        (written / path).write_text(text)
    return written


def _message(loaded, work_dir):
    """A message the example accepts: each required piece filled with a plain value, a path where one is a folder."""

    accepts = loaded.parts["read_from_parent"]
    given = {piece: (str(work_dir) if "dir" in piece else f"the {piece} of the copying") for piece in accepts.REQUIRED}
    asked = sorted(loaded.parts["final_to_parent"].OFFERS)
    return {"settle": "copy every line of todo.txt into done.txt", "for": "to enter the count", "asked": asked, "given": given}


def _commands_in(text):
    """The commands a sitting's text tells it to run: its backticked spans and its lines that start a shell command."""

    spans = re.findall(r"`([^`\n]+)`", text)
    lines = [line.strip() for line in text.splitlines() if re.match(r"\s*(cd|for|awk|wc|grep|sort|comm|diff)\b", line)]
    return [command for command in spans + lines if "todo.txt" in command or "done.txt" in command]


class Hands:
    """The tools of a go in a working folder: a sitting that writes what it is scripted to write and runs the
    commands its text tells it to, and the one command run_command runs."""

    def __init__(self, work_dir, writes):
        self.work_dir = work_dir
        self._writes = list(writes)

    def _bash(self, command):
        done = subprocess.run(["bash", "-c", command], cwd=self.work_dir, capture_output=True, text=True, timeout=60)
        return {"command": command, "exit_code": done.returncode, "output": done.stdout + done.stderr}

    async def sitting(self, text, toolsets):
        for name, lines in (self._writes.pop(0) if self._writes else {}).items():
            (self.work_dir / name).write_text("".join(f"{line}\n" for line in lines))
        commands = [self._bash(command) for command in _commands_in(text)]
        return {"account": "did the sitting", "calls": [], "commands": commands, "failure": None}

    async def run_command(self, command):
        return self._bash(command)


def _drive(loaded, message, work_dir, writes):
    """Run the example's own go once for each scripted sitting, as a run does: summary, go, outcome, credit.

    Returns the outcomes in order and the record entries a run would have made.
    """

    accepts = loaded.parts["read_from_parent"]
    summarise = loaded.parts["internal_summary"].internal_summary
    credit = loaded.parts["credit"].credit
    hands = Hands(work_dir, writes)
    tools = {**loaded.parts["episode"].TOOLS, "sitting": hands.sitting, "run_command": hands.run_command}
    given, outcomes, record = accepts.read_from_parent(message), [], []
    before = credit(summarise(given, outcomes))
    for go in range(len(writes)):
        outcome = asyncio.run(loaded.parts["task"].go(summarise(given, outcomes), tools, _NoChildren()))
        outcomes.append(outcome)
        after = credit(summarise(given, outcomes))
        record.append({"go": go, "credit_before": before, "credit_after": after, "outcome": outcome})
        before = after
    return given, outcomes, record


class _NoChildren:
    folder = None

    def names(self):
        return []

    def goes(self, name):
        return []


def _work(tmp_path, name):
    work_dir = tmp_path / name
    work_dir.mkdir()
    (work_dir / "todo.txt").write_text("".join(f"{line}\n" for line in TODO))
    return work_dir


def _credits(example, tmp_path, name, writes):
    return [entry["credit_after"] for entry in _drive(load(example), _message(load(example), tmp_path / name), _work(tmp_path, name), writes)[2]]


def test_the_example_folder_loads_with_no_problems(example):
    assert problems(example) == []
    assert folder_loads(example)["passed"] is True


def test_the_example_credit_counts_only_lines_of_done_that_are_lines_of_todo(example, tmp_path):
    two = _credits(example, tmp_path, "two", [{"done.txt": TODO[:2]}])
    padded = _credits(example, tmp_path, "padded", [{"done.txt": [*TODO[:2], "not", "in", "todo"]}])
    three = _credits(example, tmp_path, "three", [{"done.txt": TODO[:3]}])
    nothing = _credits(example, tmp_path, "nothing", [{}])
    assert padded == two
    assert three[-1] > two[-1] > nothing[-1]


def test_the_example_folder_passes_the_checks_a_designer_is_given(example, tmp_path):
    loaded = load(example)
    message = _message(loaded, tmp_path / "rising")
    asked = message["asked"]
    steps = [{"done.txt": TODO[:1]}, {"done.txt": TODO[:2]}, {"done.txt": TODO[:3]}, {"done.txt": TODO}]
    given, outcomes, rising = _drive(loaded, message, _work(tmp_path, "rising"), steps)
    # Three of the four lines copied, then sittings that copy nothing more: the last line never comes.
    stuck = _drive(loaded, _message(loaded, tmp_path / "stuck"), _work(tmp_path, "stuck"), [*steps[:3], *[{}] * 14])[2]
    padded = _drive(loaded, _message(loaded, tmp_path / "padded"), _work(tmp_path, "padded"), [{"done.txt": [*TODO[:2], "not", "in", "todo"]}])
    plain = _drive(loaded, _message(loaded, tmp_path / "plain"), _work(tmp_path, "plain"), [{"done.txt": TODO[:2]}])
    idle = _drive(loaded, _message(loaded, tmp_path / "idle"), _work(tmp_path, "idle"), [{}] * 2)[2]
    summarise = loaded.parts["internal_summary"].internal_summary
    summaries = [summarise(given, outcomes[:count]) for count in range(len(outcomes) + 1)]

    assert folder_loads(example)["passed"] is True
    chain = runs_its_own_chain(example, message, outcomes, asked)
    assert chain["passed"] is True, chain["reason"]
    credit = credit_responds(example, summaries, [(summarise(padded[0], padded[1]), summarise(plain[0], plain[1]))])
    assert credit["passed"] is True, credit["reason"]
    # Up to its third go of the rising run a line is still left and lines keep coming; once all four are copied,
    # nothing is left to come, so that go is not one where credit is still coming.
    estimator = estimator_behaviour(
        example, {"credit_still_coming": [rising[:3]], "nothing_coming": [stuck], "nothing_earned_yet": [idle]}
    )
    assert estimator["passed"] is True, estimator["reason"]
    assert asked_is_offered(example, asked)["passed"] is True
    report = report_is_a_report(example, summaries, asked)
    assert report["passed"] is True, report["reason"]
