"""The versions of the folder being designed, as this Episode learns of them and is shown them.

Every change to the folder is a version in the folder's tree
(``episode_support.version_tree``), kept beside the folder. Here is what this
Episode makes of that tree: the evidence a go's outcome gives a version, the
tree as its summary holds it (the tree the run began with, grown by every
outcome), how each version stands on its own evidence, which is best, and the
short block its model is shown.

**How a version stands.** Its score is the one this Episode's credit gives
(``credit.scoring``), worked out from the version's own evidence alone: the
latest tests made of it, the latest checks and graders' sheets made of it, and
the real share of its own latest real run. A real share is never carried over
from another version: a version never run for real has none, counts 0 there as
the credit counts it, and is shown "not run". Whether it is ready is decided as
this Episode's report decides it (``final_to_parent.ready``): a real go of that
very version was made and no heavy test of it fails.

**Which is best.** Versions stand in four tiers, whatever their scores: a
version that is ready; then one that had a real run that did not fail; then one
never run; last one whose every real run failed. A version whose run failed
outright was once handed on over a version that ran, because a longer try of
the one that ran read lower than its first go. Within a tier the higher score
comes first, and of equal scores the version made last, so a change that
loses nothing is what is handed on. So a version
judged on less evidence is compared with one judged on more by the same score,
in which what it lacks counts nothing (tests not made, checks not made, no real
run), and a version whose running was seen and held up is never put below one
nobody ran. Once the design has made a check, the checks of a version count
only when they were made on the made-up inputs of that latest check: a version
checked on older inputs, or before any, ranks below the versions checked on
them (ready or not, as above), since its score rests on checks the others had
to pass and it did not. Two versions of which only one ran are said to be higher or lower
than each other by what was learned of both without a real run, so a change is
not said to be lower only because nobody has run it yet. The credit is the best
version's score, and the folder its parent is handed is the best version.
"""

from __future__ import annotations

import hashlib
import json
from typing import Any, Mapping, Sequence

from gpal.episodic_workflow.episode_support.folder_tests import CRITERIA, LEVELS
from gpal.episodic_workflow.episode_support.version_tree import best, line_of, made_from

from .credit import scoring

# What evidence keeps of each prebuilt test: enough for the report's notion of ready to be read again, and no more.
TEST_PARTS = ("level", "made", "kept", "share", "by_file")
# When the tree holds more versions than this, the block keeps those the next choice turns on and counts the rest.
SHOWN_WHOLE = 12
# The most characters of what changed one line shows.
CHANGED_SHOWN = 40
# How a real run ended, in the block's words: by its own stop rule, or at the bound a try set for it, in seconds or in
# goes.
ENDED_SHORT = {"yield_stop": "own stop", "time_given": "at its seconds bound", "goes_given": "at its goes bound", None: "not ended"}

# The piece of an answer that names the version a step works from.
VERSION = "version"
# Where what was given holds the tree the run began with and the version the folder held then.
VERSIONS_AT_START, WORKING_AT_START = "versions_at_start", "working_at_start"
# Where a go's outcome holds: the version it worked on (and left its evidence on), the version its change built on,
# the version saved by its change, the version saved of the folder as the design began, the move to a version named,
# a version named that is not there, and the real runs of the folder a record held, tied to their versions.
ON_VERSION, BASE, SAVED, BEGAN, MOVED, NO_SUCH_VERSION, TIED = (
    "on_version",
    "base",
    "saved",
    "began",
    "moved",
    "no_such_version",
    "tied",
)
# Where the summary holds the tree, the version worked from, the best, the latest change saved, what the report reads
# of the best version, and the name of the made-up inputs of the latest check (None before any).
VERSIONS, WORKING, BEST, LAST_CHANGE, HANDED, CHECKED_ON = "versions", "working", "best", "last_change", "handed", "checked_on"
# The summary's own keys for the versions, none of which is shown to the model as JSON.
SUMMARY_KEYS = (VERSIONS, WORKING, BEST, LAST_CHANGE, HANDED, CHECKED_ON, NO_SUCH_VERSION)
# Where, inside the folder's store, the files of the version a try runs are put for the reading of that run.
UNDER_TRY = "under_try"


