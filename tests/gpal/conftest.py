"""A toy task run end to end through GPAL, with a scripted model and scripted tools in place of the ones that act.

The toy task: the run's working folder holds the directory lists, and in it
todo.txt with six lines; every one of them is to be copied into done.txt, and
the work is judged on how many lines done.txt holds. The root Episode folder is
run as it stands on that task through GPAL's entry, ``gpal.run.run_task``, with
the working folder as the run's terminal. Every Episode folder, the system that
runs them, the checks and the tracing of printed numbers are the real ones.
Three things are plain functions supplied instead of the real ones:

* the model answers each Episode that asks from that Episode's own list, in
  order, keyed by the role it asks under (the ROLE of its own task.py); an
  Episode whose list is used up finds the model gone away;
* the library's ``sitting(text, toolsets)`` is stood in for by one that plays
  the next scripted sitting: a sitting with the "file" tool set alone is
  design_child writing a folder, and one with "file" and "terminal" is a built
  Episode working in the run's working folder. It writes the scripted
  sitting's files when it has the "file" tool set, and runs its commands with
  bash in the working folder when it has "terminal";
* the library's ``run_command(command)`` is stood in for by one that runs the
  command with bash in the working folder.

Each stand-in carries its library function's name (``functools.wraps``) and is
put in that function's place in the library's module, so looking the name up
gives back the stand-in itself: the record names it as the library's tool, as
it names the real one, and a number one of them printed is a number a command
of the run printed.

design_child's first scripted sitting writes design_child's own EXAMPLE folder
(from its task.py), with any files a test changes, into the folder its sitting
text names, so the folder the root runs is the example a designer is shown. Its
check go is answered with made-up inputs that the example's own files made, in
a made-up working folder, so they are in the forms the example gives. Every
message, go, tool call, commission, credit, fit, stop decision and report is
read back from the run's record.

A run can also be cut, as if its process were killed (``Cut``), and continued by
a new process from its record: after the first command the scripted
run_command is told to cut at, or after every event the run records. Or the
scripted run_command can run a command and then raise ``TerminalGone``, a
failure of what the run is supplied, which stops the run as it is raised.
"""

from __future__ import annotations

import asyncio
import copy
import functools
import json
import re
import subprocess
from pathlib import Path
from types import SimpleNamespace

import pytest

import episode_runtime.folder_runner as folder_runner
import gpal.episodic_workflow.episode_support.sitting as sitting_tool
import gpal.episodic_workflow.episode_support.terminal_command as command_tool
from gpal.config import settings_from, terminal_from
from gpal.episodic_workflow.root.design_child.task import EXAMPLE, EXAMPLE_NAME
from gpal.episodic_workflow.root.design_child.task import ROLE as DESIGN_ROLE
from gpal.episodic_workflow.root.task import ROLE as ROOT_ROLE
from gpal.run import run_task
from llm_call_library import ModelTransportResponse
from method_loop.episode_folder import loaded
from method_loop.episode_folder_run import supplied

# The library's own tools and the runner's own run_episode, taken before any test stands something in their place.
LIBRARY_SITTING = sitting_tool.sitting
LIBRARY_RUN_COMMAND = command_tool.run_command
RUN_EPISODE = folder_runner.run_episode

DIRECTORY = "lists"
LINES = [f"line {number}" for number in range(1, 7)]
QUOTE = "judged on how many lines done.txt holds"
CLAIM = {
    "name": "lines_copied",
    "meaning": "how many lines done.txt holds",
    "better": "higher",
    "without_work": 0,
    "target": len(LINES),
    "change_that_matters": 1,
    "weight": 1,
    "quoted_from_task": QUOTE,
}
# What the root gives the example folder: only what its question needs, the folder relative to the working folder.
COPIER_GIVEN = {"folder": DIRECTORY, "claim": CLAIM["name"]}
NOTHING_TO_CHANGE = {"account": "The folder is written and nothing in it needs changing."}
# More scripted answers and sittings than design_child takes: only its own stop rule ends it.
SPARE = 20
# What identifies the place of an event in a record, across the processes that wrote it.
PLACE = ("event", "episode", "run", "go", "call", "child")


