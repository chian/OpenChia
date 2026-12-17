"""The checks that a folder's credit and stop rule follow its work, that it uses what it was built around, that its
own grader fills a sheet the root takes, and that a report's sheet row counts, each telling a sound folder from
one wrong in a single way.

The sound folder is ``error_by_command``: each go asks its model for one command and runs it, and the task reads the
errors it printed; its
credit is one minus the lowest error, and its stop rule reads the size of recent gains. ``error_credit_counts`` differs
only in a credit that is 1 once any error exists, and ``error_stop_counts_goes`` only in a stop rule that halves what
it expects every go. Other wrong folders are the sound one copied with one file rewritten.
"""

import asyncio
import json
import shutil
from pathlib import Path

import pytest

from gpal.episodic_workflow.episode_support.episode_folder_checks import (
    built_around_used,
    estimator_behaviour,
    reports_rows,
)
from gpal.episodic_workflow.episode_support.episode_folder_checks_work import (
    OWN_SHEET,
    credit_rises_with_better,
    own_grader_behaves,
    stop_holds_while_improving,
    work_of_a_command_counts,
)
from gpal.episodic_workflow.episode_support.episode_graders import questions_of
from gpal.episodic_workflow.episode_support.statistical_tests import scores_over_splits
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from gpal.episodic_workflow.root.design_child.task import OWN_GRADER_EXAMPLE
from gpal.episodic_workflow.root.messages.read_from_child import read_from_child
from episode_runtime.episode_folder import loaded
from episode_runtime.episode_folder_messages import message_problems

FOLDERS = Path(__file__).parent / "episode_folders"
SOUND = FOLDERS / "error_by_command"
CREDIT_COUNTS = FOLDERS / "error_credit_counts"
STOP_COUNTS_GOES = FOLDERS / "error_stop_counts_goes"
MESSAGE = {"settle": "which setting gives the lowest error", "for": "to choose one", "asked": ["lowest_error"], "given": {"folder": "model"}}


def measured(*errors):
    return {"command": "python3 measure.py", "errors": list(errors), "nothing_done": False}


BETTER = [[[measured(0.142)], [measured(0.131)]], [[measured(0.2), measured(0.142)], [measured(0.2), measured(0.131)]]]
IMPROVING = [measured(error) for error in (0.0619, 0.0594, 0.0578, 0.0567, 0.0545)]
PRINTED = [{"command": "python3 measure.py", "exit_code": 0, "output": "error 0.0619\n"}]
# What the go's model answers when it is asked for the next step.
ANSWERED = [{"command": "python3 measure.py --depth 3", "why": "the depth is the setting not yet tried"}]


def run(coroutine):
    return asyncio.run(coroutine)


def variant(tmp_path, file, text, source=SOUND):
    folder = tmp_path / source.name
    shutil.copytree(source, folder)
    (folder / file).write_text(text)
    return folder


# -- credit_rises_with_better --------------------------------------------------------------------------------------


def test_a_credit_that_reads_the_value_rises_with_a_better_result_and_one_that_counts_does_not():
    sound = run(credit_rises_with_better(SOUND, MESSAGE, BETTER))
    counting = run(credit_rises_with_better(CREDIT_COUNTS, MESSAGE, BETTER))

    assert sound["passed"] is True
    assert all(each["credit"][1] > each["credit"][0] for each in sound["seen"]["pairs"])
    assert counting["passed"] is False
    assert all(each["credit"][0] == each["credit"][1] for each in counting["seen"]["pairs"])
    assert "Pair 1" in counting["reason"] and "only counts" in counting["reason"]


@pytest.mark.parametrize(
    "pair",
    [
        [[measured(0.1)], [measured(0.1), measured(0.05)]],  # a measurement more, which a counting credit rewards
        [[measured(0.142)], [{**measured(0.131), "command": "python3 measure.py --again"}]],  # two differences
        [[measured(0.142)], [measured(0.142)]],  # no difference
    ],
)
def test_a_pair_that_differs_in_more_than_one_measured_number_is_not_tried(pair):
    seen = run(credit_rises_with_better(CREDIT_COUNTS, MESSAGE, [pair]))
    assert seen["passed"] is False and "not_tried" in seen["seen"]["pairs"][0]


