"""The root Episode's credit: one total, of sussing credit, task credit, forecast credit and what the Episodes it built are worth.

Nobody commissions the root, so nobody above it says what counts as closer.
Three kinds of credit say it, each scored on its own principle, beside what the
Episodes it had built are worth, and the credit combines them into
one total, the root's overall progress; the kinds are a breakdown of it, so the
root can weigh one choice against another.

Sussing credit. What the task provides (a tool, a file of data, anything
else) becomes an item of the root's situation once the root susses it out in
the words of the task statement, or in words a command of the run printed. An
item is fixed once sussed out. It weighs SETTINGS["named"] once sussed out, and
SETTINGS["tried"] more once a command the root carried out has used it (its
mark stood in the command and the command exited 0). Each part whose quoted
words code found weighs SETTINGS["part"] more: of an item, what it can show
for each measure (a result for it, which thing is the subject, or neither), what
it says it covers and what it says it leaves out; the subject, once, each
condition the statement puts on what counts, each entry of what it says must
be handed in, and the judge (who or what will score the work, named once with
the statement's words it is read from). The situation's held is
the sum of the weights and its share is 1 - 1/sqrt(1 + held), so the same item
or part again adds nothing and each further one adds less than the one before.
With one measure of weight 1 named (scale 3) and nothing else, the subject
and two conditions bring the credit to 0.092; an item sussed out beside them
brings it to 0.122, and its can_show for that measure to 0.134.

Task credit. The measures' own sheets: the quantities the task statement says the
work is judged on, named once and then fixed, beside the truths the task
returns during the run (a scorer that answers submissions, say), each telling
about one measure or several. A truth's "measure" is one name or a list of names,
and ``told_about`` is the one reading of it. Every row is a task score that
reached a measure through a statistical test: its grader filled that test's
sheet, and the test's own interpretation read the sheet as certainty, a number
from 0 to 1 that means the same whatever the test (scores over splits and a
count out of a number tried each reach it from their own range in their own
way; one measurement states its own low certainty; a grader a built Episode
wrote for a kind of result no library test covers states its certainty in its
sheet). The row carries that "certainty". This scoring sheet never reads what a
command printed, nor any test's range: it combines certainties, and so scores
task scores of different tests alike.

A task score comes by one of three ways of learning, and each is a column of a
measure's sheet:

  observed    the task's own source of truth returned it (a submission scored)
  calculated  worked out from what the run already has (a model scored on a
              hold-out part of the data the run has, a count)
  simulated   produced by running a model the run built of what the task
              would return

Identical rows are one task score: the same way, test, value and certainty
again adds nothing but what one of them weighs more. A task score weighs its
certainty (a row that states none is one measurement, of that test's
certainty), times the share of it that counts for what it shows of the
requirements named.

What a task score must meet. The subject and the conditions the root named
say what a result may be drawn from and which cases count, and what must be
handed in ("handed_in") says where and in what form the result must be for the
work to be judged; each is a requirement named, read alike. A task score the
run worked out itself (calculated or simulated) by a command the root carried
out holds, for the subject and each condition, what code read of what its
entry said shows it met: words of what a command printed, found there by code
("shown_by"), or a word. It counts by the share of them shown met, each of
the others counting SETTINGS["nothing_shown_counts"] (a quarter: a task score
with nothing shown counts in part, and whole once all are shown), in its
column's held and so in the measure's knowing and "counts", and one that counts
for nothing does not move the measure. Its sheet's "established" says what it
would stand at with every requirement of its best task score shown. One entered as observed is what a truth of the task returned and
counts whole, and so does one that holds no such reading: none was named, or
a built Episode reported it. The sheet says under "requirements" what shows
each met. A column holds the sum of its
weights, and its knowing is 1 - 1/sqrt(1 + held). The columns combine as an
offset product: an empty column does not erase the others, and task scores in
several columns together earn more than the same in one. The observed column
exists for a measure only when a truth names that measure (the sheet's "told_by"
lists those truths); otherwise it is left out of the product and of the count,
and a row entered as observed for that measure (one printed by a step that asked
a truth about another measure) is what the run has in hand, so it counts as
calculated.

Forecast credit. On a measure a truth names, a calculated or simulated task score
is a forecast of what the truth will return. Until a trial returns the truth
after it (an observed task score of that measure brought later than it), it
weighs its certainty, how accurate it is expected to be. From then on it weighs
how accurate it was, ``accuracy``: 1 less the size of (forecast - returned) as
a share of the size of the measure's scale, target - without_work, never below 0
nor above 1, compared with the first observed task score brought after it, the
trial it was a forecast for. A forecast brought after the latest truth has none
yet and keeps its certainty; on a measure no truth names nothing is a forecast.
The sheet lists every forecast compared under "forecasts", with the truth, what
it returned, the gap (returned less forecast) and the accuracy. So the credit
can fall at the go a truth shows a confident forecast wrong: a forecast of
0.877 on a measure from 0 to 0.52 that the truth answers with 0.278 weighs 0.

Moving is the furthest toward the target that task scores have shown the
measure's own quantity: observed ones show it when a truth names the measure,
otherwise calculated ones do. Simulated ones never move a measure: they are what
the run expects, not what is. What the task itself returned counts in full: for
a measure a truth names "counts" is 1. What the run worked out itself counts as
far as the measure is known: for any other measure "counts" is its knowing, so that
one number of the run's own cannot mark a measure reached. "moving_counted" is
moving * counts. The measures' part weighs learning more than scoring:
held = sum over measures of weight * (learning * knowing + scoring * moving_counted),
at most ``most``, (learning + scoring) times the sum of the weights.

A measure held by the judge (HELD_BY_JUDGE) is read the same way, through its
rows; code alone makes them, one each time the stand-in judge reads the file
the judge reads (``episode_support.judging``), a calculated row whose value lies
between the share of the file's pieces backed by what a command printed and the
share backed or said by an answer written blind, with the certainty that range
gives. Only the rows of the latest reading made stand: they are of the file as
it is now.

Established is how far a measure is established toward its target, from 0 to
1, and it is what the root's stop rule reads: the highest, over the task scores
that move the measure (the observed ones for a measure a truth names, otherwise
the calculated ones), of that score's progress, how far its value has moved
from without_work toward the target (the reading moving takes, from 0 to 1),
times the weight its row has in its column: its certainty as its test stated it,
times the share of the requirements named its entry shows met. So for a question
with one answer and a target of 1, it is the certainty of the right answer; for
a score to be made better, how far the score has moved times how certain it is.
One measurement counts by the low certainty its test states, so the same value
repeated over splits is established further; a score not shown to meet what was
asked adds nothing. The sheet says it under "established" with what it was made
of: the score, its progress, its weight, its certainty, the share of the
requirements shown met and the requirements not shown.

What the Episodes built are worth. The root is paid for a better Episode, as
it is paid for sussing out what the task provides, and this part is made the
way the situation's is. A revision stands on the line of the Episode it revised,
and a line counts its best design share, which the root reads on its own scale
from the shares the design's report gives for each level of its tests
(``designed_share``, 0 for a design that failed). The design's tests set the
most a line can be worth, SETTINGS["designed"] times that share, and the line
earns it as its runs bring back what was asked of them:

  weight = designed * best design share * (design_alone + (1 - design_alone) * brought)

where ``brought``, from 0 to 1, is the share of the pieces asked of the line's
Episodes that a run has brought back as the found thing itself. The pieces asked
are what the reports hold, every piece under found or not_settled; one is
brought back when it stands under found as the found thing itself, neither one
of the outcome words (``report_reading.outcome_of``) nor empty. A failed run
brought nothing and asked nothing. A piece counts once on a line, by its name,
whichever run or revision brought it and whatever it held, and a line keeps the
best ``brought`` it has stood at. So an Episode never run weighs design_alone
of what its design says it can be worth, one whose runs brought back every
piece asked weighs all of it, a better design share raises both, a design of the
same Episode again adds only what it improved, and nothing in this part can
fall. The root looks nothing up to confirm a found piece: it takes what came up
in the form it asked for. Its held is the sum over the lines, and its share is
1 - 1/sqrt(1 + held): each further gain adds less than the one before.
``episodes`` is its sheet, saying what the design of a new Episode at full share
would add on the go it comes back ("a_full_design_adds") and what the runs of
the Episodes built would add by bringing back every piece asked of them not
brought back yet ("pieces_found_add").

The credit. With c = held / most (0 while no measure is named), s the
situation's share, e the share of the Episodes built, K = (1 - epsilon) /
epsilon, w = SETTINGS["situation_weight"] and v = SETTINGS["episodes_weight"]:

  credit = scale * ((1 + K*c) * (1 + K*s) ** w * (1 + K*e) ** v - 1) / ((1 + K) ** (1 + w + v) - 1)

where scale is ``most``, or 1 while no measure is named. Like the columns of a
measure's sheet, no part erases another and together they earn more than the
sum of each alone; sussing out what the task provides, and having Episodes
built, earn whether or not the measures are named; and the credit reaches scale
only with every part full. While the measures are named the credit is a straight
line in held, of slope ``per_held(s, e)``, so what a measure's sheet says a task
score adds is exact.

Each column that counts says under "a_new_piece_adds" what the credit would
gain from one more different single measurement in it, where the measure and
the situation stand unchanged: the measure's weight * (learning, plus scoring *
moving for a measure no truth names) * (its knowing with that column's held
raised by one measurement's certainty, less its knowing now) * per_held(s). It leaves
out any further moving it shows, which depends on its value; for a
column left out it is None. ``situation`` says what sussing out one more item
and what the first use of an item would add.

A worked example, with the settings as they stand (named 0.5, tried 0.5,
situation_weight 0.25, designed 0.5, episodes_weight 0.25,
epsilon 0.5 so K = 1, learning 2, scoring 1, and a single measurement's
certainty 0.5 as statistical_tests states it), every number worked out by this
code, with no Episode built and no part of an item or a measure counted (each
would add SETTINGS["part"] to the situation's weights, as above). A statement offers a search tool and a file of
cases; no measure is named yet, so the scale is 1.

  the tool sussed out with the statement's words: held 0.5, share 0.184, credit 0.024
  one command that used it and exited 0: held 1.0, share 0.293, credit 0.036
  the file of cases sussed out: held 1.5, share 0.367, credit 0.045; one more
    would now add 0.006, and so would the first use of the file

Then one measure of weight 1, error on held-out cases, lower better,
without_work 0.5, target 0.1, so the way is 0.4, which the truth of a scorer
that answers submissions names, so there are three columns. The measures' share
starts at 0, and the credit is 3 * ((1.367 ** 0.25) - 1) / 1.828 = 0.134.

  scores_over_splits([0.29, 0.31, 0.30, 0.28, 0.32]), calculated: value 0.30,
    range 0.2804 to 0.3196, which that test reads as certainty 1 - 0.0393 / 0.4
    = 0.902, its weight; column knowing
    0.275, measure knowing 0.039, moving 0 (only observed rows move a measure a
    truth names), held 0.079, credit 0.18. A new single measurement would now
    add 0.04 in the observed or the simulated column, and 0.013 in the
    calculated one
  single_measurement(0.28), simulated: measure knowing 0.073, held 0.145, credit
    0.22
  single_measurement(0.32), observed: the two before it are now forecasts its
    trial answered, weighing their accuracy, 0.95 and 0.9; measure knowing
    0.134, moving (0.5 - 0.32) / 0.4 = 0.45, counted in full, held 0.718,
    credit 0.558; gap
    0.32 - 0.30 = 0.02
  the same observed 0.32 again: nothing changes

With nothing sussed out the same three task scores give credit 0.043, 0.08 and 0.392:
the situation's 0.045 alone and the measures' 0.392 alone are 0.437, and
together they are 0.558. Had no truth named the measure, the calculated piece
alone would give knowing 0.092 and moving 0.5, counted 0.5 * 0.092 = 0.046,
held 0.229, credit 0.269 with the situation above.

The Episodes built, with one measure of weight 1 named (scale 3), no task score
and one item sussed out and used: the credit is 0.109; a first design at full
share adds 0.02 (0.129) on the go it comes back, and runs of it that bring back
every piece asked of them add 0.055 more (0.184); a revision of it at no better
share adds nothing.
"""

