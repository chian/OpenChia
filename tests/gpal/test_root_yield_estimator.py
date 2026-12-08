"""Behaviour of the root Episode's yield estimator and stop rule.

The records here are made up. The estimator reads credit, go by go. Every go of
the root is registered with the credit it added, but for a go on which nothing
could happen (its request refused before it reached the model, a choice that
could not be used, a view too long to send), which names no choice and is left
out of the fit, never a zero. The ways of learning are fitted from their own
attempts (an enter by its way, a run as "child", a design as "design", a refine
as "refine", sussing out and a first use as "situation") and the end goes; the root's work by its own hand (the commands it
carries out and the entering of their task scores) is fitted the same way over
its own goes. The contracts: a go on which nothing could happen, in any number
and any position, leaves the fit exactly as it is without it, and a record of
only such goes is never fitted; every other go is registered, and one that is
neither an attempt of a way nor work by hand leaves what each way and work by
hand are expected to add as it is; attempts that add nothing bring the stop,
after as many attempts whatever other goes lie between them; a gain on an
attempt raises what the next attempt of the same way of learning is expected to
earn. Work by hand that never pays falls far below what a way never tried still
holds, since a go by hand that added nothing says nothing against such a way,
and work by hand that keeps paying keeps its expectation up. How long credit
has not risen, in goes and seconds, is the record's. A go whose choice is end
stays an observed go that did no work: it lowers the share of goes that are
attempts, leaves the share earned per attempt alone, and a run of them brings
the stop. The smallest gain worth having is what one change that matters really
pays: in full on a claim a truth names, and, on a claim no truth names, less
the less it is known but never 0; the root is shown the same one its stop rule
reads, and a record with no task score is still stopped by idle goes. The
"design" line holds, before any design, the root's own estimate from the
"how_hard" of its naming, larger for a harder task, unchanged by goes by hand
that add nothing, which fall below it, while the "child" line holds nothing
before a run; a naming with no "how_hard" leaves the design line blank and
changes nothing else; and designs move it from the estimate toward what they
earned. The "refine" line holds nothing before any run, the starting value for
an unrefined Episode that has run (naming it), nothing after a refine, and, when
a later run spent a share of its time after its last gain, that share of what
it held for the run that spent all of it; of several Episodes it names the one
that stands to gain most; goes by hand leave it as it is and end goes wear it
down below the gain worth having. What
each way is expected to add, what a use costs, and the equality with the single
fit when only calculated attempts are made are in test_root_forecast.py.
"""

from __future__ import annotations

import pytest

from gpal.episodic_workflow.root import yield_estimator as root_estimator
from gpal.episodic_workflow.root.credit import most
from gpal.episodic_workflow.root.messages import internal_summary as root_summary

CLAIM = {
    "name": "accuracy",
    "meaning": "the accuracy of the result on the held-out cases",
    "better": "higher",
    "without_work": 0.5,
    "target": 0.9,
    "change_that_matters": 0.01,
    "weight": 1.0,
    "quoted_from_task": "accuracy on the held-out cases",
}
NAME_CLAIMS = {"choice": "name_claims", "why": "the task names accuracy", "claims": [CLAIM]}
ENTER = {"choice": "enter", "why": "the scorer printed it", "from_go": 2, "rows": [], "written": []}
RUN = {"choice": "run", "why": "settle which model", "runs": [], "commissioned": []}
END = {"choice": "end", "why": "nothing further", "nothing_done": True}
CARRY_OUT = {"choice": "carry_out", "why": "where things are", "command": "ls", "exit_code": 0, "output": "data\n"}

