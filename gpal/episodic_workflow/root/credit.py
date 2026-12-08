"""The root Episode's credit: one total, of sussing credit, task credit, forecast credit and what the Episodes it built are worth.

Nobody commissions the root, so nobody above it says what counts as closer.
Three kinds of credit say it, each scored on its own principle, beside what the
Episodes it had built and refined are worth, and the credit combines them into
one total, the root's overall progress; the kinds are a breakdown of it, so the
root can weigh one choice against another.

Sussing credit. What the task provides (a tool, a file of data, anything
else) becomes an item of the root's situation once the root susses it out in
the words of the task statement, or in words a command of the run printed. An
item is fixed once sussed out. It weighs SETTINGS["named"] once sussed out, and
SETTINGS["tried"] more once a command the root carried out has used it (its
mark stood in the command and the command exited 0). Each part whose quoted
words code found weighs SETTINGS["part"] more: of an item, what it can show
for each claim (a result for it, which thing it is about, or neither), what it
says it covers and what it says it leaves out; of a claim, what it is about
and each condition the statement puts on what counts. The situation's held is
the sum of the weights and its share is 1 - 1/sqrt(1 + held), so the same item
or part again adds nothing and each further one adds less than the one before.
With one claim of weight 1 named (scale 3) and nothing else, what it is about
and two conditions bring the credit to 0.092; an item sussed out beside them
brings it to 0.122, and its can_show for that claim to 0.134.

Task credit. The claims' own sheets: the quantities the task statement says the
work is judged on, named once and then fixed, beside the truths the task
returns during the run (a scorer that answers submissions, say), each telling
about one claim or several. A truth's "claim" is one name or a list of names,
and ``told_about`` is the one reading of it. Every row is a task score that
reached a claim through a statistical test: its grader filled that test's
sheet, and the test's own interpretation read the sheet as certainty, a number
from 0 to 1 that means the same whatever the test (scores over splits and a
count out of a number tried each reach it from their own range in their own
way; one measurement states its own low certainty; a grader a built Episode
wrote for a kind of result no library test covers states its certainty in its
sheet). The row carries that "certainty". This scoring sheet never reads what a
command printed, nor any test's range: it combines certainties, and so scores
task scores of different tests alike.

A task score comes by one of three ways of learning, and each is a column of a
claim's sheet:

  observed    the task's own source of truth returned it (a submission scored)
  calculated  worked out from what the run already has (a model scored on a
              hold-out part of the data the run has, a count)
  simulated   produced by running a model the run built of what the task
              would return

Identical rows are one task score: the same way, test, value and certainty
again adds nothing. A task score weighs its certainty (a row that states none
is one measurement, of that test's certainty). A column holds the sum of its
weights, and its knowing is 1 - 1/sqrt(1 + held). The columns combine as an
offset product: an empty column does not erase the others, and task scores in
several columns together earn more than the same in one. The observed column
exists for a claim only when a truth names that claim (the sheet's "told_by"
lists those truths); otherwise it is left out of the product and of the count,
and a row entered as observed for that claim (one printed by a step that asked
a truth about another claim) is what the run has in hand, so it counts as
calculated.

Forecast credit. On a claim a truth names, a calculated or simulated task score
is a forecast of what the truth will return. Until a trial returns the truth
after it (an observed task score of that claim brought later than it), it
weighs its certainty, how accurate it is expected to be. From then on it weighs
how accurate it was, ``accuracy``: 1 less the size of (forecast - returned) as
a share of the size of the claim's scale, target - without_work, never below 0
nor above 1, compared with the first observed task score brought after it, the
trial it was a forecast for. A forecast brought after the latest truth has none
yet and keeps its certainty; on a claim no truth names nothing is a forecast.
The sheet lists every forecast compared under "forecasts", with the truth, what
it returned, the gap (returned less forecast) and the accuracy. So the credit
can fall at the go a truth shows a confident forecast wrong: a forecast of
0.877 on a claim from 0 to 0.52 that the truth answers with 0.278 weighs 0.

Moving is the furthest toward the target that task scores have shown the
claim's own quantity: observed ones show it when a truth names the claim,
otherwise calculated ones do. Simulated ones never move a claim: they are what
the run expects, not what is. What the task itself returned counts in full: for
a claim a truth names "counts" is 1. What the run worked out itself counts as
far as the claim is known: for any other claim "counts" is its knowing, so that
one number of the run's own cannot mark a claim reached. "moving_counted" is
moving * counts. The claims' part weighs learning more than scoring:
held = sum over claims of weight * (learning * knowing + scoring * moving_counted),
at most ``most``, (learning + scoring) times the sum of the weights.

What the Episodes built are worth. The root is paid for a better Episode, as
it is paid for sussing out what the task provides, and this part is made the
way the situation's is. Each Episode built weighs SETTINGS["designed"] times
its design's share, the designing Episode's credit over the most its scoring
sheet can hold (``designed_share``, 0 for a design that failed), and
SETTINGS["refined"] times the best credit a refining Episode earned for it, a
share from 0 to 1. A revision stands on the line of the Episode it revised,
and a line counts its best design share and its best refine, so a design or
refine of the same Episode again adds only what it improved, and nothing in
this part can fall when another Episode is built. Its held is the sum over the
lines, and its share is 1 - 1/sqrt(1 + held): each further Episode adds less
than the one before. ``episodes`` is its sheet, saying what a new design at full
share and a refine earning all it can would add.

The credit. With c = held / most (0 while no claim is named), s the
situation's share, e the share of the Episodes built, K = (1 - epsilon) /
epsilon, w = SETTINGS["situation_weight"] and v = SETTINGS["episodes_weight"]:

  credit = scale * ((1 + K*c) * (1 + K*s) ** w * (1 + K*e) ** v - 1) / ((1 + K) ** (1 + w + v) - 1)

where scale is ``most``, or 1 while no claim is named. Like the columns of a
claim's sheet, no part erases another and together they earn more than the
sum of each alone; sussing out what the task provides, and having Episodes
built, earn whether or not the claims are named; and the credit reaches scale
only with every part full. While the claims are named the credit is a straight
line in held, of slope ``per_held(s, e)``, so what a claim's sheet says a task
score adds is exact.

Each column that counts says under "a_new_piece_adds" what the credit would
gain from one more different single measurement in it, where the claim and
the situation stand unchanged: the claim's weight * (learning, plus scoring *
moving for a claim no truth names) * (its knowing with that column's held
raised by one measurement's certainty, less its knowing now) * per_held(s). It leaves
out any further moving it shows, which depends on its value; for a
column left out it is None. ``situation`` says what sussing out one more item
and what the first use of an item would add.

A worked example, with the settings as they stand (named 0.5, tried 0.5,
situation_weight 0.25, designed 0.5, refined 0.5, episodes_weight 0.25,
epsilon 0.5 so K = 1, learning 2, scoring 1, and a single measurement's
certainty 0.5 as statistical_tests states it), every number worked out by this
code, with no Episode built and no part of an item or a claim counted (each
would add SETTINGS["part"] to the situation's weights, as above). A statement offers a search tool and a file of
cases; no claim is named yet, so the scale is 1.

  the tool sussed out with the statement's words: held 0.5, share 0.184, credit 0.024
  one command that used it and exited 0: held 1.0, share 0.293, credit 0.036
  the file of cases sussed out: held 1.5, share 0.367, credit 0.045; one more
    would now add 0.006, and so would the first use of the file

Then one claim of weight 1, error on held-out cases, lower better,
without_work 0.5, target 0.1, so the way is 0.4, which the truth of a scorer
that answers submissions names, so there are three columns. The claims' share
starts at 0, and the credit is 3 * ((1.367 ** 0.25) - 1) / 1.828 = 0.134.

  scores_over_splits([0.29, 0.31, 0.30, 0.28, 0.32]), calculated: value 0.30,
    range 0.2804 to 0.3196, which that test reads as certainty 1 - 0.0393 / 0.4
    = 0.902, its weight; column knowing
    0.275, claim knowing 0.039, moving 0 (only observed rows move a claim a
    truth names), held 0.079, credit 0.18. A new single measurement would now
    add 0.04 in the observed or the simulated column, and 0.013 in the
    calculated one
  single_measurement(0.28), simulated: claim knowing 0.073, held 0.145, credit
    0.22
  single_measurement(0.32), observed: the two before it are now forecasts its
    trial answered, weighing their accuracy, 0.95 and 0.9; claim knowing
    0.134, moving (0.5 - 0.32) / 0.4 = 0.45, counted in full, held 0.718,
    credit 0.558; gap
    0.32 - 0.30 = 0.02
  the same observed 0.32 again: nothing changes

With nothing sussed out the same three task scores give credit 0.043, 0.08 and 0.392:
the situation's 0.045 alone and the claims' 0.392 alone are 0.437, and
together they are 0.558. Had no truth named the claim, the calculated piece
alone would give knowing 0.092 and moving 0.5, counted 0.5 * 0.092 = 0.046,
held 0.229, credit 0.269 with the situation above.

The Episodes built, with one claim of weight 1 named (scale 3), no task score
and one item sussed out and used: the credit is 0.109; a first design at full
share adds 0.075 (0.184); a refine of that Episode with credit 0.9 then adds
0.038 (0.222); the same refine again adds nothing.
"""

