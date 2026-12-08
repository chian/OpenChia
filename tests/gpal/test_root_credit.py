"""Behaviour of the root Episode's credit, the scoring sheet of evidence, and of its reading of a built Episode's report.

The claims, rows, sheets, reports and goes here are made up; the sheets are
filled by the library's real graders. The contracts of the scoring sheet: the
same piece of evidence again adds nothing, a new piece always adds and a
tighter one adds more; evidence in several ways of learning earns more than
the same in one; a claim a truth names cannot reach, by calculated and
simulated evidence alone, the knowing it has with observed evidence too; a
claim no truth names has no observed column, and calculated evidence can fill
it; simulated evidence never moves a claim, and observed evidence alone moves a
claim a truth names; the gap is shown only when both an observed and a worked
out value exist; knowing never falls as evidence comes and never exceeds 1;
the credit never exceeds the most and comes near it only for a claim both known
and moved; what the task returned moves a claim in full, while what the run
worked out itself moves a claim no truth names only as far as it is known, so
such a claim at its target earns more the better it is known, two columns make
the same movement count for more than one, and a run's own two hold-out scores
past the target earn little; "counts" and "moving_counted" on the sheet are
what the credit used;
a new piece never lowers the credit, and with the same evidence a claim shown
further never earns less; what each column says a new piece adds is
what the credit gains when such a piece comes and moves nothing, it falls as
the column fills, and an empty observed column beside a filled calculated one
pays more for one; rows from a child's report, with no sheet, go through;
truths left out are no truths; a truth naming several claims gives each an
observed column that its observed rows fill and move, and a truth that names
one claim by its name alone reads as a list of that one name.

The situation and the credit: noting an item pays, its first use pays once
more and the same again pays nothing, and what the situation sheet says each
would add is what the credit gains; the claims and the situation together earn
more than the sum of each alone; the credit can rise before any claim is
named; the most is reached only with every part full, the Episodes built among
them. What the Episodes built are worth: a design at full share raises the
credit by what the sheet said such a design adds, a refine raises it by its
credit, less than a full one would, and the same refine again, or a weaker one,
adds nothing; a revision adds only what it improved on its line, and nothing
falls when another Episode is built; a design that failed or was never graded
is worth nothing, and a design's share is its credit over its most. Certainty: each test's
interpretation gives a certainty from 0 to 1, more for the surer result of its
own kind; the credit depends on a piece only through its certainty; a test
added with its own interpretation is read with no change to the credit. The
contracts of the claims' sheets read ``held``, the claims' part; what a new
piece adds is read in credit (changed with the situation: it was read in the
claims' part, which was the credit until then).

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

from gpal.episodic_workflow.episode_support import statistical_tests
from gpal.episodic_workflow.episode_support.statistical_tests import count_out_of, scores_over_splits, single_measurement
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from gpal.episodic_workflow.root import credit as root_credit
from gpal.episodic_workflow.root.messages import internal_summary as root_summary
from gpal.episodic_workflow.episode_support import report_reading
from gpal.episodic_workflow.root.messages import read_from_child as root_read

TASK = "The work is judged on accuracy on the held-out cases and on the seconds one run takes."


def _library(function):
    """The name a recorded tool call carries under "library" for a function bound from the library."""

    return f"{function.__module__}.{function.__qualname__}"


RUN_COMMAND = _library(run_command)


def _claim(name="accuracy", better="higher", without_work=0.5, target=0.9, weight=1.0):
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


def _truth(claim="accuracy"):
    return {"name": "scorer", "what": f"the {claim} a submission scores", "claim": claim, "limit": None, "quoted_from_task": "judged"}


def _row(value, run=1, claim="accuracy", episode="built", go=1, command=1):
    """A row as a child's report gives it: no way, no test, no sheet."""

    return {
        "claim": claim,
        "value": value,
        "episode": episode,
        "run": run,
        "go": go,
        "command": command,
        "exit_code": 0,
        "printed_by": "python evaluate.py",
    }


SECONDS = {"better": "lower", "without_work": 100.0, "target": 20.0}


def _graded(sheet, way, claim="accuracy", run=1, of=None):
    """A row of the root's own enter: the sheet a grader filled, the certainty its test reads it as for the claim
    (``of``, else the claims these cases use by that name), and the way it was learned."""

    of = of or (_claim("seconds", **SECONDS) if claim == "seconds" else _claim(claim))
    return {
        **_row(sheet["value"], run=run, claim=claim, episode="root", go=run),
        "lower": sheet["lower"],
        "upper": sheet["upper"],
        "test": sheet["test"],
        "sheet": sheet,
        **root_credit.certainty_for(of, sheet),
        "way": way,
        "truth": "scorer" if way == "observed" else None,
    }


def _single(value, way, claim="accuracy", run=1):
    return _graded(single_measurement(value), way, claim, run)


def _held(claims, rows, truths=()):
    """What the claims hold: the claims' part of the credit, which these contracts of the claims' sheets are about."""

    return root_credit.held(claims, rows, list(truths))


def _credit(claims, rows, truths=(), situation=(), built=()):
    standing = {"task": TASK, "claims": claims, "rows": rows, "truths": list(truths), "situation": list(situation), "built": list(built)}
    return root_credit.credit(standing)


def _sheet(rows, truths=(), claim=None):
    claim = claim or _claim()
    return root_credit.sheets([claim], rows, list(truths))[claim["name"]]


def test_no_rows_hold_nothing():
    assert _held([_claim()], []) == 0
    assert _held([_claim()], [], [_truth()]) == 0


def test_a_traced_row_raises_the_credit():
    assert _held([_claim()], [_row(0.7)]) > _held([_claim()], [])


def test_the_same_piece_again_adds_nothing_whoever_showed_it():
    claim = _claim()
    for truths in ([], [_truth()]):
        for way in ("observed", "calculated", "simulated"):
            once = [_single(0.7, way, run=1)]
            again = once + [_single(0.7, way, run=2), {**_single(0.7, way, run=3), "episode": "other"}]
            assert _held([claim], again, truths) == pytest.approx(_held([claim], once, truths))
    assert _held([claim], [_row(0.7, episode="a"), _row(0.7, episode="root")]) == pytest.approx(_held([claim], [_row(0.7)]))