# Every kind of go on which nothing could happen, as the root's go() leaves its outcome: no choice was made.
NOTHING_HAPPENED = {
    "answer_not_usable": {"nothing_done": True, "rejected": {"gave": "I will look first", "why": "at choice: unknown"}},
    "answer_not_usable_cut_off": {"nothing_done": True, "rejected": {"gave": None, "why": "x"}, "cut_off": [{"command": "ls"}]},
    "refused_in_front": {"nothing_done": True, "refused": "what you were to be shown was refused", "left_out_goes": [1]},
    "too_long": {"nothing_done": True, "too_long": "refused as too long", "view_chars": 1000},
}
# Every kind of registered go that is neither an attempt of a way nor work by hand.
NEITHER = {
    "read_task": {"choice": "read_task", "why": "see what is judged", "found": []},
    "read_task_answer_not_usable": {"choice": "read_task", "why": "", "nothing_done": True, "rejected": {"gave": "?", "why": "x"}},
    "name_claims_again": {"choice": "name_claims", "why": "again", "claims": [CLAIM], "already_fixed": True},
    "look_inside": {"choice": "look_inside", "why": "what went wrong", "episode": "fit_model", "shown": []},
}
LOOKING = {**NEITHER, "carry_out": CARRY_OUT}


def _record(goes: list[tuple[dict, float]], seconds: float = 0.0) -> list[dict]:
    """A record of goes, each (outcome, gain), the credit carried from each go to the next; with ``seconds``, each go
    begins that many seconds after the one before."""

    record, credit = [], 0.0
    for number, (outcome, gain) in enumerate(goes, start=1):
        timed = {**outcome, "at": (number - 1) * seconds} if seconds else outcome
        record.append({"go": number, "credit_before": credit, "credit_after": credit + gain, "outcome": timed})
        credit += gain
    return record


def _fit(goes: list[tuple[dict, float]]) -> dict:
    return root_estimator.fit(_record(goes), dict(root_estimator.SETTINGS))


def _stops(goes: list[tuple[dict, float]]) -> bool:
    fitted = _fit(goes)
    return fitted["fitted"] and root_estimator.should_stop(fitted, dict(root_estimator.SETTINGS))


BASE = [(NAME_CLAIMS, 0.0), (ENTER, 0.3), (RUN, 0.0), (ENTER, 0.5), (END, 0.0), (RUN, 0.0), (ENTER, 0.0)]


@pytest.mark.parametrize("kind", sorted(NOTHING_HAPPENED))
@pytest.mark.parametrize("count", [1, 4])
@pytest.mark.parametrize("position", [0, 1, 2, 4, 5, len(BASE)])
def test_a_go_on_which_nothing_could_happen_leaves_the_fit_as_it_is_without_it(kind, count, position):
    without = _fit(BASE)
    with_nothing = _fit(BASE[:position] + [(NOTHING_HAPPENED[kind], 0.0)] * count + BASE[position:])
    assert with_nothing == without


@pytest.mark.parametrize("kind", sorted(NEITHER))
@pytest.mark.parametrize("count", [1, 4])
def test_every_other_go_is_registered_and_leaves_what_each_way_and_work_by_hand_are_expected_to_add(kind, count):
    without = _fit(BASE)
    with_it = _fit(BASE[:2] + [(NEITHER[kind], 0.0)] * count + BASE[2:])
    assert with_it["observed_goes"] == without["observed_goes"] + count
    assert with_it["ways"] == without["ways"] and with_it[root_estimator.BY_HAND] == without[root_estimator.BY_HAND]


def test_a_record_of_only_goes_on_which_nothing_could_happen_is_never_fitted_so_never_stopped():
    kinds = sorted(NOTHING_HAPPENED)
    goes = [(NAME_CLAIMS, 0.0)]
    for index in range(60):
        goes.append((NOTHING_HAPPENED[kinds[index % len(kinds)]], 0.0))
        assert not _fit(goes)["fitted"]


def _attempts_to_stop(goes: list[tuple[dict, float]]) -> int | None:
    """How many attempts the record had made at the first go after which the stop rule says stop."""

    for end in range(1, len(goes) + 1):
        if _stops(goes[:end]):
            return sum(outcome.get("choice") in ("enter", "run") for outcome, _ in goes[:end])
    return None


