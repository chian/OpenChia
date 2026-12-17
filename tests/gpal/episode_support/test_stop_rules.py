"""The library's ready stop rules: what a built Episode binds in place of a stop rule of its own.

Recorded runs showed built Episodes' hand-written rules ending a run three goes into looking at the data, and a copy
of the example's rule that read times only the example's own task writes never being fitted, so the run made over
700 goes. Each test here is a relation between two records, two settings or two rules, walked as a run walks them.
"""

import asyncio
import copy
import json
import textwrap

import pytest

from gpal.episodic_workflow.episode_support import folder_tests
from gpal.episodic_workflow.episode_support.episode_folder_checks import estimator_behaviour, folder_loads
from gpal.episodic_workflow.episode_support.episode_folder_checks_work import stop_holds_while_improving
from gpal.episodic_workflow.episode_support.settings_replay import replay
from gpal.episodic_workflow.episode_support.stop_rules import (
    bound_rule,
    bounded_quality,
    credit_past_most,
    declared_most,
    finite_target,
    open_search,
)
from episode_runtime.episode_folder import SETTINGS_FILE, load, loaded, problems, release
from episode_runtime.episode_folder_run import check_fit

ESTIMATOR, CREDIT = "yield_estimator.py", "credit.py"
WITHIN = "credit_stays_within_the_declared_most"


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


def walk(rule, goes, settings=None):
    """The go at which the rule ends the record, walked as a run walks it; None when it does not."""

    walked = replay(rule, goes, rule.SETTINGS if settings is None else settings)
    assert walked["raised"] is None, walked["raised"]
    return walked["stopped_at"]


class HandWritten:
    """The rule five of seven built Episodes were given: 0.2 expected of the next go, halved on each go that adds
    nothing, stop under 0.05."""

    @staticmethod
    def fit(record, settings):
        expected = 0.2
        for entry in record:
            if entry["credit_after"] <= entry["credit_before"]:
                expected /= 2
        return {"fitted": True, "expected_next_gain": expected, "upper": expected}

    @staticmethod
    def should_stop(fit_result, settings):
        return fit_result["expected_next_gain"] < 0.05


BUILDERS = {"finite_target": finite_target, "bounded_quality": bounded_quality, "open_search": open_search}
NUMBERS = {"finite_target": {}, "bounded_quality": {"most": 1.0}, "open_search": {}}
RULES = {name: BUILDERS[name](**NUMBERS[name]) for name in BUILDERS}
COMPLETION = ("finite_target", "bounded_quality")
# For each rule at its defaults: a gain on every go it lets go on (a hundredth of the most, and in an open search the
# size of what one go is hoped to add), how many such goes, and how many goes without a gain after them are looked
# at, enough for the rule to end the run.
STEADY = {"finite_target": (0.01, 40, 100), "bounded_quality": (0.01, 40, 100), "open_search": (1.0, 20, 700)}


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


@pytest.mark.parametrize("name", RULES)
def test_a_run_gaining_on_every_go_goes_on_and_the_same_run_is_ended_once_nothing_more_comes(name):
    rule = RULES[name]
    gain, goes, after = STEADY[name]
    gaining = [(gain, 30.0)] * goes

    assert walk(rule, record(gaining)) is None
    stopped = walk(rule, record(gaining + [(0.0, 30.0)] * after))
    assert stopped is not None and stopped > len(gaining)


@pytest.mark.parametrize("name", RULES)
def test_with_nothing_gained_each_ready_rule_waits_longer_than_the_hand_written_rule(name):
    nothing = record([(0.0, 30.0)] * 200)

    hand = walk(HandWritten, nothing, {})
    ready = walk(RULES[name], nothing)

    assert hand is not None and ready is not None
    assert ready > hand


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
    from gpal.episodic_workflow.episode_support.accumulation import accumulation_curve, accumulation_yield

    rule = open_search(initial_expectation=0.7, score_resolution=0.01)
    # The credit falls after its best and ends under it: the library fits the most it has held.
    goes = record([(0.3, 12.0), (0.0, 12.0), (0.5, 12.0), (-0.2, 12.0), (0.1, 12.0), (0.0, 12.0)])
    credits = [goes[0]["credit_before"], *(entry["credit_after"] for entry in goes)]

    library = accumulation_yield(accumulation_curve(credits), initial_expectation=0.7, score_resolution=0.01)

    assert rule.fit(goes, rule.SETTINGS)["expected_next_gain"] == pytest.approx(library.yield_expectation, rel=1e-12)