# -- stop_holds_while_improving ------------------------------------------------------------------------------------


def test_a_stop_rule_that_reads_recent_gains_holds_while_the_work_improves_and_one_that_counts_goes_stops():
    sound = run(stop_holds_while_improving(SOUND, MESSAGE, IMPROVING))
    counting = run(stop_holds_while_improving(STOP_COUNTS_GOES, MESSAGE, IMPROVING))

    assert sound["passed"] is True and sound["seen"]["stopped_at"] is None
    assert counting["passed"] is False and counting["seen"]["stopped_at"] == 3
    assert "stopped at go 3" in counting["reason"]
    # The credits are the folder's own, worked out from the outcomes: they rise along the run.
    assert counting["seen"]["credits"] == sorted(counting["seen"]["credits"])


def test_the_sound_stop_rule_passes_the_estimator_check_too():
    def record(gains):
        entries, credit = [], 0.0
        for go, gain in enumerate(gains, start=1):
            entries.append({"go": go, "credit_before": credit, "credit_after": credit + gain, "outcome": {}})
            credit += gain
        return entries

    records = {
        "credit_still_coming": [record([0.01] * 6)],
        "nothing_coming": [record([0.01, 0.01] + [0.0] * 10)],
        "nothing_earned_yet": [record([0.0, 0.0])],
    }
    assert estimator_behaviour(SOUND, records)["passed"] is True
    assert estimator_behaviour(STOP_COUNTS_GOES, records)["passed"] is False


# -- work_of_a_command_counts -------------------------------------------------------------------------------------

# The sound task, but what it keeps of the measuring command is nothing: it reads a second command's output instead.
KEEPS_NOTHING_IT_PRINTED = (SOUND / "task.py").read_text().replace(
    '    ran = await tools["run_command"](chosen["command"])\n',
    '    await tools["run_command"](chosen["command"])\n    ran = await tools["run_command"]("cat model/notes.txt")\n',
)


def test_a_task_that_keeps_what_its_command_printed_lets_credit_rise_and_one_that_keeps_nothing_of_it_does_not(tmp_path):
    sound = run(work_of_a_command_counts(SOUND, MESSAGE, PRINTED, ANSWERED))
    folder = variant(tmp_path, "task.py", KEEPS_NOTHING_IT_PRINTED)
    own = run(work_of_a_command_counts(folder, MESSAGE, PRINTED, ANSWERED))

    assert sound["passed"] is True and sound["seen"]["credit_with"] > sound["seen"]["credit_without"]
    assert own["passed"] is False and own["seen"]["commands_run"] == 2
    assert own["seen"]["credit_with"] == own["seen"]["credit_without"]
    assert '"output"' in own["reason"]


def test_without_commands_given_no_go_is_tried_and_the_reason_says_what_to_give():
    seen = run(work_of_a_command_counts(SOUND, MESSAGE, []))
    assert seen["passed"] is False and '"commands"' in seen["reason"] and '"answers"' in seen["reason"]


def test_a_go_whose_ask_is_given_no_answer_runs_no_command_and_the_reason_says_to_give_answers():
    seen = run(work_of_a_command_counts(SOUND, MESSAGE, PRINTED))
    assert seen["passed"] is False and seen["seen"]["asks"] == 1 and seen["seen"]["commands_run"] == 0
    assert '"answers"' in seen["reason"]


# -- built_around_used ----------------------------------------------------------------------------------------------


def item(name, mark):
    return {"name": name, "kind": "tool", "what": f"{name} for the test", "how": "run it", "mark": mark}


# The sound folder's read_from_parent, accepting what it is built around as its parent hands it in every run.
ACCEPTS_SITUATION = (
    'ACCEPTS = {"folder": "where the settings are, inside the run\'s working folder", "situation": "what it is built around"}\n'
    'REQUIRED = ("folder",)\n\n\n'
    "def read_from_parent(message):\n"
    '    return {"from_parent": {"settle": message["settle"], "for": message["for"]}, **message["given"]}\n'
)


def accepting(tmp_path):
    return variant(tmp_path, "messages/read_from_parent.py", ACCEPTS_SITUATION)


