"""The lessons the library holds, and one lookup of those that bear on what is being designed.

What a designer is taught about a thing of the library is the library's own, kept in the library beside the thing it
teaches, in a fixed place of its folders, so that the two change together and nobody's instructions hold any of it:

- a function or class ``<name>`` that ``function_library/<type>/<module>.py`` defines has its lessons in
  ``function_library/<type>/lessons/<module>/<name>/``; a file that defines none (one that holds only values) has
  them in ``function_library/<type>/lessons/<module>/<module>/``;
- an example Episode has its lessons in ``function_library/episodes/lessons/<its folder inside the examples
  place>/``, beside the folders and not inside one, since an Episode folder holds only its parts.

Each lesson is one file there, ``<topic>.py``, one topic a file, so a thing may have several. The file holds one
value and runs nothing: ``LESSON = {...}``, read as written (``ast.literal_eval``). Its parts:

- ``"topic"``: what the lesson is about, in a line;
- ``"use_when"``: when it is worth reading, which the lookup matches a request against;
- ``"files"``: the files of an Episode folder it bears on (``"task.py"``, ``"messages/final_to_parent.py"``);
- ``"says"``: the teaching;
- ``"shows"`` and ``"runs"``, both or neither: lines that show it, and how they are run to try them (``"python"``
  or ``"shell"``); code in them imports the library as a library file does, and a reader that shows them to a
  designer writes each such import as one of the Episode's own support;
- ``"when"``, if the lesson holds only in one case: the name of that case, which a reader that knows it tests;
- ``"with"``, if it also covers other names of the same file: those names;
- ``"seen_in"``: the files of the library that are part of the lesson, mapped together. A lesson is seldom about
  one file: a lesson on what a parent is told names the file where the decision is made and what that decision
  needs, the child's files that gather it, and the file that makes it dense on the way up. Each entry is a path
  inside the library (``"episodes/<example>/task.py"``, ``"grading/<module>.py"``), or a pattern of such paths with
  ``*`` for a piece built many times (``"literature/literature_*_grader.py"``), alone or as a pair with what to
  look at there: ``("episodes/<example>/messages/final_to_parent.py", "only the counts and references go up")``.
  The sets of different lessons may overlap: one file can be part of many lessons. Files that hold the same code
  as the lesson's own file are part of it without being named;
- ``"leads_to"``: the lessons a designer who has read this one is led to next, each a pair of that lesson's own
  path inside the library and why one goes there from here (``("episodes/lessons/<example>/<topic>.py", "the
  whole path this piece is one step of")``): from a single point to the pathway it is a step of, from a pathway to
  the lessons of its steps, from a design to its variation and to the design that is right in the other
  circumstance. A lookup that brings a lesson shows where it leads, so the library is read as connected lessons
  and not as a list.

Every function and class of the library, and every registered example Episode, is to have at least one lesson
(``without_lessons`` lists those that have none).

Which lessons bear on a request is found by ``library_search``: by rank among the lessons that hold its words, then
read for fit.
"""

from __future__ import annotations

import ast
import hashlib
import os
from functools import lru_cache
from pathlib import Path
from typing import Any

from gpal.episodic_workflow.episode_support import example_lookup
from gpal.episodic_workflow.episode_support.library_copies import EPISODES, LIBRARY

# The folder, in each type of the library, that holds the lessons of that type's things.
LESSONS = "lessons"
# What every lesson says, each a non-empty text but "files", a tuple of files of an Episode folder.
REQUIRED = ("topic", "use_when", "files", "says")
OPTIONAL = ("shows", "runs", "when", "with", "seen_in", "leads_to")
RUNS = ("python", "shell")
def _defined(file: Path) -> list[str]:
    """The functions and classes a library file defines at its top under a public name, in the file's order."""

    tree = ast.parse(file.read_text(encoding="utf-8"))
    return [
        node.name
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and not node.name.startswith("_")
    ]


def subjects() -> list[dict[str, Any]]:
    """Every thing of the library that is to have lessons, as the library stands now: ``{"kind", "name", "of",
    "place"}``. A function or class by its name, with the library file that defines it and the folder its lessons
    are in; a file that defines none, itself; a registered example Episode by its name, with its folder."""

    found: list[dict[str, Any]] = []
    for directory in sorted(LIBRARY.iterdir()):
        if not directory.is_dir() or directory.name == EPISODES or directory.name.startswith(("_", ".")):
            continue
        for file in sorted(directory.glob("*.py")):
            if file.name == "__init__.py":
                continue
            for name in _defined(file) or [file.stem]:
                found.append({"kind": "function", "name": name, "of": file.relative_to(LIBRARY).as_posix(), "place": directory / LESSONS / file.stem / name})
    place = example_lookup.EXAMPLES
    for card in example_lookup.registered():
        inside = example_lookup.folder_of(card, place).relative_to(place)
        found.append({"kind": "episode", "name": card["name"], "of": f"{EPISODES}/{inside.as_posix()}", "place": place / LESSONS / inside})
    return found


