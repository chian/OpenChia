"""Behaviour of the root's forecast for each way of learning and of what a use of each costs.

The records here are made up: a task that allows some seconds and some
submissions to a scorer, which returns the accuracy a submission scores. The
contracts: each way is forecast only from its own attempts; a way with no uses
left, or with no time left, is not open and forecasts nothing, and nor is a
free way with less time left than one use of it takes, while the scarce way
stays open while it has uses and any time left; a scarce use costs more with more time left and fewer uses left, and
nothing when there is no time to spare, never more than what is left to earn divided by the uses left however
large the forecast and long the time, and with no time limit the best free way's expected gain divided by the uses
left; where nothing is scarce every cost is
0; a free use costs something only when it would take time the remaining
scarce uses need; the root is not stopped while a scarce way it has not tried
is open, and is stopped once its measure has stopped moving with no way left
that is expected to add something, or once its time is used up; a go on which nothing could
happen is still no observation; what a way is expected to add is the library's
accumulation estimator on that way's own goes, with what was left to earn before
each, the most the credit holds as its limit; a way never tried is expected to
add the starting share of what is left to earn, which a first go raises when it
adds more than that and lowers otherwise; and a way never tried holds nothing
open: a root whose only tried way has closed is stopped by its measures alone,
however many ways it has not tried, each still expecting its starting value.
"""

from __future__ import annotations

import random

import pytest

from gpal.episodic_workflow.root import credit as root_credit
from gpal.episodic_workflow.root import yield_estimator as root_estimator

SETTINGS = root_estimator.SETTINGS

MEASURE = {
    "name": "accuracy",
    "meaning": "the accuracy of the result on the held-out cases",
    "better": "higher",
    "without_work": 0.5,
    "target": 0.9,
    "change_that_matters": 0.01,
    "weight": 1.0,
    "quoted_from_task": "accuracy on the held-out cases",
}


def _named(submissions=None, seconds=None, asking_spends=True):
    """A name_measures outcome; submissions and seconds are the amounts of the limits, None for a limit not named."""

    limits, truths = [], [
        {
            "name": "scorer",
            "what": "the accuracy a submission scores",
            "measure": "accuracy",
            "limit": "submissions" if submissions is not None and asking_spends else None,
            "quoted_from_task": "the scorer returns the accuracy",
        }
    ]
    if submissions is not None:
        limits.append({"name": "submissions", "what": "submissions", "unit": "uses", "amount": submissions, "quoted_from_task": "3 submissions"})
    if seconds is not None:
        limits.append({"name": "time", "what": "the time allowed", "unit": "seconds", "amount": seconds, "quoted_from_task": "10 hours"})
    return {"choice": "name_measures", "measures": [MEASURE], "limits": limits, "truths": truths}


def _enter(way):
    return {"choice": "enter", "from_go": 1, "rows": [], "written": [], "way": way}


RUN = {"choice": "run", "runs": [], "commissioned": []}
LOOK = {"choice": "read_task", "found": []}
SUBMIT = {"choice": "carry_out", "command": "python submit.py", "exit_code": 0, "output": "0.7\n", "truth": "scorer"}
FAILED_SUBMIT = {**SUBMIT, "exit_code": 1}


def _record(goes):
    """A record of goes, each (outcome, gain, seconds it took); each outcome holds "at", the seconds before it began,
    and each entry the seconds its go took, as the runner hands them."""

    record, credit, at = [], 0.0, 0.0
    for number, (outcome, gain, took) in enumerate(goes, start=1):
        record.append({"go": number, "credit_before": credit, "credit_after": credit + gain, "outcome": {**outcome, "at": at}, "seconds": took})
        credit += gain
        at += took
    return record


def _fit(goes):
    return root_estimator.fit(_record(goes), dict(SETTINGS))


def _work(named):
    """Three calculated uses of 600 seconds and one submission of 1800 (1700 to submit, 100 to enter), 3610 seconds in all."""

    return [
        (named, 0.0, 10.0),
        (_enter("calculated"), 0.3, 600.0),
        (_enter("calculated"), 0.2, 600.0),
        (SUBMIT, 0.0, 1700.0),
        (_enter("observed"), 0.5, 100.0),
        (_enter("calculated"), 0.1, 600.0),
        (LOOK, 0.0, 10.0),
    ]


ELAPSED = 3610.0
SUBMISSION_SECONDS = 1800.0


def _ways(submissions=None, seconds=None, asking_spends=True):
    return _fit(_work(_named(submissions, seconds, asking_spends)))["ways"]