@pytest.mark.parametrize("name", RULES)
def test_a_go_that_did_nothing_counts_as_a_go_that_added_nothing(name):
    rule = RULES[name]
    goes = [(0.0, 8.0), (0.2, 30.0), (0.0, 9.0)]
    nothing = (0.0, 500.0, {"nothing_done": True, "rejected": "an answer that could not be used"})
    added_nothing = (0.0, 500.0)

    # However a go comes to nothing, it is a zero: the fit is what it is with an ordinary go that added nothing and
    # took as long, wherever it stands, and never what it would be without it.
    for at in range(len(goes) + 1):
        assert rule.fit(record(goes[:at] + [nothing] + goes[at:]), rule.SETTINGS) == rule.fit(record(goes[:at] + [added_nothing] + goes[at:]), rule.SETTINGS)
    assert rule.fit(record(goes + [nothing]), rule.SETTINGS) != rule.fit(record(goes), rule.SETTINGS)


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
        from gpal.episodic_workflow.episode_support.stop_rules import bounded_quality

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
    assert bound_rule("from gpal.episodic_workflow.episode_support.completion import CompletionYieldEstimator\n") is None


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


# -- a folder that binds a ready rule ------------------------------------------------------------------------------

TASK_TEXT = """\
from gpal.episodic_workflow.episode_support.model_asking import Rejection

INSTRUCTIONS = (
    'Answer in JSON, one of: {"choice": "run", "why": "to see the files", "command": "ls"}, '
    '{"choice": "write", "why": "to keep a note", "command": "none"}, '
    '{"choice": "read", "why": "to read the note", "command": "none"}.'
)
FORM = {
    "type": "object",
    "properties": {
        "choice": {"type": "string", "enum": ["run", "write", "read"]},
        "why": {"type": "string"},
        "command": {"type": "string"},
    },
    "required": ["choice", "why", "command"],
}


def admit(value):
    if value.get("choice") == "run" and not value.get("command"):
        raise Rejection("missing_part", "command", "step 'run' needs a command")
    return value


async def go(summary, tools, children):
    try:
        answer = await tools["ask"]("step", INSTRUCTIONS, f"done so far: {summary['done']}", admit, FORM)
    except Rejection as refused:
        return {"refused": refused.detail, "nothing_done": True}
    if answer["choice"] == "run":
        ran = await tools["run"](answer["command"])
        return {"did": "run", "output": ran["output"]}
    if answer["choice"] == "write":
        wrote = await tools["write"]("notes/made.txt", "first line\\nsecond line\\n")
        return {"did": "write", "path": "notes/made.txt", "written": wrote["written"]}
    read = await tools["read"]("notes/made.txt")
    return {"did": "read", "text": read["text"]}
"""

FILES = {
    "goal.py": 'GOAL = "Which of the three kinds of step, run, write and read, works here?"\nRESULT = "What each step did."\n',
    "episode.py": textwrap.dedent(
        """\
        from gpal.episodic_workflow.episode_support.file_tools import read_file, write_file
        from gpal.episodic_workflow.episode_support.model_asking import ask_model
        from gpal.episodic_workflow.episode_support.terminal_command import run_command

        TOOLS = {"ask": ask_model, "run": run_command, "read": read_file, "write": write_file}
        """
    ),
    "task.py": TASK_TEXT,
    "messages/read_from_parent.py": textwrap.dedent(
        """\
        ACCEPTS = {"topic": "what the steps are about"}
        REQUIRED = ("topic",)


        def read_from_parent(message):
            return dict(message["given"])
        """
    ),
    "messages/internal_summary.py": textwrap.dedent(
        """\
        def internal_summary(given, outcomes):
            return {"topic": given["topic"], "done": [dict(outcome) for outcome in outcomes if "did" in outcome]}
        """
    ),
    "messages/final_to_parent.py": textwrap.dedent(
        """\
        OFFERS = {"done": "what each step did"}


        def final_to_parent(summary, asked):
            return {"found": {piece: summary["done"] for piece in asked}, "not_settled": {}, "needs": []}
        """
    ),
}