from __future__ import annotations

import math
from typing import Any, Mapping, Sequence

from gpal.episodic_workflow.episode_support.statistical_tests import TESTS, single_measurement

# The ways of learning, each a column of a claim's sheet; OBSERVED is the task's own truth.
OBSERVED, CALCULATED, SIMULATED = "observed", "calculated", "simulated"
WAYS = (OBSERVED, CALCULATED, SIMULATED)
# The parts of a claim that say which particular thing it concerns and what the statement says counts, and the parts of
# an item of the situation that say what it can show for each claim, what it covers and what it leaves out.
ABOUT, CONDITIONS = "about", "conditions"
CAN_SHOW, COVERS, LEAVES_OUT = "can_show", "covers", "leaves_out"
# Where an item or a claim keeps the entries of those parts whose words code found, each as "<part>[<index>]": the
# parts are kept as the root's model gave them, and only these are paid for.
PARTS_FOUND = "parts_found"

SETTINGS = {
    # What an empty column still counts as in the product of columns; K = (1 - epsilon) / epsilon.
    "epsilon": 0.5,
    # How much knowing counts in the credit, against moving.
    "learning": 2.0,
    # How much moving counts in the credit, against knowing.
    "scoring": 1.0,
    # What an item of the situation weighs once it is sussed out, and what it weighs more once a command has used it.
    "named": 0.5,
    "tried": 0.5,
    # What each part whose quoted words code found weighs: of an item, what it can show for a claim (each claim
    # once), what it says it covers and what it says it leaves out; of a claim, what it is about and each condition.
    "part": 0.25,
    # The power the situation's part takes in the offset product with the claims' part.
    "situation_weight": 0.25,
    # What a built Episode weighs for each 1 of its design's share of the most its designing Episode's credit can
    # be, and for each 1 of the best credit a refining Episode earned for it.
    "designed": 0.5,
    "refined": 0.5,
    # The power the part of the Episodes built takes in the offset product, as the situation's does.
    "episodes_weight": 0.25,
}

