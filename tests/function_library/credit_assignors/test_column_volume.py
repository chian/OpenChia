"""Behaviour of the library's column volume credit: a go earns the gain in the volume its columns' progress spans.

Each test relates two things the credit gives: two goes that differ in one way, the two volumes on the same
progress, or a go's credit and the volumes it is the difference of.
"""

from __future__ import annotations

import math

import pytest

from function_library.credit_assignors.column_volume import (
    balanced_volume,
    column_progress,
    dominated_volume,
    go_credit,
    marginal_volume,
)

TOTALS = {"code": 4, "settings": 4, "data": 4}


def test_a_result_already_accepted_earns_nothing_and_a_new_one_earns_more():
    before = {"code": ["a"], "settings": ["b"], "data": ["c"]}
    repeated = go_credit(before, {"code": ["a"]}, TOTALS)
    new = go_credit(before, {"code": ["d"]}, TOTALS)
    assert repeated["credit"] == 0.0
    assert new["credit"] > repeated["credit"]
    assert new["new_results"]["code"] == ["d"]


def test_a_go_credit_is_the_volume_after_less_the_volume_before():
    before = {"code": ["a", "b"], "settings": ["c"]}
    record = go_credit(before, {"data": ["d"], "settings": ["e"]}, TOTALS, volume=dominated_volume)
    after_volume = dominated_volume(list(record["progress_after"].values()))
    before_volume = dominated_volume(list(record["progress_before"].values()))
    assert record["credit"] == pytest.approx(after_volume - before_volume)


def test_the_plain_volume_pays_nothing_while_another_column_is_empty_and_the_balanced_one_does():
    before = {"code": ["a"]}
    plain = go_credit(before, {"settings": ["b"]}, TOTALS, volume=dominated_volume)
    balanced = go_credit(before, {"settings": ["b"]}, TOTALS, volume=balanced_volume)
    assert plain["credit"] == 0.0
    assert balanced["credit"] > 0.0


def test_the_balanced_volume_pays_more_for_a_result_in_a_lagging_column():
    before = {"code": ["a", "b", "c"], "settings": ["d"], "data": ["e"]}
    ahead = go_credit(before, {"code": ["f"]}, TOTALS)
    lagging = go_credit(before, {"settings": ["f"]}, TOTALS)
    assert lagging["credit"] > ahead["credit"]


def test_the_balanced_volume_runs_from_empty_to_complete_and_meets_the_plain_one_at_both_ends():
    for columns in (1, 3, 7):
        assert balanced_volume([0.0] * columns) == pytest.approx(dominated_volume([0.0] * columns))
        assert balanced_volume([1.0] * columns) == pytest.approx(dominated_volume([1.0] * columns))
        assert balanced_volume([0.0] * columns) == pytest.approx(0.0)
        assert balanced_volume([1.0] * columns) == pytest.approx(1.0)


def test_a_larger_relaxation_narrows_the_gap_between_lagging_and_leading_columns():
    before, lag, lead = [0.2, 0.8], [0.4, 0.8], [0.2, 1.0]
    small = marginal_volume(before, lag, lambda p: balanced_volume(p, 0.05)) / marginal_volume(
        before, lead, lambda p: balanced_volume(p, 0.05)
    )
    large = marginal_volume(before, lag, lambda p: balanced_volume(p, 5.0)) / marginal_volume(
        before, lead, lambda p: balanced_volume(p, 5.0)
    )
    assert small > large > 1.0


def test_progress_is_distinct_results_over_the_expected_total_and_never_passes_one():
    progress = column_progress({"code": ["a", "a", "b"], "settings": ["c", "d", "e", "f", "g"]}, TOTALS)
    assert progress["code"] == pytest.approx(2 / TOTALS["code"])
    assert progress["settings"] == 1.0
    assert progress["data"] == 0.0


def test_a_column_expected_to_hold_nothing_is_complete_from_the_start():
    totals = {"code": 4, "data": 0}
    assert column_progress({}, totals)["data"] == 1.0
    with_empty = go_credit({}, {"code": ["a"]}, totals, volume=dominated_volume)
    alone = go_credit({}, {"code": ["a"]}, {"code": 4}, volume=dominated_volume)
    assert with_empty["credit"] == pytest.approx(alone["credit"])


def test_a_go_is_read_on_the_totals_before_it_so_a_go_that_passes_a_total_is_still_paid():
    record = go_credit({"code": ["a"]}, {"code": ["b", "c"]}, {"code": 2}, volume=dominated_volume)
    assert record["progress_after"]["code"] == 1.0
    assert record["progress_before"]["code"] == pytest.approx(1 / 3)
    assert math.isclose(record["credit"], 2 / 3)


def test_a_result_accepted_in_two_columns_is_refused_rather_than_paid_twice():
    with pytest.raises(ValueError):
        go_credit({"code": ["a"]}, {"settings": ["a"]}, TOTALS)
    with pytest.raises(ValueError):
        column_progress({"code": ["a"], "data": ["a"]}, TOTALS)


def test_progress_that_falls_or_a_column_with_no_total_is_refused():
    with pytest.raises(ValueError):
        marginal_volume([0.5, 0.5], [0.4, 0.6])
    with pytest.raises(ValueError):
        go_credit({}, {"elsewhere": ["a"]}, TOTALS)
