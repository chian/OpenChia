"""The designing Episode's prebuilt tests and its try: they run by themselves, are kept by file, and are its credit.

Its goes are made as ``test_design_child`` makes them, with the real file tools, the real tests and a scripted model
service. A try's commission is carried out as the runner carries it out: the commission taken off the outcome and,
for the run the test hands it (its goes in the runner's shape, its report), what the designing Episode's own
read_from_child takes put under "commissioned".

The contracts: after a write that changes the folder the outcome holds the tests and the edit's own test; a change
to one file makes again only the tests that file triggers and keeps the rest; a try of a folder that loads returns a
commission carrying the failsafe bound its choice set (the real go of each new version is code's, with no bound), a
try without a bound is refused in words saying it sets its own, and a try of a folder that does not load does nothing
and says why; a run the bound ended is read and shown as ended by that bound, one its own stop rule ended as ended by
it; after a real run comes back the credit is higher when that run's share is higher, and a design never
tried scores below the same design tried with a good run; the yield estimator's most is the scoring sheet's with
every column full; a real share belongs to the version that ran, and a change after it makes a version that has
none; the report offers the tests and the root's view of a built Episode shows the level shares and
the real run's lines; and the designing Episode's own answer form requires, for each choice, what its check
requires, as its scripted goes show.
"""

from __future__ import annotations

import asyncio
import copy
import json

import pytest

from gpal.episodic_workflow.episode_support import folder_tests
from gpal.episodic_workflow.root.messages.read_from_child import design_held
from gpal.episodic_workflow.episode_support import scripted_goes as scripting
from gpal.episodic_workflow.episode_support.episode_folder_checks_messages import COLUMN
from gpal.episodic_workflow.episode_support.episode_graders import ELEMENTS, MEASURED_COLUMNS
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from gpal.episodic_workflow.root import task_view as root_view
from gpal.episodic_workflow.root.design_child import task as design_task
from gpal.episodic_workflow.root.design_child.credit import checks_of, scoring
from gpal.episodic_workflow.root.design_child.versions import VERSIONS, WORKING, standings
from gpal.episodic_workflow.root.design_child.yield_estimator import ACTIONS, most
from gpal.episodic_workflow.root.messages.msg_to_child import DESIGN_ASKED
from episode_runtime.episode_folder import loaded
from episode_runtime.episode_folder_messages import report_problems
from gpal.episodic_workflow.root.design_child.messages.internal_summary_parts import OPEN, WHOLE, part_of
from tests.gpal.test_design_child import (  # noqa: F401
    ALL_MET,
    DESIGN_CHILD_FOLDER,
    TINY,
    _message,
    _opened_in_turn,
    _plain,
    _write,
    design,
    designing,
)
from tests.gpal.test_design_child_steps import TAKES_THE_ROOTS_MESSAGE

# TINY taking the message the root's own code builds, so its scripted goes and its real run are made of it.
SOUND = {**TINY, "messages/read_from_parent.py": TAKES_THE_ROOTS_MESSAGE}
TRY = {"choice": "try", "bound": {"goes": 1}, "why": "to see what its model answers on its first go"}
ASK, RUN = (f"{tool.__module__}.{tool.__qualname__}" for tool in (ask_model, run_command))


class Children:
    """What a run hands a go of its children: the folder where it may write child Episode folders."""

    def __init__(self, folder):
        self.folder = folder / "children"
        self.folder.mkdir(exist_ok=True)

    def names(self):
        return []


def _good_run():
    """One real go of SOUND that ran its command and gained, and the report it sent."""

    calls = [
        {"call": 1, "tool": "ask_model", "library": ASK, "arguments": {}, "returned": {"command": "cat tok/errors.txt"}},
        {"call": 2, "tool": "run_command", "library": RUN, "arguments": {"command": "cat tok/errors.txt"},
         "returned": {"command": "cat tok/errors.txt", "exit_code": 0, "output": "error 0.142\n"}},
    ]
    go = {"go": 1, "outcome": {"output": "error 0.142\n", "nothing_done": False}, "calls": calls, "seconds": 2.0,
          "credit_before": 0.0, "credit_after": 1.0, "fit": None, "stop": False}
    return [go], {"found": {"errors": ["error 0.142\n"]}, "not_settled": {}, "needs": []}


