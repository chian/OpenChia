"""Replaying a recorded run under other settings of an Episode's own stop rule.

The record used is shaped like one a real run left: an Episode whose rule expects, of the next go, everything gained
since the start (plus a little) divided by the goes made, and stops below a setting. It earned 6.57 in its first go
and then wobbled around 7; the rule would have gone on for many goes.
"""

import asyncio
import textwrap
import types

import pytest

from gpal.episodic_workflow.episode_support import settings_replay
from gpal.episodic_workflow.episode_support.settings_replay import (
    last_gain,
    measure,
    overlaid,
    replay,
    replay_settings,
    replayed,
    score,
)

ESTIMATOR = """
    FORMULA = "expected_next_gain = (gained since the start + hoped) / (goes + 1); stop below stop_below."
    SETTINGS = {"hoped": 1.5, "stop_below": 0.35}

    def fit(record, settings):
        gained = record[-1]["credit_after"] - record[0]["credit_before"]
        expected = (gained + settings["hoped"]) / (len(record) + 1)
        return {"fitted": True, "expected_next_gain": expected, "upper": expected}

    def should_stop(fit_result, settings):
        return fit_result["expected_next_gain"] < settings["stop_below"]
"""

PARTS = {
    "goal.py": 'GOAL = "A test Episode."\nRESULT = "What it found."\n',
    "task.py": 'async def go(summary, tools, children):\n    return {"value": len(summary["outcomes"])}\n',
    "credit.py": 'MEANING = "How many goes did something."\n\n\ndef credit(summary):\n    return float(len(summary["outcomes"]))\n',
    "yield_estimator.py": textwrap.dedent(ESTIMATOR).lstrip(),
    "messages/read_from_parent.py": 'ACCEPTS = {"number": "a number"}\nREQUIRED = ()\n\n\ndef read_from_parent(message):\n    return dict(message["given"])\n',
    "messages/internal_summary.py": 'def internal_summary(given, outcomes):\n    return {"given": given, "outcomes": outcomes}\n',
    "messages/final_to_parent.py": (
        'OFFERS = {"count": "how many goes did something"}\n\n\ndef final_to_parent(summary, asked):\n'
        '    return {"found": {piece: len(summary["outcomes"]) for piece in asked}, "not_settled": {}, "needs": []}\n'
    ),
    "episode.py": "TOOLS = {}\n",
}

CREDITS = [0.0, 6.57, 7.15, 6.55, 7.20, 6.65]


def goes(credits=CREDITS, seconds=None):
    made = [
        {"go": number, "credit_before": before, "credit_after": after, "outcome": {"did": number}}
        for number, (before, after) in enumerate(zip(credits, credits[1:]), start=1)
    ]
    for go, took in zip(made, seconds or []):
        go["seconds"] = took
    return made


@pytest.fixture
def estimator():
    module = types.ModuleType("estimator_under_test")
    exec(textwrap.dedent(ESTIMATOR), module.__dict__)
    return module


@pytest.fixture
def folder(tmp_path):
    at = tmp_path / "reviewer"
    for file, source in PARTS.items():
        target = at / file
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(source, encoding="utf-8")
    return at


def test_a_replay_under_the_rules_own_settings_gives_what_the_rule_itself_gives_at_every_go(estimator):
    walked = replay(estimator, goes(), estimator.SETTINGS)

    by_hand = [(credit - CREDITS[0] + 1.5) / (number + 1) for number, credit in enumerate(CREDITS[1:], start=1)]
    assert [fit["expected_next_gain"] for fit in walked["fits"]] == pytest.approx(by_hand)
    assert walked["stopped_at"] is None and walked["raised"] is None


def test_a_higher_stop_setting_ends_the_same_record_sooner_and_never_later(estimator):
    stops = [replay(estimator, goes(), {"hoped": 1.5, "stop_below": below})["stopped_at"] for below in (0.35, 1.5, 2.5, 5.0)]

    assert stops[0] is None and stops[-1] == 1
    reached = [stop if stop is not None else len(CREDITS) for stop in stops]
    assert reached == sorted(reached, reverse=True)


def test_the_last_gain_is_the_last_real_rise_and_a_wobble_of_the_credit_is_not_one():
    assert last_gain(goes()) == 2  # go 4 rose the held credit by 0.05 of 7.2: less than the floor
    assert last_gain(goes([0.0, 0.0, 0.0])) is None
    assert last_gain(goes([0.0, 1.0, 1.0, 3.0])) == 3


def test_a_stop_keeps_the_most_held_up_to_it_and_saves_the_time_after_it():
    untimed = measure(goes(), 3)
    timed = measure(goes(seconds=[10.0, 10.0, 10.0, 60.0, 60.0]), 3)
    to_the_end = measure(goes(), None)

    assert untimed["kept"] == pytest.approx(7.15 / 7.20) and untimed["time_saved"] == pytest.approx(2 / 5) and not untimed["timed"]
    assert timed["time_saved"] == pytest.approx(120 / 150) and timed["timed"]
    assert to_the_end["kept"] == 1.0 and to_the_end["time_saved"] == 0.0