def test_the_work_record_has_the_times_it_was_built_with():
    ways = _ways(submissions=3, seconds=ELAPSED + 10000.0)
    assert ways["observed"]["seconds_per_use"] == SUBMISSION_SECONDS
    assert ways["observed"]["uses_left"] == 2
    assert _fit(_work(_named(3, ELAPSED + 10000.0)))["time_left"] == 10000.0


def test_each_way_is_forecast_only_from_its_own_attempts():
    alone = [(_named(), 0.0, 0.0), (_enter("calculated"), 0.3, 0.0), (_enter("calculated"), 0.1, 0.0), (LOOK, 0.0, 0.0), (_enter("calculated"), 0.05, 0.0)]
    others = [(_enter("simulated"), 0.0, 0.0), (RUN, 0.0, 0.0), (_enter("observed"), 0.0, 0.0)]
    for position in range(1, len(alone) + 1):
        mixed = alone[:position] + others + alone[position:]
        assert _fit(mixed)["ways"]["calculated"] == _fit(alone)["ways"]["calculated"]
    # Ways that earn differently are forecast differently.
    gaining = [(_named(), 0.0, 0.0), *[(_enter("calculated"), 0.2, 0.0), (_enter("simulated"), 0.0, 0.0)] * 3]
    ways = _fit(gaining)["ways"]
    assert ways["calculated"]["expected_gain"] > ways["simulated"]["expected_gain"]


def test_a_way_not_yet_tried_is_expected_to_add_its_starting_share_of_what_is_left_to_earn():
    fitted = _fit(_work(_named()))
    ways = fitted["ways"]
    start = SETTINGS["first_share"] * fitted["left_to_earn"]
    assert fitted["left_to_earn"] > 0
    for way in ("simulated", "child", "design", "situation"):
        assert ways[way]["uses"] == 0 and ways[way]["open"] and ways[way]["expected_gain"] == pytest.approx(start), way
    assert ways["calculated"]["expected_gain"] != pytest.approx(start)


def test_a_first_go_that_adds_more_than_the_starting_value_raises_its_way_above_it_and_one_that_adds_less_lowers_it():
    left = root_credit.most([MEASURE])
    start = SETTINGS["first_share"]

    def share_after(gain):
        fitted = _fit([(_named(), 0.0, 1.0), (_enter("simulated"), gain, 1.0)])
        return fitted["ways"]["simulated"]["expected_gain"] / fitted["left_to_earn"]

    shares = [share_after(fraction * start * left) for fraction in (0.0, 0.5, 1.5)]
    assert shares[0] < shares[1] < start < shares[2]


def test_a_way_with_no_uses_left_is_not_open_and_forecasts_nothing():
    spent = _ways(submissions=1)["observed"]
    assert spent["uses_left"] == 0
    assert not spent["open"] and spent["expected_gain"] is None and spent["closed_because"] == "no use of its limit is left"
    # A submission whose command failed spent nothing.
    goes = _work(_named(submissions=1))
    goes[3] = (FAILED_SUBMIT, 0.0, 1700.0)
    assert root_estimator.fit(_record(goes), dict(SETTINGS))["ways"]["observed"]["open"]


def test_a_free_way_with_less_time_left_than_one_use_takes_is_not_open_and_forecasts_nothing():
    one_use = _ways(submissions=5)["calculated"]["seconds_per_use"]
    short = _ways(submissions=5, seconds=ELAPSED + one_use - 1.0)
    assert not short["calculated"]["open"] and short["calculated"]["expected_gain"] is None
    assert "no further use fits" in short["calculated"]["closed_because"]
    enough = _ways(submissions=5, seconds=ELAPSED + one_use + 1.0)
    assert enough["calculated"]["open"] and enough["calculated"]["expected_gain"] is not None


@pytest.mark.parametrize("time_left", [1.0, SUBMISSION_SECONDS - 1.0, 3 * SUBMISSION_SECONDS])
def test_a_scarce_way_stays_open_while_it_has_uses_left_and_any_time_is_left_however_long_a_use_takes(time_left):
    last = _ways(submissions=5, seconds=ELAPSED + time_left)["observed"]
    assert last["open"] and last["expected_gain"] is not None
    # Less time is left than its uses left have taken, so there is none to spare and a use costs nothing.
    assert time_left < last["uses_left"] * last["seconds_per_use"] and last["cost"] == 0.0


