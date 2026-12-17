"""The human's edits of an Episode folder: its six parts, its version tree, diffs, and copies from the library.

An Episode folder holds ``goal.py``, ``task.py``, ``credit.py``,
``yield_estimator.py`` with its settings file, ``messages/`` and
``episode.py`` (``episode_runtime.episode_folder.PARTS``). The human edits a part
in ``$EDITOR``; nothing is kept until ``/save``, which saves the folder as it
stands as a version made by the human
(``episode_runtime.version_tree.save(..., by="human")``). The
designing Episode checks out its best-judged version between goes, so an edit
written straight onto a folder and never saved would be lost; a saved one never
is. ``/use`` checks out an earlier version, and the log records that it was
reached from the version the human was viewing.
"""

from __future__ import annotations

import difflib
import os
import shlex
import shutil
import subprocess
from pathlib import Path
from typing import Any

from episode_runtime.version_tree import (
    check_out,
    files_of,
    identity,
    read_tree,
    save,
    version_files_of,
)
from episode_runtime.episode_folder import PARTS, SETTINGS_FILE, problems

HUMAN = "human"
REPOSITORY = Path(__file__).resolve().parents[1]
LIBRARY = REPOSITORY / "function_library"

# The six parts, by the word the human types, each with the files it is made of.
FOLDER_PARTS: dict[str, tuple[str, ...]] = {
    "goal": ("goal.py",),
    "task": ("task.py",),
    "credit": ("credit.py",),
    "yield_estimator": ("yield_estimator.py", SETTINGS_FILE),
    "messages": tuple(file for file in PARTS if file.startswith("messages/")),
    "episode": ("episode.py",),
}
# A part may also be named by a file inside it.
_FILE_NAMES = {"settings": SETTINGS_FILE} | {file: file for files in FOLDER_PARTS.values() for file in files}


def part_file(folder: Path, part: str) -> Path:
    """The file a typed part names inside the folder: ``task`` is ``task.py``, ``settings`` the settings file,
    ``messages/read_from_parent.py`` that file, and ``messages`` its first file. Raises ValueError for a word that
    names no part."""

    word = part.strip().removesuffix("/")
    if word in FOLDER_PARTS:
        return folder / FOLDER_PARTS[word][0]
    if word in _FILE_NAMES:
        return folder / _FILE_NAMES[word]
    if word.startswith("messages/") and word.endswith(".py"):
        return folder / word
    raise ValueError(f"{part} is not a part of an Episode folder; the parts are {', '.join(FOLDER_PARTS)}")


def parts_present(folder: Path) -> dict[str, list[str]]:
    """Each part, with the files of it the folder holds."""

    return {part: [file for file in files if (folder / file).is_file()] for part, files in FOLDER_PARTS.items()}


def open_in_editor(path: Path) -> int:
    """Open ``path`` in ``$VISUAL`` or ``$EDITOR`` (``vi`` when neither is set) and wait; the editor's exit code."""

    editor = os.environ.get("VISUAL") or os.environ.get("EDITOR") or "vi"
    path.parent.mkdir(parents=True, exist_ok=True)
    return subprocess.call([*shlex.split(editor), str(path)])


# --- versions --------------------------------------------------------------------------------------------------------


def held_version(folder: Path) -> int | None:
    """The version whose files the folder holds as it stands; None when it holds a change not yet saved, or has no
    tree."""

    found = identity(files_of(folder))
    return next((node["number"] for node in read_tree(folder) if node["id"] == found), None)


def latest_version(folder: Path) -> int | None:
    tree = read_tree(folder)
    return tree[-1]["number"] if tree else None


def save_human_version(folder: Path, made_from: int | None, said: str) -> dict[str, Any]:
    """The folder as it stands, saved as a version made by the human from the version they were viewing."""

    if not said.strip():
        raise ValueError('say what changed: /save "what changed"')
    return save(folder, made_from, said.strip(), HUMAN)


