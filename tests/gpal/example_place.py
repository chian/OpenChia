"""An examples place of a test's own: one small example Episode with one child, written where the test says.

The library's own examples place (``function_library/episodes/``) holds whatever is registered there at the time, and
at times nothing, so a test that needs an example Episode writes this one under its ``tmp_path`` and points the code at
it. The parent, ``word_over_folders``, commissions its child, ``word_in_folder``, once for each folder it was given
and adds up what came back; the child asks the model for one command and runs it. Both import the library's
functions as a library example does, so a copy step writes each import as one of the folder's own support.

Two fixtures, by what the code under test reads. ``examples_place`` points the lookup, and with it the designing
Episode's reads and searches with "where": "examples", at an examples place (``example_lookup.EXAMPLES``).
``library_place`` is for the copy step, which finds an example's file by its path inside the library
(``library_copies.LIBRARY``): a library of the test's own that holds the real library's shared functions as they
stand and these examples in its examples place, with the lookup pointed there too.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest

from gpal.episodic_workflow.episode_support import example_lookup, library_copies

PARENT = "word_over_folders"
CHILD = "word_in_folder"
# The child's folder, by its path inside the examples place.
CHILD_PATH = f"{PARENT}/{CHILD}"

_SHOWN_BY = "nothing yet: it is written for the tests, and no real run was made of it"
PARENT_CARD = {
    "name": PARENT,
    "title": "How many files hold a word, over several folders",
    "subject": "a parent that sends one child to each folder and adds up what came back",
    "description": (
        "Settles how many files hold a word across the folders given: each go commissions the child Episode "
        f"{CHILD} for one folder not yet looked in, and the count is the sum of what the runs brought back."
    ),
    "use_when": "the same question is to be settled in several places, one run of a child for each",
    "do_not_use_when": "there is one place to look in, which the child settles alone",
    "shown_by": _SHOWN_BY,
}
CHILD_CARD = {
    "name": CHILD,
    "inside": PARENT,
    "title": "Which files of one folder hold a word",
    "subject": "one search command the model gives, run once",
    "description": (
        "Settles which files of one folder hold a word, for a parent that asks it of each folder in turn: the model "
        "gives one command that prints them, and the go runs it."
    ),
    "use_when": "one command settles the question and the model is to choose it",
    "do_not_use_when": f"the places to look in are many, which {PARENT} shares out",
    "shown_by": _SHOWN_BY,
}
# What a lookup is asked about so that the child comes back first, and so that the parent does: the words of each
# stand in the name, title or subject of that card and fewer of them in the other's.
LIKE_THE_CHILD = "which files of one folder hold a word, by a search command the model gives"
LIKE_THE_PARENT = "a parent that sends a child to each of several folders and adds up what they found"

_STOP_RULE = """
from function_library.yield_estimators.stop_rules import finite_target

RULE = finite_target(target=1.0)
FORMULA, SETTINGS, fit, should_stop = RULE.FORMULA, RULE.SETTINGS, RULE.fit, RULE.should_stop
"""

PARENT_FILES = {
    "goal.py": '''\
"""How many files hold a word, over several folders."""

GOAL = "How many files of the given folders hold the given word."
RESULT = (
    "The number of files that hold the word in each folder, each settled by one run of the child Episode "
    "word_in_folder, and their sum once every folder is looked in."
)
''',
    "task.py": '''\
"""Each go sends the child Episode to the next folder not yet looked in."""

CHILD = "word_in_folder"


async def go(summary, tools, children):
    if not summary["left"]:
        return {"nothing_done": True}
    request = {"word": summary["word"], "folder": summary["left"][0]}
    return {"commission": [{"child": CHILD, "request": request}], "nothing_done": False}
''',
    "credit.py": '''\
"""The share of the folders looked in."""

MEANING = "The share of the given folders whose files that hold the word are counted, from 0 to 1."


def credit(summary):
    return len(summary["counted"]) / len(summary["folders"]) if summary["folders"] else 0.0
''',
    "yield_estimator.py": '"""The stop rule: the ready rule for a finite target, every folder looked in."""\n' + _STOP_RULE,
    "episode.py": '''\
"""Its tools: none, since a go only commissions the child."""

TOOLS = {}
''',
    "messages/read_from_parent.py": '''\
"""What it is given: the word and the folders."""

ACCEPTS = {
    "word": "the word to look for",
    "folders": "the paths of the folders to look in, inside the run's working folder",
}
REQUIRED = ("word", "folders")


def read_from_parent(message):
    return dict(message["given"])
''',
    "messages/internal_summary.py": '''\
"""Where it stands: how many files each folder's run found, and the folders not yet looked in."""


