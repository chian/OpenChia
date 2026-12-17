"""Where the design of one child Episode folder stands, as the next choice needs it.

The folder is shown as the last go left it, read from the record and not from
the disk: a write's or patch's outcome keeps what it wrote, changed or removed,
and which of the folder's parts load as it left them. A go that is made
again after its run was cut off then shows the model exactly what the cut-off
attempt showed, even when that attempt had already written a file, so
the answer the model gave is taken from the record and never asked for twice.
Before the first go the folder is what the run starts from: the folder being
revised, or nothing.

Every change is checked by code and judged by the graders as soon as it is
made, so the checks and the graders' sheets most recently made are always of
the folder as the last go left it, and the next go shows them with the scoring
sheet that combines them. The made-up inputs of the most recent check go are
kept, because code checks every later change again with them.

What was tried is kept as a list of things, not of goes: one entry for each
distinct thing (a step with its target: the file written or patched, the file
and lines read, the pattern searched for, the examples a lookup brought back),
with how many times it was tried, the credit those goes added, what came of
the latest try and, for a read, a search or a lookup, what that latest try
returned. A thing tried again raises its count and never adds an entry, and a
read that found nothing stays said to have found nothing for the rest of the
run. Beside it, for each kind of step, how many goes went to it and what they
added. A history cut to the last few goes lets a step be made again as soon as
it drops out of view; this list shows the whole run, and what each kind of
effort has come to. The order of the goes and the raw outputs stay in the
record.

The prebuilt tests are made after every change too: what they returned most
recently is kept whole, since the next change hands its results back so that
only what that change triggers is made again. What the latest real run of the
folder showed (a try) is kept with how many changes were made to the folder
since, since its share stays a column of the credit until another real run is
made. The criteria share the tests returned after the latest change (how far
the folder meets what its request hands over and how far its report tells
apart what its parent must choose between) is kept beside the levels, since
it is the column of the credit that a fixed fraction is kept for. The scoring sheet is worked out here from all of these, so a try, which
judges nothing again, moves the credit too.

Every change is a version of the folder (``versions``): the tree the run began
with, read once from beside the folder, grows by what each go saved and
learned. The files are those of the version worked from, the one the latest go
worked on, so a step that named an earlier version moves the files to it. The
levels are that version's own. The scoring sheet, and so the credit, is the
best-judged version's, and the report reads that version (under "handed"),
since it is the folder its parent is handed.

What a refused request carried is left out only of what the model is shown:
the summary keeps every file, check and made-up input whole, since code reads
them (the next change is seen against the files as they stand, and checked on
those inputs), and says which go brought each, so the task can tell what a go
left out had added.
"""

from __future__ import annotations

import json
from pathlib import Path

from gpal.episodic_workflow.episode_support.example_lookup import TEXTS
from gpal.episodic_workflow.episode_support.folder_tests import CRITERIA, LEVELS
from episode_runtime.episode_folder import PARTS, problems

from ..credit import scoring
from ..versions import (
    BEST,
    CHECKED_ON,
    HANDED,
    LAST_CHANGE,
    MOVED,
    NO_SUCH_VERSION,
    VERSIONS,
    WORKING,
    best_version,
    folded,
    made_up_key,
    standings,
)
from .internal_summary_parts import kept


def source_folder(given: dict) -> Path | None:
    """The folder a revision starts from: "revise" as a path, or else as a name inside the directory; None when
    this is no revision."""

    if "revise" not in given:
        return None
    as_path = Path(given["revise"])
    return (as_path if as_path.is_dir() else Path(given["directory"]) / given["revise"]).resolve()


def contents(folder: Path) -> dict[str, str]:
    """Each file under the folder by its path inside it, with its text; Python's bytecode caches are not the folder's."""

    if not folder.is_dir():
        return {}
    return {
        path.relative_to(folder).as_posix(): path.read_text(encoding="utf-8", errors="replace")
        for path in sorted(folder.rglob("*"))
        if path.is_file() and "__pycache__" not in path.parts
    }


def part_loads(folder: Path, held: dict[str, str]) -> dict[str, bool]:
    """Each part of the folder that is there, or that a problem names, and whether it loads.

    ``held`` is what the folder holds, as ``contents`` reads it. ``problems``
    begins each sentence about a file with the folder's name and that file, so
    a part loads when it is there and no sentence begins with it; a part that is
    not there and that nothing names is optional and left out. ``problems``
    releases what it loaded.
    """

    sentences = problems(folder) if folder.is_dir() else []
    loads = {}
    for file in PARTS:
        named = any(sentence.startswith(f"{folder.name}/{file}") for sentence in sentences)
        if file in held or named:
            loads[file] = file in held and not named
    return loads