def test_a_scarce_way_with_no_time_left_is_not_open():
    gone = _ways(submissions=5, seconds=ELAPSED)["observed"]
    assert not gone["open"] and gone["expected_gain"] is None


def test_a_scarce_use_costs_more_with_more_time_left():
    needed = 2 * SUBMISSION_SECONDS
    costs = [_ways(submissions=3, seconds=ELAPSED + needed + spare)["observed"]["cost"] for spare in (0.0, 100.0, 1000.0, 10000.0)]
    assert costs[0] == 0.0
    assert all(earlier < later for earlier, later in zip(costs, costs[1:]))


def test_a_scarce_use_costs_more_with_fewer_uses_left():
    seconds = ELAPSED + 20000.0
    costs = [_ways(submissions=amount, seconds=seconds)["observed"]["cost"] for amount in (6, 4, 3, 2)]
    assert all(earlier < later for earlier, later in zip(costs, costs[1:]))


def test_as_time_runs_out_the_last_use_is_free():
    last = _ways(submissions=2, seconds=ELAPSED + SUBMISSION_SECONDS)["observed"]
    assert last["uses_left"] == 1 and last["open"]
    assert last["cost"] == 0.0


def test_without_a_time_limit_a_scarce_use_costs_the_best_free_ways_expected_gain_over_the_uses_left():
    # Two free ways that take time and earn differently: the calculated way and runs of built Episodes.
    goes = [
        (_named(submissions=4), 0.0, 10.0),
        (_enter("calculated"), 0.3, 600.0),
        (RUN, 0.1, 900.0),
        (SUBMIT, 0.0, 1700.0),
        (_enter("observed"), 0.5, 100.0),
        (_enter("calculated"), 0.2, 600.0),
        (RUN, 0.4, 900.0),
        (LOOK, 0.0, 10.0),
    ]
    ways = _fit(goes)["ways"]
    # The free ways whose use has a known length: those tried. A way never tried has its starting expectation but no
    # seconds a use, and the time to spare is one use of the best free way.
    free = [way for way in ways.values() if way["open"] and not way["scarce"] and way["seconds_per_use"]]
    assert len(free) == 2 and free[0]["expected_gain"] != free[1]["expected_gain"]
    scarce = ways["observed"]
    assert scarce["cost"] == pytest.approx(max(way["expected_gain"] for way in free) / scarce["uses_left"])


def _bounded_case(gain, took, spare, submissions):
    """Calculated uses of ``took`` seconds that each earned about ``gain``, one submission made, ``spare`` seconds left."""

    goes = [
        (_named(), 0.0, 10.0),
        (_enter("calculated"), gain, took),
        (_enter("calculated"), 0.8 * gain, took),
        (SUBMIT, 0.0, 1700.0),
        (_enter("observed"), 0.5, 100.0),
        (_enter("calculated"), 0.6 * gain, took),
        (LOOK, 0.0, 10.0),
    ]
    elapsed = sum(seconds for _, _, seconds in goes[:-1])
    goes[0] = (_named(submissions=submissions, seconds=elapsed + spare), 0.0, 10.0)
    return _fit(goes)


@pytest.mark.parametrize("submissions", [2, 3, 6])
@pytest.mark.parametrize("spare", [1000.0, 7130.0, 1e6])
@pytest.mark.parametrize("took", [20.0, 600.0])
@pytest.mark.parametrize("gain", [0.05, 0.3, 0.6])
def test_a_scarce_use_never_costs_more_than_what_is_left_to_earn_over_the_uses_left(gain, took, spare, submissions):
    fitted = _bounded_case(gain, took, spare, submissions)
    scarce = fitted["ways"]["observed"]
    assert scarce["open"] and scarce["uses_left"] == submissions - 1
    assert 0.0 <= scarce["cost"] <= fitted["left_to_earn"] / scarce["uses_left"] + 1e-12


def test_a_large_forecast_over_a_long_time_is_not_stretched_in_a_straight_line_past_what_is_left():
    """The case a whole run found: a calculated way forecast high per 20 seconds, 7130 seconds left, 2 submissions left."""

    fitted = _bounded_case(0.6, 20.0, 7130.0, 3)
    scarce, calculated = fitted["ways"]["observed"], fitted["ways"]["calculated"]
    bound = fitted["left_to_earn"] / scarce["uses_left"]
    straight_line = calculated["expected_gain"] / calculated["seconds_per_use"] * scarce["cost_parts"]["time_to_spare"] / scarce["uses_left"]
    assert straight_line > bound
    assert scarce["cost"] <= bound + 1e-12


