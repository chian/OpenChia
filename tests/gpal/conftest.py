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
* ``gpal.episodic_workflow.episode_support.sitting.sitting(text, toolsets)`` plays the next scripted
  sitting: a sitting with the "file" tool set alone is design_child writing a
  folder, and one with "file" and "terminal" is a built Episode working in the
  run's working folder. It writes the scripted sitting's files when it has the
  "file" tool set, and runs its commands with bash in the working folder when it
  has "terminal";
* ``gpal.episodic_workflow.episode_support.terminal_command.run_command(command)`` runs the one
  command with bash in the working folder.

design_child's first scripted sitting writes design_child's own EXAMPLE folder
(from its task.py), with any changes a test asks for, into the folder its
sitting text names, so the folder the root runs is the example a designer is
shown. Every message, go, tool call, commission, credit, fit, stop decision and
report is read back from the run's record.
"""

from __future__ import annotations

import asyncio
import json
import re
import subprocess
from pathlib import Path
from types import SimpleNamespace

import pytest

import gpal.episodic_workflow.episode_support.sitting
import gpal.episodic_workflow.episode_support.terminal_command
from gpal.config import settings_from, terminal_from
from gpal.episodic_workflow.root.design_child.task import EXAMPLE
from gpal.run import ROOT_FOLDER, run_task
from llm_call_library import ModelTransportResponse
from method_loop.episode_folder import load
from method_loop.episode_folder_run import supplied

DESIGN_CHILD = ROOT_FOLDER / "design_child"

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
# What the root asks of the example folder: every piece it offers.
COPIER_ASKED = ("copied_lines", "todo_lines", "how")
# What the root gives the example folder: only what its question needs.
COPIER_GIVEN = {"directory": DIRECTORY, "claim": CLAIM["name"]}
NOTHING_TO_CHANGE = {"account": "The folder is written and nothing in it needs changing."}
# More scripted answers and sittings than design_child takes: only its own stop rule ends it.
SPARE = 20


def task_statement():
    return (
        f"The directory {DIRECTORY} of the working folder holds the file todo.txt, with six lines. Copy every one "
        f"of its lines, in order, into done.txt in the same directory. The work is {QUOTE}."
    )


# -- what the root's model answers ---------------------------------------------


def name_claims(claim=CLAIM):
    return {"choice": "name_claims", "why": "the statement says what the work is judged on", "claims": [claim]}


def design(name):
    return {
        "choice": "design",
        "why": "the lines are copied by an Episode that works in the working folder",
        "name": name,
        "settle": "how to get every line of todo.txt copied into done.txt",
        "parent_needs": f"how many lines of todo.txt are in done.txt, measured, as a row for my claim {CLAIM['name']}",
        "known": f"todo.txt is in the directory {DIRECTORY}; nothing has been tried yet",
    }


def run(name, asked=COPIER_ASKED, given=COPIER_GIVEN):
    return {
        "choice": "run",
        "why": "see how many lines it gets copied",
        "runs": [
            {
                "episode": name,
                "settle": "get every line of todo.txt copied into done.txt",
                "for": f"to enter the count of lines copied for my claim {CLAIM['name']}",
                "asked": list(asked),
                "given": dict(given),
            }
        ],
    }


def carry_out(command):
    return {"choice": "carry_out", "why": "the step is ready and it is mine to take", "command": command}


def enter(from_go, values):
    return {
        "choice": "enter",
        "why": "the step printed the count",
        "from_go": from_go,
        "numbers": [{"claim": CLAIM["name"], "value": value} for value in values],
    }


def ends(count=40):
    """More ends than any run takes: only the root's own stop rule ends it."""

    return [{"choice": "end", "why": "nothing further to do"}] * count


# -- what design_child's model answers -----------------------------------------
# Made-up outcomes, summaries and records in the forms the example folder's go and internal_summary give.

MEASURING = "the measuring command"


def _measured(copied):
    output = f"todo.txt {len(LINES)}\ndone.txt {copied}\ncopied {copied}\n"
    return {"command": 1, "exit_code": 0, "output": output, "todo": len(LINES), "done": copied, "copied": copied}


