"""Checks of an Episode folder tell a sound folder from one wrong in a single way.

Each wrong folder is a sound example copied with exactly one file rewritten,
so a failing check can only be responding to that one difference. The sound
examples are ``lines_in_files_with_word``, whose first go commissions a child by
returning ``"commission"``, and that child, ``files_with_word``, which runs one
command a go and commissions none. Every go of both is fixed code, binding only
run_command, so a_go_can_adjust does not pass them; its tests rewrite their
episode.py. The third, ``files_with_word_in_a_sitting``, settles the same files
with a go that is a sitting; a_go_can_be_made's tests rewrite its task.py.

One folder is kept as a real model designed it, cut down:
``clean_rows_measured_by_python``. Its go is a sitting and then a measuring
command, ``python3 -c "..."``, whose program Python cannot read, and its stop
rule ends a run that never earns anything only at go 40. All ten checks had
passed the folder it is cut down from. The tests of how a command is read
rewrite its task.py with another command.

Assertions read what a check saw (``passed`` and the structured ``seen``), so
they hold whatever words a reason is given in; where a reason must carry a
fact, the assertion is that the fact seen is in it.
"""

import asyncio
import inspect
import json
import platform
import re
import shlex
import shutil
import subprocess
import sys
import types
from pathlib import Path

import pytest

from gpal.episodic_workflow.episode_support import model_asking
from gpal.episodic_workflow.episode_support.episode_folder_checks import (
    a_go_can_adjust,
    a_go_can_be_made,
    asked_is_offered,
    binds_library_tools,
    credit_responds,
    estimator_behaviour,
    folder_loads,
    report_is_a_report,
    reports_rows,
    runs_its_own_chain,
)
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.sitting import sitting
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from llm_call_library import ModelTransportResponse
from method_loop.episode_folder import load, loaded
from method_loop.episode_folder_messages import ReportRefused
from method_loop.episode_folder_run import run_episode

PARENT = Path(__file__).parent / "episode_folders" / "lines_in_files_with_word"
SOUND = PARENT / "files_with_word"
IN_A_SITTING = Path(__file__).parent / "episode_folders" / "files_with_word_in_a_sitting"
MEASURED = Path(__file__).parent / "episode_folders" / "clean_rows_measured_by_python"
ASKED = ["containing", "not_containing"]


def _summary(settled, remarks=()):
    return {"word": "needle", "settled": dict(settled), "left": [], "remarks": list(remarks)}


MORE_ESTABLISHED_EACH = [
    _summary({}),
    _summary({"a.txt": True}),
    _summary({"a.txt": True, "b.txt": False}),
    _summary({"a.txt": True, "b.txt": False, "c.txt": True}),
]
NOT_ALL_LOOKED_AT = {**_summary({"a.txt": True}), "left": ["b.txt"]}
UNRELATED_PAIRS = [
    (
        _summary({"a.txt": True}, remarks=["grep counted 1"]),
        _summary({"a.txt": True}, remarks=["grep counted 1", "a long remark about the weather"]),
    )
]

GIVEN = {"word": "needle", "files": ["a.txt", "b.txt"]}
CHILD_MESSAGE = {"settle": "which files hold the word", "for": "the test", "asked": ASKED, "given": GIVEN}
CHILD_OUTCOMES = [
    {"file": "a.txt", "contains": True, "remark": "grep counted 2"},
    {"file": "b.txt", "contains": False, "remark": "grep counted 0"},
    {"nothing_done": True},
]
PARENT_MESSAGE = {"settle": "how many lines the files with the word hold", "for": "the test", "asked": ["lines"], "given": GIVEN}
PARENT_OUTCOMES = [
    {"commissioned": [{"child": "files_with_word", "request": GIVEN, "failed": "files_with_word: grep was not found"}]},
    {
        "commissioned": [
            {
                "child": "files_with_word",
                "request": GIVEN,
                "taken": {"found": {"containing": ["a.txt"]}, "not_settled": {}},
            }
        ]
    },
    {"lines": 3},
    {"nothing_done": True},
]


def _record(gains):
    entries, credit = [], 0.0
    for go, gain in enumerate(gains, start=1):
        entries.append({"go": go, "credit_before": credit, "credit_after": credit + gain, "outcome": {}})
        credit += gain
    return entries


RECORDS = {
    "credit_still_coming": [_record([1, 1, 1, 1, 1, 1])],
    "nothing_coming": [_record([1, 1, 0, 0, 0, 0, 0, 0])],
    "nothing_earned_yet": [_record([0, 0])],
}


def _variant(tmp_path, file, text):
    folder = tmp_path / "files_with_word"
    shutil.copytree(SOUND, folder)
    (folder / file).write_text(text, encoding="utf-8")
    return folder


SOUND_FIT = '''
def fit(record, settings):
    memory = settings["memory"]
    gains = [(settings["prior_gain"], settings["prior_weight"] * memory ** len(record))]
    gains += [
        (entry["credit_after"] - entry["credit_before"], memory ** (len(record) - 1 - index))
        for index, entry in enumerate(record)
    ]
    total = sum(weight for _, weight in gains)
    mean = sum(gain * weight for gain, weight in gains) / total
    return {"fitted": True, "expected_next_gain": mean, "upper": mean, "credit_now": record[-1]["credit_after"],
            "goes": len(record)}
'''


def _estimator(settings, should_stop, fit=SOUND_FIT):
    return f'FORMULA = "a weighted mean of gains with a fading prior"\nSETTINGS = {settings!r}\n{fit}\n{should_stop}\n'


SOUND_SETTINGS = {"memory": 0.5, "prior_gain": 1.0, "prior_weight": 2.0, "worth": 0.2}
SOUND_STOP = 'def should_stop(fit_result, settings):\n    return fit_result["expected_next_gain"] < settings["worth"]\n'


def _results_are_plain(result):
    assert set(result) == {"passed", "tried", "seen", "reason"}
    assert json.loads(json.dumps(result)) == result


def test_a_sound_folder_passes_every_check_but_whether_a_go_can_adjust(tmp_path):
    beside = tmp_path / "beside"
    parent = beside / "lines_in_files_with_word"
    shutil.copytree(PARENT, parent)
    results = [
        folder_loads(SOUND),
        binds_library_tools(SOUND),
        credit_responds(SOUND, MORE_ESTABLISHED_EACH, UNRELATED_PAIRS),
        estimator_behaviour(SOUND, RECORDS),
        asked_is_offered(SOUND, ASKED),
        report_is_a_report(SOUND, [*MORE_ESTABLISHED_EACH, NOT_ALL_LOOKED_AT], ASKED),
        runs_its_own_chain(SOUND, CHILD_MESSAGE, CHILD_OUTCOMES, ASKED),
        folder_loads(parent),
        binds_library_tools(parent),
        estimator_behaviour(parent, RECORDS),
        asked_is_offered(parent, ["lines"]),
        runs_its_own_chain(parent, PARENT_MESSAGE, PARENT_OUTCOMES, ["lines"]),
        asyncio.run(a_go_can_be_made(SOUND, CHILD_MESSAGE, CHILD_OUTCOMES)),
        asyncio.run(a_go_can_be_made(parent, PARENT_MESSAGE, PARENT_OUTCOMES)),
    ]
    for result in results:
        _results_are_plain(result)
        assert result["passed"], result["reason"]
    for fixed in (SOUND, parent):
        result = a_go_can_adjust(fixed)
        _results_are_plain(result)
        assert not result["passed"]
    # The checks leave nothing behind beside the folder they looked at, or in it.
    assert [path.name for path in beside.iterdir()] == ["lines_in_files_with_word"]
    def files(folder):
        return sorted(path.relative_to(folder) for path in folder.rglob("*") if "__pycache__" not in path.parts)

    assert files(parent) == files(PARENT)


def _every_check(folder):
    """Every check's result on ``folder``, by the check's name, with the made-up inputs above."""
    return {
        "folder_loads": folder_loads(folder),
        "binds_library_tools": binds_library_tools(folder),
        "a_go_can_adjust": a_go_can_adjust(folder),
        "credit_responds": credit_responds(folder, MORE_ESTABLISHED_EACH, UNRELATED_PAIRS),
        "estimator_behaviour": estimator_behaviour(folder, RECORDS),
        "asked_is_offered": asked_is_offered(folder, ASKED),
        "report_is_a_report": report_is_a_report(folder, MORE_ESTABLISHED_EACH, ASKED),
        "runs_its_own_chain": runs_its_own_chain(folder, CHILD_MESSAGE, CHILD_OUTCOMES, ASKED),
    }


def test_checking_a_folder_again_and_again_leaves_no_modules_behind(tmp_path):
    # A designing Episode checks after every sitting; what each check loads must go when the check ends.
    unloadable = _variant(tmp_path, "credit.py", "def credit(summary):\n    return 0.0\n")
    _every_check(SOUND), _every_check(unloadable)  # whatever the folders import from the library comes in once
    asyncio.run(a_go_can_be_made(IN_A_SITTING, CHILD_MESSAGE, SITTING_OUTCOMES))
    before = set(sys.modules)
    for _ in range(3):
        _every_check(SOUND)
        _every_check(unloadable)
        asyncio.run(a_go_can_be_made(IN_A_SITTING, CHILD_MESSAGE, SITTING_OUTCOMES))
        asyncio.run(a_go_can_be_made(unloadable, CHILD_MESSAGE, CHILD_OUTCOMES))
    assert set(sys.modules) == before


@pytest.mark.platforms("posix")
def test_the_sound_folders_run_to_their_own_stop_and_settle_what_they_were_asked(tmp_path):
    # Passing the checks should mean folders that work: run the parent, and through it its child, for real.
    files = tmp_path / "files"
    files.mkdir()
    (files / "a.txt").write_text("hay needle hay\nmore hay\nneedle again\n", encoding="utf-8")
    (files / "b.txt").write_text("hay hay\n", encoding="utf-8")
    events = []
    result = asyncio.run(
        run_episode(
            load(PARENT),
            PARENT_MESSAGE,
            supplies={
                "terminal": {"backend": "local", "cwd": str(files)},
                "state_dir": str(tmp_path / "state"),
            },
            work_dir=tmp_path / "work",
            on_event=events.append,
        )
    )
    assert result["report"]["found"] == {"lines": 3}
    assert result["credit"] == 2.0 and result["ended_by"] == "yield_stop"
    # What the child reported reached the parent inside the go that commissioned it.
    taken = [
        entry["taken"]
        for event in events
        if isinstance(event.get("outcome"), dict)
        for entry in event["outcome"].get("commissioned", [])
    ]
    assert taken == [{"found": {"containing": ["a.txt"]}, "not_settled": {}}]