def _start(given: dict) -> tuple[dict[str, str], dict[str, bool]]:
    """The folder before the first go, and which of its parts load: the folder being revised, or nothing.

    The folder being revised belongs to an Episode that has run, and this one
    does not change it.
    """

    source = source_folder(given)
    if source is None or not source.is_dir():
        return {}, {}
    held = contents(source)
    return held, part_loads(source, held)


# The kinds of step a go may be, in the order the lines of what each kind added name them; "nothing" is a go whose
# answer could not be used or whose ask was refused in front of the model service.
KINDS = ("write", "patch", "read", "search", "lookup", "check", "try", "replay", "nothing")
# The kinds whose goes can move the credit, so each of their entries says what its goes added.
MOVES_CREDIT = ("write", "patch", "check", "try")
# Where the outcome of a copy, which changes the folder as a write does and is kept as one, names the library file
# it copied.
COPIED_FROM = "copied_from"
# Where a read or a search looked, in words.
PLACES = {"folder": "in the folder", "working_folder": "in the working folder", "examples": "among the examples"}


def bound_words(bound: dict | None) -> str:
    """The failsafe bound a try set, in words: "1 go", "600 seconds", or both joined by "or"."""

    bound = bound or {}
    said = []
    if bound.get("goes") is not None:
        said.append(f"{bound['goes']} go{'es' * (bound['goes'] != 1)}")
    if bound.get("seconds") is not None:
        said.append(f"{bound['seconds']:g} seconds")
    return " or ".join(said)


def _try_came(outcome: dict) -> str:
    """What came of a try, in a few words: the bound it set, and why, then how its run went. A try an old record
    holds was given only seconds, kept as "seconds"."""

    if "not_tried" in outcome:
        return "not made: the folder does not load (what the tests found says where)"
    bound = outcome.get("bound") or ({"seconds": outcome["seconds"]} if "seconds" in outcome else None)
    set_at = f"bounded at {bound_words(bound)}" + (f" ({outcome['why']})" if outcome.get("why") else "") + "; " if bound else ""
    came = (outcome.get("commissioned") or [{}])[0]
    if "failed" in came:
        return f"{set_at}the run failed"
    taken = came.get("taken") or {}
    return f"{set_at}the run made {taken.get('goes')} goes and ended {ENDED.get(taken.get('ended_by'), 'as it did')}"


# The longest the reason no real go was made of a change's version is said in the list of what was tried.
NO_REAL_GO_SHOWN = 120


def _real_go_came(outcome: dict) -> str:
    """What the real go of the version a change saved came to, in a few words: what read_from_child kept of it, that
    it failed, or why none was made (task_real_go); nothing for a change that saved no version."""

    if "commissioned" in outcome:
        came = outcome["commissioned"][0]
        if "failed" in came:
            return f"; its real go failed: {came['failed'][:NO_REAL_GO_SHOWN]}"
        return f"; its real go: {(came.get('taken') or {}).get('words') or 'made'}"
    why = outcome.get("no_real_go")
    # Its first words say why; what follows them (the parts missing, say) the checklist shows.
    return f"; no real go: {why.split(':', 1)[0][:NO_REAL_GO_SHOWN]}" if why else ""


def _read_thing(outcome: dict) -> tuple[tuple, str]:
    """A read as a thing tried: the place and the file, whatever lines of it were asked for, and the same in words.
    A file read in parts is one thing read several times: keyed by its lines too, each part was its own thing tried
    "once", and a designing Episode read around one line of its own file 26 times with the list never saying so."""

    file = outcome["file"]
    place = "" if Path(file).is_absolute() else outcome["where"]
    return ("read", place, file), f"read {file}{' ' + PLACES[place] if place else ''}"


def _lines_read(read: dict) -> tuple[int, int]:
    """The first and the last line a read that found its file brought back."""

    first = read["first_line"]
    return first, first + max(len(read["text"].splitlines()), 1) - 1


