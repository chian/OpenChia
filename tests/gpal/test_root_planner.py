"""Behaviour of the root Episode's own side of its planner, its clock, its spending and its evidence.

Each case runs the real root folder through the real runner (``run_tree``, and
``continue_tree`` to go on after a cut), with the library's own ``ask_model``
asking a scripted model transport, and the library's own ``run_command`` carrying
out real commands in a temporary working folder. The script's replies are the
root's choices; when they run out the transport raises ``Cut``, which ends the
process as a cut-off process ends, and the record is read back.

The contracts: the measures, limits and truths the root names are refused unless
every quote is in the statement, every name is its own within its list, a
truth names a measure or a list of measures named with it, none twice, and a limit
of uses named with it, and at most one limit is in seconds, and once named they
stay as first named, and the form sent with the ask has a branch for each choice, which requires that choice's own
pieces; an observed row entered with a truth that names two measures
lands in the observed column of either and moves it; every outcome's "at" is
the clock tool's reading less the first go's, and a go made again after a cut
reads the clock as the cut attempt did; a step spends what it names, or 1 of its
truth's limit, only when its command's exit code is 0; an enter from a step that
asked a truth is observed whatever it said; an enter from a later command that
read what a truth returned is observed when it names that truth, holds its name,
moves a measure and spends nothing, is calculated when it names none, and is
refused when it names a truth not named at the start or not asked with exit
code 0 by then, or says observed and names none; an enter counts a small count a
long script worked out and printed, and every reason a measurement does not
count ends with what would; no choice ends the root, and goes that add nothing
do not stop it while a use of a limit it could still make is left, nor, with no
use left, while its measure has only just been named; an entry becomes a row holding its test's sheet only when every
measurement was printed; the forecast the root is shown is its estimator's fit
of the record its stop rule read, with this go added as begun, so only the time
differs from what the stop rule read, and what each measure's sheet says the stop
reads is what the stop rule read; in a whole run evidence stands in its
way's column, the gap is there once an observed and a calculated value are, a
scarce use costs less as time runs out with nothing else changing and nothing
when there is no time to spare, a free use then costs something, and in that
run the root is not stopped while the scarce way is open with a use left; an entry with a measurement under a
name its test does not take is refused with every name the test takes and, where what it gave goes under them one
way only, the entry written under them, which is then taken; the words give each of the library's tests the names
of its measurements and name none by hand; and the words name every part of every form.
"""

from __future__ import annotations

import asyncio
import json
import time
from pathlib import Path
from types import SimpleNamespace

import jsonschema
import pytest

from episode_runtime.folder_runner import continue_tree, run_tree
from gpal.config import settings_from, terminal_from
from gpal.episodic_workflow.episode_support import clock, library_entries
from gpal.episodic_workflow.episode_support.report_reading import PASS_IN
from gpal.episodic_workflow.episode_support.statistical_tests import TESTS
from gpal.episodic_workflow.root import task_admit as root_admit
from gpal.episodic_workflow.root.design_child.messages.read_from_parent import read_from_parent as design_read
from gpal.episodic_workflow.root import task as root_task
from gpal.episodic_workflow.root import task_view as root_view
from gpal.episodic_workflow.root import task_words as root_words
from gpal.episodic_workflow.root import yield_estimator
from gpal.episodic_workflow.root.messages.internal_summary import internal_summary
from gpal.episodic_workflow.root.messages.msg_to_child import DESIGN_CHILD, SITUATION_PARTS, msg_to_child
from gpal.run import ROOT_FOLDER, root_message, supplies_for
from llm_call_library.transport import ModelTransportResponse

JUDGED = "The result is judged on the error on the held-out files."
SUBMITS = "You may submit to the scorer at most 3 times."
SCORED = "Each submission is scored on the held-out files and its error is returned."
HOURS = "You have 2 hours."
COUNTS = "You can count the words of a file with wc -w."
TASK = f"Build a tokenizer for the files in data/. {JUDGED} {SUBMITS} {SCORED} {HOURS} {COUNTS}"

MEASURE = {
    "name": "error_on_heldout",
    "meaning": "the error of the tokenizer on the held-out files",
    "better": "lower",
    "without_work": 1.0,
    "target": 0.15,
    "change_that_matters": 0.01,
    "weight": 1,
    "quoted_from_task": JUDGED,
}
SUBMISSIONS = {"name": "submissions", "what": "submissions to the scorer", "unit": "uses", "amount": 3, "quoted_from_task": SUBMITS}
TIME = {"name": "time", "what": "the time allowed", "unit": "seconds", "amount": 7200, "quoted_from_task": HOURS}
SCORER = {
    "name": "scorer",
    "what": "the error of a submission",
    "measure": "error_on_heldout",
    "limit": "submissions",
    "quoted_from_task": SCORED,
}


def _naming(measures=(MEASURE,), limits=(SUBMISSIONS, TIME), truths=(SCORER,)):
    return {
        "choice": "name_measures",
        "measures": list(measures),
        "subject": ["the held-out files"],
        "conditions": [],
        "limits": list(limits),
        "truths": list(truths),
    }


NAMED = _naming()
# A command that prints numbers its own text does not hold, and one that prints them and fails.
PRINTS = "python3 -c 'print(23/100)'"
PRINTS_AND_FAILS = "python3 -c 'print(23/100); raise SystemExit(3)'"


def _carry_out(command, **parts):
    return {"choice": "carry_out", "command": command, **parts}


def _enter(from_go, entries, **parts):
    return {"choice": "enter", "from_go": from_go, "entries": entries, **parts}


class Cut(BaseException):
    """Ends the process where the script ends, as a process that is cut off ends."""


class ScriptedModel:
    """A model transport that answers each ask with the next reply, and cuts the process when there is none."""

    def __init__(self, replies):
        self.replies = list(replies)
        self.asked = []

    async def __call__(self, request):
        self.asked.append(request)
        if not self.replies:
            raise Cut()
        return ModelTransportResponse(text=json.dumps(self.replies.pop(0)), route={"model": "scripted"})


