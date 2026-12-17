"""What the Episode that designs a child Episode folder reports to its parent, once, when its own stop rule ends it.

The parent's next choice is to run the folder as it stands, to have it revised,
or to give it up. So the report says what came of the whole design, not of each
step of it: which folder it is, whether it is ready to run, and the share of
each level of the prebuilt tests. A ready folder and one that is not must not
look the same to the parent, so that is one piece of its own.

Code decides whether the folder is ready, never this Episode's model: a real
go of the folder as it stands was made, and no heavy test fails at any level
that was made (a test worth at least HEAVY, made or kept, whose share is under
1). A ready folder comes under "found" with what showed it. One that is not
comes under "not_settled" with the parts that fail and how, heaviest first and
at most PARTS_SAID of them, each the test's own sentence with its file: what a
revision would have to be told. A folder no real go was made of, or one changed
after its last real go, says so with the word for it, since nothing can be said
of how it runs where nobody looked; and a design that wrote no file says that,
which is another thing again. A folder whose last load check (``folder_loads``)
did not pass says so, in that check's words, since no go of it can be made at
all; read as "no real go of it was made", it is run and refused.

Every check's result, every grader's sheet and the scoring sheet stay with this
Episode. They are what its own credit and its own next go read, and no choice
of the parent turns on them. Nothing made up leaves this Episode either: the
sentences are the tests' own, which name files and what they did, never a
value a model or a command gave.
"""

from __future__ import annotations

from typing import Any

from gpal.episodic_workflow.episode_support.folder_tests import TESTS
from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK, NOT_LOOKED, NOTHING_THERE

from .internal_summary import ENDED

OFFERS = {
    "episode": "the name of the Episode folder that was written or revised",
    "ready": (
        "whether the folder is ready to run, decided by code from the prebuilt tests: found, with what showed it, "
        "when a real go of the folder as it stands was made and no heavy test fails at any level made; not settled, "
        "with at most three parts that fail and how, heaviest first, each as its file and the test's own sentence, "
        'or with "not_looked" when no real go of the folder as it stands was made and "could_not_look" when its '
        "real run failed or its last check found the folder does not load, with the check's words for why"
    ),
    "levels": (
        "the share of each level of the prebuilt tests, as numbers from 0 to 1 (null for one never made): static, "
        "scripted, real, and criteria (how far the folder carries what its request hands over and its reports tell "
        "apart what its parent must choose between)"
    ),
}

# The worth from which a test's failing keeps a folder from being ready, and how many failing parts the report names.
HEAVY = 2.0
PARTS_SAID = 3


def _failing(results: Any) -> list[tuple[float, str]]:
    """Each heavy test made or kept whose share is under 1, as (its worth, "<file>: <the test's sentence>")."""

    rows = []
    for name, entry in (results or {}).items():
        worth = TESTS[name]["worth"] if name in TESTS else 0.0
        share = entry.get("share")
        if worth < HEAVY or not (entry.get("made") or entry.get("kept")) or share is None or share >= 1.0:
            continue
        said = entry.get("by_file") or {}
        rows += [(worth, f"{file}: {sentence.rstrip('.')}") for file, sentence in said.items()] or [(worth, f"the test {name} was not met")]
    return rows


def _not_looked(summary: dict[str, Any]) -> str | None:
    """Why nothing can be said of how the folder as it stands runs, the word for it first; None when a real go of it
    was made."""

    real = summary["real_run"]
    if not any(file["text"] is not None for file in summary["files"].values()):
        # Nothing to run is another thing than a folder nobody tried: the parent has it designed again, or not.
        return f"{NOTHING_THERE}: no file of the folder was written"
    loads = (summary.get("checks") or {}).get("folder_loads")
    if loads is not None and loads.get("passed") is not True:
        # A folder that does not load cannot be run at all, which a parent must not take for one nobody has tried.
        problems = " ".join((loads.get("seen") or {}).get("load_problems") or [])
        return f"{COULD_NOT_LOOK}: the folder does not load as it stands, so no real go of it can be made: {problems}".rstrip(": ")
    if real is None:
        return f"{NOT_LOOKED}: no real go of it was made"
    if "failed" in real:
        return f"{COULD_NOT_LOOK}: its real run failed: {real['failed']}"
    if real["changes_since"]:
        return f"{NOT_LOOKED}: the folder was changed {real['changes_since']} times after its last real go"
    return None


def ready(summary: dict[str, Any]) -> tuple[bool, str]:
    """Whether the folder is ready to run, with what showed it or what stands against it."""

    tests, real = summary["tests"], summary["real_run"] or {}
    failing = _failing(tests["results"] if tests else None) + _failing(real.get("results"))
    parts = list(dict.fromkeys(said for _, said in sorted(failing, key=lambda row: -row[0])))[:PARTS_SAID]
    not_looked = _not_looked(summary)
    if not_looked or parts:
        return False, "; ".join([*([not_looked] if not_looked else []), *parts])
    ended = ENDED.get(real.get("ended_by"), "as it did")
    return True, f"a real run of it made {real.get('goes')} goes and ended {ended}, and no heavy test of it failed"


def final_to_parent(summary: dict[str, Any], asked: list[str]) -> dict[str, Any]:
    # The folder handed on is the best-judged version, so the report says what is known of that version; a summary
    # with no version yet is read as it is.
    handed = summary.get("handed") or summary
    found: dict[str, Any] = {}
    not_settled: dict[str, str] = {}
    if "episode" in asked:
        found["episode"] = summary["given"]["name"]
    if "levels" in asked:
        found["levels"] = dict(handed["levels"])
    if "ready" in asked:
        is_ready, said = ready(handed)
        (found if is_ready else not_settled)["ready"] = said
    return {"found": found, "not_settled": not_settled, "needs": []}
