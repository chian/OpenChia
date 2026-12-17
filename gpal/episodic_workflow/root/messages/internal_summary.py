"""Where the root Episode stands before each choice, folded from the outcomes of its goes.

Nothing is kept between goes but the outcomes themselves, so this is worked
out again before every go from what the root was given and what each go
came back with. The measures are the ones its first naming fixed, and so are the
limits and the truths named with them, and so is what is handed in. The subject
and the conditions are those named too (NAMED_FIRST) until the root takes a
reading of the task read again (READ_AT, the go it was read again at, or None;
READINGS_MADE, its readings): from then on they are what its latest taking left
(REQUIREMENTS_HELD, TAKEN the number it took, 0 for what it named), and each row
of the root's own is weighed against them: its reading of a requirement no
longer held is left out, and one newly held stands as not_looked. READINGS_SHOWN is what the view
shows of the readings, as the latest go that read or took one worked it out.
The subject and conditions are the words
of the task statement that name the particular thing the result concerns
("subject"), the conditions it puts on what counts ("conditions"), what it says
must be handed in for the work to be judged ("handed_in", entries in the form a
condition has), with "parts_found", the entries of those three whose words code
found ("subject[i]", "conditions[i]", "handed_in[i]"), what the task allows of something used up
(attempts at the scorer, or seconds), and what the task returns during the run
that tells about one measure or more, kept as named: a truth's "measure" is one
name, as every truth recorded before a truth could name several, or a list,
and the sheets read it only through ``credit.told_about``. The rows are every row that came back and counts, in
the order they came: those a run of a built Episode showed for a measure the
root connected that Episode to ("connected", by Episode, every connect go of the
run counting, so connecting counts its earlier runs' rows too), those a
carry_out go registered for the measures it named, and those the root's own
enter goes traced to what its own carry_out goes printed; an enter's row for the
same go and measure as a carry_out's stands in its place, one measurement
counted once. A built Episode's row for a measure it is not connected to moves
no credit and is kept under "not_connected". Every row says its
run and go counted from 1 and the command that printed it (a row of the root's
own with that command's exit code, a row a built Episode reported with the
printed line that shows it), its statistical test, and the way it was learned: "observed" when a step
asked the task's own truth, or a later command read what such a step returned
and the enter named that truth (the row holds the truth's name, and such an
enter spends nothing), "calculated" when the run worked it out from what
it has, "simulated" when it came from running a model the run built of what the
task would return. A row recorded before rows said so is read as calculated, by
one measurement, asking no truth, and a row recorded before rows carried the
certainty their test states is given it here, as its test reads it. A whole number of any size
can be printed and reported, but the credit weighs numbers as floats, so a row
whose value is larger in size than a float holds is not among the rows: it
stands under "not_weighed" with why, and adds nothing. The sheets, what is held and the most that can be held
are worked out on those measures, rows and truths, with the situation's share.

"judge" is who or what the root named, with its measures, as scoring the work,
with the file it reads (None when it named none). "judging" is what the stand-in
judge has read of that file, as the goes' outcomes hold each reading under
"judged" (``judging``): what the judge would check, written once and kept for the
run, the latest reading made with its sheet, and the latest asked for when it
could not be made.
Of its rows only those of the latest reading made are among the rows: the file
is judged as it is now.

"situation" holds what the root has sussed out that the task provides, in the
order sussed out, each item as its go took it ({"name", "kind", "what", "how",
"mark", "quoted_from_task", "seen_in", "spends"} and, when the model gave
them, "can_show", "covers" and "leaves_out", with "parts_found", the entries of
those whose words code found), fixed once sussed out but for those three parts,
which a later sussing go may add to ("parts_added"), with
"tried": the goes whose carried-out command held the item's mark and exited 0,
worked out by code from every carried-out command, and "uses": how many.
"situation_sheet" is the credit's own sheet of it (its held, its share, and
what one more item and the first use of an item would add). "held"
is the credit: the measures' part ("measures_held", at most "most") and the
situation's share combined, so "most" less "held" is what is left to earn.

Each outcome holds "at", the seconds from the start of the run's first go to
the start of that go; an outcome recorded without it reads as 0. "elapsed" is
the latest outcome's. What is left of a "uses" limit falls by what each
carried-out step spent: a step spends what its "spends" names, or 1 of the
limit of the truth it asked when it names none, and only when its command's exit
code was 0. What is left of the "seconds" limit is its amount less "elapsed".
Neither falls below 0, and a limit the statement gives no amount for has none
left to say.

"ways" says, for each way of learning, running built Episodes ("child") and
having them designed ("design"), how many goes went to it (an enter go is of
the way its rows were learned by, a run go "child", a design go "design"), what
those goes added to the credit (the
credit worked out on where the root stood after each, less before it), and the
seconds they took. Which way a go went to and how long it took are read as the
root's yield estimator reads them (``way_of`` and ``seconds_taken``): a go ends
when the next one starts, so each attempt's time runs from the end of the
attempt before it (the run's start for the first)
to its own end, the goes leading up to it, a carried-out step among them,
counted with it, and the last go's time is known one go later. For "observed"
it also says how many uses are left: the least left of the "uses" limits its
truths spend, or nothing when none is limited.

"record" is the record the root's stop rule reads, as far as the goes so far
make it: one entry a go, {"go", "credit_before", "credit_after", "outcome"},
the credit worked out on where the root stood before and after the go, and the
outcome kept to the parts the yield estimator reads, with how far each measure
is established after the go under ESTABLISHED ({} while no measure is named). So
what the root is shown its yield estimator expects is the estimator's own fit of
the same record. The record the stop rule itself reads holds whole outcomes and
no ESTABLISHED, so the estimator works the same values out of them through
``established_by_go``. Neither holds the seconds each go took: the runner hands
the stop rule those, and the view reads them from the run's record file.

Each built Episode is shown by what the checks of its design saw, the items it
was built around ("built_around", by name, as its design request named them),
the needs it was built for ("needs", as its design request named them), how
many times it ran, how each run ended ("ends": its own stop,
or failed with the plain words why), "never_run" while it has not, its last run: the request
it was commissioned with, the go it was, what it reported, which is where it
says what it expects to come of the step it prepared, the task scores it
brought, and where it stopped and how ("ended_by", its own stop). Only a child that is not one of the root's own (design_child) is an
Episode built during the run. "built" lists each Episode built with what the
credit reads of it (the line it is on, its design's share and, for each run of it
that did not fail, the go and the names of the pieces its report held and of those
it brought back as the found thing itself; never the found things a second time),
and "episodes_sheet" is the credit's sheet of them. A run that failed reported nothing: its last run is the request and
the plain words under "failed", and a design that failed is shown by those
words in place of what was found. Beside that stand the steps the root carried
out itself, each with the go it was (the first go is 1), its command, exit code
and everything it printed, the truth it asked and what it spent, so what was
expected and what came can be read side
by side, and so an enter choice can name numbers from that output by the go. A
carry_out go that was held back (its command may already have been carried out
in a go that was cut off) carried nothing out, so it is listed apart under
"held_back" and is neither a carried-out step nor a run of the rows.

The directory where Episode folders are written is code's business: it is in
the request code makes for design_child and so in a design go's outcome here,
and the task takes it out of everything the model is shown. A built Episode
acts in the run's working folder.

When the system makes a go again after an interruption, it adds to this
summary, under "interrupted", the calls the earlier attempts began and never
saw come back with a return; that is the system's, so nothing here keeps it.
What the root keeps of it is in the made-again go's outcome: under "cut_off",
each command it shows was begun and cut off. Those stand under "cut_off" here,
each with the go that was made again (the first go is 1), until a carry_out
go, that one or a later one, names the same command: held back or carried
out, it is off the list, so the root is reminded of a command that may already
have run until it has dealt with it, and choosing it once more after it was
held back carries it out.

A go whose own ask was refused in front of the model service for what its text
held has "refused" in its outcome and is listed under "refused_goes": it added
nothing to what the root is shown. Every go any outcome names under
"left_out_goes" stands under "left_out_goes" here, so a continued run leaves
out the same; the content of those goes stays whole here, since code reads it
(an enter traces numbers in a carried-out output whatever is shown), and the
task leaves it out of what the model is shown. "brought_by" says which go
brought each row, each row too large to weigh, and each built Episode's design
and last run, so the task can tell what a go added.
"""