@pytest.fixture
def root(tmp_path, monkeypatch):
    """The real root, run on TASK until its script ends; ``readings`` are what the clock reads next, then the real time."""

    working = tmp_path / "working"
    working.mkdir()
    out = tmp_path / "run"
    readings = []
    monkeypatch.setattr(clock, "time", SimpleNamespace(time=lambda: readings.pop(0) if readings else time.time()))

    def run(replies, clock_readings=(), continued=False):
        readings[:] = list(clock_readings)
        model = ScriptedModel(replies)
        supplies = supplies_for(
            transport=model,
            terminal=terminal_from({"GPAL_WORKING_DIRECTORY": str(working)}),
            out_dir=out,
            settings=settings_from({}),
        )
        tree = (
            continue_tree(ROOT_FOLDER, record_dir=out, supplies=supplies)
            if continued
            else run_tree(ROOT_FOLDER, root_message(TASK), record_dir=out, supplies=supplies)
        )
        with pytest.raises(Cut):
            asyncio.run(tree)
        return model

    def events(kind):
        lines = (out / "record.jsonl").read_text(encoding="utf-8").splitlines()
        return [event for event in map(json.loads, lines) if event["event"] == kind and event["episode"] == ROOT_FOLDER.name]

    def outcomes():
        return [event["outcome"] for event in events("go")]

    return SimpleNamespace(run=run, events=events, outcomes=outcomes, working=working)


def _summary(outcomes):
    return internal_summary({"task": TASK}, outcomes)


# -- the planner ---------------------------------------------------------------


REFUSED_NAMINGS = {
    "a limit quoted from nowhere": (_naming(limits=[{**SUBMISSIONS, "quoted_from_task": "Submit as often as you like."}]), "limits[0].quoted_from_task"),
    "a truth quoted from nowhere": (_naming(truths=[{**SCORER, "quoted_from_task": "The scorer answers at once."}]), "truths[0].quoted_from_task"),
    "two limits of one name": (_naming(limits=[SUBMISSIONS, {**TIME, "name": "submissions"}]), "limits"),
    "two truths of one name": (_naming(truths=[SCORER, SCORER]), "truths"),
    "two limits in seconds": (_naming(limits=[TIME, {**TIME, "name": "more_time"}]), "limits"),
    "a truth about a measure not named": (_naming(truths=[{**SCORER, "measure": "speed"}]), "truths[0].measure"),
    "a truth about a list holding a measure not named": (_naming(truths=[{**SCORER, "measure": ["error_on_heldout", "speed"]}]), "truths[0].measure"),
    "a truth naming one measure twice": (_naming(truths=[{**SCORER, "measure": ["error_on_heldout", "error_on_heldout"]}]), "truths[0].measure"),
    "a truth spending a limit not named": (_naming(limits=[TIME], truths=[SCORER]), "truths[0].limit"),
    "a truth spending a limit in seconds": (_naming(truths=[{**SCORER, "limit": "time"}]), "truths[0].limit"),
}


def test_the_planner_is_refused_where_its_lists_break_the_statement_and_fixed_once_made(root):
    refused = list(REFUSED_NAMINGS.values())
    other = _naming(limits=[{**SUBMISSIONS, "amount": 9}], truths=[{**SCORER, "limit": None}])
    root.run([naming for naming, _ in refused] + [NAMED, other])
    outcomes = root.outcomes()

    for outcome, (_, where) in zip(outcomes, refused):
        assert outcome["nothing_done"] and outcome["rejected"]["why"].startswith(f"at {where}:")
    # A truth's list is refused with the name that breaks it.
    why = {name: outcome["rejected"]["why"] for name, outcome in zip(REFUSED_NAMINGS, outcomes)}
    assert "speed" in why["a truth about a list holding a measure not named"]
    assert "error_on_heldout" in why["a truth naming one measure twice"]
    made, again = outcomes[len(refused)], outcomes[len(refused) + 1]
    assert [made[part] for part in ("limits", "truths")] == [[SUBMISSIONS, TIME], [SCORER]]
    assert again["already_fixed"] and [again[part] for part in ("measures", "limits", "truths")] == [
        made[part] for part in ("measures", "limits", "truths")
    ]
    summary = _summary(outcomes)
    assert [truth["name"] for truth in summary["truths"]] == ["scorer"]
    assert [limit["amount"] for limit in summary["limits"]] == [3, 7200]


def test_the_form_sent_with_the_ask_takes_a_naming_and_requires_of_it_its_measures():
    form = root_admit.CHOICE_SCHEMA
    jsonschema.validate(NAMED, form)
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate({key: value for key, value in NAMED.items() if key != "measures"}, form)
    # A choice whose branch requires nothing is taken with the two parts every choice opens with.
    for branch in form["anyOf"]:
        if not branch.get("required"):
            jsonschema.validate({"choice": branch["properties"]["choice"]["enum"][0]}, form)


def test_lists_the_planner_leaves_out_are_empty(root):
    root.run([{"choice": "name_measures", "measures": [MEASURE]}])

    named = root.outcomes()[0]
    assert (named["limits"], named["truths"]) == ([], [])


# -- the clock -----------------------------------------------------------------


def test_at_is_read_through_the_clock_tool_and_a_go_made_again_reads_it_as_the_cut_attempt_did(root):
    first, second, cut_attempt = 1000.0, 1012.5, 1030.0
    root.run([NAMED, NAMED], clock_readings=[first, second, cut_attempt])
    assert len(root.outcomes()) == 2

    root.run([NAMED], clock_readings=[9000.0, 9100.0], continued=True)

    assert [outcome["at"] for outcome in root.outcomes()] == [0.0, second - first, cut_attempt - first]
    reads = [event for event in root.events("tool_call") if event["tool"] == root_words.CLOCK]
    assert all(event["library"] == f"{clock.now.__module__}.{clock.now.__qualname__}" for event in reads)
    assert [event["go"] for event in reads if event.get("replayed")] == [3]


# -- spending --------------------------------------------------------------------


def test_a_step_spends_only_when_its_exit_code_is_0(root):
    root.run(
        [
            NAMED,
            _carry_out(PRINTS, truth="scorer"),
            _carry_out(PRINTS_AND_FAILS, truth="scorer"),
            _carry_out(PRINTS, spends={"limit": "submissions", "amount": 2}),
            _carry_out(PRINTS),
        ]
    )
    steps = root.outcomes()[1:]

    assert [step["spends"] for step in steps] == [
        {"limit": "submissions", "amount": 1},
        {"limit": "submissions", "amount": 1},
        {"limit": "submissions", "amount": 2.0},
        None,
    ]
    for step in steps:
        assert step["spent"] == (step["spends"]["amount"] if step["spends"] and step["exit_code"] == 0 else 0)
    assert steps[1]["exit_code"] != 0
    submissions = next(limit for limit in _summary(root.outcomes())["limits"] if limit["name"] == "submissions")
    assert submissions["spent"] == sum(step["spent"] for step in steps)


# -- no choice ends the root -----------------------------------------------------------

NOTHING_PRINTED = _carry_out("true")


