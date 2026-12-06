"""Behaviour of GPAL's design_child Episode folder taken alone, with a scripted model and scripted sittings.

Its goes are made as a run makes them: the summary is worked out from the
outcomes so far, the go is made, its outcome is recorded as JSON and credit is
read after it. The model and the sittings are scripted; the checks of a folder
are the real ones. A sitting is checked by code at once, so every go changes or
confirms the credit, and the folder handed back has always been checked as it
stands. Its stop rule is walked go by go over made-up records.

The example Episode folder a designer is shown is written out and run with
scripted tools in a working folder: a sitting runs its scripted commands with
bash there, and run_command runs its one command there, as the run's terminal
would. It loads, binds only library tools, passes every check with the records
the words show, takes its folder relative to the working folder, and stops once
every line is copied and not before.
"""

from __future__ import annotations

import asyncio
import copy
import inspect
import json
import subprocess
from pathlib import Path

import pytest

from gpal.episodic_workflow.episode_support.episode_folder_checks import (
    RECORD_KINDS,
    asked_is_offered,
    binds_library_tools,
    credit_responds,
    estimator_behaviour,
    folder_loads,
    report_is_a_report,
    runs_its_own_chain,
)
from gpal.episodic_workflow.root.design_child.task import EXAMPLE, EXAMPLE_NAME
from method_loop.episode_folder import loaded, problems
from method_loop.episode_folder_messages import message_problems, report_problems

DESIGN_CHILD = Path(__file__).resolve().parents[2] / "gpal" / "episodic_workflow" / "root" / "design_child"
LIBRARY = "gpal.episodic_workflow.episode_support."

# The working folder's directory the example is given, and the lines of its todo.txt.
FOLDER = "lists"
LINES = [f"line {number}" for number in range(1, 7)]

SITTING = {"choice": "sitting", "why": "the folder is to be written", "work_on": "write every file of the folder"}
REFUSED = {"choice": "neither", "why": "an answer the task cannot use"}

# An episode.py that writes its own tools instead of binding the library's.
OWN_TOOLS = '''"""Tools written in the folder itself."""

import subprocess


async def run_command(command):
    done = subprocess.run(["bash", "-c", command], capture_output=True, text=True)
    return {"command": command, "exit_code": done.returncode, "output": done.stdout}


TOOLS = {"run_command": run_command}
'''


# -- scripted tools ----------------------------------------------------------------


class ScriptedModel:
    """ask_model answered from a list, in order, through the asking task's own admit; it keeps what it was shown."""

    def __init__(self, answers):
        self._answers = list(answers)
        self.shown = []

    async def __call__(self, role, instructions, text, admit):
        self.shown.append(f"{instructions}\n{text}")
        return admit(copy.deepcopy(self._answers.pop(0)))


class DesignSittings:
    """design_child's sittings: each writes its scripted files into the folder being designed."""

    def __init__(self, folder, writes):
        self._folder = folder
        self._writes = list(writes)
        self.texts = []

    async def __call__(self, text, toolsets):
        self.texts.append(text)
        calls = []
        for path, content in (self._writes.pop(0) if self._writes else {}).items():
            target = self._folder / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
            calls.append({"tool": "write_file", "arguments": {"path": str(target)}, "result": "written"})
        return {"account": f"wrote {len(calls)} files", "calls": calls, "commands": [], "failure": None}


class NoChildren:
    folder = None

    def names(self):
        return []

    def goes(self, name):
        return []


class WorkingFolder:
    """The run's working folder holding lists/todo.txt, and the sitting and run_command of a built Episode in it.

    Each scripted sitting is a list of commands; they are run with bash in the working folder, in order, and
    returned as the sitting's commands. run_command runs its one command there.
    """

    def __init__(self, root, sittings, folder=FOLDER):
        self.root = root
        (root / folder).mkdir(parents=True)
        (root / folder / "todo.txt").write_text("".join(f"{line}\n" for line in LINES))
        self._sittings = list(sittings)
        self.ran = []

    def _bash(self, command):
        done = subprocess.run(["bash", "-c", command], cwd=self.root, capture_output=True, text=True, timeout=60)
        self.ran.append(command)
        return {"command": command, "exit_code": done.returncode, "output": done.stdout + done.stderr}

    async def sitting(self, text, toolsets):
        commands = [self._bash(command) for command in (self._sittings.pop(0) if self._sittings else [])]
        calls = [{"tool": "terminal", "arguments": {"command": ran["command"]}, "result": ran} for ran in commands]
        return {"account": f"ran {len(commands)} commands", "calls": calls, "commands": commands, "failure": None}

    async def run_command(self, command):
        return self._bash(command)