MEANING = (
    "One total, of three kinds of credit, each scored on its own principle, and what the Episodes you built are worth. Sussing credit: each thing the task "
    "provides that you sussed out (a tool, a file of data, anything else) is an item of your situation, quoted from "
    "the task statement or from what a command printed; it weighs 0.5 once sussed out and 0.5 more once a command you "
    "carried out used it and exited 0; each part whose words code found weighs 0.25 more (what an item can show for "
    "each claim, what it covers, what it leaves out; what a claim is about, and each of its conditions); the "
    "situation's share is 1 - 1/sqrt(1 + the sum of the weights), and the same item or part again adds nothing. Task credit: how many task scores your claims hold and how far they have shown them "
    "toward their targets. A task score reached a claim through its statistical test, whose grader filled that "
    "test's sheet, by one of three ways of learning, each a column of the claim's sheet: observed (the task's own "
    "truth returned it, such as a submission scored), calculated (worked out from what the run already has) and "
    "simulated (from running a model the run built of what the task would return). The same task score again adds "
    "nothing. A task score weighs its certainty, a number from 0 to 1 its test states (one measurement 0.5); a "
    "column's knowing is 1 - 1/sqrt(1 + the sum of its weights), and the columns combine as an offset product with "
    "K = 1, so an empty column erases nothing. The observed column exists only for a claim a truth names. Moving is "
    "the furthest toward the target that observed task scores have shown a claim a truth names, otherwise "
    "calculated ones; what the task returned counts in full, what you worked out as far as the claim is known. The "
    "claims hold the sum of weight * (2 * knowing + moving_counted), at most 3 times the sum of the weights. Forecast "
    "credit: on a claim a truth names, a calculated or simulated task score is a forecast of what the truth will "
    "return. Until a trial returns the truth after it, it weighs its certainty, how accurate it is expected to be; "
    "once the first observed task score after it exists, it weighs how accurate it was: 1 - |forecast - returned| / "
    "|target - without_work|, from 0 to 1. For example, a claim from 1.1 down to 0.3, a forecast of 0.372 and a "
    "later truth of 0.344 weigh 1 - 0.028 / 0.8 = 0.965; a forecast of 0.877 on a claim from 0 to 0.52 with a later "
    "truth of 0.278 weighs 0, so the credit can fall when a truth shows a confident forecast wrong. What the Episodes "
    "you built are worth: each weighs 0.5 times its design's share (the designing Episode's credit over its most) "
    "and 0.5 times the best credit a refining Episode earned for it, an Episode and its revisions counting once by "
    "their best of each; the share is 1 - 1/sqrt(1 + the sum of the weights). Your credit is one total: scale * ((1 "
    "+ c) * (1 + s) ** 0.25 * (1 + e) ** 0.25 - 1) / (2 ** 1.5 - 1), with c what the claims hold over their most (0 "
    "before any claim is named), s the situation's share, e that of the Episodes built and scale the most, or 1 "
    "before any claim is named; zero means nothing sussed out, no Episode built and no task score held. For "
    "example, with a tool sussed out with the statement's words, credit 0.024; one command that used it, 0.036."
)