def test_attempts_that_add_nothing_bring_the_stop_after_as_many_attempts_with_other_goes_between_them():
    attempts = [((ENTER, RUN)[index % 2], 0.0) for index in range(60)]
    plain = [(NAME_CLAIMS, 0.0), *attempts]
    kinds = sorted({**NEITHER, **NOTHING_HAPPENED})
    everything = {**NEITHER, **NOTHING_HAPPENED}
    mixed = [(NAME_CLAIMS, 0.0)]
    for index, attempt in enumerate(attempts):
        mixed.extend((everything[kinds[(index + offset) % len(kinds)]], 0.0) for offset in range(3))
        mixed.append(attempt)
    stopped_plain = _attempts_to_stop(plain)
    assert stopped_plain is not None
    # No later, and no earlier: a go that is neither an attempt nor work by hand neither hastens the stop nor holds it off.
    assert _attempts_to_stop(mixed) == stopped_plain


# Work by the root's own hand, beside a way never tried.


def test_commands_by_hand_that_never_add_credit_fall_far_below_what_an_untried_child_still_holds():
    def hand(count):
        return _fit([(NAME_CLAIMS, 0.0), *[(CARRY_OUT, 0.0)] * count])

    early, late = hand(3), hand(46)
    # A go by hand that added nothing says nothing against the child, which has never been tried.
    assert late["ways"]["child"]["uses"] == 0 and late["untried_upper"] == early["untried_upper"] > 0
    assert late[root_estimator.BY_HAND]["uses"] == 46 and late[root_estimator.BY_HAND]["added_credit"] == 0
    assert late[root_estimator.BY_HAND]["upper"] < late["untried_upper"]
    assert late[root_estimator.BY_HAND]["expected_gain"] < early[root_estimator.BY_HAND]["expected_gain"] / 100
    assert late[root_estimator.BY_HAND]["upper"] < early[root_estimator.BY_HAND]["upper"] / 100


def test_work_by_hand_that_keeps_adding_credit_keeps_its_expectation_up():
    paying = [(NAME_CLAIMS, 0.0)] + [((CARRY_OUT, ENTER)[index % 2], 0.0 if index % 2 == 0 else 0.1) for index in range(20)]
    idle = [(NAME_CLAIMS, 0.0)] + [((CARRY_OUT, ENTER)[index % 2], 0.0) for index in range(20)]
    kept = _fit(paying)[root_estimator.BY_HAND]
    assert kept["added_credit"] == 10 and kept["credit_added"] == pytest.approx(1.0)
    assert kept["expected_gain"] > 100 * _fit(idle)[root_estimator.BY_HAND]["expected_gain"]
    # The stop rule does not stop a root whose own work keeps paying.
    assert not _stops(paying) and _stops(idle + [(END, 0.0)] * 30)


def test_the_goes_and_seconds_since_credit_last_rose_are_those_of_the_record_and_a_refused_go_changes_none():
    goes = [(NAME_CLAIMS, 0.0), (CARRY_OUT, 0.0), (ENTER, 0.2), (CARRY_OUT, 0.0), (CARRY_OUT, 0.0), (END, 0.0)]
    record = _record(goes, seconds=10.0)
    # The go after the record's last, begun at 60 seconds, as the view adds it.
    begun = [*record, {"go": 7, "credit_before": 0.2, "credit_after": 0.2, "outcome": {"at": 60.0}}]
    since = root_estimator.since_credit_rose(begun)
    # The enter of go 3 raised the credit; goes 4, 5 and 6 came after it, from its end at 30 seconds to 60.
    assert since == {"goes": 3, "seconds": 30.0}
    refused = {**NOTHING_HAPPENED["refused_in_front"], "at": 50.0}
    with_refused = [*record[:5], {"go": 6, "credit_before": 0.2, "credit_after": 0.2, "outcome": refused}, *record[5:], begun[-1]]
    assert root_estimator.since_credit_rose(with_refused)["goes"] == since["goes"]
    fitted = root_estimator.fit(record, dict(root_estimator.SETTINGS))
    assert root_estimator.fit(with_refused[:-1], dict(root_estimator.SETTINGS))[root_estimator.BY_HAND]["uses"] == fitted[root_estimator.BY_HAND]["uses"]
    never = root_estimator.since_credit_rose(_record([(NAME_CLAIMS, 0.0), (CARRY_OUT, 0.0)], seconds=5.0) + [{"go": 3, "credit_before": 0.0, "credit_after": 0.0, "outcome": {"at": 10.0}}])
    assert never == {"goes": 2, "seconds": 10.0}