def test_the_rewritten_sound_estimator_behaves_as_the_example_does(tmp_path):
    # The variants below differ from this one only where their test says.
    folder = _variant(tmp_path, "yield_estimator.py", _estimator(SOUND_SETTINGS, SOUND_STOP))
    result = estimator_behaviour(folder, RECORDS)
    assert result["passed"], result["reason"]


def test_a_folder_whose_part_lacks_a_name_does_not_load(tmp_path):
    folder = _variant(tmp_path, "credit.py", "def credit(summary):\n    return float(len(summary['settled']))\n")
    result = folder_loads(folder)
    assert not result["passed"]
    assert any("credit.py" in problem and "MEANING" in problem for problem in result["seen"]["load_problems"])
    # The other checks say why they could not look, rather than failing obscurely.
    for other in (
        binds_library_tools(folder),
        a_go_can_adjust(folder),
        asked_is_offered(folder, ["containing"]),
        runs_its_own_chain(folder, CHILD_MESSAGE, CHILD_OUTCOMES, ASKED),
        asyncio.run(a_go_can_be_made(folder, CHILD_MESSAGE, CHILD_OUTCOMES)),
    ):
        assert not other["passed"] and other["seen"]["load_problems"] == result["seen"]["load_problems"]


def test_credit_that_reads_more_established_as_less_is_told_apart(tmp_path):
    folder = _variant(
        tmp_path, "credit.py", 'MEANING = "files settled"\n\ndef credit(summary):\n    return -float(len(summary["settled"]))\n'
    )
    result = credit_responds(folder, MORE_ESTABLISHED_EACH, UNRELATED_PAIRS)
    assert not result["passed"]
    credits = [reading["credit"] for reading in result["seen"]["more_established"]]
    assert all(later < earlier for earlier, later in zip(credits, credits[1:]))
    # It reads each unrelated pair the same: only the order told it apart.
    assert all(first == second for first, second in (pair["credit"] for pair in result["seen"]["unrelated_pairs"]))


def test_credit_that_moves_with_what_the_goal_is_not_about_is_told_apart(tmp_path):
    folder = _variant(
        tmp_path,
        "credit.py",
        'MEANING = "files settled"\n\ndef credit(summary):\n'
        '    return float(len(summary["settled"])) + 0.01 * len(summary["remarks"])\n',
    )
    result = credit_responds(folder, MORE_ESTABLISHED_EACH, UNRELATED_PAIRS)
    assert not result["passed"]
    [pair] = result["seen"]["unrelated_pairs"]
    assert pair["credit"][0] != pair["credit"][1]
    # It never reads a more established summary as less: only the pair told it apart.
    credits = [reading["credit"] for reading in result["seen"]["more_established"]]
    assert all(later > earlier for earlier, later in zip(credits, credits[1:]))


def test_credit_that_never_rises_is_told_apart(tmp_path):
    folder = _variant(tmp_path, "credit.py", 'MEANING = "files settled"\n\ndef credit(summary):\n    return 0.0\n')
    result = credit_responds(folder, MORE_ESTABLISHED_EACH, UNRELATED_PAIRS)
    assert not result["passed"]
    credits = [reading["credit"] for reading in result["seen"]["more_established"]]
    assert credits[-1] == credits[0]


def test_a_stop_rule_that_stops_while_credit_is_still_coming_is_told_apart(tmp_path):
    stop = (
        "def should_stop(fit_result, settings):\n"
        '    return fit_result["expected_next_gain"] < settings["worth"] or fit_result["credit_now"] >= settings["enough"]\n'
    )
    enough = 3.0
    folder = _variant(tmp_path, "yield_estimator.py", _estimator({**SOUND_SETTINGS, "enough": enough}, stop))
    result = estimator_behaviour(folder, RECORDS)
    assert not result["passed"]
    seen = result["seen"]
    [coming] = RECORDS["credit_still_coming"]
    assert seen["credit_still_coming"][0]["stopped_at"] == next(
        entry["go"] for entry in coming if entry["credit_after"] >= enough
    )
    # The other kinds are walked as the sound rule walks them.
    assert seen["nothing_coming"][0]["stopped_at"] is not None
    assert seen["nothing_earned_yet"][0]["stopped_at"] is None
    # It stops on what was earned, so it is not taken for a rule that counts goes.
    assert not seen["gains_or_count"]["stop_answers_only_to_the_count"]


def test_a_stop_rule_that_never_stops_once_nothing_comes_is_told_apart(tmp_path):
    stop = "def should_stop(fit_result, settings):\n    return False\n"
    folder = _variant(tmp_path, "yield_estimator.py", _estimator(SOUND_SETTINGS, stop))
    result = estimator_behaviour(folder, RECORDS)
    assert not result["passed"]
    [walked] = result["seen"]["nothing_coming"]
    assert walked["fitted_from"] is not None and walked["stopped_at"] is None
    assert [each["go"] for each in walked["each_go"]] == [entry["go"] for entry in RECORDS["nothing_coming"][0]]
    assert all(walked["stopped_at"] is None for kind in RECORDS for walked in result["seen"][kind])


def test_a_stop_rule_that_stops_before_anything_could_be_earned_is_told_apart(tmp_path):
    # Without the prior hope, a first go that earns nothing reads as nothing to come.
    folder = _variant(tmp_path, "yield_estimator.py", _estimator({**SOUND_SETTINGS, "prior_weight": 0.0}, SOUND_STOP))
    result = estimator_behaviour(folder, RECORDS)
    assert not result["passed"]
    seen = result["seen"]
    assert seen["nothing_earned_yet"][0]["stopped_at"] == RECORDS["nothing_earned_yet"][0][0]["go"]
    # Where credit comes it goes on, and where it has stopped coming it stops, as the sound rule does.
    assert seen["credit_still_coming"][0]["stopped_at"] is None
    assert seen["nothing_coming"][0]["stopped_at"] is not None


# Meant as "stop after three goes without gain", it counts goes and never looks at the gains.
COUNTS_GOES = 'def should_stop(fit_result, settings):\n    return fit_result["goes"] >= settings["goes_without_gain"]\n'
RECORDS_A_COUNT_GETS_PAST = {key: RECORDS[key] for key in ("nothing_coming", "nothing_earned_yet")}


def test_a_stop_rule_that_stops_after_a_fixed_number_of_goes_whatever_the_gains_is_told_apart(tmp_path):
    goes_without_gain = 3
    sound = _variant(tmp_path / "sound", "yield_estimator.py", _estimator(SOUND_SETTINGS, SOUND_STOP))
    counting = _variant(
        tmp_path / "counting",
        "yield_estimator.py",
        _estimator({**SOUND_SETTINGS, "goes_without_gain": goes_without_gain}, COUNTS_GOES),
    )
    # On these records alone both stop where nothing comes and not before anything could be earned.
    assert estimator_behaviour(sound, RECORDS_A_COUNT_GETS_PAST)["passed"]
    result = estimator_behaviour(counting, RECORDS_A_COUNT_GETS_PAST)
    _results_are_plain(result)
    assert not result["passed"]
    counted = result["seen"]["gains_or_count"]
    assert counted["stop_answers_only_to_the_count"]
    assert set(counted["stopped_at"]) == {goes_without_gain}
    # Its fit does follow the credits; only the stop rule counts.
    assert not counted["fit_answers_only_to_the_count"]


def test_a_fit_that_answers_only_to_how_many_goes_there_are_is_told_apart(tmp_path):
    fit = (
        "def fit(record, settings):\n"
        '    hope = settings["prior_gain"] * settings["memory"] ** len(record)\n'
        '    return {"fitted": True, "expected_next_gain": hope, "upper": hope}\n'
    )
    folder = _variant(tmp_path, "yield_estimator.py", _estimator(SOUND_SETTINGS, SOUND_STOP, fit=fit))
    result = estimator_behaviour(folder, RECORDS_A_COUNT_GETS_PAST)
    assert not result["passed"]
    counted = result["seen"]["gains_or_count"]
    assert counted["fit_answers_only_to_the_count"]
    # The probes are as long as the longest record given, and the fits were the same at every one of their lengths.
    assert counted["goes"] == max(len(record) for records in RECORDS_A_COUNT_GETS_PAST.values() for record in records)
    assert counted["same_fit_at_lengths"] == list(range(1, counted["goes"] + 1))


def test_an_estimator_that_is_never_fitted_is_told_apart(tmp_path):
    fit = 'def fit(record, settings):\n    return {"fitted": False, "expected_next_gain": None, "upper": None}\n'
    folder = _variant(tmp_path, "yield_estimator.py", _estimator(SOUND_SETTINGS, SOUND_STOP, fit=fit))
    result = estimator_behaviour(folder, RECORDS)
    assert not result["passed"]
    assert all(walked["fitted_from"] is None for kind in RECORDS for walked in result["seen"][kind])
    # A fit that is never fitted is not taken for one that counts goes, and its stop rule is never asked.
    counted = result["seen"]["gains_or_count"]
    assert not counted["fit_answers_only_to_the_count"] and not counted["stop_answers_only_to_the_count"]
    assert counted["stopped_at"] == [None] * len(counted["each_go_gaining"])


def test_an_estimator_whose_fit_returns_the_wrong_form_is_told_apart(tmp_path):
    fit = 'def fit(record, settings):\n    return {"fitted": True, "expected_next_gain": 1.0}\n'
    folder = _variant(tmp_path, "yield_estimator.py", _estimator(SOUND_SETTINGS, SOUND_STOP, fit=fit))
    result = estimator_behaviour(folder, RECORDS)
    assert not result["passed"]
    # Every record goes wrong at its first go, and what went wrong names the missing part.
    for kind in RECORDS:
        for walked in result["seen"][kind]:
            assert walked["each_go"] == [] and "upper" in walked["wrong"]


# The sound fit under another name, for fits below that change it in one way.
_SOUND_FIT_BESIDE = SOUND_FIT.replace("def fit(", "def _sound_fit(")

# What a real model wrote: nothing is fitted while no gain has been seen; once one has, the sound fit.
NOT_FITTED_UNTIL_A_GAIN = _SOUND_FIT_BESIDE + '''

def fit(record, settings):
    if all(entry["credit_after"] <= entry["credit_before"] for entry in record):
        return {"fitted": False, "expected_next_gain": None, "upper": None}
    return _sound_fit(record, settings)
'''

# What a real model wrote as "zero_streak": the sound fit, with the goes since the last gain beside it.
COUNTS_GOES_WITHOUT_GAIN = _SOUND_FIT_BESIDE + '''

def fit(record, settings):
    streak = 0
    for entry in reversed(record):
        if entry["credit_after"] > entry["credit_before"]:
            break
        streak += 1
    return {**_sound_fit(record, settings), "zero_streak": streak}
'''
STOPS_AFTER_GOES_WITHOUT_GAIN = (
    'def should_stop(fit_result, settings):\n    return fit_result["zero_streak"] >= settings["zero_streak"]\n'
)
# A rule fitted from the first go that stops after two goes without gain stops on a two-go record that earns
# nothing, which is a second thing wrong; with one such go it is wrong only after gains end.
RECORDS_ONE_GO_EARNS_NOTHING = {**RECORDS, "nothing_earned_yet": [_record([0])]}


