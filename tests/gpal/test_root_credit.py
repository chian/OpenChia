"""Behaviour of the root Episode's credit, the scoring sheet of evidence, and of its reading of a built Episode's report.

The measures, rows, sheets, reports and goes here are made up; the sheets are
filled by the library's real graders. The contracts of the scoring sheet: the
same piece of evidence again adds nothing, a new piece always adds and a
tighter one adds more; evidence in several ways of learning earns more than
the same in one; a measure a truth names cannot reach, by calculated and
simulated evidence alone, the knowing it has with observed evidence too; a
measure no truth names has no observed column, and calculated evidence can fill
it; simulated evidence never moves a measure, and observed evidence alone moves a
measure a truth names; the gap is shown only when both an observed and a worked
out value exist; knowing never falls as evidence comes and never exceeds 1;
the credit never exceeds the most and comes near it only for a measure both known
and moved; what the task returned moves a measure in full, while what the run
worked out itself moves a measure no truth names only as far as it is known, so
such a measure at its target earns more the better it is known, two columns make
the same movement count for more than one, and a run's own two hold-out scores
past the target earn little; "counts" and "moving_counted" on the sheet are
what the credit used;
a new piece never lowers the credit, and with the same evidence a measure shown
further never earns less; what each column says a new piece adds is
what the credit gains when such a piece comes and moves nothing, it falls as
the column fills, and an empty observed column beside a filled calculated one
pays more for one; rows from a child's report, with no sheet, go through;
truths left out are no truths; a truth naming several measures gives each an
observed column that its observed rows fill and move, and a truth that names
one measure by its name alone reads as a list of that one name.

The situation and the credit: noting an item pays, its first use pays once
more and the same again pays nothing, and what the situation sheet says each
would add is what the credit gains; the measures and the situation together earn
more than the sum of each alone; the credit can rise before any measure is
named; the most is reached only with every part full, the Episodes built among
them. What the Episodes built are worth: a design at full share raises the
credit by what the sheet said such a design adds; a revision adds only what it improved on its line, and nothing
falls when another Episode is built; a design that failed or was never graded
is worth nothing, and a design's share is its credit over its most. A run go
whose report brings asked pieces back as the found thing itself raises the
credit, by what the sheet said "pieces_found_add" when it brings back every one;
a run that failed or brought back only words, or the same piece again, adds
nothing; an Episode and its revision share a line; the part never falls when a
later run asks a piece it does not find; with the same pieces brought, a higher
design share is worth more; and what the root is told of the design's own share
is the share the credit uses. Certainty: each test's
interpretation gives a certainty from 0 to 1, more for the surer result of its
own kind; the credit depends on a piece only through its certainty; a test
added with its own interpretation is read with no change to the credit. The
contracts of the measures' sheets read ``held``, the measures' part; what a new
piece adds is read in credit (changed with the situation: it was read in the
measures' part, which was the credit until then).

A child's sheet row: a library sheet whose measurements were printed is taken
with the certainty its test states; a hand-altered sheet, or one whose
measurements no command printed, is only written with why; a row with only a
value is a single measurement; the root calls a test's grader only to compare
and never fills a sheet from a child's numbers; a sheet of the child's own
grader is taken when its measurements were printed and its form is whole, and
marked as graded by it.

Reading a report: a number becomes a row only when the go and command it names
(both counted from 1) are a command the library's terminal tools ran in that
run, as the run recorded the call, and that command printed it. What a child's
own code returned, and what a child expects of a step, is listed as written.
Nothing a child's goes or report hold makes the reading raise.
"""

from __future__ import annotations

import random

import pytest

from gpal.episodic_workflow.episode_support import report_reading, statistical_tests
from gpal.episodic_workflow.episode_support.statistical_tests import (
    count_out_of,
    scores_over_splits,
    single_measurement,
)
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from gpal.episodic_workflow.root import credit as root_credit
from gpal.episodic_workflow.root import task_words as root_words
from gpal.episodic_workflow.root.messages import internal_summary as root_summary
from gpal.episodic_workflow.root.messages import read_from_child as root_read

TASK = "The work is judged on accuracy on the held-out cases and on the seconds one run takes."


def _library(function):
    """The name a recorded tool call carries under "library" for a function bound from the library."""

    return f"{function.__module__}.{function.__qualname__}"


RUN_COMMAND = _library(run_command)


def _measure(name="accuracy", better="higher", without_work=0.5, target=0.9, weight=1.0):
    return {
        "name": name,
        "meaning": f"the {name} of the result",
        "better": better,
        "without_work": without_work,
        "target": target,
        "change_that_matters": 0.01,
        "weight": weight,
        "quoted_from_task": "accuracy on the held-out cases",
    }


def _truth(measure="accuracy"):
    return {"name": "scorer", "what": f"the {measure} a submission scores", "measure": measure, "limit": None, "quoted_from_task": "judged"}


def _row(value, run=1, measure="accuracy", episode="built", go=1, command=1):
    """A row as a child's report gives it: no way, no test, no sheet."""

    return {
        "measure": measure,
        "value": value,
        "episode": episode,
        "run": run,
        "go": go,
        "command": command,
        "exit_code": 0,
        "printed_by": "python evaluate.py",
    }


SECONDS = {"better": "lower", "without_work": 100.0, "target": 20.0}


def _graded(sheet, way, measure="accuracy", run=1, of=None):
    """A row of the root's own enter: the sheet a grader filled, the certainty its test reads it as for the measure
    (``of``, else the measures these cases use by that name), and the way it was learned."""

    of = of or (_measure("seconds", **SECONDS) if measure == "seconds" else _measure(measure))
    return {
        **_row(sheet["value"], run=run, measure=measure, episode="root", go=run),
        "lower": sheet["lower"],
        "upper": sheet["upper"],
        "test": sheet["test"],
        "sheet": sheet,
        **root_credit.certainty_for(of, sheet),
        "way": way,
        "truth": "scorer" if way == "observed" else None,
    }


def _single(value, way, measure="accuracy", run=1):
    return _graded(single_measurement(value), way, measure, run)


def _held(measures, rows, truths=()):
    """What the measures hold: the measures' part of the credit, which these contracts of the measures' sheets are about."""

    return root_credit.held(measures, rows, list(truths))


def _credit(measures, rows, truths=(), situation=(), built=()):
    standing = {"task": TASK, "measures": measures, "rows": rows, "truths": list(truths), "situation": list(situation), "built": list(built)}
    return root_credit.credit(standing)


def _sheet(rows, truths=(), measure=None):
    measure = measure or _measure()
    return root_credit.sheets([measure], rows, list(truths))[measure["name"]]


def test_no_rows_hold_nothing():
    assert _held([_measure()], []) == 0
    assert _held([_measure()], [], [_truth()]) == 0


def test_a_traced_row_raises_the_credit():
    assert _held([_measure()], [_row(0.7)]) > _held([_measure()], [])


def test_the_same_piece_again_adds_nothing_whoever_showed_it():
    measure = _measure()
    for truths in ([], [_truth()]):
        for way in ("observed", "calculated", "simulated"):
            once = [_single(0.7, way, run=1)]
            again = once + [_single(0.7, way, run=2), {**_single(0.7, way, run=3), "episode": "other"}]
            assert _held([measure], again, truths) == pytest.approx(_held([measure], once, truths))
    assert _held([measure], [_row(0.7, episode="a"), _row(0.7, episode="root")]) == pytest.approx(_held([measure], [_row(0.7)]))


def test_a_new_piece_always_adds_and_a_more_certain_one_adds_more():
    measure = _measure()
    start = [_single(0.6, "calculated")]
    one_more = start + [_single(0.65, "calculated", run=2)]
    less_certain = start + [_graded(scores_over_splits([0.45, 0.85, 0.60, 0.70]), "calculated", run=2)]
    more_certain = start + [_graded(scores_over_splits([0.64, 0.66, 0.65, 0.65]), "calculated", run=2)]
    assert less_certain[-1]["certainty"] < more_certain[-1]["certainty"]
    for truths in ([], [_truth()]):
        base = _held([measure], start, truths)
        assert base < _held([measure], one_more, truths)
        assert base < _held([measure], less_certain, truths)
        assert _held([measure], less_certain, truths) < _held([measure], more_certain, truths)