def internal_summary(given, outcomes):
    counted = {}
    for outcome in outcomes:
        for entry in outcome.get("commissioned", []):
            if "files" in entry.get("taken", {}):
                counted[entry["request"]["folder"]] = len(entry["taken"]["files"])
    return {
        "word": given["word"],
        "folders": list(given["folders"]),
        "counted": counted,
        "left": [folder for folder in given["folders"] if folder not in counted],
    }
''',
    "messages/final_to_parent.py": '''\
"""Its report: the count for each folder looked in, and the sum once none is left."""

OFFERS = {
    "by_folder": "how many files hold the word in each folder looked in, by the folder's path",
    "files": "how many files hold the word over all the given folders",
}


def final_to_parent(summary, asked):
    found, not_settled = {}, {}
    if "by_folder" in asked:
        found["by_folder"] = dict(summary["counted"])
    if "files" in asked and summary["left"]:
        not_settled["files"] = "not looked in: " + ", ".join(summary["left"])
    elif "files" in asked:
        found["files"] = sum(summary["counted"].values())
    return {"found": found, "not_settled": not_settled, "needs": []}
''',
    "messages/msg_to_child.py": '''\
"""What the child is asked: the files of one folder that hold the word."""


def msg_to_child(child, summary, request):
    return {
        "settle": f"which files of {request['folder']} hold the word {request['word']!r}",
        "for": "adding up how many files hold it over all the folders",
        "asked": ["files"],
        "given": request,
    }
''',
    "messages/read_from_child.py": '''\
"""What is kept of the child's report: the files it found, and why when it found none."""


def read_from_child(child, report, summary, goes):
    return {**report["found"], "not_settled": report["not_settled"]}
''',
}

CHILD_FILES = {
    "goal.py": '''\
"""Which files of one folder hold a word."""

GOAL = "Which files of the given folder hold the given word."
RESULT = "The paths of the files of the folder that hold the word, as the command the model gave printed them."
''',
    "task.py": '''\
"""The model gives one command that prints the files that hold the word, and the go runs it."""

from function_library.model_asking.model_asking import Rejection, form_and_check

FORM, admit = form_and_check({"requires": {"command": "text"}})
WORDS = (
    "Give one shell command that prints the path of each file of the folder that holds the word, one path a line "
    'and nothing else. Answer with JSON, for example {"command": "grep -rl -- word folder"}.'
)


async def go(summary, tools, children):
    if summary["files"] is not None:
        return {"nothing_done": True}
    shown = [f"word: {summary['word']}", f"folder: {summary['folder']}"]
    if summary["rejected"]:
        shown.append(f"your last answer, {summary['rejected']['gave']}, was refused: {summary['rejected']['why']}")
    if summary["failed"]:
        shown.append(f"your last command, {summary['failed']['command']}, failed: {summary['failed']['said']}")
    try:
        chosen = await tools["ask_model"]("gives the command", WORDS, "; ".join(shown), admit, FORM)
    except Rejection as rejection:
        return {"nothing_done": True, "rejected": {"gave": rejection.rejected, "why": rejection.detail}}
    ran = await tools["run_command"](chosen["command"])
    # grep exits with 1 when no file holds the word, which is an answer.
    if ran["exit_code"] not in (0, 1):
        return {"command": chosen["command"], "failed": ran["output"].strip(), "nothing_done": False}
    return {"command": chosen["command"], "files": ran["output"].split(), "nothing_done": False}
