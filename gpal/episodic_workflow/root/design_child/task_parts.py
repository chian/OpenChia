"""What the designing Episode's model is sent at a go with one part of the folder open: its words and its view.

Each go is one fresh request: the words (what every go needs, the task itself)
and the view (what code shows of the work so far). At go 30 of a real run a
request was about 170,000 characters, most of it about parts of the folder the
go was not working on: every question of every grader and every section of the
words (the files of a whole folder come to about 33,000). What a go needs is what could change which next step is
valid, what work would be done twice, or how a result can be used. So:

- The view holds, whatever part is open, what the parent asked and needs back,
  what the Episode is to be built around, a checklist of the folder's parts,
  every file of the folder written, whole, every example Episode's file read
  or brought by a lookup, and the list of what was tried. The checklist opens with one line for the
  folder's files (how many are written, which parts have something to address)
  and has one line a part, with a marker first that code works out from what
  the line knows (to write, how many things to address, not all tested, done),
  then its state (written, loads, where a file does not parse, questions met,
  tests with something against it, tests not made). A part's line once ran to
  several clauses, all needed to tell what was left to do; a marker lets the
  state of every part be taken in at a glance. What a part's line holds back
  is what the tests and graders say against it, never its files: when only the
  part open showed its file, a read of another file opened that one's part and
  took the first off the screen, and three live runs read two files of their
  own folder in turn until their stop rule ended them (``folder_files_kept``).
- One part is open in full: its files whole, each line with its number (a test
  that names a line is read against the file), the graders' questions answered
  against it with their quotes and why (those answered its way only counted),
  every test's sentences about its files as the tests say them, and the example
  Episode's file like it when one was read or brought by a lookup (the other example files stand
  in a section of their own, and so do the folder's other files written); what the library holds for the
  part, read from the library when the part is shown (``library_for``: each example Episode's file like it with
  its card's words, each file kept by a type that serves it with what the file says of itself); with the stop
  rule, what the library's own files say is worth showing while the folder has no stop rule or one of its own
  (``_entries_of_the_library``). The folder as a whole is a part too:
  its checks with what they saw, what was measured, the latest real run, the
  tests not made, the scoring sheet and the made-up inputs of the latest check.
- The words are split the same way. Each section of them goes always, with the
  parts it is about, or under the condition it applies to (the measures a parent
  counts; children, when the folder commissions them). Nothing is reworded:
  ``pieces`` cuts the words as they stand into pieces that join back into
  exactly them.

Which part is open is kept by the summary (``messages/internal_summary_parts``):
the part the latest answer named under "open", or else the part its step worked
on. Code imposes no order and refuses no part; a name that is no part is read as
no name, and the next view says so in one line.
"""

from __future__ import annotations

import ast
import importlib
import json
import re
import textwrap
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

from gpal.episodic_workflow.episode_support.episode_graders import ELEMENTS
from gpal.episodic_workflow.episode_support.episode_graders_questions import PRINCIPLE, QUESTIONS
from gpal.episodic_workflow.episode_support.folder_tests import CHILD_RUNS, TESTS
from gpal.episodic_workflow.episode_support import example_lookup, lesson_lookup, library_search
from gpal.episodic_workflow.episode_support.library_copies import EPISODES, SUPPORT, shared_modules, support_copy, target_of, unchanged_copy
from gpal.episodic_workflow.episode_support.library_copies import LIBRARY as LIBRARY_PLACE
from episode_runtime.episode_folder import PARTS, PARTS_FOR_CHILDREN

from .credit import checks_of
from .messages.internal_summary import BROUGHT_BY, ENDED, LEFT_OUT_GOES, REFUSED_GOES, THIS_GO
from .messages.internal_summary_parts import (
    EXAMPLES_READ,
    FOLDER_PARTS,
    NOT_A_PART,
    OPEN,
    OPEN_PART,
    PART_WORDS,
    READ_IN_PARTS,
    WHOLE,
    example_part,
    part_of,
)

# Where a place of what the model is shown says that what a go added is not shown there, and where the summary as
# shown says it of the graders' sheets: the same keys the task's leaving out of a refused request writes.
NOT_SHOWN, SHEETS_NOT_SHOWN = "not_shown", "sheets_not_shown"
# The part the library's ready stop rules are shown with, and the file whose text its entry's condition reads.
STOP_RULE, STOP_RULE_FILE = "stop_rule", "yield_estimator.py"

# -- the words, split by part ---------------------------------------------------------------------------------------

# Where a piece of the words goes: with every go, with a part when that part is open, or under a condition of the
# request or the folder: the parent counts measures, or the folder holds a message to or from children.
ALWAYS, MEASURES, COMMISSIONS = "always", "measures", "commissions"
EVERY_PART = tuple(FOLDER_PARTS)
# The words before their first heading: the designing Episode's choices and the form of its answer.
OPENING = ""


def _questions_line(question: dict[str, Any]) -> str:
    """The start of a question's line in the words: its kind, who answers it, and the question."""

    return f"  {'P' if question['kind'] == PRINCIPLE else 'V'} {'code' if question['code'] is not None else 'grader'}: {question['ask']}"


def _graders_openers() -> tuple[tuple[str, tuple[str, ...]], ...]:
    """Each element's line and each question's line in THE GRADERS: a question goes with the part of the file it is
    about, an element's line with every part one of its questions is about."""

    openers: list[tuple[str, tuple[str, ...]]] = [("The elements, each with its questions", EVERY_PART)]
    for element, entry in ELEMENTS.items():
        about = tuple(dict.fromkeys(part_of(question["file"]) for question in QUESTIONS[element]))
        openers.append((f"{element}: {entry['what']}", about))
        openers += [(_questions_line(question), (part_of(question["file"]),)) for question in QUESTIONS[element]]
    return tuple(openers)