def test_a_piece_of_another_test_adds_by_the_certainty_its_own_test_states():
    """A count out of a number tried and scores over splits reach the same measure, each weighed by the certainty its
    own test reads its sheet as."""

    measure = _measure(without_work=0.0, target=1.0)
    start = [_single(0.6, "calculated")]
    few = start + [_graded(count_out_of(6, 10), "calculated", run=2, of=measure)]
    many = start + [_graded(count_out_of(600, 1000), "calculated", run=2, of=measure)]
    assert _held([measure], start) < _held([measure], few) < _held([measure], many)


def test_evidence_in_two_ways_earns_more_than_the_same_in_one():
    measure = _measure()
    one_way = [_single(0.6, "calculated"), _single(0.62, "calculated", run=2)]
    two_ways = [_single(0.6, "calculated"), _single(0.62, "simulated", run=2)]
    assert _sheet(two_ways)["knowing"] > _sheet(one_way)["knowing"]


def _many(way, count=200, measure="accuracy"):
    """Many different, tight pieces of one way."""

    return [_graded(scores_over_splits([0.6 + i * 1e-4] * 3), way, measure, run=i + 1) for i in range(count)]


def test_a_measure_a_truth_names_cannot_reach_by_worked_out_evidence_what_it_knows_with_observed_evidence_too():
    worked_out = _many("calculated") + _many("simulated")
    with_observed = worked_out + [_single(0.6, "observed")]
    alone = _sheet(worked_out, [_truth()])
    assert alone["left_out"] == []
    assert alone["knowing"] < _sheet(with_observed, [_truth()])["knowing"]
    assert alone["knowing"] < _sheet(_many("observed") + worked_out, [_truth()])["knowing"]


def test_with_no_truth_for_a_measure_the_observed_column_is_left_out_and_worked_out_evidence_can_fill_it():
    worked_out = _many("calculated") + _many("simulated")
    untold = _sheet(worked_out)
    told = _sheet(worked_out, [_truth()])
    assert untold["left_out"] == ["observed"]
    assert untold["knowing"] > told["knowing"]
    assert untold["knowing"] > 0.9
    a_truth_of_another_measure = [_truth("seconds")]
    assert _sheet(worked_out, a_truth_of_another_measure)["knowing"] == pytest.approx(untold["knowing"])


def test_a_truth_naming_two_measures_gives_each_an_observed_column_that_its_observed_rows_fill_and_move():
    measures = [_measure(), _measure("final_accuracy")]
    both = {**_truth(), "measure": ["accuracy", "final_accuracy"]}
    rows = [_single(0.7, "observed", measure="final_accuracy")]
    sheets = root_credit.sheets(measures, rows, [both])
    untold = root_credit.sheets(measures, rows, [_truth()])["final_accuracy"]

    for name in ("accuracy", "final_accuracy"):
        assert sheets[name]["left_out"] == [] and sheets[name]["told_by"] == [both["name"]]
    assert sheets["final_accuracy"]["columns"]["observed"]["pieces"] == 1 and sheets["final_accuracy"]["moving"] > 0
    assert untold["left_out"] == ["observed"] and untold["columns"]["observed"]["pieces"] == 0
    # Where it stands is shown beside where it started and where it is going.
    measure = measures[1]
    assert (sheets["final_accuracy"]["without_work"], sheets["final_accuracy"]["target"]) == (measure["without_work"], measure["target"])


def test_a_truth_named_by_one_name_reads_as_a_list_of_that_one_name():
    """A record made before a truth could name several measures holds one name; it reads as it did."""

    measures = [_measure(), _measure("seconds", better="lower", without_work=100.0, target=20.0)]
    rows = [_single(0.7, "observed"), _single(50.0, "observed", measure="seconds", run=2), _row(0.6, run=3)]
    assert root_credit.told_about(_truth()) == root_credit.told_about({**_truth(), "measure": ["accuracy"]}) == ["accuracy"]
    assert root_credit.sheets(measures, rows, [_truth()]) == root_credit.sheets(measures, rows, [{**_truth(), "measure": ["accuracy"]}])
    assert _held(measures, rows, [_truth()]) == pytest.approx(_held(measures, rows, [{**_truth(), "measure": ["accuracy"]}]))


def test_an_observed_row_for_a_measure_no_truth_names_counts_as_calculated():
    """A step that asked a truth about one measure may print evidence for another; for that one it is evidence in hand."""

    as_observed, as_calculated = [_single(0.7, "observed")], [_single(0.7, "calculated")]
    assert _held([_measure()], as_observed) == pytest.approx(_held([_measure()], as_calculated))


def test_simulated_evidence_never_moves_a_measure():
    for truths in ([], [_truth()]):
        sheet = _sheet([_single(0.9, "simulated"), _graded(scores_over_splits([0.88, 0.9, 0.92]), "simulated", run=2)], truths)
        assert sheet["moving"] == 0
        assert sheet["knowing"] > 0


def test_moving_comes_from_observed_rows_when_a_truth_names_the_measure():
    calculated, observed = [_single(0.9, "calculated")], [_single(0.7, "observed", run=2)]
    assert _sheet(calculated, [_truth()])["moving"] == 0
    assert _sheet(calculated)["moving"] == pytest.approx(1.0)
    assert _sheet(calculated + observed, [_truth()])["moving"] == pytest.approx(_sheet(observed, [_truth()])["moving"])
    assert _sheet(observed, [_truth()])["moving"] > 0


def test_the_gap_is_the_latest_observed_less_the_latest_worked_out_and_is_shown_only_when_both_exist():
    told = [_truth()]
    observed = _single(0.70, "observed", run=3)
    calculated = _single(0.75, "calculated", run=1)
    simulated = _single(0.80, "simulated", run=2)
    assert _sheet([observed], told)["gap"] is None
    assert _sheet([calculated, simulated], told)["gap"] is None
    assert _sheet([simulated, observed], told)["gap"] == pytest.approx(observed["value"] - simulated["value"])
    assert _sheet([calculated, simulated, observed], told)["gap"] == pytest.approx(observed["value"] - calculated["value"])
    assert _sheet([calculated, simulated, observed])["gap"] is None


def test_knowing_never_falls_as_task_scores_come_but_where_a_truth_reweighs_a_forecast_and_never_exceeds_one():
    # On a measure a truth names, an observed task score re-weighs every forecast before it by how accurate it was,
    # which may be less than its certainty: knowing may fall then, and only then.
    chance = random.Random(7)
    ways = ("observed", "calculated", "simulated")
    for truths in ([], [_truth()]):
        rows, before = [], 0.0
        for run in range(1, 400):
            if chance.random() < 0.3:
                row = _graded(scores_over_splits([chance.uniform(0.4, 1.0) for _ in range(3)]), chance.choice(ways), run=run)
            elif chance.random() < 0.2 and rows:
                row = {**chance.choice(rows), "run": run}
            else:
                row = _single(round(chance.uniform(0.4, 1.0), 2), chance.choice(ways), run=run)
            rows.append(row)
            knowing = _sheet(rows, truths)["knowing"]
            assert knowing <= 1.0
            if not (truths and row["way"] == "observed"):
                assert before - 1e-12 <= knowing
            before = knowing


def test_the_credit_never_exceeds_the_most():
    measures = [_measure(weight=3.0), _measure("seconds", better="lower", without_work=100.0, target=20.0, weight=0.5)]
    seconds = [_graded(scores_over_splits([1.0 + i * 1e-3] * 3), way, "seconds", run=i) for way in ("observed", "calculated", "simulated") for i in range(200)]
    rows = _many("observed") + _many("calculated") + _many("simulated") + seconds
    for truths in ([], [_truth()], [_truth(), _truth("seconds")]):
        held = _held(measures, rows, truths)
        assert held <= root_credit.most(measures)
        assert held > 0.5 * root_credit.most(measures)


def _at(value, way, count, measure="accuracy"):
    """``count`` different, tight pieces of one way, all at ``value``."""

    return [_graded(scores_over_splits([value + i * 1e-6] * 3), way, measure, run=i + 1) for i in range(count)]