def test_a_gain_on_an_attempt_raises_what_the_next_attempt_of_its_way_is_expected_to_earn():
    def goes(gain):
        return [(NAME_CLAIMS, 0.0), (ENTER, gain), *[(LOOKING["look_inside"], 0.0)] * 5, (RUN, 0.0), (ENTER, 0.0)]

    # An enter that names no way is calculated; each way is forecast from its own attempts.
    gained, flat = _fit(goes(0.6))["ways"]["calculated"], _fit(goes(0.0))["ways"]["calculated"]
    assert gained["expected_gain"] > flat["expected_gain"]


def test_end_goes_are_observed_idle_goes_and_a_run_of_them_brings_the_stop():
    gained = [(NAME_CLAIMS, 0.0), (ENTER, 1.09)]
    # End goes count toward the goes held: one attempt and two end goes are enough for a fit.
    first = _fit(gained + [(END, 0.0)] * 2)
    assert first["fitted"]
    earlier = first
    for count in range(3, 31):
        fitted = _fit(gained + [(END, 0.0)] * count)
        # Each one leaves what an attempt earns alone and lowers the share of goes that are attempts.
        assert fitted["share_earned_per_working_go"] == first["share_earned_per_working_go"]
        assert fitted["share_of_goes_working"] < earlier["share_of_goes_working"]
        earlier = fitted
    assert _stops(gained + [(END, 0.0)] * 30)


# The smallest gain worth having is what one change that matters really pays, worked out from real rows.

TRUTH = {"name": "scorer", "what": "the accuracy a submission scores", "claim": "accuracy", "limit": None, "quoted_from_task": "judged"}


def _entered(value, way, go):
    """An enter go whose one row is a single measurement the root's own command printed."""

    row = {"claim": "accuracy", "value": value, "episode": "root", "run": go, "go": go, "command": 1, "way": way}
    return {**ENTER, "way": way, "rows": [row]}


def _both_records(outcomes):
    """The record the root is shown (from its summary, each go's "counts" in it) and the record the stop rule reads
    (whole outcomes, no "counts"), with the same credits."""

    shown = root_summary.internal_summary({"task": "judged on accuracy"}, outcomes)["record"]
    whole = [{**entry, "outcome": outcome} for entry, outcome in zip(shown, outcomes)]
    return shown, whole


def _smallest_gain(outcomes):
    shown, whole = _both_records(outcomes)
    gains = [root_estimator.fit(record, dict(root_estimator.SETTINGS))["smallest_gain"] for record in (shown, whole)]
    # The root is shown the same smallest gain its stop rule reads.
    assert gains[0] == pytest.approx(gains[1])
    return gains[0]


def _share_of_the_way(claim):
    return claim["weight"] * claim["change_that_matters"] / abs(claim["target"] - claim["without_work"])


def test_for_a_claim_no_truth_names_the_smallest_gain_shrinks_as_it_is_less_known_and_is_never_zero():
    named = {**NAME_CLAIMS, "truths": []}
    gains = []
    for pieces in (12, 6, 3, 1):
        outcomes = [named, *(_entered(0.85 + go / 1000, "calculated", go) for go in range(2, pieces + 2)), END, END]
        gains.append(_smallest_gain(outcomes))
    assert all(less_known < known for known, less_known in zip(gains, gains[1:]))
    assert all(0 < gain < _share_of_the_way(CLAIM) for gain in gains)
    # A second claim with no evidence yet does not make it 0.
    bare = {**CLAIM, "name": "seconds"}
    two = [{**named, "claims": [CLAIM, bare]}, _entered(0.85, "calculated", 2), END, END]
    assert 0 < _smallest_gain(two) < _share_of_the_way(bare)


