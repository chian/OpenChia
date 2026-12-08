"""Behaviour of the root Episode's yield estimator and stop rule.

The records here are made up, folded by the root's own ``internal_summary`` into
the record its stop rule reads, each entry with the seconds its go took as the
runner hands them. The stop reads, for each measure named, how far it is
established toward its target (the best task score's progress from without_work
toward the target times its weight: its certainty times the share of the
requirements its entry shows met), with the library's completion estimator on
that, one for each measure. The ways are read for steering only, each from its
own goes with the library's accumulation estimator.

The contracts: a measure established at its target is fulfilled and, with every
other measure fulfilled, the root is stopped, while one far from it and still
rising is not; a score that keeps improving is not stopped, and once it stops
improving the root is stopped after a stretch of goes that add nothing; one
measurement counts for less than the same value repeated over splits; a task
score not shown to meet the requirements named counts for the credit's setting's
share of each, and each requirement shown adds its share;
goes by hand that add nothing lower what work by hand is expected to add exactly
as they lower any way's, and change no other way's line; a way never tried, and
work by hand before its first go, is expected to add the starting share of what
is left to earn, which a go of that way that adds nothing lowers and one that
adds credit raises, no other way's moving; work by hand that keeps adding nothing is read as having stopped
paying exactly once what it is expected to add is under the setting's share of what the best other open way is,
while a way never tried stands at its starting value, a go that adds credit lifts that at once, and no way is read
so with no other way to choose or with no go of its own; a forecast that is not known is never a stop; a go on which
nothing could happen, its seconds whatever they are, changes nothing; a fall
reopens the distance left; the root is never stopped while a scarce use can
still be made and is stopped once its time is used up. Of two measures, one at
its target and one a fifth of the way and rising, the first is shown fulfilled
and the second lacking with what it lacks, the root is not stopped, and a way
whose goes moved only the first shows nothing added to the second. When the task
names a time, a lacking measure's sheet says how many more uses of the way that
last moved it fit in the time left, or that none does, that way then shown
closed; with no time named it says none of this.
"""

from __future__ import annotations

import json

import pytest

from gpal.episodic_workflow.episode_support.statistical_tests import TESTS, single_measurement
from gpal.episodic_workflow.root import credit as root_credit
from gpal.episodic_workflow.root import task_view as root_view
from gpal.episodic_workflow.root import yield_estimator as root_estimator
from gpal.episodic_workflow.root.credit import certainty_for
from gpal.episodic_workflow.root.messages.internal_summary import internal_summary

SETTINGS = root_estimator.SETTINGS
SECONDS = 60.0

ANSWER = {
    "name": "answer_right",
    "meaning": "whether the answer is right",
    "better": "higher",
    "without_work": 0.0,
    "target": 1.0,
    "change_that_matters": 1.0,
    "weight": 1.0,
    "quoted_from_task": "the answer",
}
LOSS = {
    "name": "loss",
    "meaning": "the loss on held-out cases",
    "better": "lower",
    "without_work": 1.099,
    "target": 0.30,
    "change_that_matters": 0.01,
    "weight": 1.0,
    "quoted_from_task": "the loss",
}
CONDITION = {"name": "adults_only", "quoted_from_task": "adults"}
CARRY = {"choice": "carry_out", "command": "python3 work.py", "exit_code": 0, "output": "done\n"}
RUN = {"choice": "run", "runs": [], "commissioned": []}
DESIGN = {"choice": "design", "episode": "fit_model", "commissioned": []}
NOTHING = {"nothing_done": True, "rejected": {"gave": "?", "why": "at choice: unknown"}}
SHOWN = {"shown_by": {"go": 2, "text": "it shows"}}
NOT_LOOKED = {"word": "not_looked"}


def _named(*measures, subject=(), conditions=(), limits=(), truths=()):
    return {
        "choice": "name_measures",
        "measures": list(measures),
        "subject": list(subject),
        "conditions": list(conditions),
        "limits": list(limits),
        "truths": list(truths),
    }