def _bad_run():
    """One real go of SOUND whose model's answer its check refused: no step, no gain."""

    calls = [{"call": 1, "tool": "ask_model", "library": ASK, "arguments": {}, "raised": "Rejection: no command"}]
    go = {"go": 1, "outcome": {"nothing_done": True, "why": "no command"}, "calls": calls, "seconds": 2.0,
          "credit_before": 0.0, "credit_after": 0.0, "fit": None, "stop": False}
    return [go], {"found": {"errors": []}, "not_settled": {}, "needs": []}


def _try(designing, children, run=None, choice=TRY):
    """A try go, its commission carried out on ``run`` (goes, report) as the runner carries it out; the outcome as
    the go returned it, and as it is recorded."""

    designing.service.choices.append(choice)
    before = designing.credit()
    returned = _plain(asyncio.run(designing.design.parts["task"].go(designing.summary(), designing.tools, children)))
    recorded = {key: value for key, value in returned.items() if key != "commission"}
    if "commission" in returned:
        [entry] = returned["commission"]
        goes, report = run
        reader = designing.design.parts["read_from_child"].read_from_child
        taken = reader(entry["child"], copy.deepcopy(report), designing.summary(), copy.deepcopy(goes))
        # As the runner says it: "ended_by" only when the bound the commission gave ended the run.
        bounded = {"ended_by": taken["ended_by"]} if taken["ended_by"] != "yield_stop" else {}
        recorded["commissioned"] = [{"child": entry["child"], "request": entry["request"], "taken": _plain(taken), **bounded}]
    designing.outcomes.append(recorded)
    designing.record.append({"go": len(designing.record) + 1, "credit_before": before, "credit_after": designing.credit(), "outcome": recorded})
    return returned, recorded


def _made(outcome):
    return {name for name, entry in outcome["tests"]["results"].items() if entry["made"]}


def test_after_a_write_that_changes_the_folder_the_outcome_holds_the_tests_and_the_edits_own_test(designing):
    outcome = designing.write_all(SOUND, ALL_MET)

    assert outcome["did"] == "write" and outcome["tested"] is not None and "clean" in outcome["tested"]
    tests = outcome["tests"]
    assert set(tests["results"]) == {name for name, test in folder_tests.TESTS.items() if test["level"] != "real"}
    assert set(tests["levels"]) == {"static", "scripted", folder_tests.CRITERIA}
    # Its levels are columns of the credit, as the scoring sheet holds them.
    assert all(outcome["scoring"]["columns"][level] == (share or 0.0) for level, share in tests["levels"].items())
    assert designing.credit() == outcome["scoring"]["credit"]
    # A write that changes nothing makes no test.
    unchanged = designing.go(_write("goal.py", SOUND["goal.py"]), ALL_MET)
    assert unchanged["nothing_done"] is True and "tests" not in unchanged


def test_a_change_to_one_file_makes_again_only_what_that_file_triggers_and_keeps_the_rest(designing):
    before = designing.write_all(SOUND, ALL_MET)
    after = designing.go(_write("goal.py", SOUND["goal.py"] + "# again\n"), ALL_MET)

    triggered = {name for name, test in folder_tests.TESTS.items() if test["level"] != "real" and ("*" in test["reads"] or "goal.py" in test["reads"])}
    made_before = {name for name, entry in before["tests"]["results"].items() if entry["made"] or entry["kept"]}
    assert triggered and triggered & made_before <= _made(after)
    # A triggered test that could not be made of this folder before the change is made again, not kept, and says
    # again what it needs or why it could not be made.
    for name in triggered - made_before:
        entry = after["tests"]["results"][name]
        assert not entry["kept"] and (entry["made"] or entry["needs"] or entry.get("why")), name
    for name in made_before - triggered:
        entry = after["tests"]["results"][name]
        assert entry["kept"] is True and entry["share"] == before["tests"]["results"][name]["share"], name