def _share(claim: Mapping[str, Any], value: float) -> float:
    """How far ``value`` stands from the claim's value with no work toward its target, between 0 and 1."""

    if math.isnan(value):
        return 0.0
    without_work, target = float(claim["without_work"]), float(claim["target"])
    if target == without_work:
        reached = value >= target if claim["better"] == "higher" else value <= target
        return 1.0 if reached else 0.0
    return min(max((value - without_work) / (target - without_work), 0.0), 1.0)


def _range(row: Mapping[str, Any]) -> tuple[Any, Any]:
    """The ends of a row's range, from its sheet when it has one, shown as its column's latest; never weighed."""

    sheet = row.get("sheet") or row
    return sheet.get("lower"), sheet.get("upper")


def _one_measurement() -> float:
    """The certainty a single measurement states, as its own test reads it."""

    return TESTS["single_measurement"].certainty(single_measurement(0.0), 1.0)["certainty"]


def _certainty(row: Mapping[str, Any]) -> float:
    """A piece's certainty, as its test stated it; a row that states none is one measurement."""

    stated = row.get("certainty")
    return _one_measurement() if stated is None else float(stated)


def _piece(row: Mapping[str, Any]) -> tuple[Any, ...]:
    """What makes a row a different task score: its way, test, value and certainty."""

    return (row.get("way", CALCULATED), row.get("test", "single_measurement"), row["value"], _certainty(row))


def _knowing(held: float) -> float:
    return 1.0 - 1.0 / math.sqrt(1.0 + held)


def _latest(row: Mapping[str, Any] | None) -> dict[str, Any] | None:
    if row is None:
        return None
    lower, upper = _range(row)
    latest = {"value": row["value"], "lower": lower, "upper": upper, "test": row.get("test", "single_measurement"), "certainty": _certainty(row)}
    return {**latest, "graded_by": row["graded_by"]} if row.get("graded_by") else latest


def _column(claim: Mapping[str, Any], rows: Sequence[Mapping[str, Any]], weights: Sequence[float] | None = None) -> dict[str, Any]:
    """One way's column: its different task scores, the sum of their weights, its knowing and its latest one. One
    weighs its certainty, or the weight given for its row (a forecast's accuracy once its trial has returned)."""

    pieces: dict[tuple[Any, ...], float] = {}
    for at, row in enumerate(rows):
        pieces.setdefault(_piece(row), _certainty(row) if weights is None else weights[at])
    held = sum(pieces.values(), 0.0)
    return {"pieces": len(pieces), "held": held, "knowing": _knowing(held), "latest": _latest(rows[-1] if rows else None)}


def _combined(knowings: Sequence[float]) -> float:
    """The columns' knowing combined as an offset product, scaled so that every column full is 1."""

    k = (1.0 - SETTINGS["epsilon"]) / SETTINGS["epsilon"]
    return (math.prod(1.0 + k * knowing for knowing in knowings) - 1.0) / ((1.0 + k) ** len(knowings) - 1.0)