def test_goes_that_add_nothing_do_not_stop_a_root_with_a_use_left(root):
    readings = [1000.0, 1010.0, 1020.0, 1030.0, 1040.0]
    model = root.run([NAMED, _carry_out(PRINTS, truth="scorer"), NOTHING_PRINTED, NOTHING_PRINTED, NOTHING_PRINTED], clock_readings=readings)
    outcomes = root.outcomes()

    assert all(outcome["choice"] == "carry_out" for outcome in outcomes[1:]) and "end" not in root_admit.ADMIT
    # The root was asked again after every go: its stop rule, which read the last of them, did not end it.
    assert len(model.asked) == len(outcomes) + 1
    stops = {event["go"]: event["stop"] for event in root.events("stop")}
    assert stops[len(outcomes)] is False and not any(stops.values())


def test_with_no_use_left_goes_that_add_nothing_do_not_stop_a_root_whose_measure_was_only_just_named(root):
    spends_all = _carry_out(PRINTS, spends={"limit": "submissions", "amount": 3})
    model = root.run([NAMED, spends_all, NOTHING_PRINTED, NOTHING_PRINTED], clock_readings=[1000.0, 1010.0, 1020.0, 1030.0])
    outcomes = root.outcomes()
    fits = {event["go"]: event["fit"] for event in root.events("fit")}

    assert not fits[len(outcomes)]["scarce_left"] and not any(line["stop"] for line in fits[len(outcomes)]["measures"].values())
    assert len(model.asked) == len(outcomes) + 1
    assert not any(event["stop"] for event in root.events("stop"))


# -- the way of learning -----------------------------------------------------------


def test_an_enter_from_a_truth_step_is_observed_whatever_it_says_and_observed_is_refused_for_any_other(root):
    entry = {"measure": "error_on_heldout", "value": 0.23}
    root.run(
        [
            NAMED,
            _carry_out(PRINTS, truth="scorer"),
            _carry_out(PRINTS),
            _enter(2, [entry], way="simulated"),
            _enter(3, [entry], way="observed"),
            _enter(3, [entry], way="simulated"),
            _enter(3, [entry]),
        ]
    )
    asked_truth, refused, simulated, calculated = root.outcomes()[3:]

    assert asked_truth["way"] == "observed" and [row["way"] for row in asked_truth["rows"]] == ["observed"]
    assert [row["truth"] for row in asked_truth["rows"]] == ["scorer"]
    assert refused["nothing_done"] and refused["rejected"]["why"].startswith("at way:")
    assert simulated["way"] == "simulated" and [row["way"] for row in simulated["rows"]] == ["simulated"]
    assert calculated["way"] == "calculated" and [row["truth"] for row in calculated["rows"]] == [None]


# The truth's results come back in a file; a later command reads the file and prints their mean, 0.23.
SUBMITS_TO_FILE = "printf 'error 0.21\\nerror 0.25\\n' > scored.txt"
READS_MEAN = "python3 -c 'v = [float(line.split()[1]) for line in open(\"scored.txt\")]; print(\"mean\", round(sum(v) / len(v), 3))'"


def test_a_number_a_later_command_printed_from_what_a_truth_returned_is_observed_when_the_enter_names_that_truth(root):
    mean = {"measure": "error_on_heldout", "value": 0.23}
    root.run(
        [
            NAMED,
            _carry_out(PRINTS_AND_FAILS, truth="scorer"),
            _carry_out(PRINTS),
            _carry_out(SUBMITS_TO_FILE, truth="scorer"),
            _carry_out(READS_MEAN),
            _enter(5, [mean], truth="scorer"),
            _enter(5, [mean]),
            _enter(3, [mean], truth="scorer"),
            _enter(5, [mean], truth="lab"),
            _enter(3, [mean], way="observed"),
        ]
    )
    outcomes = root.outcomes()
    observed, calculated, never_asked, not_named, no_truth = outcomes[5:]
    sheets = [_summary(outcomes[:count])["sheets"]["error_on_heldout"] for count in (5, 6, 7)]
    spent = [
        next(limit for limit in _summary(outcomes[:count])["limits"] if limit["name"] == "submissions")["spent"]
        for count in (5, 6)
    ]

    assert outcomes[4]["output"].split() == ["mean", "0.23"]
    assert observed["way"] == "observed" and [(row["way"], row["truth"]) for row in observed["rows"]] == [("observed", "scorer")]
    assert sheets[1]["columns"]["observed"]["pieces"] == sheets[0]["columns"]["observed"]["pieces"] + 1
    assert sheets[1]["moving"] > sheets[0]["moving"]
    assert spent[1] == spent[0]
    assert calculated["way"] == "calculated" and [(row["way"], row["truth"]) for row in calculated["rows"]] == [("calculated", None)]
    assert sheets[2]["columns"]["calculated"]["pieces"] == sheets[1]["columns"]["calculated"]["pieces"] + 1
    # A truth asked only by a step that failed was not asked; one not named at the start is none of the root's.
    assert never_asked["nothing_done"] and never_asked["rejected"]["why"].startswith("at truth:")
    assert "go 3" in never_asked["rejected"]["why"]
    assert not_named["nothing_done"] and not_named["rejected"]["why"].startswith("at truth:")
    assert "scorer" in not_named["rejected"]["why"]
    assert no_truth["nothing_done"] and no_truth["rejected"]["why"].startswith("at way:")
    assert '"truth"' in no_truth["rejected"]["why"]


FINAL = {
    **MEASURE,
    "name": "error_of_final",
    "meaning": "the error of the tokenizer handed in, on files the judge keeps",
    "quoted_from_task": "Build a tokenizer for the files in data/.",
}


def test_an_observed_row_entered_with_a_truth_that_names_two_measures_lands_in_the_observed_column_of_either_and_moves_it(root):
    both = {**SCORER, "measure": ["error_on_heldout", "error_of_final"]}
    root.run(
        [
            _naming(measures=(MEASURE, FINAL), truths=(both,)),
            _carry_out(SUBMITS_TO_FILE, truth="scorer"),
            _carry_out(READS_MEAN),
            _enter(3, [{"measure": "error_on_heldout", "value": 0.23}], truth="scorer"),
            _enter(3, [{"measure": "error_of_final", "value": 0.23}], truth="scorer"),
        ]
    )
    outcomes = root.outcomes()
    assert outcomes[0]["truths"] == [both]
    for go, name in ((4, "error_on_heldout"), (5, "error_of_final")):
        before, after = (_summary(outcomes[:count])["sheets"][name] for count in (go - 1, go))
        assert after["told_by"] == ["scorer"] and after["left_out"] == []
        assert after["columns"]["observed"]["pieces"] == before["columns"]["observed"]["pieces"] + 1, name
        assert after["moving"] > before["moving"], name


