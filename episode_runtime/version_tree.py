"""The versions of one Episode folder, kept as a tree beside it, as a repository keeps commits.

An Episode that improves a built Episode folder (the designing Episode, which
writes its files and its settings file) changes it one step at a time, and a step can make it worse. A write replaces
a whole file and the earlier text is gone; with no versions, a run that made
five changes that each lowered its score handed on the worst of them. So every
change is saved here as a version: all the files of the folder, the version it
was made from and what changed; and each version holds what was learned about
it (its tests, its checks, what a real run of it did). An Episode works from
one version and moves to any other by naming it: a revert is naming an earlier
one. Nothing here refuses, chooses or puts anything back by itself.

**On disk.** The tree of the folder ``<directory>/<name>`` is kept in
``<directory>/.versions/<name>/``, beside the folder and never inside it: the
folder's own files are hashed, loaded and judged, and a directory whose name
begins with a dot is never taken for an Episode folder. It holds:

- ``objects/<sha256>``: the bytes of each file, once, by their hash.
- ``versions/<number>.json``: one version, written once: ``{"number", "id",
  "from", "changed", "by", "run_hash", "nested", "files"}``, ``files`` each file's
  path inside the folder with the hash of its bytes.
- ``log.jsonl``: what was learned and how versions were reached, one JSON line
  each, only ever added to: ``{"version", "evidence"}`` and ``{"version",
  "reached"}``.

So the tree survives the run that made it: whoever opens the same store later
(a revision of the folder, another run) finds every version
and everything learned of each.

**Identity.** A version is identified by a hash of its files, made exactly as
``episode_runtime.episode_folder.content_hash`` hashes a folder, but over every file
(``identity``). For a folder that holds no child Episode folder of its own that
is the very hash a run's record carries as ``"folder"``, so a run in any record
is tied to the version that ran with no bookkeeping. The settings file
(``yield_estimator_settings.json``) is one of the files, so a settings change is
a version of its own. A folder that holds child Episode folders is hashed by
``content_hash`` without them (each is an Episode of its own); each version
keeps that hash too (``run_hash``) and the hash of each child folder
(``nested``), and a run is tied by those. The same contents are always the same
version, whichever version they were reached from: saving them again names the
version that holds them and adds to the log that it was reached from there.

Versions are also numbered 1, 2, 3, ... in the order they were first made, for
good; the number is how an Episode and its model name a version.

Python's bytecode caches are not the folder's and are never kept. Every tool
here is code only, with no model, and never runs git: a git command run in a
folder whose own repository is missing acts on the repository around it.
"""

from __future__ import annotations

import copy
import difflib
import hashlib
import json
import os
import shutil
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping

from episode_runtime.folder_runner import RECORD, recorded_runs
from episode_runtime.episode_folder import PARTS, EpisodeFolderError
from episode_runtime.episode_folder_run import supplied

# Where the trees of the folders of one directory are kept, inside that directory.
STORE = ".versions"
OBJECTS, VERSIONS, LOG = "objects", "versions", "log.jsonl"
# Written by Python beside the files, not by whoever wrote the Episode; content_hash leaves it out too.
NOT_THE_FOLDERS_OWN = "__pycache__"
# The files whose presence makes a folder directly inside another a child Episode folder, as folder_paths_in reads it.
_TOP_LEVEL = tuple(file for file in PARTS if "/" not in file)


# --- the files of a folder and their identity ------------------------------------------------------------------------


def store_of(folder: str | os.PathLike[str]) -> Path:
    """Where the tree of the folder is kept: ``.versions/<name>`` in the directory that holds it."""

    folder = Path(folder).absolute()
    return folder.parent / STORE / folder.name


def files_of(folder: str | os.PathLike[str]) -> dict[str, bytes]:
    """Each file under the folder by its path inside it, with its bytes; bytecode caches left out."""

    folder = Path(folder).absolute()
    found: dict[str, bytes] = {}
    if not folder.is_dir():
        return found
    for directory, subdirectories, files in os.walk(folder):
        here = Path(directory)
        subdirectories[:] = sorted(name for name in subdirectories if name != NOT_THE_FOLDERS_OWN)
        for name in sorted(files):
            found[(here / name).relative_to(folder).as_posix()] = (here / name).read_bytes()
    return found