SHARE_OF_KINDS = textwrap.dedent(
    """\
    MEANING = "The share of the three kinds of step that worked, from 0 (none) to 1 (all three)."


    def credit(summary):
        return len({outcome["did"] for outcome in summary["done"]}) / 3
    """
)


def _binding(call):
    name = call.partition("(")[0]
    return textwrap.dedent(
        f"""\
        from gpal.episodic_workflow.episode_support.stop_rules import {name}

        RULE = {call}
        FORMULA, SETTINGS, fit, should_stop = RULE.FORMULA, RULE.SETTINGS, RULE.fit, RULE.should_stop
        """
    )


# Each kind binds its rule in the few lines a built Episode writes, with a credit of that kind.
KINDS = {
    "finite_target": {CREDIT: SHARE_OF_KINDS, ESTIMATOR: _binding("finite_target(target=1.0)")},
    "bounded_quality": {CREDIT: SHARE_OF_KINDS, ESTIMATOR: _binding("bounded_quality(most=1.0)")},
    "open_search": {
        CREDIT: textwrap.dedent(
            """\
            MEANING = "How many steps worked; 0 when none did."


            def credit(summary):
                return float(len(summary["done"]))
            """
        ),
        ESTIMATOR: _binding("open_search(initial_expectation=1.0, score_resolution=0.035)"),
    },
}
# A credit that passes the target its stop rule declares: half a point for every step that worked.
PAST_ITS_MOST = {
    CREDIT: textwrap.dedent(
        """\
        MEANING = "Half a point for every step that worked; 0 when none did."


        def credit(summary):
            return len(summary["done"]) / 2
        """
    ),
    ESTIMATOR: _binding("finite_target(target=1.0)"),
}

MESSAGE = {"settle": "which kinds of step work", "for": "a test", "asked": ["done"], "given": {"topic": "steps"}}
# Outcomes of goes whose work keeps getting better, short of the declared most.
IMPROVING = [{"did": "run", "output": "a"}, {"did": "write", "path": "notes/made.txt", "written": 2}]


def write_folder(tmp_path, kind, tuned=None, files=None):
    folder = tmp_path / kind
    for name, text in {**FILES, **(files or KINDS[kind])}.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    if tuned is not None:
        (folder / SETTINGS_FILE).write_text(json.dumps(tuned), encoding="utf-8")
    return folder


def made_up(gains):
    return record([(gain, 10.0) for gain in gains], seconds=False)


@pytest.mark.parametrize("kind", KINDS)
def test_a_folder_binding_a_ready_rule_loads_and_its_stop_rule_passes_the_prebuilt_tests_and_the_code_checks(tmp_path, kind):
    path = write_folder(tmp_path, kind)

    assert problems(path) == []
    with loaded(path) as folder:
        estimator = folder.parts["yield_estimator"]
        assert (estimator.FORMULA, folder.settings) == (estimator.RULE.FORMULA, estimator.RULE.SETTINGS)
        goes = record([(0.1, 3.0), (0.0, 9.0), (0.3, 4.0)])
        assert estimator.fit(copy.deepcopy(goes), folder.settings) == estimator.RULE.fit(copy.deepcopy(goes), estimator.RULE.SETTINGS)
    assert folder_loads(path)["passed"]

    result = asyncio.run(folder_tests.tests_after_change(path, MESSAGE, None))
    reading = result["results"]
    estimator_tests = [name for name, test in folder_tests.TESTS.items() if test["level"] in ("static", "scripted") and ESTIMATOR in test["reads"]]
    assert reading["reads_clean"]["made"] and reading["reads_clean"]["share"] == 1.0
    for name in estimator_tests:
        if name == WITHIN and kind == "open_search":
            # An open search declares no most, so there is nothing to keep the credit within.
            assert not reading[name]["made"] and reading[name]["needs"]
            continue
        assert reading[name]["made"], (name, reading[name])
        if reading[name]["share"] is not None:
            assert reading[name]["share"] == 1.0, (name, reading[name])
    assert reading["stop_rule_lets_a_gaining_run_go_on"]["share"] == 1.0

    gain = 1 / 3 if kind != "open_search" else 1.0
    behaviour = estimator_behaviour(
        path,
        {
            "credit_still_coming": [made_up([gain / 4] * 3)],
            "nothing_coming": [made_up([gain] + [0.0] * 80)],
            "nothing_earned_yet": [made_up([0.0] * 3)],
        },
    )
    assert behaviour["passed"], behaviour["reason"]
    held = asyncio.run(stop_holds_while_improving(path, MESSAGE, IMPROVING))
    assert held["passed"], held["reason"]