def test_a_try_of_a_folder_that_loads_carries_the_bound_its_choice_set_and_keeps_the_run_as_its_designer_is_shown_it(designing, tmp_path):
    designing.write_all(SOUND, ALL_MET)
    children = Children(tmp_path)
    in_seconds = {**TRY, "bound": {"seconds": 900}, "why": "to see whether its goes learn"}

    first, recorded = _try(designing, children, _good_run())
    second, _ = _try(designing, children, _good_run(), in_seconds)

    # The commission carries the bound the choice set, whatever it is, and the outcome says it and why.
    [entry] = first["commission"]
    assert entry == {"child": designing.folder.name, "request": {}, **TRY["bound"]}
    assert second["commission"] == [{"child": designing.folder.name, "request": {}, **in_seconds["bound"]}]
    assert (first["bound"], first["why"]) == (TRY["bound"], TRY["why"]) and second["bound"] == in_seconds["bound"]
    # The folder tried is the folder as it stands, copied where the runner finds a child of this Episode.
    assert (children.folder / designing.folder.name / "task.py").read_text() == SOUND["task.py"]
    assert recorded["did"] == "try" and "try" in ACTIONS
    # What is kept of the run is the tests' reading, how many goes, the seconds and how it ended, and the go as its
    # designer is shown it, which holds the command the run really ran: never the record of its goes.
    taken = recorded["commissioned"][0]["taken"]
    assert taken["goes"] == 1 and taken["ended_by"] == "goes_given" and set(taken["levels"]) == {"real"}
    goes, _ = _good_run()
    [ran] = [call["arguments"]["command"] for call in goes[0]["calls"] if call["library"] == RUN]
    assert ran in taken["shown"] and '"calls"' not in json.dumps(taken)


@pytest.mark.parametrize(
    "choice",
    [
        {"choice": "try"},
        {"choice": "try", "why": "to see one go"},
        {"choice": "try", "bound": {}, "why": "to see one go"},
        {"choice": "try", "bound": {"goes": 0}, "why": "to see one go"},
        {"choice": "try", "bound": {"seconds": -5}, "why": "to see one go"},
        {"choice": "try", "bound": {"goes": 1}},
    ],
)
def test_a_try_without_a_bound_it_set_and_why_is_refused_in_words_saying_it_sets_its_own(designing, tmp_path, choice):
    designing.write_all(SOUND, ALL_MET)
    children = Children(tmp_path)

    returned, recorded = _try(designing, children, None, choice)

    assert "commission" not in returned and recorded["did"] == "nothing" and recorded["nothing_done"] is True
    why = recorded["rejected"]["why"]
    assert "sets its own failsafe bound" in why and "goes" in why and "seconds" in why and "what it is checking" in why


def _ended_by_own_rule():
    """The good run with its last go one its own stop rule said stop at."""

    goes, report = _good_run()
    goes[-1]["stop"] = True
    return goes, report


def _tried_line(designing) -> str:
    """The line of what was tried that the latest try stands on, as the next go is shown it."""

    designing.go({"choice": "read", "file": "task.py"}, ALL_MET)
    return next(line for line in designing.shown().splitlines() if line.startswith("- try"))


def test_a_try_is_shown_ended_by_its_bound_or_by_its_own_stop_rule_as_the_run_ended(designing, tmp_path):
    designing.write_all(SOUND, ALL_MET)
    children = Children(tmp_path)

    _, at_bound = _try(designing, children, _good_run())
    tried = _tried_line(designing)
    _, own = _try(designing, children, _ended_by_own_rule(), {**TRY, "bound": {"goes": 5}})
    stopped = _tried_line(designing)

    assert at_bound["commissioned"][0]["taken"]["ended_by"] == "goes_given"
    assert at_bound["commissioned"][0]["ended_by"] == "goes_given"
    assert f"bounded at 1 go ({TRY['why']}); the run made 1 goes and ended at the bound in goes the try set" in tried
    assert own["commissioned"][0]["taken"]["ended_by"] == "yield_stop" and "ended_by" not in own["commissioned"][0]
    assert "bounded at 5 goes" in stopped and "the run made 1 goes and ended by its own stop rule" in stopped