def _walk_order(path: str) -> tuple:
    """The place of a path in the order ``os.walk`` reaches files, top down with names sorted: a directory's own
    files before the folders inside it."""

    parts = path.split("/")
    return (*((1, part) for part in parts[:-1]), (0, parts[-1]))


def _hash(files: Mapping[str, bytes]) -> str:
    """The hash ``content_hash`` makes of these files, read in the order it reads them."""

    digest = hashlib.sha256()
    for path in sorted(files, key=_walk_order):
        relative, content = path.encode("utf-8"), files[path]
        digest.update(f"{len(relative)}:{len(content)}:".encode("ascii"))
        digest.update(relative)
        digest.update(content)
    return digest.hexdigest()


def nested_folders(files: Mapping[str, bytes]) -> set[str]:
    """The child Episode folders directly inside: a folder whose name begins with no dot or two underscores and that
    holds a top-level part file, as ``folder_paths_in`` finds them."""

    return {
        path.split("/")[0]
        for path in files
        if path.count("/") == 1
        and path.split("/")[1] in _TOP_LEVEL
        and not path.split("/")[0].startswith((".", "__"))
    }


def identity(files: Mapping[str, bytes]) -> str:
    """The identity of a version holding these files: the folder's content_hash taken over every file."""

    return _hash(files)


def run_identity(files: Mapping[str, bytes]) -> str:
    """What ``content_hash`` gives for a folder holding these files, the hash a run of it records as ``"folder"``:
    the files of the child Episode folders directly inside are left out."""

    inside = nested_folders(files)
    return _hash({path: content for path, content in files.items() if "/" not in path or path.split("/")[0] not in inside})


def _nested_hashes(files: Mapping[str, bytes]) -> dict[str, str]:
    """The run identity of each child Episode folder directly inside, by its name."""

    return {
        name: run_identity({path[len(name) + 1 :]: content for path, content in files.items() if path.startswith(name + "/")})
        for name in sorted(nested_folders(files))
    }