def _sheet(measure, values):
    """The sheet of the library test a value, or a list of values over splits, is entered through."""

    return TESTS["scores_over_splits"].grader(values) if isinstance(values, list) else single_measurement(values)


def _enter(measure, values, go, meets=None, way="calculated"):
    """An enter go of one row through the library's own test, with what its entry shows of the requirements."""

    sheet = _sheet(measure, values)
    row = {
        "measure": measure["name"],
        "value": sheet["value"],
        "test": sheet["test"],
        "sheet": sheet,
        **certainty_for(measure, sheet),
        "way": way,
        "truth": None,
        "episode": "root",
        "run": go,
        "go": go,
        "command": 1,
        **({"meets": meets} if meets else {}),
    }
    return {"choice": "enter", "from_go": go, "way": way, "rows": [row], "written": []}


def _record(outcomes, seconds=SECONDS):
    """The record the stop rule reads: each go's credit and how far each measure is established, with the seconds it
    took (``seconds`` for every go, or one number a go)."""

    timed = []
    for number, outcome in enumerate(outcomes, start=1):
        timed.append({**outcome, "at": SECONDS * (number - 1)})
    record = internal_summary({"task": "made up"}, timed)["record"]
    each = seconds if isinstance(seconds, list) else [seconds] * len(record)
    return [{**entry, "seconds": took} for entry, took in zip(record, each)]


def _fit(outcomes, seconds=SECONDS):
    return root_estimator.fit(_record(outcomes, seconds), dict(SETTINGS))


def _stops(outcomes, seconds=SECONDS):
    fitted = _fit(outcomes, seconds)
    return fitted["fitted"] and root_estimator.should_stop(fitted, dict(SETTINGS))


def _flat_goes_to_stop(outcomes, most=60):
    """How many goes that add nothing, after ``outcomes``, the root is stopped after; found by halving, the stop being
    held once it comes."""

    low, high = 0, most
    assert _stops(outcomes + [CARRY] * high)
    while high - low > 1:
        middle = (low + high) // 2
        low, high = (low, middle) if _stops(outcomes + [CARRY] * middle) else (middle, high)
    return high


# -- how far a measure is established ----------------------------------------------------------------------------


def test_requirements_not_shown_met_count_for_the_settings_share_and_each_one_shown_adds_its_share():
    named = _named(ANSWER, subject=["the survey"], conditions=[CONDITION])

    def established(meets):
        return _fit([named, CARRY, _enter(ANSWER, 0.545, 2, meets)])["measures"]["answer_right"]["established"]

    nothing, one, both = (
        established({"subject": NOT_LOOKED, "adults_only": NOT_LOOKED}),
        established({"subject": SHOWN, "adults_only": NOT_LOOKED}),
        established({"subject": SHOWN, "adults_only": SHOWN}),
    )
    # A value of 0.545 of the way, at the certainty one measurement states, by the share of the requirements shown,
    # each not shown counting the credit's setting: an entry with nothing shown is already a gain.
    share = root_credit.SETTINGS["nothing_shown_counts"]
    certainty = certainty_for(ANSWER, single_measurement(0.545))["certainty"]
    assert _fit([named, CARRY])["measures"]["answer_right"]["established"] == 0.0 < nothing
    assert both == pytest.approx(0.545 * certainty)
    assert nothing == pytest.approx(share * both) and one == pytest.approx((0.5 + 0.5 * share) * both)


def test_one_measurement_counts_for_less_than_the_same_value_repeated_over_splits():
    once = _fit([_named(LOSS), CARRY, _enter(LOSS, 0.42, 2)])["measures"]["loss"]["established"]
    repeated = _fit([_named(LOSS), CARRY, _enter(LOSS, [0.41, 0.43, 0.42, 0.40, 0.44], 2)])["measures"]["loss"]["established"]
    progress = (1.099 - 0.42) / (1.099 - 0.30)
    assert once == pytest.approx(progress * certainty_for(LOSS, single_measurement(0.42))["certainty"])
    assert once < repeated <= progress