def use_version(folder: Path, number: int, viewing: int | None) -> dict[str, Any]:
    """Check out version ``number`` into the folder. When the folder holds a change not yet saved, it is saved first,
    so no text is lost; the version log then says the human reached ``number`` from the version viewed."""

    if not any(node["number"] == number for node in read_tree(folder)):
        raise LookupError(f"the tree of {folder.name} holds no version {number}")
    kept = None
    if folder.is_dir() and held_version(folder) is None and files_of(folder):
        kept = save(folder, viewing, "kept before checking out an earlier version", HUMAN)
        viewing = kept["version"]
    out = check_out(folder, number)
    reached = save(folder, viewing, f"checked out version {number}", HUMAN)
    return {**out, "kept": kept, "reached": reached}


def _texts(folder: Path, number: int | None) -> dict[str, str]:
    """The files of version ``number`` as text, or of the folder as it stands when None."""

    files = files_of(folder) if number is None else version_files_of(folder, number)
    if files is None:
        raise LookupError(f"the tree of {folder.name} holds no version {number}")
    return {path: content.decode("utf-8", errors="replace") for path, content in files.items()}


def diff_versions(folder: Path, a: int | None, b: int | None) -> list[str]:
    """A unified diff from version ``a`` to version ``b``; None for either is the folder as it stands."""

    before, after = _texts(folder, a), _texts(folder, b)
    name_a = f"v{a}" if a is not None else "folder"
    name_b = f"v{b}" if b is not None else "folder"
    lines: list[str] = []
    for path in sorted(set(before) | set(after)):
        if before.get(path) == after.get(path):
            continue
        lines.extend(
            difflib.unified_diff(
                before.get(path, "").splitlines(),
                after.get(path, "").splitlines(),
                fromfile=f"{name_a}/{path}",
                tofile=f"{name_b}/{path}",
                lineterm="",
            )
        )
    return lines or [f"{name_a} and {name_b} hold the same files"]


def load_problems(folder: Path) -> list[str]:
    """What keeps the folder from loading as an Episode, in plain words; empty when it loads."""

    return problems(folder)


# --- the library -----------------------------------------------------------------------------------------------------


def library_shelves(library: Path = LIBRARY) -> list[str]:
    return sorted(
        entry.name for entry in library.iterdir() if entry.is_dir() and not entry.name.startswith(("_", "."))
    )


def library_entries(shelf: str, library: Path = LIBRARY) -> list[str]:
    """The entries on one shelf: its modules, and for ``episodes`` its example folders, each with the first line it
    says of itself."""

    place = library / shelf
    if not place.is_dir() or shelf.startswith(("_", ".")):
        raise ValueError(f"the library has no shelf {shelf}; its shelves are {', '.join(library_shelves(library))}")
    found = []
    for entry in sorted(place.iterdir()):
        if entry.name.startswith(("_", ".")):
            continue
        if entry.is_dir():
            found.append(f"{shelf}/{entry.name}/ (an example Episode folder)")
        elif entry.suffix == ".py":
            found.append(f"{shelf}/{entry.name} — {_first_line(entry)}")
    return found


def _first_line(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="replace").lstrip()
    for quote in ('"""', "'''"):
        if text.startswith(quote):
            return text[3:].split("\n", 1)[0].strip()
    return ""


def copy_from_library(entry: str, folder: Path, into: str | None = None, library: Path = LIBRARY) -> Path:
    """Copy one library file (``shelf/name.py``, or a file inside an example folder) into the open folder, at
    ``into`` or under its own name; the path written. A copy is an edit: the caller saves it as a version."""

    source = (library / entry).resolve()
    if not source.is_relative_to(library.resolve()) or not source.is_file():
        raise ValueError(f"{entry} is not a file of the library")
    target = (folder / (into or source.name)).resolve()
    if not target.is_relative_to(folder.resolve()):
        raise ValueError(f"{into} is outside the open folder")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    return target
