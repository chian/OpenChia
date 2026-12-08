"""The two tests for a result that comes out differently each time it is measured: what the procedure gives on
average, and what one further run of it is expected to give."""

from __future__ import annotations

import math
import random
import statistics

import pytest

from gpal.episodic_workflow.episode_support import statistical_tests as library
from gpal.episodic_workflow.episode_support.statistical_tests import (
    average_of_repeats,
    certainty_of_average_of_repeats,
    certainty_of_one_more_run,
    one_more_run,
)

# Student's t quantile at 0.975, from a printed table, by degrees of freedom: what a range at the level 0.95 uses.
T_TABLE = {1: 12.706204736, 2: 4.302652730, 4: 2.776445105, 9: 2.262157163, 29: 2.045229642}
RUNS = [0.21, 0.19, 0.22, 0.20, 0.23]


def _reach(sheet: dict) -> float:
    return (sheet["upper"] - sheet["lower"]) / 2.0


@pytest.mark.parametrize("count", [2, 3, 5, 10, 30])
def test_each_range_is_the_textbook_one_for_its_question(count):
    rng = random.Random(count)
    values = [rng.gauss(5.0, 1.5) for _ in range(count)]
    mean, spread, quantile = statistics.fmean(values), statistics.stdev(values), T_TABLE[count - 1]

    average, run = average_of_repeats(values), one_more_run(values)

    assert average["value"] == pytest.approx(mean) and run["value"] == pytest.approx(mean)
    # The average: the standard error of the mean. One further run: its own draw and the error of this mean, added.
    assert _reach(average) == pytest.approx(quantile * spread / math.sqrt(count), rel=1e-7)
    assert _reach(run) == pytest.approx(quantile * spread * math.sqrt(1.0 + 1.0 / count), rel=1e-7)
    for sheet in (average, run):
        assert (sheet["lower"] + sheet["upper"]) / 2.0 == pytest.approx(mean)


@pytest.mark.parametrize("count", [3, 8])
def test_each_range_holds_what_it_is_of_about_as_often_as_its_level_says(count):
    rng = random.Random(1000 + count)
    trials, true_average = 4000, 10.0
    held_average = held_run = 0
    for _ in range(trials):
        draws = [rng.gauss(true_average, 2.0) for _ in range(count)]
        average, run = average_of_repeats(draws), one_more_run(draws)
        held_average += average["lower"] <= true_average <= average["upper"]
        held_run += run["lower"] <= rng.gauss(true_average, 2.0) <= run["upper"]
    assert held_average / trials == pytest.approx(0.95, abs=0.015)
    assert held_run / trials == pytest.approx(0.95, abs=0.015)


def test_the_averages_range_closes_in_as_runs_are_added_and_one_runs_range_does_not():
    pattern = [9.0, 11.0, 10.5, 9.5]  # the same four results, seen again and again
    few, many = pattern, pattern * 100
    assert _reach(average_of_repeats(many)) < 0.1 * _reach(average_of_repeats(few))
    # A single run stays as uncertain as the runs differ: its range settles near 1.96 spreads, never at nothing.
    assert _reach(one_more_run(many)) > 1.9 * statistics.pstdev(pattern)
    for values in (few, many):
        assert _reach(one_more_run(values)) > _reach(average_of_repeats(values))


def test_a_higher_level_gives_a_wider_range():
    for grader in (average_of_repeats, one_more_run):
        reaches = [_reach(grader(RUNS, level)) for level in (0.5, 0.9, 0.95, 0.99)]
        assert reaches == sorted(reaches) and len(set(reaches)) == len(reaches)


def test_the_order_of_the_runs_does_not_matter():
    shuffled = list(reversed(RUNS))
    for grader in (average_of_repeats, one_more_run):
        first, second = grader(RUNS), grader(shuffled)
        assert (first["value"], first["lower"], first["upper"]) == pytest.approx((second["value"], second["lower"], second["upper"]))