def test_a_new_piece_always_adds_and_a_more_certain_one_adds_more():
    claim = _claim()
    start = [_single(0.6, "calculated")]
    one_more = start + [_single(0.65, "calculated", run=2)]
    less_certain = start + [_graded(scores_over_splits([0.45, 0.85, 0.60, 0.70]), "calculated", run=2)]
    more_certain = start + [_graded(scores_over_splits([0.64, 0.66, 0.65, 0.65]), "calculated", run=2)]
    assert less_certain[-1]["certainty"] < more_certain[-1]["certainty"]
    for truths in ([], [_truth()]):
        base = _held([claim], start, truths)
        assert base < _held([claim], one_more, truths)
        assert base < _held([claim], less_certain, truths)
        assert _held([claim], less_certain, truths) < _held([claim], more_certain, truths)


def test_a_piece_of_another_test_adds_by_the_certainty_its_own_test_states():
    """A count out of a number tried and scores over splits reach the same claim, each weighed by the certainty its
    own test reads its sheet as."""

    claim = _claim(without_work=0.0, target=1.0)
    start = [_single(0.6, "calculated")]
    few = start + [_graded(count_out_of(6, 10), "calculated", run=2, of=claim)]
    many = start + [_graded(count_out_of(600, 1000), "calculated", run=2, of=claim)]
    assert _held([claim], start) < _held([claim], few) < _held([claim], many)


def test_evidence_in_two_ways_earns_more_than_the_same_in_one():
    claim = _claim()
    one_way = [_single(0.6, "calculated"), _single(0.62, "calculated", run=2)]
    two_ways = [_single(0.6, "calculated"), _single(0.62, "simulated", run=2)]
    assert _sheet(two_ways)["knowing"] > _sheet(one_way)["knowing"]


def _many(way, count=200, claim="accuracy"):
    """Many different, tight pieces of one way."""

    return [_graded(scores_over_splits([0.6 + i * 1e-4] * 3), way, claim, run=i + 1) for i in range(count)]


def test_a_claim_a_truth_names_cannot_reach_by_worked_out_evidence_what_it_knows_with_observed_evidence_too():
    worked_out = _many("calculated") + _many("simulated")
    with_observed = worked_out + [_single(0.6, "observed")]
    alone = _sheet(worked_out, [_truth()])
    assert alone["left_out"] == []
    assert alone["knowing"] < _sheet(with_observed, [_truth()])["knowing"]
    assert alone["knowing"] < _sheet(_many("observed") + worked_out, [_truth()])["knowing"]


def test_with_no_truth_for_a_claim_the_observed_column_is_left_out_and_worked_out_evidence_can_fill_it():
    worked_out = _many("calculated") + _many("simulated")
    untold = _sheet(worked_out)
    told = _sheet(worked_out, [_truth()])
    assert untold["left_out"] == ["observed"]
    assert untold["knowing"] > told["knowing"]
    assert untold["knowing"] > 0.9
    a_truth_of_another_claim = [_truth("seconds")]
    assert _sheet(worked_out, a_truth_of_another_claim)["knowing"] == pytest.approx(untold["knowing"])


def test_a_truth_naming_two_claims_gives_each_an_observed_column_that_its_observed_rows_fill_and_move():
    claims = [_claim(), _claim("final_accuracy")]
    both = {**_truth(), "claim": ["accuracy", "final_accuracy"]}
    rows = [_single(0.7, "observed", claim="final_accuracy")]
    sheets = root_credit.sheets(claims, rows, [both])
    untold = root_credit.sheets(claims, rows, [_truth()])["final_accuracy"]

    for name in ("accuracy", "final_accuracy"):
        assert sheets[name]["left_out"] == [] and sheets[name]["told_by"] == [both["name"]]
    assert sheets["final_accuracy"]["columns"]["observed"]["pieces"] == 1 and sheets["final_accuracy"]["moving"] > 0
    assert untold["left_out"] == ["observed"] and untold["columns"]["observed"]["pieces"] == 0
    # Where it stands is shown beside where it started and where it is going.
    claim = claims[1]
    assert (sheets["final_accuracy"]["without_work"], sheets["final_accuracy"]["target"]) == (claim["without_work"], claim["target"])


def test_a_truth_named_by_one_name_reads_as_a_list_of_that_one_name():
    """A record made before a truth could name several claims holds one name; it reads as it did."""

    claims = [_claim(), _claim("seconds", better="lower", without_work=100.0, target=20.0)]
    rows = [_single(0.7, "observed"), _single(50.0, "observed", claim="seconds", run=2), _row(0.6, run=3)]
    assert root_credit.told_about(_truth()) == root_credit.told_about({**_truth(), "claim": ["accuracy"]}) == ["accuracy"]
    assert root_credit.sheets(claims, rows, [_truth()]) == root_credit.sheets(claims, rows, [{**_truth(), "claim": ["accuracy"]}])
    assert _held(claims, rows, [_truth()]) == pytest.approx(_held(claims, rows, [{**_truth(), "claim": ["accuracy"]}]))


def test_an_observed_row_for_a_claim_no_truth_names_counts_as_calculated():
    """A step that asked a truth about one claim may print evidence for another; for that one it is evidence in hand."""

    as_observed, as_calculated = [_single(0.7, "observed")], [_single(0.7, "calculated")]
    assert _held([_claim()], as_observed) == pytest.approx(_held([_claim()], as_calculated))


def test_simulated_evidence_never_moves_a_claim():
    for truths in ([], [_truth()]):
        sheet = _sheet([_single(0.9, "simulated"), _graded(scores_over_splits([0.88, 0.9, 0.92]), "simulated", run=2)], truths)
        assert sheet["moving"] == 0
        assert sheet["knowing"] > 0


def test_moving_comes_from_observed_rows_when_a_truth_names_the_claim():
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
    # On a claim a truth names, an observed task score re-weighs every forecast before it by how accurate it was,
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
    claims = [_claim(weight=3.0), _claim("seconds", better="lower", without_work=100.0, target=20.0, weight=0.5)]
    seconds = [_graded(scores_over_splits([1.0 + i * 1e-3] * 3), way, "seconds", run=i) for way in ("observed", "calculated", "simulated") for i in range(200)]
    rows = _many("observed") + _many("calculated") + _many("simulated") + seconds
    for truths in ([], [_truth()], [_truth(), _truth("seconds")]):
        held = _held(claims, rows, truths)
        assert held <= root_credit.most(claims)
        assert held > 0.5 * root_credit.most(claims)


