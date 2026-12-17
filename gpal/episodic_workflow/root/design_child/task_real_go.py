"""The real go code makes of each new version of the folder, inside the go whose change saved it, and its block.

The scripted tests play the folder with made-up tool output; a real go shows
what its model really answers and what its command really prints. So when a
change has been saved as a version, and that version is whole, a scripted go of
it could be made and it has no real go of its own yet (``real_go_due``), the
go's outcome also carries a commission of the real go of it
(``real_go_request``), and says under ``versions.SOURCE`` that the run is the
real go. A real go is given no bound: it runs until the folder's own stop
rule ends it, so its length is set by that rule's parameters. The version's
files are put where the runner finds the child and where ``read_from_child``
reads the run (``under_try``), and the reading, with the run as it happened
(``real_go_shown``), is kept on that version. The designing Episode chooses
nothing for it; ``try`` stays its choice of a run of the version it works
from, the same run with a failsafe bound it sets.

The version's files are taken from the store, since by then the folder on disk
holds the best-judged version again. Putting them in place is plain code, the
same whenever it is done, so a go made again after a cut does it again and the
runner finds the run it had begun.

A real run that failed is never handed to ``read_from_child``, so its failure
reaches the store at the next go (``failures_kept``): the tree that go is handed
holds it, and adding it again adds nothing.

The block shows, for the version worked from, its latest real go and its
latest try, each as it was kept; a run that a go left out of what
the model is shown (the model service refused a request) gives way to a line
saying so, as everything that go brought does.
"""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any

from gpal.episodic_workflow.episode_support.seen_lines import cut
from gpal.episodic_workflow.episode_support.version_tree import attach, read_tree, version_files_of

from .messages.internal_summary import LEFT_OUT_GOES
from .messages.read_from_child import give_source, under_try
from .real_go_due import due
from .real_go_request import real_go_commission
from .versions import REAL_GO, SAVED, SOURCE, VERSION, VERSIONS, WORKING, grown

# Where a change's outcome says why no real go was made of the version it saved.
NO_REAL_GO = "no_real_go"
HEAD = "REAL GO OF THE VERSION YOU WORK FROM"


def _ran(node: dict[str, Any]) -> bool:
    return any(entry.get("kind") == "real" for entry in node["evidence"])


def _placed(at: Path, files: dict[str, bytes]) -> None:
    if at.exists():
        shutil.rmtree(at)
    for path, data in files.items():
        (at / path).parent.mkdir(parents=True, exist_ok=True)
        (at / path).write_bytes(data)


def with_real_go(done: dict[str, Any], summary: dict[str, Any], folder: Path, children: Any) -> dict[str, Any]:
    """The outcome of a step, with a commission of the real go of the version its change saved when that version is
    due one, said under SOURCE to be the real go, its files put in place; with NO_REAL_GO, why not, when a change saved
    a version and none is made."""

    saved = done.get(SAVED)
    if done.get("did") not in ("write", "patch") or not saved or saved.get(VERSION) is None:
        return done
    number = saved[VERSION]
    files = version_files_of(folder, number)
    if files is None:
        return done
    tree = grown(summary.get(VERSIONS) or [], done, summary.get("made_up"))
    ran = [version_files_of(folder, node["number"]) for node in tree if _ran(node)]
    loads = done.get("loads") or {}
    texts = {path: data.decode("utf-8", errors="replace") for path, data in files.items()}
    view = {"files": {path: {"text": text, "loads": loads.get(path)} for path, text in texts.items()}, "tests": done.get("tests")}
    found = due(view, [held for held in ran if held is not None])
    if not found["due"]:
        return {**done, NO_REAL_GO: found["why"][0]}
    name = summary["given"]["name"]
    _placed(Path(children.folder) / name, files)
    _placed(under_try(folder), files)
    give_source(folder, REAL_GO)
    return {**done, SOURCE: REAL_GO, "commission": [real_go_commission(name)]}


def failures_kept(summary: dict[str, Any], folder: Path) -> None:
    """Every real run of a version that failed, as the tree this go is handed holds it, added to that version's
    evidence in the store when the store does not hold it yet, so a revision of the folder finds it."""

    failed = [(node["number"], entry) for node in summary.get(VERSIONS) or [] for entry in node["evidence"] if entry.get("kind") == "real" and entry.get("failed")]
    if not failed:
        return
    held = {node["number"]: node["evidence"] for node in read_tree(folder)}
    for number, entry in failed:
        if number in held and entry not in held[number]:
            attach(folder, number, entry)


def _latest(evidence: list[dict[str, Any]], holds) -> dict[str, Any] | None:
    return next((entry for entry in reversed(evidence) if entry.get("kind") == "real" and holds(entry)), None)


def _said(entry: dict[str, Any], number: int, left: set[int]) -> str:
    if entry.get("go") in left:
        return f"(what go {entry['go']} brought of a real run of version {number} is not shown: the model service refused a request that carried it)"
    if entry.get("failed"):
        return f"A real run of version {number} failed: {cut(str(entry['failed']))}"
    return entry.get("shown") or f"A real run of version {number}: {entry.get('words') or 'no text of it was kept'}."


def real_go_block(summary: dict[str, Any]) -> str:
    """What the real runs of the version worked from showed: its latest real go and its latest try, each as kept; one
    line when it has none. Empty before there is a version."""

    working = summary.get(WORKING)
    node = next((node for node in summary.get(VERSIONS) or [] if node["number"] == working), None)
    if node is None:
        return ""
    left = set(summary.get(LEFT_OUT_GOES) or ())
    runs = [_latest(node["evidence"], lambda entry: entry.get("source") == REAL_GO), _latest(node["evidence"], lambda entry: entry.get("source") != REAL_GO)]
    shown = [_said(entry, working, left) for entry in runs if entry is not None]
    if not shown:
        return f"{HEAD}\nVersion {working} has had no real go: code makes one of each new version once it is whole and a scripted go of it can be made."
    return "\n\n".join([HEAD, *shown])