def test_for_a_claim_a_truth_names_the_smallest_gain_is_its_full_share_of_the_way():
    named = {**NAME_CLAIMS, "truths": [TRUTH]}
    for pieces in (1, 6):
        outcomes = [named, *(_entered(0.6 + go / 1000, "observed", go) for go in range(2, pieces + 2)), END, END]
        assert _smallest_gain(outcomes) == pytest.approx(_share_of_the_way(CLAIM))


def test_a_root_whose_record_holds_no_evidence_is_still_stopped_by_idle_goes():
    outcomes = [{**NAME_CLAIMS, "truths": []}, *[END] * 40]
    for record in _both_records(outcomes):
        fitted = root_estimator.fit(record, dict(root_estimator.SETTINGS))
        assert fitted["smallest_gain"] > 0
        assert root_estimator.should_stop(fitted, dict(root_estimator.SETTINGS))


# The situation: a note go, and a carried-out command that was the first use of a noted item, are attempts of it.

NOTE = {"choice": "note", "why": "what the task provides", "noted": [{"name": "counter", "kind": "tool", "what": "counts words", "how": "wc -w <file>", "mark": "wc -w", "quoted_from_task": "judged", "seen_in": None, "spends": None}], "not_noted": []}
FIRST_USE = {**CARRY_OUT, root_estimator.FIRST_USE_OF: ["counter"]}


def test_sussing_out_and_a_first_use_are_attempts_of_the_situation_and_any_other_command_is_work_by_hand_alone():
    assert root_estimator.way_of(NOTE) == root_estimator.way_of(FIRST_USE) == root_estimator.SITUATION
    assert root_estimator.way_of(CARRY_OUT) is None
    with_situation = BASE + [(NOTE, 0.05), (FIRST_USE, 0.02)]
    fitted = _fit(with_situation)
    assert fitted["ways"][root_estimator.SITUATION]["uses"] == 2
    assert fitted["observed_goes"] == _fit(BASE)["observed_goes"] + 2
    # The situation uses nothing up; a carried-out command that was no first use is registered as work by hand only.
    assert not fitted["ways"][root_estimator.SITUATION]["scarce"]
    more = _fit(with_situation + [(CARRY_OUT, 0.0)] * 3)
    assert more["observed_goes"] == fitted["observed_goes"] + 3 and more["ways"] == fitted["ways"]
    assert more[root_estimator.BY_HAND]["uses"] == fitted[root_estimator.BY_HAND]["uses"] + 3


# The root's own estimate of what designing an Episode adds, from how hard it named the task.

STARTS_AT = root_estimator.SETTINGS["episode_starts_at"]
DESIGN = {"choice": "design", "why": "a model is needed", "episode": "fit_model", "commissioned": []}


def _named_as(how_hard):
    return {**NAME_CLAIMS, root_estimator.HOW_HARD: how_hard}


def _line(goes, way=root_estimator.DESIGN):
    return _fit(goes)["ways"][way]


def test_before_any_design_the_design_line_holds_the_roots_estimate_and_is_larger_for_a_harder_task():
    levels = sorted(STARTS_AT, key=STARTS_AT.get)
    for goes in ([], [(CARRY_OUT, 0.0)] * 2):
        lines = [_line([(_named_as(level), 0.0), *goes]) for level in levels]
        # There from the go after the claims are named, fitted or not: it is the root's own estimate and needs no fit.
        assert all(line["uses"] == 0 and line["expected_gain"] > 0 for line in lines)
        assert all(easier["expected_gain"] < harder["expected_gain"] for easier, harder in zip(lines, lines[1:]))
        # In proportion to the starting value the root's naming chose.
        for line, level in zip(lines, levels):
            assert line["expected_gain"] / lines[-1]["expected_gain"] == pytest.approx(STARTS_AT[level] / STARTS_AT[levels[-1]])
        # Running a built Episode is, before it is used, what any way is: nothing is expected of it.
        assert all(_line([(_named_as(level), 0.0), *goes], root_estimator.CHILD)["expected_gain"] is None for level in levels)
    # With no other way holding a figure yet, it is what the estimator reports.
    fitted = _fit([(_named_as("hard"), 0.0), (CARRY_OUT, 0.0), (CARRY_OUT, 0.0)])
    assert fitted["fitted"] and fitted["best_way"] == root_estimator.DESIGN
    assert fitted["expected_next_gain"] == fitted["ways"][root_estimator.DESIGN]["expected_gain"]