COUNTS_ABOVE = """python3 - <<'PY'
values = [1.5, 2.7, 3.1, 0.25]
first = values[:2]
print('mean of the first two:', round(sum(first) / len(first), 2))
print('count above 2.0:', sum(1 for value in values if value > 2.0), 'of', len(values))
PY"""
ECHOES_COUNT = "echo 'count above 2.0: 2 of 4'"


def test_an_enter_counts_a_small_count_a_script_worked_out_and_says_what_would_count_for_one_it_only_repeated(root):
    count = {"measure": "error_on_heldout", "test": "count_out_of", "count": 2, "tried": 4}
    root.run(
        [
            NAMED,
            _carry_out(COUNTS_ABOVE),
            _enter(2, [count, {"measure": "error_on_heldout", "value": 0.5}]),
            _carry_out(ECHOES_COUNT),
            _enter(4, [count]),
        ]
    )
    outcomes = root.outcomes()
    worked_out, repeated = outcomes[2], outcomes[4]

    assert "count above 2.0: 2 of 4" in outcomes[1]["output"]
    assert [(row["test"], row["sheet"]["value"]) for row in worked_out["rows"]] == [("count_out_of", 0.5)]
    [not_printed] = worked_out["written"]
    [only_repeated] = repeated["written"]
    assert repeated["rows"] == []
    for written in (not_printed, only_repeated):
        reasons = written["why"].split(". ")
        assert all(reason.rstrip(".").endswith(root_task.ENTER_AGAIN) for reason in reasons), written["why"]
    assert len(only_repeated["why"].split(". ")) == 2 and "stands whole" in only_repeated["why"]
    assert not_printed["why"].startswith("value 0.5: the command of go 2 did not print 0.5")


# -- evidence --------------------------------------------------------------------

PRINTED = [0.21, 0.18, 0.24, 0.2, 0.23, 6, 20]
PRINTS_SCORES = "python3 -c 'print(21/100, 18/100, 24/100, 2/10, 23/100); print(3*2, \"of\", 4*5)'"
ENTRIES = [
    {"measure": "error_on_heldout", "test": "scores_over_splits", "scores": [0.21, 0.18, 0.24, 0.2, 0.23]},
    {"measure": "error_on_heldout", "test": "scores_over_splits", "scores": [0.21, 0.18, 0.99]},
    {"measure": "error_on_heldout", "test": "count_out_of", "count": 6, "tried": 20},
    {"measure": "error_on_heldout", "test": "count_out_of", "count": 6, "tried": 21},
    {"measure": "error_on_heldout", "value": 0.2},
    {"measure": "error_on_heldout", "value": 0.5},
]


def _measured(entry):
    names = TESTS[entry.get("test", root_words.ONE_MEASUREMENT)][1]
    return [number for name in names for number in (entry[name] if isinstance(entry[name], list) else [entry[name]])]


def test_an_entry_becomes_a_row_holding_its_tests_sheet_only_when_every_measurement_was_printed(root):
    root.run([NAMED, _carry_out(PRINTS_SCORES), _enter(2, ENTRIES)])
    entered = root.outcomes()[2]

    rows = list(entered["rows"])
    for entry in ENTRIES:
        test = entry.get("test", root_words.ONE_MEASUREMENT)
        grader, names = TESTS[test].grader, TESTS[test].measures
        if all(number in PRINTED for number in _measured(entry)):
            row = rows.pop(0)
            sheet = grader(*(entry[name] for name in names))
            assert (row["test"], row["sheet"], row["value"]) == (test, sheet, sheet["value"])
            assert (row.get("lower"), row.get("upper")) == (sheet["lower"], sheet["upper"])
        else:
            assert any(written["test"] == test and _measured(written) == _measured(entry) for written in entered["written"])
    assert rows == []


# -- the library puts what fits in front of the root ---------------------------------


def _library(request):
    return {entry["name"]: entry for entry in _standing(request).get("library", [])}


PRINTS_FOLDS = "python3 -c 'for fold, score in enumerate([21, 18, 24, 20, 23], 1): print(\"fold\", fold, \"error\", score / 100)'"


def test_the_library_is_shown_from_what_the_root_holds_and_never_from_what_a_command_printed(root):
    single = {"measure": "error_on_heldout", "value": 0.21}
    again = {"measure": "error_on_heldout", "value": 0.18}
    model = root.run([NAMED, _carry_out(PRINTS_FOLDS), _enter(2, [single]), _enter(2, [again]), _carry_out("ls -la /"), NAMED, NAMED])
    outcomes = root.outcomes()
    facts = [root_view.library_facts(_summary(outcomes[:count])) for count in range(1, 7)]

    # Five fold lines printed and not entered bring nothing: no fact reads what a command printed.
    assert facts[1]["last_enter_singles"] == {}
    # An enter that adds a single measurement says how many the measure now holds; any later go that is no enter, none.
    assert facts[2]["last_enter_singles"] == {"error_on_heldout": 1} and facts[3]["last_enter_singles"] == {"error_on_heldout": 2}
    assert facts[4]["last_enter_singles"] == {} and facts[3]["used"] == ["single_measurement"]
    # A measure from 1.0 to 0.15 lies from 0 to 1, so it could be a share.
    assert all(fact["share_measures"] == ["error_on_heldout"] for fact in facts) and all(fact["last_report_unused"] == [] for fact in facts)
    # The view shows under "library" exactly the entries the library gives for the facts of what the root holds then.
    for count, asked in enumerate(model.asked[1:7], start=1):
        assert _standing(asked).get("library", []) == library_entries.relevant(facts[count - 1])


def test_a_report_whose_numbers_standing_together_were_not_taken_is_a_fact_of_the_go_after_its_run():
    written = [{"where": f"folds[{index}]", "value": 0.2 + index / 100, "why": "only written"} for index in range(4)]
    run = {"choice": "run", "commissioned": [{"child": "Counting", "request": {}, "taken": {"found": {}, "not_settled": {}, "needs": [], "rows": [], "written": written}}]}
    assert root_view.library_facts(_summary([NAMED, run]))["last_report_unused"] == [{"episode": "Counting", "numbers": 4}]
    assert root_view.library_facts(_summary([NAMED, run, {"choice": "read_task", "found": {}}]))["last_report_unused"] == []


