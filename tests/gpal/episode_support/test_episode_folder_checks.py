"""Checks of an Episode folder tell a sound folder from one wrong in a single way.

Each wrong folder is a sound example copied with exactly one file rewritten,
so a failing check can only be responding to that one difference. The sound
examples are ``lines_in_files_with_word``, whose first go commissions a child by
returning ``"commission"``, and that child, ``files_with_word``, which runs one
command a go and commissions none.
"""

import asyncio
import json
import shutil
from pathlib import Path

import pytest

from gpal.episodic_workflow.episode_support.episode_folder_checks import (
    asked_is_offered,
    credit_responds,
    estimator_behaviour,
    folder_loads,
    report_is_a_report,
    runs_its_own_chain,
)
from method_loop.episode_folder import load
from method_loop.episode_folder_messages import ReportRefused
from method_loop.episode_folder_run import run_episode

PARENT = Path(__file__).parent / "episode_folders" / "lines_in_files_with_word"
SOUND = PARENT / "files_with_word"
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


def test_a_sound_folder_passes_every_check(tmp_path):
    beside = tmp_path / "beside"
    parent = beside / "lines_in_files_with_word"
    shutil.copytree(PARENT, parent)
    results = [
        folder_loads(SOUND),
        credit_responds(SOUND, MORE_ESTABLISHED_EACH, UNRELATED_PAIRS),
        estimator_behaviour(SOUND, RECORDS),
        asked_is_offered(SOUND, ASKED),
        report_is_a_report(SOUND, [*MORE_ESTABLISHED_EACH, NOT_ALL_LOOKED_AT], ASKED),
        runs_its_own_chain(SOUND, CHILD_MESSAGE, CHILD_OUTCOMES, ASKED),
        folder_loads(parent),
        estimator_behaviour(parent, RECORDS),
        asked_is_offered(parent, ["lines"]),
        runs_its_own_chain(parent, PARENT_MESSAGE, PARENT_OUTCOMES, ["lines"]),
    ]
    for result in results:
        _results_are_plain(result)
        assert result["passed"], result["reason"]
    # The checks leave nothing behind beside the folder they looked at, or in it.
    assert [path.name for path in beside.iterdir()] == ["lines_in_files_with_word"]
    def files(folder):
        return sorted(path.relative_to(folder) for path in folder.rglob("*") if "__pycache__" not in path.parts)

    assert files(parent) == files(PARENT)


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
    assert "credit.py" in result["reason"] and "MEANING" in result["reason"]
    # The other checks say why they could not look, rather than failing obscurely.
    assert "does not load" in asked_is_offered(folder, ["containing"])["reason"]
    assert "does not load" in runs_its_own_chain(folder, CHILD_MESSAGE, CHILD_OUTCOMES, ASKED)["reason"]


def test_credit_that_reads_more_established_as_less_is_told_apart(tmp_path):
    folder = _variant(
        tmp_path, "credit.py", 'MEANING = "files settled"\n\ndef credit(summary):\n    return -float(len(summary["settled"]))\n'
    )
    result = credit_responds(folder, MORE_ESTABLISHED_EACH, UNRELATED_PAIRS)
    assert not result["passed"]
    assert "more established reads as less" in result["reason"]
    assert "-1.0" in result["reason"]
    assert "unrelated" not in result["reason"]


def test_credit_that_moves_with_what_the_goal_is_not_about_is_told_apart(tmp_path):
    folder = _variant(
        tmp_path,
        "credit.py",
        'MEANING = "files settled"\n\ndef credit(summary):\n'
        '    return float(len(summary["settled"])) + 0.01 * len(summary["remarks"])\n',
    )
    result = credit_responds(folder, MORE_ESTABLISHED_EACH, UNRELATED_PAIRS)
    assert not result["passed"]
    assert "unrelated pair 1 as 1.01 and 1.02" in result["reason"]
    assert "reads as less" not in result["reason"]


def test_credit_that_never_rises_is_told_apart(tmp_path):
    folder = _variant(tmp_path, "credit.py", 'MEANING = "files settled"\n\ndef credit(summary):\n    return 0.0\n')
    result = credit_responds(folder, MORE_ESTABLISHED_EACH, UNRELATED_PAIRS)
    assert not result["passed"]
    assert "does not rise" in result["reason"]


def test_a_stop_rule_that_stops_while_credit_is_still_coming_is_told_apart(tmp_path):
    stop = (
        "def should_stop(fit_result, settings):\n"
        '    return fit_result["expected_next_gain"] < settings["worth"] or fit_result["credit_now"] >= settings["enough"]\n'
    )
    folder = _variant(tmp_path, "yield_estimator.py", _estimator({**SOUND_SETTINGS, "enough": 3.0}, stop))
    result = estimator_behaviour(folder, RECORDS)
    assert not result["passed"]
    assert "credit_still_coming record 1" in result["reason"]
    assert "stopped at go 3 while credit was still coming" in result["reason"]
    assert "nothing_coming" not in result["reason"] and "nothing_earned_yet" not in result["reason"]
    # It stops on what was earned, so it is not taken for a rule that counts goes.
    assert "whatever the gains were" not in result["reason"]