def _blob(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def what_changed(before: Mapping[str, bytes], after: Mapping[str, bytes]) -> dict[str, str]:
    """Each file that differs, by its path, with what happened to it: "new", "gone", or its lines added and taken
    away, as "+12 -3"."""

    changed = {}
    for path in sorted(set(before) | set(after), key=_walk_order):
        if before.get(path) == after.get(path):
            continue
        if path not in before:
            changed[path] = "new"
        elif path not in after:
            changed[path] = "gone"
        else:
            old = before[path].decode("utf-8", errors="replace").splitlines()
            new = after[path].decode("utf-8", errors="replace").splitlines()
            added = removed = 0
            for line in difflib.unified_diff(old, new, lineterm="", n=0):
                if line.startswith("+") and not line.startswith("+++"):
                    added += 1
                elif line.startswith("-") and not line.startswith("---"):
                    removed += 1
            changed[path] = f"+{added} -{removed}"
    return changed


# --- the store on disk ------------------------------------------------------------------------------------------------


def _write_once(path: Path, data: bytes) -> None:
    """Write ``data`` to ``path`` unless it is there already, so a reader never finds half of it."""

    if path.exists():
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    partial = path.with_name(f".{path.name}.{os.getpid()}.partial")
    partial.write_bytes(data)
    os.replace(partial, path)


def _add_line(store: Path, line: dict[str, Any]) -> None:
    store.mkdir(parents=True, exist_ok=True)
    with (store / LOG).open("a", encoding="utf-8") as log:
        log.write(json.dumps(line, ensure_ascii=False, sort_keys=True) + "\n")


def _log(store: Path) -> list[dict[str, Any]]:
    """The lines of the log; a last line cut short when a process ended while writing it is left out."""

    path = store / LOG
    if not path.is_file():
        return []
    lines = []
    for text in path.read_text(encoding="utf-8").splitlines():
        try:
            lines.append(json.loads(text))
        except json.JSONDecodeError:
            continue
    return lines


def _versions(store: Path) -> dict[int, dict[str, Any]]:
    folder = store / VERSIONS
    if not folder.is_dir():
        return {}
    found = {}
    for path in folder.glob("*.json"):
        version = json.loads(path.read_text(encoding="utf-8"))
        found[version["number"]] = version
    return dict(sorted(found.items()))


def _new_number(store: Path, version: dict[str, Any]) -> dict[str, Any]:
    """Write a new version under the next free number, taken by creating its file, so two writers never share one."""

    folder = store / VERSIONS
    folder.mkdir(parents=True, exist_ok=True)
    number = max((int(path.stem) for path in folder.glob("*.json") if path.stem.isdigit()), default=0) + 1
    while True:
        try:
            handle = os.open(folder / f"{number}.json", os.O_WRONLY | os.O_CREAT | os.O_EXCL)
        except FileExistsError:
            number += 1
            continue
        written = {**version, "number": number}
        with os.fdopen(handle, "w", encoding="utf-8") as file:
            file.write(json.dumps(written, ensure_ascii=False, sort_keys=True, indent=1))
        return written


def _evidence_kept(entries: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """The evidence of a version in the order it was learned; of entries with the same "key", the latest stands in
    the place of the first."""

    kept: list[dict[str, Any]] = []
    places: dict[str, int] = {}
    for entry in entries:
        key = entry.get("key")
        if key is not None and key in places:
            kept[places[key]] = entry
            continue
        if key is not None:
            places[key] = len(kept)
        kept.append(entry)
    return kept


def read_tree(folder: str | os.PathLike[str]) -> list[dict[str, Any]]:
    """Every version of the folder's tree, by number: ``{"number", "id", "from", "changed", "by", "run_hash",
    "nested", "files", "reached", "evidence"}``. ``files`` maps each path to the hash of its bytes; ``reached``
    lists each time the same contents were reached again, ``{"from", "changed", "by"}``; ``evidence`` is what was
    learned of it, in order. Empty when the folder has no tree."""

    store = store_of(folder)
    versions = _versions(store)
    reached: dict[int, list] = {number: [] for number in versions}
    evidence: dict[int, list] = {number: [] for number in versions}
    for line in _log(store):
        number = line.get("version")
        if number not in versions:
            continue
        if "reached" in line:
            reached[number].append(line["reached"])
        if "evidence" in line:
            evidence[number].append(line["evidence"])
    return [
        {**version, "reached": reached[number], "evidence": _evidence_kept(evidence[number])}
        for number, version in versions.items()
    ]


def _find(nodes: list[dict[str, Any]], number: Any) -> dict[str, Any] | None:
    return next((node for node in nodes if node["number"] == number), None)


def version_files_of(folder: str | os.PathLike[str], number: int) -> dict[str, bytes] | None:
    """The files of version ``number``, by path, with their bytes; None when the tree holds no such version."""

    store = store_of(folder)
    version = _versions(store).get(number)
    if version is None:
        return None
    return {path: (store / OBJECTS / blob).read_bytes() for path, blob in version["files"].items()}


def save(folder: str | os.PathLike[str], made_from: int | None, said: str, by: str) -> dict[str, Any]:
    """The folder as it stands, saved as a version made from version ``made_from`` (None for a version made from
    none), with ``said`` the words for what changed and ``by`` who made it. The same contents are the same version:
    when the tree already holds them, that version is named and the log says it was reached from ``made_from``
    again. Returns ``{"version", "id", "new", "from", "changed", "files", "run_hash", "nested"}``: ``from`` the
    version it was first made from, ``files`` its paths, and the hashes a run of it records (``run_identity`` and that
    of each child Episode folder inside), so whoever keeps a tree of its own can add the version to it."""

    store = store_of(folder)
    files = files_of(folder)
    found = identity(files)
    versions = _versions(store)
    before = version_files_of(folder, made_from) if made_from in versions else {}
    changed = {"said": said, "files": what_changed(before or {}, files)}
    same = next((version for version in versions.values() if version["id"] == found), None)
    if same is not None:
        if made_from != same["number"]:
            _add_line(store, {"version": same["number"], "reached": {"from": made_from, "changed": changed, "by": by}})
        return {"version": same["number"], "id": found, "new": False, "from": same["from"], "changed": same["changed"], **_held_by(same)}
    blobs = {}
    for path, content in files.items():
        blobs[path] = _blob(content)
        _write_once(store / OBJECTS / blobs[path], content)
    version = _new_number(
        store,
        {
            "id": found,
            "from": made_from if made_from in versions else None,
            "changed": changed,
            "by": by,
            "run_hash": run_identity(files),
            "nested": _nested_hashes(files),
            "files": blobs,
        },
    )
    return {"version": version["number"], "id": found, "new": True, "from": version["from"], "changed": changed, **_held_by(version)}


def _held_by(version: Mapping[str, Any]) -> dict[str, Any]:
    return {"files": sorted(version["files"], key=_walk_order), "run_hash": version["run_hash"], "nested": dict(version["nested"])}


def check_out(folder: str | os.PathLike[str], number: int, into: str | os.PathLike[str] | None = None) -> dict[str, Any]:
    """Make the folder hold exactly the files of version ``number`` of its tree: each written where it differs, and
    every file the version does not hold taken away, with the folders it leaves empty. With ``into``, that other
    folder is made to hold them and the folder is left as it is. Bytecode caches of folders that stay are left.
    Returns ``{"version", "id", "written", "removed"}``; raises LookupError when there is no such version."""

    wanted = version_files_of(folder, number)
    if wanted is None:
        raise LookupError(f"the tree of {Path(folder).name} holds no version {number}")
    folder = Path(into if into is not None else folder).absolute()
    folder.mkdir(parents=True, exist_ok=True)
    there = files_of(folder)
    removed = [path for path in sorted(there, key=_walk_order) if path not in wanted]
    for path in removed:
        (folder / path).unlink()
    # Every folder the version holds a file in, so the others, left empty or holding only bytecode caches, go too.
    held = {"."} | {parent.as_posix() for path in wanted for parent in Path(path).parents}
    for directory, _, _ in os.walk(folder, topdown=False):
        place = Path(directory)
        relative = place.relative_to(folder).as_posix()
        if relative not in held and place.name != NOT_THE_FOLDERS_OWN and place.is_dir():
            shutil.rmtree(place)
    written = []
    for path, content in wanted.items():
        if there.get(path) != content or not (folder / path).is_file():
            (folder / path).parent.mkdir(parents=True, exist_ok=True)
            (folder / path).write_bytes(content)
            written.append(path)
    return {"version": number, "id": identity(wanted), "written": written, "removed": removed}


def attach(folder: str | os.PathLike[str], number: int, evidence: Mapping[str, Any]) -> bool:
    """Add what was learned of version ``number`` to its evidence. The same evidence again adds nothing; evidence
    with a "key" stands in the place of earlier evidence with that key when the tree is read, and both stay in the
    log. Returns whether anything was added; raises LookupError when there is no such version."""

    store = store_of(folder)
    nodes = read_tree(folder)
    node = _find(nodes, number)
    if node is None:
        raise LookupError(f"the tree of {Path(folder).name} holds no version {number}")
    evidence = json.loads(json.dumps(dict(evidence), ensure_ascii=False))
    if evidence in node["evidence"]:
        return False
    _add_line(store, {"version": number, "evidence": evidence})
    return True


def continue_from(source: str | os.PathLike[str], folder: str | os.PathLike[str]) -> bool:
    """Start the tree of ``folder`` as a copy of the tree of ``source`` (a revision under another name continues the
    tree of the folder it revises, with every version and what was learned of each), when ``folder`` has no tree
    yet and ``source`` has one. The tree of ``source`` stays as it was. Returns whether it was copied."""

    there, here = store_of(source), store_of(folder)
    if there == here or here.exists() or not (there / VERSIONS).is_dir():
        return False
    shutil.copytree(there, here)
    return True


# --- reading a tree --------------------------------------------------------------------------------------------------


def made_from(nodes: list[dict[str, Any]], number: int) -> list[dict[str, Any]]:
    """The versions made from version ``number`` or reached again from it, in the order they were first made."""

    return [
        node
        for node in nodes
        if node["number"] != number
        and (node["from"] == number or any(reach["from"] == number for reach in node["reached"]))
    ]


def line_of(nodes: list[dict[str, Any]], number: int) -> list[int]:
    """The versions leading to version ``number``, from the first made, by the version each was made from; itself
    last."""

    line, seen = [], set()
    node = _find(nodes, number)
    while node is not None and node["number"] not in seen:
        seen.add(node["number"])
        line.append(node["number"])
        node = _find(nodes, node["from"])
    return line[::-1]


def best(nodes: list[dict[str, Any]], judge: Callable[[dict[str, Any]], Any]) -> dict[str, Any] | None:
    """The version that ``judge`` puts first: ``judge(node)`` gives a key, the smallest first, and of versions with
    the same key the one made first. Any judge may be put in; None for an empty tree."""

    return min(nodes, key=lambda node: (judge(node), node["number"]), default=None)


# --- real runs in a record --------------------------------------------------------------------------------------------


def _held(goes: Iterable[Mapping[str, Any]]) -> float | None:
    credits = [go.get("credit_after") for go in goes if isinstance(go.get("credit_after"), (int, float))]
    return max(credits) if credits else None


def run_evidence(
    goes: list[Mapping[str, Any]], ended_by: str | None, failed: str | None, source: str, run: str | None = None
) -> dict[str, Any]:
    """What a real run of a version showed, as evidence of it: how many goes it made, how it ended (its own stop,
    the bound in seconds or in goes its commission gave it, a failure, or not ended), its credit at the start, the most it held and the last, and
    ``source``, who made the run. A run read from a record carries its id as "run" and as its "key", so reading it
    again, further on, stands in its place."""

    goes = list(goes)
    evidence = {
        "kind": "real",
        "source": source,
        "goes": len(goes),
        "ended_by": "failed" if failed else ended_by,
        "failed": failed,
        "credit_first": goes[0].get("credit_before") if goes else None,
        "credit_most": _held(goes),
        "credit_last": goes[-1].get("credit_after") if goes else None,
    }
    return evidence | ({"run": run, "key": f"run:{run}"} if run is not None else {})


def _consistent(node: Mapping[str, Any], run: Any, runs: list[Any]) -> bool:
    """Whether the runs of children this run commissioned ran the child folders this version holds."""

    for child in runs:
        if child.parent_run != run.run or not child.path.startswith(run.path + "/"):
            continue
        name = child.path[len(run.path) + 1 :]
        if name in node["nested"] and child.folder != node["nested"][name]:
            return False
    return True


def runs_of(record: str | os.PathLike[str], nodes: list[dict[str, Any]], not_made_by: str | None = None) -> list[dict[str, Any]]:
    """Every run in the record file that ran a version of the tree, with the versions it ran: a run ran a version
    when the folder hash its first event recorded is the version's ``run_hash`` and the runs of the child Episodes
    it commissioned ran the child folders the version holds. Each is ``{"run", "path", "versions", "evidence"}``,
    ``evidence`` as ``run_evidence`` makes it. A version whose child folders no run of them showed is tied with
    every version that differs from it only there. A run commissioned by a run of the Episode folder named
    ``not_made_by`` is left out: that Episode keeps what its own runs of the folder showed itself."""

    runs = recorded_runs(record)
    paths = {run.run: run.path for run in runs}
    tied = []
    for run in runs:
        if not_made_by is not None and paths.get(run.parent_run, "").rsplit("/", 1)[-1] == not_made_by:
            continue
        versions = [node["number"] for node in nodes if node["run_hash"] == run.folder and _consistent(node, run, runs)]
        if not versions:
            continue
        reported = run.reported or {}
        ended = reported.get("ended_by") if run.reported is not None else None
        evidence = run_evidence(list(run.goes), ended, run.failed, "run", run.run)
        tied.append({"run": run.run, "path": run.path, "versions": versions, "evidence": evidence})
    return tied


# --- the steps an Episode binds ---------------------------------------------------------------------------------------


def _shown(node: Mapping[str, Any]) -> dict[str, Any]:
    """A version as a tool answers with it: its files by path only."""

    return {**copy.deepcopy(dict(node)), "files": sorted(node["files"], key=_walk_order)}


async def save_version(folder: str, made_from: int | None, said: str, by: str) -> dict:
    """``{"version", "id", "new", "from", "changed", "error"}``: the folder at ``folder`` as it stands, saved in its
    tree as a version made from version ``made_from`` (None for none), ``said`` the words for what changed and
    ``by`` who made it. The same contents give the same version, whichever version they were reached from ("new"
    False). For example ``await tools["save_version"](folder, 4, "patch task.py", "design go 7")`` gives
    ``{"version": 5, "id": "9f2c...", "new": True, "from": 4, "changed": {"said": "patch task.py", "files":
    {"task.py": "+3 -1"}}, "error": None}``."""

    if not Path(folder).is_dir():
        return {"version": None, "id": None, "new": False, "from": None, "changed": None, "error": f"{folder} is not a folder"}
    return {**save(folder, made_from, said, by), "error": None}


async def check_out_version(folder: str, version: int) -> dict:
    """``{"version", "id", "written", "removed", "error"}``: the folder at ``folder`` made to hold exactly the files
    of ``version`` of its tree, a file it does not hold taken away. When there is no such version nothing changes
    and "error" says so."""

    try:
        return {**check_out(folder, version), "error": None}
    except LookupError as missing:
        return {"version": version, "id": None, "written": [], "removed": [], "error": str(missing)}


async def attach_evidence(folder: str, version: int, evidence: dict) -> dict:
    """``{"version", "attached", "error"}``: ``evidence``, what was learned of ``version`` of the folder's tree,
    added to it; "attached" False when the same evidence was there already."""

    try:
        return {"version": version, "attached": attach(folder, version, evidence), "error": None}
    except LookupError as missing:
        return {"version": version, "attached": False, "error": str(missing)}


async def version_tree(folder: str) -> dict:
    """``{"versions"}``: every version of the folder's tree, by number, each with the version it was made from,
    what changed, who made it, its files by path, how it was reached again and its evidence."""

    return {"versions": [_shown(node) for node in read_tree(folder)]}


async def version_file(folder: str, version: int, file: str) -> dict:
    """``{"found", "text", "error"}``: the text of one file of ``version`` of the folder's tree, by its path inside
    the folder; "found" False with why when the version or the file is not there."""

    files = version_files_of(folder, version)
    if files is None:
        return {"found": False, "text": "", "error": f"the tree of {Path(folder).name} holds no version {version}"}
    if file not in files:
        return {"found": False, "text": "", "error": f"version {version} holds no file {file}"}
    return {"found": True, "text": files[file].decode("utf-8", errors="replace"), "error": None}


def record_of_the_run() -> Path:
    """The record file of the run in progress: beside its state folder, where the runner writes it."""

    return Path(supplied("state_dir")).parent / RECORD


async def tie_real_runs(folder: str, record: str | None = None, not_made_by: str | None = None) -> dict:
    """``{"tied", "error"}``: every run in the record file at ``record`` (the run's own record when None) that ran a
    version of the folder's tree, each ``{"run", "path", "versions", "evidence"}``, with what it showed attached to
    each of those versions as their evidence; a run commissioned by a run of the Episode folder named
    ``not_made_by`` is left out. "error" says why when the record cannot be read."""

    try:
        tied = runs_of(record if record is not None else record_of_the_run(), read_tree(folder), not_made_by)
    except (OSError, ValueError, LookupError, EpisodeFolderError) as failure:
        return {"tied": [], "error": f"{type(failure).__name__}: {failure}"}
    for each in tied:
        for number in each["versions"]:
            attach(folder, number, each["evidence"])
    return {"tied": tied, "error": None}