def test_the_words_name_the_librarys_tests_by_hand_nowhere_and_give_each_the_names_of_its_measurements():
    # A test added to the library reaches the root through what it is shown, and through the line of the words
    # worked out from the library's table that gives each test the names its measurements go under, in their order;
    # no word is written for it by hand.
    by_hand = root_words.INSTRUCTIONS.replace(root_words.TEST_PARTS, "")
    newest = [name for name in TESTS if name not in by_hand]
    assert "average_of_repeats" in newest and "one_more_run" in newest
    assert '"library"' in root_words.INSTRUCTIONS
    for test, spec in TESTS.items():
        assert f'"{test}" takes ' + " then ".join(f'"{name}"' for name in spec.measures) in root_words.INSTRUCTIONS


# A command that works out and prints five scores and a count out of a number tried, and entries for them the model
# wrote in recorded runs with one measurement under a name its test does not take, each with the entry it meant, or
# None where the parts it gave can be put under the test's names more than one way.
NAMED_WRONGLY = {
    "out_of for tried": ({"test": "count_out_of", "count": 6, "out_of": 20, "meets_note": "6 of 20"}, {"count": 6, "tried": 20}),
    "found for count": ({"test": "count_out_of", "tried": 20, "found": 6}, {"count": 6, "tried": 20}),
    "repeats for values": ({"test": "average_of_repeats", "repeats": PRINTED[:5]}, {"values": PRINTED[:5]}),
    "a share and a count for a count out of a number tried": ({"test": "count_out_of", "value": 0.3, "tried_count": 20}, None),
    "both numbers as the count": ({"test": "count_out_of", "count": [6, 20]}, None),
}


@pytest.mark.parametrize(("given", "meant"), NAMED_WRONGLY.values(), ids=NAMED_WRONGLY)
def test_an_entry_with_a_measurement_under_another_name_is_refused_with_the_names_its_test_takes_and_written_under_them(root, given, meant):
    entry = {"measure": "error_on_heldout", **given}
    root.run([NAMED, _carry_out(PRINTS_SCORES), _enter(2, [entry])])
    refused = root.outcomes()[2]
    why = refused["rejected"]["why"]

    assert refused["nothing_done"]
    assert all(f'"{name}"' in why for name in TESTS[given["test"]].measures), why
    if meant is None:
        assert "Your entry under those names" not in why
        return
    written = json.loads(why.split("Your entry under those names: ", 1)[1])
    assert written == {"measure": "error_on_heldout", "test": given["test"], **meant}

    root.run([_enter(2, [written])], continued=True)
    [row] = root.outcomes()[3]["rows"]
    assert row["test"] == given["test"] and row["sheet"]["value"] is not None


# -- what the root is shown --------------------------------------------------------


def _standing(request):
    text = request.messages[-1]["content"]
    return json.loads(text.split("WHERE YOU STAND\n", 1)[1].split("\n\nTHE EPISODES YOU HAVE BUILT", 1)[0])


def _record(root):
    """The record the root's stop rule read, rebuilt from the run's own events: each go's outcome, its credit and the
    seconds it took, which the estimator counts a go by."""

    credits = {event["go"]: event for event in root.events("credit")}
    took = {event["go"]: event["seconds"] for event in root.events("go") if event.get("seconds") is not None}
    return [
        {
            "go": number,
            "credit_before": credits[number]["credit_before"],
            "credit_after": credits[number]["credit_after"],
            "outcome": outcome,
            **({"seconds": took[number]} if number in took else {}),
        }
        for number, outcome in enumerate(root.outcomes(), start=1)
    ]


def test_the_forecast_shown_is_the_estimators_fit_of_the_stop_rules_record_as_of_the_start_of_the_go(root):
    model = root.run(
        [
            NAMED,
            _carry_out(PRINTS_SCORES),
            _enter(2, ENTRIES[:1]),
            _enter(2, ENTRIES[2:3], way="simulated"),
            NOTHING_PRINTED,
            NOTHING_PRINTED,
        ],
        clock_readings=[1000.0, 1010.0, 1600.0, 1700.0, 2500.0, 2600.0],
    )
    record, fits = _record(root), {event["go"]: event["fit"] for event in root.events("fit")}

    for go in range(2, len(record) + 1):
        shown, at = _standing(model.asked[go - 1]), record[go - 1]["outcome"]["at"]
        fitted = yield_estimator.fit(root_view.as_of_now(record[: go - 1], at), dict(yield_estimator.SETTINGS))
        assert shown["elapsed"] == at and shown["time_left"] == fitted["time_left"] == TIME["amount"] - at
        # Each way is the estimator's own line; with no Episode built, running one cannot be chosen yet, and says so
        # in place of an expectation.
        for way, standing in shown["ways"].items():
            line = root_view._way_shown(fitted["ways"][way])
            if way == yield_estimator.CHILD:
                line = {**{part: value for part, value in line.items() if part != "one_more"}, "cannot_yet": standing["cannot_yet"]}
                assert standing["cannot_yet"] == root_view.NO_EPISODE_BUILT, way
            assert standing == {**line, "seconds": standing["seconds"]}, way
        # Only the time differs from what the stop rule read after the last go: the ways' forecasts of gain do not,
        # and what each measure's sheet says the stop reads is what the stop rule read, its seconds included.
        for way, forecast in fits[go - 1]["ways"].items():
            assert fitted["ways"][way]["expected_gain"] == forecast["expected_gain"]
        for name, line in fits[go - 1]["measures"].items():
            assert line["known"] and shown["sheets"][name]["stop_reads"] == root_view._stop_said(line)
    assert fits[len(model.asked) - 1]["fitted"]


# -- a whole run, go by go ------------------------------------------------------------

START = 1000.0
SCORES = [0.21, 0.18, 0.24, 0.2, 0.23]
MORE_SCORES = [0.19, 0.17, 0.2, 0.18, 0.21]
# Each go of the run with the seconds from the start of the first go to its start. A calculation is entered through
# scores_over_splits, a truth step is entered (observed), a simulation is entered, time passes with steps that ask
# nothing, and the last truth step is taken with little time left.
WHOLE_RUN = [
    (NAMED, 0.0),
    (_carry_out("python3 -c 'print(21/100, 18/100, 24/100, 2/10, 23/100)'"), 10.0),
    (_enter(2, [{"measure": "error_on_heldout", "test": "scores_over_splits", "scores": SCORES}]), 600.0),
    (_carry_out(PRINTS, truth="scorer"), 700.0),
    (_enter(4, [{"measure": "error_on_heldout", "value": 0.23}]), 1300.0),
    (_carry_out("python3 -c 'print(19/100)'"), 1400.0),
    (_enter(6, [{"measure": "error_on_heldout", "value": 0.19}], way="simulated"), 2000.0),
    (_carry_out("python3 -c 'print(19/100, 17/100, 2/10, 18/100, 21/100)'"), 2100.0),
    (_enter(8, [{"measure": "error_on_heldout", "test": "scores_over_splits", "scores": MORE_SCORES}]), 2700.0),
    (_carry_out("true"), 3000.0),
    (_carry_out("true"), 4500.0),
    (_carry_out("true"), 5500.0),
    (_carry_out("true"), 6000.0),
    (_carry_out("python3 -c 'print(2/10)'", truth="scorer"), 6100.0),
    (_enter(14, [{"measure": "error_on_heldout", "value": 0.2}]), 6200.0),
    (NOTHING_PRINTED, 6300.0),
    (NOTHING_PRINTED, 6400.0),
    (NOTHING_PRINTED, 6500.0),
]
# The goes where only time passes: nothing in them is an enter or a run.
ONLY_TIME = range(10, 15)