# Each heading of the words with where its text goes, and the lines within it that begin a piece going elsewhere, each
# with where that piece goes; a piece runs to the next such line or heading. A line one of these does not find, the
# piece before it holds, so a section reworded later loses nothing: at most it goes with more than it needs.
SECTIONS: dict[str, tuple[tuple[str, ...], tuple[tuple[str, tuple[str, ...]], ...]]] = {
    OPENING: (
        (ALWAYS,),
        (
            # What each check tries and what its made-up inputs are for belongs to the folder as a whole.
            ("  folder_loads: every file loads", (WHOLE,)),
            ('  {"choice": "check", "asked"', (ALWAYS,)),
            ("  A whole check answer, small", (WHOLE,)),
            ("Your credit is the scoring sheet's", (ALWAYS,)),
        ),
    ),
    "WHAT AN EPISODE IS": ((ALWAYS,), ()),
    "SETTLING EACH PART FOR THIS QUESTION": (
        (ALWAYS,),
        (
            ("Do not settle the child's question while designing it.", ("task",)),
            ("The goal names what is to be settled", ("goal",)),
            ("Before the goal is written, answer for the Episode", ("goal", "task")),
            ("Credit is how the Episode, and its parent, tell", ("credit",)),
            ("Credit that rises with the work reads", ("credit",)),
            ("A parent's credit reads what its children's reports brought", ("credit", "children")),
            ("The stop rule ends the Episode by its own evidence.", ("stop_rule",)),
            ("Whatever the rule, it ends an Episode that never earns anything", ("stop_rule",)),
            ("A child Episode knows its goal and what its message gives it", ("from_parent",)),
            ('Its message\'s "settle" and "for" say', ("from_parent", "task")),
        ),
    ),
    "WHAT GOES UP": ((ALWAYS,), ()),
    "THE FILES OF AN EPISODE FOLDER": (
        (ALWAYS,),
        (
            *((file, (part_of(file),)) for file in PARTS),
            ("A message to an Episode is {", ("from_parent", "children")),
            ("A report from an Episode is {", ("report", "children")),
            ("A record entry, one for each go", ("stop_rule",)),
            ("Tools are the Episode's own copies of library functions", ("task", "tools")),
            ("Every Episode acts in the run's working folder, so no Episode", (ALWAYS,)),
            ("The folder's files are loaded as that Episode's own private package", (ALWAYS,)),
        ),
    ),
    "A GO THAT COMMISSIONS CHILDREN": (("children", COMMISSIONS), ()),
    "NUMBERS A PARENT COUNTS": ((MEASURES,), ()),
    "A HANDS-ON EPISODE": (("task",), (("Whatever an Episode is, these hold for it.", (ALWAYS,)),)),
    # No piece of the request says that the Episode is to work out a step that cannot be undone, so this goes always.
    "AN EPISODE THAT WORKS OUT A STEP THAT CANNOT BE UNDONE": ((ALWAYS,), ()),
    "THE LIBRARY TOOLS": (("task", "tools"), ()),
    "THE GRADERS": ((ALWAYS,), _graders_openers()),
}

def pieces(words: str) -> list[tuple[str, tuple[str, ...]]]:
    """The words cut into pieces, each with where it goes. Joined with line breaks, the pieces are the words."""

    lines = words.split("\n")
    cuts = [(0, SECTIONS[OPENING][0])]
    openers = SECTIONS[OPENING][1]
    for number, line in enumerate(lines):
        if line and line in SECTIONS:
            cuts.append((number, SECTIONS[line][0]))
            openers = SECTIONS[line][1]
            continue
        goes = next((to for opener, to in openers if line.startswith(opener)), None)
        if goes is not None and number:
            cuts.append((number, goes))
    ends = [number for number, _ in cuts[1:]] + [len(lines)]
    return [("\n".join(lines[start:end]), to) for (start, to), end in zip(cuts, ends) if end > start]


def conditions(summary: Mapping[str, Any]) -> set[str]:
    """The conditions that hold: the parent counts measures; the folder holds a message to or from children."""

    files = summary["files"]
    held = {
        MEASURES: "measures" in summary["given"],
        COMMISSIONS: any(file in files and (files[file].get("text") is not None or NOT_SHOWN in files[file]) for file in PARTS_FOR_CHILDREN),
    }
    return {name for name, holds in held.items() if holds}


def _joined(cut: list[tuple[str, tuple[str, ...]]], sent: set[str]) -> str:
    """The pieces going to ``sent``, in order: pieces next to each other as the words have them, and a blank line
    where a piece between them is left out."""

    text, before = "", False
    for piece, to in cut:
        if not sent & set(to):
            before = False
            continue
        text = text + "\n" + piece if before else (text.rstrip("\n") + "\n\n" + piece.lstrip("\n") if text else piece.lstrip("\n"))
        before = True
    return text.rstrip("\n")


def words_for(words: str, sent: set[str]) -> str:
    """The words for ``sent``, the destinations that apply."""

    return _joined(pieces(words), sent)


def instructions(words: str, summary: Mapping[str, Any], part: str) -> str:
    """The words of a go with ``part`` open: what every go needs, what belongs to ``part``, and what the request or
    the folder calls for."""

    return words_for(words, {ALWAYS, part} | conditions(summary))


# -- what code finds of a file that its text does not say ------------------------------------------------------------


def unreadable(file: str, text: str) -> str | None:
    """Where a file of the folder cannot be read as what it is, as code finds it: a Python file that does not parse,
    with the error and its line, or a JSON file that is no JSON; None otherwise. Every file written stands whole in
    the view, so what a file defines is in its text; where its text breaks is not, and the next change turns on it."""

    if file.endswith(".json"):
        try:
            json.loads(text)
        except ValueError as error:
            return f"is no JSON: {error}"
        return None
    if not file.endswith(".py"):
        return None
    try:
        ast.parse(text)
    except SyntaxError as error:
        return f"does not parse: {error.msg} at line {error.lineno}"
    return None


# -- the checklist ------------------------------------------------------------------------------------------------


def _files_of(summary: Mapping[str, Any], part: str) -> list[str]:
    """The files the part holds: those of its own the folder holds, and those of the contract it lacks; for the folder
    as a whole, the files of the folder no other part holds."""

    held = summary["files"]
    if part == WHOLE:
        return [file for file in held if part_of(file) == WHOLE]
    own = [file for file in FOLDER_PARTS[part] if file in held or file in PARTS]
    # The folder's own copies of the library in support/ belong to the tools.
    return own + sorted(file for file in held if part_of(file) == part and file not in own)


def _held(seen: Mapping[str, Any] | None) -> bool:
    return seen is not None and (seen.get("text") is not None or NOT_SHOWN in seen)


def _state(file: str, seen: Mapping[str, Any] | None) -> str:
    if not _held(seen):
        return f"{file} not written"
    loads = {True: ", loads", False: ", does not load", None: ""}[seen.get("loads")]
    broken = unreadable(file, seen["text"]) if seen.get("text") is not None else None
    return f"{file} written{loads}" + (f", {broken}" if broken else "") + ("; its text is not shown (see the file above)" if NOT_SHOWN in seen else "")


def _about(question_file: str, files: Sequence[str], part: str) -> bool:
    """Whether a question about ``question_file`` is about one of ``files``: the folder as a whole takes the questions
    about a file no other part holds, its own grader's among them."""

    return question_file in files or (part == WHOLE and part_of(question_file) == WHOLE)


def _answered(summary: Mapping[str, Any], files: Sequence[str], part: str) -> list[tuple[str, dict[str, Any]]]:
    """Each question the graders answered about ``files`` when they last judged the folder, with its element."""

    return [
        (element, each)
        for element, sheet in summary["sheets"].items()
        for each in sheet.get("questions") or ()
        if _about(each["about"], files, part)
    ]


def _questions_against(summary: Mapping[str, Any], files: Sequence[str], part: str) -> list[dict[str, Any]]:
    """The questions the graders answered against ``files`` when they last judged the folder, as the part open lists
    them; none while how they were answered is not shown."""

    if SHEETS_NOT_SHOWN in summary:
        return []
    return [each for _, each in _answered(summary, files, part) if not each["counts"]]


