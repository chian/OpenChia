"""Reading how long an Episode's own stop rule waits when nothing is gained, and whether it stops a run still gaining.

The estimators here are small stand-ins for the ones a designing Episode writes: each fits something of the record and
stops on it, and the reading must measure what each does, by its own fit and should_stop, without judging it.
"""

import copy
import importlib

import pytest

from gpal.episodic_workflow.episode_support.stop_rule_reading import A_TENTH, GAINS, read_stop_rule, read_stop_rule_robustly

DID = {"did": "write"}


def _observed(record, settings):
    """The goes an estimator counts: all of them, or only those whose outcome says they did something."""
    if settings.get("reads_outcome"):
        return [entry for entry in record if entry["outcome"].get("did")]
    return list(record)


def _quiet(goes):
    """Goes since the last that gained."""
    count = 0
    for entry in goes:
        count = 0 if entry["credit_after"] > entry["credit_before"] else count + 1
    return count


class Patient:
    """Expects of the next go the mean gain so far, and stops once ``wait`` goes, plus ``per_credit`` goes for each
    unit of credit gained, have passed without a gain."""

    def fit(self, record, settings):
        goes = _observed(record, settings)
        if not goes:
            return {"fitted": False, "expected_next_gain": None, "upper": None}
        gained = goes[-1]["credit_after"] - record[0]["credit_before"]
        expected = settings.get("hoped", 0.0) / (len(goes) + 1) + gained / len(goes)
        return {
            "fitted": True,
            "expected_next_gain": expected,
            "upper": expected,
            "quiet": _quiet(goes),
            "allowed": settings["wait"] + settings.get("per_credit", 0.0) * gained,
        }

    def should_stop(self, fit_result, settings):
        return fit_result["quiet"] >= fit_result["allowed"]


class Never:
    def fit(self, record, settings):
        return {"fitted": True, "expected_next_gain": 1.0, "upper": 1.0}

    def should_stop(self, fit_result, settings):
        return False


class AtAFixedGo:
    def fit(self, record, settings):
        return {"fitted": True, "expected_next_gain": 1.0, "upper": 1.0, "goes": len(record)}

    def should_stop(self, fit_result, settings):
        return fit_result["goes"] >= settings["last_go"]


class Raises:
    def fit(self, record, settings):
        if len(record) >= settings["from_go"]:
            raise ValueError("no credit to read")
        return {"fitted": True, "expected_next_gain": 1.0, "upper": 1.0}

    def should_stop(self, fit_result, settings):
        return False


class AnswersAString(Never):
    def should_stop(self, fit_result, settings):
        return "stop"


class FitsNoDict(Never):
    def fit(self, record, settings):
        return [1.0]


MEASURES = (
    "outcome",
    "start",
    "step",
    "waits_at_start",
    "waits_after_gains",
    "after_gains_stopped_at",
    "stops_while_gaining",
    "stops_while_gaining_a_tenth",
    "expected_at_start",
    "looked",
    "findings",
    "words",
)


@pytest.mark.parametrize("wait", [2, 5])
def test_a_rule_that_stops_after_some_goes_without_a_gain_is_read_as_waiting_that_long(wait):
    read = read_stop_rule(Patient(), {"wait": wait}, DID, step=0.25)
    assert read["waits_at_start"] == wait
    assert all(read["waits_after_gains"][gains] == wait for gains in GAINS)
    assert read["stops_while_gaining"] is None
    assert read["findings"] == {}
    assert f"after {wait} goes without a gain at the start" in read["words"]


def test_a_rule_that_never_stops_is_read_as_none_and_says_how_far_was_looked():
    read = read_stop_rule(Never(), {}, DID, step=0.25)
    assert read["waits_at_start"] is None
    assert all(read["waits_after_gains"][gains] is None for gains in GAINS)
    assert read["stops_while_gaining"] is None and read["stops_while_gaining_a_tenth"] is None
    assert read["looked"]["at_start"] > 0
    assert str(read["looked"]["at_start"]) in read["words"]
    assert all(str(read["looked"]["after_gains"][gains]) in read["words"] for gains in GAINS)