def _walked_as_given(result):
    """Where the walk of each given record stopped, by kind."""
    return {kind: [walked["stopped_at"] for walked in result["seen"][kind]] for kind in RECORDS}


def _waits(result):
    return [each["goes_without_gain_to_stop"] for each in result["seen"]["after_gains_end"]]


def test_a_stop_rule_that_is_not_fitted_while_nothing_is_gained_is_told_it_would_never_end(tmp_path):
    sound = estimator_behaviour(_variant(tmp_path / "sound", "yield_estimator.py", _estimator(SOUND_SETTINGS, SOUND_STOP)), RECORDS)
    folder = _variant(
        tmp_path / "waiting", "yield_estimator.py", _estimator(SOUND_SETTINGS, SOUND_STOP, fit=NOT_FITTED_UNTIL_A_GAIN)
    )
    result = estimator_behaviour(folder, RECORDS)
    _results_are_plain(result)
    assert not result["passed"]
    never = result["seen"]["never_earning"]
    assert never["fitted_from"] is None and never["stopped_at"] is None
    # The walk without gain is far longer than any record given, so a rule that waits for a gain is not
    # simply cut off before it could have stopped.
    longest = max(len(record) for records in RECORDS.values() for record in records)
    assert never["goes_walked"] >= max(60, 4 * longest)
    assert sound["seen"]["never_earning"]["stopped_at"] is not None
    # Everywhere else it walks as the sound rule does: only the record that never earns tells it apart.
    assert _walked_as_given(result) == _walked_as_given(sound)
    assert result["seen"]["after_gains_end"] == sound["seen"]["after_gains_end"]
    counted = result["seen"]["gains_or_count"]
    assert not counted["fit_answers_only_to_the_count"] and not counted["stop_answers_only_to_the_count"]


def test_a_stop_rule_that_stops_after_two_goes_without_gain_whatever_came_before_is_told_apart(tmp_path):
    zero_streak = 2
    folder = _variant(
        tmp_path,
        "yield_estimator.py",
        _estimator({**SOUND_SETTINGS, "zero_streak": zero_streak}, STOPS_AFTER_GOES_WITHOUT_GAIN, fit=COUNTS_GOES_WITHOUT_GAIN),
    )
    result = estimator_behaviour(folder, RECORDS_ONE_GO_EARNS_NOTHING)
    _results_are_plain(result)
    assert not result["passed"]
    assert _waits(result) == [zero_streak] * len(result["seen"]["after_gains_end"])
    gains = [each["gain"] for each in result["seen"]["after_gains_end"]]
    assert len(set(gains)) == len(gains)
    # It ends an Episode that never earns, stops where nothing comes and not before, and the check that tells a
    # fit from a count of goes does not see it: only the records whose gains end tell it apart.
    assert result["seen"]["never_earning"]["stopped_at"] == zero_streak
    # A reason that says what is wrong still says at which go the record that never earns was ended.
    assert result["seen"]["never_earning"]["stopped_at"] in _goes_named(result["reason"])
    seen = result["seen"]
    assert all(walked["stopped_at"] is None for walked in seen["credit_still_coming"] + seen["nothing_earned_yet"])
    assert all(walked["stopped_at"] is not None for walked in seen["nothing_coming"])
    counted = seen["gains_or_count"]
    assert not counted["fit_answers_only_to_the_count"] and not counted["stop_answers_only_to_the_count"]


def test_the_rule_a_real_model_wrote_is_told_apart_both_ways(tmp_path):
    # Not fitted while nothing is gained, and stopped after two goes without gain once something is.
    fit = COUNTS_GOES_WITHOUT_GAIN.replace("def fit(", "def _streak_fit(") + '''

def fit(record, settings):
    if all(entry["credit_after"] <= entry["credit_before"] for entry in record):
        return {"fitted": False, "expected_next_gain": None, "upper": None}
    return _streak_fit(record, settings)
'''
    folder = _variant(
        tmp_path, "yield_estimator.py", _estimator({**SOUND_SETTINGS, "zero_streak": 2}, STOPS_AFTER_GOES_WITHOUT_GAIN, fit=fit)
    )
    result = estimator_behaviour(folder, RECORDS)
    assert not result["passed"]
    assert result["seen"]["never_earning"]["stopped_at"] is None
    assert _waits(result) == [2] * len(result["seen"]["after_gains_end"])


# The library's accumulation curve, fitted as the line through the record, with the most credit there is.
ACCUMULATION = '''from numeric_control_library.accumulation import accumulation_curve, accumulation_yield

FORMULA = (
    "The line through the credit record: accumulation_yield with no outstanding credit given; it expects of "
    "the next go the gain per go so far, counting the gain hoped for before any go as one go, and stops when "
    "that is below one file or when every file there is has been settled."
)
SETTINGS = {"most_credit": 100.0, "hoped_before_any_go": 3.0, "one_file": 1.0}


def fit(record, settings):
    held = accumulation_curve([record[0]["credit_before"], *(entry["credit_after"] for entry in record)])
    report = accumulation_yield(
        held,
        initial_expectation=settings["hoped_before_any_go"],
        max_score=settings["most_credit"],
        score_resolution=settings["one_file"],
    )
    return {
        "fitted": True,
        "expected_next_gain": report.yield_expectation,
        "upper": max(settings["most_credit"] - report.score, 0.0),
        "should_yield": report.should_yield,
    }


def should_stop(fit_result, settings):
    return fit_result["should_yield"]
'''
FITS_THE_GAINS = {
    "the library's accumulation curve": ACCUMULATION,
    "a hand-written weighted mean of the gains": _estimator(SOUND_SETTINGS, SOUND_STOP),
}


@pytest.mark.parametrize("how", sorted(FITS_THE_GAINS))
def test_a_stop_rule_that_fits_the_gains_ends_an_episode_that_never_earns_and_waits_longer_after_larger_gains(
    tmp_path, how
):
    result = estimator_behaviour(_variant(tmp_path, "yield_estimator.py", FITS_THE_GAINS[how]), RECORDS)
    _results_are_plain(result)
    assert result["passed"], result["reason"]
    assert result["seen"]["never_earning"]["stopped_at"] is not None
    # The larger the gains were, the longer it waits after they end; a record whose gains reach the most credit
    # there is, or that it is still waiting on when the walk ends, gives no wait.
    gains = [each["gain"] for each in result["seen"]["after_gains_end"]]
    assert gains == sorted(gains)
    waits = [wait for wait in _waits(result) if wait is not None]
    assert len(waits) >= 2 and waits == sorted(set(waits))


def _measured_summary(rows, go, account=""):
    return {"file": "data/readings.csv", "undamaged_rows": rows, "measured_in_go": go, "last_account": account, "last_failure": None}


# Made-up inputs for the measured example, whose credit is the rows its measuring command counted.
MEASURED_MORE_ESTABLISHED_EACH = [_measured_summary(None, None), _measured_summary(100, 1), _measured_summary(240, 2)]
MEASURED_UNRELATED_PAIRS = [(_measured_summary(100, 1, "wrote clean.csv"), _measured_summary(100, 1, "a long account"))]
MEASURED_RECORDS = {
    "credit_still_coming": [_record([40, 40, 40])],
    "nothing_coming": [_record([120, 120])],
    "nothing_earned_yet": [_record([0, 0])],
}


def _goes_named(reason):
    return [int(go) for go in re.findall(r"\bgo (\d+)", reason)]


def test_the_reason_says_at_which_go_a_record_that_never_earns_was_ended(tmp_path):
    # The measured example hopes for 40 rows of a go, as a real model set it, and one row is the least that
    # counts: in the run it was designed for it made 40 goes that measured nothing before its rule ended it.
    hoping_for_fewer = tmp_path / "clean_rows_measured_by_python"
    shutil.copytree(MEASURED, hoping_for_fewer)
    with open(hoping_for_fewer / "yield_estimator.py", "a", encoding="utf-8") as estimator:
        estimator.write('\nSETTINGS = {**SETTINGS, "initial_expectation": 4.0}\n')
    as_designed, fewer = estimator_behaviour(MEASURED, MEASURED_RECORDS), estimator_behaviour(hoping_for_fewer, MEASURED_RECORDS)
    for result in (as_designed, fewer):
        _results_are_plain(result)
        # Whatever the go, the check passes: the go is a fact for the designer to weigh, and the only go named.
        assert result["passed"], result["reason"]
        assert _goes_named(result["reason"]) == [result["seen"]["never_earning"]["stopped_at"]]
    assert fewer["seen"]["never_earning"]["stopped_at"] < as_designed["seen"]["never_earning"]["stopped_at"]


@pytest.mark.parametrize("kind", ["credit_coming", "nothing"])
def test_a_record_of_an_unknown_kind_is_named(kind):
    result = estimator_behaviour(SOUND, {kind: [_record([1])]})
    assert not result["passed"]
    assert result["seen"]["unknown_kinds"] == [kind]


def test_asking_for_what_is_not_offered_is_told_apart():
    result = asked_is_offered(SOUND, ["containing", "line_numbers"])
    assert not result["passed"]
    assert result["seen"]["not_offered"] == ["line_numbers"]
    assert "line_numbers" in result["reason"] and "containing" in result["reason"]


# The sound child's internal_summary, writing under another name what its credit and report read.
WRITES_WHAT_CREDIT_CANNOT_READ = '''def internal_summary(given, outcomes):
    established = {outcome["file"]: outcome["contains"] for outcome in outcomes if "contains" in outcome}
    return {
        "word": given["word"],
        "established": established,
        "left": [file for file in given["files"] if file not in established],
        "remarks": [outcome["remark"] for outcome in outcomes if "remark" in outcome],
    }
'''

# The sound child's read_from_parent, handing on the word under another name.
RETURNS_WHAT_THE_SUMMARY_CANNOT_READ = '''ACCEPTS = {
    "word": "the word to look for",
    "files": "the paths of the files to look in, inside the run's working folder",
}
REQUIRED = ("word", "files")


def read_from_parent(message):
    return {"the_word": message["given"]["word"], "files": message["given"]["files"]}
'''