def _at(value, way, count, claim="accuracy"):
    """``count`` different, tight pieces of one way, all at ``value``."""

    return [_graded(scores_over_splits([value + i * 1e-6] * 3), way, claim, run=i + 1) for i in range(count)]


def test_the_credit_comes_near_the_most_only_for_a_claim_both_known_and_moved():
    claim, most = _claim(), root_credit.most([_claim()])
    gaps = []
    for count in (1, 10, 100, 1000):
        full = _at(0.9, "observed", count) + _at(0.9, "calculated", count) + _at(0.9, "simulated", count)
        gaps.append(most - _held([claim], full, [_truth()]))
        halfway = _at(0.7, "observed", count) + _at(0.7, "calculated", count) + _at(0.7, "simulated", count)
        sheet = _sheet(halfway, [_truth()])
        assert sheet["knowing"] < 1 and sheet["moving"] == pytest.approx(0.5, abs=0.01)
        assert most - _held([claim], halfway, [_truth()]) >= root_credit.SETTINGS["scoring"] * (1 - sheet["moving"])
    # At the target, more evidence in every column brings the credit ever closer to the most, never past it.
    assert all(later < earlier for earlier, later in zip(gaps, gaps[1:]))
    assert gaps[-1] > 0 and gaps[-1] < 0.1 * gaps[0]


def test_a_claim_the_run_shows_at_its_target_earns_more_the_better_it_is_known_and_nothing_for_moving_with_nothing_known():
    """A claim no truth names is moved by what the run worked out itself, which counts as far as the claim is known."""

    claim, scoring = _claim(), root_credit.SETTINGS["scoring"]
    assert _held([claim], []) == 0
    rows, before = [], 0.0
    for run, (value, way) in enumerate([(0.9, "calculated"), (0.95, "simulated"), (0.92, "calculated"), (0.97, "simulated")], start=1):
        rows.append(_single(value, way, run=run))
        sheet, credit = _sheet(rows), _held([claim], rows)
        assert sheet["moving"] == pytest.approx(1.0)
        assert credit > before
        # What moving earns is never more than the claim is known.
        moving_part = credit - root_credit.SETTINGS["learning"] * sheet["knowing"]
        assert moving_part <= scoring * sheet["knowing"] + 1e-12
        before = credit


def test_what_the_task_returned_moves_a_claim_in_full_however_little_it_is_known():
    claim, scoring = _claim(), root_credit.SETTINGS["scoring"]
    returned = [_single(0.9, "observed")]
    told, worked_out = _sheet(returned, [_truth()]), _sheet([_single(0.9, "calculated")])
    assert told["knowing"] < 0.1 and told["moving_counted"] == told["moving"] == pytest.approx(1.0)
    assert _held([claim], returned, [_truth()]) - root_credit.SETTINGS["learning"] * told["knowing"] == pytest.approx(scoring)
    # The same number worked out by the run itself, on a claim no truth names, counts for far less.
    assert worked_out["moving"] == pytest.approx(1.0) and worked_out["moving_counted"] < 0.25 * told["moving_counted"]


def test_adding_a_task_score_never_lowers_the_credit_but_a_truth_that_reweighs_a_forecast():
    chance = random.Random(11)
    claims = [_claim(), _claim("seconds", better="lower", without_work=100.0, target=20.0, weight=0.5)]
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
            credit = _held(claims, rows, truths)
            told = any(name in root_credit.told_about(truth) for truth in truths)
            if not (told and way == "observed"):
                assert credit >= before - 1e-12
            before = credit


def test_with_the_same_evidence_a_claim_shown_further_toward_its_target_never_earns_less():
    """The same tests, ways and ranges, each value shifted by the same amount: only where the claim stands differs."""

    chance = random.Random(5)
    claim = _claim()
    for truths, mover in (([], "calculated"), ([_truth()], "observed")):
        base = [[chance.uniform(0.3, 0.6) for _ in range(3)] for _ in range(4)]
        ways = [mover, "simulated", mover, "calculated"]
        credits = []
        for shift in (0.0, 0.05, 0.1, 0.2, 0.3, 0.5):
            rows = [_graded(scores_over_splits([s + shift for s in scores]), way, run=run) for run, (scores, way) in enumerate(zip(base, ways), start=1)]
            credits.append(_held([claim], rows, truths))
        assert all(later >= earlier - 1e-12 for earlier, later in zip(credits, credits[1:]))
        assert credits[-1] > credits[0]


def test_evidence_in_two_columns_makes_the_same_movement_count_for_more_than_the_same_weight_in_one():
    claim, at_target = _claim(), _single(0.9, "calculated", run=1)
    one_column = [at_target, _single(0.91, "calculated", run=2)]
    two_columns = [at_target, _single(0.91, "simulated", run=2)]
    one, two = _sheet(one_column), _sheet(two_columns)
    assert one["moving"] == two["moving"] == pytest.approx(1.0)
    assert two["moving_counted"] > one["moving_counted"]
    assert _held([claim], two_columns) > _held([claim], one_column)


def test_moving_counted_on_the_sheet_is_what_the_credit_used():
    chance = random.Random(3)
    claims = [_claim(weight=2.0), _claim("seconds", better="lower", without_work=100.0, target=20.0, weight=0.5)]
    learning, scoring = root_credit.SETTINGS["learning"], root_credit.SETTINGS["scoring"]
    for truths in ([], [_truth()], [_truth("seconds")]):
        rows = []
        for run in range(1, 40):
            name = chance.choice(("accuracy", "seconds"))
            value = chance.uniform(0.4, 1.0) if name == "accuracy" else chance.uniform(5.0, 120.0)
            rows.append(_single(round(value, 3), chance.choice(("observed", "calculated", "simulated")), name, run=run))
            sheets = root_credit.sheets(claims, rows, truths)
            for sheet in sheets.values():
                # What the task returned counts in full; what the run worked out, as far as the claim is known.
                assert sheet["counts"] == (1.0 if sheet["told_by"] else sheet["knowing"])
                assert 0 <= sheet["moving_counted"] <= sheet["moving"]
                assert sheet["moving_counted"] == pytest.approx(sheet["moving"] * sheet["counts"])
            from_sheets = sum(c["weight"] * (learning * sheets[c["name"]]["knowing"] + scoring * sheets[c["name"]]["moving_counted"]) for c in claims)
            assert _held(claims, rows, truths) == pytest.approx(from_sheets)


