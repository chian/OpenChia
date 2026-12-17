"""The library's ready stop rules: what a built Episode binds in place of a stop rule of its own.

Recorded runs showed built Episodes' hand-written rules ending a run three goes into looking at the data, and a copy
of the example's rule that read times only the example's own task writes never being fitted, so the run made over
700 goes. Each test here is a relation between two records, two settings or two rules.

The library's copy of GPAL's tests of its own ``stop_rules``; the tests that walk a rule through GPAL's replay or load
a folder through GPAL's checks stay with GPAL.
"""

import copy
import json
import textwrap

import pytest

from function_library.yield_estimators.stop_rules import (
    bound_rule,
    bounded_quality,
    credit_past_most,
    declared_most,
    finite_target,
    open_search,
)
from episode_runtime.episode_folder_run import check_fit

ESTIMATOR = "yield_estimator.py"


def record(goes, start=0.0, seconds=True):
    """A record as the runner hands it: go n gains ``goes[n - 1][0]`` in ``goes[n - 1][1]`` seconds; an outcome may be
    given third. With ``seconds`` False the entries hold no "seconds", as a replay hands them."""

    made, credit = [], start
    for number, go in enumerate(goes, start=1):
        gain, took = go[0], go[1]
        outcome = go[2] if len(go) > 2 else {"did": "run"}
        entry = {"go": number, "credit_before": credit, "credit_after": credit + gain, "outcome": outcome}
        if seconds:
            entry["seconds"] = took
        made.append(entry)
        credit += gain
    return made


BUILDERS = {"finite_target": finite_target, "bounded_quality": bounded_quality, "open_search": open_search}
NUMBERS = {"finite_target": {}, "bounded_quality": {"most": 1.0}, "open_search": {}}
RULES = {name: BUILDERS[name](**NUMBERS[name]) for name in BUILDERS}
COMPLETION = ("finite_target", "bounded_quality")


@pytest.mark.parametrize("name", RULES)
def test_a_record_whose_outcomes_hold_no_time_is_fitted_whether_or_not_the_runner_handed_seconds(name):
    rule = RULES[name]
    timeless = [(0.0, 5.0, {"did": "read"}), (0.1, 20.0, {"did": "run"}), (0.0, 7.0, {"did": "read"})]

    for goes in (record(timeless), record(timeless, seconds=False), [dict(entry, seconds=None) for entry in record(timeless)]):
        fitted = rule.fit(copy.deepcopy(goes), rule.SETTINGS)
        taken = json.loads(json.dumps(fitted, allow_nan=False))
        check_fit(taken, ESTIMATOR)
        assert taken == fitted and fitted["fitted"] is True
        assert rule.fit(copy.deepcopy(goes), rule.SETTINGS) == fitted


def _with_a_time_limit(name):
    """The rule of that name, built as for a task that names a time limit: only then is a go's real time read."""
    return BUILDERS[name](**{**NUMBERS[name], "time_limit_seconds": 3600.0})


@pytest.mark.parametrize("name", RULES)
def test_with_no_time_limit_every_go_counts_as_one_go_however_long_it_took(name):
    rule = RULES[name]
    before = [(0.05, 10.0)] * 5
    long_go = rule.fit(record(before + [(0.0, 4000.0)]), rule.SETTINGS)
    quick_go = rule.fit(record(before + [(0.0, 1.0)]), rule.SETTINGS)

    assert rule.SETTINGS["time_limit_seconds"] is None
    for said in ("expected_next_gain", "upper"):
        assert long_go[said] == pytest.approx(quick_go[said], rel=1e-9)


@pytest.mark.parametrize("name", RULES)
def test_one_long_empty_go_moves_the_fit_as_the_same_time_in_quick_empty_goes_does(name):
    rule = _with_a_time_limit(name)
    before = [(0.05, 10.0)] * 5
    long_go = rule.fit(record(before + [(0.0, 40.0)]), rule.SETTINGS)
    quick_goes = rule.fit(record(before + [(0.0, 10.0)] * 4), rule.SETTINGS)
    one_quick_go = rule.fit(record(before + [(0.0, 10.0)]), rule.SETTINGS)

    for said in ("expected_next_gain", "upper"):
        assert long_go[said] == pytest.approx(quick_goes[said], rel=1e-9)
        assert long_go[said] < one_quick_go[said]