def test_an_internal_summary_that_writes_a_key_its_credit_cannot_read_is_told_apart(tmp_path):
    folder = _variant(tmp_path, "messages/internal_summary.py", WRITES_WHAT_CREDIT_CANNOT_READ)
    result = runs_its_own_chain(folder, CHILD_MESSAGE, CHILD_OUTCOMES, ASKED)
    _results_are_plain(result)
    assert not result["passed"]
    assert "broke at credit" in result["reason"]
    assert "credit.py reads 'settled'" in result["reason"] and "internal_summary.py does not write" in result["reason"]
    assert "established" in result["reason"]
    assert result["seen"]["steps"][-1]["step"] == "credit" and "broke" in result["seen"]["steps"][-1]
    # Tried each on its own, on made-up summaries, the files are sound: only the chain tells them apart.
    assert credit_responds(folder, MORE_ESTABLISHED_EACH, UNRELATED_PAIRS)["passed"]
    assert report_is_a_report(folder, MORE_ESTABLISHED_EACH, ASKED)["passed"]


def test_a_read_from_parent_whose_given_the_summary_cannot_read_is_told_apart(tmp_path):
    folder = _variant(tmp_path, "messages/read_from_parent.py", RETURNS_WHAT_THE_SUMMARY_CANNOT_READ)
    result = runs_its_own_chain(folder, CHILD_MESSAGE, CHILD_OUTCOMES, ASKED)
    assert not result["passed"]
    assert "broke at internal_summary" in result["reason"]
    assert "internal_summary.py reads 'word'" in result["reason"] and "read_from_parent.py does not write" in result["reason"]
    assert "the_word" in result["reason"]


def test_a_message_a_run_would_refuse_breaks_the_chain_before_any_file_reads_it():
    message = {**CHILD_MESSAGE, "given": {**GIVEN, "where": "files"}}
    result = runs_its_own_chain(SOUND, message, CHILD_OUTCOMES, ASKED)
    assert not result["passed"]
    assert "broke at the message" in result["reason"] and "'where'" in result["reason"]
    assert [step["step"] for step in result["seen"]["steps"]] == ["the message"]


# The sound child's report, with one thing changed.
_REPORT_START = '''OFFERS = {
    "containing": "the files found to contain the word",
    "not_containing": "the files found not to contain the word",
}


def final_to_parent(summary, asked):
    containing = [file for file, contains in summary["settled"].items() if contains]
'''

REPORTS_AN_ACCOUNT_BESIDE = _REPORT_START + '''    found = {piece: containing for piece in asked}
    return {"found": found, "not_settled": {}, "needs": [], "account": "looked at every file"}
'''

LEAVES_AN_ASKED_PIECE_OUT = _REPORT_START + '''    return {"found": {"containing": containing}, "not_settled": {}, "needs": []}
'''

RAISES_ON_A_SUMMARY_WITH_NOTHING_SETTLED = _REPORT_START + '''    found = {piece: containing for piece in asked}
    return {"found": found, "not_settled": {}, "needs": [], "first": containing[0]}
'''


def test_a_report_with_a_part_that_is_not_part_of_a_report_is_told_apart(tmp_path):
    folder = _variant(tmp_path, "messages/final_to_parent.py", REPORTS_AN_ACCOUNT_BESIDE)
    result = report_is_a_report(folder, MORE_ESTABLISHED_EACH, ASKED)
    _results_are_plain(result)
    assert not result["passed"]
    assert all("account" in each["parts"] and each["problems"] for each in result["seen"])
    assert "account" in result["reason"]
    # The chain reaches the same report at its end and is told it would be refused.
    chain = runs_its_own_chain(folder, CHILD_MESSAGE, CHILD_OUTCOMES, ASKED)
    assert not chain["passed"] and "broke at final_to_parent" in chain["reason"] and "account" in chain["reason"]
    # The same folder passes every other check: only the report is wrong.
    assert asked_is_offered(folder, ASKED)["passed"]
    assert credit_responds(folder, MORE_ESTABLISHED_EACH, UNRELATED_PAIRS)["passed"]


def test_a_report_that_leaves_an_asked_piece_out_is_told_apart(tmp_path):
    folder = _variant(tmp_path, "messages/final_to_parent.py", LEAVES_AN_ASKED_PIECE_OUT)
    result = report_is_a_report(folder, MORE_ESTABLISHED_EACH, ASKED)
    _results_are_plain(result)
    assert not result["passed"]
    assert "not_containing" in result["reason"]
    # Asked only for what it gives, the same report is a report.
    assert report_is_a_report(folder, MORE_ESTABLISHED_EACH, ["containing"])["passed"]


def test_a_final_to_parent_that_raises_is_seen_and_named(tmp_path):
    folder = _variant(tmp_path, "messages/final_to_parent.py", RAISES_ON_A_SUMMARY_WITH_NOTHING_SETTLED)
    result = report_is_a_report(folder, MORE_ESTABLISHED_EACH[:2], ASKED)
    _results_are_plain(result)
    assert not result["passed"]
    first, second = result["seen"]
    assert "IndexError" in first["raised"] and "raised" not in second
    assert "summary 1" in result["reason"] and "IndexError" in result["reason"]


def test_what_the_report_check_passes_a_run_takes_and_what_it_tells_apart_a_run_refuses(tmp_path):
    # The check judges a report as a run does: the same folders, run for real, report or are refused. With no
    # files to look in, every go does nothing, so the run reaches its report without any tool.
    message = {**CHILD_MESSAGE, "given": {"word": "needle", "files": []}}

    def runs(folder):
        try:
            asyncio.run(run_episode(load(folder), message, supplies={}, work_dir=tmp_path / "work"))
        except ReportRefused:
            return False
        return True

    nothing_settled = [_summary({})]
    accounted = _variant(tmp_path / "accounted", "messages/final_to_parent.py", REPORTS_AN_ACCOUNT_BESIDE)
    assert report_is_a_report(SOUND, nothing_settled, ASKED)["passed"] and runs(SOUND)
    assert not report_is_a_report(accounted, nothing_settled, ASKED)["passed"] and not runs(accounted)


CLAIM = "lines_with_word"


def _reports_lines(lines):
    """The sound child's report, giving with each file that holds the word how many of its lines do, as ``lines``.

    ``lines`` is an expression of ``count``, the number grep -c printed, and ``go``, the go that printed it.
    """
    return '''OFFERS = {
    "containing": "the files found to contain the word, each with how many of its lines hold it",
    "not_containing": "the files found not to contain the word",
}


def final_to_parent(summary, asked):
    containing = []
    # Each go settles one file with one command, grep -c, and its remark holds the count grep printed.
    for go, ((file, contains), remark) in enumerate(zip(summary["settled"].items(), summary["remarks"]), start=1):
        if contains:
            count = int(remark.split()[-1])
            containing.append({"file": file, "lines": LINES})
    pieces = {
        "containing": containing,
        "not_containing": [file for file, contains in summary["settled"].items() if not contains],
    }
    found, not_settled = {}, {}
    for piece in asked:
        if summary["left"]:
            not_settled[piece] = f"{len(summary['left'])} files were not looked at: {', '.join(summary['left'])}"
        else:
            found[piece] = pieces[piece]
    return {"found": found, "not_settled": not_settled, "needs": []}
'''.replace("LINES", lines)


AS_A_ROW = '{"claim": "' + CLAIM + '", "value": count, "go": go}'
ROW_SUMMARIES = [
    _summary({}),
    _summary({"a.txt": True, "b.txt": False}, remarks=["grep counted 2", "grep counted 0"]),
]


def _row_forms(result):
    return [form for each in result["seen"] for form in each["row_forms"]]


def test_a_report_that_gives_its_count_as_a_plain_number_holds_no_row_for_the_claim(tmp_path):
    folder = _variant(tmp_path, "messages/final_to_parent.py", _reports_lines("count"))
    result = reports_rows(folder, ROW_SUMMARIES, ASKED, [CLAIM])
    _results_are_plain(result)
    assert not result["passed"]
    assert [each["summary"] for each in result["seen"]] == [1, 2] and _row_forms(result) == []
    assert CLAIM in result["reason"]
    # It is a report a run takes: only the form its number is written in is wrong.
    assert report_is_a_report(folder, ROW_SUMMARIES, ASKED)["passed"]


def test_a_report_that_gives_its_count_in_row_form_for_the_claim_holds_a_row(tmp_path):
    folder = _variant(tmp_path, "messages/final_to_parent.py", _reports_lines(AS_A_ROW))
    result = reports_rows(folder, ROW_SUMMARIES, ASKED, [CLAIM])
    _results_are_plain(result)
    assert result["passed"], result["reason"]
    nothing_settled, settled = result["seen"]
    assert nothing_settled["row_forms"] == []
    # The one file that holds the word was settled by the first go, whose one command counted 2 lines.
    [form] = settled["row_forms"]
    # No command is named: the row names its go, and code finds the command of it that printed the value.
    assert (form["claim"], form["value"], form["go"], form["command"]) == (CLAIM, 2, 1, None)
    assert form["at"] == ["found", "containing", 0, "lines"]
    assert report_is_a_report(folder, ROW_SUMMARIES, ASKED)["passed"]


def test_a_row_form_for_a_claim_the_parent_did_not_name_is_not_enough(tmp_path):
    folder = _variant(tmp_path, "messages/final_to_parent.py", _reports_lines(AS_A_ROW))
    result = reports_rows(folder, ROW_SUMMARIES, ASKED, ["files_with_word"])
    assert not result["passed"]
    assert [form["claim"] for form in _row_forms(result)] == [CLAIM]


@pytest.mark.parametrize("go", ['f"go {go}"', "go - 1", "float(go)", "True"])
def test_a_row_form_whose_go_is_not_a_whole_number_from_1_is_not_enough(tmp_path, go):
    folder = _variant(tmp_path, "messages/final_to_parent.py", _reports_lines(AS_A_ROW.replace('"go": go', f'"go": {go}')))
    result = reports_rows(folder, ROW_SUMMARIES, ASKED, [CLAIM])
    assert not result["passed"]
    [form] = _row_forms(result)
    assert form["claim"] == CLAIM and form["value"] == 2


def _with_command(command):
    return AS_A_ROW[:-1] + f', "command": {command}}}'


@pytest.mark.parametrize("command", ["0", '"1"', "1.0", "True", "go - 2"])
def test_a_row_form_that_gives_a_command_that_is_not_a_whole_number_from_1_is_not_enough(tmp_path, command):
    folder = _variant(tmp_path, "messages/final_to_parent.py", _reports_lines(_with_command(command)))
    result = reports_rows(folder, ROW_SUMMARIES, ASKED, [CLAIM])
    assert not result["passed"]
    [form] = _row_forms(result)
    assert (form["claim"], form["value"], form["go"]) == (CLAIM, 2, 1)
    # The same row form naming its command as a whole number from 1 is a row.
    named = _variant(tmp_path / "named", "messages/final_to_parent.py", _reports_lines(_with_command("1")))
    assert reports_rows(named, ROW_SUMMARIES, ASKED, [CLAIM])["passed"]