def task_statement():
    return (
        f"The directory {DIRECTORY} of the working folder holds the file todo.txt, with six lines. Copy every one "
        f"of its lines, in order, into done.txt in the same directory. The work is {QUOTE}."
    )


def _todo_text():
    return "".join(f"{line}\n" for line in LINES)


def _write(files):
    """Write each file, {path: text}, making its directories."""

    for path, content in files.items():
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")


def _bash(command, cwd):
    """One command run with bash in ``cwd``, as the terminal tool would answer it."""

    done = subprocess.run(["bash", "-c", command], cwd=cwd, capture_output=True, text=True, timeout=60)
    return {"command": command, "exit_code": done.returncode, "output": done.stdout + done.stderr}


class Cut(BaseException):
    """The process ends here, as if it were killed, and nothing after this point of it happens.

    A BaseException, so that no code of the run takes it for an Episode's own failure or for a tool's error.
    """


class TerminalGone(RuntimeError):
    """The terminal went away after it ran a command: a failure of what the run is supplied, which stops the run."""


# -- the made-up inputs of design_child's check go --------------------------------

# Three goes of the example in a made-up working folder: one that copies nothing, one that copies three lines,
# one that copies the rest.
MADE_UP_SITTINGS = (
    ((), "Looked at todo.txt; nothing copied yet."),
    ((f"cd {DIRECTORY} && head -n 3 todo.txt > done.txt",), "Copied the first three lines."),
    ((f"cd {DIRECTORY} && tail -n +4 todo.txt >> done.txt",), "Copied the other three lines."),
)


def _made_up_tools(working, commands, account):
    """A sitting that runs ``commands`` with bash in ``working`` and gives ``account``, and run_command there."""

    async def sitting(text, toolsets):
        ran = [_bash(command, working) for command in commands]
        calls = [{"tool": "terminal", "arguments": {"command": c["command"]}, "result": c} for c in ran]
        return {"account": account, "calls": calls, "commands": ran, "failure": None}

    async def run_command(command):
        return _bash(command, working)

    return {"sitting": sitting, "run_command": run_command}


def example_check(base):
    """design_child's check answer for the example folder, with inputs the example's own files made.

    The example is written under ``base`` and its own go is played in a made-up working folder there, once for
    each of MADE_UP_SITTINGS; the outcomes, summaries, credits and records are what its own go, internal_summary
    and credit give.
    """

    folder = base / EXAMPLE_NAME
    _write({folder / path: text for path, text in EXAMPLE.items()})
    working = base / "working"
    (working / DIRECTORY).mkdir(parents=True)
    (working / DIRECTORY / "todo.txt").write_text(_todo_text())
    with loaded(folder) as example:
        parts = example.parts
        asked = list(parts["final_to_parent"].OFFERS)
        message = {"settle": "copy the lines", "for": "to count them", "asked": asked, "given": dict(COPIER_GIVEN)}
        given = parts["read_from_parent"].read_from_parent(copy.deepcopy(message))

        def summary(outcomes):
            return parts["internal_summary"].internal_summary(copy.deepcopy(given), copy.deepcopy(outcomes))

        outcomes = []
        for commands, account in MADE_UP_SITTINGS:
            tools = {**parts["episode"].TOOLS, **_made_up_tools(working, commands, account)}
            outcome = asyncio.run(parts["task"].go(summary(outcomes), tools, None))
            outcomes.append(json.loads(json.dumps(outcome)))
        summaries = [json.loads(json.dumps(summary(outcomes[:count]))) for count in range(len(outcomes) + 1)]
        credits = [float(parts["credit"].credit(copy.deepcopy(made))) for made in summaries]
        reworded = {**outcomes[1], "account": "Copied the first three lines, after reading both files."}
        unrelated = json.loads(json.dumps(summary([outcomes[0], reworded])))
    entries = [
        {"go": go, "credit_before": credits[go - 1], "credit_after": credits[go], "outcome": outcomes[go - 1]}
        for go in range(1, len(outcomes) + 1)
    ]
    return {
        "choice": "check",
        "why": "see where the folder stands",
        "asked": asked,
        "given": dict(COPIER_GIVEN),
        "outcomes": outcomes,
        "more_established": summaries,
        "unrelated_pairs": [[summaries[2], unrelated]],
        "records": {
            "credit_still_coming": [entries[:2]],
            "nothing_coming": [entries],
            "nothing_earned_yet": [entries[:1]],
        },
    }


