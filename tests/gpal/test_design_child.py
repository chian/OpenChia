"""Behaviour of GPAL's design_child Episode folder taken alone, with a scripted model and scripted sittings.

Its goes are made as a run makes them: the summary is worked out from the
outcomes so far, the go is made, its outcome is recorded as JSON and credit is
read after it. The model and the sittings are scripted; the checks of a folder
are the real ones. A sitting is checked by code at once, so every go changes or
confirms the credit, and the folder handed back has always been checked as it
stands. Its stop rule is walked go by go over made-up records. Given the claims
its parent counts, it also checks that a report holds a row for one of them,
and its credit and its stop follow every check it makes.

The example Episode folder a designer is shown is written out and run with
scripted tools in a working folder: a sitting runs its scripted commands with
bash there, and run_command runs its one command there, as the run's terminal
would. It loads, binds only library tools, one of which reaches a model,
passes every check with the records the words show, takes its folder relative
to the working folder, and stops once every line is copied and not before; on
a job where nothing is ever copied it stops after as many goes whatever the
size of todo.txt.
Copies of it that differ in one or two files are told apart by the checks: one
whose report gives its count as a plain number, one whose stop rule never ends
an Episode that never earned anything, one that stops after so many goes
without gain, one whose task is a script, a finished program held as text
and run with run_command alone, which no go can adjust, and one whose task
calls the sitting with its text alone and catches the error that gives, so no
go of it can be made. A check go tries a go of the folder with tools that
stand in for the bound ones, and sees what the library's a_go_can_be_made sees.

Its own ask is made through the library's ask_model with a scripted service
behind it: the form the service is handed offers the choices the task carries
out and no other. The smaller examples its words show are tried as they stand:
the ask is a call the library's ask_model takes, and the measuring command
runs, prints a count that can be a row, and is one a_go_can_be_made reads,
where the command the words warn against is one it says it cannot read.
"""

from __future__ import annotations

import asyncio
import copy
import inspect
import json
import subprocess
import textwrap
from pathlib import Path

import pytest

from gpal.episodic_workflow.episode_support import model_asking
from gpal.episodic_workflow.episode_support.episode_folder_checks import (
    RECORD_KINDS,
    a_go_can_adjust,
    a_go_can_be_made,
    asked_is_offered,
    binds_library_tools,
    credit_responds,
    estimator_behaviour,
    folder_loads,
    report_is_a_report,
    reports_rows,
    runs_its_own_chain,
)
from gpal.episodic_workflow.episode_support.printed_numbers import where_printed
from gpal.episodic_workflow.root.design_child.task import (
    ASKING_EXAMPLE,
    EXAMPLE,
    EXAMPLE_NAME,
    MEASURE_EXAMPLE,
    NOT_PYTHON_EXAMPLE,
)
from llm_call_library import ModelTransportResponse
from method_loop.episode_folder import loaded, problems
from method_loop.episode_folder_messages import message_problems, report_problems

DESIGN_CHILD = Path(__file__).resolve().parents[2] / "gpal" / "episodic_workflow" / "root" / "design_child"
LIBRARY = "gpal.episodic_workflow.episode_support."

# The working folder's directory the example is given, and the lines of its todo.txt.
FOLDER = "lists"
LINES = [f"line {number}" for number in range(1, 7)]
# The parent's claim the example reports its count for, and the claims a parent gives design_child.
CLAIM = "lines_copied"
CLAIMS = [{"name": CLAIM, "meaning": "how many lines of todo.txt are in done.txt"}]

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

    async def __call__(self, role, instructions, text, admit, form):
        self.shown.append(f"{instructions}\n{text}")
        return admit(copy.deepcopy(self._answers.pop(0)))