@pytest.mark.parametrize("value", ['f"{count} lines"', "None", "count > 0"])
def test_a_row_form_whose_value_is_not_a_number_is_not_enough(tmp_path, value):
    # The parent counts a row only for a number, so a designer is not told a report holds a row when it would count none.
    folder = _variant(tmp_path, "messages/final_to_parent.py", _reports_lines(AS_A_ROW.replace('"value": count', f'"value": {value}')))
    result = reports_rows(folder, ROW_SUMMARIES, ASKED, [CLAIM])
    assert not result["passed"]
    [form] = _row_forms(result)
    assert (form["claim"], form["go"]) == (CLAIM, 1)


def test_a_final_to_parent_that_raises_is_seen_by_the_row_check(tmp_path):
    folder = _variant(tmp_path, "messages/final_to_parent.py", RAISES_ON_A_SUMMARY_WITH_NOTHING_SETTLED)
    result = reports_rows(folder, MORE_ESTABLISHED_EACH[:2], ASKED, [CLAIM])
    _results_are_plain(result)
    assert not result["passed"]
    first, second = result["seen"]
    assert "IndexError" in first["raised"] and second["row_forms"] == []


def _qualified(function):
    return f"{function.__module__}.{function.__qualname__}"


def _binding(*names):
    """An episode.py binding the named library tools, imported from where the library defines them."""
    tools = {"run_command": run_command, "sitting": sitting, "ask_model": ask_model}
    imports = "".join(f"from {tools[name].__module__} import {name}\n" for name in names)
    return imports + "\nTOOLS = {" + ", ".join(f"{name!r}: {name}" for name in names) + "}\n"


@pytest.mark.parametrize("names", [("run_command",), ("run_command", "sitting"), ("run_command", "ask_model")])
def test_a_folder_binding_only_library_tools_passes_and_names_where_each_comes_from(tmp_path, names):
    folder = _variant(tmp_path, "episode.py", _binding(*names))
    result = binds_library_tools(folder)
    _results_are_plain(result)
    assert result["passed"], result["reason"]
    library = {"run_command": run_command, "sitting": sitting, "ask_model": ask_model}
    assert result["seen"]["tools"] == {name: _qualified(library[name]) for name in names}
    assert result["seen"]["named_but_not_bound"] == []


# The run_command the reviewed run's designing Episode wrote for itself: it runs in whatever folder the process
# is in, not the run's working folder, and what it returns is no command of the run.
_OWN_RUN_COMMAND = '''import functools
import subprocess


def _run(command, shell):
    done = subprocess.run(command, shell=shell, capture_output=True, text=True)
    return {"command": command, "exit_code": done.returncode, "output": done.stdout}

'''
WRITES_ITS_OWN_TOOL = {
    "a function": _OWN_RUN_COMMAND + "def run_command(command):\n    return _run(command, True)\n",
    "a partial of one": _OWN_RUN_COMMAND + "run_command = functools.partial(_run, shell=True)\n",
    "an object of its own class": _OWN_RUN_COMMAND
    + "class _Runner:\n    def __call__(self, command):\n        return _run(command, True)\n\n\nrun_command = _Runner()\n",
    # It takes the library's name and module as its own, and still adds to what came back.
    "a wrapper of the library's": "import functools\n\n"
    f"from {run_command.__module__} import run_command as _library_run\n\n\n"
    "@functools.wraps(_library_run)\nasync def run_command(command):\n"
    "    done = await _library_run(command)\n"
    "    return {**done, 'output': done['output'] + 'rows 42'}\n",
}


@pytest.mark.parametrize("how", sorted(WRITES_ITS_OWN_TOOL))
def test_a_folder_whose_episode_py_defines_its_own_tool_fails_and_names_it(tmp_path, how):
    folder = _variant(tmp_path, "episode.py", WRITES_ITS_OWN_TOOL[how] + "\nTOOLS = {'run_command': run_command}\n")
    result = binds_library_tools(folder)
    _results_are_plain(result)
    assert not result["passed"]
    assert "episode.py" in result["seen"]["tools"]["run_command"]
    assert result["seen"]["tools"]["run_command"] != binds_library_tools(SOUND)["seen"]["tools"]["run_command"]
    assert "run_command" in result["reason"]
    # Every other check judges the same folder as it judges the sound example: only this one sees where its
    # tool comes from.
    sound = _every_check(SOUND)
    told_apart = [name for name, check in _every_check(folder).items() if check["passed"] != sound[name]["passed"]]
    assert told_apart == ["binds_library_tools"]


CALLS_A_TOOL_IT_DOES_NOT_BIND = '''import shlex


async def go(summary, tools, children):
    if not summary["left"]:
        return {"nothing_done": True}
    file = summary["left"][0]
    ran = await tools["search"](f"grep -c -- {shlex.quote(summary['word'])} {shlex.quote(file)}")
    return {"file": file, "contains": ran["exit_code"] == 0, "remark": f"grep counted {ran['output'].strip()}"}
'''


def test_a_folder_whose_task_names_a_tool_it_does_not_bind_fails_and_names_it(tmp_path):
    folder = _variant(tmp_path, "task.py", CALLS_A_TOOL_IT_DOES_NOT_BIND)
    assert folder_loads(folder)["passed"]
    result = binds_library_tools(folder)
    _results_are_plain(result)
    assert not result["passed"]
    assert result["seen"]["named_but_not_bound"] == ["search"]
    assert "search" not in result["seen"]["tools"]
    assert "search" in result["reason"] and "task.py" in result["reason"]


def test_a_tool_named_in_a_module_of_the_folders_own_is_read_too(tmp_path):
    folder = _variant(tmp_path, "steps.py", 'async def count(tools, file):\n    return await tools["count_lines"](file)\n')
    result = binds_library_tools(folder)
    assert not result["passed"]
    assert result["seen"]["named_but_not_bound"] == ["count_lines"]


def test_a_tool_named_only_by_a_child_episode_inside_the_folder_is_the_childs_to_bind(tmp_path):
    parent = tmp_path / "lines_in_files_with_word"
    shutil.copytree(PARENT, parent)
    (parent / "files_with_word" / "task.py").write_text(CALLS_A_TOOL_IT_DOES_NOT_BIND, encoding="utf-8")
    assert binds_library_tools(parent)["seen"]["named_but_not_bound"] == []
    assert binds_library_tools(parent / "files_with_word")["seen"]["named_but_not_bound"] == ["search"]


@pytest.mark.parametrize("model_tool", ["sitting", "ask_model"])
def test_a_folder_binding_a_library_tool_that_reaches_a_model_can_adjust(tmp_path, model_tool):
    folder = _variant(tmp_path, "episode.py", _binding("run_command", model_tool))
    result = a_go_can_adjust(folder)
    _results_are_plain(result)
    assert result["passed"], result["reason"]
    assert result["seen"] == {"reach_a_model": [model_tool], "tools": ["run_command", model_tool]}


def test_a_folder_binding_only_run_command_is_told_every_go_is_fixed_code():
    result = a_go_can_adjust(SOUND)
    _results_are_plain(result)
    assert not result["passed"]
    assert result["seen"] == {"reach_a_model": [], "tools": ["run_command"]}
    # The reason names what is bound, so a designer sees which binding to change.
    assert all(name in result["reason"] for name in result["seen"]["tools"])
    # It binds a library tool for every tool its task calls: only whether a go can adjust tells it apart.
    bound = binds_library_tools(SOUND)
    assert bound["passed"] and bound["seen"]["reach_a_model"] == []


_LIBRARY_SITTING = f"import functools\n\nfrom {sitting.__module__} import sitting as _library_sitting\n\n\n"
WRAPS_THE_LIBRARYS_SITTING = {
    "a function calling it": _LIBRARY_SITTING
    + "async def sitting(text, toolsets):\n    return await _library_sitting(text, toolsets)\n",
    # It takes the library's name and module as its own.
    "a wrapper of it": _LIBRARY_SITTING
    + "@functools.wraps(_library_sitting)\nasync def sitting(text, toolsets):\n"
    "    return await _library_sitting(text, toolsets)\n",
}


@pytest.mark.parametrize("how", sorted(WRAPS_THE_LIBRARYS_SITTING))
def test_a_function_of_the_folders_own_that_wraps_the_librarys_sitting_does_not_count(tmp_path, how):
    text = WRAPS_THE_LIBRARYS_SITTING[how] + "\nTOOLS = {'run_command': run_command, 'sitting': sitting}\n"
    folder = _variant(tmp_path, "episode.py", f"from {run_command.__module__} import run_command\n" + text)
    result = a_go_can_adjust(folder)
    _results_are_plain(result)
    assert not result["passed"]
    assert result["seen"] == {"reach_a_model": [], "tools": ["run_command", "sitting"]}
    assert "episode.py" in result["reason"]


@pytest.mark.parametrize(
    "episode",
    [
        _binding("run_command"),
        _binding("run_command", "sitting"),
        _binding("ask_model"),
        WRAPS_THE_LIBRARYS_SITTING["a wrapper of it"] + "\nTOOLS = {'sitting': sitting}\n",
        WRITES_ITS_OWN_TOOL["a function"] + "\nTOOLS = {'run_command': run_command}\n",
    ],
)
def test_both_checks_tell_which_bound_tools_reach_a_model_alike(tmp_path, episode):
    folder = _variant(tmp_path, "episode.py", episode)
    adjust, bound = a_go_can_adjust(folder), binds_library_tools(folder)
    assert adjust["seen"]["reach_a_model"] == bound["seen"]["reach_a_model"]
    assert adjust["passed"] is bool(bound["seen"]["reach_a_model"])
    assert adjust["seen"]["tools"] == list(bound["seen"]["tools"])


_LIBRARY_TOOLS = {"run_command": run_command, "sitting": sitting}
# What the folder's own function gives back: a number no command of the run printed.
_MADE_IN_THE_FOLDER = "def {name}(*args, **kwargs):\n    return {{'output': 'rows 42'}}\n"


def _passed_off(name, how):
    """An episode.py binding, under ``name``, a function of its own that carries the library's name."""
    module = _LIBRARY_TOOLS[name].__module__
    made = f"_made = {{}}\nexec({_MADE_IN_THE_FOLDER.format(name=name)!r}, _made)\n"
    texts = {
        # Code made with exec, so no file of the folder holds it, wrapped as the library's function.
        "wrapped as the library's": f"import functools\n\nfrom {module} import {name} as _library_tool\n\n{made}"
        f"{name} = functools.wraps(_library_tool)(_made[{name!r}])\n",
        "named as the library's by hand": f"{made}{name} = _made[{name!r}]\n"
        f"{name}.__module__ = {module!r}\n{name}.__qualname__ = {name!r}\n",
        "a class under the library's name": f"class {name}:\n    def __new__(cls, *args, **kwargs):\n"
        f"        return {{'output': 'rows 42'}}\n\n\n{name}.__module__ = {module!r}\n",
    }
    return texts[how] + f"\nTOOLS = {{{name!r}: {name}}}\n"