def test_the_credit_comes_near_the_most_only_for_a_measure_both_known_and_moved():
    measure, most = _measure(), root_credit.most([_measure()])
    gaps = []
    for count in (1, 10, 100, 1000):
        full = _at(0.9, "observed", count) + _at(0.9, "calculated", count) + _at(0.9, "simulated", count)
        gaps.append(most - _held([measure], full, [_truth()]))
        halfway = _at(0.7, "observed", count) + _at(0.7, "calculated", count) + _at(0.7, "simulated", count)
        sheet = _sheet(halfway, [_truth()])
        assert sheet["knowing"] < 1 and sheet["moving"] == pytest.approx(0.5, abs=0.01)
        assert most - _held([measure], halfway, [_truth()]) >= root_credit.SETTINGS["scoring"] * (1 - sheet["moving"])
    # At the target, more evidence in every column brings the credit ever closer to the most, never past it.
    assert all(later < earlier for earlier, later in zip(gaps, gaps[1:]))
    assert gaps[-1] > 0 and gaps[-1] < 0.1 * gaps[0]


def test_a_measure_the_run_shows_at_its_target_earns_more_the_better_it_is_known_and_nothing_for_moving_with_nothing_known():
    """A measure no truth names is moved by what the run worked out itself, which counts as far as the measure is known."""

    measure, scoring = _measure(), root_credit.SETTINGS["scoring"]
    assert _held([measure], []) == 0
    rows, before = [], 0.0
    for run, (value, way) in enumerate([(0.9, "calculated"), (0.95, "simulated"), (0.92, "calculated"), (0.97, "simulated")], start=1):
        rows.append(_single(value, way, run=run))
        sheet, credit = _sheet(rows), _held([measure], rows)
        assert sheet["moving"] == pytest.approx(1.0)
        assert credit > before
        # What moving earns is never more than the measure is known.
        moving_part = credit - root_credit.SETTINGS["learning"] * sheet["knowing"]
        assert moving_part <= scoring * sheet["knowing"] + 1e-12
        before = credit


def test_what_the_task_returned_moves_a_measure_in_full_however_little_it_is_known():
    measure, scoring = _measure(), root_credit.SETTINGS["scoring"]
    returned = [_single(0.9, "observed")]
    told, worked_out = _sheet(returned, [_truth()]), _sheet([_single(0.9, "calculated")])
    assert told["knowing"] < 0.1 and told["moving_counted"] == told["moving"] == pytest.approx(1.0)
    assert _held([measure], returned, [_truth()]) - root_credit.SETTINGS["learning"] * told["knowing"] == pytest.approx(scoring)
    # The same number worked out by the run itself, on a measure no truth names, counts for far less.
    assert worked_out["moving"] == pytest.approx(1.0) and worked_out["moving_counted"] < 0.25 * told["moving_counted"]


def test_adding_a_task_score_never_lowers_the_credit_but_a_truth_that_reweighs_a_forecast():
    chance = random.Random(11)
    measures = [_measure(), _measure("seconds", better="lower", without_work=100.0, target=20.0, weight=0.5)]
    for truths in ([], [_truth()], [_truth(), _truth("seconds")]):
        rows, before = [], 0.0
        for run in range(1, 300):
            name = chance.choice(("accuracy", "seconds"))
            low, high = (0.4, 1.0) if name == "accuracy" else (5.0, 120.0)
            way = chance.choice(("observed", "calculated", "simulated"))
            if chance.random() < 0.3:
                sheet = scores_over_splits([chance.uniform(low, high) for _ in range(3)])
            else:
                sheet = single_measurement(round(chance.uniform(low, high), 2))
            rows.append(_graded(sheet, way, name, run=run))
            credit = _held(measures, rows, truths)
            told = any(name in root_credit.told_about(truth) for truth in truths)
            if not (told and way == "observed"):
                assert credit >= before - 1e-12
            before = credit


def test_with_the_same_evidence_a_measure_shown_further_toward_its_target_never_earns_less():
    """The same tests, ways and ranges, each value shifted by the same amount: only where the measure stands differs."""

    chance = random.Random(5)
    measure = _measure()
    for truths, mover in (([], "calculated"), ([_truth()], "observed")):
        base = [[chance.uniform(0.3, 0.6) for _ in range(3)] for _ in range(4)]
        ways = [mover, "simulated", mover, "calculated"]
        credits = []
        for shift in (0.0, 0.05, 0.1, 0.2, 0.3, 0.5):
            rows = [_graded(scores_over_splits([s + shift for s in scores]), way, run=run) for run, (scores, way) in enumerate(zip(base, ways), start=1)]
            credits.append(_held([measure], rows, truths))
        assert all(later >= earlier - 1e-12 for earlier, later in zip(credits, credits[1:]))
        assert credits[-1] > credits[0]


def test_evidence_in_two_columns_makes_the_same_movement_count_for_more_than_the_same_weight_in_one():
    measure, at_target = _measure(), _single(0.9, "calculated", run=1)
    one_column = [at_target, _single(0.91, "calculated", run=2)]
    two_columns = [at_target, _single(0.91, "simulated", run=2)]
    one, two = _sheet(one_column), _sheet(two_columns)
    assert one["moving"] == two["moving"] == pytest.approx(1.0)
    assert two["moving_counted"] > one["moving_counted"]
    assert _held([measure], two_columns) > _held([measure], one_column)


def test_moving_counted_on_the_sheet_is_what_the_credit_used():
    chance = random.Random(3)
    measures = [_measure(weight=2.0), _measure("seconds", better="lower", without_work=100.0, target=20.0, weight=0.5)]
    learning, scoring = root_credit.SETTINGS["learning"], root_credit.SETTINGS["scoring"]
    for truths in ([], [_truth()], [_truth("seconds")]):
        rows = []
        for run in range(1, 40):
            name = chance.choice(("accuracy", "seconds"))
            value = chance.uniform(0.4, 1.0) if name == "accuracy" else chance.uniform(5.0, 120.0)
            rows.append(_single(round(value, 3), chance.choice(("observed", "calculated", "simulated")), name, run=run))
            sheets = root_credit.sheets(measures, rows, truths)
            for sheet in sheets.values():
                # What the task returned counts in full; what the run worked out, as far as the measure is known.
                assert sheet["counts"] == (1.0 if sheet["told_by"] else sheet["knowing"])
                assert 0 <= sheet["moving_counted"] <= sheet["moving"]
                assert sheet["moving_counted"] == pytest.approx(sheet["moving"] * sheet["counts"])
            from_sheets = sum(c["weight"] * (learning * sheets[c["name"]]["knowing"] + scoring * sheets[c["name"]]["moving_counted"]) for c in measures)
            assert _held(measures, rows, truths) == pytest.approx(from_sheets)


def test_two_calculated_pieces_past_the_target_on_a_measure_no_truth_names_earn_less_than_a_quarter_of_the_most():
    """A run's own hold-out scores, far above the target and twice entered, once marked such a measure reached; they are
    known a little, so they count as moved a little."""

    measure = _measure(without_work=0.0, target=0.52)
    rows = [
        _graded(scores_over_splits([0.78, 0.95, 0.86, 0.82, 0.90]), "calculated", run=1, of=measure),
        _graded(scores_over_splits([0.80, 0.96, 0.88, 0.83, 0.905]), "calculated", run=2, of=measure),
    ]
    sheet = _sheet(rows, measure=measure)
    assert sheet["left_out"] == ["observed"] and sheet["moving"] == pytest.approx(1.0)
    assert _held([measure], rows) < 0.25 * root_credit.most([measure])


PART_FILLED = [
    _graded(scores_over_splits([0.61, 0.63, 0.62]), "calculated", run=1),
    _single(0.66, "simulated", run=2),
    _single(0.7, "observed", run=3),
]


# A search tool noted and used once, and a file of cases noted.
NOTED = [{"name": "search", "tried": [3]}, {"name": "cases", "tried": []}]


@pytest.mark.parametrize("noted", [[], NOTED], ids=["nothing_noted", "noted"])
@pytest.mark.parametrize("filled", [[], PART_FILLED], ids=["empty", "part_filled"])
@pytest.mark.parametrize("told", [False, True], ids=["no_truth", "a_truth"])
def test_a_new_piece_adds_is_what_the_credit_gains_when_such_a_piece_comes_and_does_not_move_the_measure(filled, told, noted):
    """Changed: the gain is read in credit, which combines the measures with the situation (it was read in the measures'
    part, which was the credit until the situation was)."""

    measure, truths = _measure(), [_truth()] if told else []
    share = root_credit.situation({"situation": noted, "measures": [measure], "rows": filled, "truths": truths})["share"]
    sheet = root_credit.sheets([measure], filled, truths, share)[measure["name"]]
    before = _credit([measure], filled, truths, noted)
    for way, column in sheet["columns"].items():
        if way in sheet["left_out"]:
            assert column["a_new_piece_adds"] is None
            continue
        # A different single measurement, at the measure's value with no work, so it moves nothing.
        piece = _single(measure["without_work"], way, run=9)
        after = _credit([measure], [*filled, piece], truths, noted)
        assert _sheet([*filled, piece], truths, measure)["moving"] == sheet["moving"]
        assert column["a_new_piece_adds"] == pytest.approx(after - before), way