def test_a_whole_run_puts_evidence_in_its_column_and_prices_a_scarce_use_by_the_time_left(root):
    model = root.run([choice for choice, _ in WHOLE_RUN], clock_readings=[START + at for _, at in WHOLE_RUN])
    outcomes = root.outcomes()
    assert [outcome["at"] for outcome in outcomes] == [at for _, at in WHOLE_RUN]
    sheets = [_summary(outcomes[:count])["sheets"]["error_on_heldout"] for count in range(1, len(outcomes) + 1)]

    for go, outcome in enumerate(outcomes[1:], start=2):
        before, after = sheets[go - 2], sheets[go - 1]
        if outcome.get("choice") == "enter":
            # The step that asked the truth is observed, whatever the enter said; every row stands in its way's column.
            assert outcome["way"] == ("observed" if outcomes[outcome["from_go"] - 1]["truth"] else outcome.get("way"))
            assert outcome["rows"] and all(row["way"] == outcome["way"] for row in outcome["rows"])
            for way, column in after["columns"].items():
                gained = column["pieces"] - before["columns"][way]["pieces"]
                assert gained == (len(outcome["rows"]) if way == outcome["way"] else 0), (go, way)
            if outcome["way"] == "simulated":
                assert after["moving"] == before["moving"]
        # The gap is there once both the task's truth and a number the run worked out are.
        observed, worked_out = after["columns"]["observed"]["latest"], after["columns"]["calculated"]["latest"]
        if observed and worked_out:
            assert after["gap"] == pytest.approx(observed["value"] - worked_out["value"])
        else:
            assert after["gap"] is None
    assert sheets[-1]["columns"]["calculated"]["latest"]["value"] == pytest.approx(sum(MORE_SCORES) / len(MORE_SCORES))

    shown = {go: _standing(request) for go, request in enumerate(model.asked, start=1)}
    scarce = {go: shown[go]["ways"]["observed"]["one_more"] for go in ONLY_TIME}
    costs = [scarce[go]["cost"] for go in ONLY_TIME]
    for go in ONLY_TIME:
        spare = shown[go]["time_left"] - scarce[go]["uses_left"] * scarce[go]["seconds_per_use"]
        # A scarce use costs nothing exactly when there is no time to spare; a use of a free way then costs something.
        assert (scarce[go]["cost"] == 0.0) == (spare <= 0.0), go
        assert (shown[go]["ways"]["calculated"]["one_more"]["cost"] > 0.0) == (spare <= 0.0), go
    # As time runs out with nothing else changing, a scarce use costs less, down to nothing.
    assert costs[0] > 0.0 and costs[-1] == 0.0
    assert all(later < earlier for earlier, later in zip(costs, costs[1:]) if earlier > 0.0)
    assert outcomes[13]["spent"] == 1 and outcomes[14]["way"] == "observed"

    # In this run the root is not stopped while the scarce way is open with a use left: the way is still worth choosing.
    stops = {event["go"]: event["stop"] for event in root.events("stop")}
    for go, fitted in ((event["go"], event["fit"]) for event in root.events("fit")):
        observed = fitted["ways"]["observed"]
        if observed["uses_left"] and fitted["time_left"] and go in stops:
            assert observed["open"] and not stops[go], go
    assert stops[len(outcomes)] is False and _summary(outcomes)["ways"]["observed"]["uses_left"] == 1


# -- the words ---------------------------------------------------------------------


def test_the_words_name_every_part_of_every_form():
    parts = {
        *root_admit.MEASURE_TEXTS,
        *root_admit.MEASURE_NUMBERS,
        "better",
        *root_admit.LIMIT_PARTS,
        *root_admit.TRUTH_PARTS,
        "measures",
        "limits",
        "truths",
        "from_go",
        "way",
        "entries",
        "test",
        "spends",
        "truth",
        *root_words.WAYS,
        *root_admit.ADMIT,
        # The library's tests are not listed in the words: each is shown, with its own form, when it fits.
        "library",
        "fits_when",
        "shown_because",
        *root_admit.ITEM_PARTS,
        *root_words.ITEM_KINDS,
        "items",
        "noted",
        "not_noted",
        "tried",
        "uses",
        "situation",
        "situation_sheet",
        "noting_one_more_adds",
        "trying_one_adds",
        "built_around",
        "go",
        "certainty",
        "graded_by",
        "measures_held",
        "held",
        "most",
        "goes",
        "task_scores",
        "episodes",
        "saved_in",
        "by_hand",
        "since_credit_rose",
        "forecasts",
        "needs",
        "seen_in_left_out",
        "elapsed",
        "time_left",
        "one_more",
        "expected_gain",
        "cost",
        "gap",
        "columns",
        "pieces",
        "knowing",
        "moving",
        "latest",
        "a_new_piece_adds",
        "told_by",
        "stands_at",
        "established",
        "fulfilled",
        "lacking",
        "stop_reads",
        "uses_that_fit",
        "not_tried",
        "closed",
        "added_to_established",
        "meets",
        "requirements",
        *root_admit.MEETS_WORDS,
    }
    for part in parts:
        assert f'"{part}"' in root_words.INSTRUCTIONS, part
    # A truth's measure is one name or a list of names, and the words show both.
    assert root_words.TRUTH_FORM in root_words.INSTRUCTIONS and '"measure": [' in root_words.INSTRUCTIONS
    for part, names in root_words.READ_PARTS.items():
        for name in (part, *names):
            assert f'"{name}"' in root_words.READ_TASK_INSTRUCTIONS, name


# -- the situation: noting what the task provides -------------------------------------------------------------------