''',
    "credit.py": '''\
"""One once the files are known."""

MEANING = "1 once the files of the folder that hold the word are known, 0 before."


def credit(summary):
    return float(summary["files"] is not None)
''',
    "yield_estimator.py": '"""The stop rule: the ready rule for a finite target, the files known."""\n' + _STOP_RULE,
    "episode.py": '''\
"""Its tools: asking the model, and one command."""

from function_library.commands.terminal_command import run_command
from function_library.model_asking.model_asking import ask_model

TOOLS = {"ask_model": ask_model, "run_command": run_command}
''',
    "messages/read_from_parent.py": '''\
"""What it is given: the word and the one folder."""

ACCEPTS = {
    "word": "the word to look for",
    "folder": "the path of the folder to look in, inside the run's working folder",
}
REQUIRED = ("word", "folder")


def read_from_parent(message):
    return dict(message["given"])
''',
    "messages/internal_summary.py": '''\
"""Where it stands: the files found, and what the last go came to when it found none."""


def internal_summary(given, outcomes):
    found = [outcome["files"] for outcome in outcomes if "files" in outcome]
    last = outcomes[-1] if outcomes else {}
    return {
        "word": given["word"],
        "folder": given["folder"],
        "files": found[-1] if found else None,
        "rejected": last.get("rejected"),
        "failed": {"command": last["command"], "said": last["failed"]} if "failed" in last else None,
    }
''',
    "messages/final_to_parent.py": '''\
"""Its report: the files that hold the word, or why they are not known."""

OFFERS = {"files": "the paths of the files of the folder that hold the word"}


def final_to_parent(summary, asked):
    if "files" not in asked:
        return {"found": {}, "not_settled": {}, "needs": []}
    if summary["files"] is not None:
        return {"found": {"files": summary["files"]}, "not_settled": {}, "needs": []}
    if summary["failed"]:
        why = f"the command {summary['failed']['command']} failed: {summary['failed']['said']}"
    else:
        why = "no command was run that printed them"
    return {"found": {}, "not_settled": {"files": why}, "needs": []}
''',
}


def _write_folder(folder: Path, files: dict[str, str]) -> None:
    for file, text in files.items():
        (folder / file).parent.mkdir(parents=True, exist_ok=True)
        (folder / file).write_text(text, encoding="utf-8")


def write_examples(place: Path) -> Path:
    """The examples place at ``place``: the parent's folder with the child's inside it, and both registered."""

    _write_folder(place / PARENT, PARENT_FILES)
    _write_folder(place / PARENT / CHILD, CHILD_FILES)
    (place / example_lookup.INDEX).write_text(json.dumps({"examples": [PARENT_CARD, CHILD_CARD]}), encoding="utf-8")
    return place


@pytest.fixture
def examples_place(tmp_path, monkeypatch):
    """The example Episodes in an examples place of the test's own, where a lookup and a read among the examples
    find them."""

    place = write_examples(tmp_path / "examples")
    monkeypatch.setattr(example_lookup, "EXAMPLES", place)
    return place


@pytest.fixture
def library_place(tmp_path, monkeypatch):
    """A library of the test's own, where a copy step finds its files: the real library's shared functions as they
    stand, and the example Episodes in its examples place."""

    place = tmp_path / "library"
    shutil.copytree(library_copies.LIBRARY, place, ignore=shutil.ignore_patterns(library_copies.EPISODES, "__pycache__"))
    examples = write_examples(place / library_copies.EPISODES)
    monkeypatch.setattr(library_copies, "LIBRARY", place)
    monkeypatch.setattr(example_lookup, "EXAMPLES", examples)
    return place