def _not_judged(summary: Mapping[str, Any], files: Sequence[str], part: str) -> list[str]:
    """The elements with a question about ``files`` whose grader could not judge the folder."""

    return [
        element
        for element, sheet in summary["sheets"].items()
        if sheet.get("failed") is not None and any(_about(question["file"], files, part) for question in QUESTIONS[element])
    ]


def _questions_state(summary: Mapping[str, Any], files: Sequence[str], part: str) -> str:
    if not summary["sheets"]:
        return "not judged yet"
    if SHEETS_NOT_SHOWN in summary:
        return "how its questions were answered is not shown (see the folder as a whole)"
    answered = _answered(summary, files, part)
    said = f"{sum(each['counts'] for _, each in answered)} of {len(answered)} graders' questions met" if answered else "no grader's question on it"
    failed = _not_judged(summary, files, part)
    return said + (f"; not judged by {', '.join(failed)}, whose grader's answer could not be used" if failed else "")


def _made(summary: Mapping[str, Any]) -> list[tuple[str, Mapping[str, Any]]]:
    """The tests' results that are shown: after the latest change, and of the latest real run."""

    made = []
    if summary["tests"] is not None and NOT_SHOWN not in summary["tests"]:
        made.append(("after the latest change", summary["tests"]))
    real = summary["real_run"]
    if real is not None and NOT_SHOWN not in real and "failed" not in real:
        made.append((f"of the real run at go {real['go']}", real))
    return made


def _sentences(made: Mapping[str, Any], file: str) -> list[tuple[list[str], Any, list[Any]]]:
    """What the tests said of ``file``: each sentence as the tests said it, with the names of the tests that said it
    and the lines of what those tests saw there (an entry's "seen"), each line once."""

    said = made.get("by_file", {}).get(file) or []
    named: dict[str, list[str]] = {}
    seen: dict[str, list[Any]] = {}
    for name, entry in (made.get("results") or {}).items():
        if entry.get("made") or entry.get("kept"):
            sentence = (entry.get("by_file") or {}).get(file)
            if sentence is not None:
                key = json.dumps(sentence, sort_keys=True)
                named.setdefault(key, []).append(name)
                lines = seen.setdefault(key, [])
                lines += [line for line in (entry.get("seen") or {}).get(file, ()) if line not in lines]
    return [
        (named.get(key, []), sentence, seen.get(key, []))
        for sentence in (said if isinstance(said, list) else [said])
        for key in [json.dumps(sentence, sort_keys=True)]
    ]


def _tests_state(summary: Mapping[str, Any], files: Sequence[str], unmade: Sequence[str], of: Sequence[str]) -> list[str]:
    """The tests in the line: those with something against ``files`` by name, that what some said is not shown, and
    how many of the tests of them are not made on the folder as it stands. Nothing against them needs no clause:
    the marker says it."""

    names = [
        f"{name} ({when.removeprefix('of ')})" if when.startswith("of the real run") else name
        for when, _, names, _, _ in _test_sentences(summary, files)
        for name in (names or ["a test not named"])
    ]
    said = [f"tests with something against it: {', '.join(dict.fromkeys(names))}"] * bool(names)
    said += ["what some tests said is not shown (see the part)"] * _tests_hidden(summary)
    said += [f"tests of it not made yet on the folder as it stands: {len(unmade)} of {len(of)}"] * bool(unmade)
    return said


def _examples_of(summary: Mapping[str, Any], part: str) -> list[str]:
    return [path for path in summary.get(EXAMPLES_READ, {}) if example_part(path) == part]


def _was_read(parts: Sequence[Mapping[str, Any]]) -> bool:
    """Whether a read brought some of an example's file, and not a lookup alone."""

    return any(each["read"] for each in parts)


def _examples_said(summary: Mapping[str, Any], part: str) -> list[str]:
    """The clauses of a part's line naming the example's files like it: those read, and those a lookup brought."""

    paths = _examples_of(summary, part)
    read = [path for path in paths if _was_read(summary[EXAMPLES_READ][path])]
    brought = [path for path in paths if path not in read]
    return [f"the example's {', '.join(read)} read"] * bool(read) + [f"the example's {', '.join(brought)} brought by a lookup"] * bool(brought)


def _passed(checks: Mapping[str, Any]) -> dict[str, bool]:
    return checks["passed"] if NOT_SHOWN in checks else {name: found["passed"] for name, found in checks.items()}


def _checks_state(summary: Mapping[str, Any]) -> list[str]:
    """The checks in the folder's line: how many of those made passed, those not passed, those waiting for made-up
    inputs; nothing before any check is made, which its marker says."""

    passed = _passed(summary["checks"])
    if not passed:
        return []
    failing = [name for name, ok in passed.items() if not ok]
    waiting = _checks_waiting(summary)
    return [
        f"checks {len(passed) - len(failing)} of {len(passed)} made passed"
        + (f" (not passed: {', '.join(failing)})" if failing else "")
        + (f"; not made for want of made-up inputs: {', '.join(waiting)}" if waiting else "")
    ]


def _checks_waiting(summary: Mapping[str, Any]) -> list[str]:
    passed = _passed(summary["checks"])
    return [name for name in checks_of(summary["given"]) if name not in passed]


def _real_state(summary: Mapping[str, Any]) -> str:
    real = summary["real_run"]
    if real is None:
        return "no real run yet"
    if "failed" in real:
        return f"the real run at go {real['go']} failed"
    return f"the real run at go {real['go']} made {real['goes']} goes, ended {ENDED.get(real.get('ended_by'), 'as it did')}, {real['changes_since']} changes since"


def _whole_line(summary: Mapping[str, Any]) -> str:
    """The folder as a whole in one line: its checks, its real run, its levels and credit, its made-up inputs, the
    tests not made yet, and the files no other part holds."""

    levels = ", ".join(f"{level} {'none' if share is None else f'{share:.2f}'}" for level, share in summary["levels"].items())
    scored = summary["scoring"]
    made_up = summary["made_up"]
    of = _tests_of(summary, (), WHOLE)
    unmade = _unmade(summary, (), WHOLE)
    said = [
        *_checks_state(summary),
        _real_state(summary),
        f"tests by level: {levels}",
        # Before any test is made, the marker and the levels say it.
        *[f"tests not made yet on the folder as it stands: {len(unmade)} of {len(of)}"] * bool(unmade and (summary["tests"] or summary["real_run"])),
        f"credit {scored['credit']:.4g} of the most {scored['most']:.4g}",
        "made-up inputs of a check kept" if made_up is not None else "no made-up inputs yet",
    ]
    files = _files_of(summary, WHOLE)
    others = [_state(file, summary["files"][file]) for file in files]
    said.append(f"files no other part holds: {'; '.join(others)}" if others else "no file that no other part holds")
    said.append(_questions_state(summary, files, WHOLE))
    if files:
        said += _tests_state(summary, files, (), of)
    return "; ".join(said)


