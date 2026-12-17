"""The prebuilt tests of whether a built Episode keeps, pays for and reports what its run found and handed in
(``results_kept``).

Regression for real benchmark runs of hand-built designs: credit that paid for evidence with nothing handed in; lines
the last go returned reported as not looked at; the latest result reported in place of the best; what was found
reported under not_settled because nothing was handed in. Each folder is written into pytest's tmp_path from the files
of a small invented Episode that runs a command or hands in a note a go, with one file changed where a test needs the
fault. No model service is called and no command is run: scripted goes answer every ask and every command. The
contracts: the sound folder meets each test, and each folder with the fault fails it, told under the file at fault.
"""

import asyncio
import textwrap

import pytest

from gpal.episodic_workflow.episode_support import folder_tests
from gpal.episodic_workflow.episode_support.results_kept import (
    BEST,
    CREDIT_FOR_RESULT,
    FOUND_HELD,
    LAST_GO,
    Waits,
    best_not_latest,
    credit_for_result,
    found_held,
    hand_in_runs,
    last_go_read,
)
from episode_runtime.episode_folder import loaded

TASK, CREDIT, SUMMARY, REPORT = "task.py", "credit.py", "messages/internal_summary.py", "messages/final_to_parent.py"

TASK_TEXT = '''\
from gpal.episodic_workflow.episode_support.model_asking import Rejection, RequestRefused

FORM = {
    "type": "object",
    "properties": {"choice": {"type": "string", "enum": ["run", "hand_in", "probe", "check"]}, "command": {"type": "string"}},
    "required": ["choice", "command"],
}


def admit(value):
    return value


async def go(summary, tools, children):
    try:
        answer = await tools["ask"]("step", "Choose the next step.", f"found so far: {summary['found']}", admit, FORM)
    except (Rejection, RequestRefused) as refused:
        return {"refused": str(refused)}
    if answer["choice"] == "hand_in":
        wrote = await tools["write"]("answer.txt", "\\n".join(summary["found"]) + "\\n")
        return {"did": "hand_in", "error": wrote["error"]}
    ran = await tools["run"](f"{answer['command']} {answer['choice']}")
    return {"did": "run", "command": ran["command"], "exit_code": ran["exit_code"], "output": ran["output"]}
'''

SUMMARY_TEXT = '''\
import re

SCORE = re.compile(r"^score: ([0-9.]+)")


def internal_summary(given, outcomes):
    found, scores, handed_in = [], [], False
    for at, outcome in enumerate(outcomes):
        if outcome.get("did") == "hand_in":
            handed_in = handed_in or outcome["error"] is None
        elif outcome.get("did") == "run" and outcome["exit_code"] == 0 AND_READ:
            for line in outcome["output"].splitlines():
                score = SCORE.match(line)
                if score:
                    scores.append(float(score.group(1)))
                elif line not in found:
                    found.append(line)
    return {"topic": given["topic"], "found": found, "score": BEST, "handed_in": handed_in}
'''


def _summary(best="max(scores) if scores else None", read=""):
    return SUMMARY_TEXT.replace("BEST", best).replace("AND_READ", read)


REPORT_TEXT = '''\
OFFERS = {"answer": "the lines the logs hold about the question, themselves", "score": "the best score measured"}


def final_to_parent(summary, asked):
    found, not_settled = {}, {}
    if summary["found"]:
        FOUND
    else:
        not_settled["answer"] = "nothing_there"
    if summary["score"] is not None:
        found["score"] = summary["score"]
    return {
        "found": {piece: value for piece, value in found.items() if piece in asked},
        "not_settled": {piece: value for piece, value in not_settled.items() if piece in asked},
        "needs": [] if summary["handed_in"] else [{"what": "answer.txt handed in", "why": "it was not written"}],
    }
'''


def _report(found='found["answer"] = summary["found"]'):
    return REPORT_TEXT.replace("FOUND", found)


CREDIT_TEXT = '''\
MEANING = "How good the answer handed in is: nothing until answer.txt is written, then one more than the best score."


def credit(summary):
    if not summary["handed_in"]:
        return 0.0
    return 1.0 + (summary["score"] or 0.0)
'''

FILES = {
    "goal.py": 'GOAL = "Find what the logs say about why the backup stops."\nRESULT = "The note answer.txt, written with the lines found."\n',
    "episode.py": textwrap.dedent(
        """\
        from gpal.episodic_workflow.episode_support.file_tools import write_file
        from gpal.episodic_workflow.episode_support.model_asking import ask_model
        from gpal.episodic_workflow.episode_support.terminal_command import run_command

        TOOLS = {"ask": ask_model, "run": run_command, "write": write_file}
        """
    ),
    TASK: TASK_TEXT,
    CREDIT: CREDIT_TEXT,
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
    SUMMARY: _summary(),
    REPORT: _report(),
}

MESSAGE = {"settle": "why the nightly backup stops", "for": "a test", "asked": ["answer", "score"], "given": {"topic": "backups"}}