def _part_read(parts: list[dict], outcome: dict, number: int) -> tuple[list[dict], dict]:
    """The parts of a file whose lines are kept, after a read that found it, and the part that holds the lines this
    read asked for: a part already kept that holds them all stands for it, as the latest read; else the read is a
    part of its own, and the parts whose lines it holds give way to it. So lines read stay until the file changes,
    and no line is kept twice for being asked for again."""

    first, last = _lines_read(outcome["read"])
    holding = next((part for part in parts if part["first"] <= first and last <= part["last"]), None)
    if holding is not None:
        return [part for part in parts if part is not holding] + [holding | {"go": number}], holding | {"go": number}
    part = {"go": number, "first": first, "last": last, "lines": f"lines {first} to {last}", "returned": {"did": "read", "read": outcome["read"]}}
    return [kept for kept in parts if not (first <= kept["first"] and kept["last"] <= last)] + [part], part


def _thing(outcome: dict) -> tuple[tuple, str]:
    """What a go tried, as a key that is the same whenever the same thing is tried again, and in words."""

    did = outcome.get("did", "nothing")
    if did == "write" and COPIED_FROM in outcome:
        return (did, outcome["file"]), f"copy of the library's {outcome[COPIED_FROM]} as {outcome['file']}"
    if did in ("write", "patch"):
        return (did, outcome["file"]), f"{did} {outcome['file']}"
    if did == "read":
        return _read_thing(outcome)
    if did == "search":
        named = f", in files named {outcome['name']}" if outcome.get("name") else ""
        return (did, outcome["where"], outcome["pattern"], outcome.get("name")), f"search {outcome['pattern']!r} {PLACES[outcome['where']]}{named}"
    if did == "lookup":
        names = tuple(example["name"] for example in outcome["found"]["examples"])
        lessons = len(outcome["found"].get("lessons", ()))
        return (did, names, outcome["about"]), f"lookup that brought back {', '.join(names) or 'no example'}" + (f" and {lessons} lesson{'s' * (lessons != 1)}" if lessons else "")
    if did in ("check", "try"):
        return (did,), did
    if did == "replay":
        settings = json.dumps(outcome["settings"], ensure_ascii=False, sort_keys=True)
        return (did, settings), f"replay under {settings}"
    if REFUSED in outcome:
        return (did, REFUSED), "asks refused in front of the model service"
    return (did, "rejected"), "answers that could not be used"


def lines(count: int) -> str:
    return "1 line" if count == 1 else f"{count} lines"


def _search_came(found: dict) -> str:
    if found.get("error"):
        return f"it failed: {found['error']}"
    if found.get("unfinished"):
        return (
            f"the search did not finish, so {lines(found['count'])} is only a lower bound; "
            f"the tool said: {json.dumps(found['unfinished'], ensure_ascii=False)}"
        )
    if not found["count"]:
        return "nothing found"
    matches = found["matches"]
    files = len({match["path"] for match in matches})
    if not matches:
        return f"{lines(found['count'])}, none of them returned"
    if found["count"] > len(matches):
        return f"{lines(found['count'])}, the first {len(matches)} of them returned, in {files} files"
    return f"{lines(found['count'])} in {files} file{'s' * (files != 1)}"


def _came(outcome: dict, tests: str) -> str:
    """What came of one go, in a few words: of a write or a patch, whether it went through and what its tests show;
    of a read, whether the file was found and how many lines; of a search, how many lines in how many files; of a
    lookup, what it was asked about and how many files of the example it ranked first it brought whole; of a check,
    how many checks passed; of a try, how its run ended."""

    did = outcome.get("did", "nothing")
    if did in ("write", "patch"):
        if outcome.get("error"):
            return f"it did not go through ({outcome['error']})"
        if COPIED_FROM in outcome and not outcome.get("wrote") and outcome.get("kept"):
            return f"the folder already held {', '.join(outcome['kept'])}, kept as it is; a patch or a write changes a copy"
        return "it changed nothing" if not outcome.get("wrote") else (tests + _real_go_came(outcome)).removeprefix("; ")
    if did == "read":
        read = outcome["read"]
        if not read["found"]:
            return f"not found: {read['error']}" if read.get("error") else "not found"
        of = f" of {read['lines_in_file']}" if read.get("lines_in_file") else ""
        first, last = _lines_read(read)
        return f"found, lines {first} to {last}{of}"
    if did == "search":
        return _search_came(outcome["found"])
    if did == "lookup":
        found = outcome["found"]
        if not found["examples"]:
            return f"asked about {outcome['about']!r}; {found['said']}"
        first = found["examples"][0]
        brought = len(first.get(TEXTS, {}))
        files = f"{brought} file{'s' * (brought != 1)} of {first['name']} brought whole"
        return f"asked about {outcome['about']!r}" + (f"; {files}" if brought else "")
    if did == "check":
        return (outcome.get("checked") or "").split("\n")[0].rstrip(".")
    if did == "try":
        return _try_came(outcome) + tests
    if did == "replay":
        return outcome["came"]
    if REFUSED in outcome:
        return ""
    return (outcome.get("rejected") or {}).get("why") or ""