# -- the stop: one completion estimator for each measure -------------------------------------------------------------


def test_a_measure_at_its_target_is_fulfilled_and_the_root_stopped_and_one_far_from_it_and_rising_is_not():
    at_target = _fit([_named(ANSWER), CARRY, _enter(ANSWER, [1.0, 1.0, 1.0, 1.0, 1.0], 2)])
    line = at_target["measures"]["answer_right"]
    assert line["established"] == 1.0 and line["left_to_target"] == 0.0 and line["upper"] == 0.0
    assert line["fulfilled"] == root_estimator.AT_TARGET and root_estimator.should_stop(at_target, dict(SETTINGS))
    rising = [_named(LOSS)]
    for value in (0.95, 0.9, 0.85, 0.8):
        rising += [CARRY, _enter(LOSS, value, len(rising) + 1)]
    far = _fit(rising)["measures"]["loss"]
    assert far["established"] < 0.2 and not far["stop"] and not _stops(rising)


def test_a_score_that_keeps_improving_is_not_stopped_and_once_it_stops_the_root_is_stopped_after_a_stretch():
    improving = [_named(LOSS)]
    for value in (1.0, 0.9, 0.8, 0.7, 0.6, 0.5):
        improving += [CARRY, _enter(LOSS, [value - 0.01, value, value + 0.01, value, value], len(improving) + 1)]
        assert not _stops(improving)
    flat = _flat_goes_to_stop(improving)
    # Stopped after a stretch of goes that add nothing, longer than the gaps between gains while it improved.
    assert flat > 2
    assert not _stops(improving + [CARRY] * (flat - 1)) and _stops(improving + [CARRY] * flat)
    assert _fit(improving + [CARRY] * flat)["measures"]["loss"]["fulfilled"] == root_estimator.STOPPED_MOVING


def test_a_forecast_that_is_not_known_is_never_a_stop():
    outcomes = [_named(LOSS), CARRY, _enter(LOSS, 0.6, 2), *[CARRY] * 40]
    untimed = root_estimator.fit(internal_summary({"task": "made up"}, outcomes)["record"], dict(SETTINGS))
    line = untimed["measures"]["loss"]
    assert not line["known"] and line["why_not_known"] and not line["stop"]
    assert not root_estimator.should_stop(untimed, dict(SETTINGS))
    assert _stops(outcomes)


@pytest.mark.parametrize("position", [1, 2, 3, 5])
def test_a_go_on_which_nothing_could_happen_changes_nothing_however_long_it_took(position):
    base = [_named(LOSS), CARRY, _enter(LOSS, 0.6, 2), CARRY, RUN, CARRY]
    with_nothing = base[:position] + [NOTHING, NOTHING] + base[position:]
    seconds = [SECONDS] * position + [5000.0, 7.0] + [SECONDS] * (len(base) - position)
    without, with_it = _fit(base), _fit(with_nothing, seconds)
    assert with_it["measures"] == without["measures"]

    # Its time passes, as the clock says; what each way and work by hand earned and is expected to add does not move.
    def earned(fitted):
        lines = {**fitted["ways"], root_estimator.BY_HAND: fitted[root_estimator.BY_HAND]}
        return {way: (line["uses"], line["credit_added"], line["expected_gain"]) for way, line in lines.items()}

    assert earned(with_it) == earned(without)


def test_a_fall_in_established_reopens_the_distance_left():
    record = _record([_named(LOSS), CARRY, _enter(LOSS, [0.4, 0.41, 0.39, 0.4, 0.4], 2), CARRY, CARRY])
    fallen = [dict(entry, outcome=dict(entry["outcome"])) for entry in record]
    # The made-up record says the measure fell back at the last go.
    fallen[-1]["outcome"][root_estimator.ESTABLISHED] = {"loss": 0.2}
    before, after = (root_estimator.fit(each, dict(SETTINGS))["measures"]["loss"] for each in (record, fallen))
    assert after["established"] == 0.2 and after["left_to_target"] > before["left_to_target"]