def _copy(count, folder=FOLDER):
    """A sitting command that leaves the first ``count`` lines of todo.txt in done.txt."""

    return f"cd {folder} && head -n {count} todo.txt > done.txt"


PADDED = f"cd {FOLDER} && {{ head -n 2 todo.txt; printf 'not\\nin\\ntodo\\n'; }} > done.txt"


def _handed(tools):
    """The tools as a run hands them to a go: each awaited, whether the bound function is plain or async."""

    def awaited(tool):
        async def call(*args, **kwargs):
            returned = tool(*args, **kwargs)
            return await returned if inspect.isawaitable(returned) else returned

        return call

    return {name: awaited(tool) for name, tool in tools.items()}


def _plain(value):
    """The value as a run's record holds it."""

    return json.loads(json.dumps(value))


# -- design_child's goes, as a run makes them ----------------------------------------


def _design_message(directory, name):
    return {
        "settle": "design the Episode that copies todo.txt into done.txt",
        "for": "the root, to run the Episode on the task",
        "asked": ["episode", "checks"],
        "given": {
            "settle": "how to get every line of todo.txt copied into done.txt",
            "parent_needs": "how many lines of todo.txt are in done.txt, measured",
            "known": f"todo.txt is in the directory {FOLDER}; nothing has been tried yet",
            "directory": str(directory),
            "name": name,
        },
    }


class Designing:
    """One run of design_child: each go is made on the summary of the outcomes so far, and kept in its record."""

    def __init__(self, design, directory, name="copier"):
        self.design = design
        self.given = design.parts["read_from_parent"].read_from_parent(_design_message(directory, name))
        self.folder = Path(directory) / name
        self.outcomes = []
        self.record = []

    def summary(self):
        return self.design.parts["internal_summary"].internal_summary(self.given, self.outcomes)

    def credit(self):
        return self.design.parts["credit"].credit(self.summary())

    def shown_by(self, answer, writes=None, adding=None):
        """One go that is not kept: its outcome, and every text it showed the model and its sitting."""

        model = ScriptedModel([answer])
        sittings = DesignSittings(self.folder, [writes or {}])
        tools = _handed({**self.design.parts["episode"].TOOLS, "ask_model": model, "sitting": sittings})
        summary = {**self.summary(), **(adding or {})}
        outcome = asyncio.run(self.design.parts["task"].go(summary, tools, NoChildren()))
        return _plain(outcome), [*model.shown, *sittings.texts]

    def go(self, answer, writes=None):
        before = self.credit()
        outcome, _ = self.shown_by(answer, writes)
        self.outcomes.append(outcome)
        self.record.append({"go": len(self.record) + 1, "credit_before": before, "credit_after": self.credit(), "outcome": outcome})
        return outcome


def _passed(outcome):
    return {name: found["passed"] for name, found in outcome["checks"].items()}


def _walked(estimator, record):
    """The go, counted from 1, at which a run walking the record go by go stops, or None when it never does."""

    settings = estimator.SETTINGS
    for count in range(1, len(record) + 1):
        fitted = estimator.fit(copy.deepcopy(record[:count]), copy.deepcopy(settings))
        if fitted["fitted"] and estimator.should_stop(fitted, copy.deepcopy(settings)):
            return count
    return None


# -- the example folder, run in a working folder ---------------------------------------


def _example_message(example):
    """A message the example accepts: its folder relative to the working folder, and everything it offers asked."""

    accepts = example.parts["read_from_parent"]
    given = {"folder": FOLDER}
    if "claim" in accepts.ACCEPTS:
        given["claim"] = "lines_copied"
    given.update({piece: f"the {piece} of the copying" for piece in accepts.REQUIRED if piece not in given})
    return {
        "settle": "copy every line of todo.txt into done.txt",
        "for": "to enter the count of lines copied",
        "asked": sorted(example.parts["final_to_parent"].OFFERS),
        "given": given,
    }