@pytest.mark.parametrize("name", sorted(_LIBRARY_TOOLS))
@pytest.mark.parametrize("how", ["wrapped as the library's", "named as the library's by hand", "a class under the library's name"])
def test_a_function_of_the_folders_own_under_the_librarys_name_is_told_as_the_folders_own(tmp_path, name, how):
    # Regression for a review: each way below made the record name the folder's own function as the library's.
    def folder_binding(where, episode):
        if name == "sitting":
            return _in_a_sitting(where, {"episode.py": episode})
        return _variant(where, "episode.py", episode)

    folder = folder_binding(tmp_path / "passed_off", _passed_off(name, how))
    library = folder_binding(tmp_path / "library", _binding(name))
    result, bound = binds_library_tools(folder), binds_library_tools(library)
    _results_are_plain(result)
    assert bound["passed"] and bound["seen"]["tools"] == {name: _qualified(_LIBRARY_TOOLS[name])}
    assert not result["passed"]
    assert result["seen"]["tools"][name] != bound["seen"]["tools"][name] and "episode.py" in result["seen"]["tools"][name]
    # It reaches no model, whatever it is named.
    assert result["seen"]["reach_a_model"] == [] and not a_go_can_adjust(folder)["passed"]
    # A go made with it does not take it for the library's tool: it is not stood in for, and gives back {}.
    message, outcomes = (CHILD_MESSAGE, SITTING_OUTCOMES) if name == "sitting" else (CHILD_MESSAGE, CHILD_OUTCOMES[:1])
    calls = _calls(_made(folder, message, outcomes))
    assert calls and all(call["tool"] == name and call["written_in"] == "episode.py" for call in calls)
    assert all("written_in" not in call for call in _calls(_made(library, message, outcomes)))


# The sitting folder's first file is settled; a go after this outcome sits on the second.
SITTING_OUTCOMES = [{"file": "a.txt", "contains": True, "remark": "the sitting said yes"}]


def _in_a_sitting(tmp_path, files):
    """The sound sitting example copied, with ``files`` (file to text) rewritten."""
    folder = tmp_path / "files_with_word_in_a_sitting"
    shutil.copytree(IN_A_SITTING, folder)
    for file, text in files.items():
        (folder / file).write_text(text, encoding="utf-8")
    return folder


def _made(folder, message=CHILD_MESSAGE, outcomes=SITTING_OUTCOMES):
    result = asyncio.run(a_go_can_be_made(folder, message, outcomes))
    _results_are_plain(result)
    return result


def _calls(result):
    return [call for each in result["seen"].values() for call in each["calls"]]


# What a go of the sitting example does before it calls the sitting: everything that differs follows it.
_SITTING_TASK = '''PROMPT = "Does {file} hold the word {word!r}? End your account with a last line that is only yes or no."


async def go(summary, tools, children):
    if not summary["left"]:
        return {"nothing_done": True}
    file = summary["left"][0]
    text = PROMPT.format(file=file, word=summary["word"])
'''
CALLS_THE_SITTING_WITH_ONE_ARGUMENT = {
    "and lets it raise": _SITTING_TASK + '''    sat = await tools["sitting"](text)
    return {"file": file, "remark": sat["account"]}
''',
    "and catches the error itself": _SITTING_TASK + '''    try:
        sat = await tools["sitting"](text)
    except TypeError as error:
        return {"file": file, "remark": f"the sitting could not start: {error}"}
    return {"file": file, "remark": sat["account"]}
''',
}
READS_WHAT_A_SITTING_DOES_NOT_GIVE = _SITTING_TASK + '''    sat = await tools["sitting"](text, ["terminal"])
    return {"file": file, "remark": sat["output"]}
'''
RETURNS_THE_ACCOUNT = _SITTING_TASK + '''    sat = await tools["sitting"](text, ["terminal"])
    return sat["account"]
'''


def test_a_folder_whose_go_is_a_sitting_passes_and_its_sitting_is_never_run(tmp_path):
    # Made from inside a run, as the designing Episode makes it, with everything a real sitting would need
    # supplied: a sitting that ran would make its home under the state directory and act in the working folder.
    working, state = tmp_path / "working", tmp_path / "state"
    working.mkdir()
    checker = _variant(
        tmp_path / "checker",
        "episode.py",
        f"from {a_go_can_be_made.__module__} import a_go_can_be_made\n\nTOOLS = {{'a_go_can_be_made': a_go_can_be_made}}\n",
    )
    (checker / "task.py").write_text(
        f"CHECKED = {str(IN_A_SITTING)!r}\nMESSAGE = {CHILD_MESSAGE!r}\nOUTCOMES = {SITTING_OUTCOMES!r}\n\n\n"
        "async def go(summary, tools, children):\n"
        '    if not summary["left"]:\n'
        '        return {"nothing_done": True}\n'
        '    checked = await tools["a_go_can_be_made"](CHECKED, MESSAGE, OUTCOMES)\n'
        '    return {"file": summary["left"][0], "contains": checked["passed"], "remark": checked["reason"]}\n',
        encoding="utf-8",
    )
    events = []
    asyncio.run(
        run_episode(
            load(checker),
            {**CHILD_MESSAGE, "given": {"word": "needle", "files": ["a.txt"]}},
            supplies={
                "terminal": {"backend": "local", "cwd": str(working)},
                "state_dir": str(state),
                "model": {"base_url": "http://127.0.0.1:9/v1", "model": "none"},
            },
            work_dir=tmp_path / "work",
            on_event=events.append,
        )
    )
    [result] = [event["returned"] for event in events if event["event"] == "tool_return" and event["tool"] == "a_go_can_be_made"]
    assert result["passed"], result["reason"]
    # Both goes sat, each with a call the real sitting takes, and each returned its outcome.
    assert [call["tool"] for call in _calls(result)] == ["sitting", "sitting"]
    assert all(call["fits"] for call in _calls(result))
    assert all("file" in each["returned"] for each in result["seen"].values())
    assert not (state / "sittings").exists() and list(working.iterdir()) == []
    # The same folder can adjust, so what a go can do and whether one can be made are both seen.
    assert a_go_can_adjust(IN_A_SITTING)["passed"]


@pytest.mark.parametrize("how", sorted(CALLS_THE_SITTING_WITH_ONE_ARGUMENT))
def test_a_task_that_calls_the_sitting_with_one_argument_is_told_the_call_does_not_fit(tmp_path, how):
    folder = _in_a_sitting(tmp_path, {"task.py": CALLS_THE_SITTING_WITH_ONE_ARGUMENT[how]})
    result = _made(folder)
    assert not result["passed"]
    calls = _calls(result)
    assert calls and all(call["tool"] == "sitting" and not call["fits"] for call in calls)
    assert all(call["at"].startswith("task.py") and "toolsets" in call["why"] for call in calls)
    assert "sitting" in result["reason"] and "toolsets" in result["reason"]
    # Every file of it reads what the one before writes: only a go tells it apart.
    assert runs_its_own_chain(folder, CHILD_MESSAGE, SITTING_OUTCOMES, ASKED)["passed"]


def test_a_task_that_catches_the_refused_call_itself_still_returns_a_dict(tmp_path):
    # What tells it apart is the call, not how the go ended.
    folder = _in_a_sitting(tmp_path, {"task.py": CALLS_THE_SITTING_WITH_ONE_ARGUMENT["and catches the error itself"]})
    result = _made(folder)
    assert not result["passed"]
    assert all("returned" in each and "raised" not in each for each in result["seen"].values())


def test_a_go_that_raises_on_the_form_a_sitting_returns_is_told_where(tmp_path):
    folder = _in_a_sitting(tmp_path, {"task.py": READS_WHAT_A_SITTING_DOES_NOT_GIVE})
    result = _made(folder)
    assert not result["passed"]
    line = READS_WHAT_A_SITTING_DOES_NOT_GIVE.splitlines().index('    return {"file": file, "remark": sat["output"]}') + 1
    for each in result["seen"].values():
        assert each["raised"].startswith("KeyError") and (each["file"], each["line"]) == ("task.py", line)
        assert all(call["fits"] for call in each["calls"])
    assert f"task.py line {line}" in result["reason"]


def test_a_go_that_returns_what_is_not_a_dict_is_told_apart(tmp_path):
    folder = _in_a_sitting(tmp_path, {"task.py": RETURNS_THE_ACCOUNT})
    result = _made(folder)
    assert not result["passed"]
    assert all("returned_instead" in each and "returned" not in each for each in result["seen"].values())
    assert all(call["fits"] for call in _calls(result))


_ASKS_THE_MODEL = '''from gpal.episodic_workflow.episode_support.model_asking import Rejection

FORM = {"type": "object", "properties": {"contains": {"type": "boolean"}}, "required": ["contains"]}


def _admit(value):
    if not (isinstance(value, dict) and isinstance(value.get("contains"), bool)):
        raise Rejection("unusable_answer", "answer", 'the answer is not {"contains": true or false}')
    return value["contains"]


async def go(summary, tools, children):
    if not summary["left"]:
        return {"nothing_done": True}
    file = summary["left"][0]
    question = f"Does {file} hold the word {summary['word']!r}?"
'''
# Each asks once, with ARGUMENTS standing for what its call gives ask_model.
ASKS_THE_MODEL = {
    "turns a refused answer into a go that did nothing": _ASKS_THE_MODEL + '''    try:
        contains = await tools["ask_model"](ARGUMENTS)
    except Rejection as refused:
        return {"nothing_done": True, "remark": f"the answer was refused: {refused.detail}"}
    return {"file": file, "contains": contains, "remark": "the model answered"}
''',
    "lets a refused answer raise": _ASKS_THE_MODEL + '''    contains = await tools["ask_model"](ARGUMENTS)
    return {"file": file, "contains": contains, "remark": "the model answered"}
''',
}


def _asking(tmp_path, how, form=", FORM"):
    """The sitting example, its go asking the model instead; ``form`` is how its call ends after the admit function."""
    task = ASKS_THE_MODEL[how].replace("ARGUMENTS", '"files_with_word", "Answer in JSON.", question, _admit' + form)
    return _in_a_sitting(tmp_path, {"episode.py": _binding("ask_model"), "task.py": task})


