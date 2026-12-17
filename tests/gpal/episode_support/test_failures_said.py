"""The prebuilt tests of whether a built Episode reads what went wrong, says it and goes on (``failures_said``).

Regression for real benchmark runs of hand-built designs: an error a program printed with exit code 0 taken as
success; JSON objects printed run together read as one record or none; a refusal of the model dropped, so the model
was asked the same way again and the parent never heard of it; a go that raised on a refusal, ending the run with no
report. Each folder is written into pytest's tmp_path from the files of a small invented Episode that runs one
command a go, with one file changed where a test needs the fault. No model service is called and no command is run:
scripted goes answer every ask and every command. The contracts: the sound folder meets each test, and each folder
with the fault fails it, told under the file at fault.
"""

import asyncio
import textwrap

import pytest

from gpal.episodic_workflow.episode_support import folder_tests
from gpal.episodic_workflow.episode_support.failures_said import (
    OUTPUT_READ,
    REFUSAL_SAID,
    RETURNS_ON_REFUSAL,
    output_read,
    refusal_said,
    refusing_runs,
    returns_on_refusal,
)
from gpal.episodic_workflow.episode_support.scripted_goes import QUIET_FAILURE_LINE, REFUSED_ANSWER_LINE, REFUSED_ASK_LINE
from episode_runtime.episode_folder import loaded

TASK, SUMMARY, REPORT = "task.py", "messages/internal_summary.py", "messages/final_to_parent.py"

TASK_TEXT = '''\
import json
import re

from gpal.episodic_workflow.episode_support.model_asking import Rejection, RequestRefused

FORM = {
    "type": "object",
    "properties": {"choice": {"type": "string", "enum": ["run", "probe", "check"]}, "command": {"type": "string"}},
    "required": ["choice", "command"],
}
ERROR = re.compile(r"^\\w*(Error|Exception)\\b")


def admit(value):
    return value


def records_in(text):
    """Each JSON object the text holds, read in turn; none when it is no JSON."""
    found, at, decoder, text = [], 0, json.JSONDecoder(), text.strip()
    while at < len(text):
        try:
            value, at = decoder.raw_decode(text, at)
        except ValueError:
            return found
        found.append(value)
        while at < len(text) and text[at].isspace():
            at += 1
    return found


def one_object(text):
    """The text read as one JSON object; none when it is not one."""
    try:
        return [json.loads(text)]
    except ValueError:
        return []


def shown(summary):
    said = f"found so far: {summary['found']}"
    if summary["refused"]:
        said += f"\\nYour last ask was refused: {summary['refused']}"
    return said


async def go(summary, tools, children):
    try:
        answer = await tools["ask"]("step", "Choose the next command.", shown(summary), admit, FORM)
    except CAUGHT as refused:
        return {"refused": str(refused)}
    ran = await tools["run"](f"{answer['command']} {answer['choice']}")
    failed = ran["exit_code"] != 0 FAILED
    return {"command": ran["command"], "failed": failed, "output": ran["output"], "records": READ(ran["output"])}
'''


def _task(caught="(Rejection, RequestRefused)", failed='or any(ERROR.match(line) for line in ran["output"].splitlines())', read="records_in"):
    return TASK_TEXT.replace("CAUGHT", caught).replace("FAILED", failed).replace("READ", read)


SHOWS_THE_REFUSAL = """    if summary["refused"]:
        said += f"\\nYour last ask was refused: {summary['refused']}"
"""


SUMMARY_TEXT = '''\
def internal_summary(given, outcomes):
    found, failed, records, refused = [], [], [], None
    for outcome in outcomes:
        if "refused" in outcome:
            refused = outcome["refused"]
            continue
        refused = None
        if outcome["failed"]:
            failed.append({"what": outcome["command"], "why": outcome["output"].strip()})
            continue
        records += outcome["records"]
        found += [line for line in outcome["output"].splitlines() if line not in found]
    refusals = [outcome["refused"] for outcome in outcomes if "refused" in outcome]
    return {"topic": given["topic"], "found": found, "failed": failed, "records": records, "refused": refused, "refusals": refusals[-1:]}
'''