def test_the_root_is_never_stopped_while_a_scarce_use_can_be_made_and_is_stopped_once_its_time_is_used_up():
    uses = {"name": "submissions", "what": "submissions", "unit": "uses", "amount": 3, "quoted_from_task": "3"}
    scorer = {"name": "scorer", "what": "the loss", "measure": "loss", "limit": "submissions", "quoted_from_task": "scored"}
    idle = [_named(LOSS, limits=[uses], truths=[scorer]), *[CARRY] * 40]
    assert not any(_stops(idle[:count]) for count in (5, 20, 41))
    time = {"name": "time", "what": "the time", "unit": "seconds", "amount": SECONDS * 4, "quoted_from_task": "4 minutes"}
    timed = [_named(LOSS, limits=[uses, time], truths=[scorer]), *[CARRY] * 6]
    stops = [_stops(timed[:count]) for count in range(1, len(timed) + 1)]
    # The fifth go begins when the four minutes have passed.
    assert stops == [False] * 4 + [True] * 3


# -- the ways, for steering ---------------------------------------------------------------------------------------


def test_goes_by_hand_that_add_nothing_lower_work_by_hand_as_any_way_and_change_no_other_line():
    base = [_named(LOSS), CARRY, _enter(LOSS, 0.6, 2), RUN]
    hand = [_fit(base + [CARRY] * count) for count in (1, 5, 20)]
    expected = [fitted[root_estimator.BY_HAND]["expected_gain"] for fitted in hand]
    assert expected[0] > expected[1] > expected[2] > 0
    # No other way's line moves.
    assert all(fitted["ways"] == hand[0]["ways"] for fitted in hand[1:])
    # Runs that add nothing lower the child line by the same rule: the same gains, with the same left to earn before
    # each, give work by hand and the child the same expectation; and before either has a go, the same starting value.
    for count in (0, 1, 5, 20):
        by_hand = _fit([_named(LOSS), *[CARRY] * count])[root_estimator.BY_HAND]
        by_run = _fit([_named(LOSS), *[RUN] * count])["ways"]["child"]
        assert by_hand["uses"] == by_run["uses"] == count
        assert by_hand["expected_gain"] == pytest.approx(by_run["expected_gain"])
        if not count:
            assert by_hand["expected_gain"] == pytest.approx(SETTINGS["first_share"] * _fit([_named(LOSS)])["left_to_earn"])


def _share(fitted, way):
    """What one more go of ``way`` is expected to add, as a share of what is left to earn."""

    return fitted["ways"][way]["expected_gain"] / fitted["left_to_earn"]


def test_every_way_never_tried_is_expected_to_add_the_starting_share_of_what_is_left_and_its_own_goes_move_it():
    base = [_named(LOSS), CARRY, RUN]
    fitted = _fit(base)
    never = ("calculated", "simulated", "design", "refine", "situation")
    for way in never:
        assert fitted["ways"][way]["uses"] == 0 and _share(fitted, way) == pytest.approx(SETTINGS["first_share"]), way
    # A go of a way that adds nothing lowers that way's expectation below the starting value, and no other way's.
    flat = _fit(base + [DESIGN])
    assert flat["ways"]["design"]["credit_added"] == 0 and _share(flat, "design") < SETTINGS["first_share"]
    assert all(flat["ways"][way]["expected_gain"] == fitted["ways"][way]["expected_gain"] for way in never if way != "design")
    # A go that adds credit moves it the other way: above what a go that adds nothing leaves, and the more the more it
    # adds (above the starting value itself once a go adds more than the starting value expected of it). Again for
    # that way alone: every other way is expected to add the same share of what is left to earn as before.
    entered = [_fit(base + [CARRY, _enter(LOSS, value, 4)]) for value in (0.9, 0.6, [0.3] * 5)]
    added = [each["ways"]["calculated"]["credit_added"] for each in entered]
    assert 0 < added[0] < added[1] < added[2]
    shares = [_share(each, "calculated") for each in entered]
    assert _share(flat, "design") < shares[0] < shares[1] < shares[2]
    for each in entered:
        for way in never:
            if way != "calculated":
                assert _share(each, way) == pytest.approx(_share(fitted, way)), way
        assert _share(each, "child") == pytest.approx(_share(fitted, "child"))