def _outcome(copied, account):
    copying = {"command": f"cd {DIRECTORY} && cp todo.txt done.txt", "exit_code": 0, "output": ""}
    measured = _measured(copied)
    return {
        "account": account,
        "commands": [copying, {"command": MEASURING, "exit_code": 0, "output": measured["output"]}],
        "failure": None,
        "measurement": measured,
        "nothing_done": False,
    }


def _summary(copied, account=""):
    return {
        **COPIER_GIVEN,
        "known": None,
        "for": "to enter the count",
        "measurement": None if copied is None else {**_measured(copied), "go": 0},
        "last_account": account,
        "last_failure": None,
        "how": account,
    }


def _entry(go, before, after):
    outcome = {"account": "", "commands": [], "failure": None, "measurement": None, "nothing_done": after is None}
    if after is not None:
        outcome = _outcome(after, "copied lines")
    return {"go": go, "credit_before": float(before or 0), "credit_after": float(after or 0), "outcome": outcome}


def check(asked=COPIER_ASKED):
    return {
        "choice": "check",
        "why": "see where the folder stands",
        "asked": list(asked),
        "given": dict(COPIER_GIVEN),
        "outcomes": [_outcome(3, "copied three lines"), _outcome(6, "copied the other three lines")],
        "more_established": [_summary(None), _summary(3, "copied three lines"), _summary(6, "copied all lines")],
        "unrelated_pairs": [[_summary(3, "copied three lines"), _summary(3, "copied three lines with head")]],
        "records": {
            "credit_still_coming": [[_entry(1, None, 3)]],
            "nothing_coming": [[_entry(1, None, 3), _entry(2, 3, 6)]],
            "nothing_earned_yet": [[_entry(1, None, None), _entry(2, None, None)]],
        },
    }


def designing(asked=COPIER_ASKED):
    """design_child writes the folder, checks it, and then has sittings that find nothing to change."""

    sitting = {"choice": "sitting", "why": "the folder is to be written", "work_on": "write every file of the folder"}
    again = {"choice": "sitting", "why": "see whether anything is left", "work_on": "change what still needs it"}
    return [sitting, check(asked), *[again] * SPARE]


# -- the scripted tools and the scripted model -----------------------------------


def _folder_named(text, name):
    """The folder a design sitting's text says to write: the absolute path in it that ends in ``name``."""

    for word in re.findall(r"/[^\s'\"`]+", text):
        path = Path(word.rstrip(".,;:)"))
        if path.name == name:
            return path
    raise AssertionError(f"the sitting was not told where the folder {name} goes:\n{text}")


def _bash(command):
    """One command run with bash in the run's working folder, as the terminal tool would answer it."""

    done = subprocess.run(
        ["bash", "-c", command], cwd=supplied("terminal")["cwd"], capture_output=True, text=True, timeout=60
    )
    return {"command": command, "exit_code": done.returncode, "output": done.stdout + done.stderr}


class ScriptedTools:
    """The scripted sitting and run_command.

    A scripted sitting is {"files": {path: text}, "commands": [...], "account": text}, or a function of the
    sitting's text that gives one; commands run in the working folder.
    """

    def __init__(self, design_sittings, work_sittings):
        self._left = {"design": list(design_sittings), "work": list(work_sittings)}
        self.unscripted = []

    def left(self, kind):
        return len(self._left[kind])

    async def sitting(self, text, toolsets):
        toolsets = list(toolsets)
        kind = "design" if toolsets == ["file"] else "work"
        if not self._left[kind]:
            self.unscripted.append(kind)
            return {"account": "", "calls": [], "commands": [], "failure": f"no scripted {kind} sitting is left"}
        played = self._left[kind].pop(0)
        played = played(text) if callable(played) else played
        calls, commands = [], []
        if "file" in toolsets:
            for path, content in played.get("files", {}).items():
                target = Path(path)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(content, encoding="utf-8")
                calls.append({"tool": "write_file", "arguments": {"path": str(target)}, "result": "written"})
        if "terminal" in toolsets:
            for command in played.get("commands", ()):
                ran = await asyncio.to_thread(_bash, command)
                commands.append(ran)
                calls.append({"tool": "terminal", "arguments": {"command": command}, "result": ran})
        return {"account": played["account"], "calls": calls, "commands": commands, "failure": None}

    async def run_command(self, command):
        return await asyncio.to_thread(_bash, command)