REPORT_TEXT = '''\
OFFERS = {"answer": "the lines the logs hold about the question, themselves"}


def final_to_parent(summary, asked):
    found = {"answer": summary["found"]} if summary["found"] else {}
    not_settled = {} if found else {"answer": "nothing_there"}
    needs = [{"what": f"{failed['what']} made where it can run", "why": f"could_not_look: {failed['why']}"} for failed in summary["failed"]]
    needs += [{"what": "an ask the model takes", "why": refusal} for refusal in REFUSALS]
    return {
        "found": {piece: value for piece, value in found.items() if piece in asked},
        "not_settled": {piece: value for piece, value in not_settled.items() if piece in asked},
        "needs": needs,
    }
'''


def _report(refusals='summary["refusals"]'):
    return REPORT_TEXT.replace("REFUSALS", refusals)


FILES = {
    "goal.py": 'GOAL = "Find what the logs say about why the import stalls."\nRESULT = "The lines found, themselves."\n',
    "episode.py": textwrap.dedent(
        """\
        from gpal.episodic_workflow.episode_support.model_asking import ask_model
        from gpal.episodic_workflow.episode_support.terminal_command import run_command

        TOOLS = {"ask": ask_model, "run": run_command}
        """
    ),
    TASK: _task(),
    "credit.py": 'MEANING = "How many lines were found."\n\n\ndef credit(summary):\n    return float(len(summary["found"]))\n',
    "yield_estimator.py": textwrap.dedent(
        """\
        FORMULA = "The expected gain of the next go is the mean gain of the goes so far, never below the floor."
        SETTINGS = {"worth": 0.01, "floor": 0.5}


        def fit(record, settings):
            if not record:
                return {"fitted": False, "expected_next_gain": None, "upper": None}
            mean = sum(entry["credit_after"] - entry["credit_before"] for entry in record) / len(record)
            return {"fitted": True, "expected_next_gain": max(mean, settings["floor"]), "upper": max(mean, settings["floor"])}


        def should_stop(fit_result, settings):
            return fit_result["expected_next_gain"] < settings["worth"]
        """
    ),
    "messages/read_from_parent.py": 'ACCEPTS = {"topic": "what is looked for"}\nREQUIRED = ("topic",)\n\n\ndef read_from_parent(message):\n    return dict(message["given"])\n',
    SUMMARY: SUMMARY_TEXT,
    REPORT: _report(),
}

MESSAGE = {"settle": "why the weekly import stalls", "for": "a test", "asked": ["answer"], "given": {"topic": "imports"}}

# Each fault, by the file that holds it.
FAILURE_BY_EXIT_CODE_ONLY = {TASK: _task(failed="")}
ONE_OBJECT_A_COMMAND = {TASK: _task(read="one_object")}
REFUSAL_NOT_SHOWN = {TASK: _task().replace(SHOWS_THE_REFUSAL, "")}
REFUSAL_NOT_IN_NEEDS = {REPORT: _report(refusals="[]")}
RAISES_ON_A_REFUSED_ASK = {TASK: _task(caught="Rejection")}


def write_folder(tmp_path, changed=None):
    folder = tmp_path / "imports"
    for name, text in {**FILES, **(changed or {})}.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return folder


def made(path, test):
    with loaded(path) as folder:
        return test(folder, MESSAGE)


def _refusal_said(folder, message):
    return refusal_said(folder, message, refusing_runs(folder, message))


def _returns(folder, message):
    return returns_on_refusal(refusing_runs(folder, message))


TESTS = {OUTPUT_READ: output_read, REFUSAL_SAID: _refusal_said, RETURNS_ON_REFUSAL: _returns}