@pytest.fixture(scope="session")
def made_up_check(tmp_path_factory):
    return example_check(tmp_path_factory.mktemp("made_up_check"))


# -- the scripted tools and the scripted model -----------------------------------


def _folder_named(text, name):
    """The folder a design sitting's text says to write: the absolute path in it that ends in ``name``."""

    for word in re.findall(r"/[^\s'\"`]+", text):
        path = Path(word.rstrip(".,;:)"))
        if path.name == name:
            return path
    raise AssertionError(f"the sitting was not told where the folder {name} goes:\n{text}")


class ScriptedTools:
    """The scripted sitting and run_command, which stand where the library's do.

    A scripted sitting is {"files": {path: text}, "commands": [...], "account": text}, or a function of the
    sitting's text that gives one; commands run with bash in the run's working folder. ``ran`` is every command
    run, in order, over every process of the run.
    """

    def __init__(self, design_sittings, work_sittings):
        self._left = {"design": list(design_sittings), "work": list(work_sittings)}
        self._stop_after = None
        # What ends the process when run_command stops after a command: Cut, or TerminalGone.
        self.stopping = Cut
        self.unscripted = []
        self.ran = []

    def left(self, kind):
        return len(self._left[kind])

    def cut_once_after(self, command):
        """The next time run_command is sent ``command``, it runs it and the process is cut before it returns."""

        self._stop_after, self.stopping = command, Cut

    def gone_once_after(self, command):
        """The next time run_command is sent ``command``, it runs it and then raises TerminalGone."""

        self._stop_after, self.stopping = command, TerminalGone

    async def _run(self, command):
        cwd = supplied("terminal")["cwd"]
        ran = await asyncio.to_thread(_bash, command, cwd)
        self.ran.append(command)
        return ran

    async def _sitting(self, text, toolsets):
        toolsets = list(toolsets)
        kind = "design" if toolsets == ["file"] else "work"
        if not self._left[kind]:
            self.unscripted.append(kind)
            return {"account": "", "calls": [], "commands": [], "failure": f"no scripted {kind} sitting is left"}
        played = self._left[kind].pop(0)
        played = played(text) if callable(played) else played
        calls, commands = [], []
        if "file" in toolsets:
            _write(played.get("files", {}))
            calls += [{"tool": "write_file", "arguments": {"path": path}, "result": "written"} for path in played.get("files", {})]
        if "terminal" in toolsets:
            for command in played.get("commands", ()):
                ran = await self._run(command)
                commands.append(ran)
                calls.append({"tool": "terminal", "arguments": {"command": command}, "result": ran})
        return {"account": played["account"], "calls": calls, "commands": commands, "failure": None}

    async def _run_command(self, command):
        ran = await self._run(command)
        if command == self._stop_after:
            self._stop_after = None
            raise self.stopping(f"stopped after {command!r} ran and before anything came back")
        return ran

    def standing_in(self):
        """The scripted sitting and run_command, each under its library function's name."""

        @functools.wraps(LIBRARY_SITTING)
        async def sitting(text, toolsets):
            return await self._sitting(text, toolsets)

        @functools.wraps(LIBRARY_RUN_COMMAND)
        async def run_command(command):
            return await self._run_command(command)

        return sitting, run_command


class ScriptedModel:
    """Answers each Episode that asks from its own list, in order, by the role it asks under.

    It keeps what each ask carried: the text shown (``texts``) and the form of the answer, the JSON schema
    the Episode handed ask_model (``forms``).
    """

    def __init__(self, scripts):
        self._left = {role: list(answers) for role, answers in scripts.items()}
        self.asks = []
        self.unscripted = []

    def left(self, role):
        return len(self._left.get(role, ()))

    def texts(self, role):
        return [ask["text"] for ask in self.asks if ask["role"] == role]

    def forms(self, role):
        """The form of the answer each ask of ``role`` carried, in order, each as a plain dict."""

        return [ask["form"] for ask in self.asks if ask["role"] == role]

    async def __call__(self, request):
        role = request.call_role
        text = "\n".join(message["content"] for message in request.messages if message["role"] != "system")
        self.asks.append({"role": role, "text": text, "form": dict(request.answer_schema)})
        answers = self._left.get(role)
        if not answers:
            self.unscripted.append(role)
            raise RuntimeError(f"the scripted model has no answer left for {role!r}")
        return ModelTransportResponse(text=json.dumps(answers.pop(0)), route={"model": "scripted"})