from __future__ import annotations

import math
import sys
from typing import Any, Mapping, Sequence

from gpal.episodic_workflow.episode_support.outcome_words import FOUND, NOT_LOOKED
from gpal.episodic_workflow.episode_support.report_reading import outcome_of
from gpal.episodic_workflow.episode_support.statistical_tests import TESTS, single_measurement

from .. import credit as root_credit
from ..credit import (
    CALCULATED,
    CAN_SHOW,
    CONDITIONS,
    COVERS,
    HANDED_IN,
    JUDGE,
    JUDGED,
    LEAVES_OUT,
    MEETS,
    OBSERVED,
    PARTS_FOUND,
    SUBJECT,
    certainty_for,
    credit,
    designed_share,
    held,
    most,
    requirement_names,
    sheets,
    situation,
)
from ..yield_estimator import ESTABLISHED, SECONDS, STOPPED, USES, WAYS, kept, seconds_taken, way_of
from .msg_to_child import BUILT_AROUND, DESIGN_CHILD, NEEDS, OWN_CHILDREN, SCORES_FOR
from .read_from_child import design_held

# Where a sussing go's outcome holds the parts it added to items sussed out before.
PARTS_ADDED = "parts_added"
# Where the outcome of the task read again holds its readings, each its subject and conditions as code took them, and
# what the view shows of them; where the outcome of a taking holds what the root holds from then on (the subject,
# conditions, handed_in and parts_found). Where the summary says the go the task was read again at (None before), its
# readings ([] before), the number of the reading the root took last (None before), what the view shows of them
# (None before), and the subject, conditions and handed_in the root named at its first go.
READINGS_MADE, READINGS_SHOWN, REQUIREMENTS_HELD = "task_readings", "readings_shown", "requirements_held"
READ_AT, TAKEN, NAMED_FIRST = "requirements_read_at", "reading_taken", "named_at_first_go"