# --- the evidence a go's outcome gives a version -------------------------------------------------------------------


def made_up_key(made_up: Mapping[str, Any] | None) -> str | None:
    """A name for the made-up inputs of a check go, the same for the same inputs; None before any."""

    if not made_up:
        return None
    return hashlib.sha256(json.dumps(made_up, sort_keys=True, ensure_ascii=False, default=str).encode("utf-8")).hexdigest()[:16]


def _tests(results: Mapping[str, Any] | None) -> dict[str, dict[str, Any]]:
    return {name: {part: entry.get(part) for part in TEST_PARTS} for name, entry in (results or {}).items()}


def _load_problems(found: Mapping[str, Any]) -> dict[str, Any]:
    """Why a check found the folder does not load, in the check's own words, kept so the report can say it of this
    very version; nothing when it loaded."""

    seen = found.get("seen")
    problems = seen.get("load_problems") if isinstance(seen, Mapping) else None
    return {"seen": {"load_problems": list(problems)}} if problems else {}


def judged_evidence(outcome: Mapping[str, Any], made_up: Mapping[str, Any] | None) -> dict[str, Any] | None:
    """What a write, a patch or a check learned of the version it left: the tests a change triggered with the shares
    of their levels, and the checks, the graders' shares and what was measured, with the made-up inputs the checks
    were made on; None when the go judged nothing."""

    if "tests" not in outcome and "checks" not in outcome:
        return None
    evidence: dict[str, Any] = {"kind": "judged"}
    if "tests" in outcome:
        evidence["tests"] = {"levels": dict(outcome["tests"].get("levels") or {}), "results": _tests(outcome["tests"].get("results"))}
    if "checks" in outcome:
        measured = outcome.get("measured")
        evidence |= {
            "checks": {name: {"passed": found.get("passed") is True, **_load_problems(found)} for name, found in outcome["checks"].items()},
            "sheets": {
                element: {"share": sheet.get("share"), "failed": sheet.get("failed")}
                for element, sheet in (outcome.get("sheets") or {}).items()
            },
            "measured": dict(measured["seen"]["measured"]) if measured else None,
            "made_up": made_up_key(made_up),
        }
    return evidence


# What evidence of a real run keeps of what read_from_child took beside the reading: the run shown as it happened
# (real_go_shown), what it came to in a few words, and the go of this design that made it.
SHOWN_PARTS = ("shown", "words", "go")
# Who made a real run this designing Episode commissioned: code's real go of a new version, which runs the built folder
# until its own stop rule ends it, or its own try, the same run with a failsafe bound it set.
REAL_GO, TRY = "real_go", "try"
# Where the outcome of a go that commissioned a real run says which of the two it was.
SOURCE = "source"


def source_of(outcome: Mapping[str, Any]) -> str:
    """Which real run a go commissioned, REAL_GO or TRY, as its outcome says under SOURCE. An outcome recorded before
    outcomes said so is read by what the go did: a try is a go that chose to try, a real go rides on a write or a
    patch."""

    return outcome.get(SOURCE) or (TRY if outcome.get("did") == "try" else REAL_GO)