def test_a_run_that_never_held_credit_has_nothing_to_keep_and_that_is_left_out_not_a_zero():
    nothing = measure(goes([0.0, 0.0, 0.0, 0.0]), 1)

    assert nothing["kept"] is None and nothing["time_saved"] == pytest.approx(2 / 3)
    assert score(nothing) == score({"kept": None, "time_saved": 2 / 3}) == pytest.approx(2 / 3)


def test_the_score_pays_for_the_middle_and_what_it_is_told_to_weigh():
    never_stops = score({"kept": 1.0, "time_saved": 0.0})
    stops_at_once = score({"kept": 0.0, "time_saved": 1.0})
    keeps_and_saves = score({"kept": 0.99, "time_saved": 0.6})

    assert never_stops == pytest.approx(stops_at_once) and keeps_and_saves > never_stops
    loses_some, saves_more = {"kept": 0.8, "time_saved": 0.9}, {"kept": 1.0, "time_saved": 0.6}
    assert score(loses_some, {"kept": 1.0, "time_saved": 3.0}) > score(saves_more, {"kept": 1.0, "time_saved": 3.0})
    assert score(loses_some, {"kept": 3.0, "time_saved": 1.0}) < score(saves_more, {"kept": 3.0, "time_saved": 1.0})


def test_the_weights_are_a_balance_so_only_how_they_stand_to_each_other_counts():
    keeps_all, saves_more = {"kept": 1.0, "time_saved": 0.6}, {"kept": 0.8, "time_saved": 0.9}

    for stop in (keeps_all, saves_more):
        assert score(stop, {"kept": 0.5, "time_saved": 0.5}) == pytest.approx(score(stop, {"kept": 1, "time_saved": 1}))
        assert score(stop, {"kept": 0.4, "time_saved": 0.6}) == pytest.approx(score(stop, {"kept": 2, "time_saved": 3}))
        assert score(stop, {"kept": 1.0}) == pytest.approx(score(stop))  # a measure not named weighs as an even one
    assert score(saves_more, {"kept": 0.4, "time_saved": 0.6}) - score(keeps_all, {"kept": 0.4, "time_saved": 0.6}) > (
        score(saves_more, {"kept": 0.5, "time_saved": 0.5}) - score(keeps_all, {"kept": 0.5, "time_saved": 0.5})
    )


def test_a_weight_for_something_that_is_no_measure_is_refused_in_words_and_so_are_weights_that_weigh_nothing(folder):
    for wrong in ({"cost": 5}, {"kept": -1}, {"kept": "much"}, {"kept": 0, "time_saved": 0}):
        with pytest.raises(ValueError):
            settings_replay.balance(wrong)
    refused = asyncio.run(replay_settings(str(folder), goes(), {"stop_below": 2.5}, {"kept": 1, "cost": 5}))

    assert "cost" in refused["refused"] and "kept" in refused["refused"] and "stopped_at" not in refused


def test_a_stop_before_the_last_gain_is_said_to_come_while_the_credit_is_still_coming(estimator):
    early = replayed(estimator, goes(), {"hoped": 1.5, "stop_below": 5.0})
    after = replayed(estimator, goes(), {"hoped": 1.5, "stop_below": 2.5})

    assert early["stopped_at"] == 1 and early["stops_while_gaining"]
    assert after["stopped_at"] == 3 and not after["stops_while_gaining"]
    assert after["score"] > replayed(estimator, goes(), estimator.SETTINGS)["score"]


def test_a_rule_that_raises_under_settings_it_was_not_written_for_is_said_and_scores_nothing(estimator):
    estimator.should_stop = lambda fit_result, settings: fit_result["expected_next_gain"] < settings["stop_below"] / settings["hoped"]

    broken = replayed(estimator, goes(), {"hoped": 0, "stop_below": 0.35})

    assert broken["raised"].startswith("at go 1: ZeroDivisionError") and broken["score"] is None and broken["stopped_at"] is None


def test_changes_go_over_the_settings_key_by_key_and_only_where_they_fit():
    own = {"hoped": 1.5, "stop_below": 0.35, "memory": {"recent": 0.5, "older": 0.25}}

    assert overlaid(own, {"stop_below": 2}) == {**own, "stop_below": 2}
    assert overlaid(own, {"memory": {"recent": 0.9}})["memory"] == {"recent": 0.9, "older": 0.25}
    assert own["stop_below"] == 0.35  # the settings given are not changed
    for wrong in ({"stop_under": 1.0}, {"stop_below": "high"}, {"stop_below": True}, {"memory": 0.5}, {"memory": {"newest": 1.0}}):
        with pytest.raises(ValueError):
            overlaid(own, wrong)