def test_a_folder_uses_what_it_was_built_around_by_its_mark_and_names_what_it_does_not(tmp_path):
    folder = accepting(tmp_path)
    used = run(built_around_used(folder, [item("the measuring script", "measure.py")]))
    unused = run(built_around_used(folder, [item("the measuring script", "measure.py"), item("the rows", "data/rows.csv")]))

    assert used["passed"] is True
    assert unused["passed"] is False and "the rows" in unused["reason"] and "data/rows.csv" in unused["reason"]
    assert [bool(each["found_in"]) for each in unused["seen"]["items"]] == [True, False]


def test_whether_accepts_names_situation_is_seen_and_not_judged_since_the_message_is_taken_either_way(tmp_path):
    # Its parent hands the list under "given" in every run's message; a piece ACCEPTS does not name is taken too.
    items = [item("the measuring script", "measure.py")]
    unnamed = run(built_around_used(SOUND, items))
    naming = accepting(tmp_path)
    named = run(built_around_used(naming, items))
    message = {**MESSAGE, "given": {**MESSAGE["given"], "situation": items}}

    assert unnamed["seen"]["accepts_situation"] is False and named["seen"]["accepts_situation"] is True
    assert unnamed["passed"] is named["passed"] is True and "ACCEPTS" not in unnamed["reason"]
    with loaded(SOUND) as folder:
        assert message_problems(folder, message) == []
    with loaded(naming) as folder:
        assert message_problems(folder, message) == []


def test_a_mark_a_trial_go_hands_its_tools_counts_though_no_file_holds_it(tmp_path):
    # The task puts the folder it is given into its model's text: the mark is in no file, only in what a go said.
    message = {**MESSAGE, "given": {"folder": "settings_of_the_run"}}
    mark = [item("the settings", "settings_of_the_run")]
    folder = accepting(tmp_path)

    folder_only = run(built_around_used(folder, mark))
    with_goes = run(built_around_used(folder, mark, message, IMPROVING))

    assert folder_only["passed"] is False
    assert with_goes["passed"] is True and with_goes["seen"]["items"][0]["handed_on_in_a_trial_go"] is True


# -- own_grader_behaves ------------------------------------------------------------------------------------------------

OWN_GRADER = OWN_GRADER_EXAMPLE.split("\n\n\nless_sure", 1)[0] + "\n"
MEASUREMENTS = {"less_sure": [0.061, 0.058], "surer": [0.061, 0.058, 0.064, 0.059, 0.060]}


def with_grader(tmp_path, text):
    return variant(tmp_path, "largest_of_runs.py", text)


def test_a_folders_own_grader_that_fills_a_whole_sheet_and_grows_surer_passes(tmp_path):
    seen = own_grader_behaves(with_grader(tmp_path, OWN_GRADER), MEASUREMENTS)
    assert seen["passed"] is True
    graded = seen["seen"]["largest_of_runs.py"]
    assert graded["missing_parts"] == [] and graded["same_twice"] and graded["surer_is_more_certain"]


@pytest.mark.parametrize(
    "wrong, said",
    [
        (OWN_GRADER.replace('"certainty": runs / (runs + 1),', '"certainty": 0.9,'), "not higher"),
        (OWN_GRADER.replace('"certainty": runs / (runs + 1),', '"certainty": runs,'), "from 0 to 1"),
        (OWN_GRADER.replace('        "assumptions": ["every run is of the same program on the same data, with randomness of its own"],\n', ""), "assumptions"),
        (OWN_GRADER.replace("    errors = [float(error) for error in measurements]", "    import random\n    errors = [float(error) + random.random() for error in measurements]"), "pure"),
    ],
)
def test_a_folders_own_grader_wrong_in_one_way_is_told_what_to_change(tmp_path, wrong, said):
    seen = own_grader_behaves(with_grader(tmp_path, wrong), MEASUREMENTS)
    assert seen["passed"] is False and said in seen["reason"]


def test_without_measurements_the_grader_check_says_what_to_give(tmp_path):
    seen = own_grader_behaves(with_grader(tmp_path, OWN_GRADER), None)
    assert seen["passed"] is False and "grader_measurements" in seen["reason"] and "surer" in seen["reason"]