@pytest.mark.parametrize("seconds", [None, ELAPSED + 100.0, ELAPSED + 2000.0, ELAPSED + 50000.0])
@pytest.mark.parametrize("asked_freely", [True, False])
def test_where_nothing_is_scarce_every_cost_is_zero(seconds, asked_freely):
    # A scorer that can be asked freely, or no limit of uses named at all.
    ways = _ways(submissions=3 if asked_freely else None, seconds=seconds, asking_spends=False)
    assert not any(way["scarce"] for way in ways.values())
    assert all(way["cost"] == 0.0 for way in ways.values() if way["open"])


def test_a_free_use_costs_something_only_when_it_takes_time_the_scarce_uses_need():
    spare = _ways(submissions=3, seconds=ELAPSED + 2 * SUBMISSION_SECONDS + 1000.0)
    assert spare["calculated"]["cost"] == 0.0
    tight = _ways(submissions=3, seconds=ELAPSED + 2 * SUBMISSION_SECONDS - 1000.0)
    assert tight["observed"]["open"] and tight["observed"]["cost"] == 0.0
    assert tight["calculated"]["cost"] > 0.0
    # Once the scarce uses are spent, nothing is left for a free use to take time from.
    spent = _ways(submissions=1, seconds=ELAPSED + 1000.0)
    assert spent["calculated"]["cost"] == 0.0


def _stop_points(goes):
    """For each go from the first, whether the stop rule says stop after it."""

    points = []
    for end in range(1, len(goes) + 1):
        fitted = _fit(goes[:end])
        points.append(fitted["fitted"] and root_estimator.should_stop(fitted, dict(SETTINGS)))
    return points


def _idle(named):
    """Attempts that add nothing: calculated enters, then a run of runs of built Episodes long enough for the stop
    to come at any cost of continuing the settings are likely to hold."""

    return [(named, 0.0, 1.0), *[(_enter("calculated"), 0.0, 1.0)] * 8, *[(RUN, 0.0, 1.0)] * 72]


def test_the_root_is_never_stopped_while_a_scarce_use_that_can_be_made_is_left():
    assert not any(_stop_points(_idle(_named(submissions=3))))
    assert not any(_stop_points(_idle(_named(submissions=3, seconds=10000.0))))
    # A limit of uses that no truth spends is a scarce use too: a carried-out step can spend it.
    assert not any(_stop_points(_idle(_named(submissions=3, asking_spends=False))))


# A go of each way of working that adds nothing.
GO_OF = {
    root_estimator.BY_HAND: {"choice": "carry_out", "command": "ls", "exit_code": 0, "output": "a\n"},
    root_estimator.DESIGN: {"choice": "design", "episode": "fit_model", "commissioned": []},
    root_estimator.CHILD: RUN,
}


def _until_no_way_is_left(goes, a_go=1.0, most=600):
    """``goes`` carried on with goes that add nothing, each of the first way of working still left, until none is: a
    go by hand of ``a_go`` seconds, a go of any other way as long as thirty of them."""

    goes = list(goes)
    while left := _fit(goes)[root_estimator.WAYS_LEFT]:
        assert len(goes) < most, left
        goes.append((GO_OF[left[0]], 0.0, a_go if left[0] == root_estimator.BY_HAND else 30 * a_go))
    return goes


def test_the_root_is_stopped_once_its_measure_stops_moving_with_no_way_of_working_left_or_once_its_time_is_used_up():
    # Nothing scarce, and runs that add nothing for long: the measure has stopped moving, but no Episode was had built
    # by this root, so a way of working is left and it is not stopped.
    idle = _idle(_named())
    assert not any(_stop_points(idle))
    assert root_estimator.DESIGN in _fit(idle)[root_estimator.WAYS_LEFT]
    # Stopped once none is left: every measure then says stop.
    carried_on = _until_no_way_is_left(idle)
    stopped = _fit(carried_on)
    assert all(line["stop"] for line in stopped["measures"].values()) and root_estimator.should_stop(stopped, dict(SETTINGS))
    assert not root_estimator.should_stop(_fit(carried_on[:-1]), dict(SETTINGS))
    # Scarce uses left and the time used up: stopped at the go that used it up, the measure still lacking.
    timed = _idle(_named(submissions=3, seconds=20.0))
    points = _stop_points(timed)
    first = points.index(True)
    # The go that saw the time used up began when the time allowed had passed; the go before it, before then.
    assert sum(took for _, _, took in timed[:first]) >= 20.0 > sum(took for _, _, took in timed[: first - 1])
    assert not _fit(timed[: first + 1])["measures"]["accuracy"]["stop"]
    # Once every submission is spent it stops too, when no way of working is left.
    spent = _idle(_named(submissions=1))
    spent.insert(1, (SUBMIT, 0.0, 1.0))
    assert root_estimator.should_stop(_fit(_until_no_way_is_left(spent)), dict(SETTINGS))