def test_a_try_of_a_folder_that_does_not_load_does_nothing_and_says_why(designing, tmp_path):
    designing.write_all({**SOUND, "credit.py": "def credit(summary)\n    return 0.0\n"}, ALL_MET)

    returned, recorded = _try(designing, Children(tmp_path))

    assert "commission" not in returned and returned["nothing_done"] is True
    assert "does not load" in returned["not_tried"] and "credit.py" in returned["not_tried"]
    assert designing.summary()["real_run"] is None


@pytest.fixture
def tried(designing, tmp_path):
    """SOUND written, then tried: the credit before the try and after it, for a good run and for a bad one."""

    designing.write_all(SOUND, ALL_MET)
    before = copy.deepcopy((designing.outcomes, designing.record))
    after = {}
    for name, run in (("good", _good_run()), ("bad", _bad_run())):
        designing.outcomes, designing.record = copy.deepcopy(before)
        _try(designing, Children(tmp_path), run)
        after[name] = (designing.summary(), designing.credit())
    return before[1][-1]["credit_after"], after


def test_a_better_real_run_gives_more_credit_and_a_design_never_tried_scores_below_one_tried_well(tried):
    never_tried, after = tried
    (good, good_credit), (bad, bad_credit) = after["good"], after["bad"]

    assert good["levels"]["real"] > bad["levels"]["real"]
    assert good_credit > bad_credit
    assert never_tried < good_credit
    assert good["scoring"]["columns"]["real"] == good["levels"]["real"]


def test_the_real_share_stays_with_the_version_that_ran_and_the_model_is_shown_what_the_run_found(designing, tmp_path):
    designing.write_all(SOUND, ALL_MET)
    _try(designing, Children(tmp_path), _bad_run())
    go = len(designing.outcomes)
    tried = designing.summary()[WORKING]
    real = designing.summary()["levels"]["real"]
    # A change, which names the folder as a whole to show next, where the latest real run stands.
    designing.go({**_write("goal.py", SOUND["goal.py"] + "# again\n"), OPEN: WHOLE}, ALL_MET)
    designing.go({"choice": "read", "file": "task.py"}, ALL_MET)

    summary = designing.summary()
    # The real share is the tried version's own; the version the change made has never run.
    assert real is not None and standings(summary[VERSIONS], summary["given"])[tried]["levels"]["real"] == real
    assert summary[WORKING] != tried and summary["levels"]["real"] is None
    whole = designing.shown().split("THE TESTS\n", 1)[1].split("THE GRADERS' SHEETS", 1)[0]
    assert f"The real run at go {go} made 1 goes, ended at the bound in goes the try set, 1 changes since." in whole
    # What the run said of each file stands with that file's part.
    by_file = summary["real_run"]["by_file"]
    assert by_file
    views = _opened_in_turn(designing, list(dict.fromkeys(part_of(file) for file in by_file)), ALL_MET)
    for file, sentences in by_file.items():
        shown = views[part_of(file)].split("WHAT THE TESTS SAY OF IT", 1)[1]
        assert all(sentence in shown for sentence in sentences), file
    # Sentences only: the model is not shown the tests' numbers.
    assert all('"numbers"' not in view and '"results"' not in view for view in (whole, *views.values()))


def test_most_is_the_scoring_sheets_most_with_every_column_full():
    full = {element: {"share": 1.0, "failed": None} for element in ELEMENTS}
    checks = {name: {"passed": True} for name in checks_of({})}
    measured = {"seen": {"measured": {COLUMN: 1.0}}}
    scored = scoring(full, checks, {}, measured, dict.fromkeys((*folder_tests.LEVELS, folder_tests.CRITERIA), 1.0))

    assert scored["credit"] == scored["most"] == most()
    # The scoring sheet's measured columns are those the checks and the tests give.
    assert {COLUMN, *folder_tests.LEVELS, folder_tests.CRITERIA} == set(MEASURED_COLUMNS)