def test_a_way_that_keeps_earning_nothing_loses_what_it_is_expected_to_add():
    base = [_named(LOSS), CARRY, _enter(LOSS, 0.6, 2)]
    designs = [_fit(base + [DESIGN] * count)["ways"]["design"] for count in (1, 3, 9)]
    assert all(line["added_credit"] == 0 for line in designs)
    assert designs[0]["expected_gain"] > designs[1]["expected_gain"] > designs[2]["expected_gain"] > 0


def _best_other(fitted, way):
    """What one more go of the best other open way, or work by hand, is expected to add."""

    lines = {**fitted["ways"], root_estimator.BY_HAND: fitted[root_estimator.BY_HAND]}
    return max(line["expected_gain"] for name, line in lines.items() if name != way and line["open"])


def _hand_goes_to_stopped_paying(settings=SETTINGS, most=60):
    """How many goes by hand that add nothing, after the measures are named, work by hand is first read as having
    stopped paying after."""

    return next(count for count in range(1, most) if root_estimator.fit(_record([_named(LOSS), *[CARRY] * count]), dict(settings))[root_estimator.BY_HAND]["stopped_paying"])


def test_work_by_hand_that_keeps_adding_nothing_is_read_as_stopped_paying_exactly_once_under_the_share_of_the_best_other_way():
    share = SETTINGS["stopped_paying_share"]
    readings = []
    for count in range(1, 41):
        fitted = _fit([_named(LOSS), *[CARRY] * count])
        hand = fitted[root_estimator.BY_HAND]
        assert hand["added_nothing_in_a_row"] == hand["uses"] == count
        assert hand["stopped_paying"] == (hand["expected_gain"] < share * _best_other(fitted, root_estimator.BY_HAND)), count
        readings.append(hand["stopped_paying"])
    first = readings.index(True) + 1
    # Read so once and from then on, while a way never tried still stands at its starting value.
    assert not any(readings[: first - 1]) and all(readings[first - 1 :])
    at_first = _fit([_named(LOSS), *[CARRY] * first])
    assert at_first["ways"]["design"]["uses"] == 0 and _share(at_first, "design") == pytest.approx(SETTINGS["first_share"])
    # The reading follows the setting: a larger share reads it so sooner.
    assert _hand_goes_to_stopped_paying({**SETTINGS, "stopped_paying_share": 2 * share}) < first == _hand_goes_to_stopped_paying()


def test_a_go_that_adds_credit_lifts_the_reading_at_once():
    stopped = [_named(LOSS), *[CARRY] * _hand_goes_to_stopped_paying()]
    assert _fit(stopped)[root_estimator.BY_HAND]["stopped_paying"]
    gained = _fit([*stopped, CARRY, _enter(LOSS, 0.6, len(stopped) + 1)])[root_estimator.BY_HAND]
    assert gained["added_nothing_in_a_row"] == 0 and not gained["stopped_paying"]


def test_a_way_is_never_read_as_stopped_paying_with_no_other_way_to_choose_or_with_no_go_of_its_own():
    record = _record([_named(LOSS), *[CARRY] * (_hand_goes_to_stopped_paying() + 5)])
    assert root_estimator.fit(record, dict(SETTINGS))[root_estimator.BY_HAND]["stopped_paying"]
    # Every way named as one that cannot be chosen yet: no other way is left to compare it with.
    alone = root_estimator.fit(record, dict(SETTINGS), cannot_yet=root_estimator.WAYS)
    assert not alone[root_estimator.BY_HAND]["stopped_paying"]
    fitted = root_estimator.fit(record, dict(SETTINGS))
    assert all(not line["stopped_paying"] for line in fitted["ways"].values() if not line["uses"])
    assert not _fit([_named(LOSS)])[root_estimator.BY_HAND]["stopped_paying"]