def test_a_go_on_which_nothing_could_happen_is_an_observation_that_added_nothing():
    base = [(_named(submissions=3, seconds=None), 0.0, 0.0), (_enter("calculated"), 0.3, 0.0), (RUN, 0.1, 0.0), (_enter("simulated"), 0.0, 0.0), (LOOK, 0.0, 0.0)]
    looking = [({"nothing_done": True, "rejected": {"gave": "?", "why": "x"}}, 0.0, 0.0), ({"nothing_done": True, "too_long": "x", "view_chars": 10}, 0.0, 0.0)]
    without = _fit(base)
    for position in range(1, len(base) + 1):
        with_them = _fit(base[:position] + looking + base[position:])
        # Each is counted as a go that added nothing.
        assert with_them["observed_goes"] == without["observed_goes"] + len(looking)


# -- what a way is expected to add: the library's accumulation estimator on its own goes -----------------------------


def _accumulation_written_out(record, settings):
    """The calculated way's expectation written out from the accumulation formula: the first go is taken to earn
    first_share of what was left before it, which stands for first_share_goes goes, and the rate is that plus what the
    way's goes held at most, over what was left before its first go (as many times) and before each of its goes; times
    what is left now."""

    limit = root_credit.most([MEASURE])
    goes = [entry for entry in record if entry["outcome"].get("choice") == "enter"]
    lefts = [max(limit - entry["credit_before"], 0.0) for entry in goes]
    running, held = 0.0, 0.0
    for entry in goes:
        running += entry["credit_after"] - entry["credit_before"]
        held = max(held, running)
    stands_for = settings["first_share_goes"]
    rate = (stands_for * settings["first_share"] * lefts[0] + held) / (stands_for * lefts[0] + sum(lefts))
    return rate * max(limit - record[-1]["credit_after"], 0.0)


@pytest.mark.parametrize("seed", range(20))
def test_what_a_way_is_expected_to_add_is_the_accumulation_formula_over_its_own_goes(seed):
    rng = random.Random(seed)
    goes = [({"choice": "name_measures", "measures": [MEASURE]}, 0.0, 1.0)]
    for _ in range(rng.randrange(1, 12)):
        kind = rng.choice(("calculated", "look"))
        gain = rng.choice((0.0, 0.0, rng.uniform(-0.05, 0.3))) if kind == "calculated" else 0.0
        goes.append((_enter("calculated") if kind == "calculated" else LOOK, gain, 1.0))
    record = _record(goes)
    fitted = root_estimator.fit(record, dict(SETTINGS))
    way = fitted["ways"]["calculated"]
    if way["uses"] == 0:
        assert way["expected_gain"] == pytest.approx(dict(SETTINGS)["first_share"] * fitted["left_to_earn"])
    else:
        assert way["expected_gain"] == pytest.approx(_accumulation_written_out(record, dict(SETTINGS)))


def test_what_there_is_to_earn_is_the_most_the_credit_holds():
    measures = [MEASURE, {**MEASURE, "name": "speed", "weight": 2.5}]
    goes = [({"choice": "name_measures", "measures": measures}, 0.0, 0.0), *[(_enter("calculated"), 0.1, 0.0)] * 3]
    assert _fit(goes)["limit"] == pytest.approx(root_credit.most(measures))


# -- before any free way is timed -------------------------------------------------------------------------------
# On a real task the root used two of its three scarce uses in its first minutes: no free way had a forecast, and a
# scarce use was priced at 0, as if waiting could add nothing. Every way now has its starting expectation from the
# start, but what fits in the time to spare needs the seconds a use takes, known only once a use of it has ended.

LOOKING = {"choice": "carry_out", "command": "ls", "exit_code": 0, "output": "a\n"}


def _at_a_start(submissions, seconds, elapsed):
    """The fit of a root that has named its measures and only looked: nothing entered, every way at its starting
    expectation and none timed."""

    fitted = _fit([(_named(submissions=submissions, seconds=seconds), 0.0, elapsed), (LOOKING, 0.0, 1.0)])
    return fitted["ways"][root_estimator.OBSERVED], root_estimator.most([MEASURE])