def reading_evidence(taken: Mapping[str, Any] | None, failed: str | None = None, source: str = TRY) -> dict[str, Any]:
    """What a real run of a version showed, from what read_from_child took of it: its goes, how it ended, its real
    share, the readings of the real tests and SHOWN_PARTS; or, when ``failed``, that it failed. "source" says which
    run this designing Episode commissioned it was, REAL_GO or TRY: the one read_from_child took when it took one, else
    ``source``."""

    evidence = {"kind": "real", "source": (taken or {}).get("source") or source}
    if failed is not None:
        return evidence | {"goes": None, "ended_by": "failed", "failed": failed, "real": None, "results": None}
    taken = taken or {}
    return evidence | {
        "goes": taken.get("goes"),
        "ended_by": taken.get("ended_by"),
        "failed": None,
        "real": (taken.get("levels") or {}).get("real"),
        "results": _tests(taken.get("results")),
        **{part: taken[part] for part in SHOWN_PARTS if part in taken},
    }


def try_evidence(outcome: Mapping[str, Any]) -> dict[str, Any] | None:
    """What a real run the go commissioned showed of the version it ran (a try's, or the real go of the version a
    change saved); None when the go made no run."""

    if "commissioned" not in outcome:
        return None
    came = outcome["commissioned"][0]
    return reading_evidence(came.get("taken"), came.get("failed"), source_of(outcome))


# Where a replay's outcome keeps its evidence (task_replay.REPLAYED): what the stop rule did under other settings on
# the recorded runs, which no score reads.
REPLAYED = "replayed"


def evidence_of(outcome: Mapping[str, Any], made_up: Mapping[str, Any] | None) -> list[dict[str, Any]]:
    """Every piece of evidence a go's outcome gives the version it worked on, with ``made_up`` the made-up inputs its
    checks were made on: what a change or a check judged, what a real run showed, and what a replay showed."""

    found = (judged_evidence(outcome, made_up), try_evidence(outcome), outcome.get(REPLAYED) if outcome.get("did") == "replay" else None)
    return [each for each in found if each is not None]


def tried_version(outcome: Mapping[str, Any]) -> int | None:
    """The version a go's evidence belongs to: for a go that commissioned a real run, the version read_from_child
    found the run ran; else (and for a run that failed) the version the go worked on, which is the version a change
    saved and gave its real go."""

    came = (outcome.get("commissioned") or [{}])[0]
    return (came.get("taken") or {}).get(VERSION, outcome.get(ON_VERSION))


# --- the tree as the summary holds it --------------------------------------------------------------------------------


def _node(saved: Mapping[str, Any], by: str) -> dict[str, Any]:
    """A version a go saved, as the tree holds it, its files by path."""

    return {
        "number": saved["version"],
        "id": saved["id"],
        "from": saved["from"],
        "changed": saved["changed"],
        "by": by,
        "run_hash": saved.get("run_hash"),
        "nested": dict(saved.get("nested") or {}),
        "files": dict.fromkeys(saved.get("files") or ()),
        "reached": [],
        "evidence": [],
    }


def _add(node: dict[str, Any], evidence: Mapping[str, Any]) -> None:
    if evidence not in node["evidence"]:
        node["evidence"].append(dict(evidence))


def grown(nodes: Sequence[Mapping[str, Any]], outcome: Mapping[str, Any], made_up: Mapping[str, Any] | None) -> list[dict[str, Any]]:
    """The tree after one go: the versions it saved added (or, for contents the tree held already, that they were
    reached again), and what it learned added to the evidence of the version it belongs to, each piece once."""

    grew = [{**node, "reached": list(node["reached"]), "evidence": list(node["evidence"])} for node in nodes]
    by_number = {node["number"]: node for node in grew}
    for saved in (outcome.get(BEGAN), outcome.get(SAVED)):
        if not saved or saved.get(VERSION) is None:
            continue
        number = saved[VERSION]
        if number not in by_number:
            by_number[number] = _node(saved, saved.get("by") or "")
            grew.append(by_number[number])
        elif not saved.get("new") and outcome.get(BASE) not in (None, number) and saved is outcome.get(SAVED):
            reach = {"from": outcome.get(BASE), "changed": saved["changed"], "by": saved.get("by") or ""}
            if reach not in by_number[number]["reached"]:
                by_number[number]["reached"].append(reach)
    target = by_number.get(tried_version(outcome))
    if target is not None:
        for evidence in evidence_of(outcome, made_up):
            _add(target, evidence)
    for each in outcome.get(TIED) or []:
        for number in each.get("versions") or ():
            if number in by_number:
                _add(by_number[number], each["evidence"])
    return sorted(grew, key=lambda node: node["number"])