def _k() -> float:
    return (1.0 - SETTINGS["epsilon"]) / SETTINGS["epsilon"]


def _whole(claims_share: float, situation_share: float, episodes_share: float, scale: float) -> float:
    """The credit from the claims' share of the most they can hold, the situation's share and the share of the
    Episodes built: an offset product, scaled so that all three full is ``scale``."""

    k, w, v = _k(), SETTINGS["situation_weight"], SETTINGS["episodes_weight"]
    earned = (1.0 + k * claims_share) * (1.0 + k * situation_share) ** w * (1.0 + k * episodes_share) ** v
    return scale * (earned - 1.0) / ((1.0 + k) ** (1.0 + w + v) - 1.0)


def scale_of(claim: Mapping[str, Any]) -> float:
    """The scale a test's sheet is read for when it is a task score on ``claim``: the way from its without_work to its target."""

    return float(claim["target"]) - float(claim["without_work"])


def certainty_for(claim: Mapping[str, Any], sheet: Mapping[str, Any]) -> dict[str, Any]:
    """How certain a sheet of a library test is as a task score on ``claim``, as that sheet's own test reads it."""

    return TESTS[sheet["test"]].certainty(dict(sheet), scale_of(claim))


def per_held(situation_share: float, episodes_share: float = 0.0) -> float:
    """What the credit gains for each 1 the claims' part, ``held``, gains, while the claims are named: the credit is
    a straight line in ``held`` with this slope, so one more piece pays it exactly times what it adds to ``held``."""

    k, w, v = _k(), SETTINGS["situation_weight"], SETTINGS["episodes_weight"]
    return k * (1.0 + k * situation_share) ** w * (1.0 + k * episodes_share) ** v / ((1.0 + k) ** (1.0 + w + v) - 1.0)


def _new_piece_adds(
    claim: Mapping[str, Any],
    columns: Mapping[str, dict[str, Any]],
    counted: Sequence[str],
    way: str,
    moving_by_knowing: float,
    situation_share: float,
    episodes_share: float,
) -> float:
    """What the credit gains from one more different single measurement in ``way``'s column, where the claim stands
    unchanged: the knowing it adds, paid for itself and, for the moving that counts as far as the claim is known
    (``moving_by_knowing``, 0 when it counts in full), for that moving too, times what each 1 of ``held`` pays."""

    now = _combined([columns[each]["knowing"] for each in counted])
    raised = _combined(
        [_knowing(columns[each]["held"] + _one_measurement()) if each == way else columns[each]["knowing"] for each in counted]
    )
    gain = float(claim["weight"]) * (SETTINGS["learning"] + SETTINGS["scoring"] * moving_by_knowing) * (raised - now)
    return gain * per_held(situation_share, episodes_share)


def told_about(truth: Mapping[str, Any]) -> list[str]:
    """The names of the claims a truth tells about. Its "claim" is one claim's name, as every truth was named before a
    truth could tell about several, or a list of names; every reader of it goes through here, so the two cannot be
    read differently."""

    named = truth["claim"]
    return [named] if isinstance(named, str) else list(named)


def accuracy(claim: Mapping[str, Any], forecast: float, observed: float) -> float:
    """How accurate a forecast was: 1 less the size of (forecast - observed) as a share of the size of the claim's
    scale, from its without_work to its target; never below 0 nor above 1."""

    way = abs(scale_of(claim))
    if way == 0.0:
        return 1.0 if forecast == observed else 0.0
    return min(max(1.0 - abs(forecast - observed) / way, 0.0), 1.0)


def _forecasts(claim: Mapping[str, Any], own: Sequence[Mapping[str, Any]]) -> dict[int, dict[str, Any]]:
    """Each forecast of a claim a truth names that its trial has answered, by its place among the claim's rows: a
    calculated or simulated task score, and the first observed one brought after it, which is what the truth returned
    for the trial it was a forecast of. A forecast brought after the latest observed one has none yet."""

    compared = {}
    for at, row in enumerate(own):
        if row.get("way", CALCULATED) not in (CALCULATED, SIMULATED):
            continue
        trial = next((later for later in own[at + 1 :] if later.get("way") == OBSERVED), None)
        if trial is None:
            continue
        value, returned = float(row["value"]), float(trial["value"])
        compared[at] = {
            "value": row["value"],
            "way": row.get("way", CALCULATED),
            "truth": trial.get("truth"),
            "returned": trial["value"],
            "gap": returned - value,
            "accuracy": accuracy(claim, value, returned),
        }
    return compared