class _Cutter:
    """Cuts a process right after it records an event at a place of the record where no process was cut before."""

    def __init__(self):
        self.cuts = []
        self._places = set()

    def cutting(self, run_episode):
        @functools.wraps(run_episode)
        async def cut(*args, on_event, **kwargs):
            def recorded(entry):
                on_event(entry)
                place = tuple(entry.get(key) for key in PLACE)
                if place not in self._places:
                    self._places.add(place)
                    self.cuts.append(entry)
                    raise Cut(f"cut after the {entry['event']} event of {entry['episode']}")

            return await run_episode(*args, on_event=recorded, **kwargs)

        return cut


# -- the toy task ----------------------------------------------------------------


class Toy:
    """One toy task: its working folder, its run directory, the scripted answers, and the run's record."""

    def __init__(self, base, monkeypatch, check):
        self.working = base / "working"
        (self.working / DIRECTORY).mkdir(parents=True)
        (self.working / DIRECTORY / "todo.txt").write_text(_todo_text())
        self.out = base / "run"
        self.built = {}
        self.roles = SimpleNamespace(root=ROOT_ROLE, design=DESIGN_ROLE)
        self.lines, self.claim, self.directory, self.given = LINES, CLAIM, DIRECTORY, dict(COPIER_GIVEN)
        self.task = task_statement()
        # What the root asks of the example folder: every piece it offers.
        self.asked = tuple(check["asked"])
        self._check = check
        self._monkeypatch = monkeypatch

    # -- what the root's model answers

    def name_claims(self, claim=CLAIM):
        return {"choice": "name_claims", "why": "the statement says what the work is judged on", "claims": [claim]}

    def design(self, name, rows_for=None):
        """A design choice; ``rows_for``, when given, names the claims the new Episode's report is to hold rows for."""

        chosen = {
            "choice": "design",
            "why": "the lines are copied by an Episode that works in the working folder",
            "name": name,
            "settle": "how to get every line of todo.txt copied into done.txt",
            "parent_needs": f"how many lines of todo.txt are in done.txt, measured, as a row for my claim {CLAIM['name']}",
            "known": f"todo.txt is in {DIRECTORY}; nothing has been tried yet",
        }
        if rows_for is not None:
            chosen["rows_for"] = list(rows_for)
        return chosen

    def run_episode(self, name, asked=None, given=None):
        return {
            "choice": "run",
            "why": "see how many lines it gets copied",
            "runs": [
                {
                    "episode": name,
                    "settle": "get every line of todo.txt copied into done.txt",
                    "for": f"to enter the count of lines copied for my claim {CLAIM['name']}",
                    "asked": list(self.asked if asked is None else asked),
                    "given": dict(self.given if given is None else given),
                }
            ],
        }

    def carry_out(self, command):
        return {"choice": "carry_out", "why": "the step is ready and it is mine to take", "command": command}

    def enter(self, from_go, values):
        return {
            "choice": "enter",
            "why": "the step printed the count",
            "from_go": from_go,
            "numbers": [{"claim": CLAIM["name"], "value": value} for value in values],
        }

    def look_inside(self, name):
        return {"choice": "look_inside", "why": "see what its goes ran", "episode": name, "goes": "all", "text": "whole"}

    def ends(self, count=40):
        """More ends than any run takes: only the root's own stop rule ends it."""

        return [{"choice": "end", "why": "nothing further to do"}] * count

    # -- what design_child's model and sittings answer

    def designing(self):
        """design_child writes the folder, checks it, and then has sittings that find nothing to change."""

        sitting = {"choice": "sitting", "why": "the folder is to be written", "work_on": "write every file of the folder"}
        again = {"choice": "sitting", "why": "see whether anything is left", "work_on": "change what still needs it"}
        return [sitting, copy.deepcopy(self._check), *[again] * SPARE]

    def writes_folder(self, name, changes=None):
        """design_child's sittings: the first writes the example folder, with ``changes`` ({file: text}), where its
        text says; the rest find nothing to change."""

        def written(text):
            folder = _folder_named(text, name)
            self.built[name] = folder
            files = {**EXAMPLE, **(changes or {})}
            return {
                "files": {str(folder / path): content for path, content in files.items()},
                "account": f"Wrote the folder {name} from the example Episode folder.",
            }

        return [written, *[NOTHING_TO_CHANGE] * SPARE]

    # -- running the root on the task

    def script(self, root_answers, design_answers=(), design_sittings=(), work_sittings=()):
        """The scripted model and tools for a run, standing where the library's model and terminal tools do."""

        scripted = SimpleNamespace(
            model=ScriptedModel({ROOT_ROLE: root_answers, DESIGN_ROLE: design_answers}),
            tools=ScriptedTools(design_sittings, work_sittings),
            result=None,
        )
        sitting, run_command = scripted.tools.standing_in()
        self._monkeypatch.setattr(sitting_tool, "sitting", sitting)
        self._monkeypatch.setattr(command_tool, "run_command", run_command)
        return scripted

    def start(self, scripted):
        """One process of the run: it begins the run, or continues it from its record, and gives the root's result."""

        scripted.result = asyncio.run(
            run_task(
                self.task,
                transport=scripted.model,
                model={},
                terminal=terminal_from({"GPAL_WORKING_DIRECTORY": str(self.working)}),
                out_dir=self.out,
                settings=settings_from({}),
            )
        )
        return scripted

    def start_cut(self, scripted):
        """One process of the run that its scripted run_command stops (``scripted.tools.stopping``) before the run
        ends; the test fails when the run ends instead."""

        with pytest.raises(scripted.tools.stopping):
            self.start(scripted)

    def run(self, *answers_and_sittings):
        """Run the root on the task with its model's answers, design_child's answers, and the scripted sittings."""

        return self.start(self.script(*answers_and_sittings))

    def run_in_pieces(self, *answers_and_sittings, most):
        """The same run, cut after every event it records and continued each time by a new process.

        A process is cut right after it records an event at a place of the record (PLACE) where no process was
        cut before, so every place is cut at once and the run still gets on. ``cuts`` are the events cut after;
        more than ``most`` of them fails the test, as a run that never gets on would.
        """

        scripted = self.script(*answers_and_sittings)
        cutter = _Cutter()
        self._monkeypatch.setattr(folder_runner, "run_episode", cutter.cutting(RUN_EPISODE))
        while True:
            try:
                self.start(scripted)
            except Cut:
                if len(cutter.cuts) > most:
                    pytest.fail(f"the run was cut {len(cutter.cuts)} times and had not ended")
                continue
            scripted.cuts = cutter.cuts
            return scripted

    # -- reading the record

    def all_events(self):
        return [json.loads(line) for line in (self.out / "record.jsonl").read_text().splitlines() if line.strip()]

    def events(self, kind, episode):
        """The record's events of one kind for one Episode, by its path from the root (``root/copier``)."""

        return [event for event in self.all_events() if event["event"] == kind and event["episode"] == episode]

    def outcomes(self, episode, choice=None):
        found = [event["outcome"] for event in self.events("go", episode)]
        return [outcome for outcome in found if choice is None or outcome.get("choice") == choice]

    def commissioned(self, choice):
        """Each child the root's goes of ``choice`` commissioned, as the go recorded it."""

        return [entry for outcome in self.outcomes("root", choice) for entry in outcome["commissioned"]]

    def done_lines(self):
        done = self.working / DIRECTORY / "done.txt"
        return done.read_text().splitlines() if done.exists() else None


@pytest.fixture
def toys(tmp_path, monkeypatch, made_up_check):
    """Toy tasks, each in a directory of its own under the test's directory, by name."""

    return lambda name: Toy(tmp_path / name, monkeypatch, made_up_check)


@pytest.fixture
def toy(toys):
    return toys("toy")