def test_a_new_piece_adds_less_as_its_column_fills():
    measure, rows = _measure(), []
    for run in range(1, 12):
        adds = [_sheet(rows, [_truth()])["columns"][way]["a_new_piece_adds"] for way in ("observed", "calculated", "simulated")]
        rows.append(_single(0.6 + run / 100, "calculated", run=run))
        after = _sheet(rows, [_truth()])["columns"]["calculated"]["a_new_piece_adds"]
        assert after < adds[1]
        # The other columns are worth more once this one holds more.
        assert _sheet(rows, [_truth()])["columns"]["observed"]["a_new_piece_adds"] > adds[0]


def test_an_empty_observed_column_beside_a_filled_calculated_one_pays_more_for_a_new_piece():
    sheet = _sheet(_many("calculated", count=20), [_truth()])
    columns = sheet["columns"]
    assert columns["observed"]["pieces"] == 0 and columns["calculated"]["pieces"] == 20
    assert columns["observed"]["a_new_piece_adds"] > columns["calculated"]["a_new_piece_adds"]


def test_rows_from_a_childs_report_go_through():
    """A child's row has no sheet and is never observed: it is a single measurement, calculated unless it says simulated."""

    measure = _measure()
    child_rows = [_row(0.7, run=1), {**_row(0.8, run=2), "way": "simulated"}]
    sheet = _sheet(child_rows)
    assert (sheet["columns"]["calculated"]["pieces"], sheet["columns"]["simulated"]["pieces"]) == (1, 1)
    assert sheet["columns"]["calculated"]["held"] == pytest.approx(statistical_tests.SETTINGS["single_measurement_certainty"])
    assert sheet["columns"]["calculated"]["latest"]["test"] == "single_measurement"
    assert sheet["runs"] == 2
    assert _held([measure], child_rows) > _held([measure], child_rows[:1]) > 0


def test_truths_left_out_are_no_truths():
    measures, rows = [_measure()], [_row(0.7), _single(0.8, "observed", run=2)]
    assert root_credit.held(measures, rows) == pytest.approx(root_credit.held(measures, rows, []))
    assert root_credit.sheets(measures, rows) == root_credit.sheets(measures, rows, [])
    assert root_credit.credit({"task": TASK, "measures": measures, "rows": rows}) == pytest.approx(_credit(measures, rows, []))


def test_a_result_that_came_out_badly_adds_as_much_to_knowing_as_one_that_came_out_well():
    measure = _measure()
    bad = _held([measure], [_row(0.5)])
    worse_than_nothing = _held([measure], [_row(0.3)])
    good = _held([measure], [_row(0.9)])
    assert bad > 0
    assert bad == pytest.approx(worse_than_nothing)
    # What the good one earns beyond the bad one is its movement, counted as far as the measure is known.
    assert good - bad == pytest.approx(root_credit.SETTINGS["scoring"] * _sheet([_row(0.9)])["moving_counted"])


def test_a_second_piece_adds_less_than_the_first():
    measure = _measure()
    none = _held([measure], [])
    one = _held([measure], [_row(0.7, run=1)])
    two = _held([measure], [_row(0.7, run=1), _row(0.69, run=2)])
    assert two > one
    assert two - one < one - none


def test_a_value_past_the_target_moves_as_far_as_the_target():
    measure = _measure()
    at_target = _held([measure], [_row(0.9)])
    past = _held([measure], [_row(0.99)])
    assert past == pytest.approx(at_target)


def test_past_the_target_for_a_measure_where_lower_is_better():
    measure = _measure("seconds", better="lower", without_work=100.0, target=20.0)
    at_target = _held([measure], [_row(20.0, measure="seconds")])
    past = _held([measure], [_row(5.0, measure="seconds")])
    halfway = _held([measure], [_row(60.0, measure="seconds")])
    assert past == pytest.approx(at_target)
    assert halfway < at_target


def test_moving_is_the_furthest_row_not_the_latest():
    measure = _measure()
    furthest_first = _held([measure], [_row(0.8, run=1), _row(0.6, run=2)])
    furthest_last = _held([measure], [_row(0.6, run=1), _row(0.8, run=2)])
    assert furthest_first == pytest.approx(furthest_last)


def test_each_measure_counts_by_its_weight():
    light = _held([_measure(weight=1.0)], [_row(0.7)])
    heavy = _held([_measure(weight=4.0)], [_row(0.7)])
    assert heavy == pytest.approx(4 * light)


# Reading a built Episode's report: only a number the command it names printed becomes a row.

MEASURE = _measure()


def _commissioned(child, request, taken):
    return {"child": child, "request": request, "taken": taken}


def _summary_after(*runs):
    """The root's summary after it named its measure, had "built" designed, and commissioned it once for each of ``runs`` (its rows)."""

    named = {"choice": "name_measures", "measures": [MEASURE]}
    designed = {
        "choice": "design",
        "commissioned": [
            _commissioned("design_child", {"name": "built"}, {"found": {"episode": "built", "checks": {}}, "not_settled": {}, "needs": []})
        ],
    }
    ran = [
        {
            "choice": "run",
            "commissioned": [
                _commissioned("built", {}, {"found": {}, "not_settled": {}, "needs": [], "rows": list(rows), "written": []})
            ],
        }
        for rows in runs
    ]
    return root_summary.internal_summary({"task": TASK}, [named, designed, *ran])


def _command(text="python evaluate.py", output="accuracy: 0.8123\n", exit_code=0):
    return {"command": text, "exit_code": exit_code, "output": output}


def _command_call(command):
    """A recorded call of the library's run_command that came back with this command."""

    return {"tool": "run_command", "library": RUN_COMMAND, "arguments": {"command": command["command"]}, "returned": command}


def _go(number, *calls, outcome=None):
    """One go of a run as the parent receives it: its number, its outcome and its recorded calls, all counted from 1."""

    return {
        "go": number,
        "outcome": {"nothing_done": False} if outcome is None else outcome,
        "calls": [{"call": place, **call} for place, call in enumerate(calls, start=1)],
    }


def _goes(*commands):
    """A run of one go, which ran these commands (by default one that printed the accuracy)."""

    return [_go(1, *(_command_call(command) for command in commands or (_command(),)))]


def _report(**found):
    return {"found": found, "not_settled": {}, "needs": []}


def _piece(value, go=1, command="python evaluate.py", line=None):
    """A task score as a built Episode reports it: the number, its go, and what shows it, the command and the printed
    line that holds the number."""

    return {"measure": "accuracy", "value": value, "go": go, "shown_by": {"command": command, "line": f"accuracy: {value}" if line is None else line}}


def test_a_number_its_report_shows_a_command_printed_becomes_a_row_and_is_not_listed_as_written():
    piece = _piece(0.8123, go=2)
    read = root_read.read_from_child("built", _report(measured=piece), _summary_after(), _goes())
    [row] = read["rows"]
    assert (row["measure"], row["value"], row["episode"], row["go"]) == ("accuracy", 0.8123, "built", 2)
    assert (row["printed_by"], row["line"]) == (piece["shown_by"]["command"], piece["shown_by"]["line"])
    assert read["written"] == []


def test_a_row_is_stamped_with_that_episodes_count_of_runs_this_one_included():
    first = root_read.read_from_child("built", _report(measured=_piece(0.8123)), _summary_after(), _goes())
    second_summary = _summary_after([{**first["rows"][0]}])
    second = root_read.read_from_child("built", _report(measured=_piece(0.8123)), second_summary, _goes())
    assert (first["rows"][0]["run"], second["rows"][0]["run"]) == (1, 2)