def _claim_sheet(
    claim: Mapping[str, Any], own: Sequence[Mapping[str, Any]], told_by: list[str], situation_share: float, episodes_share: float
) -> dict[str, Any]:
    """The sheet of one claim from its rows; ``told_by`` names the truths the task returns that tell about it."""

    told = bool(told_by)
    # For a claim a truth names, a calculated or simulated task score is a forecast of what the truth will return:
    # it weighs its certainty until a later trial returns the truth, and from then on how accurate it was.
    compared = _forecasts(claim, own) if told else {}
    by_way: dict[str, list[Mapping[str, Any]]] = {way: [] for way in WAYS}
    weights: dict[str, list[float]] = {way: [] for way in WAYS}
    for at, row in enumerate(own):
        way = row.get("way", CALCULATED)
        way = CALCULATED if way == OBSERVED and not told else way
        by_way[way].append(row)
        weights[way].append(compared[at]["accuracy"] if at in compared else _certainty(row))
    columns = {way: _column(claim, by_way[way], weights[way]) for way in WAYS}
    counted = WAYS if told else (CALCULATED, SIMULATED)
    moves = by_way[OBSERVED if told else CALCULATED]
    moving = max((_share(claim, float(row["value"])) for row in moves), default=0.0)
    knowing = _combined([columns[way]["knowing"] for way in counted])
    # What the task returned counts in full; what the run worked out itself, as far as the claim is known.
    counts = 1.0 if told else knowing
    for way, column in columns.items():
        moving_by_knowing = 0.0 if told else moving
        adds = _new_piece_adds(claim, columns, counted, way, moving_by_knowing, situation_share, episodes_share) if way in counted else None
        column["a_new_piece_adds"] = adds
    worked_out = columns[CALCULATED]["latest"] or columns[SIMULATED]["latest"]
    observed = columns[OBSERVED]["latest"]
    return {
        "told_by": told_by,
        "columns": columns,
        "left_out": [way for way in WAYS if way not in counted],
        "knowing": knowing,
        "moving": moving,
        "counts": counts,
        "moving_counted": moving * counts,
        # Where it stands beside where it started and where it is going, so a value in another unit than the claim's
        # own (a share entered for a claim that is a count) shows where it is read.
        "stands_at": moves[-1]["value"] if moves else None,
        "without_work": claim["without_work"],
        "target": claim["target"],
        "gap": float(observed["value"]) - float(worked_out["value"]) if observed and worked_out else None,
        "runs": len({(row["episode"], row["run"]) for row in own}),
        "forecasts": list(compared.values()),
    }


def sheets(
    claims: Sequence[Mapping[str, Any]],
    rows: Sequence[Mapping[str, Any]],
    truths: Sequence[Mapping[str, Any]] = (),
    situation_share: float = 0.0,
    episodes_share: float = 0.0,
) -> dict[str, dict[str, Any]]:
    """For each claim by name: the truths that tell about it, its three columns, knowing, moving, the moving counted, where it stands
    beside its without_work and target, the gap and how many runs showed it.

    ``rows`` are in the order they were entered, so a column's latest piece is its last row. A row whose value is
    None (a sheet with nothing to give a value from) is no task score. "told_by" names the truths that tell about the
    claim, as ``told_about`` reads them, and "left_out" the columns that do not count for it: "observed" when no
    truth tells about it. "stands_at" is the latest value of the rows that move the claim, and "gap" the latest
    observed value less the latest calculated one (else simulated), None unless both. "counts" is how far the
    claim's moving counts: 1 for a claim a truth tells about, its knowing for any other; "moving_counted" is moving *
    counts, the part of moving ``held`` counts. Each column holds "a_new_piece_adds": what ``held`` would gain from
    one more different single measurement in it, where the claim stands unchanged, read in credit, where the
    situation's share is ``situation_share`` and that of the Episodes built ``episodes_share``; None for a column
    left out.
    """

    return {
        claim["name"]: _claim_sheet(
            claim,
            [row for row in rows if row["claim"] == claim["name"] and row["value"] is not None],
            [truth["name"] for truth in truths if claim["name"] in told_about(truth)],
            situation_share,
            episodes_share,
        )
        for claim in claims
    }