@pytest.mark.parametrize("name", list(TESTS))
def test_the_sound_folder_meets_each_test(tmp_path, name):
    share, by_file, numbers, seen = made(write_folder(tmp_path), TESTS[name])

    assert share == 1.0 and by_file == {} and seen == {}, by_file
    if name == OUTPUT_READ:
        # Both parts were made: the folder runs commands, and reads a JSON object a command printed as a record.
        assert numbers["parts"] == 2


@pytest.mark.parametrize(
    ("name", "changed", "where"),
    [
        (OUTPUT_READ, FAILURE_BY_EXIT_CODE_ONLY, REPORT),
        (OUTPUT_READ, ONE_OBJECT_A_COMMAND, TASK),
        (REFUSAL_SAID, REFUSAL_NOT_SHOWN, TASK),
        (REFUSAL_SAID, REFUSAL_NOT_IN_NEEDS, REPORT),
        (RETURNS_ON_REFUSAL, RAISES_ON_A_REFUSED_ASK, TASK),
    ],
)
def test_a_folder_with_the_fault_fails_the_test_under_the_file_at_fault(tmp_path, name, changed, where):
    share, by_file, _, seen = made(write_folder(tmp_path, changed), TESTS[name])

    assert share < 1.0 and list(by_file) == [where], by_file
    assert seen[where]


def test_an_error_printed_with_exit_code_0_is_told_with_its_words(tmp_path):
    _, by_file, numbers, seen = made(write_folder(tmp_path, FAILURE_BY_EXIT_CODE_ONLY), output_read)

    assert numbers["in_needs"] is False and "exit code 0" in by_file[REPORT]
    assert any(QUIET_FAILURE_LINE in line for line in seen[REPORT])


def test_objects_run_together_are_counted_as_records_read(tmp_path):
    _, _, sound, _ = made(write_folder(tmp_path / "sound"), output_read)
    _, _, one, _ = made(write_folder(tmp_path / "one", ONE_OBJECT_A_COMMAND), output_read)

    assert sound["records_read"] == sound["records_printed"] > 1
    assert one["records_read"] < one["records_printed"]


@pytest.mark.parametrize("words", [REFUSED_ANSWER_LINE, REFUSED_ASK_LINE])
def test_each_refusal_left_out_of_the_next_ask_is_named_with_its_words(tmp_path, words):
    share, by_file, numbers, _ = made(write_folder(tmp_path, REFUSAL_NOT_SHOWN), _refusal_said)

    assert words in by_file[TASK] and "the next ask shown to the model" in by_file[TASK]
    # The report's needs still hold each refusal, so half the places are reached.
    assert numbers["reached"] == numbers["places"] / 2 and share == 0.5


def test_a_go_that_raises_on_a_refused_ask_is_told_and_the_one_that_catches_an_unusable_answer_is_not(tmp_path):
    share, by_file, numbers, _ = made(write_folder(tmp_path, RAISES_ON_A_REFUSED_ASK), _returns)

    assert numbers == {"runs": 2, "raised": 1} and share == 0.5
    assert "RequestRefused" in by_file[TASK] and "no report" in by_file[TASK]


def test_the_designing_episodes_tests_make_all_three_and_a_change_to_the_task_makes_them_again(tmp_path):
    path = write_folder(tmp_path, RAISES_ON_A_REFUSED_ASK)
    before = asyncio.run(folder_tests.tests_after_change(path, MESSAGE, None))["results"]
    assert before[RETURNS_ON_REFUSAL]["made"] and before[RETURNS_ON_REFUSAL]["share"] == 0.5

    (path / TASK).write_text(FILES[TASK], encoding="utf-8")
    after = asyncio.run(folder_tests.tests_after_change(path, MESSAGE, [TASK], before))["results"]

    for name in TESTS:
        assert after[name]["made"] and not after[name]["kept"] and after[name]["share"] == 1.0, (name, after[name])
