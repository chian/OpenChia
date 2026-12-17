"""Whether what a task shows its model holds, for each choice of step, one answer written out whole that its own check
admits: the test answers_are_shown_written_out, made on scripted goes of small folders written into tmp_path.

Regression for a real run in which the model of an Episode whose instructions named its steps only in words answered
{"command": ...} with no "choice" 67 times of 74, every go refused; no scripted test had seen it.
"""

import asyncio
import json
import textwrap

import pytest

from gpal.episodic_workflow.episode_support import folder_tests
from gpal.episodic_workflow.episode_support.answers_shown import written_out
from gpal.episodic_workflow.episode_support.model_asking import Rejection, form_and_check
from gpal.episodic_workflow.root.design_child.messages import final_to_parent as design_report

NAME = "answers_are_shown_written_out"
TASK = "task.py"
STEPS = {"choices": {"run": {"requires": {"command": "text"}}, "read": {"requires": {"path": "text"}}}}

TASK_TEXT = """\
from gpal.episodic_workflow.episode_support.model_asking import Rejection, form_and_check

INSTRUCTIONS = WORDS
FORM, admit = form_and_check(DESCRIPTION)


async def go(summary, tools, children):
    try:
        answer = await tools["ask"]("chooses the next step", INSTRUCTIONS, f"done so far: {summary['done']}", admit, FORM)
    except Rejection as refused:
        return {"nothing_done": True, "refused": refused.detail}
    if answer.get("choice") == "read":
        read = await tools["read"](answer["path"])
        return {"did": "read", "text": read["text"]}
    ran = await tools["run"](answer.get("command") or "true")
    return {"did": "run", "output": ran["output"]}
"""

# The check refuses a path the run has not listed: something no answer written ahead of the run could know.
STATE_TASK_TEXT = """\
from gpal.episodic_workflow.episode_support.model_asking import Rejection, form_and_check

INSTRUCTIONS = WORDS


async def go(summary, tools, children):
    def listed(answer):
        if answer["choice"] == "read" and answer["path"] not in summary["listed"]:
            raise Rejection("not_listed", "path", "the path is one of the files listed so far")
        return answer

    form, admit = form_and_check(DESCRIPTION, then=listed)
    try:
        answer = await tools["ask"]("chooses the next step", INSTRUCTIONS, f"listed: {summary['listed']}", admit, form)
    except Rejection as refused:
        return {"nothing_done": True, "refused": refused.detail}
    if answer["choice"] == "read":
        read = await tools["read"](answer["path"])
        return {"did": "read", "text": read["text"]}
    ran = await tools["run"](answer["command"])
    return {"did": "run", "output": ran["output"]}
"""