def held(claims: Sequence[Mapping[str, Any]], rows: Sequence[Mapping[str, Any]], truths: Sequence[Mapping[str, Any]] = ()) -> float:
    """The sum over claims of weight * (learning * knowing + scoring * moving_counted), moving_counted being moving
    for a claim a truth tells about and moving * knowing for any other."""

    shown = sheets(claims, rows, truths)
    learning, scoring = SETTINGS["learning"], SETTINGS["scoring"]
    return sum(
        (
            float(claim["weight"]) * (learning * shown[claim["name"]]["knowing"] + scoring * shown[claim["name"]]["moving_counted"])
            for claim in claims
        ),
        0.0,
    )


def most(claims: Sequence[Mapping[str, Any]]) -> float:
    """The most the credit can be, and the most ``held`` can be, for every claim fully known and fully moved:
    (learning + scoring) times the sum of the weights; 1 while no claim is named, the most the situation alone can
    bring the credit to then."""

    if not claims:
        return 1.0
    return (SETTINGS["learning"] + SETTINGS["scoring"]) * sum((float(claim["weight"]) for claim in claims), 0.0)


def least_counts(claim: Mapping[str, Any]) -> float:
    """The "counts" one first single measurement, worked out by the run itself, gives a claim no truth tells about:
    the least the root's stop rule takes a claim's factor to be, so that a claim with no task score yet does not make
    the smallest gain worth having 0."""

    first = {"claim": claim["name"], "value": claim["without_work"], "way": CALCULATED, "episode": "", "run": 1}
    return sheets([claim], [first])[claim["name"]]["counts"]


def _found(held: Mapping[str, Any], part: str) -> list[Any]:
    """The entries of ``part`` of an item or a claim whose words code found (PARTS_FOUND)."""

    found, entries = set(held.get(PARTS_FOUND) or ()), held.get(part)
    return [entry for index, entry in enumerate(entries if isinstance(entries, list) else ()) if f"{part}[{index}]" in found]


def item_parts(item: Mapping[str, Any]) -> int:
    """How many parts of an item code found the quoted words of: each claim it can show something for, what it covers
    and what it leaves out, each once."""

    return len({entry["claim"] for entry in _found(item, CAN_SHOW)}) + bool(_found(item, COVERS)) + bool(_found(item, LEAVES_OUT))


def claim_parts(claim: Mapping[str, Any]) -> int:
    """How many parts of a claim code found the quoted words of: what it is about, once, and each of its conditions."""

    return bool(_found(claim, ABOUT)) + len(_found(claim, CONDITIONS))