def part_line(summary: Mapping[str, Any], part: str, is_open: bool, mark: str | None = None) -> str:
    """One part in one line: its marker first, then its files' state (a file that does not parse says where), the
    graders' questions met on it, the tests with something against it and those not made yet, the example's file like
    it read or brought by a lookup. Its files' text stands whole above it, whichever part is open, so the line does not say what they
    define. A part none of whose files is written says which they are and the tests with something against them,
    nothing of graders or tests not made."""

    mark = marker(summary, part) if mark is None else mark
    head = f"- [{mark}] {part} ({PART_WORDS[part]})" + (": OPEN, shown in full above" if is_open else "")
    if part == WHOLE:
        return f"{head}: {_whole_line(summary)}."
    files = _files_of(summary, part)
    seen = summary["files"]
    if not any(_held(seen.get(file)) for file in files):
        # Nothing to judge or test yet, which its marker says; a test may still say something of a file not there.
        said = [f"{', '.join(files)} not written", *_tests_state(summary, files, (), ())]
    else:
        said = [_state(file, seen.get(file)) for file in files]
        said += [_questions_state(summary, files, part), *_tests_state(summary, files, _unmade(summary, files, part), _tests_of(summary, files, part))]
    return f"{head}: {'; '.join(said + _examples_said(summary, part))}."


def _files_line(summary: Mapping[str, Any], marks: Mapping[str, str]) -> str:
    """The folder's files in one line: how many of those every Episode needs are written (and of those for children,
    when any is), and the parts with something to address."""

    seen = summary["files"]
    needed = [file for file in PARTS if file not in PARTS_FOR_CHILDREN]
    written = sum(_held(seen.get(file)) for file in needed)
    for_children = sum(_held(seen.get(file)) for file in PARTS_FOR_CHILDREN)
    addressing = [part for part, mark in marks.items() if mark.endswith(TO_ADDRESS)]
    children = f", and {for_children} of the {len(PARTS_FOR_CHILDREN)} for children" if for_children else ""
    parts = (
        f"{len(addressing)} {'part' if len(addressing) == 1 else 'parts'} with something to address: {', '.join(addressing)}"
        if addressing
        else "no part with something to address"
    )
    return f"THE FILES: {written} of the {len(needed)} every Episode needs written{children}; {parts}."


def checklist(summary: Mapping[str, Any], part: str) -> str:
    """The folder's files in one line, then its parts, one line each with its marker first, the part open marked."""

    marks = {name: marker(summary, name) for name in FOLDER_PARTS}
    lines = [_files_line(summary, marks), *(part_line(summary, name, name == part, marks[name]) for name in FOLDER_PARTS)]
    named = summary.get(NOT_A_PART)
    if named is not None:
        lines.append(f'Your last answer\'s "{OPEN}" named {json.dumps(named, ensure_ascii=False)}, which is no part, so the part your step worked on, or else the part open before, is open; the parts are {", ".join(FOLDER_PARTS)}.')
    return (
        "THE PARTS OF THE FOLDER, one line each: its marker and its state as code worked it out. One part is open, in "
        "full, above, with what the tests and graders say against it; every other file written stands whole before it. "
        f'"{OPEN}" in an answer names the part to show next.\n' + "\n".join(lines)
    )


# -- the marker at the front of each line ---------------------------------------------------------------------------

# What the marker of a part says, worked out by code from what its line knows, never more: a file of it not written;
# how many things code holds against it now, as the part open lists them; nothing shown against it but what some tests
# or graders said not shown; nothing against it but some test or grader of it not made on the folder as it stands;
# every one made and nothing against it. The children's part, none of whose files is written, is only for an Episode
# that commissions children; the folder as a whole is not checked before anything is written.
TO_WRITE, TO_ADDRESS, NOT_ALL_SHOWN, NOT_ALL_TESTED, DONE = "TO WRITE", "TO ADDRESS", "NOT ALL SHOWN", "NOT ALL TESTED", "DONE"
ONLY_WITH_CHILDREN, NOT_CHECKED = "NOT WRITTEN, ONLY WITH CHILDREN", "NOT CHECKED YET"


def _tests_hidden(summary: Mapping[str, Any]) -> bool:
    return any(made is not None and NOT_SHOWN in made for made in (summary["tests"], summary["real_run"]))


def _tests_of(summary: Mapping[str, Any], files: Sequence[str], part: str) -> list[str]:
    """The prebuilt tests of ``files``, those that read one of them (``folder_tests.TESTS``); of the folder as a
    whole, every test. A test that waits for the runs of children is one only while the folder holds a message to or
    from children."""

    commissions = COMMISSIONS in conditions(summary)
    return [
        name
        for name, test in TESTS.items()
        if (part == WHOLE or "*" in test["reads"] or any(file in test["reads"] for file in files))
        and (commissions or CHILD_RUNS not in test["needs"])
    ]


def _made_now(summary: Mapping[str, Any]) -> set[str]:
    """The tests made of the folder as it stands: those made or kept after the latest change, and those of the latest
    real run when it did not fail and nothing was changed since."""

    made: set[str] = set()
    tests, real = summary["tests"], summary["real_run"]
    if tests is not None:
        made |= {name for name, test in TESTS.items() if test["level"] != "real" and name not in tests["not_made"]}
    if real is not None and "failed" not in real and not real["changes_since"]:
        made |= {name for name, test in TESTS.items() if test["level"] == "real" and name not in (real.get("not_made") or {})}
    return made


def _unmade(summary: Mapping[str, Any], files: Sequence[str], part: str) -> list[str]:
    made = _made_now(summary)
    return [name for name in _tests_of(summary, files, part) if name not in made]


def against_count(summary: Mapping[str, Any], part: str) -> int:
    """How many things the part open lists against ``part``: each sentence a test said of its files, each grader's
    question answered against it, each of its files that does not load; for the folder as a whole also each check
    not passed and a real run that failed."""

    files = _files_of(summary, part)
    count = sum(1 for file in files if (summary["files"].get(file) or {}).get("loads") is False and _held(summary["files"].get(file)))
    if files or part != WHOLE:
        count += len(_test_sentences(summary, files)) + len(_questions_against(summary, files, part))
    if part == WHOLE:
        real = summary["real_run"]
        count += sum(not ok for ok in _passed(summary["checks"]).values()) + (real is not None and "failed" in real)
    return count


def _untested(summary: Mapping[str, Any], files: Sequence[str], part: str) -> bool:
    """Whether some test or grader of the part is not made on the folder as it stands; for the folder as a whole, or
    some check waits for made-up inputs."""

    not_judged = not summary["sheets"] or bool(_not_judged(summary, files, part))
    return bool(_unmade(summary, files, part)) or not_judged or (part == WHOLE and bool(_checks_waiting(summary)))