from __future__ import annotations

import math
from typing import Any, Mapping, Sequence

from gpal.episodic_workflow.episode_support.statistical_tests import TESTS, single_measurement

# The ways of learning, each a column of a measure's sheet; OBSERVED is the task's own truth.
OBSERVED, CALCULATED, SIMULATED = "observed", "calculated", "simulated"
WAYS = (OBSERVED, CALCULATED, SIMULATED)
# The subject (which particular thing the task's result concerns) and the conditions (what the statement says counts),
# each named once beside the measures, and the parts of an item of the situation that say what it can show for each
# measure, what it covers and what it leaves out.
SUBJECT, CONDITIONS = "subject", "conditions"
# What the task statement says must be handed in for the work to be judged (its file, where it goes, its form): named
# once beside the conditions, in the form a condition has, and counted and kept as a condition is. A requirement on
# the answer itself, not on what it is drawn from, so a piece of its own.
HANDED_IN = "handed_in"
CAN_SHOW, COVERS, LEAVES_OUT = "can_show", "covers", "leaves_out"
# Where an item, or the summary for the subject and the conditions, keeps the entries of those parts whose words code
# found, each as "<part>[<index>]": the parts are kept as the root's model gave them, and only these are paid for.
PARTS_FOUND = "parts_found"
# Where a row of the root's own enter holds, for the subject and each condition named, what code read of what the
# entry said shows it met: "shown_by" (the go and the words of what a command printed, found there by code), or a word.
MEETS = "meets"
# Who or what will score the work and against what, the file it reads and the statement's words that say how it scores
# or that it is inferred from: named once beside the measures, fixed once made, and a part sussing credit pays for.
# A measure marked HELD_BY_JUDGE has its truth with that judge, not returned during the work: a share from 0 to 1 of
# what the judge would count, whose rows code makes from the stand-in judge's reading of the file (JUDGED, where a go's
# outcome holds each reading made after it), never from an enter.
JUDGE, HELD_BY_JUDGE, JUDGED = "judge", "held_by_judge", "judged"