def test_a_folder_that_holds_its_own_grader_is_asked_the_questions_about_it(tmp_path):
    files = {path.name: path.read_text() for path in with_grader(tmp_path, OWN_GRADER).glob("*.py")}
    asked = [question["ask"] for question in questions_of("fit", files, {})]
    plain = [question["ask"] for question in questions_of("fit", {name: text for name, text in files.items() if name != "largest_of_runs.py"}, {})]
    assert len(asked) == len(plain) + 2 and any("own grader" in question for question in asked)


def _printed_in_one_go(output):
    """A run of one go whose one command, run through the library's run_command, printed ``output``."""

    printed = {"command": "python3 runs.py", "exit_code": 0, "output": output}
    call = {"call": 1, "tool": "run_command", "library": f"{run_command.__module__}.{run_command.__qualname__}",
            "arguments": {"command": printed["command"]}, "returned": printed}
    return [{"go": 1, "outcome": {"nothing_done": False}, "calls": [call]}]


def test_a_sheet_the_own_grader_check_passes_is_one_the_root_takes_when_a_command_printed_what_it_was_filled_from(tmp_path):
    """The check and the root's reader ask the same of a sheet of an Episode's own grader: what passes the one is
    taken by the other, given the report shows its measurements (the command and the printed lines that hold them),
    and a sheet the check names a part missing from is not."""

    folder = with_grader(tmp_path, OWN_GRADER)
    assert own_grader_behaves(folder, MEASUREMENTS)["passed"] is True
    namespace = {}
    exec(compile(OWN_GRADER, "largest_of_runs.py", "exec"), namespace)
    sheet = namespace["grade"](MEASUREMENTS["less_sure"])
    summary = {"measures": [{"name": "error", "meaning": "the largest error", "better": "lower", "without_work": 1.0, "target": 0.05,
                             "change_that_matters": 0.01, "weight": 1}], "episodes": {}}
    lines = [f"run error {error}" for error in MEASUREMENTS["less_sure"]]
    goes = _printed_in_one_go("".join(f"{line}\n" for line in lines))
    shown_by = {"command": goes[0]["calls"][0]["returned"]["command"], "line": lines}

    def taken(sheet):
        report = {"found": {"largest": {"measure": "error", "sheet": sheet, "go": 1, "shown_by": shown_by}}, "not_settled": {}, "needs": []}
        return read_from_child("built", report, summary, goes)["rows"]

    [row] = taken(sheet)
    assert row["certainty"] == sheet["certainty"] and row["graded_by"]
    for part in OWN_SHEET:
        lacking = {key: value for key, value in sheet.items() if key != part}
        assert taken(lacking) == [], part
        assert part in own_grader_behaves(with_grader(tmp_path / part, OWN_GRADER.replace(f'"{part}":', f'"no_{part}":')), MEASUREMENTS)["reason"]


# -- a sheet row ---------------------------------------------------------------------------------------------------------


# The lines a command printed holding the three scores a sheet row's sheet was filled from.
SCORES_SHOWN = {"command": "python3 evaluate.py", "line": ["fold 1: 0.81", "fold 2: 0.78", "fold 3: 0.84"]}


@pytest.mark.parametrize(
    "sheet, shown, counts",
    [
        (scores_over_splits([0.81, 0.78, 0.84]), SCORES_SHOWN, True),
        ({"value": 0.81}, SCORES_SHOWN, False),
        # The grader's sheet with nothing showing the command that printed its scores is only written to the parent.
        (scores_over_splits([0.81, 0.78, 0.84]), None, False),
    ],
)
def test_a_report_row_holding_the_sheet_a_grader_returned_counts_for_the_measure(tmp_path, sheet, shown, counts):
    row = {"measure": "error", "sheet": sheet, "go": 2, **({"shown_by": shown} if shown else {})}
    folder = variant(
        tmp_path,
        "messages/final_to_parent.py",
        'OFFERS = {"lowest_error": "the sheet of the scores"}\n\n\n'
        "def final_to_parent(summary, asked):\n"
        f'    return {{"found": {{"lowest_error": {json.dumps(row)}}}, "not_settled": {{}}, "needs": []}}\n',
    )
    seen = reports_rows(folder, [{"from_parent": {}, "folder": "model", "best": None}], ["lowest_error"], ["error"])
    assert seen["passed"] is counts
    assert len(seen["seen"][0]["sheet_rows"]) == 1