COUNTER = {
    "name": "counter",
    "kind": "tool",
    "what": "counts the words of a file",
    "how": "wc -w <file>",
    "mark": "wc -w",
    "quoted_from_task": COUNTS,
    "seen_in": None,
    "spends": None,
}
LISTS_CASES = "printf 'cases: %s\\n' data/cases.csv"
CASES = {
    "name": "cases",
    "kind": "data",
    "what": "the file of cases",
    "how": "data/cases.csv",
    "mark": "data/cases.csv",
    "quoted_from_task": None,
    "seen_in": {"go": 2, "text": "cases: data/cases.csv"},
    "spends": None,
}
SCORER_TOOL = {**COUNTER, "name": "scoring", "what": "submits to the scorer", "how": "python3 submit.py", "mark": "submit.py", "spends": "submissions"}
# Each item that breaks the form, with words its refusal holds.
BROKEN_ITEMS = [
    ({**COUNTER, "name": "counter_again", "kind": "a tool"}, '"kind"'),
    ({**COUNTER, "name": "no_mark", "mark": "wc -l"}, '"mark"'),
    ({**COUNTER, "name": "from_nowhere", "quoted_from_task": "A counter is provided."}, "not in the task statement"),
    ({**COUNTER, "name": "from_nothing", "quoted_from_task": None}, "where it comes from"),
    ({**CASES, "name": "not_a_go", "seen_in": {"go": 9, "text": "cases"}}, "seen_in.go"),
    ({**CASES, "name": "not_printed", "seen_in": {"go": 2, "text": "cases: data/other.csv"}}, "did not print"),
    ({**CASES, "name": "its_own_text", "seen_in": {"go": 2, "text": "data/cases.csv"}}, "stand in the command"),
    ({**COUNTER, "name": "spends_nothing_named", "spends": "tokens"}, '"spends"'),
]


def _note(*items):
    return {"choice": "note", "items": list(items)}


def _as_given(item):
    """An item as the model gave it: its "seen_in" without what code added from that go's record."""

    seen = item["seen_in"]
    return {**item, "seen_in": None if seen is None else {part: seen[part] for part in ("go", "text")}}


def test_a_quoted_and_a_seen_item_are_taken_each_broken_item_is_refused_with_why_and_a_name_noted_again_changes_nothing(root):
    root.run([NAMED, _carry_out(LISTS_CASES), _note(COUNTER, CASES, *(item for item, _ in BROKEN_ITEMS)), _note({**COUNTER, "what": "another"})])
    outcomes = root.outcomes()
    noted, again = outcomes[2], outcomes[3]

    assert [_as_given(item) for item in noted["noted"]] == [COUNTER, CASES]
    assert [each["name"] for each in noted["not_noted"]] == [item["name"] for item, _ in BROKEN_ITEMS]
    for each, (_, words) in zip(noted["not_noted"], BROKEN_ITEMS):
        assert words in each["why"], each
    # A note none of whose items can be taken did nothing, and what was noted stands as first noted.
    assert again["nothing_done"] and "already in your situation" in again["rejected"]["why"]
    assert [item["what"] for item in _summary(outcomes)["situation"]] == [COUNTER["what"], CASES["what"]]


def test_an_item_whose_words_from_the_statement_are_found_is_taken_on_them_and_a_wrong_seen_in_is_left_out_with_why(root):
    # The real run's root gave the statement's own words and, beside them, a "seen_in" holding the command it typed.
    typed = {**COUNTER, "seen_in": {"go": 2, "text": "data/cases.csv"}}
    only_typed = {**CASES, "name": "typed_only", "seen_in": {"go": 2, "text": "data/cases.csv"}}
    root.run([NAMED, _carry_out(LISTS_CASES), _note(typed, only_typed)])
    sussed = root.outcomes()[2]

    assert [item["name"] for item in sussed["noted"]] == [COUNTER["name"]] and sussed["noted"][0]["seen_in"] is None
    [left] = sussed[root_admit.SEEN_LEFT_OUT]
    assert left["name"] == COUNTER["name"] and "stand in the command" in left["why"]
    # An item that gives only a "seen_in" that does not hold is refused as before.
    assert [each["name"] for each in sussed["not_noted"]] == ["typed_only"] and "stand in the command" in sussed["not_noted"][0]["why"]


def test_a_design_whose_needs_cannot_be_used_does_nothing_and_says_why(root):
    base = {"choice": "design", "name": "Counting", "settle": "s", "known": "k"}
    wrong = [
        ([], "at least one need"),
        ([{"name": "x", "what": "w", "for": "f", "measure": "speed"}], "one of the measures"),
        ([{"name": "x", "what": "w", "for": "f"}] * 2, "is taken"),
        ([{"name": "given", "what": "w", "for": "f"}], "is taken"),
    ]
    root.run([NAMED, *({**base, "needs": needs} for needs, _ in wrong)])
    for outcome, (_, words) in zip(root.outcomes()[1:], wrong, strict=True):
        assert outcome["nothing_done"] and words in outcome["rejected"]["why"], outcome


def test_a_note_and_a_first_use_are_attempts_of_the_situation_and_any_other_command_is_not(root):
    root.run([NAMED, _note(COUNTER), _carry_out("ls"), _carry_out("wc -w /dev/null"), _carry_out("wc -w /dev/null")])
    outcomes = root.outcomes()
    ways = [yield_estimator.way_of(outcome) for outcome in outcomes]

    assert ways == [None, yield_estimator.SITUATION, None, yield_estimator.SITUATION, None]
    assert outcomes[3][yield_estimator.FIRST_USE_OF] == ["counter"] and yield_estimator.FIRST_USE_OF not in outcomes[4]
    [counter] = _summary(outcomes)["situation"]
    assert (counter["tried"], counter["uses"]) == ([4, 5], 2)
    # Noting paid and the first use paid, and the second use paid nothing.
    credits = [event["credit_after"] for event in root.events("credit")]
    assert credits[1] > credits[0] and credits[3] > credits[2] and credits[4] == credits[3]


def test_what_a_design_would_pass_in_reaches_the_designing_episode_as_given_and_one_not_an_object_is_refused_in_words(root):
    design = {
        "choice": "design",
        "name": "Counting",
        "settle": "How many words the files in data/ hold.",
        "needs": [{"name": "count", "what": "the count", "for": "to weigh it"}],
        "known": "the files are in data/",
    }
    passed = {"folder": "data/check", "sample": 3}
    root.run([NAMED, {**design, PASS_IN: "data/check"}, {**design, PASS_IN: passed}])
    outcomes = root.outcomes()

    assert outcomes[1]["nothing_done"] and PASS_IN in outcomes[1]["rejected"]["why"] and "object" in outcomes[1]["rejected"]["why"]
    [commission] = [event for event in root.events("commission") if event["go"] == 3]
    request = commission["commission"][0]["request"]
    summary = internal_summary({"task": TASK}, outcomes[:2])
    message = msg_to_child(DESIGN_CHILD, summary, request)
    assert message["given"][PASS_IN] == passed
    # Without it, the message is the same but for that piece.
    without = msg_to_child(DESIGN_CHILD, summary, {piece: value for piece, value in request.items() if piece != PASS_IN})
    assert without == {**message, "given": {piece: value for piece, value in message["given"].items() if piece != PASS_IN}}