# -- what the root is shown of each measure --------------------------------------------------------------------------


def _sheets(outcomes, at=None, limits=()):
    summary = internal_summary({"task": "made up"}, outcomes)
    seconds = {number: SECONDS for number in range(1, len(outcomes) + 1)}
    at = SECONDS * len(outcomes) if at is None else at
    text = root_view.view(summary, _Children(), at, None, None, seconds).under(None)
    return json.loads(text.split("WHERE YOU STAND\n", 1)[1].split("\n\nTHE EPISODES YOU HAVE BUILT", 1)[0])


class _Children:
    folder = "built"

    def names(self):
        return []


def _two_measures():
    """One measure at its target from its first entry, and one a fifth of the way and rising."""

    outcomes = [_named(ANSWER, LOSS), CARRY, _enter(ANSWER, [1.0, 1.0, 1.0, 1.0, 1.0], 2)]
    for value in (0.99, 0.97, 0.95, 0.93):
        outcomes += [CARRY, _enter(LOSS, [value, value, value, value, value], len(outcomes) + 1)]
    return [{**outcome, "at": SECONDS * number} for number, outcome in enumerate(outcomes)]


def test_of_two_measures_one_at_its_target_is_fulfilled_the_other_lacking_and_a_way_that_moved_only_the_first_adds_nothing_to_the_second():
    outcomes = _two_measures()
    fitted = _fit(outcomes)
    assert fitted["measures"]["answer_right"]["fulfilled"] == root_estimator.AT_TARGET
    loss = fitted["measures"]["loss"]
    assert 0.1 < loss["established"] < 0.3 and not loss["stop"]
    assert not root_estimator.should_stop(fitted, dict(SETTINGS))
    shown = _sheets(outcomes)
    assert shown["sheets"]["answer_right"]["fulfilled"] == root_view.FULFILLED_SAID[root_estimator.AT_TARGET]
    lacking = shown["sheets"]["loss"]["lacking"]
    assert any(lack.startswith("a better score") for lack in lacking)
    assert "lacking" not in shown["sheets"]["answer_right"] and "fulfilled" not in shown["sheets"]["loss"]
    # A way whose goes moved only the first measure shows nothing added to the second.
    first_only = _fit(outcomes[:3])["ways"]["calculated"]["established_added"]
    assert first_only["answer_right"] == 1.0 and first_only["loss"] == 0.0


def test_a_lacking_measure_says_how_many_uses_of_the_way_that_last_moved_it_fit_in_the_time_left():
    time = {"name": "time", "what": "the time", "unit": "seconds", "amount": 3000.0, "quoted_from_task": "50 minutes"}
    outcomes = _two_measures()
    outcomes[0] = {**outcomes[0], "limits": [time]}
    # With time to spare: as many more uses of the calculated way as its own seconds a use fit in the time left.
    spare = _sheets(outcomes)
    left, took = spare["sheets"]["loss"]["time_left"], spare["ways"]["calculated"]["one_more"]["seconds_per_use"]
    assert left == 3000.0 - SECONDS * len(outcomes) and left > took
    assert spare["sheets"]["loss"]["uses_that_fit"].startswith(f"{int(left // took)} more uses of calculated")
    tight = _sheets(outcomes, at=3000.0 - 100.0)
    assert tight["sheets"]["loss"]["uses_that_fit"].startswith("no further use of calculated fits")
    assert "no further use fits" in tight["ways"]["calculated"]["closed"] and "one_more" not in tight["ways"]["calculated"]
    untimed = _sheets(_two_measures())
    assert "time_left" not in untimed["sheets"]["loss"] and "uses_that_fit" not in untimed["sheets"]["loss"]