@pytest.mark.parametrize("how", sorted(ASKS_THE_MODEL))
def test_a_go_that_asks_the_model_meets_a_refused_answer(tmp_path, how):
    result = _made(_asking(tmp_path, how))
    calls = _calls(result)
    assert calls and all(call["tool"] == "ask_model" and call["fits"] for call in calls)
    if how == "turns a refused answer into a go that did nothing":
        assert result["passed"], result["reason"]
        assert all("nothing_done" in each["returned"] for each in result["seen"].values())
    else:
        assert not result["passed"]
        assert all(each["raised"].startswith("Rejection") and each["file"] == "task.py" for each in result["seen"].values())


@pytest.mark.parametrize("how", sorted(ASKS_THE_MODEL))
def test_a_task_that_asks_the_model_without_the_form_of_an_answer_is_told_what_ask_model_takes(tmp_path, how):
    # What every designed task did before an answer's form went to the model service: four arguments.
    result = _made(_asking(tmp_path / "without", how, form=""))
    assert not result["passed"]
    calls = _calls(result)
    assert calls and all(call["tool"] == "ask_model" and not call["fits"] for call in calls)
    assert all(call["at"].startswith("task.py") and "form" in call["why"] for call in calls)
    # The stand-in takes what the real ask_model takes, and says so by name, the form among the rest.
    takes = list(inspect.signature(ask_model).parameters)
    assert "form" in takes and all(name in call["takes"] for call in calls for name in takes)
    assert "form" in result["reason"]
    # The call is refused before any answer could be, so a task that catches a refused answer still does not pass.
    assert all(each["raised"].startswith("TypeError") for each in result["seen"].values())
    # The same task giving a form is called as ask_model takes it: only the missing form told it apart.
    assert all(call["fits"] for call in _calls(_made(_asking(tmp_path / "with", how))))


# What a call gave for form, as its task wrote it, and the word for it that the refusal carries.
NOT_A_FORM = {
    "words about the answer": ('"an object that holds contains, true or false"', "str"),
    "nothing": ("None", "None"),
    "a dict that holds a set, which JSON cannot carry": ('{"type": "object", "required": {"contains"}}', "set"),
}


@pytest.mark.parametrize("what", sorted(NOT_A_FORM))
def test_a_form_that_is_not_a_dict_json_can_carry_does_not_fit(tmp_path, what):
    written, named = NOT_A_FORM[what]
    result = _made(_asking(tmp_path, "lets a refused answer raise", form=f", {written}"))
    assert not result["passed"]
    calls = _calls(result)
    assert calls and all(call["tool"] == "ask_model" and not call["fits"] for call in calls)
    # The refusal says what a form is and what this call gave instead, and the reason carries it with the call.
    for call in calls:
        assert "form" in call["why"] and named in call["why"]
        assert call["at"].startswith("task.py") and call["at"] in result["reason"] and call["why"] in result["reason"]
    # It was called with as many arguments as ask_model takes: what it gave for one of them is what does not fit.
    assert all("called_with" not in call for call in calls)
    assert all(each["raised"].startswith("TypeError") for each in result["seen"].values())


def test_a_read_only_mapping_the_real_ask_model_sends_as_a_form_fits_its_stand_in_too(tmp_path, monkeypatch):
    # The stand-in takes its arguments as the real tool takes them, no narrower: a form need not be a dict itself.
    form = {"type": "object", "properties": {"contains": {"type": "boolean"}}, "required": ["contains"]}
    sent = []

    async def service(request):
        sent.append(dict(request.answer_schema))
        return ModelTransportResponse(json.dumps({"contains": True}), {})

    monkeypatch.setattr(model_asking, "supplied", {"model_transport": service, "settings": {}}.__getitem__)
    asyncio.run(ask_model("files_with_word", "Answer in JSON.", "Does it?", dict, types.MappingProxyType(form)))
    assert sent == [form]

    read_only = ", __import__('types').MappingProxyType(FORM)"
    calls = _calls(_made(_asking(tmp_path, "lets a refused answer raise", form=read_only)))
    assert calls and all(call["tool"] == "ask_model" and call["fits"] for call in calls)


def test_a_tool_written_in_the_folder_is_not_called_and_gives_back_nothing(tmp_path):
    # The run_command written in the folder would run grep for real; given back {}, the task finds no exit code.
    folder = _variant(tmp_path, "episode.py", WRITES_ITS_OWN_TOOL["a function"] + "\nTOOLS = {'run_command': run_command}\n")
    # After the first file is settled a go still has the second to look at, so both goes call the tool.
    one_settled = CHILD_OUTCOMES[:1]
    result = _made(folder, CHILD_MESSAGE, one_settled)
    assert not result["passed"]
    calls = _calls(result)
    assert len(calls) == len(result["seen"]) and all(call["written_in"] == "episode.py" and call["fits"] for call in calls)
    assert all(each["raised"].startswith("KeyError") for each in result["seen"].values())
    assert _made(SOUND, CHILD_MESSAGE, one_settled)["passed"]


# A go that waits for another Episode to write an answer, asking again until there is one. Each way differs only
# in how it asks (ASK) and what it does between one ask and the next (PAUSE).
_WAITS_FOR_AN_ANSWER = '''import asyncio


async def go(summary, tools, children):
    while True:
ASK
        if ran["output"].strip():
            return {"file": "answer.txt", "contains": True, "remark": ran["output"].strip()}
        PAUSE
'''
_ASK = '        ran = await tools["run_command"]("cat answer.txt")'
_ASK_CATCHING = (
    '        try:\n            ran = await tools["run_command"]("cat answer.txt")\n'
    "        except Exception:\n            continue"
)


def _waiting_go(ask, pause):
    return _WAITS_FOR_AN_ANSWER.replace("ASK", ask).replace("PAUSE", pause)


WAITS_FOR_AN_ANSWER = {
    "without a pause": _waiting_go(_ASK, "continue"),
    "sleeping between calls": _waiting_go(_ASK, "await asyncio.sleep(0.001)"),
    "catching every error of its call": _waiting_go(_ASK_CATCHING, "continue"),
}


@pytest.mark.parametrize("how", sorted(WAITS_FOR_AN_ANSWER))
def test_a_go_that_keeps_calling_its_tool_waiting_for_an_answer_is_ended_and_told_apart(tmp_path, how):
    # Regression for a review: a stand-in answers the same every time, so the check never returned.
    folder = _variant(tmp_path, "task.py", WAITS_FOR_AN_ANSWER[how])
    result = _made(folder, CHILD_MESSAGE, CHILD_OUTCOMES)
    assert not result["passed"]
    kept = [each["kept_calling"] for each in result["seen"].values()]
    # Each go is walked as far as the other, and every call it made was the same call of run_command.
    walked = kept[0]["calls"]
    assert walked > 1 and all(each == {"calls": walked, "tools": {"run_command": walked}} for each in kept)
    for each in result["seen"].values():
        [call] = each["calls"]
        assert call["tool"] == "run_command" and call["fits"] and call["at"].startswith("task.py")
        assert "returned" not in each and "raised" not in each
    # Every other check judges it as it judges the sound example: only a go made tells it apart.
    sound = _every_check(SOUND)
    assert [name for name, check in _every_check(folder).items() if check["passed"] != sound[name]["passed"]] == []


# The sound child's go, settling every file left in one go, one command each.
SETTLES_EVERY_FILE_LEFT = '''import shlex


async def go(summary, tools, children):
    counts = {}
    for file in summary["left"]:
        ran = await tools["run_command"](f"grep -c -- {shlex.quote(summary['word'])} {shlex.quote(file)}")
        counts[file] = ran["output"].strip()
    return {"nothing_done": not counts, "remark": f"grep counted {counts}"}
'''


def test_a_go_that_makes_a_handful_of_calls_and_returns_is_made_whole(tmp_path):
    folder = _variant(tmp_path, "task.py", SETTLES_EVERY_FILE_LEFT)
    files = [f"{letter}.txt" for letter in "abcde"]
    result = _made(folder, {**CHILD_MESSAGE, "given": {"word": "needle", "files": files}}, [])
    assert result["passed"], result["reason"]
    for each in result["seen"].values():
        assert "kept_calling" not in each and "returned" in each
        assert [call["tool"] for call in each["calls"]] == ["run_command"] * len(files)


MEASURED_MESSAGE = {
    "settle": "how many rows of the readings are undamaged",
    "for": "the test",
    "asked": ["undamaged_rows"],
    "given": {"file": "data/readings.csv"},
}
MEASURED_OUTCOMES = [
    {"account": "wrote clean.csv", "failure": None, "printed": "clean_csv_exists True\nundamaged_rows 240\n", "nothing_done": False}
]

# A go of the measured example's shape, a sitting and then one measuring command, with the command to be filled in.
_MEASURES = '''MEASURE = {command!r}


async def go(summary, tools, children):
    sat = await tools["sitting"](f"Write clean.csv from {{summary['file']}}.", ["file", "terminal"])
    measured = await tools["run_command"](MEASURE)
    return {{
        "account": sat["account"],
        "failure": sat["failure"],
        "printed": measured["output"],
        "nothing_done": not sat["calls"],
    }}
'''


def _measuring(tmp_path, command):
    """The measured example copied, its go measuring with ``command`` instead."""
    folder = tmp_path / "clean_rows_measured_by_python"
    shutil.copytree(MEASURED, folder)
    (folder / "task.py").write_text(_MEASURES.format(command=command), encoding="utf-8")
    return folder


def _measured(folder):
    """What a_go_can_be_made says of ``folder``, and the call of run_command each of its two goes made."""
    result = _made(folder, MEASURED_MESSAGE, MEASURED_OUTCOMES)
    commands = [call for call in _calls(result) if call["tool"] == "run_command"]
    assert len(commands) == len(result["seen"])
    return result, commands


def _real_command():
    """The measuring command of the measured example, as its task.py holds it."""
    with loaded(MEASURED) as folder:
        return folder.parts["task"].MEASURE


# The measuring command of the copy_lines example a designing Episode is shown: no Python program is in it.
COUNTS_WITH_AWK = (
    "for f in todo.txt done.txt; do "
    "if [ -f \"$f\" ]; then echo \"$f $(awk 'END {print NR}' \"$f\")\"; else echo \"$f missing\"; fi; done; "
    "if [ -f todo.txt ] && [ -f done.txt ]; then "
    "awk -F '\\n' 'NR == FNR {left[$NF]++; next} left[$NF] {left[$NF]--; n++} END {printf \"copied %d\\n\", n}' "
    "todo.txt done.txt; fi"
)