def test_two_calculated_pieces_past_the_target_on_a_claim_no_truth_names_earn_less_than_a_quarter_of_the_most():
    """A run's own hold-out scores, far above the target and twice entered, once marked such a claim reached; they are
    known a little, so they count as moved a little."""

    claim = _claim(without_work=0.0, target=0.52)
    rows = [
        _graded(scores_over_splits([0.78, 0.95, 0.86, 0.82, 0.90]), "calculated", run=1, of=claim),
        _graded(scores_over_splits([0.80, 0.96, 0.88, 0.83, 0.905]), "calculated", run=2, of=claim),
    ]
    sheet = _sheet(rows, claim=claim)
    assert sheet["left_out"] == ["observed"] and sheet["moving"] == pytest.approx(1.0)
    assert _held([claim], rows) < 0.25 * root_credit.most([claim])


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
def test_a_new_piece_adds_is_what_the_credit_gains_when_such_a_piece_comes_and_does_not_move_the_claim(filled, told, noted):
    """Changed: the gain is read in credit, which combines the claims with the situation (it was read in the claims'
    part, which was the credit until the situation was)."""

    claim, truths = _claim(), [_truth()] if told else []
    share = root_credit.situation({"situation": noted, "claims": [claim], "rows": filled, "truths": truths})["share"]
    sheet = root_credit.sheets([claim], filled, truths, share)[claim["name"]]
    before = _credit([claim], filled, truths, noted)
    for way, column in sheet["columns"].items():
        if way in sheet["left_out"]:
            assert column["a_new_piece_adds"] is None
            continue
        # A different single measurement, at the claim's value with no work, so it moves nothing.
        piece = _single(claim["without_work"], way, run=9)
        after = _credit([claim], [*filled, piece], truths, noted)
        assert _sheet([*filled, piece], truths, claim)["moving"] == sheet["moving"]
        assert column["a_new_piece_adds"] == pytest.approx(after - before), way


def test_a_new_piece_adds_less_as_its_column_fills():
    claim, rows = _claim(), []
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

    claim = _claim()
    child_rows = [_row(0.7, run=1), {**_row(0.8, run=2), "way": "simulated"}]
    sheet = _sheet(child_rows)
    assert (sheet["columns"]["calculated"]["pieces"], sheet["columns"]["simulated"]["pieces"]) == (1, 1)
    assert sheet["columns"]["calculated"]["held"] == pytest.approx(statistical_tests.SETTINGS["single_measurement_certainty"])
    assert sheet["columns"]["calculated"]["latest"]["test"] == "single_measurement"
    assert sheet["runs"] == 2
    assert _held([claim], child_rows) > _held([claim], child_rows[:1]) > 0


def test_truths_left_out_are_no_truths():
    claims, rows = [_claim()], [_row(0.7), _single(0.8, "observed", run=2)]
    assert root_credit.held(claims, rows) == pytest.approx(root_credit.held(claims, rows, []))
    assert root_credit.sheets(claims, rows) == root_credit.sheets(claims, rows, [])
    assert root_credit.credit({"task": TASK, "claims": claims, "rows": rows}) == pytest.approx(_credit(claims, rows, []))


def test_a_result_that_came_out_badly_adds_as_much_to_knowing_as_one_that_came_out_well():
    claim = _claim()
    bad = _held([claim], [_row(0.5)])
    worse_than_nothing = _held([claim], [_row(0.3)])
    good = _held([claim], [_row(0.9)])
    assert bad > 0
    assert bad == pytest.approx(worse_than_nothing)
    # What the good one earns beyond the bad one is its movement, counted as far as the claim is known.
    assert good - bad == pytest.approx(root_credit.SETTINGS["scoring"] * _sheet([_row(0.9)])["moving_counted"])


def test_a_second_piece_adds_less_than_the_first():
    claim = _claim()
    none = _held([claim], [])
    one = _held([claim], [_row(0.7, run=1)])
    two = _held([claim], [_row(0.7, run=1), _row(0.69, run=2)])
    assert two > one
    assert two - one < one - none


def test_a_value_past_the_target_moves_as_far_as_the_target():
    claim = _claim()
    at_target = _held([claim], [_row(0.9)])
    past = _held([claim], [_row(0.99)])
    assert past == pytest.approx(at_target)


def test_past_the_target_for_a_claim_where_lower_is_better():
    claim = _claim("seconds", better="lower", without_work=100.0, target=20.0)
    at_target = _held([claim], [_row(20.0, claim="seconds")])
    past = _held([claim], [_row(5.0, claim="seconds")])
    halfway = _held([claim], [_row(60.0, claim="seconds")])
    assert past == pytest.approx(at_target)
    assert halfway < at_target


def test_moving_is_the_furthest_row_not_the_latest():
    claim = _claim()
    furthest_first = _held([claim], [_row(0.8, run=1), _row(0.6, run=2)])
    furthest_last = _held([claim], [_row(0.6, run=1), _row(0.8, run=2)])
    assert furthest_first == pytest.approx(furthest_last)


def test_each_claim_counts_by_its_weight():
    light = _held([_claim(weight=1.0)], [_row(0.7)])
    heavy = _held([_claim(weight=4.0)], [_row(0.7)])
    assert heavy == pytest.approx(4 * light)


# Reading a built Episode's report: only a number the command it names printed becomes a row.

CLAIM = _claim()


def _commissioned(child, request, taken):
    return {"child": child, "request": request, "taken": taken}