def test_a_rule_whose_wait_grows_with_what_was_gained_waits_longer_after_more_gains():
    read = read_stop_rule(Patient(), {"wait": 2, "per_credit": 1.0}, DID, step=1.0)
    waits = read["waits_after_gains"]
    assert None not in waits.values()
    assert waits[10] > waits[3] > waits[1]
    assert read["waits_at_start"] < waits[1]


def test_a_rule_that_stops_at_a_fixed_go_is_caught_stopping_a_run_still_gaining():
    settings = {"last_go": 7}
    read = read_stop_rule(AtAFixedGo(), settings, DID, step=0.25)
    assert read["stops_while_gaining"] == settings["last_go"]
    assert read["stops_while_gaining_a_tenth"] == settings["last_go"]
    # On the record of 10 gains it stops before they are over, so no goes without a gain were waited.
    assert read["after_gains_stopped_at"][10] == settings["last_go"]
    assert read["waits_after_gains"][10] is None
    assert f"at go {settings['last_go']}, before the gains are over" in read["words"]
    assert f"gains {0.25 * A_TENTH:g} on every go at go {settings['last_go']}" in read["words"]


def test_a_rule_that_leaves_out_goes_that_did_nothing_is_read_rightly_only_with_an_outcome_of_one_that_did():
    settings = {"wait": 3, "reads_outcome": True}
    did = read_stop_rule(Patient(), settings, DID, step=0.25)
    assert did["waits_at_start"] == settings["wait"]
    assert did["outcome"] == DID
    assert str(DID["did"]) in did["words"]
    # Made-up goes that look like goes on which nothing could happen are no observations: the rule never fits.
    empty = read_stop_rule(Patient(), settings, {}, step=0.25)
    assert empty["waits_at_start"] is None
    assert empty["expected_at_start"] is None
    assert did["expected_at_start"] is not None


def test_what_the_fit_expects_at_the_start_is_given_beside_the_step():
    hoped = 0.038  # with nothing gained, go 1 expects hoped / 2
    read = read_stop_rule(Patient(), {"wait": 3, "hoped": hoped}, DID, step=0.25)
    assert read["expected_at_start"] == pytest.approx(hoped / 2)
    assert read["step"] == 0.25
    assert f"expects {hoped / 2:g} of the next go, against a gain of {0.25:g}" in read["words"]


@pytest.mark.parametrize(
    ("estimator", "settings", "said"),
    [
        (Raises(), {"from_go": 4}, "ValueError: no credit to read"),
        (AnswersAString(), {}, "should_stop returned 'stop'"),
        (FitsNoDict(), {}, "fit must return a dict"),
    ],
)
def test_a_rule_that_goes_wrong_is_a_finding_and_not_an_exception(estimator, settings, said):
    read = read_stop_rule(estimator, settings, DID, step=0.25)
    for name in ("waits_at_start", "stops_while_gaining", "stops_while_gaining_a_tenth"):
        assert said in read["findings"][name]
        assert read[name] is None
    assert all(said in read["findings"][f"waits_after_gains[{gains}]"] for gains in GAINS)
    assert said in read["words"]


def test_a_rule_that_goes_wrong_only_late_is_measured_where_it_still_answers():
    read = read_stop_rule(Raises(), {"from_go": 4}, DID, step=0.25)
    assert read["findings"]["waits_at_start"].startswith("at go 4:")
    assert read["expected_at_start"] == 1.0


def test_the_estimator_and_its_settings_are_left_as_they_were():
    settings = {"wait": 3, "per_credit": 1.0}
    outcome = {"did": "write", "notes": ["a"]}
    kept = (copy.deepcopy(settings), copy.deepcopy(outcome))
    read_stop_rule(Patient(), settings, outcome, step=0.5)
    assert (settings, outcome) == kept