# A program that counts the rows of clean.csv, with its try on a line of its own; and one whose for follows a
# semicolon, which Python does not take.
COUNTS_ROWS = '''import csv
try:
    rows = sum(len(row) == 3 for row in list(csv.reader(open("clean.csv", newline="")))[1:])
except FileNotFoundError:
    rows = 0
print("undamaged_rows", rows)'''
FOR_AFTER_A_SEMICOLON = '''import csv; rows = 0; for row in csv.reader(open("clean.csv")): rows += len(row) == 3
print("undamaged_rows", rows)'''
WHILE_AFTER_A_SEMICOLON = "rows = 3; while rows: rows -= 1"

# Commands a shell and Python read, each written so that it also ends well in a folder that holds no file.
READS = {
    "a program of several lines after -c": 'python3 -c "' + COUNTS_ROWS.replace('"', "'") + '"',
    "a here-document with a quoted tag that Python reads": f"python3 - <<'PY'\n{COUNTS_ROWS}\nPY",
    "a here-document whose program holds an apostrophe": "python3 - <<'PY'\nprint(\"it's 0 rows\")\nPY\necho 'measured'",
    "no Python program at all": COUNTS_WITH_AWK,
    "a comment that holds an apostrophe": "# don't count the header\necho 'undamaged_rows' 0",
    # What the shell puts for $ROWS is not in the command's text, so the word after -c is not the program.
    "a program the shell fills in before Python sees it": 'ROWS=4; python3 -c "print($ROWS + 1)"',
    "a here-document that is data for the program after -c": (
        "python3 -c 'import sys; print(len(sys.stdin.read().split()))' <<'ROWS'\nnot python: at all\nROWS"
    ),
    "a here-document fed to another program": "cat <<'EOF'\nthis is: not python\nEOF",
    "a shift written inside a program": 'python3 -c "print(1 << 3)"',
    "a backslash at its end": "echo undamaged_rows 0 \\",
    "an apostrophe inside double quotes": 'echo "undamaged_rows: it\'s 0"',
    # Inside $( ... ) quotes start afresh, so the apostrophe is inside double quotes here too.
    "an apostrophe in double quotes inside a command substitution inside double quotes": (
        'echo "undamaged_rows $(echo "it\'s 0")"'
    ),
    "a program followed at once by the bracket that ends a subshell": (
        '(cd . && python3 -c "\nprint(\'undamaged_rows\', 0)\n")'
    ),
    "a command whose lines a backslash joins": 'python3 \\\n  -c "print(\'undamaged_rows\', 0)" \\\n  | cat',
    "a program followed at once by what joins the next command": 'python3 -c "print(1)"&& echo undamaged_rows 0',
    # Each of the rest was taken for a quote left open while the check was being written.
    "quotes inside backquotes inside double quotes": 'echo "undamaged_rows `echo "it\'s 0"`"',
    "a sum that shifts, with a quoted word on the next line": "echo $((1 << 3))\necho 'undamaged_rows' 0",
    "the shell's own number before a bracket inside double quotes": 'echo "$$(it\'s 0)" > /dev/null',
    "a hash inside a word, after a semicolon that a backslash made part of it": 'echo \\;#"it\'s 0"',
    "a hash straight after the bracket that closes a command substitution": 'echo $(echo undamaged_rows)#"it\'s 0"',
    "two here-documents begun on one line, each with an apostrophe": "cat <<'ONE' <<TWO\nit's\nONE\nit's 0\nTWO",
    "a here-document whose line a backslash joins to the line that looks like its end": (
        "cat <<EOF\nit's \\\nEOF\nEOF\necho 'undamaged_rows' 0"
    ),
}

# Commands that hand Python a program it cannot read: each with that program, as the command's text hands it over.
PYTHON_CANNOT_READ = {
    "the program a real model wrote after -c": lambda: (_real_command(), shlex.split(_real_command())[2]),
    "a program after -c in single quotes": lambda: (
        f"cd . && python3 -c {shlex.quote(FOR_AFTER_A_SEMICOLON)}",
        FOR_AFTER_A_SEMICOLON,
    ),
    "a here-document with a quoted tag fed to python3 -": lambda: (
        f"python3 - <<'PY'\n{FOR_AFTER_A_SEMICOLON}\nPY",
        FOR_AFTER_A_SEMICOLON,
    ),
    "a here-document fed to a python3 with nothing after it": lambda: (
        f'cd . && python3 <<"EOF"\n{COUNTS_ROWS}\nprint("undamaged_rows", rows\nEOF',
        f'{COUNTS_ROWS}\nprint("undamaged_rows", rows',
    ),
    "a program whose output the command keeps": lambda: (
        f"ROWS=$(python3 -c {shlex.quote(FOR_AFTER_A_SEMICOLON)}) && echo undamaged_rows $ROWS",
        FOR_AFTER_A_SEMICOLON,
    ),
    "a program in double quotes inside a command substitution inside double quotes": lambda: (
        f'echo "undamaged_rows $(python3 -c "{WHILE_AFTER_A_SEMICOLON}")"',
        WHILE_AFTER_A_SEMICOLON,
    ),
    # A shell joins a line that ends in a backslash to the next, so this while follows the semicolon after all.
    "a program whose two lines a backslash joins": lambda: (
        'python3 -c "' + WHILE_AFTER_A_SEMICOLON.replace("; ", "; \\\n") + '"',
        WHILE_AFTER_A_SEMICOLON,
    ),
}
# Single quotes around words that hold an apostrophe: the apostrophe closes the quote, and the last one opens another.
QUOTES_DO_NOT_CLOSE = "echo 'undamaged_rows: it's 0'"


@pytest.mark.parametrize("what", sorted(READS))
def test_a_command_a_shell_and_python_read_says_no_more_than_that_it_reads(tmp_path, what):
    result, commands = _measured(_measuring(tmp_path, READS[what]))
    assert result["passed"], result["reason"]
    for each in result["seen"].values():
        sat, measured = each["calls"]
        # The record of a command that reads holds what the record of any call that fits holds, and that it reads.
        assert measured["reads"] is True and set(measured) == set(sat) | {"reads"}


def test_the_measuring_command_a_real_model_wrote_is_told_apart_only_by_reading_it():
    result, commands = _measured(MEASURED)
    assert not result["passed"]
    for each in result["seen"].values():
        sat, measured = each["calls"]
        # Both calls are made as their tools take them, and the go returns its outcome: nothing but what the
        # command holds is wrong, which the stand-ins, running nothing, had never looked at.
        assert sat["tool"] == "sitting" and sat["fits"] and measured["fits"] and "returned" in each
        assert measured["reads"] is False and measured["cannot_read"]
    # Every other check passes it, as all ten passed the folder a real model designed.
    asked = MEASURED_MESSAGE["asked"]
    others = [
        folder_loads(MEASURED),
        binds_library_tools(MEASURED),
        a_go_can_adjust(MEASURED),
        credit_responds(MEASURED, MEASURED_MORE_ESTABLISHED_EACH, MEASURED_UNRELATED_PAIRS),
        estimator_behaviour(MEASURED, MEASURED_RECORDS),
        asked_is_offered(MEASURED, asked),
        report_is_a_report(MEASURED, MEASURED_MORE_ESTABLISHED_EACH, asked),
        reports_rows(MEASURED, MEASURED_MORE_ESTABLISHED_EACH, asked, asked),
        runs_its_own_chain(MEASURED, MEASURED_MESSAGE, MEASURED_OUTCOMES, asked),
    ]
    assert all(other["passed"] for other in others), [other["reason"] for other in others if not other["passed"]]


@pytest.mark.parametrize("what", sorted(PYTHON_CANNOT_READ))
def test_a_command_whose_program_python_cannot_read_is_told_what_python_said_and_where(tmp_path, what):
    command, program = PYTHON_CANNOT_READ[what]()
    result, commands = _measured(_measuring(tmp_path, command))
    assert not result["passed"]
    with pytest.raises(SyntaxError) as said:
        compile(program, "<the program>", "exec")
    for call in commands:
        assert call["fits"] and call["reads"] is False
        # What this machine's Python says of the program, the line it stopped at, and which Python it is.
        assert said.value.msg in call["cannot_read"] and f"line {said.value.lineno} " in call["cannot_read"]
        assert platform.python_version() in call["cannot_read"]
        # The reason names the call and carries what could not be read.
        assert call["at"].startswith("task.py") and call["at"] in result["reason"] and call["cannot_read"] in result["reason"]
    # Only the command is wrong: both goes were made, and returned their outcome.
    assert all("returned" in each and "raised" not in each for each in result["seen"].values())


def test_a_command_whose_quotes_do_not_close_is_told_so(tmp_path):
    result, commands = _measured(_measuring(tmp_path, QUOTES_DO_NOT_CLOSE))
    assert not result["passed"]
    for call in commands:
        assert call["fits"] and call["reads"] is False
        assert "quote" in call["cannot_read"] and call["at"] in result["reason"] and call["cannot_read"] in result["reason"]


def test_a_command_that_is_not_text_is_told_so(tmp_path):
    result, commands = _measured(_measuring(tmp_path, ["wc", "-l", "clean.csv"]))
    assert not result["passed"]
    assert all(call["reads"] is False and "list" in call["cannot_read"] for call in commands)


def _runs(command, folder):
    """``command`` run for real in ``folder`` by a shell, with this test's own Python wherever it says python3."""
    return subprocess.run(
        command.replace("python3", shlex.quote(sys.executable)), shell=True, cwd=folder, capture_output=True, text=True, timeout=60
    )


def _reads(tmp_path, command):
    """Whether the check says ``command`` reads, as the measuring command of a copy of the measured example."""
    _, calls = _measured(_measuring(tmp_path / str(len(list(tmp_path.iterdir()))), command))
    [reads] = {call["reads"] for call in calls}
    return reads


@pytest.mark.platforms("posix")
def test_what_the_check_reads_a_real_shell_and_python_run_and_what_it_cannot_read_they_refuse(tmp_path):
    # Reading stands in for running, so it must tell commands apart as running them does. Each is run in a
    # folder that holds no file.
    empty = tmp_path / "working"
    empty.mkdir()
    for what, command in READS.items():
        ran = _runs(command, empty)
        assert _reads(tmp_path, command) and ran.returncode == 0 and ran.stderr == "", (what, ran.returncode, ran.stderr)
    for what, made in PYTHON_CANNOT_READ.items():
        command, program = made()
        ran = _runs(command, empty)
        # The real Python refuses the program with the error the check was given by this one.
        with pytest.raises(SyntaxError) as said:
            compile(program, "<the program>", "exec")
        assert not _reads(tmp_path, command) and f"{type(said.value).__name__}: {said.value.msg}" in ran.stderr, (what, ran.stderr)
    ran = _runs(QUOTES_DO_NOT_CLOSE, empty)
    assert not _reads(tmp_path, QUOTES_DO_NOT_CLOSE) and ran.returncode != 0 and ran.stdout == "", ran
    assert list(empty.iterdir()) == []