def held_by_judge(measure: Mapping[str, Any]) -> bool:
    """Whether a measure's truth is with the judge."""

    return measure.get(HELD_BY_JUDGE) is True


def requirement_names(held: Mapping[str, Any]) -> list[str]:
    """The names of what a task score must meet, as ``held`` (the summary, or what the task read again gives) holds
    them: "subject" when a subject is named, each condition by its name, and each entry of what must be handed in."""

    named = [*(held.get(CONDITIONS) or ()), *(held.get(HANDED_IN) or ())]
    return ([SUBJECT] if held.get(SUBJECT) else []) + [entry["name"] for entry in named]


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
    # What each part whose quoted words code found weighs: of an item, what it can show for a measure (each measure
    # once), what it says it covers and what it says it leaves out; the subject, once, and each condition.
    "part": 0.25,
    # The power the situation's part takes in the offset product with the measures' part.
    "situation_weight": 0.25,
    # What a built Episode weighs for each 1 of its design's share.
    "designed": 0.5,
    # The share of what an Episode can be worth that its design holds before any run has brought a piece back; the rest
    # it earns as its runs bring back the pieces asked of it as the found thing itself. To be tuned.
    "design_alone": 0.2,
    # What each level of a design's tests weighs in the share the root reads of it: what the folder does counts for
    # more than what its files say, a real run most. And the fraction of that share kept for the criteria share (how
    # far the folder carries what its request hands over and its reports tell apart what its parent must choose
    # between). All to be tuned.
    "design_static": 1.0,
    "design_scripted": 2.0,
    "design_real": 4.0,
    "design_criteria": 1.0 / 3.0,
    # The power the part of the Episodes built takes in the offset product, as the situation's does.
    "episodes_weight": 0.25,
    # What a task score the run worked out itself counts for, as a share of its weight, for each requirement named
    # (the subject, each condition, each thing handed in) that nothing it holds shows met. At 0 a root that entered a
    # score of 0.684 with none shown saw established stay at 0, its stop drawing near with nothing gained, and was
    # stopped while trying to show them; at 0.25 an entry is itself a gain (0.085 there), which renews the stop's
    # patience, and each requirement then shown is a further gain (0.342 with all three). To be tuned.
    "nothing_shown_counts": 0.25,
}