def _copying(example, message, root, sittings):
    """The example's goes in a working folder at ``root``, one per scripted sitting, as a run makes them.

    Returns what it read from the message, its outcomes in order, the record a run would hold, and the
    working folder.
    """

    work = WorkingFolder(root, sittings)
    summarise = example.parts["internal_summary"].internal_summary
    credit = example.parts["credit"].credit
    tools = _handed({**example.parts["episode"].TOOLS, "sitting": work.sitting, "run_command": work.run_command})
    given, outcomes, record = example.parts["read_from_parent"].read_from_parent(message), [], []
    for _ in range(len(sittings)):
        before = credit(summarise(given, outcomes))
        outcome = _plain(asyncio.run(example.parts["task"].go(summarise(given, outcomes), tools, NoChildren())))
        outcomes.append(outcome)
        record.append({"go": len(record) + 1, "credit_before": before, "credit_after": credit(summarise(given, outcomes)), "outcome": outcome})
    return given, outcomes, record, work


def _copied_lines(root, folder=FOLDER):
    """How many lines of done.txt are lines of todo.txt, each line of todo.txt counted at most once."""

    done = root / folder / "done.txt"
    left = list(LINES)
    for line in done.read_text().splitlines() if done.exists() else []:
        if line in left:
            left.remove(line)
    return len(LINES) - len(left)


def _json_objects(text):
    """Every JSON object written in the text, nested ones included."""

    decoder = json.JSONDecoder()
    for start, char in enumerate(text):
        if char != "{":
            continue
        try:
            value, _ = decoder.raw_decode(text, start)
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            yield value


def _records_in(text):
    """The made-up records for estimator_behaviour that the text shows, merged by kind."""

    shown = {}
    for value in _json_objects(text):
        if value and set(value) <= set(RECORD_KINDS) and all(isinstance(group, list) for group in value.values()):
            for kind, group in value.items():
                shown.setdefault(kind, []).extend(group)
    return shown


def _check_answer(example, root, records):
    """A check choice whose made-up inputs come from running the example: its outcomes and summaries."""

    message = _example_message(example)
    summarise = example.parts["internal_summary"].internal_summary
    given, outcomes, _, _ = _copying(example, message, root / "rising", [[_copy(count)] for count in range(1, len(LINES) + 1)])
    padded = _copying(example, message, root / "padded", [[PADDED]])
    plain = _copying(example, message, root / "plain", [[_copy(2)]])
    return _plain(
        {
            "choice": "check",
            "why": "see where the folder stands",
            "asked": message["asked"],
            "given": message["given"],
            "outcomes": outcomes,
            "more_established": [summarise(given, outcomes[:count]) for count in range(len(outcomes) + 1)],
            "unrelated_pairs": [[summarise(padded[0], padded[1]), summarise(plain[0], plain[1])]],
            "records": records,
        }
    )


# -- fixtures -----------------------------------------------------------------------


@pytest.fixture(scope="module")
def design():
    with loaded(DESIGN_CHILD) as folder:
        yield folder


@pytest.fixture(scope="module")
def example_path(tmp_path_factory):
    written = tmp_path_factory.mktemp("written") / EXAMPLE_NAME
    for path, text in EXAMPLE.items():
        (written / path).parent.mkdir(parents=True, exist_ok=True)
        (written / path).write_text(text)
    return written


@pytest.fixture(scope="module")
def example(example_path):
    with loaded(example_path) as folder:
        yield folder


@pytest.fixture(scope="module")
def shown_records(design, tmp_path_factory):
    """The made-up records the words of design_child show its model and its sittings."""

    _, shown = Designing(design, tmp_path_factory.mktemp("words")).shown_by(SITTING, EXAMPLE)
    return _records_in("\n".join(shown))


@pytest.fixture(scope="module")
def good_check(example, shown_records, tmp_path_factory):
    return _check_answer(example, tmp_path_factory.mktemp("inputs"), shown_records)


@pytest.fixture(scope="module")
def recorded(design, good_check, tmp_path_factory):
    """A sitting's outcome and a check go's outcome as a run records them, from real goes on the example."""

    run = Designing(design, tmp_path_factory.mktemp("made"))
    return {"sitting": run.go(SITTING, EXAMPLE), "check": run.go(good_check)}


@pytest.fixture(scope="module")
def checks_made(recorded):
    """The names of every check a check go makes."""

    return sorted(recorded["check"]["checks"])


@pytest.fixture(scope="module")
def made(recorded):
    """A recorded outcome of a sitting or a check go whose checks are ``names``, of which those in ``passing`` passed.

    Everything else in it is what a real go of that kind recorded.
    """

    def outcome(did, names, passing):
        checks = {
            name: {"passed": name in passing, "seen": f"saw {name}", "reason": "" if name in passing else f"{name} failed"}
            for name in names
        }
        return {**recorded[did], "checks": checks}

    return outcome