@pytest.mark.parametrize("name", RULES)
def test_a_go_shorter_than_the_typical_go_moves_the_fit_less_than_a_typical_one(name):
    rule = _with_a_time_limit(name)
    before = [(0.05, 10.0)] * 5
    short = rule.fit(record(before + [(0.0, 2.0)]), rule.SETTINGS)
    typical = rule.fit(record(before + [(0.0, 10.0)]), rule.SETTINGS)
    nothing_more = rule.fit(record(before), rule.SETTINGS)

    assert typical["upper"] < short["upper"] < nothing_more["upper"]
    if name in COMPLETION:
        # A short go is one mark, at its real time.
        assert short["marks"] == short["observations"] == typical["marks"]


def test_an_open_search_on_goes_of_one_length_expects_what_the_librarys_accumulation_yield_expects():
    from function_library.yield_estimators.accumulation import accumulation_curve, accumulation_yield

    rule = open_search(initial_expectation=0.7, score_resolution=0.01)
    # The credit falls after its best and ends under it: the library fits the most it has held.
    goes = record([(0.3, 12.0), (0.0, 12.0), (0.5, 12.0), (-0.2, 12.0), (0.1, 12.0), (0.0, 12.0)])
    credits = [goes[0]["credit_before"], *(entry["credit_after"] for entry in goes)]

    library = accumulation_yield(accumulation_curve(credits), initial_expectation=0.7, score_resolution=0.01)

    assert rule.fit(goes, rule.SETTINGS)["expected_next_gain"] == pytest.approx(library.yield_expectation, rel=1e-12)


@pytest.mark.parametrize("name", RULES)
def test_a_go_on_which_nothing_could_happen_leaves_the_fit_exactly_as_it_was(name):
    rule = RULES[name]
    goes = [(0.0, 8.0), (0.2, 30.0), (0.0, 9.0)]
    nothing = (0.0, 500.0, {"nothing_done": True, "rejected": "an answer that could not be used"})

    without = rule.fit(record(goes), rule.SETTINGS)
    with_it = rule.fit(record(goes[:2] + [nothing] + goes[2:]), rule.SETTINGS)
    at_the_start = rule.fit(record([nothing] + goes), rule.SETTINGS)
    at_the_end = rule.fit(record(goes + [nothing]), rule.SETTINGS)

    assert with_it == without
    assert at_the_start == without
    assert at_the_end == without


@pytest.mark.parametrize("name", COMPLETION)
def test_a_fall_of_credit_reopens_what_is_left(name):
    rule = RULES[name]
    rising = rule.fit(record([(0.3, 10.0)] * 3), rule.SETTINGS)
    fallen = rule.fit(record([(0.3, 10.0)] * 3 + [(-0.4, 10.0)]), rule.SETTINGS)

    assert fallen["left"] > rising["left"]


@pytest.mark.parametrize("name", COMPLETION)
def test_a_credit_above_the_declared_most_is_refused_in_words_and_one_that_reaches_it_is_not(name):
    rule = RULES[name]
    most_name = "target" if name == "finite_target" else "most"
    above = record([(0.6, 10.0), (0.7, 10.0)])

    with pytest.raises(ValueError) as refused:
        rule.fit(above, rule.SETTINGS)
    said = str(refused.value)
    assert repr(above[-1]["credit_after"]) in said and f"{most_name} 1.0" in said and "wrong" in said
    with pytest.raises(ValueError, match="outside 0"):
        rule.fit(record([(-0.2, 10.0)]), rule.SETTINGS)

    exactly = rule.fit(record([(0.5, 10.0), (0.5, 10.0)]), rule.SETTINGS)
    # Twenty parts of 0.05 add up to a hair above 1: rounding, not a credit above the most.
    by_rounding = record([(0.05, 10.0)] * 20)
    assert by_rounding[-1]["credit_after"] != 1.0
    rounded = rule.fit(by_rounding, rule.SETTINGS)
    for reached in (exactly, rounded):
        assert (reached["expected_next_gain"], reached["upper"], reached["left"], reached["stop"]) == (0.0, 0.0, 0.0, True)