MEANING = (
    "One total, of three kinds of credit, each scored on its own principle, and what the Episodes you built are worth. Sussing credit: each thing the task "
    "provides that you sussed out (a tool, a file of data, anything else) is an item of your situation, quoted from "
    "the task statement or from what a command printed; it weighs 0.5 once sussed out and 0.5 more once a command you "
    "carried out used it and exited 0; each part whose words code found weighs 0.25 more (what an item can show for "
    "each measure, what it covers, what it leaves out; the subject, once, each condition, and the judge); the "
    "situation's share is 1 - 1/sqrt(1 + the sum of the weights), and the same item or part again adds nothing. Task credit: how many task scores your measures hold and how far they have shown them "
    "toward their targets. A task score reached a measure through its statistical test, whose grader filled that "
    "test's sheet, by one of three ways of learning, each a column of the measure's sheet: observed (the task's own "
    "truth returned it, such as a submission scored), calculated (worked out from what the run already has) and "
    "simulated (from running a model the run built of what the task would return). The same task score again adds "
    "nothing. A task score weighs its certainty, a number from 0 to 1 its test states (one measurement 0.5); a "
    "column's knowing is 1 - 1/sqrt(1 + the sum of its weights), and the columns combine as an offset product with "
    "K = 1, so an empty column erases nothing. The observed column exists only for a measure a truth names. Moving is "
    "the furthest toward the target that observed task scores have shown a measure a truth names, otherwise "
    "calculated ones; what the task returned counts in full, what you worked out as far as the measure is known. A "
    "task score you worked out yourself weighs the share of the subject, the conditions and what is handed in that "
    "its entry shows met in what a command printed, each one not shown counting a quarter. The "
    "measures hold the sum of weight * (2 * knowing + moving_counted), at most 3 times the sum of the weights. Forecast "
    "credit: on a measure a truth names, a calculated or simulated task score is a forecast of what the truth will "
    "return. Until a trial returns the truth after it, it weighs its certainty, how accurate it is expected to be; "
    "once the first observed task score after it exists, it weighs how accurate it was: 1 - |forecast - returned| / "
    "|target - without_work|, from 0 to 1. For example, a measure from 1.1 down to 0.3, a forecast of 0.372 and a "
    "later truth of 0.344 weigh 1 - 0.028 / 0.8 = 0.965; a forecast of 0.877 on a measure from 0 to 0.52 with a later "
    "truth of 0.278 weighs 0, so the credit can fall when a truth shows a confident forecast wrong. What the Episodes "
    "you built are worth: an Episode and its revisions count once, at most 0.5 times their best design's share (read "
    "from the share its design's report gives for each level of its tests, a real run counting most); "
    f"it weighs {SETTINGS['design_alone']:g} of that before any run brings a piece back, and the rest as the share of "
    "the pieces its runs' reports held that a run brought back as the found thing itself, not as a word such as "
    "not_looked; a piece counts once by its name, and the best share stood at is kept; "
    "the share is 1 - 1/sqrt(1 + the sum of the weights). Your credit is one total: scale * ((1 "
    "+ c) * (1 + s) ** 0.25 * (1 + e) ** 0.25 - 1) / (2 ** 1.5 - 1), with c what the measures hold over their most (0 "
    "before any measure is named), s the situation's share, e that of the Episodes built and scale the most, or 1 "
    "before any measure is named; zero means nothing sussed out, no Episode built and no task score held. For "
    "example, with a tool sussed out with the statement's words, credit 0.024; one command that used it, 0.036."
)


def _share(measure: Mapping[str, Any], value: float) -> float:
    """How far ``value`` stands from the measure's value with no work toward its target, between 0 and 1."""

    if math.isnan(value):
        return 0.0
    without_work, target = float(measure["without_work"]), float(measure["target"])
    if target == without_work:
        reached = value >= target if measure["better"] == "higher" else value <= target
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


def shown_share(row: Mapping[str, Any]) -> float:
    """The share of its weight a task score counts for by what it shows of the requirements named.

    A task score the run worked out itself (calculated or simulated) counts by the share of the requirements its
    entry shows met, each of the others counting SETTINGS["nothing_shown_counts"]. One entered as observed is what a
    truth of the task returned, and one that holds no reading of requirements (none was named, or a built Episode
    reported it) counts whole."""

    readings = row.get(MEETS)
    if row.get("way", CALCULATED) == OBSERVED or not readings:
        return 1.0
    shown = sum(1 for reading in readings.values() if "shown_by" in reading) / len(readings)
    return shown + (1.0 - shown) * SETTINGS["nothing_shown_counts"]


def _column(measure: Mapping[str, Any], rows: Sequence[Mapping[str, Any]], weights: Sequence[float] | None = None) -> dict[str, Any]:
    """One way's column: its different task scores, the sum of their weights, its knowing and its latest one. One
    weighs its certainty, or the weight given for its row (a forecast's accuracy once its trial has returned); the
    same task score again weighs the most any of its rows weighs, so one entered again showing more of what is
    required counts for that."""

    pieces: dict[tuple[Any, ...], float] = {}
    for at, row in enumerate(rows):
        weight = _certainty(row) if weights is None else weights[at]
        pieces[_piece(row)] = max(pieces.get(_piece(row), weight), weight)
    held = sum(pieces.values(), 0.0)
    return {"pieces": len(pieces), "held": held, "knowing": _knowing(held), "latest": _latest(rows[-1] if rows else None)}