def marker(summary: Mapping[str, Any], part: str) -> str:
    """The marker at the front of ``part``'s line (see TO_WRITE above)."""

    files = _files_of(summary, part)
    written = [file for file in files if _held(summary["files"].get(file))]
    if part == "children" and not written:
        return ONLY_WITH_CHILDREN
    if part != WHOLE and len(written) < len(files):
        return TO_WRITE
    if part == WHOLE and not summary["checks"]:
        return NOT_CHECKED
    against = against_count(summary, part)
    if against:
        return f"{against} {TO_ADDRESS}"
    if _tests_hidden(summary) or SHEETS_NOT_SHOWN in summary or (part == WHOLE and NOT_SHOWN in summary["checks"]):
        return NOT_ALL_SHOWN
    return NOT_ALL_TESTED if _untested(summary, files, part) else DONE


# -- the part open, in full -----------------------------------------------------------------------------------------


def numbered(text: str) -> str:
    """A file's text with each line's number before it, as a read shows it."""

    return "\n".join(f"{number}|{line}" for number, line in enumerate(text.splitlines(), start=1)) or "(the file is empty)"


def _file_whole(name: str, file: str, seen: Mapping[str, Any] | None) -> str:
    if seen is None or not _held(seen):
        return f"----- {name}/{file}: not written -----"
    loads = {True: "loads", False: "does not load", None: "not one of the parts; loaded when a part imports it"}[seen.get("loads")]
    if NOT_SHOWN in seen:
        return f"----- {name}/{file} ({loads}) -----\n({seen[NOT_SHOWN]})"
    text = seen["text"]
    # A copy of the library as the copy step put it is the library's file, which THE LIBRARY TOOLS describes: one
    # line, and a read shows it; once changed it is the folder's own and stands whole.
    source = unchanged_copy(file, text)
    if source is not None:
        return f"----- {name}/{file}: the library's {source} as copied, unchanged, {len(text.splitlines())} lines; a read shows it -----"
    return f"----- {name}/{file} ({loads}), {len(text.splitlines())} lines -----\n{numbered(text)}"


def _test_sentences(summary: Mapping[str, Any], files: Sequence[str]) -> list[tuple[str, str, list[str], Any, list[Any]]]:
    """Every sentence the tests shown said of ``files``: each (when, file, the tests that said it, the sentence, the
    lines of what they saw there)."""

    return [
        (when, file, names, sentence, seen)
        for when, made in _made(summary)
        for file in files
        for names, sentence, seen in _sentences(made, file)
    ]


def _tests_said(summary: Mapping[str, Any], files: Sequence[str]) -> str:
    """Every sentence the tests said of ``files``, whole, as the tests said it, with the tests that said it and, under
    it, the lines of what they saw there."""

    lines = []
    for when, file, names, sentence, seen in _test_sentences(summary, files):
        said = sentence if isinstance(sentence, str) else json.dumps(sentence, ensure_ascii=False)
        lines.append(f"  {file}, {', '.join(names) or 'a test not named'} ({when}): {said}")
        lines += [f"    {line}" for line in seen]
    if summary["tests"] is not None and NOT_SHOWN in summary["tests"]:
        lines.append(f"  after the latest change: ({summary['tests'][NOT_SHOWN]})")
    real = summary["real_run"]
    if real is not None and NOT_SHOWN in real:
        lines.append(f"  of the real run at go {real['go']}: ({real[NOT_SHOWN]})")
    if not lines:
        return "WHAT THE TESTS SAY OF IT\n  " + ("No test has been made yet." if summary["tests"] is None and real is None else "Nothing against it.")
    return "WHAT THE TESTS SAY OF IT, each sentence as the test says it\n" + "\n".join(lines)


def library_hints(said: str, files: Sequence[str]) -> str:
    """What the library holds that may bear on what tests said of ``files``: the lessons that bear on those files
    and rank highest for the words of the tests' own sentences (``library_search.ranked``; those within
    LESSONS_WHOLE of the best), a line each by path. A hint, found by code alone with no model asked, for the lookup
    the designer may make next: it is offered, and nothing follows from leaving it. Nothing when the tests said
    nothing or no lesson holds a word of what they said."""

    if not said.strip():
        return ""
    bearing = [lesson for lesson in lesson_lookup.lessons() if set(lesson["files"]) & set(files)]
    ranked = library_search.ranked(said, bearing, tuple(files))
    if not ranked:
        return ""
    leading = [lesson for lesson in ranked if lesson["rank"] >= LESSONS_WHOLE * ranked[0]["rank"]]
    lines = [f"  - {lesson['path']}: on {lesson['about']} of {lesson['of']}. {lesson['topic']}." for lesson in leading]
    return (
        "WHAT THE LIBRARY HOLDS THAT MAY BEAR ON WHAT THE TESTS SAY, a hint found by the words of their sentences: "
        "a lookup that states what has to be put right reads these and the others like them for fit, and brings whole "
        "the ones that do.\n" + "\n".join(lines)
    )


def _hints_from_tests(summary: Mapping[str, Any], files: Sequence[str]) -> str:
    said = " ".join(sentence if isinstance(sentence, str) else json.dumps(sentence, ensure_ascii=False) for _, _, _, sentence, _ in _test_sentences(summary, files))
    return library_hints(said, files)


def _quoted(each: Mapping[str, Any]) -> str:
    if each["quote"] is None:
        return ""
    found = {None: "", True: f" (code found it {each['found_as']})", False: " (code did not find it)"}[each["quote_found"]]
    return f"    {each['file'] or '(no file named)'}{found}:\n" + textwrap.indent(each["quote"], "      | ")


def against_lines(each: Mapping[str, Any]) -> str:
    """A question answered against the folder: the question, its answer, the lines quoted and why."""

    kind = "principle" if each["kind"] == PRINCIPLE else "violation"
    lines = [f"  AGAINST ({kind}, answered {each['answer']} by {each['by']}): {each['question']}"]
    if each["quote"] is not None:
        lines.append(_quoted(each))
    lines.append(f"    why: {each['why']}")
    if each.get("not_found"):
        lines.append(f"    not counted: {each['not_found']}")
    return "\n".join(lines)


def _graded(summary: Mapping[str, Any], files: Sequence[str], part: str) -> str:
    """The graders' questions about ``files``, element by element: those answered against the folder with their lines
    and why, those answered its way as a count; and the elements whose grader could not judge."""

    if not summary["sheets"]:
        return "WHAT THE GRADERS FOUND OF IT\n  No grader has judged the folder yet."
    if SHEETS_NOT_SHOWN in summary:
        return f"WHAT THE GRADERS FOUND OF IT\n  ({summary[SHEETS_NOT_SHOWN]})"
    lines = []
    answered = _answered(summary, files, part)
    for element in ELEMENTS:
        mine = [each for named, each in answered if named == element]
        if mine:
            lines.append(f"  {element}: {sum(each['counts'] for each in mine)} of {len(mine)} of its questions on it answered its way")
            lines += [against_lines(each) for each in mine if not each["counts"]]
    lines += [
        f"  {element}: not judged; its column is left out of the scoring sheet, which is not a zero. {summary['sheets'][element]['failed']}"
        for element in _not_judged(summary, files, part)
    ]
    return "WHAT THE GRADERS FOUND OF IT, as the folder was last judged: the questions answered against it with the lines quoted and why\n" + (
        "\n".join(lines) or "  No question is about it."
    )


