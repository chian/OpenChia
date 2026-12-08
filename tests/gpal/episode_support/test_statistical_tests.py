"""Each statistical test has its own grader, and each grader fills its own sheet in that test's own way."""

import math
import random
import statistics

import pytest

from gpal.episodic_workflow.episode_support.statistical_tests import (
    TESTS,
    average_of_repeats,
    count_out_of,
    one_more_run,
    scores_over_splits,
    single_measurement,
)

SCORES = [0.41, 0.38, 0.44, 0.40, 0.43]


def _size(sheet):
    return sheet["upper"] - sheet["lower"]


def _holds(sheet, truth):
    return sheet["lower"] <= truth <= sheet["upper"]


def _with_spread(count, spread, seed=0):
    """``count`` scores around 0.5 whose sample standard deviation is ``spread``."""
    rng = random.Random(seed)
    raw = [rng.gauss(0.0, 1.0) for _ in range(count)]
    centre, scale = statistics.fmean(raw), statistics.stdev(raw)
    return [0.5 + spread * (x - centre) / scale for x in raw]


def test_every_tests_sheet_holds_the_same_parts_so_a_scoring_sheet_can_read_any_of_them():
    sheets = [
        scores_over_splits(SCORES),
        scores_over_splits([0.4] * 5),
        scores_over_splits([0.4]),
        scores_over_splits([]),
        count_out_of(6, 20),
        count_out_of(6.0, 20.0),
        count_out_of(0, 0),
        single_measurement(0.4),
        average_of_repeats(SCORES),
        average_of_repeats([0.4]),
        one_more_run(SCORES),
        one_more_run([]),
    ]
    assert len({tuple(sheet) for sheet in sheets}) == 1
    assert {sheet["test"] for sheet in sheets} == set(TESTS)
    for sheet in sheets:
        # A sheet with nothing missing gives a value inside a range; one with something missing gives no range.
        if sheet["missing"]:
            assert sheet["lower"] is None and sheet["upper"] is None and sheet["level"] is None
        else:
            assert sheet["lower"] <= sheet["value"] <= sheet["upper"] and 0 < sheet["level"] < 1


@pytest.mark.parametrize("count", [2, 3, 5, 30])
@pytest.mark.parametrize("level", [0.9, 0.95])
def test_the_split_scores_range_holds_the_true_mean_in_about_the_levels_share_of_cases_for_few_and_many_scores(count, level):
    # With 3000 seeded cases the share's standard error is under 0.006; the normal quantile in place of Student's t
    # holds the mean in 0.65 to 0.88 of cases for two to five scores, far outside this tolerance.
    rng, truth, cases = random.Random(count * 1000 + int(level * 100)), 0.7, 3000
    held = sum(_holds(scores_over_splits([rng.gauss(truth, 0.1) for _ in range(count)], level), truth) for _ in range(cases))
    assert held / cases == pytest.approx(level, abs=0.02)


@pytest.mark.parametrize("level", [0.3, 0.9, 0.95, 0.999999])
def test_two_or_three_scores_widen_by_the_closed_form_t_quantile_of_one_and_two_degrees_of_freedom(level):
    # Student's t has a closed-form quantile for one and two degrees of freedom; the sheet's reach over its standard
    # error is that quantile.
    for scores, closed_form in (
        ([0.40, 0.43], math.tan(math.pi * level / 2)),
        ([0.40, 0.43, 0.38], level / math.sqrt((1 + level) * (1 - level) / 2)),
    ):
        sheet = scores_over_splits(scores, level)
        assert (sheet["upper"] - sheet["value"]) / sheet["measured"]["standard_error"] == pytest.approx(closed_form, rel=1e-9)


def test_for_the_same_spread_the_range_is_wider_at_a_higher_level_and_narrower_with_more_scores():
    by_level = [_size(scores_over_splits(_with_spread(5, 0.03), level)) for level in (0.5, 0.8, 0.9, 0.95, 0.99)]
    assert by_level == sorted(by_level) and len(set(by_level)) == len(by_level)
    by_count = [scores_over_splits(_with_spread(count, 0.03, seed=count)) for count in (2, 3, 5, 10, 30)]
    assert all(sheet["measured"]["spread"] == pytest.approx(0.03) for sheet in by_count)
    sizes = [_size(sheet) for sheet in by_count]
    assert sizes == sorted(sizes, reverse=True) and len(set(sizes)) == len(sizes)