def _situation_held(items: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    named, tried, part = SETTINGS["named"], SETTINGS["tried"], SETTINGS["part"]
    return [
        {
            "name": item["name"],
            "weight": named + (tried if item.get("tried") else 0.0) + part * item_parts(item),
            "tried": bool(item.get("tried")),
            "parts": item_parts(item),
        }
        for item in items
    ]


def _claims_held(claims: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Each claim with the weight its parts add to the situation: what it is about and its conditions, read from the
    task statement as sussing out is."""

    return [{"name": claim["name"], "weight": SETTINGS["part"] * claim_parts(claim), "parts": claim_parts(claim)} for claim in claims]


def _sussed_weight(summary: Mapping[str, Any]) -> float:
    held = [*_situation_held(summary.get("situation") or []), *_claims_held(summary.get("claims") or [])]
    return math.fsum(entry["weight"] for entry in held)


def _claims_share(summary: Mapping[str, Any]) -> tuple[float, float]:
    """The claims' part as a share of the most it can hold (0 while no claim is named), and the scale of the credit:
    the most the claims can hold, or 1 while none is named."""

    claims = summary.get("claims") or []
    if not claims:
        return 0.0, 1.0
    return held(claims, summary.get("rows") or [], summary.get("truths") or []) / most(claims), most(claims)


def _situation_share(summary: Mapping[str, Any]) -> float:
    return _knowing(_sussed_weight(summary))


def situation(summary: Mapping[str, Any]) -> dict[str, Any]:
    """The situation's sheet: each item sussed out with its weight, whether a command has used it and how many of its
    parts were found, each claim with what its parts weigh, the sum of the weights, the share 1 - 1/sqrt(1 + held),
    and what the credit would gain from one more item ("noting_one_more_adds"), from the first use of an item not yet
    used ("trying_one_adds", None while every item has been used) and from one more part found ("a_part_adds"),
    where everything else stands unchanged."""

    items = _situation_held(summary.get("situation") or [])
    claims = _claims_held(summary.get("claims") or [])
    weight = _sussed_weight(summary)
    claims_share, scale = _claims_share(summary)
    built = _episodes_share(summary)
    now = _whole(claims_share, _knowing(weight), built, scale)

    def adds(more: float) -> float:
        return _whole(claims_share, _knowing(weight + more), built, scale) - now

    untried = any(not item["tried"] for item in items)
    return {
        "items": items,
        "claims": claims,
        "held": weight,
        "share": _knowing(weight),
        "noting_one_more_adds": adds(SETTINGS["named"]),
        "trying_one_adds": adds(SETTINGS["tried"]) if untried else None,
        "a_part_adds": adds(SETTINGS["part"]),
    }


def designed_share(design: Any) -> float:
    """What a design go's report is worth to the Episode it built: the designing Episode's credit as a share of the
    most its scoring sheet can hold, from 0 to 1; 0 for a design that failed or was never graded."""

    scoring = design.get("scoring") if isinstance(design, Mapping) else None
    if not isinstance(scoring, Mapping) or not scoring.get("most"):
        return 0.0
    return min(max(float(scoring["credit"]) / float(scoring["most"]), 0.0), 1.0)


def _lines(built: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """The Episodes built, each revision on the line of the Episode it revised: on each line the best design share
    and the best credit a refining Episode earned for any Episode on it, and what the line weighs. So a design or
    refine of the same Episode again adds only what it improved, and nothing held can fall."""

    lines: dict[str, dict[str, Any]] = {}
    for episode in built:
        line = lines.setdefault(episode["line"], {"line": episode["line"], "episodes": [], "designed": 0.0, "refined": 0.0})
        line["episodes"].append(episode["name"])
        line["designed"] = max(line["designed"], float(episode["designed"]))
        line["refined"] = max(line["refined"], float(episode["refined"]))
    for line in lines.values():
        line["weight"] = SETTINGS["designed"] * line["designed"] + SETTINGS["refined"] * line["refined"]
    return list(lines.values())


def _episodes_share(summary: Mapping[str, Any]) -> float:
    return _knowing(math.fsum(line["weight"] for line in _lines(summary.get("built") or [])))


def episodes(summary: Mapping[str, Any]) -> dict[str, Any]:
    """The sheet of the Episodes built, as the situation's is made: each line (an Episode and its revisions) with its
    best design share, its best refine and its weight, the sum of the weights, the share 1 - 1/sqrt(1 + held), and
    what the credit would gain from a new Episode whose design takes the whole of its most ("a_full_design_adds")
    and from a refine that earns all it can for the line that has the most room ("a_full_refine_adds", None while
    no Episode is built), where everything else stands unchanged."""

    lines = _lines(summary.get("built") or [])
    weight = math.fsum(line["weight"] for line in lines)
    claims_share, scale = _claims_share(summary)
    sussed = _situation_share(summary)
    now = _whole(claims_share, sussed, _knowing(weight), scale)

    def adds(more: float) -> float:
        return _whole(claims_share, sussed, _knowing(weight + more), scale) - now

    room = max((SETTINGS["refined"] * (1.0 - line["refined"]) for line in lines), default=None)
    return {
        "lines": lines,
        "held": weight,
        "share": _knowing(weight),
        "a_full_design_adds": adds(SETTINGS["designed"]),
        "a_full_refine_adds": None if room is None else adds(room),
    }


def credit(summary: Mapping[str, Any]) -> float:
    """The root's credit as it stands: the claims' part, the situation's part and the part of the Episodes built, as
    an offset product.

    With c the claims' ``held`` over their ``most`` (0 while no claim is named), s the situation's share, e the share
    of the Episodes built, K from epsilon, w the situation's weight and v that of the Episodes built:
    scale * ((1 + K*c) * (1 + K*s) ** w * (1 + K*e) ** v - 1) / ((1 + K) ** (1 + w + v) - 1), where scale is
    ``most`` of the claims, or 1 while none is named.
    """

    claims_share, scale = _claims_share(summary)
    return _whole(claims_share, _situation_share(summary), _episodes_share(summary), scale)