class ScriptedService:
    """The model service behind the library's ask_model: it gives the answers handed to it, in order, and keeps the
    form each ask carried."""

    def __init__(self):
        self.answers = []
        self.forms = []

    async def __call__(self, request):
        self.forms.append(_plain(dict(request.answer_schema)))
        return ModelTransportResponse(json.dumps(self.answers.pop(0)), {})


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
    """The run's working folder holding lists/todo.txt with ``lines``, and the sitting and run_command of a built
    Episode in it.

    Each scripted sitting is a list of commands; they are run with bash in the working folder, in order, and
    returned as the sitting's commands. run_command runs its one command there.
    """

    def __init__(self, root, sittings, folder=FOLDER, lines=LINES):
        self.root = root
        (root / folder).mkdir(parents=True)
        (root / folder / "todo.txt").write_text("".join(f"{line}\n" for line in lines))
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


def _design_message(directory, name, claims=None):
    message = {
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
    if claims:
        message["given"]["claims"] = claims
    return message


class Designing:
    """One run of design_child: each go is made on the summary of the outcomes so far, and kept in its record."""

    def __init__(self, design, directory, name="copier", claims=None):
        self.design = design
        self.given = design.parts["read_from_parent"].read_from_parent(_design_message(directory, name, claims))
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
        given["claim"] = CLAIM
    given.update({piece: f"the {piece} of the copying" for piece in accepts.REQUIRED if piece not in given})
    return {
        "settle": "copy every line of todo.txt into done.txt",
        "for": "to enter the count of lines copied",
        "asked": sorted(example.parts["final_to_parent"].OFFERS),
        "given": given,
    }


def _copying(example, message, root, sittings, lines=LINES):
    """The example's goes in a working folder at ``root`` whose todo.txt holds ``lines``, one go per scripted
    sitting, as a run makes them.

    Returns what it read from the message, its outcomes in order, the record a run would hold, and the
    working folder.
    """

    work = WorkingFolder(root, sittings, lines=lines)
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


def _summaries(check):
    """Every made-up summary of a check answer: those more established, then each of every unrelated pair."""

    return [*check["more_established"], *(summary for pair in check["unrelated_pairs"] for summary in pair)]


def _made_up_message(check):
    """A message a parent might send the example, with the asked and given of ``check``."""

    return {"settle": "copy the lines", "for": "to enter the count", "asked": check["asked"], "given": check["given"]}


def _go_made(path, check):
    """What a_go_can_be_made sees of the folder at ``path`` with the made-up inputs of ``check``."""

    return asyncio.run(a_go_can_be_made(path, _made_up_message(check), check["outcomes"]))


def _every_check(path, check, records, claims):
    """What each check sees of the folder at ``path`` with the made-up inputs of ``check``, the records ``records``
    and the parent's claim names ``claims``."""

    message = _made_up_message(check)
    return {
        "folder_loads": folder_loads(path),
        "binds_library_tools": binds_library_tools(path),
        "a_go_can_adjust": a_go_can_adjust(path),
        "a_go_can_be_made": _go_made(path, check),
        "runs_its_own_chain": runs_its_own_chain(path, message, check["outcomes"], check["asked"]),
        "credit_responds": credit_responds(path, check["more_established"], check["unrelated_pairs"]),
        "estimator_behaviour": estimator_behaviour(path, records),
        "asked_is_offered": asked_is_offered(path, check["asked"]),
        "report_is_a_report": report_is_a_report(path, _summaries(check), check["asked"]),
        "reports_rows": reports_rows(path, _summaries(check), check["asked"], claims),
    }


def _not_passed(checks):
    return {name: found["reason"] for name, found in checks.items() if not found["passed"]}


def _calls_seen(value):
    """Every call a_go_can_be_made saw a go make, wherever it stands in what it saw: each dict holding "fits"."""

    if isinstance(value, dict):
        return [value] * ("fits" in value) + [call for item in value.values() for call in _calls_seen(item)]
    if isinstance(value, list):
        return [call for item in value for call in _calls_seen(item)]
    return []


def _variant(base, changes):
    """The example written under ``base`` with ``changes`` ({file: text}) in place of, or beside, its own files."""

    folder = base / EXAMPLE_NAME
    for path, text in {**EXAMPLE, **changes}.items():
        (folder / path).parent.mkdir(parents=True, exist_ok=True)
        (folder / path).write_text(text)
    return folder


# The example's report, kept as messages/example_report.py, with each count it gives for a claim written as a plain
# number, as in {"copied_lines": 6}.
PLAIN_NUMBER = {
    "messages/example_report.py": EXAMPLE["messages/final_to_parent.py"],
    "messages/final_to_parent.py": '''"""The example's report with each count it gives for a claim written as a plain number."""

from .example_report import OFFERS, final_to_parent as example_final_to_parent


def final_to_parent(summary, asked):
    report = example_final_to_parent(summary, asked)
    report["found"] = {
        piece: value["value"] if isinstance(value, dict) and "claim" in value else value
        for piece, value in report["found"].items()
    }
    return report
''',
}

# The example's estimator, kept as example_estimator.py, fitted only once some go has gained: nothing is fitted, and
# so nothing stops, while no positive gain has been seen.
NEVER_FITS_UNEARNED = {
    "example_estimator.py": EXAMPLE["yield_estimator.py"],
    "yield_estimator.py": '''"""The example's estimator, which fits nothing while no go has gained anything."""

from .example_estimator import FORMULA, SETTINGS, fit as example_fit, should_stop


def fit(record, settings):
    if not any(entry["credit_after"] > entry["credit_before"] for entry in record):
        return {"fitted": False, "expected_next_gain": None, "upper": None}
    return example_fit(record, settings)
''',
}

# A stop rule that is always fitted and stops after two goes in a row without gain, whatever was gained before.
ZERO_STREAK = {
    "yield_estimator.py": '''"""A stop after so many goes in a row without gain."""

FORMULA = "The goes in a row, up to the last, whose credit did not rise; stop when they reach zero_streak."
SETTINGS = {"zero_streak": 2}


def fit(record, settings):
    streak = 0
    for entry in record:
        streak = streak + 1 if entry["credit_after"] <= entry["credit_before"] else 0
    flat = streak >= settings["zero_streak"]
    return {"fitted": True, "expected_next_gain": 0.0 if flat else 1.0, "upper": 1.0, "streak": streak}


def should_stop(fit_result, settings):
    return fit_result["streak"] >= settings["zero_streak"]
''',
}

# A script in the example's place: episode.py binds only run_command, and every go writes out a finished program
# held as text in task.py and runs it, the same whatever came back before. Its outcome is in the example's form.
SCRIPTED = {
    "episode.py": '''"""The one library tool the scripted task uses."""

from gpal.episodic_workflow.episode_support.terminal_command import run_command

TOOLS = {"run_command": run_command}
''',
    "task.py": '''"""A copy_lines task that is a script: a finished program held as text, written out and run by every go."""

import shlex

COPY_SH = """cp todo.txt done.txt
echo "todo.txt $(awk 'END {print NR}' todo.txt)"
echo "done.txt $(awk 'END {print NR}' done.txt)"
echo "copied $(awk 'END {print NR}' done.txt)"
"""


def _count(printed, label):
    for line in printed.splitlines():
        parts = line.split()
        if len(parts) == 2 and parts[0] == label and parts[1].isdigit():
            return int(parts[1])
    return None


async def go(summary, tools, children):
    folder = shlex.quote(summary["folder"])
    await tools["run_command"](f"cd {folder} && printf %s {shlex.quote(COPY_SH)} > copy.sh")
    ran = await tools["run_command"](f"cd {folder} && bash copy.sh")
    counts = {key: _count(ran["output"], label) for key, label in (("todo", "todo.txt"), ("done", "done.txt"), ("copied", "copied"))}
    return {
        "account": "wrote copy.sh and ran it",
        "failure": None,
        "measurement": {"exit_code": ran["exit_code"], "output": ran["output"], **counts},
        "nothing_done": False,
    }
''',
}

# The example's task kept as example_task.py, and a task.py that first calls the sitting with its text alone, as a
# real run's first design did, and catches the error that gives as the go's failure.
ONE_ARGUMENT = {
    "example_task.py": EXAMPLE["task.py"],
    "task.py": '''"""The example's task, which calls the sitting with its text alone and catches the error that gives."""

from .example_task import go as example_go, sitting_text


async def go(summary, tools, children):
    try:
        await tools["sitting"](sitting_text(summary))
    except TypeError as error:
        return {"account": "", "failure": f"the sitting could not be called: {error}", "measurement": None, "nothing_done": True}
    return await example_go(summary, tools, children)
''',
}

# The example's tools with its sitting wrapped by a function written in the folder.
OWN_SITTING = {
    "episode.py": '''"""The example's tools, with the sitting passed through a function written in this folder."""

from gpal.episodic_workflow.episode_support.sitting import sitting as library_sitting
from gpal.episodic_workflow.episode_support.terminal_command import run_command


async def sitting(text, toolsets):
    return await library_sitting(text, toolsets)


TOOLS = {"sitting": sitting, "run_command": run_command}
''',
}

# The example's task kept as example_task.py, and a task.py whose go first asks the model with the very lines
# design_child's words show a task asking with, standing inside its go; episode.py binds the library's ask_model too.
ASKS_AS_SHOWN = {
    "example_task.py": EXAMPLE["task.py"],
    "episode.py": '''"""The example's tools, and the library's ask_model."""

from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.sitting import sitting
from gpal.episodic_workflow.episode_support.terminal_command import run_command

TOOLS = {"sitting": sitting, "run_command": run_command, "ask_model": ask_model}
''',
    "task.py": '''"""The example's task, whose go first asks the model as design_child's words show a task asking."""

from gpal.episodic_workflow.episode_support.model_asking import Rejection

from .example_task import go as example_go

INSTRUCTIONS = "Choose the next step."


def shown(summary):
    return str(summary)


def admit(value):
    return value


async def go(summary, tools, children):
'''
    + textwrap.indent(ASKING_EXAMPLE, "    ")
    + """    return await example_go(summary, tools, children)
""",
}


def _measures_with(command):
    """The example's task kept as example_task.py, and a task.py whose go also hands ``command`` to run_command."""

    return {
        "example_task.py": EXAMPLE["task.py"],
        "task.py": f'''"""The example's task, whose go also measures with one more command."""

from .example_task import go as example_go

COMMAND = {command!r}


async def go(summary, tools, children):
    outcome = await example_go(summary, tools, children)
    outcome["also_measured"] = await tools["run_command"](COMMAND)
    return outcome
''',
    }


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


def test_a_sitting_before_any_check_go_makes_the_checks_that_need_only_the_folder(design, checks_made, tmp_path):
    run = Designing(design, tmp_path)
    wrote = run.go(SITTING, {**EXAMPLE, **SCRIPTED})
    made = wrote["checks"]
    assert {"folder_loads", "binds_library_tools", "a_go_can_adjust"} <= set(made) < set(checks_made)
    # Each is what the library's check, given nothing but the folder, sees of the folder as the sitting left it.
    bound = design.parts["episode"].TOOLS
    for name, found in made.items():
        direct = bound[name](str(run.folder))
        assert (found["passed"], found["seen"], found["reason"]) == (direct["passed"], _plain(direct["seen"]), direct["reason"])
    # The folder written loads and binds the library's tools, and still no go of it can adjust; the credit says so.
    assert made["folder_loads"]["passed"] is made["binds_library_tools"]["passed"] is True
    assert made["a_go_can_adjust"]["passed"] is False
    assert run.record[-1]["credit_after"] == sum(_passed(wrote).values()) < len(made)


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


def test_its_ask_hands_the_service_a_form_that_offers_the_choices_it_carries_out_and_no_other(design, good_check, monkeypatch, tmp_path):
    """The form says to the service what one answer looks like: a choice the form left out would be one the model
    was told is no answer, and one it offered that the task refused would be offered for nothing."""

    service = ScriptedService()
    monkeypatch.setattr(model_asking, "supplied", {"model_transport": service, "settings": {}}.__getitem__)
    _variant(tmp_path, {})
    run = Designing(design, tmp_path, name=EXAMPLE_NAME)
    # The folder's own tools: the ask goes through the library's ask_model to the scripted service.
    tools = _handed({**design.parts["episode"].TOOLS, "sitting": DesignSittings(run.folder, [])})

    def did(answer):
        service.answers.append(answer)
        return asyncio.run(design.parts["task"].go(run.summary(), tools, NoChildren()))["did"]

    assert did(REFUSED) == "nothing"
    form = service.forms[0]
    offered = form["properties"]["choice"]["enum"]
    assert REFUSED["choice"] not in offered
    carried_out = {answer["choice"]: answer for answer in (SITTING, good_check)}
    assert set(offered) == set(carried_out)
    assert [did(carried_out[name]) for name in offered] == offered
    # The form requires the choice, and every ask carried that same form.
    assert "choice" in form["required"]
    assert len(service.forms) == len(offered) + 1 and all(asked == form for asked in service.forms)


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


def test_the_stop_rule_goes_on_past_three_goes_that_gain_nothing_and_stops_later(design, given, checks_made, made):
    """The first goes of a design may pass no check, before any check go is made; they are not yet a reason to stop."""

    nothing = [made("sitting", checks_made, [])] * 40
    stopped = _walked(design.parts["yield_estimator"], _design_record(design, given, nothing))
    assert stopped is not None and stopped > 3


def test_the_stop_rule_goes_on_while_a_check_is_gained_every_second_go_and_stops_when_every_check_passes(design, given, checks_made, made):
    every = len(checks_made)
    passes = [count // 2 for count in range(1, 2 * every + 1)]
    record = _design_record(design, given, _gaining(made, checks_made, passes))
    assert record[-1]["credit_after"] == every
    assert _walked(design.parts["yield_estimator"], record) == len(record)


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
    # A go of the example looks at what came back and adjusts: one of its tools reaches a model, and
    # a_go_can_adjust names the same ones binds_library_tools sees.
    adjusts = a_go_can_adjust(example_path)
    assert adjusts["passed"] is True, adjusts["reason"]
    assert set(adjusts["seen"]["tools"]) == set(tools)
    assert adjusts["seen"]["reach_a_model"] == bound["seen"]["reach_a_model"]
    assert adjusts["seen"]["reach_a_model"] and set(adjusts["seen"]["reach_a_model"]) <= set(tools)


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


def test_the_words_show_records_and_the_example_passes_every_check_with_them(example_path, shown_records, good_check, design, checks_made, tmp_path):
    assert shown_records, "the words show no made-up records for estimator_behaviour"
    every = _every_check(example_path, good_check, shown_records, [CLAIM])
    assert _not_passed(every) == {}

    # design_child's own check go sees the same of the example, given the claims its parent counts or not; given
    # them it makes reports_rows beside every check it makes without them, and so every check there is, and its
    # credit is every check it made.
    for claims in (None, CLAIMS):
        run = Designing(design, tmp_path / ("claims" if claims else "none"), claims=claims)
        run.go(SITTING, EXAMPLE)
        checked = run.go(good_check)
        assert set(checked["checks"]) == {*checks_made, *(["reports_rows"] if claims else [])}
        if claims:
            assert set(checked["checks"]) == set(every)
        assert _not_passed(checked["checks"]) == {}
        assert run.record[-1]["credit_after"] == len(checked["checks"])
        # Every check passing, nothing is left to gain: it stops at that go.
        assert _walked(design.parts["yield_estimator"], run.record) == len(run.record)


def test_given_claims_its_stop_rule_waits_for_the_report_to_hold_a_row(design, good_check, tmp_path):
    """A folder whose report gives its count as a plain number passes every check made without claims, and stops
    there; given claims, reports_rows is the one it fails, so it does not stop until a sitting fixes the report."""

    estimator = design.parts["yield_estimator"]
    plain = {**EXAMPLE, **PLAIN_NUMBER}

    unclaimed = Designing(design, tmp_path / "unclaimed")
    unclaimed.go(SITTING, plain)
    assert _not_passed(unclaimed.go(good_check)["checks"]) == {}
    assert _walked(estimator, unclaimed.record) == len(unclaimed.record)

    claimed = Designing(design, tmp_path / "claimed", claims=CLAIMS)
    claimed.go(SITTING, plain)
    checked = claimed.go(good_check)
    assert list(_not_passed(checked["checks"])) == ["reports_rows"]
    assert claimed.record[-1]["credit_after"] == len(checked["checks"]) - 1
    assert _walked(estimator, claimed.record) is None
    fixed = claimed.go(SITTING, {"messages/final_to_parent.py": EXAMPLE["messages/final_to_parent.py"]})
    assert _not_passed(fixed["checks"]) == {} and set(fixed["checks"]) == set(checked["checks"])
    assert _walked(estimator, claimed.record) == len(claimed.record)


def test_a_go_can_adjust_tells_a_script_from_an_episode_and_the_other_checks_still_pass(example_path, shown_records, good_check, tmp_path):
    scripted_path = _variant(tmp_path / "scripted", SCRIPTED)
    scripted = _every_check(scripted_path, good_check, shown_records, [CLAIM])
    assert list(_not_passed(scripted)) == ["a_go_can_adjust"]
    assert scripted["folder_loads"]["passed"] is scripted["binds_library_tools"]["passed"] is True
    adjusts = scripted["a_go_can_adjust"]
    assert adjusts["seen"]["reach_a_model"] == [] and set(adjusts["seen"]["tools"]) == {"run_command"}
    assert adjusts["reason"]

    # It is not a broken folder: run in a working folder, its first go copies every line and its credit says so.
    with loaded(scripted_path) as script:
        _, _, record, work = _copying(script, _example_message(script), tmp_path / "ran", [[]])
    assert _copied_lines(work.root) == len(LINES) == record[-1]["credit_after"]

    # A sitting reached through a function written in the folder is the folder's own, and does not count.
    wrapped = a_go_can_adjust(_variant(tmp_path / "wrapped", OWN_SITTING))
    assert wrapped["passed"] is False and wrapped["seen"]["reach_a_model"] == []
    assert "sitting" in wrapped["seen"]["tools"]
    # A folder that does not load is not passed.
    assert a_go_can_adjust(_variant(tmp_path / "broken", {"credit.py": "this is not python (\n"}))["passed"] is False


def test_the_designing_episode_does_not_stop_on_a_script_until_a_sitting_lets_its_goes_adjust(design, good_check, tmp_path):
    """A folder whose task runs a program held as text loads, binds library tools and passes every check but
    a_go_can_adjust; the stop rule sees that check still to pass, so it does not stop until a sitting fixes it."""

    estimator = design.parts["yield_estimator"]
    run = Designing(design, tmp_path)
    run.go(SITTING, {**EXAMPLE, **SCRIPTED})
    assert _walked(estimator, run.record) is None
    checked = run.go(good_check)
    assert list(_not_passed(checked["checks"])) == ["a_go_can_adjust"]
    assert run.record[-1]["credit_after"] == len(checked["checks"]) - 1
    assert _walked(estimator, run.record) is None
    fixed = run.go(SITTING, {path: EXAMPLE[path] for path in SCRIPTED})
    assert _not_passed(fixed["checks"]) == {} and set(fixed["checks"]) == set(checked["checks"])
    assert _walked(estimator, run.record) == len(run.record)


def _check_message(run, check):
    """The made-up message a check go of ``run`` tries the folder on: what it was given to settle, with the check's
    asked and given."""

    return {"settle": run.given["settle"], "for": run.given["parent_needs"], "asked": check["asked"], "given": check["given"]}


def test_a_check_go_tries_a_go_of_the_folder_and_sees_what_the_library_check_sees(design, good_check, tmp_path):
    run = Designing(design, tmp_path)
    run.go(SITTING, EXAMPLE)
    found = run.go(good_check)["checks"]["a_go_can_be_made"]
    direct = asyncio.run(a_go_can_be_made(str(run.folder), _check_message(run, good_check), good_check["outcomes"]))
    assert (found["passed"], found["seen"], found["reason"]) == (direct["passed"], _plain(direct["seen"]), direct["reason"])
    # A go of the example is made on both summaries and every call it makes is one its tool takes.
    assert found["passed"] is True, found["reason"]
    calls = _calls_seen(found["seen"])
    assert calls and all(call["fits"] for call in calls)


def test_a_go_can_be_made_tells_a_task_that_calls_the_sitting_with_one_argument_and_the_other_checks_still_pass(shown_records, good_check, tmp_path):
    every = _every_check(_variant(tmp_path, ONE_ARGUMENT), good_check, shown_records, [CLAIM])
    assert list(_not_passed(every)) == ["a_go_can_be_made"]
    made = every["a_go_can_be_made"]
    # The task caught the error itself; the call that did not fit is seen all the same, and the reason names the tool.
    misfits = [call for call in _calls_seen(made["seen"]) if not call["fits"]]
    assert misfits and all("sitting" in call["tool"] and call["why"] for call in misfits)
    assert "sitting" in made["reason"]


def test_the_designing_episode_does_not_stop_on_a_task_whose_go_cannot_be_made_until_a_sitting_fixes_it(design, good_check, tmp_path):
    estimator = design.parts["yield_estimator"]
    run = Designing(design, tmp_path)
    run.go(SITTING, {**EXAMPLE, **ONE_ARGUMENT})
    checked = run.go(good_check)
    assert list(_not_passed(checked["checks"])) == ["a_go_can_be_made"]
    assert run.record[-1]["credit_after"] == len(checked["checks"]) - 1
    assert _walked(estimator, run.record) is None
    # A later sitting is tried with the same made-up inputs, so the fix is seen at once and it stops there.
    fixed = run.go(SITTING, {"task.py": EXAMPLE["task.py"]})
    assert _not_passed(fixed["checks"]) == {} and set(fixed["checks"]) == set(checked["checks"])
    assert _walked(estimator, run.record) == len(run.record)


# -- the smaller examples the words show -----------------------------------------------


def _command_calls(found):
    """Every call of run_command that a_go_can_be_made saw a go make."""

    return [call for call in _calls_seen(found["seen"]) if call["tool"] == "run_command"]


def test_the_ask_the_words_show_is_a_call_the_librarys_ask_model_takes(good_check, tmp_path):
    made = _go_made(_variant(tmp_path, ASKS_AS_SHOWN), good_check)
    assert made["passed"] is True, made["reason"]
    asks = [call for call in _calls_seen(made["seen"]) if call["tool"] == "ask_model"]
    assert asks and all(call["fits"] for call in asks)
    # The stand-in refuses the answer, as the library's ask_model does one it cannot use, and the lines shown turn
    # that into a go that did nothing.
    assert all("rejected" in each["returned"] for each in made["seen"].values())


@pytest.mark.platforms("posix")  # the command is run by bash, with the python3 it finds
def test_the_measuring_command_the_words_show_runs_and_prints_a_count_that_can_be_a_row(tmp_path):
    def measured():
        ran = subprocess.run(["bash", "-c", MEASURE_EXAMPLE], cwd=tmp_path, capture_output=True, text=True, timeout=60)
        return {"command": MEASURE_EXAMPLE, "exit_code": ran.returncode, "output": ran.stdout + ran.stderr}

    # Before the file it measures is there, the program still runs to its end.
    assert measured()["exit_code"] == 0
    rows = ["sensor,day,value", "north,1,2.5", "south,2,3.5"]
    (tmp_path / "clean.csv").write_text("".join(f"{row}\n" for row in rows))
    command = measured()
    assert command["exit_code"] == 0, command["output"]
    # Its count is printed, and the command's own text does not hold it: python3 names no number.
    printed = where_printed(len(rows), [command])
    assert printed and not any(line["also_in_command_text"] for line in printed)


def test_a_go_can_be_made_reads_the_measuring_command_the_words_show_and_not_the_one_they_warn_against(good_check, tmp_path):
    read = _go_made(_variant(tmp_path / "read", _measures_with(MEASURE_EXAMPLE)), good_check)
    assert read["passed"] is True, read["reason"]
    assert _command_calls(read) and all(call["reads"] for call in _command_calls(read))

    unread = _go_made(_variant(tmp_path / "unread", _measures_with(NOT_PYTHON_EXAMPLE)), good_check)
    assert unread["passed"] is False
    # Every call fits and the example's own measuring command reads: only the command warned against cannot be read.
    commands = _command_calls(unread)
    assert all(call["fits"] for call in commands)
    assert {call["reads"] for call in commands} == {True, False}
    assert all(call["cannot_read"] for call in commands if not call["reads"])


def test_reports_rows_tells_a_report_that_gives_its_count_as_a_plain_number_and_the_other_checks_still_pass(example_path, shown_records, good_check, tmp_path):
    plain = _every_check(_variant(tmp_path, PLAIN_NUMBER), good_check, shown_records, [CLAIM])
    assert list(_not_passed(plain)) == ["reports_rows"]
    assert CLAIM in plain["reports_rows"]["reason"]
    # The example's rows are for its claim: a parent that counts another claim counts none of them.
    other = reports_rows(example_path, _summaries(good_check), good_check["asked"], ["lines_left"])
    assert other["passed"] is False and "lines_left" in other["reason"]


def test_estimator_behaviour_tells_a_stop_rule_that_never_ends_an_episode_that_never_earns(example_path, shown_records, tmp_path):
    example = estimator_behaviour(example_path, shown_records)
    never = estimator_behaviour(_variant(tmp_path, NEVER_FITS_UNEARNED), shown_records)
    assert example["passed"] is True, example["reason"]
    assert example["seen"]["never_earning"]["stopped_at"] is not None
    assert never["passed"] is False
    assert never["seen"]["never_earning"]["stopped_at"] is None
    # Every record given was walked as before: only the walk that never earns tells this rule apart.
    assert all(
        walked["stopped_at"] == mine["stopped_at"]
        for kind in shown_records
        for walked, mine in zip(never["seen"][kind], example["seen"][kind])
    )


def test_estimator_behaviour_tells_a_stop_after_so_many_goes_without_gain(example_path, shown_records, tmp_path):
    def to_stop(found):
        return [each["goes_without_gain_to_stop"] for each in found["seen"]["after_gains_end"]]

    example = estimator_behaviour(example_path, shown_records)
    streak = estimator_behaviour(_variant(tmp_path, ZERO_STREAK), shown_records)
    assert example["passed"] is True, example["reason"]
    assert len(set(to_stop(example))) > 1
    assert streak["passed"] is False
    assert streak["seen"]["never_earning"]["stopped_at"] is not None
    first = to_stop(streak)[0]
    assert first is not None and set(to_stop(streak)) == {first}


def test_the_example_stop_rule_on_a_job_that_copies_nothing_stops_after_as_many_goes_however_large_the_job(example, tmp_path):
    """What the first go is expected to copy does not grow with todo.txt, so neither do the goes without a line
    copied that it takes to stop."""

    message = _example_message(example)
    stopped = {}
    for size in (30, 3000):
        lines = [f"line {number}" for number in range(1, size + 1)]
        _, (outcome,), _, _ = _copying(example, message, tmp_path / str(size), [[]], lines)
        assert outcome["measurement"]["todo"] == size
        # Every go like the first: a sitting that ran nothing, then the measurement, nothing copied.
        record = [{"go": go, "credit_before": 0.0, "credit_after": 0.0, "outcome": outcome} for go in range(1, 101)]
        stopped[size] = _walked(example.parts["yield_estimator"], record)
    assert stopped[30] is not None and stopped[30] == stopped[3000]


def test_the_example_stop_rule_goes_on_while_lines_come_and_stops_once_all_are_copied(example, tmp_path):
    message = _example_message(example)
    _, _, record, work = _copying(example, message, tmp_path / "steady", [[_copy(count)] for count in range(1, len(LINES) + 1)])
    # The sittings really ran their commands in the working folder: every line ended up copied.
    assert _copied_lines(work.root) == len(LINES) and work.ran
    all_copied = next(entry["go"] for entry in record if entry["credit_after"] == len(LINES))
    assert _walked(example.parts["yield_estimator"], record) == all_copied