def test_a_design_whose_real_run_fails_heavy_tests_reports_the_failing_parts_and_the_roots_view_shows_them_whole(designing, tmp_path):
    designing.write_all(SOUND, ALL_MET)
    _try(designing, Children(tmp_path), _bad_run())
    final = designing.design.parts["final_to_parent"]
    summary = designing.summary()
    report = final.final_to_parent(summary, list(DESIGN_ASKED))

    assert report_problems(designing.design, list(DESIGN_ASKED), report) == []
    assert report["found"]["levels"] == summary["levels"] and "ready" not in report["found"]
    said = report["not_settled"]["ready"]
    # What is named is the tests' own sentences, with their files, of heavy tests that failed: at most PARTS_SAID.
    heavy = {
        f"{file}: {sentence.rstrip('.')}"
        for results in (summary["tests"]["results"], summary["real_run"]["results"])
        for name, entry in results.items()
        if folder_tests.TESTS[name]["worth"] >= final.HEAVY and (entry["made"] or entry["kept"]) and (entry["share"] or 0.0) < 1.0 and entry["share"] is not None
        for file, sentence in entry["by_file"].items()
    }
    named = [part for part in heavy if part in said]
    assert 0 < len(named) <= final.PARTS_SAID
    # The root keeps and shows it whole, beside the level shares.
    shown = root_view._design_shown(design_held(report))
    assert shown["not_ready"] == said and "ready" not in shown
    assert shown["levels"] == ", ".join(f"{level} {'not made' if share is None else f'{share:.2f}'}" for level, share in summary["levels"].items())


# The one choice a scripted answer cannot be admitted for, whatever the form: its made-up inputs must hold at least two
# summaries and records of the kinds the stop rule is tried on, and an answer made from the form's types holds none.
MADE_UP_SHAPE = "check"


def test_the_designing_episodes_own_form_requires_what_its_check_requires_for_every_choice(monkeypatch, tmp_path):
    # The scripted file tools answer a write and a patch without the "tested" the library's own tools answer with,
    # which the designing Episode keeps; here they answer it too, as the real tools do.
    for name in ("write", "patch"):
        plain = getattr(scripting._Script, name)
        monkeypatch.setattr(scripting._Script, name, lambda self, *args, _plain=plain: {**_plain(self, *args), "tested": None})
    with loaded(DESIGN_CHILD_FOLDER) as folder:
        # One go for each choice the form offers, however many there are.
        choices = len(design_task.ANSWER_FORM["properties"]["choice"]["enum"])
        made = asyncio.run(scripting.scripted_goes(folder, _message(tmp_path / "designs"), goes=choices))

    assert made["choices"] == list(design_task.ANSWER_FORM["properties"]["choice"]["enum"])
    asks = {ask["choice"]: ask for each in made["scripted"] for ask in each["asks"]}
    # Every choice the form names was asked for, and each but the check was admitted at the first try.
    assert set(asks) == set(made["choices"])
    for choice, ask in asks.items():
        if choice != MADE_UP_SHAPE:
            assert ask["admitted"] and ask["at_try"] == 1, choice
    # The check's answer held every piece its check requires; what was refused is the shape of a made-up input.
    refused = [attempt["refused"] for attempt in asks[MADE_UP_SHAPE]["tries"] if not attempt["admitted"]]
    assert refused and all("more_established" in words or "records" in words for words in refused)
    assert all(piece in asks[MADE_UP_SHAPE]["answer"] for piece in design_task.REQUIRED_PIECES[MADE_UP_SHAPE])
    # No finding says the form leaves out a piece some other choice's check requires.
    against = made["findings"].get("task.py", [])
    assert not [words for words in against if MADE_UP_SHAPE not in words]