# How a run ended, in the system's words. The root gives the runs it commissions no bound, so each ends by its own
# stop (or fails); TIME_GIVEN, a run its commission's time ended, is kept so a record that holds one reads as it ended.
OWN_STOP, TIME_GIVEN = "yield_stop", "time_given"
# What a row recorded before rows said how they were learned is read as.
ROW_BEFORE_WAYS = {"way": CALCULATED, "test": "single_measurement", "truth": None}
# Where an outcome says the root's own ask was refused in front of the model service for what its text held, and
# the goes whose content is left out of what the root is shown from then on.
REFUSED, LEFT_OUT_GOES = "refused", "left_out_goes"
# Where the summary lists the goes whose own ask was refused so: they added nothing to what is shown.
REFUSED_GOES = "refused_goes"
# Where the summary holds what the stand-in judge has read of the judged file (``judging``).
JUDGING = "judging"
# Where the summary holds each built Episode the root connected with the measures it connected it to, and the rows
# built Episodes' runs traced for measures they are not connected to, kept and moving no credit.
CONNECTED, NOT_CONNECTED = "connected", "not_connected"
# Where a built Episode holds how each of its runs ended: by its own stop, or failed with why.
ENDS = "ends"

NOT_WEIGHED = (
    f"the number is larger in size than {sys.float_info.max:.4g}, the largest number your credit can weigh, so it is "
    "not a row"
)


def weighable(value: int | float) -> bool:
    """Whether the credit, which works in floats, can weigh ``value``: a float, or an int no larger in size than a float holds."""

    return isinstance(value, float) or abs(value) <= sys.float_info.max


def _kept(row: Mapping[str, Any]) -> bool:
    """Whether a row stands among the rows: one whose sheet gave no value is kept, and the credit takes it as no task score."""

    return row["value"] is None or weighable(row["value"])


def _naming(outcomes: Sequence[Mapping[str, Any]]) -> Mapping[str, Any]:
    """The go that first named the measures, with the subject, conditions, limits and truths named with them; once
    named they are fixed."""

    return next((outcome for outcome in outcomes if outcome.get("choice") == "name_measures" and outcome.get("measures")), {})