@pytest.mark.parametrize(
    ("module", "outcome"),
    [
        ("gpal.episodic_workflow.root.design_child.yield_estimator", {"did": "write"}),
        ("gpal.episodic_workflow.root.yield_estimator", {"choice": "note"}),
    ],
)
def test_the_estimators_of_real_episodes_can_be_read(module, outcome):
    estimator = importlib.import_module(module)
    read = read_stop_rule(estimator, copy.deepcopy(estimator.SETTINGS), outcome, step=0.1)
    assert set(MEASURES) <= set(read)
    assert set(read["waits_after_gains"]) == set(GAINS)
    assert isinstance(read["words"], str) and read["words"]


# -- read_stop_rule_robustly ------------------------------------------------------------------------------------------


class Quiet:
    """Stops once ``wait`` observed goes have passed without a gain; a go whose outcome says nothing was done is left
    out. With ``needs_time``, it is not fitted until the observed goes ended at different times; with
    ``wait_from_outcome``, the wait is the one the outcome carries; with ``no_fall``, a falling credit raises."""

    def fit(self, record, settings):
        goes = [entry for entry in record if not entry["outcome"].get("nothing_done")]
        if settings.get("no_fall") and any(entry["credit_after"] < entry["credit_before"] for entry in goes):
            raise ArithmeticError("credit fell")
        timed = not settings.get("needs_time") or len({entry["outcome"].get("ended") for entry in goes}) > 1
        if not goes or not timed:
            return {"fitted": False, "expected_next_gain": None, "upper": None}
        wait = goes[-1]["outcome"]["wait"] if settings.get("wait_from_outcome") else settings["wait"]
        expected = 1.0 / (len(goes) + 1)
        return {"fitted": True, "expected_next_gain": expected, "upper": expected, "quiet": _quiet(goes), "wait": wait}

    def should_stop(self, fit_result, settings):
        return fit_result["quiet"] >= fit_result["wait"]


class Bar:
    """Expects of the next go the mean gain of the goes so far, and stops when that is below ``bar``."""

    def fit(self, record, settings):
        gained = record[-1]["credit_after"] - record[0]["credit_before"]
        return {"fitted": True, "expected_next_gain": gained / len(record), "upper": gained / len(record)}

    def should_stop(self, fit_result, settings):
        return fit_result["expected_next_gain"] < settings["bar"]


NOTHING_DONE = {"did": "nothing", "nothing_done": True}

ROBUST_MEASURES = ("waits_at_start", "waits_after_gains", "waits_after_fall", "expected_at_start")


def test_an_estimator_that_counts_no_made_up_go_could_not_be_read():
    read = read_stop_rule_robustly(Quiet(), {"wait": 4}, [NOTHING_DONE])
    assert read["readable"] is False
    assert "could not be read" in read["why_not"] and read["why_not"] in read["words"]
    assert all(read[name] is None for name in ROBUST_MEASURES)
    assert read["findings"] == {}
    assert [reading["counted"] for reading in read["outcomes"]] == [False]


def test_its_true_wait_is_read_when_an_outcome_it_counts_is_among_those_given():
    settings = {"wait": 4}
    read = read_stop_rule_robustly(Quiet(), settings, [NOTHING_DONE, DID])
    assert read["readable"] is True
    assert read["waits_at_start"]["least"] == read["waits_at_start"]["most"] == settings["wait"]
    assert [reading["counted"] for reading in read["outcomes"]] == [False, True]
    assert all(read["waits_after_gains"][gains]["least"] == settings["wait"] for gains in GAINS)


def test_an_estimator_that_needs_time_to_pass_is_read_once_time_moves_and_the_result_says_so():
    settings = {"wait": 3, "needs_time": True}
    timed = {"did": "write", "started": 100.0, "ended": 130.0}
    read = read_stop_rule_robustly(Quiet(), settings, [timed])
    assert read["readable"] is True and read["time_moved"] is True
    assert read["outcomes"][0]["time_moved"] is True
    assert read["waits_at_start"]["least"] == settings["wait"]
    assert "time moved" in read["words"]
    # The same outcome with no time in it shows the estimator no time passing, so nothing can be read.
    frozen = read_stop_rule_robustly(Quiet(), settings, [DID])
    assert frozen["readable"] is False


