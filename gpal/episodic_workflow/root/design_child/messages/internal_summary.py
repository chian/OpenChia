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

What a refused request carried is left out only of what the model is shown:
the summary keeps every file, check and made-up input whole, since code reads
them (the next change is seen against the files as they stand, and checked on
those inputs), and says which go brought each, so the task can tell what a go
left out had added.
"""

from __future__ import annotations

from pathlib import Path

from gpal.episodic_workflow.episode_support.file_tools import COUNTED_AT_MOST, LINES_AT_ONCE
from gpal.episodic_workflow.episode_support.folder_tests import CRITERIA, LEVELS
from method_loop.episode_folder import PARTS, problems

from ..credit import scoring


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
KINDS = ("write", "patch", "read", "search", "lookup", "check", "try", "nothing")
# The kinds whose goes can move the credit, so each of their entries says what its goes added.
MOVES_CREDIT = ("write", "patch", "check", "try")
# Where a read or a search looked, in words.
PLACES = {"folder": "in the folder", "working_folder": "in the working folder", "examples": "among the examples"}


def _try_came(outcome: dict) -> str:
    """What came of a try, in a few words."""

    if "not_tried" in outcome:
        return "not made: the folder does not load (what the tests found says where)"
    came = (outcome.get("commissioned") or [{}])[0]
    if "failed" in came:
        return f"given {outcome['seconds']:g} seconds; the run failed"
    taken = came.get("taken") or {}
    return f"given {outcome['seconds']:g} seconds; the run made {taken.get('goes')} goes and ended {ENDED.get(taken.get('ended_by'), 'as it did')}"


def _own_file(outcome: dict) -> bool:
    """Whether a read took a file of the folder being designed, which is shown whole on every go."""

    return outcome["where"] == "folder" and not Path(outcome["file"]).is_absolute()


def _read_thing(outcome: dict) -> tuple[tuple, str]:
    """A read as a thing tried: the place, the file and the lines asked for, and the same in words."""

    file, first, lines = outcome["file"], outcome["read"]["first_line"], outcome.get("lines")
    place = "" if Path(file).is_absolute() else outcome["where"]
    part = f", lines {first} to {first + lines - 1}" if lines and (first, lines) != (1, LINES_AT_ONCE) else ""
    part = part or (f", from line {first}" if first != 1 else "")
    return ("read", place, file, first, lines), f"read {file}{' ' + PLACES[place] if place else ''}{part}"


def _thing(outcome: dict) -> tuple[tuple, str]:
    """What a go tried, as a key that is the same whenever the same thing is tried again, and in words."""

    did = outcome.get("did", "nothing")
    if did in ("write", "patch"):
        return (did, outcome["file"]), f"{did} {outcome['file']}"
    if did == "read":
        return _read_thing(outcome)
    if did == "search":
        named = f", in files named {outcome['name']}" if outcome.get("name") else ""
        return (did, outcome["where"], outcome["pattern"], outcome.get("name")), f"search {outcome['pattern']!r} {PLACES[outcome['where']]}{named}"
    if did == "lookup":
        names = tuple(example["name"] for example in outcome["found"]["examples"])
        return (did, names), f"lookup that brought back {', '.join(names) or 'no example'}"
    if did in ("check", "try"):
        return (did,), did
    if REFUSED in outcome:
        return (did, REFUSED), "asks refused in front of the model service"
    return (did, "rejected"), "answers that could not be used"


def counted(count: int) -> str:
    """How many lines a search found, in words: a count the search tool stopped counting at is at least that."""

    return f"at least {count} lines" if count >= COUNTED_AT_MOST else lines(count)


def lines(count: int) -> str:
    return "1 line" if count == 1 else f"{count} lines"


def _search_came(found: dict) -> str:
    if found.get("error"):
        return f"it failed: {found['error']}"
    if not found["count"]:
        return "nothing found"
    matches = found["matches"]
    files = len({match["path"] for match in matches})
    if not matches:
        return f"{counted(found['count'])}, none of them returned"
    if found["count"] > len(matches):
        return f"{counted(found['count'])}, the first {len(matches)} of them returned, in {files} files"
    return f"{lines(found['count'])} in {files} file{'s' * (files != 1)}"


def _came(outcome: dict, tests: str) -> str:
    """What came of one go, in a few words: of a write or a patch, whether it went through and what its tests show;
    of a read, whether the file was found and how many lines; of a search, how many lines in how many files; of a
    lookup, what it was asked about; of a check, how many checks passed; of a try, how its run ended."""

    did = outcome.get("did", "nothing")
    if did in ("write", "patch"):
        if outcome.get("error"):
            return f"it did not go through ({outcome['error']})"
        return "it changed nothing" if not outcome.get("wrote") else tests.removeprefix("; ")
    if did == "read":
        read = outcome["read"]
        if not read["found"]:
            return f"not found: {read['error']}" if read.get("error") else "not found"
        of = f" of {read['lines_in_file']}" if read.get("lines_in_file") else ""
        whole = "; it is shown whole above" if _own_file(outcome) else ""
        return f"found, {lines(len(read['text'].splitlines()))}{of}{whole}"
    if did == "search":
        return _search_came(outcome["found"])
    if did == "lookup":
        found = outcome["found"]
        return f"asked about {outcome['about']!r}" + ("" if found["examples"] else f"; {found['said']}")
    if did == "check":
        return (outcome.get("checked") or "").split("\n")[0].rstrip(".")
    if did == "try":
        return _try_came(outcome) + tests
    if REFUSED in outcome:
        return ""
    return (outcome.get("rejected") or {}).get("why") or ""


def _returned(outcome: dict) -> dict | None:
    """What a read, a search or a lookup returned that is worth showing again: the lines a read found outside the
    folder, the lines a search found, the examples a lookup brought back; None when there is nothing to show (a read
    that failed, a search that found nothing, a lookup that brought nothing back) or when it is shown elsewhere (a
    file of the folder)."""

    did = outcome.get("did")
    if did == "read" and outcome["read"]["found"] and not _own_file(outcome):
        return {"did": did, "read": outcome["read"]}
    if did == "search" and outcome["found"]["matches"]:
        return {"did": did, "found": outcome["found"]}
    if did == "lookup" and outcome["found"]["examples"]:
        return {"did": did, "about": outcome["about"], "found": outcome["found"]}
    return None


# How a real run of the folder ended, in words.
ENDED = {"yield_stop": "by its own stop rule", "time_given": "when its time was up"}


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
        if outcome.get("did") == "try" and "commissioned" in outcome:
            came = outcome["commissioned"][0]
            real, moved = (None if "failed" in came else came["taken"]["levels"]["real"]), True
        credits.append(now() if moved else credits[-1])
    return credits


def _tried(given: dict, outcomes: list[dict]) -> tuple[list[dict], list[dict]]:
    """What was tried: one entry for each distinct thing, the latest tried last, each with its words, its kind, how
    many times it was tried, what those goes added in all, its latest go, what came of that go and what that go
    returned worth showing again (None when nothing); and, for each kind of step tried, how many goes went to it and
    what they added in all."""

    credits = _credits(given, outcomes)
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
        things[key] = entry | {"came": _came(outcome, tests), "returned": _returned(outcome)}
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
    """The latest real run of the folder, by the go that made it: what read_from_child took of it (or how it failed),
    the seconds it was given, and how many goes changed the folder since; (None, None) before any."""

    go, tried = _latest(outcomes, lambda outcome: outcome.get("did") == "try" and "commissioned" in outcome)
    if tried is None:
        return None, None
    came = tried["commissioned"][0]
    if "failed" in came:
        taken = {"failed": came["failed"], "levels": {"real": None}, "by_file": {}}
    else:
        taken = came["taken"]
    since = sum(1 for outcome in outcomes[go:] if outcome.get("wrote"))
    return go, {"go": go, "seconds_given": tried["seconds"], **taken, "changes_since": since}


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
    service, why.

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
        if "wrote" in outcome:
            for path, text in outcome["wrote"].items():
                if text is None:
                    del held[path]
                    file_goes.pop(path, None)
                else:
                    held[path] = text
                    file_goes[path] = number
            loads = outcome["loads"]
    files = {path: {"loads": loads.get(path), "text": text} for path, text in sorted(held.items())}
    files |= {file: {"loads": False, "text": None} for file in loads if file not in held}
    checked_go, checked = _latest(outcomes, lambda outcome: "checks" in outcome)
    check_go, check = _latest(outcomes, lambda outcome: outcome.get("did") == "check")
    tests_go, tested = _latest(outcomes, lambda outcome: "tests" in outcome)
    real_go, real_run = _real_run(outcomes)
    last = outcomes[-1] if outcomes else {}
    tried, kinds = _tried(given, outcomes)
    checks = checked["checks"] if checked else {}
    sheets = checked["sheets"] if checked else {}
    measured = checked.get("measured") if checked else None
    found = {**(tested["tests"]["levels"] if tested else {}), "real": real_run["levels"]["real"] if real_run else None}
    levels = {level: found.get(level) for level in (*LEVELS, CRITERIA)}
    return {
        "given": given,
        "files": files,
        "checks": checks,
        "sheets": sheets,
        "scoring": scoring(sheets, checks, given, measured, levels),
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
    }