def test_a_folder_whose_credit_passes_its_declared_most_is_told_so_before_any_real_run(tmp_path):
    past = asyncio.run(folder_tests.tests_after_change(write_folder(tmp_path, "past", files=PAST_ITS_MOST), MESSAGE, None))
    sound = asyncio.run(folder_tests.tests_after_change(write_folder(tmp_path, "finite_target"), MESSAGE, None))

    entry = past["results"][WITHIN]
    assert entry["made"] and entry["share"] == 0.0 < sound["results"][WITHIN]["share"]
    said = " ".join(entry["by_file"][CREDIT]) if isinstance(entry["by_file"][CREDIT], list) else entry["by_file"][CREDIT]
    assert "1.5" in said and "target of 1" in said
    seen = " ".join(line for lines in entry.get("seen", {}).values() for line in lines)
    assert "Scripted go 3: your credit was 1.5. Your stop rule declares a target of 1." in seen


@pytest.mark.parametrize(
    ("kind", "tuned"),
    [
        ("finite_target", {"continuation_cost": 0.05}),
        ("bounded_quality", {"most": 2.0}),
        ("open_search", {"initial_expectation": 2.0}),
    ],
)
def test_a_setting_replaced_by_the_settings_file_changes_the_fit_by_what_that_setting_means(tmp_path, kind, tuned):
    own = load(write_folder(tmp_path / "own", kind))
    tuned_folder = load(write_folder(tmp_path / "tuned", kind, tuned))
    try:
        nothing = record([(0.0, 30.0)] * 200)
        own_rule, tuned_rule = own.parts["yield_estimator"], tuned_folder.parts["yield_estimator"]
        assert tuned_folder.settings == {**own.settings, **tuned}
        if kind == "finite_target":
            # A higher cost of one more go ends a run that gains nothing sooner.
            assert walk(tuned_rule, nothing, tuned_folder.settings) < walk(own_rule, nothing, own.settings)
        elif kind == "bounded_quality":
            # The same credits against a most twice as large leave that much more to gain.
            goes = record([(0.2, 60.0), (0.1, 60.0), (0.0, 60.0), (0.0, 60.0)])
            plain = own_rule.fit(copy.deepcopy(goes), own.settings)
            assert tuned_rule.fit(copy.deepcopy(goes), tuned_folder.settings)["left"] - plain["left"] == pytest.approx(1.0)
            # A cost above what the next go is expected to add at most ends the run there.
            costly = {**own.settings, "continuation_cost": plain["upper"] * 2}
            assert not plain["stop"] and own_rule.should_stop(own_rule.fit(copy.deepcopy(goes), costly), costly)
        else:
            # With nothing gained, what the next go is expected to add is in proportion to what one go was hoped to add.
            ratio = tuned["initial_expectation"] / own.settings["initial_expectation"]
            for length in (1, 5, 30):
                own_fit = own_rule.fit(nothing[:length], own.settings)
                tuned_fit = tuned_rule.fit(nothing[:length], tuned_folder.settings)
                assert tuned_fit["expected_next_gain"] == pytest.approx(ratio * own_fit["expected_next_gain"], rel=1e-12)
            assert walk(tuned_rule, nothing, tuned_folder.settings) > walk(own_rule, nothing, own.settings)
    finally:
        release(own)
        release(tuned_folder)