def test_the_bound_step_replays_a_folders_own_rule_and_refuses_changes_that_do_not_fit(folder):
    tuned = asyncio.run(replay_settings(str(folder), goes(), {"stop_below": 2.5}, {"kept": 2.0}))
    as_written = asyncio.run(replay_settings(str(folder), goes(), {}))
    refused = asyncio.run(replay_settings(str(folder), goes(), {"stop_under": 2.5}))

    assert tuned["refused"] is None and tuned["settings"] == {"hoped": 1.5, "stop_below": 2.5} and tuned["stopped_at"] == 3
    assert not as_written["within_the_record"] and as_written["settings"] == {"hoped": 1.5, "stop_below": 0.35}
    assert as_written["stopped_at"] == as_written["ran_would_stop_at"] == tuned["ran_would_stop_at"]
    assert tuned["score"] > as_written["score"]
    assert "stop_under" in refused["refused"] and "stopped_at" not in refused


def test_a_record_that_was_cut_is_measured_against_where_its_own_settings_would_have_ended_it(estimator):
    cut = goes()  # five goes; the settings it ran under would have gone on well past them

    as_ran = replayed(estimator, cut, estimator.SETTINGS, ran=estimator.SETTINGS)
    tuned = replayed(estimator, cut, {"hoped": 1.5, "stop_below": 2.5}, ran=estimator.SETTINGS)
    looser = replayed(estimator, cut, {"hoped": 1.5, "stop_below": 0.2}, ran=estimator.SETTINGS)

    would_stop = as_ran["ran_would_stop_at"]
    assert would_stop > cut[-1]["go"] and as_ran["stopped_at"] == would_stop and not as_ran["within_the_record"]
    assert as_ran["time_saved"] == 0.0 and as_ran["kept"] == 1.0
    assert tuned["stopped_at"] == 3 and tuned["within_the_record"]
    assert tuned["time_saved"] == pytest.approx((would_stop - 3) / would_stop) and tuned["score"] > as_ran["score"]
    assert looser["time_saved"] == 0.0  # a rule that goes on longer than the one it ran under saves nothing
    assert [fit["go"] for fit in tuned["fits"]] == [1, 2, 3] and all(fit["go"] <= 5 for fit in as_ran["fits"])


def test_looking_ahead_adds_goes_that_gain_nothing_and_take_the_runs_mean_time():
    line = settings_replay.looked_ahead(goes(seconds=[10.0, 20.0, 30.0, 40.0, 50.0]))

    ahead = [go for go in line if go.get("ahead")]
    assert len(ahead) >= settings_replay.LOOK_AHEAD["goes_at_least"] and line[5]["go"] == 6
    assert all(go["credit_before"] == go["credit_after"] == CREDITS[-1] and go["seconds"] == 30.0 for go in ahead)
    assert settings_replay.held_credit(line)[-1] == max(CREDITS)


def test_a_replay_changes_neither_the_goes_nor_the_settings_it_is_given(estimator):
    given, settings = goes(), {"hoped": 1.5, "stop_below": 2.5}
    before = (repr(given), repr(settings))

    replayed(estimator, given, settings)
    replayed(estimator, given, settings, ran=dict(estimator.SETTINGS))

    assert (repr(given), repr(settings)) == before and settings_replay.STILL_GAINING > 0


def test_a_replay_of_a_rule_that_counts_a_go_by_its_real_time_stops_where_the_real_run_stopped():
    from gpal.episodic_workflow.episode_support.stop_rules import open_search

    rule = open_search(initial_expectation=1.0, score_resolution=0.2)
    # Credit comes at the first go; after four short goes, every go takes six times as long and adds nothing.
    credits = [0.0, 1.0, *[1.0] * 14]
    seconds = [10.0] * 4 + [60.0] * 11
    recorded = [
        {"go": number, "credit_before": before, "credit_after": after, "outcome": {}, "seconds": took}
        for number, (before, after, took) in enumerate(zip(credits, credits[1:], seconds), start=1)
    ]

    def stopped(entries):
        """Where the runner's walk stops: fit on the record so far, as the runner hands it, then should_stop."""
        for count in range(1, len(entries) + 1):
            fitted = rule.fit(entries[:count], dict(rule.SETTINGS))
            if fitted["fitted"] and rule.should_stop(fitted, dict(rule.SETTINGS)):
                return entries[count - 1]["go"]
        return None

    real = stopped(recorded)
    # The rule reads the seconds: read as goes of equal length, the same record stops elsewhere.
    assert real is not None and real != stopped([{**go, "seconds": None} for go in recorded])
    assert replay(rule, recorded, rule.SETTINGS)["stopped_at"] == real