def _returned(outcome: dict) -> dict | None:
    """What a read, a search or a lookup returned that is worth showing again: the lines a read found, the lines a
    search found, the examples a lookup brought back; None when there is nothing to show (a read that failed, a
    search that found nothing, a lookup that brought nothing back). The lines read of a file of the folder, or of an
    example's file like a part, are kept here too, though the model is shown them with that part, whole and with the
    lines' numbers (internal_summary_parts), and not again among what the other reads returned."""

    did = outcome.get("did")
    if did == "read" and outcome["read"]["found"]:
        return {"did": did, "read": outcome["read"]}
    if did == "search" and outcome["found"]["matches"]:
        return {"did": did, "found": outcome["found"]}
    if did == "lookup" and (outcome["found"]["examples"] or outcome["found"].get("lessons")):
        return {"did": did, "about": outcome["about"], "found": outcome["found"]}
    if did == "replay":
        return {"did": did, "text": outcome["text"]}
    return None


# How a real run of the folder ended, in words: by its own stop rule, or by the failsafe bound a try set, in seconds
# or in goes, after which the runner ends it between goes.
ENDED = {
    "yield_stop": "by its own stop rule",
    "time_given": "at the bound in seconds the try set",
    "goes_given": "at the bound in goes the try set",
}


def _met(results: dict) -> dict[str, bool]:
    """Each test that was made or kept and has a share, by name: whether it is met."""

    return {
        name: entry["share"] >= 1.0
        for name, entry in results.items()
        if (entry.get("made") or entry.get("kept")) and entry.get("share") is not None
    }


def _tests_of(outcome: dict) -> dict[str, bool]:
    """The tests a go made, by name, with whether each is met: those a change triggered, or those of a real run."""

    if "tests" in outcome:
        return _met(outcome["tests"].get("results") or {})
    taken = (outcome.get("commissioned") or [{}])[0].get("taken") or {}
    return _met(taken.get("results") or {}) if outcome.get("did") == "try" else {}


def _tests_said(now: dict[str, bool], before: dict[str, bool]) -> str:
    """What a go's tests show that those before it did not: the first time, how many are met and which fail; after
    that, the tests newly met and newly failing, by name, and those that still fail."""

    if not now:
        return ""
    failing = sorted(name for name, met in now.items() if not met)
    if not before:
        return f"; tests met {len(now) - len(failing)} of {len(now)}" + (f", failing: {', '.join(failing)}" if failing else "")
    met = sorted(name for name, is_met in now.items() if is_met and before.get(name) is not True)
    fell = sorted(name for name, is_met in now.items() if not is_met and before.get(name) is not False)
    still = sorted(name for name in failing if name not in fell)
    said = [f"newly met: {', '.join(met)}"] * bool(met) + [f"newly failing: {', '.join(fell)}"] * bool(fell)
    said = said or ["the tests show what they showed"]
    return "; " + "; ".join(said + [f"still failing: {', '.join(still)}"] * bool(still))


def _credits(given: dict, outcomes: list[dict]) -> list[float]:
    """The credit before the first go, then after each go: what the scoring sheet gives for the checks, the sheets,
    the tests and the real run as they stood then, the same reading the summary's own scoring makes at the end."""

    checked: dict = {}
    tested: dict = {}
    real = None

    def now() -> float:
        levels = {level: {**tested, "real": real}.get(level) for level in (*LEVELS, CRITERIA)}
        return float(scoring(checked.get("sheets", {}), checked.get("checks", {}), given, checked.get("measured"), levels)["credit"])

    credits = [now()]
    for outcome in outcomes:
        moved = False
        if "checks" in outcome:
            checked, moved = outcome, True
        if "tests" in outcome:
            tested, moved = outcome["tests"]["levels"], True
        if "commissioned" in outcome:
            came = outcome["commissioned"][0]
            real, moved = (None if "failed" in came else came["taken"]["levels"]["real"]), True
        credits.append(now() if moved else credits[-1])
    return credits