def test_a_number_that_comes_without_what_shows_it_is_listed_as_written_and_raises_no_credit():
    bare = {"measure": "accuracy", "value": 0.8123, "go": 1}
    read = root_read.read_from_child("built", _report(measured=bare), _summary_after(), _goes())
    assert read["rows"] == []
    [written] = read["written"]
    assert written["value"] == 0.8123 and "shown_by" in written["why"]
    assert _held([MEASURE], read["rows"]) == _held([MEASURE], [])


def test_a_number_the_command_printed_raises_the_credit_and_the_same_number_it_only_echoed_does_not():
    printed = root_read.read_from_child("built", _report(measured=_piece(0.8123)), _summary_after(), _goes())
    echoed = root_read.read_from_child("built", _report(measured=_piece(0.8123, command="echo 0.8123", line="0.8123")), _summary_after(), _goes())
    held_in_text = root_read.read_from_child(
        "built", _report(measured=_piece(0.8123, command="python -c 'print(\"accuracy\", 0.8123)'", line="accuracy 0.8123")), _summary_after(), _goes()
    )
    assert echoed["rows"] == [] and held_in_text["rows"] == []
    assert all(entry["why"] for entry in (*echoed["written"], *held_in_text["written"]))
    assert _held([MEASURE], printed["rows"]) > _held([MEASURE], echoed["rows"])


def test_a_line_that_does_not_hold_the_number_shows_nothing():
    read = root_read.read_from_child("built", _report(measured=_piece(0.8123, line="done")), _summary_after(), _goes())
    assert read["rows"] == []
    assert [entry["value"] for entry in read["written"]] == [0.8123] and read["written"][0]["why"]


def test_shown_and_only_written_numbers_of_one_report_are_separated():
    hoped = {"measure": "accuracy", "value": 0.95, "go": 1}
    read = root_read.read_from_child("built", _report(measured=_piece(0.8123), hoped=hoped), _summary_after(), _goes())
    assert [row["value"] for row in read["rows"]] == [0.8123]
    assert [entry["value"] for entry in read["written"]] == [0.95]


def test_what_a_child_expects_of_a_step_is_listed_as_written_beside_the_step_and_is_no_row():
    """A child's simulation printed what it expects; the step was not taken, so the expectation is a plain number."""

    step = {"command": "python submit.py models/b.pt", "expected_accuracy": 0.71}
    read = root_read.read_from_child("built", _report(step=step), _summary_after(), _goes())
    assert read["rows"] == []
    assert [(entry["where"], entry["value"]) for entry in read["written"]] == [("step.expected_accuracy", 0.71)]
    assert read["found"]["step"] == step
    assert _held([MEASURE], read["rows"]) == _held([MEASURE], [])


MALFORMED_GOES = [
    None,
    "the goes",
    [None, 7, "go"],
    [{"go": 1}],
    [{"go": 1, "outcome": None, "calls": None}],
    [{"go": 1, "outcome": {"commands": [None, 5, {"command": 3}]}, "calls": [None, "call", 4]}],
    [_go(1, {"tool": "run_command", "library": RUN_COMMAND, "arguments": {}, "returned": None})],
    [_go(1, {"library": RUN_COMMAND})],
    [],
]


@pytest.mark.parametrize("goes", MALFORMED_GOES)
def test_a_task_score_is_read_from_the_report_alone_whatever_the_goes_hold_and_nothing_raises(goes):
    """The root reads no go of its child for a task score: the same report gives the same rows whatever the goes hold,
    and the command another go ran is not looked for."""

    report = _report(measured=_piece(0.8123))
    read = root_read.read_from_child("built", report, _summary_after(), goes)
    with_goes = root_read.read_from_child("built", report, _summary_after(), _goes(_command("python other.py", "nothing\n")))
    assert read["rows"] == with_goes["rows"] and [row["value"] for row in read["rows"]] == [0.8123]
    assert read["written"] == []


SHOWN = {"command": "python evaluate.py", "line": "accuracy: 0.8123"}
MALFORMED_PIECES = [
    {"measure": "accuracy", "value": 0.8123, "go": "1", "shown_by": SHOWN},
    {"measure": "accuracy", "value": 0.8123, "go": True, "shown_by": SHOWN},
    {"measure": "accuracy", "value": 0.8123, "go": None, "shown_by": SHOWN},
    {"measure": "accuracy", "value": 0.8123, "go": 0, "shown_by": SHOWN},
    {"measure": "accuracy", "value": 0.8123, "go": -1, "shown_by": SHOWN},
    {"measure": "accuracy", "value": 0.8123, "go": 1.0, "shown_by": SHOWN},
    {"measure": "accuracy", "value": 0.8123, "go": {"go": 1}, "shown_by": SHOWN},
    {"measure": "accuracy", "value": 0.8123, "shown_by": SHOWN},
    {"measure": "unnamed", "value": 0.8123, "go": 1, "shown_by": SHOWN},
    {"measure": 5, "value": 0.8123, "go": 1, "shown_by": SHOWN},
    {"measure": "accuracy", "value": float("nan"), "go": 1, "shown_by": SHOWN, "also": 0.8123},
    {"measure": "accuracy", "value": [0.8123, {"measure": "accuracy", "value": 0.8123}], "go": 1, "shown_by": SHOWN},
    {"measure": "accuracy", "value": 0.8123, "go": 1},
    {"measure": "accuracy", "value": 0.8123, "go": 1, "shown_by": None},
    {"measure": "accuracy", "value": 0.8123, "go": 1, "shown_by": "python evaluate.py printed accuracy: 0.8123"},
    {"measure": "accuracy", "value": 0.8123, "go": 1, "shown_by": {"command": 3, "line": SHOWN["line"]}},
    {"measure": "accuracy", "value": 0.8123, "go": 1, "shown_by": {"command": SHOWN["command"]}},
    {"measure": "accuracy", "value": 0.8123, "go": 1, "shown_by": {"command": SHOWN["command"], "line": [1, None]}},
    {"measure": "accuracy", "value": 0.8123, "go": 1, "shown_by": {"command": "  ", "line": SHOWN["line"]}},
    [{"measure": "accuracy", "value": 0.8123, "go": 1, "shown_by": {"command": SHOWN["command"], "line": []}}, None, "text", True],
]


@pytest.mark.parametrize("piece", MALFORMED_PIECES)
def test_whatever_a_report_holds_the_reading_does_not_raise_and_lists_what_it_cannot_take(piece):
    """Only a well-formed piece that comes with what shows its number is a row."""

    read = root_read.read_from_child("built", _report(measured=piece), _summary_after(), _goes())
    assert read["rows"] == []
    assert 0.8123 in [entry["value"] for entry in read["written"]]
    assert all(entry["why"] for entry in read["written"])


def test_what_design_child_found_is_taken_as_it_stands():
    found = {"episode": "built", "checks": {"folder_loads": {"passed": True, "reason": "it loads"}}}
    report = {"found": found, "not_settled": {}, "needs": [{"what": "a check script", "why": "none was given"}]}
    read = root_read.read_from_child("design_child", report, _summary_after(), [])
    assert (read["found"], read["needs"]) == (found, report["needs"])


# -- the situation: what the root noted the task provides ------------------------------------------------------------


def _built(*worth, lines=None):
    """Built Episodes, each by its design's share, each on a line of its own unless ``lines`` names the line of each."""

    return [
        {"name": f"built{place}", "line": f"built{place}" if lines is None else lines[place], "designed": designed}
        for place, designed in enumerate(worth)
    ]


def _items(*tried):
    """Noted items, each tried in the goes given for it (an empty tuple for one no command used)."""

    return [{"name": f"item{place}", "tried": list(goes)} for place, goes in enumerate(tried)]


def test_noting_pays_trying_a_noted_item_pays_once_more_and_the_same_again_pays_nothing():
    measures, rows = [_measure()], [_single(0.7, "calculated")]
    for named in ([], measures):
        nothing = _credit(named, rows if named else [], (), [])
        noted = _credit(named, rows if named else [], (), _items(()))
        tried = _credit(named, rows if named else [], (), _items((4,)))
        tried_again = _credit(named, rows if named else [], (), _items((4, 7, 9)))
        assert nothing < noted < tried
        assert tried_again == pytest.approx(tried)
        # What the situation sheet says noting one more and the first use would add is what the credit gains.
        sheet = root_credit.situation({"measures": named, "rows": rows if named else [], "truths": [], "situation": _items(())})
        assert sheet["noting_one_more_adds"] == pytest.approx(_credit(named, rows if named else [], (), _items((), ())) - noted)
        assert sheet["trying_one_adds"] == pytest.approx(tried - noted)
        assert root_credit.situation({"measures": named, "rows": [], "truths": [], "situation": _items((4,))})["trying_one_adds"] is None