def read(file: Path) -> dict[str, Any]:
    """The lesson a file holds, read as written and checked: the one value it assigns to ``LESSON``, with every
    required part. A file that is no lesson raises ValueError saying what is wrong with it."""

    tree = ast.parse(file.read_text(encoding="utf-8"))
    values = [node.value for node in tree.body if isinstance(node, ast.Assign) and [getattr(target, "id", None) for target in node.targets] == ["LESSON"]]
    if len(values) != 1:
        raise ValueError(f"{file}: a lesson file assigns one value to LESSON")
    lesson = ast.literal_eval(values[0])
    if not isinstance(lesson, dict):
        raise ValueError(f"{file}: LESSON is a dict")
    missing = [part for part in REQUIRED if not lesson.get(part) or (part != "files" and not str(lesson[part]).strip())]
    unknown = [part for part in lesson if part not in (*REQUIRED, *OPTIONAL)]
    if missing or unknown:
        raise ValueError(f"{file}: " + "; ".join(filter(None, [missing and f"it says no {', '.join(missing)}", unknown and f"it holds {', '.join(unknown)}, which no lesson has"])))
    for entry in lesson.get("leads_to", ()):
        if not (isinstance(entry, (tuple, list)) and len(entry) == 2 and all(isinstance(part, str) for part in entry)):
            raise ValueError(f'{file}: an entry of "leads_to" is a pair of a lesson\'s path inside the library and why one goes there')
    for entry in lesson.get("seen_in", ()):
        if not (isinstance(entry, str) or (isinstance(entry, (tuple, list)) and len(entry) == 2 and all(isinstance(part, str) for part in entry))):
            raise ValueError(f'{file}: an entry of "seen_in" is a path inside the library, or a pair of such a path and what to look at there')
    if ("shows" in lesson) != ("runs" in lesson) or lesson.get("runs", RUNS[0]) not in RUNS:
        raise ValueError(f'{file}: "shows" comes with "runs", one of {", ".join(RUNS)}')
    return lesson


def library_stamp() -> float:
    """When anything in the library last changed: the newest of its files and folders."""

    # Walked with scandir, which is several times quicker than making a path for every file: the library holds
    # thousands of files and this is asked several times a go.
    newest, folders = 0.0, [str(LIBRARY)]
    while folders:
        with os.scandir(folders.pop()) as entries:
            for entry in entries:
                if entry.name == "__pycache__":
                    continue
                newest = max(newest, entry.stat(follow_symlinks=False).st_mtime)
                if entry.is_dir(follow_symlinks=False):
                    folders.append(entry.path)
    return newest


@lru_cache(maxsize=2)
def _same_code(library: str, stamp: float) -> dict[str, tuple[str, ...]]:
    """For each library file whose code another file also holds: the other files. Two files hold the same code when
    their text is the same once import statements are left out (a copy made for another kind of work differs from
    its original only there). Measured from the files; nothing names them."""

    by_code: dict[str, list[str]] = {}
    for file in sorted(LIBRARY.glob("*/*.py")):
        if file.name == "__init__.py" or file.parent.name == EPISODES or file.parent.name.startswith(("_", ".")):
            continue
        # Import statements are left out line by line (a statement opened with a bracket runs to the line that
        # closes it), without parsing: the library is large and this is read at an Episode's first go.
        kept, inside = [], False
        for line in file.read_text(encoding="utf-8").split("\n"):
            if inside:
                inside = ")" not in line
            elif line.startswith(("from ", "import ")):
                inside = "(" in line and ")" not in line
            else:
                kept.append(line)
        by_code.setdefault(hashlib.sha256("\n".join(kept).encode("utf-8")).hexdigest(), []).append(file.relative_to(LIBRARY).as_posix())
    return {file: tuple(other for other in files if other != file) for files in by_code.values() if len(files) > 1 for file in files}


def same_code() -> dict[str, tuple[str, ...]]:
    """The library files that hold the same code as another, each with the others (``_same_code``). One lesson of
    such code is a lesson of every file that holds it, so it is written and shown once."""

    return dict(_same_code(str(LIBRARY), library_stamp()))