def test_the_sizes_of_gain_tried_straddle_the_bar_a_rule_holds_gains_to():
    settings = {"bar": 0.05}
    read = read_stop_rule_robustly(Bar(), settings, [DID])
    sizes = read["sizes"]
    by_size = {entry["size"]: entry["stopped_at"]["least"] for entry in sizes["stopped_at"]}
    assert by_size[0.1] is None and by_size[0.01] is not None
    assert sizes["largest_stopped"]["size"] < settings["bar"] < sizes["smallest_let_go_on"]
    assert f"{sizes['smallest_let_go_on']:g} on every go goes on" in read["words"]


def test_the_rises_of_a_run_are_tried_as_sizes_and_make_the_gains_waited_after():
    rises = [0.02, 0.2, 0.06]
    read = read_stop_rule_robustly(Quiet(), {"wait": 2}, [DID], rises=rises)
    assert read["sizes"]["rises"] == {"median": 0.06, "largest": 0.2}
    assert {0.06, 0.2} <= set(read["sizes"]["tried"])
    assert read["gain"]["size"] == 0.06


def test_a_rule_that_raises_on_a_fall_is_a_finding_and_the_other_measures_stand():
    settings = {"wait": 3, "no_fall": True}
    read = read_stop_rule_robustly(Quiet(), settings, [DID])
    assert "ArithmeticError: credit fell" in read["findings"]["outcome 1, waits_after_fall"]
    assert read["waits_after_fall"]["least"] is None
    assert read["waits_at_start"]["least"] == settings["wait"]
    assert all(read["waits_after_gains"][gains]["least"] == settings["wait"] for gains in GAINS)
    assert "credit fell" in read["words"]


def test_the_wait_after_a_fall_is_counted_from_the_go_after_it():
    settings = {"wait": 3}
    read = read_stop_rule_robustly(Quiet(), settings, [DID])
    # The fall is itself a go without a gain, so a rule that ends a run after ``wait`` of them waits one fewer after it.
    assert read["waits_after_fall"]["least"] == settings["wait"] - 1


def test_outcomes_that_give_different_waits_come_back_as_a_range():
    outcomes = [{"did": "read", "wait": 2}, {"did": "write", "wait": 6}]
    read = read_stop_rule_robustly(Quiet(), {"wait_from_outcome": True}, outcomes)
    assert (read["waits_at_start"]["least"], read["waits_at_start"]["most"]) == (2, 6)
    assert read["waits_at_start"]["each"] == [2, 6]
    assert read["depends_on_what_a_go_did"] is True
    assert "depends on what a go did" in read["words"]


# -- a stop at what the credit can reach, told from a stop of a run still gaining -------------------------------------


class ToALevel:
    """Stops when the credit has reached ``level``. With ``refuses_more`` it raises on a credit above the level, as
    an estimator for a finite target does; with ``short_by_gains`` it stops that many gains like the last one short
    of the level; with ``worth`` it also stops after a go that gained less than that."""

    def fit(self, record, settings):
        credit = record[-1]["credit_after"]
        if settings.get("refuses_more") and credit > settings["level"]:
            raise ValueError("the credit is above the target")
        left = settings["level"] - credit
        return {"fitted": True, "expected_next_gain": max(left, 0.0), "upper": max(left, 0.0), "left": left,
                "last": credit - record[-1]["credit_before"]}

    def should_stop(self, fit_result, settings):
        short = settings.get("short_by_gains", 0) * fit_result["last"]
        return fit_result["left"] <= short or fit_result["last"] < settings.get("worth", 0.0)


LEVEL = 1.0


@pytest.mark.parametrize("rise", [0.06, 0.25, 0.3, 1.0])
def test_a_rule_that_stops_when_its_credit_reaches_a_level_is_read_as_stopping_there_whatever_the_gain(rise):
    read = read_stop_rule_robustly(ToALevel(), {"level": LEVEL}, [DID], rises=[rise])
    at = read["at_the_gain"]
    # The run is ended, and that is no stop of a run still gaining: the level found holds the rule's own.
    assert at["ended_at"]["least"] is not None and at["ends_a_gaining_run"] is False
    assert at["level"]["above"] < LEVEL <= at["level"]["at_most"]
    assert "not of a run still gaining" in read["words"]