def _example_read(path: str, parts: list[Mapping[str, Any]], head: str = "THE EXAMPLE'S {path}, as {how}") -> str:
    """An example's file as it was read or a lookup brought it, each part of it once, with its lines' numbers."""

    blocks = []
    for read in parts:
        of = f" of {read['of']}" if read.get("of") else ""
        blocks.append(f"lines {read['first']} to {read['last']}{of}:\n" + (f"({read[NOT_SHOWN]})" if NOT_SHOWN in read else read["text"]))
    return head.format(path=path, how="you read it" if _was_read(parts) else "a lookup brought it") + "\n" + "\n".join(blocks)


# The heading of the example files kept, by whether some were read and whether some a lookup brought alone.
KEPT_HEADS = {
    (True, False): "EXAMPLE FILES YOU HAVE READ{beside}, each as you last read it, the latest read last",
    (False, True): "EXAMPLE FILES A LOOKUP BROUGHT{beside}, each whole, the latest brought last",
    (True, True): "EXAMPLE FILES A LOOKUP BROUGHT OR YOU HAVE READ{beside}, each as last brought or read, the latest last",
}


def examples_kept(summary: Mapping[str, Any], part: str) -> str:
    """Every example's file read or brought by a lookup that the part open does not show, each as its latest reads
    or lookups left it, whole, with its lines' numbers, the one brought latest last: on every go, whichever part is
    open. When an example's file stood on screen only while the part it is like was open, a read of another took it
    off, and the model read the two again and again; with every one kept on screen, a recorded go that had read them
    again wrote a file instead."""

    read = summary.get(EXAMPLES_READ, {})
    others = sorted((path for path in read if example_part(path) != part), key=lambda path: max(each["go"] for each in read[path]))
    if not others:
        return ""
    other = ("OTHER ", " (the one like the part open is shown with it, below)") if _examples_of(summary, part) else ("", "")
    how = [_was_read(read[path]) for path in others]
    head = KEPT_HEADS[(any(how), not all(how))].format(beside=other[1])
    return f"THE {other[0]}{head}\n" + "\n\n".join(_example_read(path, read[path], "----- the example's {path} -----") for path in others)


def folder_files_kept(summary: Mapping[str, Any], part: str) -> str:
    """Every file of the folder written that the part open does not show, each once, whole as it stands in the
    version worked from, with its lines' numbers, part by part in the checklist's order: on every go, whichever part
    is open. When only the part open showed its file, a read of another file opened that one's part and took the
    first off the screen, and the model read the two in turn: three live runs read two files of their own folder
    again and again, one 35 times, until the stop rule ended them with two to four of eight files written. Asked again
    at a recorded go of one, five asks of five read the file not shown; with the folder's other written file shown
    too, four of five wrote or fixed a file."""

    name = summary["given"]["name"]
    seen = summary["files"]
    others = [file for each in FOLDER_PARTS if each != part for file in _files_of(summary, each) if _held(seen.get(file))]
    if not others:
        return ""
    return "THE OTHER FILES OF THE FOLDER (those of the part open are shown with it, below), each whole as it stands in the version you work from\n" + "\n\n".join(
        _file_whole(name, file, seen[file]) for file in others
    )


def _checks_said(checks: Mapping[str, Any], seen_shown: int) -> str:
    """The checks made last: whether each passed and why, and what one that did not pass saw when that is short."""

    if not checks:
        return "THE CHECKS\nNo check has been made yet."
    if NOT_SHOWN in checks:
        passed = ", ".join(f"{name} {'passed' if ok else 'NOT PASSED'}" for name, ok in checks["passed"].items())
        return f"THE CHECKS\n{passed}\n({checks[NOT_SHOWN]})"
    lines = []
    for name, found in checks.items():
        lines.append(f"{name}: {'passed' if found['passed'] else 'NOT PASSED'}. {found['reason']}")
        if not found["passed"]:
            seen = json.dumps(found["seen"], indent=2, ensure_ascii=False, default=str)
            lines.append(
                f"  what it saw: {seen}"
                if len(seen) <= seen_shown
                else f"  what it saw is {len(seen)} characters long and is kept in the record; its reason says what matters."
            )
    return "THE CHECKS, as they were last made\n" + "\n".join(lines)


def _measured_said(measured: Mapping[str, Any] | None) -> str:
    if measured is None:
        return 'WHAT WAS MEASURED\nNothing yet: passes_on_what_matters measures once a check go gives "commands".'
    share = measured["seen"].get("share")
    return f"WHAT WAS MEASURED\npasses_on_what_matters: {'nothing measured' if share is None else f'{share:.2f}'}. {measured['reason']}"


def _tests_of_folder(summary: Mapping[str, Any]) -> str:
    """The tests as a whole: the share of each level, the latest real run, and the tests not made yet with what each
    needs or why it could not be made."""

    levels = ", ".join(f"{level} {'none' if share is None else f'{share:.2f}'}" for level, share in summary["levels"].items())
    lines = [f"THE TESTS\nShares: {levels}.", f"{_real_state(summary).capitalize()}."]
    real = summary["real_run"]
    if real is not None and "failed" in real:
        lines.append(f"  {real['failed']}")
    for made in (summary["tests"], real):
        for name, said in ((made or {}).get("not_made") or {}).items():
            why = ((made.get("results") or {}).get(name) or {}).get("why")
            lines.append(f"  {name}: could not be made: {why}" if why else f"  {name}: not made yet; needs {', '.join(map(str, said))}")
    return "\n".join(lines)


def _sheets_said(summary: Mapping[str, Any]) -> str:
    """Each element's count and the scoring sheet that combines the columns."""

    scored = summary["scoring"]
    lines = []
    for element, sheet in summary["sheets"].items():
        if sheet.get("failed") is not None:
            lines.append(f"{element}: not judged; its column is left out of the scoring sheet, which is not a zero.")
        else:
            principles, violations = sheet["principles"], sheet["violations"]
            lines.append(
                f"{element}: share {sheet['share']:.2f}, {principles['followed']} of {principles['of']} principles followed, "
                f"{violations['found']} of {violations['of']} violations found"
            )
    columns = ", ".join(f"{name} {share:.2f}" for name, share in scored["columns"].items())
    lines.append(
        f"The scoring sheet: credit {scored['credit']:.4g} of the most {scored['most']:.4g} the columns there could give. "
        f"Columns: {columns}. Left out: {', '.join(scored['left_out']) or 'none'}."
    )
    return "THE GRADERS' SHEETS\n" + "\n".join(lines)