def _readings(outcomes: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """The go the task was read again at and its readings, the number of the reading the root took last and what it
    holds from that taking, and what the view shows of the readings as the latest go that read or took one left it."""

    found: dict[str, Any] = {READ_AT: None, READINGS_MADE: [], TAKEN: None, REQUIREMENTS_HELD: {}, READINGS_SHOWN: None}
    for number, outcome in enumerate(outcomes, start=1):
        if READINGS_MADE in outcome:
            found[READ_AT], found[READINGS_MADE] = number, outcome[READINGS_MADE]
        if REQUIREMENTS_HELD in outcome:
            found[TAKEN], found[REQUIREMENTS_HELD] = outcome["reading"], outcome[REQUIREMENTS_HELD]
        if READINGS_SHOWN in outcome:
            found[READINGS_SHOWN] = outcome[READINGS_SHOWN]
    return found


def _weighed_against(row: dict[str, Any], names: list[str]) -> dict[str, Any]:
    """A row of the root's own with its readings of the requirements ``names``: one it holds as read, one it has
    none of not_looked, and one of a requirement no longer held left out. A row that holds no readings stays as it is."""

    if MEETS not in row:
        return row
    readings = row[MEETS]
    return {**row, MEETS: {name: readings.get(name, {"word": NOT_LOOKED, "left_out": True}) for name in names}}


def _at(outcome: Mapping[str, Any]) -> float:
    """Seconds from the start of the run's first go to the start of this one; 0 for a go recorded without it."""

    return float(outcome.get("at") or 0.0)


def _commissioned(outcomes: Sequence[Mapping[str, Any]]):
    """Every commissioned child of every go, in order: its entry as the go recorded it."""

    for outcome in outcomes:
        yield from outcome.get("commissioned", ())


def _with_certainty(row: dict[str, Any], measures: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """A row with the certainty its test states, for a row recorded before rows carried it: from its library test's
    sheet when it holds one, else as one measurement."""

    if "certainty" in row:
        return row
    measure = next((measure for measure in measures if measure["name"] == row["measure"]), None)
    sheet = row.get("sheet") if isinstance(row.get("sheet"), dict) and row["sheet"].get("test") in TESTS else None
    if measure is None or (sheet is None and not isinstance(row["value"], (int, float))):
        return row
    try:
        stated = certainty_for(measure, sheet or single_measurement(float(row["value"])))
    except (OverflowError, ValueError):
        return row
    return {**row, **stated}


def _judgings(outcomes: Sequence[Mapping[str, Any]]) -> list[tuple[int, dict[str, Any]]]:
    """Every reading of the judged file the stand-in judge was asked for, made or not, with the go whose outcome holds
    it (the first go is 1), in order."""

    return [(number, entry) for number, outcome in enumerate(outcomes, start=1) for entry in outcome.get(JUDGED, ())]


def connections(outcomes: Sequence[Mapping[str, Any]]) -> dict[str, list[str]]:
    """Each built Episode the root connected, by name, with the measures it connected it to, in the order first
    connected: every connect go of ``outcomes`` counts, whenever it was made."""

    connected: dict[str, list[str]] = {}
    for outcome in outcomes:
        if outcome.get("choice") == "connect":
            names = connected.setdefault(outcome["episode"], [])
            names.extend(name for name in outcome["measures"] if name not in names)
    return connected


def _brought(outcomes: Sequence[Mapping[str, Any]]) -> tuple[list[tuple[int, dict[str, Any]]], list[tuple[int, dict[str, Any]]]]:
    """Every row traced that counts, with the go that brought it (the first go is 1), in the order the goes brought
    them; and every row a built Episode's run traced for a measure it is not connected to, kept apart, with its go.

    A row counts from a run's report when the root connected that Episode to the row's measure at any go of
    ``outcomes``, so connecting counts its earlier runs' rows too; from the root's own carried-out command, for a
    measure the carry_out named, unless an enter made a row of the same go and measure, which stands in its place,
    one measurement counted once; from an enter; or, of the stand-in judge's readings, from the latest made, the
    reading of the file as it is now."""

    made = [(number, entry) for number, entry in _judgings(outcomes) if "sheet" in entry]
    latest = made[-1] if made else None
    connected = connections(outcomes)
    entered = {(row["go"], row["measure"]) for outcome in outcomes if outcome.get("choice") == "enter" for row in outcome["rows"]}
    rows: list[tuple[int, dict[str, Any]]] = []
    waiting: list[tuple[int, dict[str, Any]]] = []
    for number, outcome in enumerate(outcomes, start=1):
        for entry in outcome.get("commissioned", ()):
            if entry["child"] not in OWN_CHILDREN and "taken" in entry:
                for row in entry["taken"]["rows"]:
                    (rows if row["measure"] in connected.get(entry["child"], ()) else waiting).append((number, row))
        if outcome.get("choice") == "carry_out":
            rows.extend((number, row) for row in outcome.get("rows", ()) if (row["go"], row["measure"]) not in entered)
        if outcome.get("choice") == "enter":
            rows.extend((number, row) for row in outcome["rows"])
        if latest is not None and latest[0] == number:
            rows.extend((number, row) for row in latest[1].get("rows", ()))
    return [(number, {**ROW_BEFORE_WAYS, **row}) for number, row in rows], [(number, {**ROW_BEFORE_WAYS, **row}) for number, row in waiting]


def judging(outcomes: Sequence[Mapping[str, Any]]) -> dict[str, Any] | None:
    """What the stand-in judge has read of the judged file: what the judge would check, its versions (made once a run;
    None before), the hash of the content last asked about (the next reading is made once the file holds other
    content), the latest reading made with its go and sheet, the latest asked about when it could not be made with
    why, and how many were made; None before any reading was asked for."""

    asked = _judgings(outcomes)
    if not asked:
        return None
    made = [(number, entry) for number, entry in asked if "sheet" in entry]
    versions = next((entry["versions"] for _, entry in asked if entry.get("versions")), None)
    last_number, last = asked[-1]
    return {
        "versions": versions,
        "latest_hash": last["hash"],
        "latest_made": {"go": made[-1][0], "hash": made[-1][1]["hash"], "sheet": made[-1][1]["sheet"]} if made else None,
        "latest_failed": {"go": last_number, "failed": last["failed"]} if "failed" in last else None,
        "made": len(made),
    }


def _noted(outcomes: Sequence[Mapping[str, Any]], carried: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Every item a sussing go took, in the order sussed out, the first of a name standing, with the parts later
    sussing goes added to it (what it can show, covers and leaves out), each with the goes whose carried-out command
    held its mark and exited 0, and how many."""

    items: dict[str, dict[str, Any]] = {}
    for outcome in outcomes:
        if outcome.get("choice") == "note":
            for item in outcome.get("noted", ()):
                items.setdefault(item["name"], dict(item))
            for added in outcome.get(PARTS_ADDED, ()):
                item = items.get(added["name"])
                for part in (CAN_SHOW, COVERS, LEAVES_OUT, PARTS_FOUND):
                    if item is not None and added.get(part):
                        item[part] = [*(item.get(part) or ()), *added[part]]
    for item in items.values():
        item["tried"] = [step["go"] for step in carried if step["exit_code"] == 0 and item["mark"] in step["command"]]
        item["uses"] = len(item["tried"])
    return list(items.values())


def _empty(value: Any) -> bool:
    return value is None or (isinstance(value, str) and not value.strip()) or (isinstance(value, (Mapping, list, tuple)) and not value)


def _found_thing(value: Any) -> bool:
    """Whether a piece under a report's "found" is the found thing itself: not one of the outcome words for nothing
    found (``report_reading.outcome_of``; with the word "found", what stands with it), and not empty. A list is a
    found thing when one of its entries is, so a list of ways that each came to nothing is not. Nothing is looked up."""

    word, held = outcome_of(value)
    if word is not None and word != FOUND:
        return False
    thing = held if word == FOUND else value
    if isinstance(thing, (list, tuple)):
        return any(_found_thing(entry) for entry in thing)
    return not _empty(thing)


def _run_pieces(number: int, taken: Mapping[str, Any]) -> dict[str, Any]:
    """What the credit reads of a run's report: the go of the run, the names of the pieces it held (under found or
    not_settled: the runner has checked that every asked piece stands in one of them), and of those it brought back as
    the found thing itself."""

    found, not_settled = taken.get("found") or {}, taken.get("not_settled") or {}
    return {
        "go": number,
        "asked": sorted({*found, *not_settled}),
        "found": sorted(piece for piece, value in found.items() if piece not in not_settled and _found_thing(value)),
    }


def _built(outcomes: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Each Episode built, in the order built, with what the credit reads of it: the line it is on (the Episode it
    revised, followed back to the first, or itself), its design's share (``credit.designed_share``) and, for each of
    its runs that did not fail, the pieces its report held and those it brought back found (``_run_pieces``)."""

    built: dict[str, dict[str, Any]] = {}
    for number, outcome in enumerate(outcomes, start=1):
        for entry in outcome.get("commissioned", ()):
            if entry["child"] == DESIGN_CHILD:
                name, revise = entry["request"]["name"], entry["request"].get("revise")
                line = built[revise]["line"] if revise in built else name
                design = None if "failed" in entry else design_held(entry["taken"])
                runs = built[name]["runs"] if name in built else []
                built[name] = {"name": name, "line": line, "designed": designed_share(design), "runs": runs}
            elif entry["child"] in built and "taken" in entry:
                built[entry["child"]]["runs"].append(_run_pieces(number, entry["taken"]))
    return list(built.values())


def _standing(outcomes: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """The measures, subject, conditions, truths, situation, Episodes built and rows the credit is worked out on, with
    the rows too large to weigh apart, and the go that brought each row of either list."""

    naming = _naming(outcomes)
    readings = _readings(outcomes)
    # What the latest taking of a reading left stands in place of what was named with the measures.
    required = readings[REQUIREMENTS_HELD] or naming
    measures = list(naming.get("measures", ()))
    counted, waiting = _brought(outcomes)
    traced = [(number, _with_certainty(row, measures)) for number, row in counted]
    if readings[TAKEN] is not None:
        names = requirement_names(required)
        traced = [(number, _weighed_against(row, names)) for number, row in traced]
    truths = list(naming.get("truths", ()))
    return {
        "measures": measures,
        SUBJECT: list(required.get(SUBJECT, ())),
        CONDITIONS: list(required.get(CONDITIONS, ())),
        HANDED_IN: list(required.get(HANDED_IN, ())),
        PARTS_FOUND: list(required.get(PARTS_FOUND, ())),
        **{key: readings[key] for key in (READ_AT, READINGS_MADE, TAKEN, READINGS_SHOWN)},
        NAMED_FIRST: {part: list(naming.get(part, ())) for part in (SUBJECT, CONDITIONS, HANDED_IN)},
        JUDGE: naming.get(JUDGE),
        "truths": truths,
        "built": _built(outcomes),
        "situation": _noted(outcomes, _carried_out(outcomes, truths)),
        "rows": [row for _, row in traced if _kept(row)],
        "not_weighed": [{**row, "why": NOT_WEIGHED} for _, row in traced if not _kept(row)],
        "rows_brought_by": [number for number, row in traced if _kept(row)],
        "not_weighed_brought_by": [number for number, row in traced if not _kept(row)],
        NOT_CONNECTED: [row for _, row in waiting],
        "not_connected_brought_by": [number for number, _ in waiting],
    }


def _not_built() -> dict[str, Any]:
    """What is known of an Episode no design go of this run reported, as one recorded before designs were."""

    return {"design": None, BUILT_AROUND: [], NEEDS: [], SCORES_FOR: [], "runs": 0, ENDS: [], "last_run": None}


def _episodes(outcomes: Sequence[Mapping[str, Any]]) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, int]]]:
    """Each built Episode by name: what came of its design (``read_from_child.design_held``), its count of runs, its last run or failure, with
    the go it was and where it stopped; and, by name, the go that brought its design ("design") and the go of its
    last run ("last_run"), the first go 1."""

    episodes: dict[str, dict[str, Any]] = {}
    brought_by: dict[str, dict[str, int]] = {}
    for number, outcome in enumerate(outcomes, start=1):
        for entry in outcome.get("commissioned", ()):
            if entry["child"] == DESIGN_CHILD:
                design = {"failed": entry["failed"]} if "failed" in entry else design_held(entry["taken"])
                built_around = list(entry["request"].get(BUILT_AROUND) or ())
                needs = list(entry["request"].get(NEEDS) or ())
                # The measures it was built for: those its design named in scores_for, or, left out, every measure (None).
                scores_for = entry["request"].get(SCORES_FOR)
                episodes[entry["request"]["name"]] = {**_not_built(), "design": design, BUILT_AROUND: built_around, NEEDS: needs, SCORES_FOR: scores_for}
                brought_by[entry["request"]["name"]] = {"design": number}
                continue
            episode = episodes.setdefault(entry["child"], _not_built())
            episode["runs"] += 1
            if "failed" in entry:
                came = {"failed": entry["failed"]}
            else:
                parts = ("found", "not_settled", "needs", STOPPED)
                came = {part: entry["taken"][part] for part in parts if part in entry["taken"]}
                came["ended_by"] = entry.get("ended_by", OWN_STOP)
            ended = {part: came[part] for part in ("failed", "ended_by") if part in came}
            episode[ENDS].append({"run": episode["runs"], "go": number, **ended})
            episode["last_run"] = {"request": entry["request"], "go": number, **came}
            brought_by.setdefault(entry["child"], {})["last_run"] = number
    for episode in episodes.values():
        episode["never_run"] = episode["runs"] == 0
    return episodes, brought_by