def test_a_naming_with_no_how_hard_leaves_the_design_line_blank_and_how_hard_changes_nothing_but_that_line():
    goes = [(ENTER, 0.3), (CARRY_OUT, 0.0), (END, 0.0), (NOTE, 0.05)]
    bare, stated = _fit([(NAME_CLAIMS, 0.0), *goes]), _fit([(_named_as("medium"), 0.0), *goes])
    assert bare["ways"][root_estimator.DESIGN]["expected_gain"] is None
    assert stated["ways"][root_estimator.DESIGN]["expected_gain"] is not None
    others = [way for way in bare["ways"] if way != root_estimator.DESIGN]
    assert others and [bare["ways"][way] for way in others] == [stated["ways"][way] for way in others]
    assert bare[root_estimator.BY_HAND] == stated[root_estimator.BY_HAND] and bare["untried_upper"] == stated["untried_upper"]


def test_goes_by_hand_that_add_nothing_leave_the_design_line_as_it_is_and_fall_below_it():
    named = (_named_as("hard"), 0.0)
    estimate = _line([named, (CARRY_OUT, 0.0)])
    for count in (3, 10, 40):
        assert _line([named, *[(CARRY_OUT, 0.0)] * count]) == estimate
    early, late = _fit([named, *[(CARRY_OUT, 0.0)] * 3]), _fit([named, *[(CARRY_OUT, 0.0)] * 40])
    assert late[root_estimator.BY_HAND]["expected_gain"] < early[root_estimator.BY_HAND]["expected_gain"]
    assert late[root_estimator.BY_HAND]["upper"] < estimate["upper"] / 100
    # The root whose own commands never pay is not stopped while its estimate of a design stands; end goes wear it down.
    assert not _stops([named, *[(CARRY_OUT, 0.0)] * 60])
    assert _stops([named, *[(CARRY_OUT, 0.0)] * 60, *[(END, 0.0)] * 30])


@pytest.mark.parametrize("share_per_design", [0.0, 0.3])
def test_after_designs_the_design_line_moves_from_the_estimate_toward_what_the_designs_earned(share_per_design):
    named = (_named_as("hard"), 0.0)
    limit = most([CLAIM])
    start = _line([named])["share_earned_per_use"]
    assert start == pytest.approx(STARTS_AT["hard"] / limit) and start != share_per_design
    # Each design earns the same share of what was left before it.
    goes, credit, shares = [named], 0.0, [start]
    for _ in range(6):
        earned = share_per_design * (limit - credit)
        goes.append((DESIGN, earned))
        credit += earned
        shares.append(_line(goes)["share_earned_per_use"])
    distances = [abs(share - share_per_design) for share in shares]
    assert all(later < earlier for earlier, later in zip(distances, distances[1:]))


# What one more refine is expected to add: worked out by code from the Episodes built.

REFINE_START = root_estimator.SETTINGS["refine_starts_at"]


def _ran_episode(name="count_files", after_last_gain=0.5):
    stopped = {"goes": 6, "seconds": 120.0, "last_gain": 3, "after_last_gain": after_last_gain}
    return {**RUN, "commissioned": [{"child": name, "taken": {"rows": [], root_estimator.STOPPED: stopped}}]}