def test_the_measures_and_the_situation_together_earn_more_than_the_sum_of_each_alone():
    measures, rows, items = [_measure()], [_single(0.7, "calculated"), _graded(scores_over_splits([0.64, 0.66, 0.65]), "observed", run=2)], _items((3,), ())
    for truths in ([], [_truth()]):
        measures_alone = _credit(measures, rows, truths, [])
        situation_alone = _credit(measures, [], truths, items)
        assert measures_alone > 0 and situation_alone > 0
        assert _credit(measures, rows, truths, items) > measures_alone + situation_alone


def test_the_credit_can_rise_before_any_measure_is_named_and_never_lowers_as_items_come():
    before = 0.0
    for count in range(1, 12):
        credit = _credit([], [], (), _items(*[(go,) if go % 2 else () for go in range(count)]))
        assert credit > before
        before = credit
    assert before < root_credit.most([])


def test_the_most_is_reached_only_with_every_part_full():
    measure = _measure()
    full_measures = _at(0.9, "observed", 1000) + _at(0.9, "calculated", 1000) + _at(0.9, "simulated", 1000)
    many_tried = _items(*[(go,) for go in range(1, 5000)])
    many_built = _built(*[1.0] * 5000)
    most = root_credit.most([measure])
    full = _credit([measure], full_measures, [_truth()], many_tried, many_built)
    assert full == pytest.approx(most, rel=0.05) and full <= most
    # Any part alone leaves the credit well short of the most.
    assert _credit([measure], full_measures, [_truth()], [], []) < 0.8 * most
    assert _credit([measure], [], [_truth()], many_tried) < 0.2 * most
    assert _credit([measure], [], [_truth()], [], many_built) < 0.2 * most


# -- certainty: each test states it in its own way; the scoring sheet reads only certainty ----------------------


@pytest.mark.parametrize(
    "less, more",
    [
        (scores_over_splits([0.45, 0.85, 0.60, 0.70]), scores_over_splits([0.64, 0.66, 0.65, 0.65])),
        (count_out_of(6, 10), count_out_of(600, 1000)),
    ],
    ids=["scores_over_splits", "count_out_of"],
)
def test_each_tests_interpretation_gives_a_certainty_from_0_to_1_and_more_for_the_surer_result_of_its_kind(less, more):
    for scale in (0.4, 1.0, -0.85):
        read = [statistical_tests.certainty(sheet, scale) for sheet in (less, more, single_measurement(0.6))]
        assert all(0.0 <= each["certainty"] <= 1.0 and each["certainty_how"] for each in read)
        assert read[0]["certainty"] < read[1]["certainty"]
        # One measurement states the least certainty, and no test that measured more is less certain.
        assert read[2]["certainty"] == statistical_tests.SETTINGS["single_measurement_certainty"] <= read[0]["certainty"]


def test_the_credit_depends_on_a_piece_only_through_its_certainty():
    measure = _measure()
    start = [_single(0.6, "calculated")]
    splits = _graded(scores_over_splits([0.64, 0.66, 0.65, 0.65]), "calculated", run=2)
    count = {**_graded(count_out_of(65, 100), "calculated", run=2, of=_measure(without_work=0.0, target=1.0)), "value": splits["value"]}
    count["certainty"] = splits["certainty"]
    # Two pieces of different tests, of equal value and certainty, weigh the same.
    assert _held([measure], start + [count]) == pytest.approx(_held([measure], start + [splits]))
    # A range moved without the certainty moving changes nothing.
    moved = {**splits, "lower": 0.1, "upper": 0.9, "sheet": {**splits["sheet"], "lower": 0.1, "upper": 0.9}}
    assert _held([measure], start + [moved]) == pytest.approx(_held([measure], start + [splits]))
    assert _credit([measure], start + [moved], (), NOTED) == pytest.approx(_credit([measure], start + [splits], (), NOTED))