# Each fault, by the file that holds it.
CREDIT_PAYS_FOR_EVIDENCE = {CREDIT: CREDIT_TEXT.replace('    if not summary["handed_in"]:\n        return 0.0\n', "").replace("1.0 + (", 'len(summary["found"]) + (')}
# The lines of a go are read by the next go: those of the last go are never read.
LAST_LINES_NEVER_READ = {SUMMARY: _summary(read="and at < len(outcomes) - 1")}
KEEPS_THE_LATEST = {SUMMARY: _summary(best="scores[-1] if scores else None")}
NOT_SETTLED_UNTIL_HANDED_IN = {
    REPORT: _report(
        found='if summary["handed_in"]:\n            found["answer"] = summary["found"]\n        else:\n'
        '            not_settled["answer"] = f"not handed in yet; found so far: {summary[\'found\']}"'
    )
}


def write_folder(tmp_path, changed=None):
    folder = tmp_path / "backups"
    for name, text in {**FILES, **(changed or {})}.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return folder


def made(path, test):
    with loaded(path) as folder:
        return test(folder, MESSAGE)


def _credit(folder, message):
    return credit_for_result(hand_in_runs(folder, message))


def _held(folder, message):
    return found_held(hand_in_runs(folder, message))


TESTS = {CREDIT_FOR_RESULT: _credit, LAST_GO: last_go_read, BEST: best_not_latest, FOUND_HELD: _held}


@pytest.mark.parametrize("name", list(TESTS))
def test_the_sound_folder_meets_each_test(tmp_path, name):
    share, by_file, _, seen = made(write_folder(tmp_path), TESTS[name])

    assert share == 1.0 and by_file == {} and seen == {}


@pytest.mark.parametrize(
    ("name", "changed", "where"),
    [
        (CREDIT_FOR_RESULT, CREDIT_PAYS_FOR_EVIDENCE, CREDIT),
        (LAST_GO, LAST_LINES_NEVER_READ, SUMMARY),
        (BEST, KEEPS_THE_LATEST, SUMMARY),
        (FOUND_HELD, NOT_SETTLED_UNTIL_HANDED_IN, REPORT),
    ],
)
def test_a_folder_with_the_fault_fails_the_test_under_the_file_at_fault(tmp_path, name, changed, where):
    share, by_file, _, seen = made(write_folder(tmp_path, changed), TESTS[name])

    assert share < 1.0 and list(by_file) == [where]
    assert seen[where]


def test_credit_paid_for_evidence_is_told_with_both_credits(tmp_path):
    share, by_file, numbers, _ = made(write_folder(tmp_path, CREDIT_PAYS_FOR_EVIDENCE), _credit)

    assert numbers["credit_with_evidence"] > numbers["credit_with_nothing"]
    said = by_file[CREDIT]
    assert f"{numbers['credit_with_evidence']:g}" in said and f"{numbers['credit_with_nothing']:g}" in said and "answer.txt" in said


def test_the_report_carries_the_result_the_folders_own_credit_pays_more_whichever_number_it_is(tmp_path):
    # A credit that pays more for a lower score makes the lower one the better: the test follows the folder's credit.
    lower_is_better = {CREDIT: CREDIT_TEXT.replace('1.0 + (summary["score"] or 0.0)', '2.0 - (summary["score"] or 0.0)')}
    keeps_min = {SUMMARY: _summary(best="min(scores) if scores else None")}

    met = made(write_folder(tmp_path / "min", {**lower_is_better, **keeps_min}), best_not_latest)
    missed = made(write_folder(tmp_path / "max", lower_is_better), best_not_latest)

    assert met[0] == 1.0
    assert missed[0] == 0.0 and missed[2]["credit_of_the_better"] > missed[2]["credit_of_the_worse"]


def test_a_folder_that_names_no_result_file_and_writes_nothing_is_not_tried_for_credit_paid_for_evidence(tmp_path):
    no_hand_in = {
        "goal.py": 'GOAL = "Find what the logs say."\nRESULT = "The lines found, themselves."\n',
        TASK: TASK_TEXT.replace('"enum": ["run", "hand_in", "probe", "check"]', '"enum": ["run", "probe", "check"]'),
    }
    with pytest.raises(Waits):
        made(write_folder(tmp_path, no_hand_in), _credit)


def test_a_credit_that_gives_two_results_the_same_waits_for_one_that_tells_them_apart(tmp_path):
    counts_lines = {CREDIT: 'MEANING = "How many lines were found."\n\n\ndef credit(summary):\n    return float(len(summary["found"]))\n'}
    with pytest.raises(Waits):
        made(write_folder(tmp_path, counts_lines), best_not_latest)


def test_the_designing_episodes_tests_make_all_four_and_say_each_fault_under_its_file(tmp_path):
    path = write_folder(tmp_path, {**CREDIT_PAYS_FOR_EVIDENCE, **NOT_SETTLED_UNTIL_HANDED_IN})
    results = asyncio.run(folder_tests.tests_after_change(path, MESSAGE, None))["results"]

    assert results[CREDIT_FOR_RESULT]["made"] and results[CREDIT_FOR_RESULT]["share"] == 0.0 and CREDIT in results[CREDIT_FOR_RESULT]["by_file"]
    assert results[FOUND_HELD]["made"] and results[FOUND_HELD]["share"] == 0.0 and REPORT in results[FOUND_HELD]["by_file"]
    assert results[LAST_GO]["share"] == 1.0 and results[BEST]["share"] == 1.0