@pytest.fixture
def given(design, tmp_path):
    return design.parts["read_from_parent"].read_from_parent(_design_message(tmp_path, "counter"))


def _summary(design, given, outcomes):
    return design.parts["internal_summary"].internal_summary(given, outcomes)


def _credit(design, given, outcomes):
    return design.parts["credit"].credit(_summary(design, given, outcomes))


def _design_record(design, given, outcomes):
    """The record a run holds for these outcomes: each go with the credit before and after it."""

    record = []
    for count in range(1, len(outcomes) + 1):
        before = _credit(design, given, outcomes[: count - 1])
        record.append({"go": count, "credit_before": before, "credit_after": _credit(design, given, outcomes[:count]), "outcome": outcomes[count - 1]})
    return record


# -- design_child's own files ---------------------------------------------------------


def test_folder_loads_with_no_problems(design):
    assert problems(DESIGN_CHILD) == []
    assert design.name == DESIGN_CHILD.name


def test_message_pieces_are_read_and_required_ones_checked(design, tmp_path):
    message = _design_message(tmp_path, "counter")
    assert message_problems(design, message) == []
    assert design.parts["read_from_parent"].read_from_parent(message)["name"] == message["given"]["name"]
    without_name = {**message, "given": {piece: value for piece, value in message["given"].items() if piece != "name"}}
    assert message_problems(design, without_name)


def test_summary_shows_the_folder_being_revised_and_then_what_the_record_holds(design, tmp_path):
    earlier = tmp_path / "earlier"
    earlier.mkdir()
    good = 'GOAL = "settle it"\nRESULT = "a count"\n'
    broken = "this is not python (\n"
    (earlier / "goal.py").write_text(good)
    (earlier / "credit.py").write_text(broken)
    message = _design_message(tmp_path, "counter")
    message["given"]["revise"] = str(earlier)
    revising = design.parts["read_from_parent"].read_from_parent(message)
    # Before any go, a revision shows the folder it starts from, each part with whether it loads.
    before = _summary(design, revising, [])["files"]
    assert before["goal.py"] == {"loads": True, "text": good}
    assert before["credit.py"] == {"loads": False, "text": broken}

    # After a sitting the summary shows the folder as that sitting's recorded outcome left it, and a later change
    # on the disk does not change it: a go made again after a cut shows the model what the cut-off attempt showed.
    run = Designing(design, tmp_path)
    run.go(SITTING, EXAMPLE)
    shown = run.summary()["files"]
    assert {path: file["text"] for path, file in shown.items()} == EXAMPLE
    (run.folder / "goal.py").write_text(broken)
    assert run.summary()["files"] == shown


def test_credit_is_zero_before_any_go(design, given):
    assert _credit(design, given, []) == 0.0


def test_credit_follows_the_checks_passed_when_last_made(design, given, checks_made, made):
    levels = [_credit(design, given, [made("sitting", checks_made, checks_made[:count])]) for count in range(len(checks_made) + 1)]
    assert levels == sorted(levels) and len(set(levels)) == len(levels)
    # What counts is the latest go that made checks, sitting or check alike.
    assert _credit(design, given, [made("check", checks_made, checks_made), made("sitting", checks_made, checks_made[:1])]) == levels[1]
    assert _credit(design, given, [made("sitting", checks_made, checks_made[:1]), made("check", checks_made, checks_made)]) == levels[-1]


def test_report_carries_the_checks_of_the_latest_go_that_made_them(design, given, checks_made, made):
    outcomes = [made("check", checks_made, checks_made), made("sitting", checks_made, checks_made[:3])]
    report = design.parts["final_to_parent"].final_to_parent(_summary(design, given, outcomes), ["episode", "checks"])
    assert report["found"]["episode"] == given["name"]
    assert {name: found["passed"] for name, found in report["found"]["checks"].items()} == _passed(outcomes[-1])
    assert report_problems(design, ["episode", "checks"], report) == []


def test_report_says_why_when_no_go_made_checks(design, given):
    report = design.parts["final_to_parent"].final_to_parent(_summary(design, given, []), ["episode", "checks"])
    assert "checks" in report["not_settled"] and "checks" not in report["found"]
    assert report["not_settled"]["checks"]
    assert report_problems(design, ["episode", "checks"], report) == []


def test_report_gives_only_what_was_asked(design, given, checks_made, made):
    summary = _summary(design, given, [made("check", checks_made, checks_made)])
    report = design.parts["final_to_parent"].final_to_parent(summary, ["episode"])
    assert set(report["found"]) | set(report["not_settled"]) == {"episode"}


