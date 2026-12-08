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
scarce uses need; the root is never stopped while a scarce use that can still
be made is left, and is stopped when no open way's hopeful end reaches the
smallest gain worth having; a go on which nothing could happen is still no
observation; and with no limits, no truths and only calculated attempts the
fit is the single fit the estimator made before it fitted each way apart, with
the most the credit holds as its limit, every go with a choice counted as
registered.
"""

from __future__ import annotations

import math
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
    return {"choice": "name_measures", "why": "the task says so", "measures": [MEASURE], "limits": limits, "truths": truths}


def _enter(way):
    return {"choice": "enter", "why": "it printed it", "from_go": 1, "rows": [], "written": [], "way": way}


RUN = {"choice": "run", "why": "settle which model", "runs": [], "commissioned": []}
END = {"choice": "end", "why": "nothing further", "nothing_done": True}
LOOK = {"choice": "read_task", "why": "what the statement says", "found": []}
SUBMIT = {"choice": "carry_out", "why": "submit", "command": "python submit.py", "exit_code": 0, "output": "0.7\n", "truth": "scorer"}
FAILED_SUBMIT = {**SUBMIT, "exit_code": 1}


def _record(goes):
    """A record of goes, each (outcome, gain, seconds it took); each outcome holds "at", the seconds before it began."""

    record, credit, at = [], 0.0, 0.0
    for number, (outcome, gain, took) in enumerate(goes, start=1):
        record.append({"go": number, "credit_before": credit, "credit_after": credit + gain, "outcome": {**outcome, "at": at}})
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
    alone = [(_named(), 0.0, 0.0), (_enter("calculated"), 0.3, 0.0), (_enter("calculated"), 0.1, 0.0), (END, 0.0, 0.0), (_enter("calculated"), 0.05, 0.0)]
    others = [(_enter("simulated"), 0.0, 0.0), (RUN, 0.0, 0.0), (_enter("observed"), 0.0, 0.0)]
    for position in range(1, len(alone) + 1):
        mixed = alone[:position] + others + alone[position:]
        assert _fit(mixed)["ways"]["calculated"] == _fit(alone)["ways"]["calculated"]
    # Ways that earn differently are forecast differently.
    gaining = [(_named(), 0.0, 0.0), *[(_enter("calculated"), 0.2, 0.0), (_enter("simulated"), 0.0, 0.0)] * 3]
    ways = _fit(gaining)["ways"]
    assert ways["calculated"]["expected_gain"] > ways["simulated"]["expected_gain"]


def test_a_way_not_yet_tried_forecasts_nothing():
    ways = _ways()
    assert ways["simulated"]["uses"] == 0 and ways["simulated"]["expected_gain"] is None
    assert ways["calculated"]["expected_gain"] is not None


def test_a_way_with_no_uses_left_is_not_open_and_forecasts_nothing():
    spent = _ways(submissions=1)["observed"]
    assert spent["uses_left"] == 0
    assert not spent["open"] and spent["expected_gain"] is None and spent["upper"] is None
    # A submission whose command failed spent nothing.
    goes = _work(_named(submissions=1))
    goes[3] = (FAILED_SUBMIT, 0.0, 1700.0)
    assert root_estimator.fit(_record(goes), dict(SETTINGS))["ways"]["observed"]["open"]


def test_a_free_way_with_less_time_left_than_one_use_takes_is_not_open_and_forecasts_nothing():
    one_use = _ways(submissions=5)["calculated"]["seconds_per_use"]
    short = _ways(submissions=5, seconds=ELAPSED + one_use - 1.0)
    assert not short["calculated"]["open"] and short["calculated"]["expected_gain"] is None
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
    free = [way for way in ways.values() if way["open"] and not way["scarce"] and way["expected_gain"] is not None]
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
    """Attempts that add nothing, then a long run of end goes."""

    return [(named, 0.0, 1.0), *[(_enter("calculated"), 0.0, 1.0)] * 10, *[(END, 0.0, 1.0)] * 40]


def test_the_root_is_never_stopped_while_a_scarce_use_that_can_be_made_is_left():
    assert not any(_stop_points(_idle(_named(submissions=3))))
    assert not any(_stop_points(_idle(_named(submissions=3, seconds=10000.0))))
    # A limit of uses that no truth spends is a scarce use too: a carried-out step can spend it.
    assert not any(_stop_points(_idle(_named(submissions=3, asking_spends=False))))


def test_the_root_is_stopped_when_no_open_way_can_add_a_gain_worth_having():
    # Nothing scarce; and scarce uses left with no time left to make them.
    for named in (_named(), _named(submissions=3, seconds=20.0)):
        points = _stop_points(_idle(named))
        assert any(points)
        stopped = _fit(_idle(named)[: points.index(True) + 1])
        worth = SETTINGS["stop_below_gains"] * min(stopped["smallest_gain"], SETTINGS["coarsest_gain"] * stopped["limit"])
        assert all(way["upper"] < worth for way in stopped["ways"].values() if way["open"] and way["upper"] is not None)
    # Once every submission is spent it stops too.
    spent = _idle(_named(submissions=1))
    spent.insert(1, (SUBMIT, 0.0, 1.0))
    assert any(_stop_points(spent))


def test_a_go_on_which_nothing_could_happen_is_still_no_observation():
    base = [(_named(submissions=3, seconds=None), 0.0, 0.0), (_enter("calculated"), 0.3, 0.0), (RUN, 0.1, 0.0), (_enter("simulated"), 0.0, 0.0), (END, 0.0, 0.0)]
    looking = [({"nothing_done": True, "rejected": {"gave": "?", "why": "x"}}, 0.0, 0.0), ({"nothing_done": True, "too_long": "x", "view_chars": 10}, 0.0, 0.0)]
    for position in range(1, len(base) + 1):
        assert _fit(base[:position] + looking + base[position:]) == _fit(base)


# -- the single fit the estimator made before it forecast each way, written out again to compare with --------------


def _single_fit(record, settings):
    """Every attempt pooled into one fit, as the estimator fitted before it forecast each way."""

    choice = [entry["outcome"].get("choice") for entry in record]
    observed = [entry for entry, made in zip(record, choice) if made in ("enter", "run", "end")]
    registered = sum(1 for made in choice if made is not None)
    if registered <= 2:
        return {"fitted": False}
    measures = next((entry["outcome"]["measures"] for entry, made in zip(record, choice) if made == "name_measures"), [])
    limit = root_credit.most(measures) if measures else 1.0
    working = [entry for entry in observed if entry["outcome"]["choice"] != "end"]
    count = len(working)
    weights = [settings["rate_memory"] ** (count - 1 - index) for index in range(count)]
    imagined = settings["imagined_goes"] * settings["rate_memory"] ** count
    gains = [entry["credit_after"] - entry["credit_before"] for entry in working]
    lefts = [max(limit - entry["credit_before"], 0.0) for entry in working]
    squares = imagined * limit * limit + math.fsum(w * left * left for w, left in zip(weights, lefts))
    share = (imagined * limit * settings["imagined_share"] * limit + math.fsum(w * left * gain for w, left, gain in zip(weights, lefts, gains))) / squares
    spread = imagined * (settings["imagined_share"] * limit - share * limit) ** 2 + math.fsum(
        w * (gain - share * left) ** 2 for w, left, gain in zip(weights, lefts, gains)
    )
    error = math.sqrt(spread / max(imagined + math.fsum(weights) - 1.0, 1e-9) / squares)
    total = len(observed)
    acting_weights = [settings["acting_memory"] ** (total - 1 - index) for index in range(total)]
    acting_imagined = settings["imagined_goes"] * settings["acting_memory"] ** total
    acting = (acting_imagined + math.fsum(w for w, entry in zip(acting_weights, observed) if entry["outcome"]["choice"] != "end")) / (
        acting_imagined + math.fsum(acting_weights)
    )
    left_now = max(limit - record[-1]["credit_after"], 0.0)
    smallest = min(c["weight"] * c["change_that_matters"] / abs(c["target"] - c["without_work"]) for c in measures) if measures else 1.0
    upper = acting * max(share + settings["error_widths"] * error, 0.0) * left_now
    return {
        "fitted": True,
        "expected_next_gain": acting * max(share, 0.0) * left_now,
        "upper": upper,
        "share_earned_per_working_go": share,
        "share_of_goes_working": acting,
        "left_to_earn": left_now,
        "limit": limit,
        "smallest_gain": smallest,
        "observed_goes": registered,
        "stop": upper < settings["stop_below_gains"] * min(smallest, settings["coarsest_gain"] * limit),
    }


@pytest.mark.parametrize("seed", range(40))
def test_with_no_limits_no_truths_and_only_calculated_attempts_the_fit_is_the_single_fit(seed):
    rng = random.Random(seed)
    named = {"choice": "name_measures", "why": "the task says so", "measures": [MEASURE]}
    goes = [(named, 0.0)]
    for _ in range(rng.randrange(1, 30)):
        kind = rng.choice(("calculated", "unnamed", "end", "look"))
        gain = rng.choice((0.0, 0.0, rng.uniform(0.0, 0.3))) if kind in ("calculated", "unnamed") else 0.0
        outcome = {"calculated": _enter("calculated"), "unnamed": {**_enter("calculated"), "way": None}, "end": END, "look": LOOK}[kind]
        goes.append((outcome, gain))
    record = _record([(outcome, gain, 0.0) for outcome, gain in goes])
    single = _single_fit(record, dict(SETTINGS))
    fitted = root_estimator.fit(record, dict(SETTINGS))
    assert fitted["fitted"] == single["fitted"]
    if single["fitted"]:
        assert {key: fitted[key] for key in single if key != "stop"} == {key: value for key, value in single.items() if key != "stop"}
        assert root_estimator.should_stop(fitted, dict(SETTINGS)) == single["stop"]


def test_what_there_is_to_earn_is_the_most_the_credit_holds():
    measures = [MEASURE, {**MEASURE, "name": "speed", "weight": 2.5}]
    goes = [({"choice": "name_measures", "why": "x", "measures": measures}, 0.0, 0.0), *[(_enter("calculated"), 0.1, 0.0)] * 3]
    assert _fit(goes)["limit"] == pytest.approx(root_credit.most(measures))


# -- before any free way has a forecast --------------------------------------------------------------------------
# On a real task the root used two of its three scarce uses in its first minutes: nothing was fitted yet, so no free
# way had a forecast, and a scarce use was priced at 0, as if waiting could add nothing.

LOOKING = {"choice": "carry_out", "why": "look at the data", "command": "ls", "exit_code": 0, "output": "a\n"}


def _at_a_start(submissions, seconds, elapsed):
    """The fit of a root that has named its measures and only looked: nothing entered, no way has a forecast."""

    fitted = _fit([(_named(submissions=submissions, seconds=seconds), 0.0, elapsed), (LOOKING, 0.0, 1.0)])
    return fitted["ways"][root_estimator.OBSERVED], root_estimator.most([MEASURE])


def test_with_all_its_time_ahead_and_no_forecast_yet_a_scarce_use_costs_the_most_it_ever_can():
    way, left = _at_a_start(submissions=3, seconds=36000.0, elapsed=0.0)
    assert way["cost"] == pytest.approx(left / 3)
    assert way["cost_parts"]["taken_at_its_most"] is True


def test_with_no_forecast_yet_a_scarce_use_still_costs_less_as_time_runs_out_and_nothing_at_the_end():
    costs = [_at_a_start(submissions=3, seconds=36000.0, elapsed=elapsed)[0]["cost"] for elapsed in (0.0, 9000.0, 18000.0, 35999.0)]
    assert costs == sorted(costs, reverse=True) and costs[0] > costs[1] > costs[2] > costs[3]
    assert costs[3] == pytest.approx(0.0, abs=1e-3)


def test_with_no_forecast_yet_and_no_time_named_a_scarce_use_costs_what_is_left_over_the_uses_left():
    way, left = _at_a_start(submissions=4, seconds=None, elapsed=500.0)
    assert way["cost"] == pytest.approx(left / 4)


def test_once_a_free_way_has_a_forecast_the_price_follows_it_and_is_no_longer_taken_at_its_most():
    way = _ways(submissions=3, seconds=36000.0)[root_estimator.OBSERVED]
    assert way["cost_parts"]["taken_at_its_most"] is False
    assert way["cost_parts"]["could_add_from"] is not None


# -- a way never tried is not taken to add nothing ------------------------------------------------------------------
# On a real task the root made its three scarce uses, entered what each returned, and was ended by its stop rule at
# that moment, nine minutes into eight hours, with nothing calculated, nothing built and its work not handed in: the
# only way it had tried was closed, and the ways it had not tried had no forecast, so "every open way with a
# forecast is below the smallest gain" held of no way at all.

def _used_up(ends):
    """Three submissions made and entered, nothing else tried, most of the time left; then `ends` goes that chose to end."""

    goes = [(_named(submissions=3, seconds=36000.0), 0.0, 5.0)]
    for _ in range(3):
        goes += [(SUBMIT, 0.0, 60.0), (_enter(root_estimator.OBSERVED), 0.3, 5.0)]
    goes += [(END, 0.0, 5.0)] * ends
    return goes


def test_the_root_is_not_stopped_the_moment_its_only_tried_way_closes_while_other_ways_are_untried():
    fitted = _fit(_used_up(ends=0))
    assert not fitted["ways"][root_estimator.OBSERVED]["open"] and not fitted["scarce_left"]
    assert all(not fitted["ways"][way]["uses"] for way in (root_estimator.CALCULATED, root_estimator.SIMULATED, root_estimator.CHILD))
    assert not root_estimator.should_stop(fitted, dict(SETTINGS))


def test_goes_that_choose_to_end_wear_down_what_an_untried_way_holds_until_the_root_is_stopped():
    stops = [root_estimator.should_stop(_fit(_used_up(ends=ends)), dict(SETTINGS)) for ends in range(0, 40)]
    assert not stops[0] and stops[-1]
    # Once stopped by ends it stays stopped as more follow: the hold only wears down.
    first = stops.index(True)
    assert all(stops[first:])


def test_attempts_not_by_hand_that_add_nothing_wear_an_untried_way_down_as_ends_do_and_attempts_that_add_something_do_not():
    base = _used_up(ends=0)
    held = _fit(base)["untried_upper"]
    after_gains = _fit(base + [(_enter(root_estimator.OBSERVED), 0.2, 5.0)] * 6)
    # A run is an attempt of the way "child"; an enter is work by hand too, and a go by hand that adds nothing says
    # nothing against a way never tried, so only attempts not by hand wear it down.
    after_nothing = _fit(base + [(RUN, 0.0, 5.0)] * 6)
    by_hand_nothing = _fit(base + [(_enter(root_estimator.OBSERVED), 0.0, 5.0)] * 6)
    after_ends = _fit(base + [(END, 0.0, 5.0)] * 6)
    # What is held is a share of what is left to earn, so compare it as that share.
    def share(fitted):
        return fitted["untried_upper"] / fitted["left_to_earn"]

    assert share(after_gains) == pytest.approx(held / _fit(base)["left_to_earn"])
    assert share(after_nothing) == pytest.approx(share(after_ends)) and share(after_nothing) < share(after_gains)
    assert share(by_hand_nothing) == pytest.approx(held / _fit(base)["left_to_earn"])


def test_what_an_untried_way_holds_is_what_a_root_with_no_attempt_at_all_is_read_by():
    looking = _fit([(_named(), 0.0, 5.0), (END, 0.0, 5.0), (END, 0.0, 5.0), (END, 0.0, 5.0)])
    assert looking["untried_upper"] == pytest.approx(looking["upper"])