def _made_up_said(made_up: Any) -> str:
    if made_up is None:
        return "THE MADE-UP INPUTS\nNo check go has been made yet."
    return "THE MADE-UP INPUTS of your latest check, which code uses again after every change\n" + json.dumps(
        made_up, indent=2, ensure_ascii=False, default=str
    )


# What a check that did not pass saw is shown when it is no longer than this; the record keeps all of it.
SEEN_SHOWN = 4000


def _entries_of_the_library(facts: Mapping[str, Any]) -> list[dict[str, Any]]:
    """What the library says is worth showing a designer for ``facts``: the answer of every file of its shared
    functions that offers ``relevant_to_design``, read from the library when asked, so the entries, their words and
    their conditions are the library's own and none is kept here."""

    entries: list[dict[str, Any]] = []
    # Only a file that offers it is imported: the library is large, and most of it has nothing to say here.
    for path in library_search.offering("relevant_to_design"):
        module = importlib.import_module(f"{LIBRARY_PLACE.name}.{path.removesuffix('.py').replace('/', '.')}")
        entries += module.relevant_to_design(facts)
    return entries


def _as_a_copy(text: str) -> str:
    """Lines of code the library shows, with each import of the library written as one of a folder's own support,
    as a copy step writes it in the folder's files."""

    return re.sub(rf"\bfrom {re.escape(LIBRARY_PLACE.name)}(?:\.\w+)*\.(\w+) import ", rf"from .{SUPPORT}.\1 import ", text)


def _library_said(summary: Mapping[str, Any], part: str) -> str:
    """What the library says of what it holds ready for the stop rule (``_entries_of_the_library``), with the stop
    rule's part, while each entry's own condition holds of the folder's yield_estimator.py; nothing while that file's
    text is not shown, since the condition reads it."""

    seen = summary["files"].get(STOP_RULE_FILE)
    if part != STOP_RULE or (seen is not None and NOT_SHOWN in seen):
        return ""
    entries = _entries_of_the_library({"stop_rule_file": seen.get("text") if seen is not None else None})
    return "\n\n".join(
        f"FROM THE LIBRARY: {entry['name']}, shown because {entry['shown_because']}\nFor {entry['for']}.\n"
        f"Which: {entry['fits_when']}\nThe whole file, once a copy step has brought what it imports into the folder's "
        f"support:\n{textwrap.indent(_as_a_copy(entry['how']), '    ')}\n"
        f"An example of each rule's numbers: {json.dumps(entry['example'], ensure_ascii=False)}"
        for entry in entries
    )


def _says_of_itself(file: Path) -> str:
    """The first paragraph of what a library file says at its top, on one line; nothing when it says nothing."""

    try:
        said = ast.get_docstring(ast.parse(file.read_text(encoding="utf-8"))) or ""
    except (OSError, SyntaxError):
        return ""
    return " ".join(said.split("\n\n")[0].split())


# The types the library keeps files by whose files serve a part though a copy step puts them in support. A type is how
# the library is laid out, and names no file of it: a file added to a type is listed with that part.
TYPES_OF_PART = {STOP_RULE: ("yield_estimators",)}


def library_for(part: str) -> str:
    """What the library holds for a part, read from the library as it stands when the part is shown: each file of a
    registered example Episode that is like the part, with what the example's card says it is, and each file the
    library keeps by type that a copy step makes a file of the part, with what the file says of itself. One line a
    file, by its path in the library as a copy step takes it; nothing when the library holds none for the part.
    Nothing here names an entry: an entry added to the library, changed or taken out of it changes these lines and
    nothing else."""

    lines = []
    for card in example_lookup.registered():
        folder = example_lookup.folder_of(card, example_lookup.EXAMPLES)
        for file in example_lookup.own_files(folder, example_lookup.EXAMPLES):
            if example_part(file) == part:
                lines.append(f"- {EPISODES}/{file}, of the example {card['name']} ({card['title']}): {card['description']}")
    for file in sorted(LIBRARY_PLACE.glob("*/*.py")):
        source = file.relative_to(LIBRARY_PLACE).as_posix()
        kind = file.parent.name
        if file.name == "__init__.py" or kind == EPISODES or kind.startswith(("_", ".")):
            continue
        target = target_of(source)
        if (support_copy(target) is None and part_of(target) == part) or kind in TYPES_OF_PART.get(part, ()):
            lines.append(f"- {source}, which a copy step makes {target}: {_says_of_itself(file)}".rstrip(": "))
    if not lines:
        return ""
    return (
        "IN THE LIBRARY FOR THIS PART, as the library holds it now. A copy step brings one into the folder "
        '({"choice": "copy", "file": the path as it stands here}), and a read with "where": "examples" shows an '
        f"example's file whole (its path without {EPISODES}/).\n" + "\n".join(lines)
    )


# The cases a lesson of the library may say it holds in ("when"), each worked out from what this Episode was given.
def _cases(summary: Mapping[str, Any]) -> set[str]:
    return {"parent_counts_measures"} if "measures" in summary["given"] else set()


def lesson_said(lesson: Mapping[str, Any], why: str) -> str:
    """A lesson whole, as the library's own file says it, with the thing it is a lesson of and why it is shown; the
    lines it shows are written as a copy in the folder would have them."""

    shows = f"\n{textwrap.indent(_as_a_copy(lesson['shows']).rstrip(), '    ')}" if lesson.get("shows") else ""
    covers = f" (with {', '.join(lesson['with'])})" if lesson.get("with") else ""
    # The files that are part of the lesson, as the lesson maps them: each with what to look at there. A pattern
    # stands for every file of a piece built many times, said with how many it finds.
    named = [
        f"  - {entry['named']}" + (f" ({entry['files']} files)" if entry["files"] != 1 else "") + (f": {entry['look_at']}" if entry["look_at"] else "")
        for entry in lesson.get("seen_named") or ()
    ]
    told = {file for entry in lesson.get("seen_named") or () for file in [entry["named"]]}
    same = [entry["file"] for entry in lesson.get("seen_in") or () if entry["look_at"] == "the same code" and entry["file"] not in told]
    # Where the lesson leads next, as the lesson itself says: each lesson with why one goes there from here.
    onward = [f"  - {path}: {reason}" for path, reason in lesson.get("leads_to") or ()]
    leads = "\nFrom here a lookup of these lessons leads on:\n" + "\n".join(onward) if onward else ""
    also = ("\nThe files that are part of this lesson:\n" + "\n".join(named) if named else "") + (f"\nThe same code also stands in: {', '.join(same)}." if same else "")
    return f"LESSON {lesson['path']}, on {lesson['about']}{covers} of {lesson['of']}, {why}. {lesson['topic']}.\n{lesson['says']}{shows}{also}{leads}"


