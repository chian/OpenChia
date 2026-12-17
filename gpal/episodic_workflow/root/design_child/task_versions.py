"""A go of the designing Episode on the versions of its folder: which version a step works on, and what it leaves.

The folder on disk is a checkout. Between goes it holds the best-judged
version, since that is what whoever uses the folder next is handed. A step
that needs the folder on disk (a change and its tests, a read or a search of
it, a check, a try) works on the version the answer named under "version", or
else on the version worked from: code checks that version out first, as plain
code (it is the same whenever it is done, so a go made again after a cut does
it again). A version named that is not there refuses nothing: the step is made
on the version worked from, and the outcome keeps what was named, which the
next view says in one line.

After the step, a change that changed the folder is saved as a version made
from the version it built on, and what the go learned (the tests, checks and
sheets of a change or a check) is added to that version's evidence; saving and
adding are recorded steps of the go (the library's ``save_version`` and
``attach_evidence``). What a try's real run showed is added when the run has
ended, by ``read_from_child``. Then the best-judged version of the tree, grown
by this go, is checked out again.

On the first go of a design whose folder already holds files no version holds
(a revision's copy of the folder it revises, say), those files are saved first,
as the version the design began from; and the runs of the folder its record
holds that no designing Episode commissioned (the root's runs of it) are tied
to the versions they ran (``tie_real_runs``), so what real runs of each version
did is in front of the design.
"""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any

from gpal.episodic_workflow.episode_support.version_tree import check_out, files_of

from .messages.internal_summary import THIS_GO, contents, part_loads
from .messages.read_from_child import give_source, under_try
from .versions import (
    BASE,
    BEGAN,
    MOVED,
    NO_SUCH_VERSION,
    ON_VERSION,
    SAVED,
    TIED,
    VERSION,
    VERSIONS,
    WORKING,
    best_version,
    evidence_of,
    grown,
    standing,
    tried_version,
)

# The name of this Episode's own folder: runs it commissioned (its tries) are its own to read, not a record's to tie.
DESIGNING = Path(__file__).resolve().parent.name
# Where the summary a step is made on holds the files a move to a named version changed, so its tests are made again.
MOVED_PATHS = "moved_paths"


def changed_files(before: dict[str, Any], after: dict[str, str]) -> dict[str, str | None]:
    """Each file that differs between ``before`` (the summary's files, each with its "text") and ``after`` (each
    file's text), with its text in ``after`` (None when it is not there)."""

    held = {path: seen["text"] for path, seen in before.items() if seen["text"] is not None}
    return {path: after.get(path) for path in sorted(set(held) | set(after)) if held.get(path) != after.get(path)}


def _by(summary: dict[str, Any]) -> str:
    return f"design go {summary[THIS_GO]}"


def _a_version(named: Any, numbers: set[int]) -> bool:
    return isinstance(named, int) and not isinstance(named, bool) and named in numbers


async def on_version(choice: dict[str, Any], summary: dict[str, Any], tools: dict[str, Any], folder: Path) -> dict[str, Any]:
    """The folder put on disk at the version the step works on, with ``{"summary", "base", "parts"}``: the summary
    the step is made on (the files and levels of that version), the version, and what the go's outcome keeps of it
    (the version saved of the folder as the design began, the move to a version named, a version named that is not
    there, the real runs tied)."""

    nodes = summary.get(VERSIONS) or []
    numbers = {node["number"] for node in nodes}
    parts: dict[str, Any] = {}
    if summary[THIS_GO] == 1 and nodes:
        tied = await tools["tie_real_runs"](str(folder), None, DESIGNING)
        if tied["tied"]:
            parts[TIED] = tied["tied"]
    named = choice.get(VERSION)
    if VERSION in choice and not _a_version(named, numbers):
        parts[NO_SUCH_VERSION] = named
    base = named if _a_version(named, numbers) else summary.get(WORKING)
    if base in numbers:
        check_out(folder, base)
    elif folder.is_dir() and files_of(folder):
        began = await tools["save_version"](str(folder), None, "the folder as this design began", _by(summary))
        if began["error"] is None:
            parts[BEGAN] = {**began, "by": _by(summary)}
            base = began[VERSION]
    step = summary
    if base is not None and base != summary.get(WORKING) and base in numbers:
        after = contents(folder)
        moved = changed_files(summary["files"], after)
        loads = part_loads(folder, after)
        parts[MOVED] = {"to": base, "wrote": moved, "loads": loads}
        node = next(node for node in nodes if node["number"] == base)
        step = {
            **summary,
            "files": {path: {"loads": loads.get(path), "text": text} for path, text in sorted(after.items())},
            "levels": standing(node, summary["given"])["levels"],
            MOVED_PATHS: sorted(moved),
        }
    return {"summary": step, "base": base, "parts": parts}


def put_under_try(folder: Path, source: str, bound: dict[str, Any]) -> None:
    """The files of the folder as it stands (the version a try runs) put where the reading of the run is made, with
    ``source``, which run it is (``versions.TRY``), and the ``bound`` the try set."""

    place = under_try(folder)
    if place.exists():
        shutil.rmtree(place)
    shutil.copytree(folder, place, ignore=shutil.ignore_patterns("__pycache__"))
    give_source(folder, source, bound)


async def versioned(done: dict[str, Any], prepared: dict[str, Any], summary: dict[str, Any], tools: dict[str, Any], folder: Path) -> dict[str, Any]:
    """The step's outcome with the versions: a change that changed the folder saved as a version made from the
    version it built on, what the go learned added to the evidence of the version it belongs to, and the folder left
    at the best-judged version."""

    base, parts = prepared["base"], dict(prepared["parts"])
    on = base
    if done.get("did") in ("write", "patch") and done.get("wrote"):
        saved = await tools["save_version"](str(folder), base, f"{done['did']} {done['file']}", _by(summary))
        parts[BASE] = base
        if saved["error"] is None:
            parts[SAVED] = {**saved, "by": _by(summary)}
            on = saved[VERSION]
    if on is not None:
        parts[ON_VERSION] = on
    outcome = {**done, **parts}
    made_up = done.get("made_up") if done.get("did") == "check" else summary.get("made_up")
    target = tried_version(outcome)
    if target is not None:
        for evidence in evidence_of(outcome, made_up):
            await tools["attach_evidence"](str(folder), target, evidence)
    best = best_version(grown(summary.get(VERSIONS) or [], outcome, made_up), summary["given"], made_up=made_up)
    if best is not None:
        check_out(folder, best)
    return outcome