def _combined(knowings: Sequence[float]) -> float:
    """The columns' knowing combined as an offset product, scaled so that every column full is 1."""

    k = (1.0 - SETTINGS["epsilon"]) / SETTINGS["epsilon"]
    return (math.prod(1.0 + k * knowing for knowing in knowings) - 1.0) / ((1.0 + k) ** len(knowings) - 1.0)


def _k() -> float:
    return (1.0 - SETTINGS["epsilon"]) / SETTINGS["epsilon"]


def _whole(measures_share: float, situation_share: float, episodes_share: float, scale: float) -> float:
    """The credit from the measures' share of the most they can hold, the situation's share and the share of the
    Episodes built: an offset product, scaled so that all three full is ``scale``."""

    k, w, v = _k(), SETTINGS["situation_weight"], SETTINGS["episodes_weight"]
    earned = (1.0 + k * measures_share) * (1.0 + k * situation_share) ** w * (1.0 + k * episodes_share) ** v
    return scale * (earned - 1.0) / ((1.0 + k) ** (1.0 + w + v) - 1.0)


def scale_of(measure: Mapping[str, Any]) -> float:
    """The scale a test's sheet is read for when it is a task score on ``measure``: the way from its without_work to its target."""

    return float(measure["target"]) - float(measure["without_work"])


def certainty_for(measure: Mapping[str, Any], sheet: Mapping[str, Any]) -> dict[str, Any]:
    """How certain a sheet of a library test is as a task score on ``measure``, as that sheet's own test reads it."""

    return TESTS[sheet["test"]].certainty(dict(sheet), scale_of(measure))


def per_held(situation_share: float, episodes_share: float = 0.0) -> float:
    """What the credit gains for each 1 the measures' part, ``held``, gains, while the measures are named: the credit is
    a straight line in ``held`` with this slope, so one more piece pays it exactly times what it adds to ``held``."""

    k, w, v = _k(), SETTINGS["situation_weight"], SETTINGS["episodes_weight"]
    return k * (1.0 + k * situation_share) ** w * (1.0 + k * episodes_share) ** v / ((1.0 + k) ** (1.0 + w + v) - 1.0)


def _new_piece_adds(
    measure: Mapping[str, Any],
    columns: Mapping[str, dict[str, Any]],
    counted: Sequence[str],
    way: str,
    moving_by_knowing: float,
    situation_share: float,
    episodes_share: float,
) -> float:
    """What the credit gains from one more different single measurement in ``way``'s column, where the measure stands
    unchanged: the knowing it adds, paid for itself and, for the moving that counts as far as the measure is known
    (``moving_by_knowing``, 0 when it counts in full), for that moving too, times what each 1 of ``held`` pays."""

    now = _combined([columns[each]["knowing"] for each in counted])
    raised = _combined(
        [_knowing(columns[each]["held"] + _one_measurement()) if each == way else columns[each]["knowing"] for each in counted]
    )
    gain = float(measure["weight"]) * (SETTINGS["learning"] + SETTINGS["scoring"] * moving_by_knowing) * (raised - now)
    return gain * per_held(situation_share, episodes_share)


def told_about(truth: Mapping[str, Any]) -> list[str]:
    """The names of the measures a truth tells about. Its "measure" is one measure's name, as every truth was named before a
    truth could tell about several, or a list of names; every reader of it goes through here, so the two cannot be
    read differently."""

    named = truth["measure"]
    return [named] if isinstance(named, str) else list(named)


def accuracy(measure: Mapping[str, Any], forecast: float, observed: float) -> float:
    """How accurate a forecast was: 1 less the size of (forecast - observed) as a share of the size of the measure's
    scale, from its without_work to its target; never below 0 nor above 1."""

    way = abs(scale_of(measure))
    if way == 0.0:
        return 1.0 if forecast == observed else 0.0
    return min(max(1.0 - abs(forecast - observed) / way, 0.0), 1.0)


