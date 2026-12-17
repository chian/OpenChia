"""Which part of the folder being designed is open in front of the designing Episode's model, and what it has read
of the example Episodes or a lookup brought of them, as its next choice needs them.

A go's request once held every file of the folder whole, every grader's question
and every section of the words, at go 30 about 170,000 characters, most of it
about parts the go was not working on. So the folder is shown as a checklist of
its parts, one line each, with one part open in full. Which part is open is kept
from go to go: the part an answer names under "open"; without one, the part its
step wrote, patched or read; after a check or a try, the folder as a whole; and
after a step that touches no part (a search, a lookup, a read of the working
folder, an answer that could not be used), the part that was open. Nothing is
refused and no order is imposed: any part can be named at any go, and an answer
whose "open" is no part still has its step carried out, with the part open as
though it had named none.

What a read of an example Episode's file brought back is kept by that file, each
part of lines read once, and so are the files a lookup brought whole (those of
the example it ranked first), a file brought and then read held once; each is
shown on every go, whichever part is open: the one
like the part open with that part, the others in a section of their own. When
an example's file was shown only while the part it is like was open, a read of
another example's file opened that one's part and took the first off the
screen, and the model read the two again and again: in one recorded run each
six times in 19 goes, with nothing written. The goes whose read is shown so (a
file of the folder, which stands whole on every go, and every read of an
example's file) are kept too, so what they returned is not shown a second time
among what the other reads returned.
"""

from __future__ import annotations

from pathlib import PurePosixPath

from gpal.episodic_workflow.episode_support.example_lookup import TEXTS
from gpal.episodic_workflow.episode_support.library_copies import support_copy
from episode_runtime.episode_folder import PARTS_FOR_CHILDREN, SETTINGS_FILE

# The parts of a folder, in the order the checklist names them, each with the files it holds. The folder as a whole
# holds its checks, its real run, its criteria, and every file no other part holds (a grader of its own, say).
WHOLE = "folder"
FOLDER_PARTS: dict[str, tuple[str, ...]] = {
    "goal": ("goal.py",),
    "task": ("task.py",),
    "credit": ("credit.py",),
    "stop_rule": ("yield_estimator.py", SETTINGS_FILE),
    "tools": ("episode.py",),
    "from_parent": ("messages/read_from_parent.py",),
    "summary": ("messages/internal_summary.py",),
    "report": ("messages/final_to_parent.py",),
    "children": PARTS_FOR_CHILDREN,
    WHOLE: (),
}
# What each part is, in a few words, as its checklist line names it.
PART_WORDS = {
    "goal": "what is being settled",
    "task": "one go at the work",
    "credit": "how much is established",
    "stop_rule": "the yield estimator and the stop rule",
    "tools": "the library tools it binds: episode.py, and its own copies of them in support/",
    "from_parent": "the message from its parent",
    "summary": "what it keeps from go to go",
    "report": "the one report to its parent",
    "children": "the messages to and from its children, only for an Episode that commissions children",
    WHOLE: "the folder as a whole: its checks, its real run, its criteria, and files no other part holds",
}
# The part open at the first go: the goal, since the words say to answer what it is to settle before it is written.
FIRST_OPEN = "goal"
# The piece of an answer, kept in its go's outcome, that names the part to show next.
OPEN = "open"
# Where the summary keeps the part open, what was read of the examples, the goes whose read is shown otherwise than
# among what the reads returned, and what the latest answer gave under "open" when that is no part (None otherwise).
OPEN_PART, EXAMPLES_READ, READ_IN_PARTS, NOT_A_PART = "open_part", "examples_read", "read_in_parts", "not_a_part"


def part_of(file: str) -> str:
    """The part a file of the folder belongs to: the part that holds it, the tools for a copy in the folder's own
    support, or the folder as a whole."""

    if support_copy(file) is not None:
        return "tools"
    return next((part for part, files in FOLDER_PARTS.items() if file in files), WHOLE)


def example_part(path: str) -> str | None:
    """The part an example Episode's file is like: the part holding the file its path inside the examples place ends
    with ("<name>/messages/read_from_child.py" is like the children's), or None."""

    for part, files in FOLDER_PARTS.items():
        if any(path == file or path.endswith(f"/{file}") for file in files):
            return part
    return None


def _inside(file: str) -> str | None:
    """A path read in the folder, as the folder names its files; None for an absolute path, read as it is."""

    path = PurePosixPath(file)
    return None if path.is_absolute() else path.as_posix()