def test_scores_over_splits_gives_their_mean_and_a_range_that_narrows_as_the_scores_agree():
    sheet = scores_over_splits(SCORES)
    assert sheet["value"] == pytest.approx(sum(SCORES) / len(SCORES))
    closer = scores_over_splits([0.412, 0.410, 0.414, 0.411, 0.413])
    assert _size(closer) < _size(sheet)


def test_identical_scores_give_a_range_of_no_size_with_nothing_missing_and_say_what_that_usually_means():
    same = scores_over_splits([0.4] * 5)
    assert same["lower"] == same["value"] == same["upper"] and same["missing"] == []
    assert set(same["assumptions"]) > set(scores_over_splits(SCORES)["assumptions"])


def test_one_score_gives_a_value_and_no_range_and_says_what_is_missing():
    sheet = scores_over_splits([0.41])
    assert sheet["value"] == 0.41 and sheet["missing"]
    assert sheet["lower"] is None and sheet["upper"] is None and sheet["level"] is None
    nothing = scores_over_splits([])
    assert nothing["value"] is None and nothing["missing"]


def test_count_out_of_gives_the_share_and_a_range_that_narrows_with_more_tries_and_stays_between_0_and_1():
    few, many = count_out_of(6, 20), count_out_of(60, 200)
    assert few["value"] == pytest.approx(0.3) and many["value"] == pytest.approx(0.3)
    assert _size(many) < _size(few)
    for tried in (1, 2, 7, 20, 200):
        for count in range(tried + 1):
            for level in (0.5, 0.95, 0.999):
                sheet = count_out_of(count, tried, level)
                assert 0.0 <= sheet["lower"] <= sheet["value"] <= sheet["upper"] <= 1.0
    assert count_out_of(0, 0)["value"] is None and count_out_of(0, 0)["missing"]


@pytest.mark.parametrize("level", [0.9, 0.95])
def test_the_wilson_range_holds_the_true_share_in_about_the_levels_share_of_simulated_cases(level):
    # The true share and the number tried vary from case to case, so that the range's known swing with any one share
    # and number averages out.
    rng, cases, held = random.Random(int(level * 100)), 4000, 0
    for _ in range(cases):
        truth, tried = rng.uniform(0.1, 0.9), rng.randint(20, 100)
        held += _holds(count_out_of(sum(rng.random() < truth for _ in range(tried)), tried, level), truth)
    assert held / cases == pytest.approx(level, abs=0.02)


def test_a_whole_number_given_as_a_float_is_taken_as_that_whole_number():
    assert count_out_of(6.0, 20.0) == count_out_of(6, 20)


def test_the_two_tests_measure_uncertainty_differently_from_the_same_numbers():
    # Six hits in twenty as a share, and the same twenty outcomes as scores of 0 and 1, are graded each in its own way.
    as_count = count_out_of(6, 20)
    as_scores = scores_over_splits([1.0] * 6 + [0.0] * 14)
    assert as_count["value"] == pytest.approx(as_scores["value"])
    assert as_count["measured_by"] != as_scores["measured_by"]
    assert (as_count["lower"], as_count["upper"]) != pytest.approx((as_scores["lower"], as_scores["upper"]))


@pytest.mark.parametrize(
    "call",
    [
        lambda: count_out_of(21, 20),
        lambda: count_out_of(21.0, 20.0),
        lambda: count_out_of(-1, 20),
        lambda: count_out_of(-1.0, 20),
        lambda: count_out_of(6.5, 20),
        lambda: count_out_of(6, 20.5),
        lambda: count_out_of(True, 20),
        lambda: count_out_of(math.inf, math.inf),
        lambda: scores_over_splits([math.nan]),
        lambda: single_measurement("0.4"),
        lambda: count_out_of(6, 20, level=1.5),
        lambda: scores_over_splits(SCORES, level=0.0),
    ],
)
def test_measurements_a_test_cannot_take_are_refused_in_words(call):
    with pytest.raises(ValueError):
        call()


def test_a_certainty_says_the_size_of_the_scale_whichever_way_the_measure_runs():
    # A measure where lower is better runs downward from its value without work to its target: the scale it hands a
    # test is negative, and the certainty and its words are those of the same scale running upward.
    for name, sheet in (("scores_over_splits", scores_over_splits(SCORES)), ("average_of_repeats", average_of_repeats(SCORES)),
                        ("one_more_run", one_more_run(SCORES)), ("count_out_of", count_out_of(6, 20))):
        down, up = TESTS[name].certainty(sheet, -0.4), TESTS[name].certainty(sheet, 0.4)
        assert down == up and "0.4" in down["certainty_how"] and "-0.4" not in down["certainty_how"]