def _refined(name="count_files", failed=False):
    entry = {"child": "refine_child", **({"failed": "it broke"} if failed else {"taken": {}})}
    return {"choice": "refine", "why": "tune it", "episode": name, "refine_for": {"kept": 1, "time_saved": 1}, "commissioned": [entry]}


def test_the_refine_line_is_nothing_before_any_run_and_the_starting_value_once_an_unrefined_episode_has_run():
    named = (_named_as("hard"), 0.0)
    before = _line([named, (CARRY_OUT, 0.0), (CARRY_OUT, 0.0)], root_estimator.REFINE)
    assert before["expected_gain"] is None
    ran = _fit([named, (CARRY_OUT, 0.0), (_ran_episode(), 0.4)])
    line = ran["ways"][root_estimator.REFINE]
    # The starting value, in the units of the credit, times what is left to earn over the most, times the goes working.
    left = ran["left_to_earn"] / ran["limit"]
    assert line["episode"] == "count_files" and line["need"] == 1.0
    assert line["expected_gain"] == pytest.approx(REFINE_START * left * line["share_of_goes_working"])
    # A run that failed is no finished run: nothing stands to gain from a refine.
    failed = {**RUN, "commissioned": [{"child": "count_files", "failed": "it broke"}]}
    assert _line([named, (CARRY_OUT, 0.0), (failed, 0.0)], root_estimator.REFINE)["expected_gain"] is None


def test_after_a_refine_the_refine_line_is_nothing_until_a_later_run_spends_time_after_its_last_gain():
    named = (_named_as("hard"), 0.0)
    refined = [named, (CARRY_OUT, 0.0), (_ran_episode(), 0.4), (_refined(), 0.2)]
    after = _line(refined, root_estimator.REFINE)
    assert after["uses"] == 1 and after["expected_gain"] == 0.0 and after["upper"] == 0.0
    # A refine whose refining Episode failed refined nothing.
    assert _line([*refined[:3], (_refined(failed=True), 0.0)], root_estimator.REFINE)["need"] == 1.0
    # A later run that spent a share of its time after its last gain: that share of what a refine is expected to add.
    lines = {share: _line([*refined, (_ran_episode(after_last_gain=share), 0.0)], root_estimator.REFINE) for share in (0.0, 0.3, 0.6, 1.0)}
    assert lines[0.0]["expected_gain"] == 0.0
    assert 0.0 < lines[0.3]["expected_gain"] < lines[0.6]["expected_gain"] < lines[1.0]["expected_gain"]
    for share in (0.3, 0.6):
        assert lines[share]["expected_gain"] == pytest.approx(share * lines[1.0]["expected_gain"])
    # Of several Episodes, the line names the one that stands to gain most.
    other = _line([*refined, (_ran_episode("other", 0.9), 0.0), (_ran_episode(after_last_gain=0.3), 0.0)], root_estimator.REFINE)
    assert other["episode"] == "other" and other["need"] == 1.0


def test_the_refine_line_of_an_unrefined_episode_is_worn_down_by_end_goes_and_not_by_goes_by_hand():
    ran = [(_named_as("easy"), 0.0), (DESIGN, 0.0), (_ran_episode(), 0.0)]
    line = _line([*ran, (CARRY_OUT, 0.0)], root_estimator.REFINE)
    # Goes by hand that add nothing say nothing against a refine: the line stands as it was.
    assert _line([*ran, *[(CARRY_OUT, 0.0)] * 20], root_estimator.REFINE) == line
    # End goes wear it down go by go, as they wear down every way; the stop rule reads its hopeful end as any way's.
    worn = [_line([*ran, *[(END, 0.0)] * count], root_estimator.REFINE)["upper"] for count in range(1, 12)]
    assert all(later < earlier for earlier, later in zip(worn, worn[1:]))
    fitted = _fit([*ran, *[(END, 0.0)] * 11])
    worth = root_estimator.SETTINGS["stop_below_gains"] * min(fitted["smallest_gain"], root_estimator.SETTINGS["coarsest_gain"] * fitted["limit"])
    assert worn[0] > worth > worn[-1]