FILES = {
    "goal.py": 'GOAL = "Look at what is in the folder."\nRESULT = "What each step showed."\n',
    "episode.py": textwrap.dedent(
        """\
        from gpal.episodic_workflow.episode_support.file_tools import read_file
        from gpal.episodic_workflow.episode_support.model_asking import ask_model
        from gpal.episodic_workflow.episode_support.terminal_command import run_command

        TOOLS = {"ask": ask_model, "run": run_command, "read": read_file}
        """
    ),
    "credit.py": 'MEANING = "How many goes did something."\n\n\ndef credit(summary):\n    return float(len(summary["done"]))\n',
    "yield_estimator.py": textwrap.dedent(
        """\
        FORMULA = "The expected gain of the next go is the mean gain of the goes so far."
        SETTINGS = {"worth": 0.5}


        def fit(record, settings):
            if not record:
                return {"fitted": False, "expected_next_gain": None, "upper": None}
            mean = sum(entry["credit_after"] - entry["credit_before"] for entry in record) / len(record)
            return {"fitted": True, "expected_next_gain": mean, "upper": mean}


        def should_stop(fit_result, settings):
            return fit_result["expected_next_gain"] < settings["worth"]
        """
    ),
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
            return {"topic": given["topic"], "listed": ["notes.txt"], "done": [dict(outcome) for outcome in outcomes if "did" in outcome]}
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
MESSAGE = {"settle": "what is in the folder", "for": "a test", "asked": ["done"], "given": {"topic": "the folder"}}

RUN = '{"choice": "run", "command": "ls -l"}'
READ = '{"choice": "read", "path": "notes.txt"}'


def _folder(tmp_path, words, description=STEPS, task=TASK_TEXT):
    folder = tmp_path / "looks"
    text = task.replace("WORDS", repr(words)).replace("DESCRIPTION", repr(description))
    for name, content in {**FILES, TASK: text}.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return folder


def _made(folder):
    result = asyncio.run(folder_tests.tests_after_change(folder, MESSAGE, None))
    return result, result["results"][NAME]


def test_instructions_that_name_the_steps_only_in_words_fail_and_say_which_choices_lack_an_answer(tmp_path):
    # The steps in words, an answer with no choice and one with a placeholder that is not JSON: none is an answer shown.
    words = (
        'Choose one step: "run" (run one command) or "read" (read a file). Give {"command": "ls"} to look, or '
        '{"choice": "read", "path": <the file>}.'
    )
    result, entry = _made(_folder(tmp_path, words))

    assert entry["made"] and entry["share"] == 0.0
    said = entry["by_file"][TASK]
    assert '"run"' in said and '"read"' in said
    assert said in result["by_file"][TASK]
    assert entry["numbers"]["choices_without_an_answer_shown"] == entry["numbers"]["choices"] == len(STEPS["choices"])


def test_an_answer_written_out_that_its_own_check_refuses_fails_with_the_checks_reason(tmp_path):
    refused_answer = {"choice": "run", "why": "to look"}
    words = f"Answer with one JSON object, such as {READ} or {{\"choice\": \"run\", \"why\": \"to look\"}}."
    _, admit = form_and_check(STEPS)
    with pytest.raises(Rejection) as refusal:
        admit(dict(refused_answer))

    _, entry = _made(_folder(tmp_path, words))

    assert 0.0 < entry["share"] < 1.0
    said = entry["by_file"][TASK]
    assert refusal.value.detail in said and '"why": "to look"' in said
    assert entry["numbers"]["answers_refused"] == 1


def test_an_admitted_answer_written_out_for_each_choice_meets_the_test_and_one_choice_short_does_not(tmp_path):
    _, met = _made(_folder(tmp_path / "each", f"Answer with one JSON object, such as {RUN} or {READ}."))
    _, short = _made(_folder(tmp_path / "short", f"Answer with one JSON object, such as {RUN}."))

    assert met["share"] == 1.0 and TASK not in met["by_file"]
    assert short["share"] < met["share"] and '"read"' in short["by_file"][TASK] and '"run"' not in short["by_file"][TASK]


def test_a_form_with_no_choices_meets_the_test_with_one_admitted_answer_shown(tmp_path):
    description = {"requires": {"command": "text"}}
    _, shown = _made(_folder(tmp_path / "shown", 'Give one command, as {"command": "ls -l"}.', description))
    _, not_shown = _made(_folder(tmp_path / "not_shown", "Give one command as JSON.", description))

    assert shown["share"] == 1.0 and TASK not in shown["by_file"]
    assert not_shown["share"] == 0.0 and TASK in not_shown["by_file"]


def test_a_check_that_refuses_for_what_only_the_run_knows_is_not_held_against_the_answer_written_out(tmp_path):
    # The check refuses a path the run has not listed; data.csv is a sound answer the run had not listed.
    unlisted = '{"choice": "read", "path": "data.csv"}'
    _, entry = _made(_folder(tmp_path, f"Answer with one JSON object, such as {RUN} or {unlisted}.", task=STATE_TASK_TEXT))

    assert entry["share"] == 1.0 and TASK not in entry["by_file"]


def test_a_folder_that_fails_the_test_is_not_reported_ready_by_the_designing_episode(tmp_path):
    result, entry = _made(_folder(tmp_path, 'Choose "run" or "read".'))
    summary = {
        "given": {"name": "looks"},
        "files": {TASK: {"loads": True, "text": "x = 1\n"}},
        "levels": result["levels"],
        "tests": {"results": {NAME: entry}},
        "real_run": {"go": 3, "goes": 4, "ended_by": "yield_stop", "changes_since": 0, "results": {}},
        "goes": [],
    }

    is_ready, said = design_report.ready(summary)
    assert not is_ready and entry["by_file"][TASK].rstrip(".") in said


def test_every_json_object_written_out_is_found_nested_ones_too_and_nothing_else():
    text = 'Say {"a": {"b": 1}} or {not json} or {"c": "{\\"d\\": 2}"} and [ {"e": [1, 2]} ].'

    assert written_out(text) == [{"a": {"b": 1}}, {"b": 1}, {"c": '{"d": 2}'}, {"e": [1, 2]}]
    assert written_out(None) == [] and written_out("{ unbalanced") == []


def test_every_refused_answer_is_named_and_those_refused_for_one_reason_are_said_together(tmp_path):
    refused = [{"choice": "run", "why": f"reason {n}"} for n in range(6)]
    written = " ".join(json.dumps(answer) for answer in refused)
    _, entry = _made(_folder(tmp_path, f"Answer with one JSON object, such as {READ} or {written}."))

    said = entry["by_file"][TASK]
    assert entry["numbers"]["answers_refused"] == len(refused)
    for answer in refused:
        assert json.dumps(answer) in said
    assert "more answers" not in said
    _, admit = form_and_check(STEPS)
    with pytest.raises(Rejection) as refusal:
        admit(dict(refused[0]))
    assert said.count(refusal.value.detail) == 1