def _spends(outcome: Mapping[str, Any], truths: Sequence[Mapping[str, Any]]) -> dict[str, Any] | None:
    """What a carried-out step spends: what it names, or 1 of the limit of the truth it asked when it names none."""

    if outcome.get("spends") is not None:
        return dict(outcome["spends"])
    limit = next((truth["limit"] for truth in truths if truth["name"] == outcome.get("truth")), None)
    return None if limit is None else {"limit": limit, "amount": 1}


def _carried_out(outcomes: Sequence[Mapping[str, Any]], truths: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """The steps the root carried out itself, each by its go number (the first go is 1), kept whole so it can be read and
    entered from, with the truth it asked, what it spends and what it spent: nothing unless its exit code was 0."""

    steps = []
    for number, outcome in enumerate(outcomes, start=1):
        if outcome.get("choice") != "carry_out" or "held_back" in outcome:
            continue
        spends = _spends(outcome, truths)
        spent = spends["amount"] if spends is not None and outcome["exit_code"] == 0 else 0
        steps.append(
            {
                "go": number,
                **{part: outcome[part] for part in ("command", "exit_code", "output", "saved") if part in outcome},
                "truth": outcome.get("truth"),
                "spends": spends,
                "spent": spent,
            }
        )
    return steps


def limits_left(limits: Sequence[Mapping[str, Any]], carried: Sequence[Mapping[str, Any]], elapsed: float) -> list[dict[str, Any]]:
    """Each limit with what is spent and what is left when ``elapsed`` seconds have gone: a "uses" limit by what the
    carried-out steps spent, the "seconds" limit by ``elapsed``; never below 0, and None when the statement gives no amount."""

    shown = []
    for limit in limits:
        if limit["unit"] == SECONDS:
            spent = elapsed
        else:
            spent = math.fsum(step["spent"] for step in carried if step["spends"] and step["spends"]["limit"] == limit["name"])
        left = None if limit["amount"] is None else max(float(limit["amount"]) - spent, 0.0)
        shown.append({**limit, "spent": spent, "left": left})
    return shown


def _established(standing: Mapping[str, Any]) -> dict[str, float]:
    """How far each measure is established toward its target, by name, from its sheet where the root stands; {} while
    no measure is named."""

    shown = sheets(standing["measures"], standing["rows"], standing["truths"])
    return {name: sheet["established"]["value"] for name, sheet in shown.items()}


def established_by_go(outcomes: Sequence[Mapping[str, Any]]) -> list[dict[str, float]]:
    """How far each measure is established after each go, by name, the first go first: the one reading of it for the
    root's yield estimator."""

    return [_established(_standing(outcomes[:count])) for count in range(1, len(outcomes) + 1)]


def _by_go(outcomes: Sequence[Mapping[str, Any]]) -> tuple[list[float], list[dict[str, float]]]:
    """The credit, and how far each measure is established, where the root stood after each count of goes, from none
    to all of them."""

    standings = [_standing(outcomes[:count]) for count in range(len(outcomes) + 1)]
    return [credit(standing) for standing in standings], [_established(standing) for standing in standings]


def _record(outcomes: Sequence[Mapping[str, Any]], credits: Sequence[float], established: Sequence[dict[str, float]]) -> list[dict[str, Any]]:
    """The record the stop rule reads, each outcome kept to the parts the yield estimator reads, with how far each
    measure is established after that go under ESTABLISHED."""

    return [
        {
            "go": number,
            "credit_before": credits[number - 1],
            "credit_after": credits[number],
            "outcome": {**kept(outcome), ESTABLISHED: established[number]},
        }
        for number, outcome in enumerate(outcomes, start=1)
    ]


def _ways(
    outcomes: Sequence[Mapping[str, Any]],
    credits: Sequence[float],
    truths: Sequence[Mapping[str, Any]],
    limits: Sequence[Mapping[str, Any]],
) -> dict[str, dict[str, Any]]:
    """For each way: how many goes went to it, what they added to the credit, the seconds they took, and for
    "observed" the least left of the "uses" limits its truths spend."""

    ways: dict[str, dict[str, Any]] = {way: {"uses": 0, "credit_added": 0.0, "seconds": 0.0, "uses_left": None} for way in WAYS}
    for count, outcome in enumerate(outcomes, start=1):
        way = way_of(outcome)
        if way is not None:
            ways[way]["uses"] += 1
            ways[way]["credit_added"] += credits[count] - credits[count - 1]
    for way, took in seconds_taken(outcomes).items():
        ways[way]["seconds"] = math.fsum(took)
    spending = {truth["limit"] for truth in truths if truth.get("limit") is not None}
    left = [limit["left"] for limit in limits if limit["unit"] == USES and limit["name"] in spending and limit["left"] is not None]
    ways[OBSERVED]["uses_left"] = min(left) if left else None
    return ways


def _held_back(outcomes: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """The carry_out goes that carried nothing out because the command may already have been carried out, by go number (the first go is 1)."""

    return [
        {"go": number, "command": outcome["command"], "held_back": outcome["held_back"]}
        for number, outcome in enumerate(outcomes, start=1)
        if outcome.get("choice") == "carry_out" and "held_back" in outcome
    ]


def _cut_off(outcomes: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """The commands cut off in a go that no carry_out go has since held back or carried out, in the order they were cut off.

    A go records what was cut off before the choice it then made, so a go that
    held back the very command it was shown cut off has dealt with it. A command
    cut off again stands once, as it was last cut off.
    """

    standing: dict[str, dict[str, Any]] = {}
    for number, outcome in enumerate(outcomes, start=1):
        for entry in outcome.get("cut_off", ()):
            standing.pop(entry["command"], None)
            standing[entry["command"]] = {"go": number, **entry}
        if outcome.get("choice") == "carry_out":
            standing.pop(outcome["command"], None)
    return list(standing.values())


def internal_summary(given: Mapping[str, Any], outcomes: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Where the root stands: the task, its measures, subject and conditions, its situation with its sheet, limits with what is spent and left, truths, the time elapsed, rows
    and those too large to weigh, sheets, what it holds, each way of learning with its uses, what they added and the
    time they took, the record its stop rule reads, the Episodes it built, the steps it carried out or held back, the commands cut off that it has not
    yet dealt with, its last go, the goes whose ask was refused, the goes left out of what it is shown, and which go
    brought each row, design and last run, and every go's outcome whole."""

    standing = _standing(outcomes)
    measures, truths, rows = standing["measures"], standing["truths"], standing["rows"]
    situation_sheet = {key: value for key, value in situation(standing).items() if key not in ("items", "subject_and_conditions")}
    episodes_sheet = {key: value for key, value in root_credit.episodes(standing).items() if key != "lines"}
    elapsed = _at(outcomes[-1]) if outcomes else 0.0
    carried = _carried_out(outcomes, truths)
    limits = limits_left(_naming(outcomes).get("limits", ()), carried, elapsed)
    credits, established = _by_go(outcomes)
    episodes, episodes_brought_by = _episodes(outcomes)
    return {
        "task": given["task"],
        "measures": measures,
        "subject": standing["subject"],
        "conditions": standing["conditions"],
        HANDED_IN: standing[HANDED_IN],
        PARTS_FOUND: standing[PARTS_FOUND],
        JUDGE: standing[JUDGE],
        JUDGING: judging(outcomes),
        **{key: standing[key] for key in (READ_AT, READINGS_MADE, TAKEN, READINGS_SHOWN, NAMED_FIRST)},
        "situation": standing["situation"],
        "situation_sheet": situation_sheet,
        "built": standing["built"],
        "episodes_sheet": episodes_sheet,
        "limits": limits,
        "truths": truths,
        "elapsed": elapsed,
        "rows": rows,
        "not_weighed": standing["not_weighed"],
        CONNECTED: connections(outcomes),
        NOT_CONNECTED: standing[NOT_CONNECTED],
        "sheets": sheets(measures, rows, truths, situation_sheet["share"], episodes_sheet["share"]),
        "measures_held": held(measures, rows, truths),
        "held": credit(standing),
        "most": most(measures),
        "ways": _ways(outcomes, credits, truths, limits),
        "record": _record(outcomes, credits, established),
        "episodes": episodes,
        "carried_out": carried,
        "held_back": _held_back(outcomes),
        "cut_off": _cut_off(outcomes),
        "last": outcomes[-1] if outcomes else None,
        # Every go's outcome whole, in order, for what the root is shown to be worked out from and looked back at.
        "outcomes": list(outcomes),
        REFUSED_GOES: [number for number, outcome in enumerate(outcomes, start=1) if REFUSED in outcome],
        LEFT_OUT_GOES: sorted({go for outcome in outcomes for go in outcome.get(LEFT_OUT_GOES, ())}),
        "brought_by": {
            "rows": standing["rows_brought_by"],
            "not_weighed": standing["not_weighed_brought_by"],
            NOT_CONNECTED: standing["not_connected_brought_by"],
            "episodes": episodes_brought_by,
        },
    }