def test_report_needs_name_what_a_revision_must_be_told(design, given, checks_made, made):
    final = design.parts["final_to_parent"].final_to_parent
    checked = made("check", checks_made, checks_made)
    passing = final(_summary(design, given, [checked, made("sitting", checks_made, checks_made)]), ["episode"])
    failing = final(_summary(design, given, [checked, made("sitting", checks_made, checks_made[:2])]), ["episode"])
    assert passing["needs"] == []
    assert any(f"{checks_made[2]} failed" in need["why"] for need in failing["needs"])


# -- design_child's goes ---------------------------------------------------------------


def test_a_sitting_is_checked_at_once_and_credit_follows_what_was_seen(design, tmp_path):
    run = Designing(design, tmp_path)
    wrote = run.go(SITTING, EXAMPLE)
    for name, check in (("folder_loads", folder_loads), ("binds_library_tools", binds_library_tools)):
        assert wrote["checks"][name]["passed"] is check(run.folder)["passed"] is True
    assert run.record[-1]["credit_after"] == sum(_passed(wrote).values())

    # A sitting that writes its own tools into episode.py is seen at once, and the credit falls with it.
    own = run.go(SITTING, {"episode.py": OWN_TOOLS})
    assert own["checks"]["binds_library_tools"]["passed"] is binds_library_tools(run.folder)["passed"] is False
    assert run.record[-1]["credit_after"] == sum(_passed(own).values()) < run.record[-2]["credit_after"]

    # A sitting that breaks a file is seen at once too.
    broken = run.go(SITTING, {"credit.py": "this is not python (\n"})
    assert broken["checks"]["folder_loads"]["passed"] is False
    assert run.record[-1]["credit_after"] < run.record[-2]["credit_after"]


def test_a_later_sitting_is_checked_with_the_made_up_inputs_of_the_latest_check(design, good_check, tmp_path):
    unoffered = {**good_check, "asked": [*good_check["asked"], "a_piece_it_does_not_offer"]}
    run = Designing(design, tmp_path)
    run.go(SITTING, EXAMPLE)
    checked_wrong = run.go(unoffered)
    unchanged = run.go(SITTING)
    checked_right = run.go(good_check)
    unchanged_again = run.go(SITTING)

    assert checked_wrong["checks"]["asked_is_offered"]["passed"] is False
    assert checked_right["checks"]["asked_is_offered"]["passed"] is True
    # The folder did not change between each check and the sitting after it, so the sitting saw what the check saw.
    assert _passed(unchanged) == _passed(checked_wrong)
    assert _passed(unchanged_again) == _passed(checked_right)
    assert [entry["credit_after"] for entry in run.record[1:]] == [sum(_passed(outcome).values()) for outcome in run.outcomes[1:]]


def test_what_it_shows_does_not_grow_when_its_summary_holds_interrupted(design, tmp_path):
    run = Designing(design, tmp_path)
    run.go(SITTING, EXAMPLE)
    interrupted = [
        {"tool": "sitting", "library": LIBRARY + "sitting.sitting", "arguments": {"text": "x" * 5000, "toolsets": ["file"]}}
    ] * 4
    for answer in (SITTING, REFUSED):
        plain_outcome, plain = run.shown_by(answer)
        held_outcome, held = run.shown_by(answer, adding={"interrupted": interrupted})
        assert held == plain
        assert held_outcome == plain_outcome


# -- design_child's stop rule ------------------------------------------------------------


def _gaining(made, checks_made, passes):
    """Sittings, each passing the first so many checks of ``checks_made``."""

    return [made("sitting", checks_made, checks_made[:count]) for count in passes]


def test_the_stop_rule_stops_at_once_when_every_check_passes(design, given, checks_made, made):
    record = _design_record(design, given, _gaining(made, checks_made, [len(checks_made)]))
    assert _walked(design.parts["yield_estimator"], record) == 1


def test_the_stop_rule_stops_when_it_only_checks_and_nothing_changes(design, given, checks_made, made):
    held = checks_made[:3]
    outcomes = [made("sitting", checks_made, held[:2]), *[made("check", checks_made, held)] * 40]
    assert _walked(design.parts["yield_estimator"], _design_record(design, given, outcomes)) is not None