def folded(given: Mapping[str, Any], outcomes: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """The tree after every go, from the tree the run began with: ``{"versions", "working", "credits",
    "last_change", "made_up"}``. "working" is the version worked from, "credits" the best version's score before the
    first go and after each (None while the tree is empty), "last_change" the latest change saved, ``{"from", "to",
    "new"}``, and "made_up" the made-up inputs of the latest check."""

    nodes = [dict(node) for node in given.get(VERSIONS_AT_START) or []]
    working = given.get(WORKING_AT_START)
    made_up = None
    last = None
    cache: dict = {}
    credits = [_best_credit(nodes, given, cache, made_up)]
    for outcome in outcomes:
        if outcome.get("did") == "check":
            made_up = outcome.get("made_up")
        nodes = grown(nodes, outcome, made_up)
        working = outcome.get(ON_VERSION, working)
        saved = outcome.get(SAVED)
        if saved and saved.get(VERSION) is not None:
            last = {"from": outcome.get(BASE), "to": saved[VERSION], "new": bool(saved.get("new"))}
        credits.append(_best_credit(nodes, given, cache, made_up))
    return {"versions": nodes, "working": working, "credits": credits, "last_change": last, "made_up": made_up}


# --- how a version stands -------------------------------------------------------------------------------------------


def _latest(evidence: list[dict[str, Any]], holds) -> dict[str, Any] | None:
    return next((entry for entry in reversed(evidence) if holds(entry)), None)


def _reading(evidence: list[dict[str, Any]]) -> dict[str, Any] | None:
    """The latest real run of the version whose real tests were read, as the report reads a real run."""

    found = _latest(evidence, lambda entry: entry.get("kind") == "real" and "results" in entry)
    if found is None:
        return None
    if found.get("failed"):
        return {"failed": found["failed"], "changes_since": 0, "levels": {"real": None}, "by_file": {}}
    return {
        "results": found["results"],
        "goes": found["goes"],
        "ended_by": found["ended_by"],
        "changes_since": 0,
        "levels": {"real": found["real"]},
    }


def _real_words(evidence: list[dict[str, Any]]) -> str:
    """What the real runs of the version did, in a few words: "not run" when none was made."""

    runs = [entry for entry in evidence if entry.get("kind") == "real"]
    if not runs:
        return "not run"
    last = runs[-1]
    if last.get("failed"):
        words = "run failed"
    else:
        goes = last.get("goes") or 0
        words = f"{goes} go{'es' * (goes != 1)}, {ENDED_SHORT.get(last.get('ended_by'), last.get('ended_by'))}"
    return words if len(runs) == 1 else f"{len(runs)} runs, last {words}"


def _ready(summary: dict[str, Any]) -> tuple[bool, str]:
    # Imported when called: the report's module imports the summary's, which imports this one.
    from .messages.final_to_parent import ready

    return ready(summary)


def standing(node: Mapping[str, Any], given: Mapping[str, Any]) -> dict[str, Any]:
    """How a version stands on its own evidence: ``{"judged_on", "score", "cheap", "scoring", "levels", "ready", "said",
    "ran", "ran_well", "failing", "real", "handed"}``. "judged_on" names the made-up inputs its latest checks were made on (None
    for none). "score" is what this Episode's credit gives it (None when nothing was learned of
    it) and "scoring" the whole scoring sheet; "cheap" the score with no real run counted; "levels" its own share of
    each level; "ready" and "said" what the report would say of it; "ran" whether any real run of it was made and
    "ran_well" whether one of them did not fail;
    "failing" how many of its tests fail (None when none was made); "real" what its real runs did, in words; and
    "handed" what the report reads of it."""

    evidence = list(node["evidence"])
    tested = _latest(evidence, lambda entry: "tests" in entry)
    judged = _latest(evidence, lambda entry: "checks" in entry)
    reading = _reading(evidence)
    shares = dict((tested or {}).get("tests", {}).get("levels") or {})
    levels = {level: shares.get(level) for level in (*LEVELS, CRITERIA)} | {"real": reading["levels"]["real"] if reading else None}
    measured = {"seen": {"measured": judged["measured"]}} if judged and judged.get("measured") else None
    sheets, checks = (judged or {}).get("sheets") or {}, (judged or {}).get("checks") or {}
    sheet = scoring(sheets, checks, dict(given), measured, levels)
    cheap = scoring(sheets, checks, dict(given), measured, {**levels, "real": None})
    learned = bool(tested or judged or reading)
    results = (tested or {}).get("tests", {}).get("results")
    handed = {
        "given": dict(given),
        "tests": {"results": results} if results is not None else None,
        "real_run": reading,
        "checks": checks,
        "files": {path: {"text": ""} for path in node["files"]},
        "levels": levels,
    }
    is_ready, said = _ready(handed)
    failing = None
    if results is not None or (reading and reading.get("results") is not None):
        every = {**(results or {}), **((reading or {}).get("results") or {})}
        failing = sum(
            1 for entry in every.values() if (entry.get("made") or entry.get("kept")) and entry.get("share") is not None and entry["share"] < 1.0
        )
    return {
        "judged_on": (judged or {}).get("made_up"),
        "score": float(sheet["credit"]) if learned else None,
        "cheap": float(cheap["credit"]) if learned else None,
        "scoring": sheet,
        "levels": levels,
        "ready": is_ready,
        "said": said,
        "ran": any(entry.get("kind") == "real" for entry in evidence),
        "ran_well": any(entry.get("kind") == "real" and not entry.get("failed") for entry in evidence),
        "failing": failing,
        "real": _real_words(evidence),
        "handed": handed,
    }


def tier(standing_of: Mapping[str, Any]) -> int:
    """The tier of a version by what its real runs showed, smallest first: ready (0); a real run that did not fail
    (1); never run (2); every real run failed (3)."""

    if standing_of["ready"]:
        return 0
    if standing_of["ran_well"]:
        return 1
    return 3 if standing_of["ran"] else 2


def judge(standing_of: Mapping[str, Any], number: int, checked_on: str | None = None):
    """The ranking of version ``number`` by how it stands, smallest first: its ``tier``; then, once a check has been
    made (``checked_on`` names its made-up inputs), a version checked on those inputs before one that was not; then
    the higher score, then the version made later; a version nothing was learned of after every other of its
    kind."""

    score = standing_of["score"]
    older = checked_on is not None and standing_of["judged_on"] != checked_on
    return (tier(standing_of), 1 if older else 0, 0 if score is not None else 1, -(score or 0.0), -number)


def standings(nodes: Sequence[Mapping[str, Any]], given: Mapping[str, Any], cache: dict | None = None) -> dict[int, dict[str, Any]]:
    """How every version stands. With ``cache``, a version whose evidence has not grown since is not worked out
    again."""

    stood = {}
    for node in nodes:
        key = (node["number"], len(node["evidence"]))
        if cache is not None and key in cache:
            stood[node["number"]] = cache[key]
            continue
        stood[node["number"]] = standing(node, given)
        if cache is not None:
            cache[key] = stood[node["number"]]
    return stood


def ranked(nodes: Sequence[Mapping[str, Any]], given: Mapping[str, Any], made_up: Mapping[str, Any] | None = None) -> list[int]:
    """The versions by number, best first, ``made_up`` the made-up inputs of the latest check (None before any)."""

    stood, checked_on = standings(nodes, given), made_up_key(made_up)
    return [node["number"] for node in sorted(nodes, key=lambda node: judge(stood[node["number"]], node["number"], checked_on))]


def best_version(
    nodes: Sequence[Mapping[str, Any]], given: Mapping[str, Any], cache: dict | None = None, made_up: Mapping[str, Any] | None = None
) -> int | None:
    """The number of the best-judged version, ``made_up`` the made-up inputs of the latest check (None before any);
    None for an empty tree."""

    stood, checked_on = standings(nodes, given, cache), made_up_key(made_up)
    found = best(list(nodes), lambda node: judge(stood[node["number"]], node["number"], checked_on))
    return found["number"] if found is not None else None


def _best_credit(nodes: Sequence[Mapping[str, Any]], given: Mapping[str, Any], cache: dict, made_up: Mapping[str, Any] | None) -> float | None:
    number = best_version(nodes, given, cache, made_up)
    if number is None:
        return None
    return float(standings([node for node in nodes if node["number"] == number], given, cache)[number]["scoring"]["credit"])


def judged_on(nodes: Sequence[Mapping[str, Any]], made_up: Mapping[str, Any] | None) -> list[int]:
    """The versions whose latest checks were made on other made-up inputs than ``made_up`` (or on none), so their
    scores and that of a version checked on ``made_up`` do not rest on the same checks; checking one out and checking
    it again makes them alike."""

    key = made_up_key(made_up)
    found = []
    for node in nodes:
        judged = _latest(list(node["evidence"]), lambda entry: "checks" in entry)
        if key is not None and (judged is None or judged.get("made_up") != key):
            found.append(node["number"])
    return found


# --- the block its model is shown -----------------------------------------------------------------------------------


def score_words(score: float | None) -> str:
    if score is None:
        return "not judged"
    return f"{score:,.0f}" if score >= 100 else f"{score:.3g}"


def _alike(mine: Mapping[str, Any], theirs: Mapping[str, Any]) -> tuple[float | None, float | None, bool]:
    """The two scores to compare: the whole scores when both versions ran or neither did, else those with no real run
    counted, and whether it is those."""

    if mine["ran"] == theirs["ran"]:
        return mine["score"], theirs["score"], False
    return mine["cheap"], theirs["cheap"], True


def _compared(mine: Mapping[str, Any], theirs: Mapping[str, Any]) -> str:
    one, other, _ = _alike(mine, theirs)
    if one is None or other is None:
        return "not judged"
    return "higher" if one > other else "lower" if one < other else "same"


def _tried_from(nodes: Sequence[Mapping[str, Any]], stood: Mapping[int, dict[str, Any]], number: int) -> str:
    made = made_from(list(nodes), number)
    if not made:
        return "nothing yet"
    return ", ".join(f"{node['number']} ({_compared(stood[node['number']], stood[number])})" for node in made)


def _shown_numbers(nodes: Sequence[Mapping[str, Any]], best_number: int | None, working: int | None) -> list[int]:
    """The versions the block shows: every one when there are few; else the best, the one worked from, those made
    from either, and the line of versions leading to each."""

    if len(nodes) <= SHOWN_WHOLE:
        return [node["number"] for node in nodes]
    keep: set[int] = set()
    for number in (best_number, working):
        if number is None:
            continue
        keep |= set(line_of(list(nodes), number)) | {node["number"] for node in made_from(list(nodes), number)}
    return sorted(keep)


def _cut(text: str, most: int) -> str:
    return text if len(text) <= most else text[: most - 3] + "..."


def _fell(stood: Mapping[int, dict[str, Any]], last: Mapping[str, Any]) -> str | None:
    """The line saying the latest change scored lower than the version it was made from; None when it did not."""

    if last.get("from") not in stood:
        return None
    one, other, cheap = _alike(stood[last["to"]], stood[last["from"]])
    if one is None or other is None or one >= other:
        return None
    how = ", counting only what was learned without a real run," if cheap else ""
    return (
        f"Your last change made version {last['to']} from version {last['from']}, and{how} the score fell from "
        f"{score_words(other)} to {score_words(one)}."
    )


def block(
    nodes: Sequence[Mapping[str, Any]],
    given: Mapping[str, Any],
    working: int | None,
    last: Mapping[str, Any] | None = None,
    no_such: Any = None,
    made_up: Mapping[str, Any] | None = None,
) -> str:
    """The versions of the folder as its model is shown them: one line a version (the version it was made from, what
    changed, how many tests fail, what its real runs did, its score, and which is ready, which best and which worked
    from); which version it works from and what was tried from it and from the version it was made from; when
    ``last`` (``{"from", "to", "new"}``, the latest change saved, still worked from) scored lower than where it
    started, or gave the files of a version made before, a line that says so; when the last answer named ``no_such``,
    a version that is not there, a line that says so. ``made_up`` are the made-up inputs of the latest check: a version
    checked on others is marked so, and one line says what that does to its rank."""

    lines = ["VERSIONS OF THE FOLDER"]
    by_number = {node["number"]: node for node in nodes}
    if not nodes:
        lines.append("none yet: the first change saved is version 1.")
    else:
        stood, checked_on = standings(nodes, given), made_up_key(made_up)
        best_number = best_version(nodes, given, made_up=made_up)
        numbers = _shown_numbers(nodes, best_number, working)
        older = {number for number in numbers if checked_on is not None and stood[number]["judged_on"] != checked_on}
        rows = [("v", "from", "what changed", "tests", "real go", "score", "")]
        for number in numbers:
            node, mine = by_number[number], stood[number]
            marks = [
                *(["ready"] * mine["ready"]),
                *(["older checks"] * (number in older)),
                *(["best"] * (number == best_number)),
                *(["working from"] * (number == working)),
            ]
            rows.append(
                (
                    str(number),
                    str(node["from"]) if node["from"] is not None else "-",
                    _cut(node["changed"]["said"], CHANGED_SHOWN),
                    "not made" if mine["failing"] is None else f"{mine['failing']} fail",
                    mine["real"],
                    score_words(mine["score"]),
                    ", ".join(marks),
                )
            )
        widths = [max(len(row[column]) for row in rows) for column in range(len(rows[0]))]
        lines += ["  ".join(cell.ljust(width) for cell, width in zip(row, widths)).rstrip() for row in rows]
        if len(numbers) < len(nodes):
            lines.append(f"{len(nodes) - len(numbers)} other versions are not shown.")
        if older:
            lines.append("A version marked older checks was not checked on the made-up inputs of your latest check, so it ranks below those that were.")
        if working is not None and working in by_number:
            lines.append(f"You are working from version {working}. From version {working} you tried: {_tried_from(nodes, stood, working)}.")
            parent = by_number[working]["from"]
            if parent is not None and parent in by_number:
                lines.append(f"From version {parent}, which it was made from, you tried: {_tried_from(nodes, stood, parent)}.")
        # Said while the version the change made is the one worked from; a move away from it has answered it.
        if last is not None and last.get("to") in by_number and last["to"] == working:
            if not last.get("new"):
                lines.append(f"Your last change gave the files of version {last['to']} again.")
            else:
                fell = _fell(stood, last)
                if fell is not None:
                    lines.append(fell)
    if no_such is not None:
        there = f"the versions are 1 to {max(by_number)}" if by_number else "there is no version yet"
        on = f"version {working}, the one you work from" if working is not None else "the folder as it stood"
        lines.append(
            f'Your last answer named "{VERSION}": {json.dumps(no_such, ensure_ascii=False)}, which is no version, so the step '
            f"was made on {on}; {there}."
        )
    return "\n".join(lines)