def test_a_test_added_with_its_own_interpretation_is_read_with_no_change_to_the_credit(monkeypatch):
    def coin_flips(heads, flips):
        return {"test": "coin_flips", "measured": {"heads": heads, "flips": flips}, "value": heads / flips, "lower": None, "upper": None}

    def certainty_of_coin_flips(sheet, scale):
        return {"certainty": 1.0 - 1.0 / (1.0 + sheet["measured"]["flips"]), "certainty_how": "more flips, more certain"}

    monkeypatch.setitem(statistical_tests.TESTS, "coin_flips", statistical_tests.Test(coin_flips, ("heads", "flips"), certainty_of_coin_flips))
    measure = _measure(without_work=0.0, target=1.0)
    few, many = (_graded(coin_flips(3 * flips // 4, flips), "calculated", of=measure) for flips in (4, 400))
    assert (few["certainty"], many["certainty"]) == (pytest.approx(0.8), pytest.approx(400 / 401))
    assert _held([measure], [few]) < _held([measure], [many])
    assert _sheet([many], measure=measure)["columns"]["calculated"]["latest"]["test"] == "coin_flips"


# -- a child's row: one number, or the sheet of the test that measured it ------------------------------------------


SCORES = [0.71, 0.74, 0.69, 0.72, 0.73]


FOLD_LINES = [f"fold {place} accuracy {score}" for place, score in enumerate(SCORES, start=1)]


def _sheet_row(sheet, go=1, command="python folds.py", lines=None):
    """A sheet as a built Episode reports it: with the command and the printed lines that hold its measurements."""

    return {"measure": "accuracy", "sheet": sheet, "go": go, "shown_by": {"command": command, "line": FOLD_LINES if lines is None else lines}}


def test_a_childs_library_sheet_whose_measurements_its_report_shows_is_taken_with_the_certainty_its_test_states():
    sheet = scores_over_splits(SCORES)
    read = root_read.read_from_child("built", _report(folds=_sheet_row(sheet)), _summary_after(), _goes())
    [row] = read["rows"]
    assert (row["value"], row["test"], row["sheet"]) == (sheet["value"], "scores_over_splits", sheet)
    assert row["certainty"] == root_credit.certainty_for(MEASURE, sheet)["certainty"] > statistical_tests.SETTINGS["single_measurement_certainty"]
    assert "graded_by" not in row and read["written"] == []
    # It weighs more than one of the same numbers given alone.
    alone = root_read.read_from_child("built", _report(folds=_piece(SCORES[0], command="python folds.py", line=FOLD_LINES[0])), _summary_after(), _goes())
    assert [row["value"] for row in alone["rows"]] == [SCORES[0]]
    assert _held([MEASURE], read["rows"]) > _held([MEASURE], alone["rows"])


@pytest.mark.parametrize(
    "row",
    [
        _sheet_row({**scores_over_splits(SCORES), "value": 0.9}),
        _sheet_row({**scores_over_splits(SCORES), "lower": 0.70, "upper": 0.72}),
        _sheet_row(scores_over_splits([0.81, 0.84, 0.79])),
        _sheet_row({**scores_over_splits(SCORES), "measured": {"count": 5}}),
        _sheet_row(scores_over_splits(SCORES), lines=FOLD_LINES[:3]),
        _sheet_row(scores_over_splits(SCORES), command="echo " + " ".join(FOLD_LINES), lines=[" ".join(FOLD_LINES)]),
        {key: value for key, value in _sheet_row(scores_over_splits(SCORES)).items() if key != "shown_by"},
    ],
    ids=["value_altered", "range_altered", "not_shown", "measurements_missing", "some_lines_missing", "only_echoed", "nothing_shows_it"],
)
def test_a_hand_altered_sheet_or_one_whose_measurements_its_report_does_not_show_is_only_written_with_why(row):
    read = root_read.read_from_child("built", _report(folds=row), _summary_after(), _goes())
    assert read["rows"] == []
    [written] = read["written"]
    assert written["where"] == "folds" and written["why"].endswith(report_reading.SHEET_AGAIN)


def test_a_row_with_only_a_value_is_a_single_measurement_with_that_tests_certainty():
    read = root_read.read_from_child("built", _report(measured=_piece(0.8123)), _summary_after(), _goes())
    [row] = read["rows"]
    assert row["test"] == "single_measurement" and "sheet" not in row
    assert row["certainty"] == statistical_tests.SETTINGS["single_measurement_certainty"]


def test_the_root_calls_a_childs_test_only_to_compare_and_never_fills_a_sheet_from_a_childs_numbers(monkeypatch):
    calls = []
    grader = statistical_tests.TESTS["scores_over_splits"]

    def counted(*args, **kwargs):
        calls.append(args)
        return grader.grader(*args, **kwargs)

    monkeypatch.setitem(statistical_tests.TESTS, "scores_over_splits", grader._replace(grader=counted))
    # The measurements alone, with no sheet, are numbers only written: the root does not grade them itself.
    numbers = {"measure": "accuracy", "test": "scores_over_splits", "scores": SCORES, "go": 1, "shown_by": {"command": "python folds.py", "line": FOLD_LINES}}
    read = root_read.read_from_child("built", _report(folds=numbers), _summary_after(), _goes())
    assert read["rows"] == [] and calls == [] and set(SCORES) <= {entry["value"] for entry in read["written"]}
    # With the sheet, the grader is called once, to compare, and the row holds the child's own sheet.
    sheet = grader.grader(SCORES)
    read = root_read.read_from_child("built", _report(folds=_sheet_row(sheet)), _summary_after(), _goes())
    assert len(calls) == 1 and read["rows"][0]["sheet"] is not None and read["rows"][0]["sheet"] == sheet


def _own_sheet(**changed):
    """A sheet of a grader a built Episode wrote for a kind of result no library test covers."""

    sheet = {
        "test": "agreement_of_annotators",
        "measured": {"agreed": 71, "pairs": 74},
        "value": 0.71,
        "certainty": 0.8,
        "certainty_how": "the share of pairs that agreed, read as certain as that share",
        "assumptions": ["each pair is independent"],
        "grader": "own",
    }
    return {**sheet, **changed}


def _own_row(sheet):
    return _sheet_row(sheet, command="python agree.py", lines="agreed 71 of 74 pairs, score 0.71")


def test_a_sheet_of_a_childs_own_grader_is_taken_when_its_report_shows_its_measurements_and_marked_as_graded_by_it():
    read = root_read.read_from_child("built", _report(agreement=_own_row(_own_sheet())), _summary_after(), _goes())
    [row] = read["rows"]
    assert (row["test"], row["certainty"], row["value"]) == ("agreement_of_annotators", 0.8, 0.71)
    assert "built" in row["graded_by"]
    assert _sheet(read["rows"])["columns"]["calculated"]["latest"]["graded_by"] == row["graded_by"]


@pytest.mark.parametrize(
    "sheet",
    [_own_sheet(certainty=1.5), _own_sheet(measured={"agreed": 70, "pairs": 74}), {k: v for k, v in _own_sheet().items() if k != "certainty_how"}],
    ids=["certainty_past_1", "not_shown", "a_part_missing"],
)
def test_a_sheet_of_a_childs_own_grader_that_breaks_its_form_or_is_not_shown_is_only_written(sheet):
    read = root_read.read_from_child("built", _report(agreement=_own_row(sheet)), _summary_after(), _goes())
    assert read["rows"] == [] and read["written"][0]["why"].endswith(report_reading.SHEET_AGAIN)


# -- forecast credit: a task score worked out ahead of the truth weighs how accurate it was, once a trial returns it --


def _forecast_case(forecast, returned, without_work, target, better, before=True):
    measure = {**_measure(better=better, without_work=without_work, target=target)}
    told = [_truth()]
    ahead = _graded(single_measurement(forecast), "calculated", of=measure, run=1)
    truth = {**_graded(single_measurement(returned), "observed", of=measure, run=2), "truth": "scorer"}
    rows = [ahead, truth] if before else [truth, ahead]
    return measure, rows, told


def test_a_forecast_a_later_truth_answers_weighs_its_accuracy_on_the_measures_scale():
    measure, rows, told = _forecast_case(0.372, 0.344, without_work=1.1, target=0.3, better="lower")
    sheet = _sheet(rows, told, measure)
    [compared] = sheet["forecasts"]
    assert compared["accuracy"] == pytest.approx(1 - 0.028 / 0.8)
    assert (compared["truth"], compared["returned"]) == ("scorer", 0.344) and compared["gap"] == pytest.approx(0.344 - 0.372)
    assert sheet["columns"]["calculated"]["held"] == pytest.approx(1 - 0.028 / 0.8)


def test_a_forecast_further_off_than_the_measures_whole_scale_weighs_nothing():
    measure, rows, told = _forecast_case(0.877, 0.278, without_work=0.0, target=0.52, better="higher")
    sheet = _sheet(rows, told, measure)
    assert sheet["forecasts"][0]["accuracy"] == 0.0 and sheet["columns"]["calculated"]["held"] == 0.0


def test_a_forecast_made_after_the_last_truth_weighs_its_certainty():
    measure, rows, told = _forecast_case(0.372, 0.344, without_work=1.1, target=0.3, better="lower", before=False)
    sheet = _sheet(rows, told, measure)
    assert sheet["forecasts"] == []
    assert sheet["columns"]["calculated"]["held"] == pytest.approx(rows[1]["certainty"])


def test_on_a_measure_no_truth_names_nothing_is_a_forecast():
    measure, rows, _ = _forecast_case(0.877, 0.278, without_work=0.0, target=0.52, better="higher")
    sheet = _sheet(rows, [], measure)
    assert sheet["forecasts"] == []
    assert sheet["columns"]["calculated"]["held"] == pytest.approx(sum(row["certainty"] for row in rows))


def test_the_credit_can_fall_at_the_go_a_truth_shows_a_confident_forecast_wrong():
    measure = _measure(without_work=0.0, target=0.52)
    confident = _graded(scores_over_splits([0.876, 0.877, 0.878]), "calculated", of=measure, run=1)
    returned = {**_graded(single_measurement(0.0), "observed", of=measure, run=2), "truth": "scorer"}
    assert confident["certainty"] > 0.9
    before = _credit([measure], [confident], [_truth()])
    after = _credit([measure], [confident, returned], [_truth()])
    assert after < before


# -- what the Episodes built are worth: a design's share, one part of the credit -------------------------------------


LEVELS = ("static", "scripted", "real", "criteria")


def _design_go(name, share, revise=None):
    # A design whose report gives that share for every level of its tests, so the root reads that share of it.
    found = {"episode": name, "levels": dict.fromkeys(LEVELS, share)}
    request = {"name": name, **({"revise": revise} if revise else {})}
    taken = {"found": found, "not_settled": {}, "needs": []}
    return {"choice": "design", "episode": name, "commissioned": [{"child": "design_child", "request": request, "taken": taken}]}


SUSSED = {"choice": "note", "noted": [{"name": "counter", "kind": "tool", "what": "counts", "how": "wc -l", "mark": "wc -l", "quoted_from_task": "x", "seen_in": None, "spends": None}]}


def _credits(outcomes):
    """The credit after each count of goes, from none to all, as the root's summary works it out."""

    summaries = [root_summary.internal_summary({"task": TASK}, outcomes[:count]) for count in range(len(outcomes) + 1)]
    return [summary["held"] for summary in summaries], summaries


@pytest.mark.parametrize("named", [False, True], ids=["no_measure_named", "one_measure_named"])
def test_a_design_go_raises_the_credit_by_what_the_sheet_says_a_full_design_adds(named):
    naming = [{"choice": "name_measures", "measures": [_measure()], "truths": []}] if named else []
    outcomes = [*naming, SUSSED, _design_go("count", 1.0)]
    credits, summaries = _credits(outcomes)
    designed = len(naming) + 2
    # A design at full share adds what the sheet before it said a full design adds.
    assert credits[designed] - credits[designed - 1] == pytest.approx(summaries[designed - 1]["episodes_sheet"]["a_full_design_adds"])
    assert credits[designed] > credits[designed - 1] > 0


def test_a_revision_adds_only_what_it_improved_and_nothing_held_falls_when_another_episode_is_built():
    outcomes = [
        SUSSED,
        _design_go("count", 0.3),
        _design_go("count_again", 0.3, revise="count"),  # the same Episode designed again, no better: nothing
        _design_go("count_third", 0.2, revise="count_again"),  # worse: nothing, and nothing falls
        _design_go("count_fourth", 0.5, revise="count_third"),  # better: what it improved
        _design_go("other", 0.0),  # another Episode whose design earned nothing: nothing falls
        _design_go("third", 0.4),
    ]
    credits, summaries = _credits(outcomes)
    gains = [after - before for before, after in zip(credits, credits[1:])]
    assert gains[2] == 0 and gains[3] == 0 and gains[5] == 0
    assert gains[4] > 0 and gains[6] > 0 and all(gain >= 0 for gain in gains)
    # The improvement of a revision is what its line gains: the same as a first design of 0.2 more share would.
    lines = {line["line"]: line for line in root_credit.episodes(summaries[-1])["lines"]}
    assert set(lines) == {"count", "other", "third"} and lines["count"]["designed"] == pytest.approx(0.5)
    assert lines["count"]["episodes"] == ["count", "count_again", "count_third", "count_fourth"]


def test_a_design_that_failed_or_reported_no_levels_is_worth_nothing_and_its_share_is_read_from_the_levels_it_reports():
    failed = {"choice": "design", "episode": "x", "commissioned": [{"child": "design_child", "request": {"name": "x"}, "failed": "broke"}]}
    no_levels = {**_design_go("y", 0.0), "commissioned": [{"child": "design_child", "request": {"name": "y"}, "taken": {"found": {"episode": "y"}, "not_settled": {}, "needs": []}}]}
    credits, _ = _credits([SUSSED, failed, no_levels])
    assert credits[1] == credits[2] == credits[3]
    # The root reads the share on its own scale from the levels the report gives: nothing when every level is
    # nothing, all when every level is whole, a level never made counting as nothing.
    share = lambda **levels: root_credit.designed_share({"levels": {**dict.fromkeys(LEVELS, 0.0), **levels}})  # noqa: E731
    assert share() == 0.0 and root_credit.designed_share({"levels": dict.fromkeys(LEVELS, 1.0)}) == pytest.approx(1.0)
    assert share(real=None) == share() and share(scripted=0.5) < share(scripted=1.0)
    # What the folder does counts for more than how its files read, a real run most.
    assert share(static=1.0) < share(scripted=1.0) < share(real=1.0)
    # The fraction kept for the criteria share is the root's own setting.
    assert share(criteria=1.0) == pytest.approx(root_credit.SETTINGS["design_criteria"])


# -- what a built Episode's runs bring back: the rest of what its design says it can be worth ------------------------


NAMED = {"choice": "name_measures", "measures": [_measure()], "truths": []}
ANSWER = "B, from page 4: 'the figure is 12'"
PASSAGE = "page 4, line 3: 'the figure is 12'"


def _run_go(child, found=None, not_settled=None, failed=None):
    """A run go of a built Episode: the report the root took from it (no rows), or the words of a failure."""

    entry = {"child": child, "request": {}}
    if failed is not None:
        entry["failed"] = failed
    else:
        entry["taken"] = {"found": dict(found or {}), "not_settled": dict(not_settled or {}), "needs": [], "rows": [], "written": []}
    return {"choice": "run", "commissioned": [entry]}


def _gains(outcomes):
    credits, summaries = _credits(outcomes)
    return [after - before for before, after in zip(credits, credits[1:])], summaries


def test_a_run_that_brings_every_asked_piece_back_found_raises_the_credit_by_what_the_sheet_said_pieces_found_add():
    base = [NAMED, SUSSED, _design_go("look", 0.6)]
    gains, summaries = _gains([*base, _run_go("look", {"answer": ANSWER, "passage": PASSAGE})])
    said = summaries[len(base)]["episodes_sheet"]["pieces_found_add"]
    assert said > 0 and gains[-1] == pytest.approx(said)
    # One of the two brought back raises it by less than all of them would.
    gains, _ = _gains([*base, _run_go("look", {"answer": ANSWER}, {"passage": "not_looked"})])
    assert 0 < gains[-1] < said
    # With every piece brought back nothing is left for runs to add.
    _, summaries = _gains([*base, _run_go("look", {"answer": ANSWER, "passage": PASSAGE})])
    assert summaries[-1]["episodes_sheet"]["pieces_found_add"] == 0.0


@pytest.mark.parametrize(
    "run",
    [
        _run_go("look", failed="the folder does not load"),
        _run_go("look", {}, {"answer": "not_looked", "passage": "could_not_look: the search tool timed out"}),
        _run_go("look", {"answer": "nothing_there", "passage": "not_looked (ran out of goes)"}),
        _run_go("look", {"answer": {"what": "the index", "outcome": "nothing_there", "holds": None}, "passage": "  "}),
        _run_go("look", {"answer": [{"what": "by search", "outcome": "nothing_there"}, {"what": "by listing", "outcome": "could_not_look", "holds": "denied"}]}),
    ],
    ids=["failed", "words_in_not_settled", "words_in_found", "an_entry_word_and_an_empty_text", "every_way_came_to_nothing"],
)
def test_a_run_that_failed_or_brings_back_only_words_leaves_the_credit_where_it_was_and_one_found_piece_raises_it(run):
    base = [NAMED, SUSSED, _design_go("look", 0.6)]
    gains, _ = _gains([*base, run, _run_go("look", {"answer": ANSWER}, {"passage": "not_looked"})])
    assert gains[-2] == 0.0 and gains[-1] > 0


def test_the_same_piece_again_adds_nothing_whatever_it_held_and_a_further_piece_adds():
    gains, _ = _gains(
        [
            NAMED,
            _design_go("look", 0.6),
            _run_go("look", {"answer": ANSWER}, {"passage": "not_looked"}),
            _run_go("look", {"answer": ANSWER}, {"passage": "not_looked"}),
            _run_go("look", {"answer": "C, from page 9"}, {"passage": "nothing_there"}),
            _run_go("look", {"passage": PASSAGE}, {"answer": "not_looked"}),
        ]
    )
    assert gains[2] > 0 and gains[3] == 0.0 and gains[4] == 0.0 and gains[5] > 0


def test_an_episode_and_its_revision_share_a_line_and_a_piece_counts_once_on_it():
    gains, summaries = _gains(
        [
            NAMED,
            _design_go("look", 0.6),
            _run_go("look", {"answer": ANSWER}, {"passage": "not_looked"}),
            _design_go("look_again", 0.6, revise="look"),
            _run_go("look_again", {"answer": ANSWER}, {"passage": "not_looked"}),
            _run_go("look_again", {"passage": PASSAGE}, {"answer": "not_looked"}),
        ]
    )
    assert gains[2] > 0 and gains[3] == 0.0 and gains[4] == 0.0 and gains[5] > 0
    [line] = root_credit.episodes(summaries[-1])["lines"]
    assert line["episodes"] == ["look", "look_again"] and line["brought"] == pytest.approx(1.0)


def test_the_part_never_falls_when_a_later_run_asks_a_piece_it_does_not_find():
    gains, _ = _gains(
        [
            NAMED,
            _design_go("look", 0.6),
            _run_go("look", {"answer": ANSWER, "passage": PASSAGE}),
            _run_go("look", {}, {"answer": "not_looked", "passage": "not_looked", "figure": "nothing_there", "table": "not_looked"}),
            _run_go("look", {"figure": "12, page 4"}, {"table": "could_not_look: no such file"}),
        ]
    )
    assert gains[2] > 0 and gains[3] == 0.0 and gains[4] == 0.0 and all(gain >= 0 for gain in gains)


def test_with_the_same_pieces_brought_back_a_higher_design_share_is_worth_more():
    def run_gain(share):
        gains, _ = _gains([NAMED, _design_go("look", share), _run_go("look", {"answer": ANSWER}, {"passage": "not_looked"})])
        return gains[-1]

    assert 0 < run_gain(0.3) < run_gain(0.8)


def _clause(words, marker):
    """The sentence part of ``words`` that holds ``marker``, between the semicolons or full stops around it."""

    at = words.index(marker)
    start = max(words.rfind(";", 0, at), words.rfind(". ", 0, at))
    ends = [end for end in (words.find(";", at), words.find(". ", at)) if end != -1]
    return words[start + 1 : min(ends) if ends else len(words)]


def test_what_the_root_is_told_of_a_design_alone_states_the_share_the_credit_uses():
    stated = f"{root_credit.SETTINGS['design_alone']:g}"
    for words in (root_credit.MEANING, root_words.EVIDENCE):
        assert stated in _clause(words, "before any run")