def test_the_same_record_gives_the_same_fit_every_time():
    goes = record([(0.1, 3.0), (0.0, 50.0), (0.2, 4.0), (-0.05, 6.0), (0.0, 1.0)])
    for name, made in (("finite_target", finite_target()), ("bounded_quality", bounded_quality(most=1.0)), ("open_search", open_search())):
        assert made.fit(goes, made.SETTINGS) == made.fit(goes, made.SETTINGS) == RULES[name].fit(goes, RULES[name].SETTINGS)


def test_a_number_out_of_its_range_is_refused_in_words():
    with pytest.raises(ValueError, match="target"):
        finite_target(target=0.0)
    with pytest.raises(ValueError, match="uncertainty_alpha"):
        finite_target(uncertainty_alpha=1.0)
    with pytest.raises(ValueError, match="most"):
        bounded_quality(most=-1.0)
    with pytest.raises(ValueError, match="score_resolution"):
        open_search(score_resolution=-1.0)


# -- what a folder's stop rule binds and declares ------------------------------------------------------------------


def test_bound_rule_reads_from_a_files_text_the_rule_it_binds_with_its_numbers():
    text = textwrap.dedent(
        """\
        from function_library.yield_estimators.stop_rules import bounded_quality

        MOST = 2.0
        RULE = bounded_quality(most=MOST, continuation_cost=0.02)
        FORMULA, SETTINGS, fit, should_stop = RULE.FORMULA, RULE.SETTINGS, RULE.fit, RULE.should_stop
        """
    )
    name, rule, line = bound_rule(text)
    made = bounded_quality(most=2.0, continuation_cost=0.02)
    assert name == "bounded_quality" and line == text.splitlines()[0]
    assert (rule.FORMULA, rule.SETTINGS) == (made.FORMULA, made.SETTINGS)
    # Numbers it cannot read leave it the rule's own: its FORMULA and the names of its SETTINGS are the same.
    unread = bound_rule(text.replace("most=MOST", "most=float(open('m').read())"))[1]
    assert unread.FORMULA == made.FORMULA and set(unread.SETTINGS) == set(made.SETTINGS)
    assert bound_rule("FORMULA = 'mine'\nSETTINGS = {}\n") is None
    assert bound_rule("from function_library.yield_estimators.completion import CompletionYieldEstimator\n") is None


def test_the_most_a_rule_declares_is_read_from_its_settings_and_only_there():
    assert declared_most(finite_target(target=3.0).SETTINGS) == ("target", 3.0)
    assert declared_most(bounded_quality(most=0.5).SETTINGS) == ("most", 0.5)
    assert declared_most(open_search().SETTINGS) is None
    assert declared_most({"continuation_cost": 0.05}) is None


def test_credit_past_most_names_the_first_go_whose_credit_passes_the_declared_most():
    settings = finite_target(target=1.0).SETTINGS
    within = credit_past_most(record([(0.5, 1.0), (0.5, 1.0)]), settings)
    past = credit_past_most(record([(0.5, 1.0), (0.5, 1.0), (0.2, 1.0), (0.3, 1.0)]), settings)
    undeclared = credit_past_most(record([(5.0, 1.0)]), open_search().SETTINGS)

    assert (within["share"], within["lines"]) == (1.0, [])
    assert past["share"] == 0.0 and past["first"]["go"] == 3
    assert past["lines"][0] == "Scripted go 3: your credit was 1.2. Your stop rule declares a target of 1."
    assert "refuses a credit above its target" in past["lines"][1]
    assert undeclared["declared"] is None and undeclared["share"] is None