def test_with_all_its_time_ahead_and_no_free_way_timed_yet_a_scarce_use_costs_the_most_it_ever_can():
    way, left = _at_a_start(submissions=3, seconds=36000.0, elapsed=0.0)
    assert way["cost"] == pytest.approx(left / 3)
    assert way["cost_parts"]["taken_at_its_most"] is True
    # Every free way is open with its starting expectation; none has a known time a use takes.
    free = [line for line in _fit([(_named(3, 36000.0), 0.0, 0.0), (LOOKING, 0.0, 1.0)])["ways"].values() if not line["scarce"]]
    assert free and all(line["open"] and line["expected_gain"] > 0 and line["seconds_per_use"] is None for line in free)


def test_with_no_free_way_timed_yet_a_scarce_use_still_costs_less_as_time_runs_out_and_nothing_at_the_end():
    costs = [_at_a_start(submissions=3, seconds=36000.0, elapsed=elapsed)[0]["cost"] for elapsed in (0.0, 9000.0, 18000.0, 35999.0)]
    assert costs == sorted(costs, reverse=True) and costs[0] > costs[1] > costs[2] > costs[3]
    assert costs[3] == pytest.approx(0.0, abs=1e-3)


def test_with_no_free_way_timed_yet_and_no_time_named_a_scarce_use_costs_what_is_left_over_the_uses_left():
    way, left = _at_a_start(submissions=4, seconds=None, elapsed=500.0)
    assert way["cost"] == pytest.approx(left / 4)


def test_once_a_free_way_is_timed_the_price_follows_it_and_is_no_longer_taken_at_its_most():
    way = _ways(submissions=3, seconds=36000.0)[root_estimator.OBSERVED]
    assert way["cost_parts"]["taken_at_its_most"] is False
    assert way["cost_parts"]["could_add_from"] is not None


# -- a way never tried holds nothing open ---------------------------------------------------------------------------
# On a real task the root made its three scarce uses and was ended at that moment, nine minutes into eight hours. The
# stop now reads the measures alone: how far each is established and whether it is still likely to move.


def _used_up(runs):
    """Three submissions made and entered, nothing else tried, most of the time left; then `runs` runs of built
    Episodes, each followed by a look of the root's own, that added nothing."""

    goes = [(_named(submissions=3, seconds=36000.0), 0.0, 5.0)]
    for _ in range(3):
        goes += [(SUBMIT, 0.0, 60.0), (_enter(root_estimator.OBSERVED), 0.3, 5.0)]
    goes += [(RUN, 0.0, 5.0), (LOOKING, 0.0, 5.0)] * runs
    return goes


def test_the_root_is_not_stopped_the_moment_its_only_tried_way_closes():
    fitted = _fit(_used_up(runs=0))
    assert not fitted["ways"][root_estimator.OBSERVED]["open"] and not fitted["scarce_left"]
    assert not root_estimator.should_stop(fitted, dict(SETTINGS))


def test_a_way_of_working_never_tried_holds_off_the_stop_short_of_the_target_and_a_way_of_entering_never_tried_does_not():
    # Runs and looks that add nothing, however many: a design was never tried, so the root is not stopped.
    assert not any(root_estimator.should_stop(_fit(_used_up(runs=runs)), dict(SETTINGS)) for runs in range(0, 48, 4))
    waiting = _fit(_used_up(runs=44))
    design = waiting["ways"][root_estimator.DESIGN]
    assert design["uses"] == 0 and root_estimator.DESIGN in waiting[root_estimator.WAYS_LEFT]
    assert design["expected_gain"] == pytest.approx(SETTINGS["first_share"] * waiting["left_to_earn"])
    # Once no way of working is left it is stopped, while the ways of entering a score never tried are still open and
    # expected to add their starting share of what is left: those record what work brought, and hold nothing off.
    fitted = _fit(_until_no_way_is_left(_used_up(runs=44), a_go=5.0))
    assert fitted["left_to_earn"] > 0 and not fitted[root_estimator.WAYS_LEFT]
    for way in (root_estimator.CALCULATED, root_estimator.SIMULATED):
        line = fitted["ways"][way]
        assert line["uses"] == 0 and line["open"], way
        assert line["expected_gain"] > 0 and line["expected_gain"] == pytest.approx(SETTINGS["first_share"] * fitted["left_to_earn"]), way
    assert all(line["stop"] for line in fitted["measures"].values()) and root_estimator.should_stop(fitted, dict(SETTINGS))