def _tried(given: dict, outcomes: list[dict], best: list | None = None) -> tuple[list[dict], list[dict]]:
    """What was tried: one entry for each distinct thing, the latest tried last, each with its words, its kind, how
    many times it was tried, what those goes added in all, its latest go, what came of that go and what that go
    returned worth showing again (None when nothing), and for a file read, under "parts", the lines kept of it, each
    part once; and, for each kind of step tried, how many goes went to it and what they added in all. What a go added
    is what the credit rose by: the best version's score once there is a version (``best``, before the first go and
    after each, None while there is none), and before that the scoring sheet of what had been judged."""

    credits = [own if own is not None else then for own, then in zip(best or [], _credits(given, outcomes))] or _credits(given, outcomes)
    things: dict[tuple, dict] = {}
    kinds = {kind: {"kind": kind, "goes": 0, "added": 0.0} for kind in KINDS}
    standing: dict[str, bool] = {}
    for number, outcome in enumerate(outcomes, start=1):
        made = _tests_of(outcome)
        tests = _tests_said(made, {name: standing[name] for name in made if name in standing} if standing else {})
        standing |= made
        added = credits[number] - credits[number - 1]
        key, words = _thing(outcome)
        entry = things.pop(key, None) or {"tried": words, "kind": key[0], "times": 0, "added": 0.0}
        entry |= {"times": entry["times"] + 1, "added": entry["added"] + added, "go": number}
        entry |= {"came": _came(outcome, tests), "returned": _returned(outcome)}
        if key[0] == "read" and entry["returned"] is not None:
            entry["parts"], part = _part_read(entry.get("parts", []), outcome, number)
            entry["returned"] = part["returned"]
        things[key] = entry
        if key[0] in ("write", "patch") and outcome.get("wrote"):
            # The lines read of a file of the folder are those of the file as it was: once it is written again they
            # are no longer its lines, and their numbers no longer its numbers.
            read = things.get(("read", "folder", outcome["file"]))
            if read is not None and read.get("parts"):
                read |= {"parts": [], "returned": None, "came": f"{read['came']}; the file has changed since, and the lines read then are no longer shown"}
        kinds[key[0]]["goes"] += 1
        kinds[key[0]]["added"] += added
    return list(things.values()), [kind for kind in kinds.values() if kind["goes"]]


# Where an outcome says a request was refused in front of the model service for what its text held, and the goes
# whose content is left out of what the model is shown from then on.
REFUSED, LEFT_OUT_GOES = "refused", "left_out_goes"
# Where the summary lists the goes whose own ask was refused so (they added nothing to what is shown), which go
# brought each part of what is shown, and the number of the go to be made next.
REFUSED_GOES, BROUGHT_BY, THIS_GO = "refused_goes", "brought_by", "this_go"
# Where the summary says the latest go's own ask was refused, and why.
LAST_REFUSED = "last_refused"


def _latest(outcomes: list[dict], holds) -> tuple[int, dict] | tuple[None, None]:
    """The latest go whose outcome ``holds``, by its number from 1, with that outcome."""

    found = [(number, outcome) for number, outcome in enumerate(outcomes, start=1) if holds(outcome)]
    return found[-1] if found else (None, None)


def _real_run(outcomes: list[dict]) -> tuple[int | None, dict | None]:
    """The latest real run of the folder, by the go that made it (a try, or the real go of the version a change
    saved): what read_from_child took of it (or how it failed) and how many goes changed the folder since; (None,
    None) before any."""

    go, tried = _latest(outcomes, lambda outcome: "commissioned" in outcome)
    if tried is None:
        return None, None
    came = tried["commissioned"][0]
    if "failed" in came:
        taken = {"failed": came["failed"], "levels": {"real": None}, "by_file": {}}
    else:
        taken = came["taken"]
    since = sum(1 for outcome in outcomes[go:] if outcome.get("wrote"))
    return go, {"go": go, **taken, "changes_since": since}