def mapped(lesson: dict[str, Any], own: str, copies: dict[str, tuple[str, ...]]) -> dict[str, Any]:
    """A lesson with the files that are part of it found in the library: ``"seen_in"`` becomes one ``{"file",
    "look_at"}`` for each file (a pattern stands for every file it finds; the files that hold the same code as the
    lesson's own file, or as a file it names, are part of it too), and ``"seen_named"`` keeps the entries as the
    lesson wrote them, each ``{"named", "look_at", "files"}`` with how many files it stands for."""

    entries = [(entry, "") if isinstance(entry, str) else (entry[0], entry[1]) for entry in lesson.get("seen_in", ())]
    found: dict[str, str] = {}
    named = []
    for pattern, look_at in entries:
        files = sorted(
            file.relative_to(LIBRARY).as_posix() for file in LIBRARY.glob(pattern) if file.suffix == ".py" and LESSONS not in file.parts and "__pycache__" not in file.parts
        )
        named.append({"named": pattern, "look_at": look_at, "files": len(files)})
        for file in files:
            found.setdefault(file, look_at)
    for file in [own, *found] if own else list(found):
        for other in copies.get(file, ()):
            found.setdefault(other, "the same code")
    found.pop(own, None)
    return {**lesson, "seen_in": tuple({"file": file, "look_at": look_at} for file, look_at in sorted(found.items())), "seen_named": tuple(named)}


@lru_cache(maxsize=2)
def _lessons(library: str, examples: str, stamp: float) -> tuple[dict[str, Any], ...]:
    held = []
    copies = _same_code(library, stamp)
    # The lessons are found where they are kept, ``<type>/lessons/<module>/<name>/``, and not by reading every file of
    # the library for the things it defines: the library is large, and the lessons are read at an Episode's first go.
    for directory in sorted(LIBRARY.iterdir()):
        if not directory.is_dir() or directory.name == EPISODES or directory.name.startswith(("_", ".")):
            continue
        for place in sorted((directory / LESSONS).glob("*/*")) if (directory / LESSONS).is_dir() else []:
            module = directory / f"{place.parent.name}.py"
            if place.is_dir() and module.is_file():
                of = module.relative_to(LIBRARY).as_posix()
                for file in sorted(place.glob("*.py")):
                    held.append({**mapped(read(file), of, copies), "about": place.name, "kind": "function", "of": of, "path": file.relative_to(LIBRARY).as_posix()})
    place = example_lookup.EXAMPLES
    for card in example_lookup.registered():
        inside = example_lookup.folder_of(card, place).relative_to(place)
        for file in sorted((place / LESSONS / inside).glob("*.py")):
            # A lesson's path is its place in the library: an example's lessons stand in the examples place.
            held.append({**mapped(read(file), "", copies), "about": card["name"], "kind": "episode", "of": f"{EPISODES}/{inside.as_posix()}", "path": f"{EPISODES}/{file.relative_to(place).as_posix()}"})
    return tuple(held)


def lessons() -> list[dict[str, Any]]:
    """Every lesson the library holds, as it stands now, each with the thing it is a lesson of: its parts, and
    ``"about"`` (the thing's name), ``"kind"``, ``"of"`` (the library file or example folder that holds the thing)
    and ``"path"`` (the lesson's own file, inside the library); ``"seen_in"`` is every library file that is part of
    the lesson, each with what to look at there, and ``"seen_named"`` those files as the lesson names them (``mapped``).
    The library is large, so the lessons are read once
    for the library as it stands and read again when anything in it has changed."""

    return [dict(lesson) for lesson in _lessons(str(LIBRARY), str(example_lookup.EXAMPLES), library_stamp())]


def without_lessons() -> list[dict[str, Any]]:
    """The things of the library that no lesson teaches yet. A lesson is written for each thing worth teaching and
    maps the files that are part of it, so a file is taught when a lesson lives with any of its functions or when
    it is part of a lesson kept elsewhere (named there, or the same code); an example Episode, when a lesson lives
    with it or one of its own files is part of a lesson."""

    held = lessons()
    taught = {lesson["of"] for lesson in held} | {entry["file"] for lesson in held for entry in lesson["seen_in"]}
    missing = []
    for subject in subjects():
        if subject["of"] in taught:
            continue
        own = subject["of"] + "/"
        if subject["kind"] == "episode" and any(file.startswith(own) and "/" not in file[len(own) :].removeprefix("messages/") for file in taught):
            continue
        missing.append(subject)
    return missing