def _summary_after(*runs):
    """The root's summary after it named its claim, had "built" designed, and commissioned it once for each of ``runs`` (its rows)."""

    named = {"choice": "name_claims", "why": "named", "claims": [CLAIM]}
    designed = {
        "choice": "design",
        "why": "built",
        "commissioned": [
            _commissioned("design_child", {"name": "built"}, {"found": {"episode": "built", "checks": {}}, "not_settled": {}, "needs": []})
        ],
    }
    ran = [
        {
            "choice": "run",
            "why": "ran",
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


def _piece(value, go=1, command=1):
    return {"claim": "accuracy", "value": value, "go": go, "command": command}


def test_a_number_the_named_command_printed_becomes_a_row_and_is_not_listed_as_written():
    goes = _goes(_command(exit_code=3))
    read = root_read.read_from_child("built", _report(measured=_piece(0.8123)), _summary_after(), goes)
    assert [row["value"] for row in read["rows"]] == [0.8123]
    row = read["rows"][0]
    ran = goes[0]["calls"][0]["returned"]
    assert (row["claim"], row["episode"], row["go"], row["command"]) == ("accuracy", "built", 1, 1)
    assert (row["printed_by"], row["exit_code"]) == (ran["command"], ran["exit_code"])
    assert read["written"] == []


def test_go_and_command_count_from_one_across_every_terminal_call_of_the_go():
    """Command k of a go is the k-th command its calls of the library's run_command ran, in order."""

    first = _command("python warm.py", "warming up\n")
    second = _command("python other.py", "accuracy: 0.70\n")
    third = _command("python evaluate.py", "accuracy: 0.8123\n", exit_code=2)
    goes = [_go(1, _command_call(_command("ls", "data\n"))), _go(2, _command_call(first), _command_call(second), _command_call(third))]
    read = root_read.read_from_child(
        "built", _report(early=_piece(0.70, go=2, command=2), late=_piece(0.8123, go=2, command=3)), _summary_after(), goes
    )
    assert [(row["value"], row["printed_by"], row["exit_code"]) for row in read["rows"]] == [
        (0.70, second["command"], second["exit_code"]),
        (0.8123, third["command"], third["exit_code"]),
    ]
    assert all(row["go"] == 2 for row in read["rows"])


def test_a_row_is_stamped_with_that_episodes_count_of_runs_this_one_included():
    first = root_read.read_from_child("built", _report(measured=_piece(0.8123)), _summary_after(), _goes())
    second_summary = _summary_after([{**first["rows"][0]}])
    second = root_read.read_from_child("built", _report(measured=_piece(0.8123)), second_summary, _goes())
    assert (first["rows"][0]["run"], second["rows"][0]["run"]) == (1, 2)


def test_a_number_only_written_in_the_report_is_listed_and_raises_no_credit():
    read = root_read.read_from_child("built", _report(measured=_piece(0.8765)), _summary_after(), _goes())
    assert read["rows"] == []
    assert [entry["value"] for entry in read["written"]] == [0.8765]
    assert _held([CLAIM], read["rows"]) == _held([CLAIM], [])


def test_a_number_the_command_printed_raises_the_credit_and_the_same_number_it_only_echoed_does_not():
    printed = root_read.read_from_child("built", _report(measured=_piece(0.8123)), _summary_after(), _goes())
    echoed = root_read.read_from_child(
        "built", _report(measured=_piece(0.8123)), _summary_after(), _goes(_command("echo 0.8123", "0.8123\n"))
    )
    assert echoed["rows"] == []
    assert _held([CLAIM], printed["rows"]) > _held([CLAIM], echoed["rows"])


def test_a_number_another_command_printed_does_not_count_for_the_command_named():
    goes = _goes(_command("python other.py", "accuracy: 0.8123\n"), _command("python evaluate.py", "done\n"))
    named_other = root_read.read_from_child("built", _report(measured=_piece(0.8123, command=2)), _summary_after(), goes)
    named_printer = root_read.read_from_child("built", _report(measured=_piece(0.8123, command=1)), _summary_after(), goes)
    assert named_other["rows"] == []
    assert [entry["value"] for entry in named_other["written"]] == [0.8123]
    assert [row["printed_by"] for row in named_printer["rows"]] == ["python other.py"]


def test_a_go_that_does_not_exist_is_written_with_why():
    read = root_read.read_from_child("built", _report(measured=_piece(0.8123, go=5)), _summary_after(), _goes())
    assert read["rows"] == []
    assert [entry["value"] for entry in read["written"]] == [0.8123]
    assert read["written"][0]["why"]


def test_traced_and_written_numbers_of_one_report_are_separated():
    read = root_read.read_from_child(
        "built", _report(measured=_piece(0.8123), hoped=_piece(0.95)), _summary_after(), _goes()
    )
    assert [row["value"] for row in read["rows"]] == [0.8123]
    assert [entry["value"] for entry in read["written"]] == [0.95]


def test_what_a_child_expects_of_a_step_is_listed_as_written_beside_the_step_and_is_no_row():
    """A child's simulation printed what it expects; the step was not taken, so the expectation is a plain number."""

    goes = _goes(_command("python simulate.py", "expected accuracy 0.71\n"))
    step = {"command": "python submit.py models/b.pt", "expected_accuracy": 0.71}
    read = root_read.read_from_child("built", _report(step=step), _summary_after(), goes)
    assert read["rows"] == []
    assert [(entry["where"], entry["value"]) for entry in read["written"]] == [("step.expected_accuracy", 0.71)]
    assert read["found"]["step"] == step
    assert _held([CLAIM], read["rows"]) == _held([CLAIM], [])


def _printed_by_the_childs_own_code(printed):
    """The same go three ways that no library terminal tool ran: the go's own outcome lists the command, a function
    written in the child's folder under the name run_command returned it, and the library's run_command raised."""

    return [
        _go(1, outcome={"commands": [printed]}),
        _go(1, {"tool": "run_command", "library": None, "arguments": {"command": printed["command"]}, "returned": printed}),
        _go(1, {"tool": "run_command", "library": RUN_COMMAND, "arguments": {"command": printed["command"]}, "raised": "OSError: gone"}),
    ]


@pytest.mark.parametrize("unbacked", range(3), ids=["outcome_says", "own_function", "raised"])
def test_a_row_needs_a_recorded_library_call_behind_it(unbacked):
    printed = _command()
    backed = root_read.read_from_child("built", _report(measured=_piece(0.8123)), _summary_after(), [_go(1, _command_call(printed))])
    go = _printed_by_the_childs_own_code(printed)[unbacked]
    read = root_read.read_from_child("built", _report(measured=_piece(0.8123)), _summary_after(), [go])
    assert [row["value"] for row in backed["rows"]] == [0.8123]
    assert read["rows"] == []
    assert [entry["value"] for entry in read["written"]] == [0.8123]


MALFORMED_GOES = [
    None,
    "the goes",
    [None, 7, "go"],
    [{"go": 1}],
    [{"go": 1, "outcome": None, "calls": None}],
    [{"go": 1, "outcome": {"commands": [None, 5, {"command": 3}]}, "calls": [None, "call", 4]}],
    [_go(1, {"tool": "run_command", "library": RUN_COMMAND, "arguments": {}, "returned": {"commands": [None, 3, ["x"]]}})],
    [_go(1, {"tool": "run_command", "library": RUN_COMMAND, "arguments": {}, "returned": None})],
    [_go(1, {"tool": "run_command", "library": RUN_COMMAND, "arguments": {}, "returned": ["accuracy: 0.8123"]})],
    [_go(1, {"tool": "run_command", "library": RUN_COMMAND, "arguments": {}, "returned": {"output": 0.8123, "command": None}})],
    [_go(1, {"library": RUN_COMMAND})],
]


@pytest.mark.parametrize("goes", MALFORMED_GOES)
def test_whatever_the_goes_hold_the_reading_does_not_raise_and_makes_no_row_from_them(goes):
    read = root_read.read_from_child("built", _report(measured=_piece(0.8123)), _summary_after(), goes)
    assert read["rows"] == []
    assert 0.8123 in [entry["value"] for entry in read["written"]]


MALFORMED_PIECES = [
    {"claim": "accuracy", "value": 0.8123, "go": "1", "command": 1},
    {"claim": "accuracy", "value": 0.8123, "go": True, "command": 1},
    {"claim": "accuracy", "value": 0.8123, "go": None, "command": None},
    {"claim": "accuracy", "value": 0.8123, "go": 0, "command": 0},
    {"claim": "accuracy", "value": 0.8123, "go": -1, "command": 1},
    {"claim": "accuracy", "value": 0.8123, "go": 1.0, "command": 1.5},
    {"claim": "accuracy", "value": 0.8123, "go": 10**30, "command": 1},
    {"claim": "accuracy", "value": 0.8123, "go": 1, "command": [1]},
    {"claim": "accuracy", "value": 0.8123, "go": {"go": 1}, "command": 1},
    {"claim": "accuracy", "value": 0.8123},
    {"claim": "unnamed", "value": 0.8123, "go": 1, "command": 1},
    {"claim": 5, "value": 0.8123, "go": 1, "command": 1},
    {"claim": "accuracy", "value": float("nan"), "go": 1, "command": 1, "also": 0.8123},
    {"claim": "accuracy", "value": [0.8123, {"claim": "accuracy", "value": 0.8123}], "go": 1, "command": 1},
    [{"claim": "accuracy", "value": 0.8123, "go": 1, "command": 9}, None, "text", True],
]


@pytest.mark.parametrize("piece", MALFORMED_PIECES)
def test_whatever_a_report_holds_the_reading_does_not_raise_and_lists_what_it_cannot_take(piece):
    """The run's goes hold a command that printed 0.8123 as command 1 of go 1, so only a well-formed piece is a row."""

    printer = _go(1, _command_call(_command(output="accuracy: 0.8123\n")))
    read = root_read.read_from_child("built", _report(measured=piece), _summary_after(), [printer])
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
    """Built Episodes, each (its design's share, the best credit a refine earned for it), each on a line of its own
    unless ``lines`` names the line of each."""

    return [
        {"name": f"built{place}", "line": f"built{place}" if lines is None else lines[place], "designed": designed, "refined": refined}
        for place, (designed, refined) in enumerate(worth)
    ]


def _items(*tried):
    """Noted items, each tried in the goes given for it (an empty tuple for one no command used)."""

    return [{"name": f"item{place}", "tried": list(goes)} for place, goes in enumerate(tried)]


def test_noting_pays_trying_a_noted_item_pays_once_more_and_the_same_again_pays_nothing():
    claims, rows = [_claim()], [_single(0.7, "calculated")]
    for named in ([], claims):
        nothing = _credit(named, rows if named else [], (), [])
        noted = _credit(named, rows if named else [], (), _items(()))
        tried = _credit(named, rows if named else [], (), _items((4,)))
        tried_again = _credit(named, rows if named else [], (), _items((4, 7, 9)))
        assert nothing < noted < tried
        assert tried_again == pytest.approx(tried)
        # What the situation sheet says noting one more and the first use would add is what the credit gains.
        sheet = root_credit.situation({"claims": named, "rows": rows if named else [], "truths": [], "situation": _items(())})
        assert sheet["noting_one_more_adds"] == pytest.approx(_credit(named, rows if named else [], (), _items((), ())) - noted)
        assert sheet["trying_one_adds"] == pytest.approx(tried - noted)
        assert root_credit.situation({"claims": named, "rows": [], "truths": [], "situation": _items((4,))})["trying_one_adds"] is None


def test_the_claims_and_the_situation_together_earn_more_than_the_sum_of_each_alone():
    claims, rows, items = [_claim()], [_single(0.7, "calculated"), _graded(scores_over_splits([0.64, 0.66, 0.65]), "observed", run=2)], _items((3,), ())
    for truths in ([], [_truth()]):
        claims_alone = _credit(claims, rows, truths, [])
        situation_alone = _credit(claims, [], truths, items)
        assert claims_alone > 0 and situation_alone > 0
        assert _credit(claims, rows, truths, items) > claims_alone + situation_alone


def test_the_credit_can_rise_before_any_claim_is_named_and_never_lowers_as_items_come():
    before = 0.0
    for count in range(1, 12):
        credit = _credit([], [], (), _items(*[(go,) if go % 2 else () for go in range(count)]))
        assert credit > before
        before = credit
    assert before < root_credit.most([])


def test_the_most_is_reached_only_with_every_part_full():
    claim = _claim()
    full_claims = _at(0.9, "observed", 1000) + _at(0.9, "calculated", 1000) + _at(0.9, "simulated", 1000)
    many_tried = _items(*[(go,) for go in range(1, 5000)])
    many_built = _built(*[(1.0, 1.0)] * 5000)
    most = root_credit.most([claim])
    full = _credit([claim], full_claims, [_truth()], many_tried, many_built)
    assert full == pytest.approx(most, rel=0.05) and full <= most
    # Any part alone leaves the credit well short of the most.
    assert _credit([claim], full_claims, [_truth()], [], []) < 0.8 * most
    assert _credit([claim], [], [_truth()], many_tried) < 0.2 * most
    assert _credit([claim], [], [_truth()], [], many_built) < 0.2 * most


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
    claim = _claim()
    start = [_single(0.6, "calculated")]
    splits = _graded(scores_over_splits([0.64, 0.66, 0.65, 0.65]), "calculated", run=2)
    count = {**_graded(count_out_of(65, 100), "calculated", run=2, of=_claim(without_work=0.0, target=1.0)), "value": splits["value"]}
    count["certainty"] = splits["certainty"]
    # Two pieces of different tests, of equal value and certainty, weigh the same.
    assert _held([claim], start + [count]) == pytest.approx(_held([claim], start + [splits]))
    # A range moved without the certainty moving changes nothing.
    moved = {**splits, "lower": 0.1, "upper": 0.9, "sheet": {**splits["sheet"], "lower": 0.1, "upper": 0.9}}
    assert _held([claim], start + [moved]) == pytest.approx(_held([claim], start + [splits]))
    assert _credit([claim], start + [moved], (), NOTED) == pytest.approx(_credit([claim], start + [splits], (), NOTED))


def test_a_test_added_with_its_own_interpretation_is_read_with_no_change_to_the_credit(monkeypatch):
    def coin_flips(heads, flips):
        return {"test": "coin_flips", "measured": {"heads": heads, "flips": flips}, "value": heads / flips, "lower": None, "upper": None}

    def certainty_of_coin_flips(sheet, scale):
        return {"certainty": 1.0 - 1.0 / (1.0 + sheet["measured"]["flips"]), "certainty_how": "more flips, more certain"}

    monkeypatch.setitem(statistical_tests.TESTS, "coin_flips", statistical_tests.Test(coin_flips, ("heads", "flips"), certainty_of_coin_flips))
    claim = _claim(without_work=0.0, target=1.0)
    few, many = (_graded(coin_flips(3 * flips // 4, flips), "calculated", of=claim) for flips in (4, 400))
    assert (few["certainty"], many["certainty"]) == (pytest.approx(0.8), pytest.approx(400 / 401))
    assert _held([claim], [few]) < _held([claim], [many])
    assert _sheet([many], claim=claim)["columns"]["calculated"]["latest"]["test"] == "coin_flips"


# -- a child's row: one number, or the sheet of the test that measured it ------------------------------------------


SCORES = [0.71, 0.74, 0.69, 0.72, 0.73]


def _scores_go():
    """A run of one go whose command printed five fold scores, each with words beside it."""

    output = "".join(f"fold {place} accuracy {score}\n" for place, score in enumerate(SCORES, start=1))
    return _goes(_command("python folds.py", output))


def _sheet_row(sheet, go=1):
    return {"claim": "accuracy", "sheet": sheet, "go": go}


def test_a_childs_library_sheet_whose_measurements_were_printed_is_taken_with_the_certainty_its_test_states():
    sheet = scores_over_splits(SCORES)
    read = root_read.read_from_child("built", _report(folds=_sheet_row(sheet)), _summary_after(), _scores_go())
    [row] = read["rows"]
    assert (row["value"], row["test"], row["sheet"]) == (sheet["value"], "scores_over_splits", sheet)
    assert row["certainty"] == root_credit.certainty_for(CLAIM, sheet)["certainty"] > statistical_tests.SETTINGS["single_measurement_certainty"]
    assert "graded_by" not in row and read["written"] == []
    # It weighs more than one of the same numbers given alone.
    alone = root_read.read_from_child("built", _report(folds=_piece(SCORES[0])), _summary_after(), _scores_go())
    assert _held([CLAIM], read["rows"]) > _held([CLAIM], alone["rows"])


@pytest.mark.parametrize(
    "sheet",
    [
        {**scores_over_splits(SCORES), "value": 0.9},
        {**scores_over_splits(SCORES), "lower": 0.70, "upper": 0.72},
        scores_over_splits([0.81, 0.84, 0.79]),
        {**scores_over_splits(SCORES), "measured": {"count": 5}},
    ],
    ids=["value_altered", "range_altered", "not_printed", "measurements_missing"],
)
def test_a_hand_altered_sheet_or_one_whose_measurements_no_command_printed_is_only_written_with_why(sheet):
    read = root_read.read_from_child("built", _report(folds=_sheet_row(sheet)), _summary_after(), _scores_go())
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
    numbers = {"claim": "accuracy", "test": "scores_over_splits", "scores": SCORES, "go": 1}
    read = root_read.read_from_child("built", _report(folds=numbers), _summary_after(), _scores_go())
    assert read["rows"] == [] and calls == [] and set(SCORES) <= {entry["value"] for entry in read["written"]}
    # With the sheet, the grader is called once, to compare, and the row holds the child's own sheet.
    sheet = grader.grader(SCORES)
    read = root_read.read_from_child("built", _report(folds=_sheet_row(sheet)), _summary_after(), _scores_go())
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


def _own_go():
    return _goes(_command("python agree.py", "agreed 71 of 74 pairs, score 0.71\n"))


def test_a_sheet_of_a_childs_own_grader_is_taken_when_its_measurements_were_printed_and_marked_as_graded_by_it():
    read = root_read.read_from_child("built", _report(agreement=_sheet_row(_own_sheet())), _summary_after(), _own_go())
    [row] = read["rows"]
    assert (row["test"], row["certainty"], row["value"]) == ("agreement_of_annotators", 0.8, 0.71)
    assert "built" in row["graded_by"]
    assert _sheet(read["rows"])["columns"]["calculated"]["latest"]["graded_by"] == row["graded_by"]


@pytest.mark.parametrize(
    "sheet",
    [_own_sheet(certainty=1.5), _own_sheet(measured={"agreed": 70, "pairs": 74}), {k: v for k, v in _own_sheet().items() if k != "certainty_how"}],
    ids=["certainty_past_1", "not_printed", "a_part_missing"],
)
def test_a_sheet_of_a_childs_own_grader_that_breaks_its_form_or_was_not_printed_is_only_written(sheet):
    read = root_read.read_from_child("built", _report(agreement=_sheet_row(sheet)), _summary_after(), _own_go())
    assert read["rows"] == [] and read["written"][0]["why"].endswith(report_reading.SHEET_AGAIN)


# -- forecast credit: a task score worked out ahead of the truth weighs how accurate it was, once a trial returns it --


def _forecast_case(forecast, returned, without_work, target, better, before=True):
    claim = {**_claim(better=better, without_work=without_work, target=target)}
    told = [_truth()]
    ahead = _graded(single_measurement(forecast), "calculated", of=claim, run=1)
    truth = {**_graded(single_measurement(returned), "observed", of=claim, run=2), "truth": "scorer"}
    rows = [ahead, truth] if before else [truth, ahead]
    return claim, rows, told


def test_a_forecast_a_later_truth_answers_weighs_its_accuracy_on_the_claims_scale():
    claim, rows, told = _forecast_case(0.372, 0.344, without_work=1.1, target=0.3, better="lower")
    sheet = _sheet(rows, told, claim)
    [compared] = sheet["forecasts"]
    assert compared["accuracy"] == pytest.approx(1 - 0.028 / 0.8)
    assert (compared["truth"], compared["returned"]) == ("scorer", 0.344) and compared["gap"] == pytest.approx(0.344 - 0.372)
    assert sheet["columns"]["calculated"]["held"] == pytest.approx(1 - 0.028 / 0.8)


def test_a_forecast_further_off_than_the_claims_whole_scale_weighs_nothing():
    claim, rows, told = _forecast_case(0.877, 0.278, without_work=0.0, target=0.52, better="higher")
    sheet = _sheet(rows, told, claim)
    assert sheet["forecasts"][0]["accuracy"] == 0.0 and sheet["columns"]["calculated"]["held"] == 0.0


def test_a_forecast_made_after_the_last_truth_weighs_its_certainty():
    claim, rows, told = _forecast_case(0.372, 0.344, without_work=1.1, target=0.3, better="lower", before=False)
    sheet = _sheet(rows, told, claim)
    assert sheet["forecasts"] == []
    assert sheet["columns"]["calculated"]["held"] == pytest.approx(rows[1]["certainty"])


def test_on_a_claim_no_truth_names_nothing_is_a_forecast():
    claim, rows, _ = _forecast_case(0.877, 0.278, without_work=0.0, target=0.52, better="higher")
    sheet = _sheet(rows, [], claim)
    assert sheet["forecasts"] == []
    assert sheet["columns"]["calculated"]["held"] == pytest.approx(sum(row["certainty"] for row in rows))


def test_the_credit_can_fall_at_the_go_a_truth_shows_a_confident_forecast_wrong():
    claim = _claim(without_work=0.0, target=0.52)
    confident = _graded(scores_over_splits([0.876, 0.877, 0.878]), "calculated", of=claim, run=1)
    returned = {**_graded(single_measurement(0.0), "observed", of=claim, run=2), "truth": "scorer"}
    assert confident["certainty"] > 0.9
    before = _credit([claim], [confident], [_truth()])
    after = _credit([claim], [confident, returned], [_truth()])
    assert after < before


# -- what the Episodes built are worth: a design's share and the best refine, one part of the credit -----------------


def _design_go(name, share, revise=None, most=511.0):
    found = {"episode": name, "scoring": {"credit": share * most, "most": most}}
    request = {"name": name, **({"revise": revise} if revise else {})}
    taken = {"found": found, "not_settled": {}, "needs": []}
    return {"choice": "design", "why": "built", "episode": name, "commissioned": [{"child": "design_child", "request": request, "taken": taken}]}


def _refine_go(name, earned):
    taken = {"found": {}, "not_settled": {}, "needs": [], "credit": earned}
    request = {"episode": name, "refine_for": {"kept": 1, "time_saved": 1}}
    return {"choice": "refine", "why": "tune", "episode": name, "refine_for": request["refine_for"], "commissioned": [{"child": "refine_child", "request": request, "taken": taken}]}


SUSSED = {"choice": "note", "why": "a tool", "noted": [{"name": "counter", "kind": "tool", "what": "counts", "how": "wc -l", "mark": "wc -l", "quoted_from_task": "x", "seen_in": None, "spends": None}]}


def _credits(outcomes):
    """The credit after each count of goes, from none to all, as the root's summary works it out."""

    summaries = [root_summary.internal_summary({"task": TASK}, outcomes[:count]) for count in range(len(outcomes) + 1)]
    return [summary["held"] for summary in summaries], summaries


@pytest.mark.parametrize("named", [False, True], ids=["no_claim_named", "one_claim_named"])
def test_a_design_go_raises_the_credit_by_what_the_sheet_says_and_a_refine_by_its_credit_and_the_same_again_adds_nothing(named):
    naming = [{"choice": "name_claims", "why": "named", "claims": [_claim()], "truths": []}] if named else []
    outcomes = [*naming, SUSSED, _design_go("count", 1.0), _refine_go("count", 0.9), _refine_go("count", 0.9), _refine_go("count", 0.5)]
    credits, summaries = _credits(outcomes)
    designed, refined = len(naming) + 2, len(naming) + 3
    # A design at full share adds what the sheet before it said a full design adds.
    assert credits[designed] - credits[designed - 1] == pytest.approx(summaries[designed - 1]["episodes_sheet"]["a_full_design_adds"])
    assert credits[designed] > credits[designed - 1] > 0
    # A refine with credit 0.9 adds, less than one that earned all it could would.
    assert 0 < credits[refined] - credits[refined - 1] < summaries[refined - 1]["episodes_sheet"]["a_full_refine_adds"]
    # The same refine again, or a weaker one, adds nothing: the best refine of an Episode is what counts.
    assert credits[refined + 1] == credits[refined] == credits[refined + 2]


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


def test_a_design_that_failed_or_was_never_graded_is_worth_nothing_and_its_share_is_its_credit_over_its_most():
    failed = {"choice": "design", "why": "b", "episode": "x", "commissioned": [{"child": "design_child", "request": {"name": "x"}, "failed": "broke"}]}
    ungraded = {**_design_go("y", 0.0), "commissioned": [{"child": "design_child", "request": {"name": "y"}, "taken": {"found": {"episode": "y"}, "not_settled": {}, "needs": []}}]}
    credits, _ = _credits([SUSSED, failed, ungraded])
    assert credits[1] == credits[2] == credits[3]
    assert root_credit.designed_share({"scoring": {"credit": 255.5, "most": 511.0}}) == pytest.approx(0.5)