def _forecasts(measure: Mapping[str, Any], own: Sequence[Mapping[str, Any]]) -> dict[int, dict[str, Any]]:
    """Each forecast of a measure a truth names that its trial has answered, by its place among the measure's rows: a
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
            "accuracy": accuracy(measure, value, returned),
        }
    return compared


def _measure_sheet(
    measure: Mapping[str, Any], own: Sequence[Mapping[str, Any]], told_by: list[str], situation_share: float, episodes_share: float
) -> dict[str, Any]:
    """The sheet of one measure from its rows; ``told_by`` names the truths the task returns that tell about it."""

    told = bool(told_by)
    # For a measure a truth names, a calculated or simulated task score is a forecast of what the truth will return:
    # it weighs its certainty until a later trial returns the truth, and from then on how accurate it was.
    compared = _forecasts(measure, own) if told else {}
    by_way: dict[str, list[Mapping[str, Any]]] = {way: [] for way in WAYS}
    weights: dict[str, list[float]] = {way: [] for way in WAYS}
    for at, row in enumerate(own):
        way = row.get("way", CALCULATED)
        way = CALCULATED if way == OBSERVED and not told else way
        by_way[way].append(row)
        # A task score the run worked out counts by the share of the requirements named it shows met.
        weights[way].append((compared[at]["accuracy"] if at in compared else _certainty(row)) * shown_share(row))
    columns = {way: _column(measure, by_way[way], weights[way]) for way in WAYS}
    counted = WAYS if told else (CALCULATED, SIMULATED)
    # A task score that counts for nothing shows nothing of where the measure stands.
    moves = [row for row in by_way[OBSERVED if told else CALCULATED] if shown_share(row) > 0.0]
    moving = max((_share(measure, float(row["value"])) for row in moves), default=0.0)
    knowing = _combined([columns[way]["knowing"] for way in counted])
    # What the task returned counts in full; what the run worked out itself, as far as the measure is known.
    counts = 1.0 if told else knowing
    for way, column in columns.items():
        moving_by_knowing = 0.0 if told else moving
        adds = _new_piece_adds(measure, columns, counted, way, moving_by_knowing, situation_share, episodes_share) if way in counted else None
        column["a_new_piece_adds"] = adds
    worked_out = columns[CALCULATED]["latest"] or columns[SIMULATED]["latest"]
    observed = columns[OBSERVED]["latest"]
    moving_way = OBSERVED if told else CALCULATED
    return {
        "told_by": told_by,
        "columns": columns,
        "left_out": [way for way in WAYS if way not in counted],
        "knowing": knowing,
        "moving": moving,
        "counts": counts,
        "moving_counted": moving * counts,
        # Where it stands beside where it started and where it is going, so a value in another unit than the measure's
        # own (a share entered for a measure that is a count) shows where it is read.
        "stands_at": moves[-1]["value"] if moves else None,
        "without_work": measure["without_work"],
        "target": measure["target"],
        "gap": float(observed["value"]) - float(worked_out["value"]) if observed and worked_out else None,
        "runs": len({(row["episode"], row["run"]) for row in own}),
        "forecasts": list(compared.values()),
        "requirements": _requirements(own),
        "established": _established(measure, by_way[moving_way], weights[moving_way]),
    }


def _not_shown(row: Mapping[str, Any]) -> list[str]:
    """The requirements named that a row the run worked out itself does not show met; [] for any other row."""

    if row.get("way", CALCULATED) == OBSERVED:
        return []
    return [name for name, reading in (row.get(MEETS) or {}).items() if "shown_by" not in reading]


def _established(measure: Mapping[str, Any], rows: Sequence[Mapping[str, Any]], weights: Sequence[float]) -> dict[str, Any]:
    """How far the measure is established toward its target, with what it was made of: the highest, over the rows
    that move it (``rows``, with each one's weight in its column), of the row's progress times its weight. The first
    such row on a tie; 0, with no score, while no row moves the measure."""

    best: dict[str, Any] = {"value": 0.0, "score": None}
    for row, weight in zip(rows, weights):
        if shown_share(row) <= 0.0:
            continue
        progress = _share(measure, float(row["value"]))
        if best["score"] is None or progress * weight > best["value"]:
            # What it would stand at with every requirement of this row shown: the same formula at a share of 1.
            whole = progress * weight / shown_share(row)
            best = {
                "value": progress * weight,
                **({"with_all_shown": whole} if shown_share(row) < 1.0 else {}),
                "score": row["value"],
                "progress": progress,
                "weight": weight,
                "certainty": _certainty(row),
                "requirements_shown": shown_share(row),
                "not_shown": _not_shown(row),
                "test": row.get("test", "single_measurement"),
                "way": row.get("way", CALCULATED),
                "go": row.get("go"),
            }
    return best


def _requirements(own: Sequence[Mapping[str, Any]]) -> dict[str, dict[str, Any]]:
    """Each requirement named, as the measure's task scores the run worked out itself read it: what shows it met in
    the latest of them that shows it, else what the latest of them said for it (its word, or what it gave with why
    that shows nothing), and how many of them show it met of how many hold a reading of it; {} when none does."""

    worked_out = [row for row in own if row.get("way", CALCULATED) != OBSERVED and row.get(MEETS)]
    shown: dict[str, dict[str, Any]] = {}
    for name in dict.fromkeys(name for row in worked_out for name in row[MEETS]):
        readings = [row[MEETS][name] for row in worked_out if name in row[MEETS]]
        showing = [reading for reading in readings if "shown_by" in reading]
        if showing:
            said = {"shown_by": {part: showing[-1]["shown_by"][part] for part in ("go", "text")}}
        elif "word" in readings[-1]:
            said = {"word": readings[-1]["word"]}
        else:
            said = {"not_shown": readings[-1]["why"], "said": readings[-1]["said"]}
        shown[name] = {**said, "rows_showing_it": f"{len(showing)} of {len(readings)}"}
    return shown


def sheets(
    measures: Sequence[Mapping[str, Any]],
    rows: Sequence[Mapping[str, Any]],
    truths: Sequence[Mapping[str, Any]] = (),
    situation_share: float = 0.0,
    episodes_share: float = 0.0,
) -> dict[str, dict[str, Any]]:
    """For each measure by name: the truths that tell about it, its three columns, knowing, moving, the moving counted, where it stands
    beside its without_work and target, the gap and how many runs showed it.

    ``rows`` are in the order they were entered, so a column's latest piece is its last row. A row whose value is
    None (a sheet with nothing to give a value from) is no task score. "told_by" names the truths that tell about the
    measure, as ``told_about`` reads them, and "left_out" the columns that do not count for it: "observed" when no
    truth tells about it. "stands_at" is the latest value of the rows that move the measure, and "gap" the latest
    observed value less the latest calculated one (else simulated), None unless both. "counts" is how far the
    measure's moving counts: 1 for a measure a truth tells about, its knowing for any other; "moving_counted" is moving *
    counts, the part of moving ``held`` counts. Each column holds "a_new_piece_adds": what ``held`` would gain from
    one more different single measurement in it, where the measure stands unchanged, read in credit, where the
    situation's share is ``situation_share`` and that of the Episodes built ``episodes_share``; None for a column
    left out.
    """

    return {
        measure["name"]: _measure_sheet(
            measure,
            [row for row in rows if row["measure"] == measure["name"] and row["value"] is not None],
            [truth["name"] for truth in truths if measure["name"] in told_about(truth)],
            situation_share,
            episodes_share,
        )
        for measure in measures
    }


def held(measures: Sequence[Mapping[str, Any]], rows: Sequence[Mapping[str, Any]], truths: Sequence[Mapping[str, Any]] = ()) -> float:
    """The sum over measures of weight * (learning * knowing + scoring * moving_counted), moving_counted being moving
    for a measure a truth tells about and moving * knowing for any other."""

    shown = sheets(measures, rows, truths)
    learning, scoring = SETTINGS["learning"], SETTINGS["scoring"]
    return sum(
        (
            float(measure["weight"]) * (learning * shown[measure["name"]]["knowing"] + scoring * shown[measure["name"]]["moving_counted"])
            for measure in measures
        ),
        0.0,
    )


def most(measures: Sequence[Mapping[str, Any]]) -> float:
    """The most the credit can be, and the most ``held`` can be, for every measure fully known and fully moved:
    (learning + scoring) times the sum of the weights; 1 while no measure is named, the most the situation alone can
    bring the credit to then."""

    if not measures:
        return 1.0
    return (SETTINGS["learning"] + SETTINGS["scoring"]) * sum((float(measure["weight"]) for measure in measures), 0.0)


def least_counts(measure: Mapping[str, Any]) -> float:
    """The "counts" one first single measurement, worked out by the run itself, gives a measure no truth tells about:
    the least the root's stop rule takes a measure's factor to be, so that a measure with no task score yet does not make
    the smallest gain worth having 0."""

    first = {"measure": measure["name"], "value": measure["without_work"], "way": CALCULATED, "episode": "", "run": 1}
    return sheets([measure], [first])[measure["name"]]["counts"]


def _found(held: Mapping[str, Any], part: str) -> list[Any]:
    """The entries of ``part`` of an item, or of the summary's subject or conditions, whose words code found
    (PARTS_FOUND)."""

    found, entries = set(held.get(PARTS_FOUND) or ()), held.get(part)
    return [entry for index, entry in enumerate(entries if isinstance(entries, list) else ()) if f"{part}[{index}]" in found]


def item_parts(item: Mapping[str, Any]) -> int:
    """How many parts of an item code found the quoted words of: each measure it can show something for, what it covers
    and what it leaves out, each once."""

    return len({entry["measure"] for entry in _found(item, CAN_SHOW)}) + bool(_found(item, COVERS)) + bool(_found(item, LEAVES_OUT))


def subject_and_conditions_parts(summary: Mapping[str, Any]) -> int:
    """How many parts of the subject and the conditions code found the quoted words of: the subject, once, each
    condition, each entry of what must be handed in, and the judge, which is held only once its words are found."""

    judged = bool(summary.get(JUDGE))
    return bool(_found(summary, SUBJECT)) + len(_found(summary, CONDITIONS)) + len(_found(summary, HANDED_IN)) + judged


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


def _subject_and_conditions_held(summary: Mapping[str, Any]) -> dict[str, Any]:
    """The weight the subject and the conditions add to the situation, read from the task statement as sussing out
    is, and how many of their parts were found."""

    parts = subject_and_conditions_parts(summary)
    return {"weight": SETTINGS["part"] * parts, "parts": parts}


def _sussed_weight(summary: Mapping[str, Any]) -> float:
    held = [*_situation_held(summary.get("situation") or []), _subject_and_conditions_held(summary)]
    return math.fsum(entry["weight"] for entry in held)


def _measures_share(summary: Mapping[str, Any]) -> tuple[float, float]:
    """The measures' part as a share of the most it can hold (0 while no measure is named), and the scale of the credit:
    the most the measures can hold, or 1 while none is named."""

    measures = summary.get("measures") or []
    if not measures:
        return 0.0, 1.0
    return held(measures, summary.get("rows") or [], summary.get("truths") or []) / most(measures), most(measures)


def _situation_share(summary: Mapping[str, Any]) -> float:
    return _knowing(_sussed_weight(summary))


def situation(summary: Mapping[str, Any]) -> dict[str, Any]:
    """The situation's sheet: each item sussed out with its weight, whether a command has used it and how many of its
    parts were found, what the subject and the conditions weigh, the sum of the weights, the share 1 - 1/sqrt(1 + held),
    and what the credit would gain from one more item ("noting_one_more_adds"), from the first use of an item not yet
    used ("trying_one_adds", None while every item has been used) and from one more part found ("a_part_adds"),
    where everything else stands unchanged."""

    items = _situation_held(summary.get("situation") or [])
    subject_and_conditions = _subject_and_conditions_held(summary)
    weight = _sussed_weight(summary)
    measures_share, scale = _measures_share(summary)
    built = _episodes_share(summary)
    now = _whole(measures_share, _knowing(weight), built, scale)

    def adds(more: float) -> float:
        return _whole(measures_share, _knowing(weight + more), built, scale) - now

    untried = any(not item["tried"] for item in items)
    return {
        "items": items,
        "subject_and_conditions": subject_and_conditions,
        "held": weight,
        "share": _knowing(weight),
        "noting_one_more_adds": adds(SETTINGS["named"]),
        "trying_one_adds": adds(SETTINGS["tried"]) if untried else None,
        "a_part_adds": adds(SETTINGS["part"]),
    }


def designed_share(design: Any) -> float:
    """What a design go's report is worth to the Episode it built, from 0 to 1, read on the root's own scale from
    the shares the report gives: the mean of the levels of its tests, each weighing what SETTINGS says (a level
    never made counts as 0), with the fraction SETTINGS["design_criteria"] kept for the criteria share; 0 for a
    design that failed or reported no levels.

    The root works this out from what came back and never takes the designing Episode's own credit: one design is
    one observation, scored on the scale of the Episode that reads it."""

    levels = design.get("levels") if isinstance(design, Mapping) else None
    if not isinstance(levels, Mapping):
        return 0.0

    def share(level: str) -> float:
        value = levels.get(level)
        return min(max(float(value), 0.0), 1.0) if isinstance(value, (int, float)) and not isinstance(value, bool) else 0.0

    weights = {level: SETTINGS[f"design_{level}"] for level in ("static", "scripted", "real")}
    done = sum(weight * share(level) for level, weight in weights.items()) / sum(weights.values())
    kept = SETTINGS["design_criteria"]
    return (1.0 - kept) * done + kept * share("criteria")


def _lines(built: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """The Episodes built, each revision on the line of the Episode it revised: on each line the best design share of
    any Episode on it, the pieces asked of its Episodes and those brought back found, by name, the best share of the
    asked that were brought back it has stood at ("brought"), and what the line weighs:
    designed * its best design share * (design_alone + (1 - design_alone) * brought).

    Each Episode's runs come as the summary keeps them, {"go", "asked", "found"}: the go of the run, the names of the
    pieces its report held (under found or not_settled) and of those it brought back as the found thing itself. A piece
    counts once on a line, by its name, whichever run or revision brought it. The runs of a line are read in the order of
    their goes and the line keeps the best share it has stood at, so a later run that asks a new piece and does not find
    it lowers nothing; a design of the same Episode again adds only what it improved; and nothing held can fall."""

    lines: dict[str, dict[str, Any]] = {}
    runs: dict[str, list[Mapping[str, Any]]] = {}
    for episode in built:
        line = lines.setdefault(episode["line"], {"line": episode["line"], "episodes": [], "designed": 0.0})
        line["episodes"].append(episode["name"])
        line["designed"] = max(line["designed"], float(episode["designed"]))
        runs.setdefault(episode["line"], []).extend(episode.get("runs") or ())
    alone = SETTINGS["design_alone"]
    for name, line in lines.items():
        asked: set[str] = set()
        found: set[str] = set()
        brought = 0.0
        for run in sorted(runs[name], key=lambda run: run["go"]):
            asked.update(run["asked"])
            found.update(run["found"])
            if asked:
                brought = max(brought, len(found) / len(asked))
        line.update({"asked": sorted(asked), "found": sorted(found), "brought": brought})
        line["weight"] = SETTINGS["designed"] * line["designed"] * (alone + (1.0 - alone) * brought)
    return list(lines.values())


def _episodes_share(summary: Mapping[str, Any]) -> float:
    return _knowing(math.fsum(line["weight"] for line in _lines(summary.get("built") or [])))


def episodes(summary: Mapping[str, Any]) -> dict[str, Any]:
    """The sheet of the Episodes built, as the situation's is made: each line (an Episode and its revisions) with its
    best design share, the pieces asked and brought back, the best share brought back and its weight, the sum of the
    weights, the share 1 - 1/sqrt(1 + held), and, where everything else stands unchanged, what the credit would gain
    on the go the design of a new Episode that takes the whole of its most comes back, before any run of it
    ("a_full_design_adds"), and if the runs of the Episodes already built brought back every piece asked of them that
    none has brought back yet, each line then weighing designed times its best design share ("pieces_found_add"; 0
    with no Episode built). The two are what a design is weighed against a run by."""

    lines = _lines(summary.get("built") or [])
    weight = math.fsum(line["weight"] for line in lines)
    whole_lines = math.fsum(SETTINGS["designed"] * line["designed"] for line in lines)
    measures_share, scale = _measures_share(summary)
    sussed = _situation_share(summary)
    now = _whole(measures_share, sussed, _knowing(weight), scale)

    def adds(more: float) -> float:
        return _whole(measures_share, sussed, _knowing(weight + more), scale) - now

    return {
        "lines": lines,
        "held": weight,
        "share": _knowing(weight),
        "a_full_design_adds": adds(SETTINGS["designed"] * SETTINGS["design_alone"]),
        "pieces_found_add": adds(max(whole_lines - weight, 0.0)),
    }


def credit(summary: Mapping[str, Any]) -> float:
    """The root's credit as it stands: the measures' part, the situation's part and the part of the Episodes built, as
    an offset product.

    With c the measures' ``held`` over their ``most`` (0 while no measure is named), s the situation's share, e the share
    of the Episodes built, K from epsilon, w the situation's weight and v that of the Episodes built:
    scale * ((1 + K*c) * (1 + K*s) ** w * (1 + K*e) ** v - 1) / ((1 + K) ** (1 + w + v) - 1), where scale is
    ``most`` of the measures, or 1 while none is named.
    """

    measures_share, scale = _measures_share(summary)
    return _whole(measures_share, _situation_share(summary), _episodes_share(summary), scale)