def _asked_for(summary: Mapping[str, Any]) -> str:
    """What the Episode being designed is to settle and bring back, in the words of the request."""

    given = summary["given"]
    return " ".join(json.dumps(given[piece], ensure_ascii=False, default=str) for piece in ("settle", "needs") if piece in given)


# The lessons shown whole with a part are those whose rank is at least this share of the best rank for what the
# Episode being designed is to settle. A tuned setting: lower shows more lessons whole each time the part is opened.
LESSONS_WHOLE = 0.6


def lessons_for(part: str, summary: Mapping[str, Any]) -> str:
    """What the library teaches for a part, read from the library's lessons when the part is shown
    (``lesson_lookup``): the lessons that bear on a file of the part and hold in the cases that apply. Those
    most pertinent to the task at hand stand whole: the lessons that rank highest for what the Episode being designed
    is to settle (``library_search.ranked``; those within LESSONS_WHOLE of the best), and a lesson of a function
    whose file the folder holds a copy of. Those that rank next are a line each, by path with what they are about,
    and the rest are counted: a lookup brings the ones that fit a need.
    The teaching is the library's own: none of it is written here, so a lesson added, changed or taken out changes
    what is shown and nothing else."""

    cases = _cases(summary)
    bearing = [
        lesson
        for lesson in lesson_lookup.lessons()
        if any(part_of(file) == part for file in lesson["files"]) and lesson.get("when", None) in (None, *cases)
    ]
    if not bearing:
        return ""
    held = {Path(file).name for file in summary["files"] if support_copy(file) is not None}
    ranked = library_search.ranked(_asked_for(summary), bearing)
    best = ranked[0]["rank"] if ranked else 0.0
    whole = {lesson["path"]: f"shown because {lesson['why']}" for lesson in ranked if lesson["rank"] >= LESSONS_WHOLE * best}
    near = {lesson["path"] for lesson in ranked if lesson["rank"] >= library_search.READ_SHARE * best}
    for lesson in bearing:
        if lesson["kind"] == "function" and Path(lesson["of"]).name in held:
            whole.setdefault(lesson["path"], f"shown because the folder holds a copy of {lesson['of']}")
    said = [lesson_said(lesson, whole[lesson["path"]]) for lesson in bearing if lesson["path"] in whole]
    lines = [f"- {lesson['path']}: on {lesson['about']} of {lesson['of']}. {lesson['topic']}." for lesson in bearing if lesson["path"] in near and lesson["path"] not in whole]
    rest = len(bearing) - len(said) - len(lines)
    blocks = ["WHAT THE LIBRARY TEACHES FOR THIS PART, each lesson as the library's own file says it."]
    blocks += said
    if lines:
        blocks.append(
            "Lessons for this part that rank next, a line each; a lookup whose words are those of a lesson brings it whole:\n" + "\n".join(lines)
        )
    if rest:
        blocks.append(f"The library holds {rest} more lesson{'s' * (rest != 1)} that bear{'s' * (rest == 1)} on this part; a lookup brings the ones that fit a need you state.")
    return "\n\n".join(blocks)


def part_shown(summary: Mapping[str, Any], part: str) -> str:
    """The part open, in full: its files whole with their lines' numbers, what the tests say of them, the graders'
    questions answered against it, and the example's file like it as read or brought by a lookup; for the folder as a
    whole, also its checks, what was measured, its tests, the sheets and the made-up inputs."""

    name = summary["given"]["name"]
    files = _files_of(summary, part)
    head = f"THE PART OPEN: {part} ({PART_WORDS[part]})"
    blocks = [head, *(_file_whole(name, file, summary["files"].get(file)) for file in files)]
    if part == WHOLE:
        blocks += [
            _checks_said(summary["checks"], SEEN_SHOWN),
            _measured_said(summary["measured"]),
            _tests_of_folder(summary),
            _sheets_said(summary) if summary["sheets"] else "THE GRADERS' SHEETS\nNo grader has judged the folder yet.",
            _made_up_said(summary["made_up"]),
        ]
    if files or part != WHOLE:
        blocks += [_tests_said(summary, files), _hints_from_tests(summary, files), _graded(summary, files, part)]
    blocks += [_example_read(path, summary[EXAMPLES_READ][path]) for path in _examples_of(summary, part)]
    blocks.append(library_for(part))
    blocks.append(lessons_for(part, summary))
    blocks.append(_library_said(summary, part))
    return "\n\n".join(block for block in blocks if block)


# -- the view -----------------------------------------------------------------------------------------------------

# The parts of the summary shown otherwise than in its JSON, or not at all.
SHOWN_OTHERWISE = (
    "given",
    "files",
    "checks",
    "measured",
    "sheets",
    "scoring",
    "tests",
    "real_run",
    "levels",
    "made_up",
    "tried",
    "kinds",
    SHEETS_NOT_SHOWN,
    THIS_GO,
    LEFT_OUT_GOES,
    REFUSED_GOES,
    BROUGHT_BY,
    OPEN_PART,
    EXAMPLES_READ,
    READ_IN_PARTS,
    NOT_A_PART,
)


def outside_parts(tried: list[dict[str, Any]], read_in_parts: Sequence[int]) -> list[dict[str, Any]]:
    """What was tried, without what the reads shown otherwise returned: a file of the folder's lines stand with its
    part, an example's file with the part open or among the example files kept; each entry still says how often it
    was tried and what came of it."""

    shown_in_parts = set(read_in_parts)
    return [
        {**entry, "returned": None, **({"parts": []} if "parts" in entry else {})} if entry["kind"] == "read" and entry["go"] in shown_in_parts else entry
        for entry in tried
    ]


def view(summary: Mapping[str, Any], part: str, role: str, asked: Sequence[str], closing: Sequence[str]) -> str:
    """What the model is shown at a go with ``part`` open, the long material first and what the next choice turns on
    last: ``role`` (the folder it writes), every other example's file read or brought, every other file of the folder
    written, the part in full, ``closing`` (the versions, the real go, what the reads of the working folder, the
    searches, lookups and replays returned, and what was tried), what else the summary says (an answer refused and
    why), ``asked`` (what the parent asked and needs back, what the Episode is to be built around, as the task words
    them), and the checklist last. Laid out so, in three live runs on real design requests, the folder was whole at
    go 13 against 17 with the checklist and what was asked first, its credit at go 25 was about 66,000 against 7,200,
    and it made half as many reads and searches."""

    rest = {piece: value for piece, value in summary.items() if piece not in SHOWN_OTHERWISE}
    sections = (
        role,
        examples_kept(summary, part),
        folder_files_kept(summary, part),
        part_shown(summary, part),
        *closing,
        json.dumps(rest, indent=2, ensure_ascii=False, default=str),
        *asked,
        checklist(summary, part),
    )
    return "\n\n".join(section.rstrip() for section in sections if section)