def test_a_design_built_around_two_items_hands_both_to_the_designing_episode_with_the_time(root):
    design = {
        "choice": "design",
        "name": "Counting",
        "settle": "How many words the files in data/ hold.",
        "needs": [{"name": "count", "what": "the count", "for": "to weigh it"}],
        "known": "the files are in data/",
        "built_around": ["cases", "counter"],
    }
    root.run([NAMED, _carry_out(LISTS_CASES), _note(COUNTER, CASES), design], clock_readings=[1000.0, 1010.0, 1020.0, 1065.0])
    outcomes = root.outcomes()
    [commission] = [event for event in root.events("commission") if event["go"] == 4]
    request = commission["commission"][0]["request"]
    message = msg_to_child(DESIGN_CHILD, internal_summary({"task": TASK}, outcomes[:3]), request)

    assert [{part: item[part] for part in SITUATION_PARTS} for item in message["given"]["situation"]] == [
        {part: item[part] for part in SITUATION_PARTS} for item in (COUNTER, CASES)
    ]
    assert message["given"]["time"] == {"allowed": TIME["amount"], "elapsed": 65.0}
    assert "built_around" not in message["given"]


def test_an_item_seen_in_a_command_keeps_that_command_and_its_kept_output_and_both_go_with_it_wherever_it_is_handed(root):
    design = {
        "choice": "design",
        "name": "Counting",
        "settle": "How many words the files in data/ hold.",
        "needs": [{"name": "count", "what": "the count", "for": "to weigh it"}],
        "known": "the files are in data/",
        "built_around": ["cases", "counter"],
    }
    model = root.run([NAMED, _carry_out(LISTS_CASES), _note(COUNTER, CASES), design])
    outcomes = root.outcomes()
    listed = outcomes[1]
    counter, cases = outcomes[2]["noted"]

    # Code adds to a "seen_in" that holds the command of its go and the file that keeps that go's whole output.
    seen = cases["seen_in"]
    assert {part: seen[part] for part in ("go", "text")} == CASES["seen_in"]
    assert (seen["command"], seen["file"], seen["chars"]) == (listed["command"], listed["saved"]["path"], listed["saved"]["chars"])
    assert Path(seen["file"]).read_text() == listed["output"] and seen["chars"] == len(listed["output"])
    # An item taken on the statement's words holds neither.
    assert counter == COUNTER

    # The root is shown where it saw the item, and nothing of that for the item it took on the statement's words.
    shown = {item["name"]: item for item in _standing(model.asked[3])["situation"]}
    assert shown["cases"]["seen_in"] == {part: seen[part] for part in ("go", "command", "file", "chars")}
    assert "seen_in" not in shown["counter"]

    # The designing Episode is handed the command, the file and its size, and the words, with no go of the root's.
    request = root.events("commission")[0]["commission"][0]["request"]
    message = msg_to_child(DESIGN_CHILD, internal_summary({"task": TASK}, outcomes[:3]), request)
    handed = {item["name"]: item for item in message["given"]["situation"]}
    assert handed["cases"]["seen_in"] == {part: seen[part] for part in ("command", "file", "chars", "text")}
    assert handed["counter"] == {part: COUNTER[part] for part in SITUATION_PARTS}

    # The designing Episode keeps it, and an item without it comes out as before.
    kept = {item["name"]: item for item in design_read(message)["situation"]}
    assert kept["cases"]["seen_in"] == handed["cases"]["seen_in"]
    assert kept["counter"] == {part: str(COUNTER[part]) for part in SITUATION_PARTS}

    # Every run of the Episode built is handed the same items.
    built = {"found": {"episode": "Counting"}, "not_settled": {}, "needs": []}
    designed = {"choice": "design", "commissioned": [{"child": DESIGN_CHILD, "request": request, "taken": built}]}
    run_message = msg_to_child("Counting", internal_summary({"task": TASK}, [*outcomes[:3], designed]), {"settle": "s", "for": "f", "given": {}})
    assert run_message["given"]["situation"] == message["given"]["situation"]


def test_a_design_built_around_an_item_that_spends_a_limit_is_refused(root):
    design = {"choice": "design", "name": "Submitter", "settle": "s", "needs": [{"name": "p", "what": "p", "for": "p"}], "known": "k", "built_around": ["scoring"]}
    root.run([NAMED, _note(SCORER_TOOL), design])
    refused = root.outcomes()[2]

    assert refused["nothing_done"] and refused["rejected"]["why"].startswith("at built_around:")
    assert "yours to take" in refused["rejected"]["why"]
    assert root.events("commission") == []


# -- every output is kept whole where a later command reads it -----------------------------------------------------


def test_an_output_stays_shown_while_other_things_are_done_and_its_line_names_its_file(root):
    # Long enough not to stand in its entry's own line, as a short output does.
    prints = "python3 -c 'for i in range(80): print(\"line\", i * 7)'"
    model = root.run([NAMED, _carry_out(prints), *[_carry_out("true")] * 4, NOTHING_PRINTED])
    outcomes = root.outcomes()
    later = _standing(model.asked[6])
    saved = outcomes[1]["saved"]

    # Four commands later, what go 2 printed is still shown, since "true" four times is one other thing tried; its
    # line names where its whole output is and its size.
    assert [step["go"] for step in later["carried_out"]] == [2, 6] and "line 553" in json.dumps(later["carried_out"][0])
    [line] = [line for line in later["tried"] if line.startswith(f"- {prints!r}:")]
    assert f"printed {saved['chars']} characters, kept whole in {Path(saved['path']).name}" in line
    assert [line for line in later["tried"] if line.startswith("- 'true':")] == ["- 'true': 4 times (goes 3, 4, 5, 6); printed nothing; added nothing"]
    assert Path(later["saved_in"]) / Path(saved["path"]).name == Path(saved["path"])
    assert Path(saved["path"]).read_text() == outcomes[1]["output"] and saved["chars"] == len(outcomes[1]["output"])
    assert "look_back" not in root_admit.ADMIT and "look_back" not in root_words.INSTRUCTIONS