def test_the_stop_rule_goes_on_while_each_sitting_gains_a_check(design, given, checks_made, made):
    estimator = design.parts["yield_estimator"]
    every = len(checks_made)
    assert _walked(estimator, _design_record(design, given, _gaining(made, checks_made, range(1, every)))) is None
    assert _walked(estimator, _design_record(design, given, _gaining(made, checks_made, range(1, every + 1)))) == every


def test_the_stop_rule_stops_some_goes_after_getting_stuck(design, given, checks_made, made):
    estimator = design.parts["yield_estimator"]
    rising = [1, 2, 3]
    stopped = _walked(estimator, _design_record(design, given, _gaining(made, checks_made, [*rising, *[rising[-1]] * 40])))
    first_stuck = len(rising) + 1
    assert stopped is not None and stopped > first_stuck


# -- the example folder a designer is shown --------------------------------------------


def test_the_example_loads_and_binds_only_library_tools(example, example_path):
    assert problems(example_path) == []
    assert folder_loads(example_path)["passed"] is True
    bound = binds_library_tools(example_path)
    assert bound["passed"] is True, bound["reason"]
    tools = example.parts["episode"].TOOLS
    assert all(tool.__module__.startswith(LIBRARY) for tool in tools.values())
    # A go of the example looks at what came back and adjusts: one of its tools reaches a model.
    assert bound["seen"]["reach_a_model"] and set(bound["seen"]["reach_a_model"]) <= set(tools)


def test_the_example_credit_counts_only_lines_of_done_that_are_lines_of_todo(example, tmp_path):
    message = _example_message(example)

    def credits(name, commands):
        return [entry["credit_after"] for entry in _copying(example, message, tmp_path / name, [commands])[2]]

    two, padded, three, nothing = credits("two", [_copy(2)]), credits("padded", [PADDED]), credits("three", [_copy(3)]), credits("nothing", [])
    assert padded == two
    assert three[-1] > two[-1] > nothing[-1]


def test_the_example_takes_its_folder_relative_to_the_working_folder(example, tmp_path):
    message = _example_message(example)
    assert message["given"]["folder"] == FOLDER and not Path(FOLDER).is_absolute()
    # The same message in two working folders: each run measures the files of its own working folder.
    ones = _copying(example, message, tmp_path / "one", [[_copy(1)]])
    threes = _copying(example, message, tmp_path / "three", [[_copy(3)]])
    for _, _, record, work in (ones, threes):
        assert record[-1]["credit_after"] == _copied_lines(work.root)
    assert ones[2][-1]["credit_after"] < threes[2][-1]["credit_after"]


def test_the_words_show_records_and_the_example_passes_every_check_with_them(example, example_path, shown_records, good_check, design, tmp_path):
    assert shown_records, "the words show no made-up records for estimator_behaviour"
    message = {"settle": "copy the lines", "for": "to enter the count", "asked": good_check["asked"], "given": good_check["given"]}
    summaries = [*good_check["more_established"], *(summary for pair in good_check["unrelated_pairs"] for summary in pair)]
    made = {
        "folder_loads": folder_loads(example_path),
        "binds_library_tools": binds_library_tools(example_path),
        "runs_its_own_chain": runs_its_own_chain(example_path, message, good_check["outcomes"], good_check["asked"]),
        "credit_responds": credit_responds(example_path, good_check["more_established"], good_check["unrelated_pairs"]),
        "estimator_behaviour": estimator_behaviour(example_path, shown_records),
        "asked_is_offered": asked_is_offered(example_path, good_check["asked"]),
        "report_is_a_report": report_is_a_report(example_path, summaries, good_check["asked"]),
    }
    assert {name: found["reason"] for name, found in made.items() if not found["passed"]} == {}

    # design_child's own check go sees the same of the example, and its credit is every check it made.
    run = Designing(design, tmp_path)
    run.go(SITTING, EXAMPLE)
    checked = run.go(good_check)
    assert {name: found["reason"] for name, found in checked["checks"].items() if not found["passed"]} == {}
    assert run.record[-1]["credit_after"] == len(checked["checks"])


def test_the_example_stop_rule_goes_on_while_lines_come_and_stops_once_all_are_copied(example, tmp_path):
    message = _example_message(example)
    _, _, record, work = _copying(example, message, tmp_path / "steady", [[_copy(count)] for count in range(1, len(LINES) + 1)])
    # The sittings really ran their commands in the working folder: every line ended up copied.
    assert _copied_lines(work.root) == len(LINES) and work.ran
    all_copied = next(entry["go"] for entry in record if entry["credit_after"] == len(LINES))
    assert _walked(example.parts["yield_estimator"], record) == all_copied