def worked_on(outcome: dict) -> str | None:
    """The part a go's step worked on: the part of the file written, patched or read in the folder, the part an
    example's file read is like, the folder as a whole for a check or a try; None for a step that touches no part."""

    did = outcome.get("did")
    if did in ("write", "patch"):
        return part_of(outcome["file"])
    if did == "read" and outcome["where"] == "folder":
        inside = _inside(outcome["file"])
        return None if inside is None else part_of(inside)
    if did == "read" and outcome["where"] == "examples" and outcome["read"]["found"]:
        return example_part(outcome["file"])
    if did in ("check", "try"):
        return WHOLE
    return None


def _a_part(named: object) -> bool:
    return isinstance(named, str) and named in FOLDER_PARTS


def opened(outcomes: list[dict]) -> str:
    """The part open at the next go: the part the latest answer named, or else the part its step worked on, or else
    the part open before it; the goal before any go. An answer whose "open" names no part is read as one that named
    none: its step was carried out, and the part it worked on opens."""

    part = FIRST_OPEN
    for outcome in outcomes:
        named = outcome.get(OPEN)
        part = named if _a_part(named) else (worked_on(outcome) or part)
    return part


def _lines(read: dict) -> tuple[int, int]:
    first = read["first_line"]
    return first, first + max(len(read["text"].splitlines()), 1) - 1


def _example_texts(outcome: dict) -> list[tuple[str, dict, bool]]:
    """The example files a go brought: a read among the examples that found its file, as the read gave it; a lookup,
    each of the files it brought whole of the example it ranked first; each with whether a read brought it."""

    if outcome.get("did") == "read" and outcome["where"] == "examples" and outcome["read"]["found"]:
        return [(outcome["file"], outcome["read"], True)]
    examples = outcome["found"]["examples"] if outcome.get("did") == "lookup" else []
    brought = examples[0].get(TEXTS, {}) if examples else {}
    return [(path, {"first_line": 1, "text": text, "lines_in_file": max(len(text.splitlines()), 1)}, False) for path, text in brought.items()]


def examples_read(outcomes: list[dict]) -> dict[str, list[dict]]:
    """Each example file read or brought by a lookup, by its path inside the examples place, with the parts of it
    brought, in the order of their lines: each {"go", "first", "last", "of", "text", "read"}, "go" the latest go that
    brought those lines, "read" whether a read brought any of them. Lines a part already holds bring that part
    again; lines no part holds whole are a part of their own, and the parts whose lines they hold give way to it, so
    no line is kept twice, and a file a lookup brought and a read then took is shown once."""

    read: dict[str, list[dict]] = {}
    for go, outcome in enumerate(outcomes, start=1):
        for path, got, by_read in _example_texts(outcome):
            first, last = _lines(got)
            parts = read.get(path, [])
            holding = next((part for part in parts if part["first"] <= first and last <= part["last"]), None)
            if holding is not None:
                parts = [part if part is not holding else {**part, "go": go, "read": part["read"] or by_read} for part in parts]
            else:
                held = [kept for kept in parts if first <= kept["first"] and kept["last"] <= last]
                part = {"go": go, "first": first, "last": last, "of": got.get("lines_in_file"), "text": got["text"]}
                part["read"] = by_read or any(kept["read"] for kept in held)
                parts = [kept for kept in parts if not (first <= kept["first"] and kept["last"] <= last)] + [part]
            read[path] = sorted(parts, key=lambda part: part["first"])
    return read


def read_in_parts(outcomes: list[dict]) -> list[int]:
    """The goes whose read is shown otherwise than among what the reads returned: a read of a file of the folder,
    which stands whole on every go, and every read of an example's file, shown on every go (``examples_read``)."""

    return [
        go
        for go, outcome in enumerate(outcomes, start=1)
        if outcome.get("did") == "read"
        and ((outcome["where"] == "folder" and _inside(outcome["file"]) is not None) or outcome["where"] == "examples")
    ]


def kept(outcomes: list[dict]) -> dict:
    """What the summary keeps of the parts: the part open at the next go, what was read of the examples, the goes
    whose read is shown otherwise than among what the reads returned, and what the latest answer gave under "open"
    when that names no part."""

    last = outcomes[-1] if outcomes else {}
    return {
        OPEN_PART: opened(outcomes),
        EXAMPLES_READ: examples_read(outcomes),
        READ_IN_PARTS: read_in_parts(outcomes),
        NOT_A_PART: last[OPEN] if OPEN in last and not _a_part(last[OPEN]) else None,
    }