def test_runs_that_differ_more_are_less_certain_and_a_single_run_is_never_surer_than_the_average():
    steady, noisy = [0.20, 0.21, 0.20, 0.21, 0.20], [0.10, 0.31, 0.15, 0.28, 0.21]
    scale, least = 0.5, library.SETTINGS["single_measurement_certainty"]
    for grader, certainty in ((average_of_repeats, certainty_of_average_of_repeats), (one_more_run, certainty_of_one_more_run)):
        sure, unsure = certainty(grader(steady), scale)["certainty"], certainty(grader(noisy), scale)["certainty"]
        assert least <= unsure < sure <= 1.0
    for values in (steady, noisy, RUNS):
        of_average = certainty_of_average_of_repeats(average_of_repeats(values), scale)["certainty"]
        of_one_run = certainty_of_one_more_run(one_more_run(values), scale)["certainty"]
        assert of_one_run <= of_average


def test_more_runs_of_the_same_spread_make_the_average_surer():
    pattern, scale = [9.0, 11.0, 10.5, 9.5], 4.0
    certainties = [certainty_of_average_of_repeats(average_of_repeats(pattern * times), scale)["certainty"] for times in (1, 2, 5, 20)]
    assert certainties == sorted(certainties) and certainties[-1] > certainties[0]


def test_each_certainty_says_which_range_it_was_reached_from():
    assert "average" in certainty_of_average_of_repeats(average_of_repeats(RUNS), 1.0)["certainty_how"]
    assert "one further run" in certainty_of_one_more_run(one_more_run(RUNS), 1.0)["certainty_how"]


def test_runs_that_are_all_the_same_give_a_range_of_no_size_and_the_sheet_says_what_that_usually_means():
    for grader in (average_of_repeats, one_more_run):
        sheet = grader([0.3, 0.3, 0.3])
        assert sheet["lower"] == sheet["upper"] == sheet["value"] == 0.3 and not sheet["missing"]
        assert any("same seed" in assumption for assumption in sheet["assumptions"])
        assert not any("same seed" in assumption for assumption in grader(RUNS)["assumptions"])


def test_one_run_gives_its_value_and_no_range_and_none_gives_nothing():
    least = library.SETTINGS["single_measurement_certainty"]
    for grader, certainty in ((average_of_repeats, certainty_of_average_of_repeats), (one_more_run, certainty_of_one_more_run)):
        one, none = grader([0.4]), grader([])
        assert one["value"] == 0.4 and one["lower"] is None and one["upper"] is None and one["level"] is None
        assert one["missing"] and "again" in one["missing"][0]
        assert none["value"] is None and none["missing"] == ["no value was given"]
        # With nothing to measure its uncertainty from, it is as certain as one measurement and no more.
        assert certainty(one, 1.0)["certainty"] == least


@pytest.mark.parametrize("bad", [[0.1, float("nan")], [0.1, float("inf")], [True, 0.2], ["0.2", 0.3], "abc"])
def test_what_is_not_a_list_of_finite_numbers_is_refused(bad):
    for grader in (average_of_repeats, one_more_run):
        with pytest.raises(ValueError):
            grader(bad)


def test_the_sheets_have_every_part_the_librarys_sheets_have_and_show_both_ranges():
    parts = set(library.scores_over_splits(RUNS))
    average, run = average_of_repeats(RUNS), one_more_run(RUNS)
    assert set(average) == parts and set(run) == parts
    assert (average["test"], run["test"]) == ("average_of_repeats", "one_more_run")
    for sheet in (average, run):
        assert sheet["measured"]["range_of_average"] == pytest.approx([average["lower"], average["upper"]])
        assert sheet["measured"]["range_of_one_run"] == pytest.approx([run["lower"], run["upper"]])


def test_the_average_is_worked_out_as_scores_over_splits_works_it_out_and_takes_other_things_for_granted():
    ours, theirs = average_of_repeats(RUNS), library.scores_over_splits(RUNS)
    assert (ours["value"], ours["lower"], ours["upper"]) == (theirs["value"], theirs["lower"], theirs["upper"])
    assert ours["assumptions"] != theirs["assumptions"]
    assert any("independent" in assumption for assumption in ours["assumptions"])