def internal_summary(given: dict, outcomes: list[dict]) -> dict:
    """What it was given; every file of the folder as the last go left it, by its path inside the folder, with its
    text (None for a part that is missing) and, for each of the folder's parts, whether it loads (None for any other
    file); the checks most recently made, by a check go or right after a change, with what passes_on_what_matters
    measured then (None before a check go gave commands), and the graders' sheets made at the same time, by element
    (empty before any); what the prebuilt tests returned after the latest change and what the latest real run showed
    (each None before any), and the share of each level of them with the criteria share beside them; the scoring
    sheet that combines the sheets, the checks, what was measured, the levels and the criteria share; the made-up
    inputs of the most recent check
    go, or None before any; what was tried, one entry for each distinct thing, and what each kind of step added
    (see _tried); and, when the last go's answer from the model could not be used, what the model gave and why
    it was refused, so the next choice can see it, or, when the last go's own ask was refused in front of the model
    service, why; and what internal_summary_parts.kept keeps of the parts: the part open at the next go, what was read
    of the example Episodes, the goes whose read is shown otherwise than among what the reads returned, and an
    "open" given that named no part.

    For the task to leave out what a refused request carried, it also holds the
    number of the go to be made next, the goes any outcome left out, the goes
    whose own ask was refused, and which go brought each file's text as it
    stands (0 for the folder the run starts from), the checks and sheets, the
    made-up inputs, the tests and the real run; each thing tried names its
    latest go, which brought what it returned.
    """

    held, loads = _start(given)
    file_goes = dict.fromkeys(held, 0)
    for number, outcome in enumerate(outcomes, start=1):
        # A step that named another version first moves the files to it, then its own change is seen against them.
        for changed in (outcome.get(MOVED), outcome):
            if not changed or "wrote" not in changed:
                continue
            for path, text in changed["wrote"].items():
                if text is None:
                    held.pop(path, None)
                    file_goes.pop(path, None)
                else:
                    held[path] = text
                    file_goes[path] = number
            loads = changed["loads"]
    files = {path: {"loads": loads.get(path), "text": text} for path, text in sorted(held.items())}
    files |= {file: {"loads": False, "text": None} for file in loads if file not in held}
    checked_go, checked = _latest(outcomes, lambda outcome: "checks" in outcome)
    check_go, check = _latest(outcomes, lambda outcome: outcome.get("did") == "check")
    tests_go, tested = _latest(outcomes, lambda outcome: "tests" in outcome)
    real_go, real_run = _real_run(outcomes)
    last = outcomes[-1] if outcomes else {}
    tree = folded(given, outcomes)
    tried, kinds = _tried(given, outcomes, tree["credits"])
    checks = checked["checks"] if checked else {}
    sheets = checked["sheets"] if checked else {}
    measured = checked.get("measured") if checked else None
    found = {**(tested["tests"]["levels"] if tested else {}), "real": real_run["levels"]["real"] if real_run else None}
    levels = {level: found.get(level) for level in (*LEVELS, CRITERIA)}
    sheet = scoring(sheets, checks, given, measured, levels)
    stood = standings(tree["versions"], given)
    best = best_version(tree["versions"], given, made_up=tree["made_up"])
    if best is not None:
        sheet = stood[best]["scoring"]
    if tree["working"] in stood:
        levels = stood[tree["working"]]["levels"]
    return {
        "given": given,
        "files": files,
        "checks": checks,
        "sheets": sheets,
        "scoring": sheet,
        "measured": measured,
        "tests": tested["tests"] if tested else None,
        "real_run": real_run,
        "levels": levels,
        "made_up": check["made_up"] if check else None,
        "tried": tried,
        "kinds": kinds,
        "rejected": last.get("rejected") if last.get("did") == "nothing" else None,
        LAST_REFUSED: last.get(REFUSED) if last.get("did") == "nothing" else None,
        THIS_GO: len(outcomes) + 1,
        LEFT_OUT_GOES: sorted({go for outcome in outcomes for go in outcome.get(LEFT_OUT_GOES, ())}),
        REFUSED_GOES: [
            number for number, outcome in enumerate(outcomes, start=1) if outcome.get("did") == "nothing" and REFUSED in outcome
        ],
        BROUGHT_BY: {
            "files": file_goes,
            "checks": checked_go,
            "made_up": check_go,
            "tests": tests_go,
            "real_run": real_go,
        },
        **kept(outcomes),
        VERSIONS: tree["versions"],
        WORKING: tree["working"],
        BEST: best,
        LAST_CHANGE: tree["last_change"],
        HANDED: stood[best]["handed"] if best is not None else None,
        NO_SUCH_VERSION: last.get(NO_SUCH_VERSION),
        CHECKED_ON: made_up_key(tree["made_up"]),
    }