def test_a_stop_rule_that_never_stops_once_nothing_comes_is_told_apart(tmp_path):
    stop = "def should_stop(fit_result, settings):\n    return False\n"
    folder = _variant(tmp_path, "yield_estimator.py", _estimator(SOUND_SETTINGS, stop))
    result = estimator_behaviour(folder, RECORDS)
    assert not result["passed"]
    assert "nothing_coming record 1 it never stopped in 8 goes" in result["reason"]
    assert "still_coming" not in result["reason"] and "nothing_earned_yet" not in result["reason"]


def test_a_stop_rule_that_stops_before_anything_could_be_earned_is_told_apart(tmp_path):
    # Without the prior hope, a first go that earns nothing reads as nothing to come.
    folder = _variant(tmp_path, "yield_estimator.py", _estimator({**SOUND_SETTINGS, "prior_weight": 0.0}, SOUND_STOP))
    result = estimator_behaviour(folder, RECORDS)
    assert not result["passed"]
    assert "nothing_earned_yet record 1" in result["reason"]
    assert "stopped at go 1 before anything could have been earned" in result["reason"]
    assert "still_coming" not in result["reason"] and "nothing_coming" not in result["reason"]


# Meant as "stop after three goes without gain", it counts goes and never looks at the gains.
COUNTS_GOES = 'def should_stop(fit_result, settings):\n    return fit_result["goes"] >= settings["goes_without_gain"]\n'
RECORDS_A_COUNT_GETS_PAST = {key: RECORDS[key] for key in ("nothing_coming", "nothing_earned_yet")}


def test_a_stop_rule_that_stops_after_a_fixed_number_of_goes_whatever_the_gains_is_told_apart(tmp_path):
    sound = _variant(tmp_path / "sound", "yield_estimator.py", _estimator(SOUND_SETTINGS, SOUND_STOP))
    counting = _variant(
        tmp_path / "counting", "yield_estimator.py", _estimator({**SOUND_SETTINGS, "goes_without_gain": 3}, COUNTS_GOES)
    )
    # On these records alone both stop where nothing comes and not before anything could be earned.
    assert estimator_behaviour(sound, RECORDS_A_COUNT_GETS_PAST)["passed"]
    result = estimator_behaviour(counting, RECORDS_A_COUNT_GETS_PAST)
    _results_are_plain(result)
    assert not result["passed"]
    assert "should_stop stopped at go 3" in result["reason"] and "whatever the gains were" in result["reason"]
    assert set(result["seen"]["gains_or_count"]["stopped_at"]) == {3}
    # Its fit does follow the credits; only the stop rule counts.
    assert "depends only on how many goes" not in result["reason"]


def test_a_fit_that_answers_only_to_how_many_goes_there_are_is_told_apart(tmp_path):
    fit = (
        "def fit(record, settings):\n"
        '    hope = settings["prior_gain"] * settings["memory"] ** len(record)\n'
        '    return {"fitted": True, "expected_next_gain": hope, "upper": hope}\n'
    )
    folder = _variant(tmp_path, "yield_estimator.py", _estimator(SOUND_SETTINGS, SOUND_STOP, fit=fit))
    result = estimator_behaviour(folder, RECORDS_A_COUNT_GETS_PAST)
    assert not result["passed"]
    assert "depends only on how many goes there are" in result["reason"]
    assert result["seen"]["gains_or_count"]["same_fit_at_lengths"] == list(range(1, 9))


def test_an_estimator_that_is_never_fitted_is_told_apart(tmp_path):
    fit = 'def fit(record, settings):\n    return {"fitted": False, "expected_next_gain": None, "upper": None}\n'
    folder = _variant(tmp_path, "yield_estimator.py", _estimator(SOUND_SETTINGS, SOUND_STOP, fit=fit))
    result = estimator_behaviour(folder, RECORDS)
    assert not result["passed"]
    assert result["reason"].startswith("fit never returned fitted True on any record given")
    assert all(walked["fitted_from"] is None for kind in RECORDS for walked in result["seen"][kind])
    # A fit that is never fitted is not taken for one that counts goes.
    assert "depends only on how many goes" not in result["reason"]


def test_an_estimator_whose_fit_returns_the_wrong_form_is_told_apart(tmp_path):
    fit = 'def fit(record, settings):\n    return {"fitted": True, "expected_next_gain": 1.0}\n'
    folder = _variant(tmp_path, "yield_estimator.py", _estimator(SOUND_SETTINGS, SOUND_STOP, fit=fit))
    result = estimator_behaviour(folder, RECORDS)
    assert not result["passed"]
    assert "at go 1" in result["reason"] and "upper" in result["reason"]


@pytest.mark.parametrize("kind", ["credit_coming", "nothing"])
def test_a_record_of_an_unknown_kind_is_named(kind):
    result = estimator_behaviour(SOUND, {kind: [_record([1])]})
    assert not result["passed"]
    assert kind in result["reason"]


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