class ScriptedModel:
    """Answers each Episode that asks from its own list, in order, by the role it asks under."""

    def __init__(self, scripts):
        self._left = {role: list(answers) for role, answers in scripts.items()}
        self.asks = []
        self.unscripted = []

    def left(self, role):
        return len(self._left.get(role, ()))

    def texts(self, role):
        return [ask["text"] for ask in self.asks if ask["role"] == role]

    async def __call__(self, request):
        role = request.call_role
        text = "\n".join(message["content"] for message in request.messages if message["role"] != "system")
        self.asks.append({"role": role, "text": text})
        answers = self._left.get(role)
        if not answers:
            self.unscripted.append(role)
            raise RuntimeError(f"the scripted model has no answer left for {role!r}")
        return ModelTransportResponse(text=json.dumps(answers.pop(0)), route={"model": "scripted"})


@pytest.fixture
def toy(tmp_path, monkeypatch):
    """The toy task's working folder, and a way to run the root on it with scripted answers and sittings."""

    working = tmp_path / "working"
    (working / DIRECTORY).mkdir(parents=True)
    (working / DIRECTORY / "todo.txt").write_text("".join(f"{line}\n" for line in LINES))
    out = tmp_path / "run"
    roles = SimpleNamespace(root=load(ROOT_FOLDER).parts["task"].ROLE, design=load(DESIGN_CHILD).parts["task"].ROLE)
    built = {}

    def writes_folder(name, changes=()):
        """design_child's sittings: the first writes the example folder, with ``changes`` (file, text), where its
        text says; the rest find nothing to change."""

        def written(text):
            folder = _folder_named(text, name)
            built[name] = folder
            files = {**EXAMPLE, **dict(changes)}
            return {
                "files": {str(folder / path): content for path, content in files.items()},
                "account": f"Wrote the folder {name} from the example Episode folder.",
            }

        return [written, *[NOTHING_TO_CHANGE] * SPARE]

    def run_root(root_answers, design_answers=(), design_sittings=(), work_sittings=()):
        """Run the root on the task with its model's answers, design_child's answers, and the scripted sittings."""

        model = ScriptedModel({roles.root: root_answers, roles.design: design_answers})
        scripted = ScriptedTools(design_sittings, work_sittings)
        monkeypatch.setattr(gpal.episodic_workflow.episode_support.sitting, "sitting", scripted.sitting)
        monkeypatch.setattr(gpal.episodic_workflow.episode_support.terminal_command, "run_command", scripted.run_command)
        result = asyncio.run(
            run_task(
                task_statement(),
                transport=model,
                model={},
                terminal=terminal_from({"GPAL_WORKING_DIRECTORY": str(working)}),
                out_dir=out,
                settings=settings_from({}),
            )
        )
        return SimpleNamespace(result=result, model=model, tools=scripted)

    def all_events():
        return [json.loads(line) for line in (out / "record.jsonl").read_text().splitlines() if line.strip()]

    def events(kind, episode):
        """The record's events of one kind for one Episode, by its path from the root (``root/copier``)."""

        return [event for event in all_events() if event["event"] == kind and event["episode"] == episode]

    def outcomes(episode, choice=None):
        found = [event["outcome"] for event in events("go", episode)]
        return [outcome for outcome in found if choice is None or outcome.get("choice") == choice]

    def commissioned(choice):
        """Each child the root's goes of ``choice`` commissioned, as the go recorded it."""

        return [entry for outcome in outcomes("root", choice) for entry in outcome["commissioned"]]

    def done_lines():
        done = working / DIRECTORY / "done.txt"
        return done.read_text().splitlines() if done.exists() else None

    return SimpleNamespace(
        out=out,
        working=working,
        roles=roles,
        built=built,
        lines=LINES,
        claim=CLAIM,
        directory=DIRECTORY,
        task=task_statement(),
        run=run_root,
        all_events=all_events,
        events=events,
        outcomes=outcomes,
        commissioned=commissioned,
        done_lines=done_lines,
        name_claims=name_claims,
        design=design,
        run_episode=run,
        carry_out=carry_out,
        enter=enter,
        ends=ends,
        designing=designing,
        writes_folder=writes_folder,
    )