@pytest.mark.parametrize("last_go", [1, 2, 4, 7])
def test_a_rule_that_ends_a_run_at_a_fixed_go_is_read_as_ending_a_run_still_gaining_at_no_level(last_go):
    # With a rise of 0.25 a stop at go 4 comes just as the credit reaches 1: it is told from a stop at 1 all the same.
    read = read_stop_rule_robustly(AtAFixedGo(), {"last_go": last_go}, [DID], rises=[0.25])
    at = read["at_the_gain"]
    assert at["ended_at"]["least"] == last_go
    assert at["level"] is None and at["ends_a_gaining_run"] is True
    assert at["why_no_level"] in read["words"] and "ends a run that is still gaining" in read["words"]


def test_the_same_rule_made_to_stop_one_gain_short_of_its_level_is_read_as_ending_a_run_still_gaining():
    at_it = read_stop_rule_robustly(ToALevel(), {"level": LEVEL}, [DID], rises=[0.25])["at_the_gain"]
    short = read_stop_rule_robustly(ToALevel(), {"level": LEVEL, "short_by_gains": 1}, [DID], rises=[0.25])["at_the_gain"]
    assert short["ended_at"]["least"] == at_it["ended_at"]["least"] - 1
    assert (at_it["ends_a_gaining_run"], short["ends_a_gaining_run"]) == (False, True)


def test_a_rule_that_refuses_a_credit_above_its_target_is_read_at_that_level_and_the_refusal_is_no_fault():
    # Gains of 0.3 take a made-up credit from 0.9 to 1.2, past the target, and an estimator for a finite target raises.
    read = read_stop_rule_robustly(ToALevel(), {"level": LEVEL, "refuses_more": True}, [DID], rises=[0.3])
    at = read["at_the_gain"]
    assert at["ends_a_gaining_run"] is False and at["level"]["above"] < LEVEL <= at["level"]["at_most"]
    # Every record it went wrong on had taken the credit past the level: said once, and not as faults of the rule.
    assert read["past_the_level"] and set(read["past_the_level"]) == set(read["findings"])
    assert "which no run's credit does" in read["words"] and "it went wrong at go" not in read["words"]


def test_smaller_gains_the_rule_finds_not_worth_a_go_say_nothing_against_the_level():
    # Gains of 0.25 are worth a go to this rule and gains of 0.2 are not: it ends a run of those at once.
    read = read_stop_rule_robustly(ToALevel(), {"level": LEVEL, "worth": 0.22}, [DID], rises=[0.25])
    at = read["at_the_gain"]
    assert at["ends_a_gaining_run"] is False and at["level"]["above"] < LEVEL <= at["level"]["at_most"]
    assert "under it" in at["shown"]


def test_a_rule_that_lets_the_gaining_run_go_on_has_no_end_to_read_a_level_of():
    at = read_stop_rule_robustly(Quiet(), {"wait": 3}, [DID], rises=[0.25])["at_the_gain"]
    assert at["ended_at"]["least"] is None and at["level"] is None and at["ends_a_gaining_run"] is False


@pytest.mark.parametrize(
    ("module", "outcomes"),
    [
        ("gpal.episodic_workflow.root.refine_child.yield_estimator", [{"choice": "try", "nothing_done": True}]),
        ("gpal.episodic_workflow.root.refine_child.yield_estimator", [{"choice": "try", "taken": False}]),
        ("gpal.episodic_workflow.root.design_child.yield_estimator", [{"did": "write", "started": 1000.0, "ended": 1030.0}]),
    ],
)
def test_the_estimators_of_real_episodes_give_a_wait_or_say_it_could_not_be_read(module, outcomes):
    estimator = importlib.import_module(module)
    read = read_stop_rule_robustly(estimator, copy.deepcopy(estimator.SETTINGS), outcomes, rises=[0.05])
    if read["readable"]:
        assert read["waits_at_start"]["least"] is not None or read["findings"]
    else:
        assert "could not be read" in read["why_not"]
    assert read["words"]
