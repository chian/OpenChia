"""The prebuilt test of whether a built Episode's report carries a way tried that could not be done
(``failures_reported``).

Regression for a recorded MLE-bench run: a built Episode twice failed to load a model that is not available offline,
found every asked piece by other means, and reported nothing of the failure. Each folder is written into pytest's
tmp_path from the files of a small Episode that runs one command a go and reports what its successful commands
printed, with one file changed where a test needs the failure lost there. No model service is called and no command
is run: scripted goes answer every ask and every command. The contracts: a report that carries the failure's words,
with the asked pieces found, meets the test; a folder that drops them fails it, told the file where they were lost and
what was dropped; and a change to final_to_parent makes it again.
"""

import asyncio
import textwrap

import pytest

from gpal.episodic_workflow.episode_support import folder_tests
from gpal.episodic_workflow.episode_support.failures_reported import NAME, failures_reported_made
from gpal.episodic_workflow.episode_support.scripted_goes import WAY_FAILURE_LINE
from episode_runtime.episode_folder import loaded

TASK, SUMMARY, REPORT = "task.py", "messages/internal_summary.py", "messages/final_to_parent.py"

TASK_TEXT = '''\
FORM = {
    "type": "object",
    "properties": {"choice": {"type": "string", "enum": ["run", "probe", "check"]}, "command": {"type": "string"}},
    "required": ["choice", "command"],
}


def admit(value):
    return value


async def go(summary, tools, children):
    answer = await tools["ask"]("step", "Choose the next command.", f"tried so far: {summary['tried']}", admit, FORM)
    ran = await tools["run"](f"{answer['command']} {answer['choice']}")
    return {"command": ran["command"], KEPT}
'''


def _task(kept='"exit_code": ran["exit_code"], "output": ran["output"]'):
    return TASK_TEXT.replace("KEPT", kept)


SUMMARY_TEXT = '''\
def internal_summary(given, outcomes):
    found, failed, tried = [], [], []
    for outcome in outcomes:
        tried.append(outcome["command"])
        if outcome["exit_code"] == 0:
            found += [line for line in outcome.get("output", "").splitlines() if line not in found]
        else:
            failed.append({"what": outcome["command"], "why": outcome.get("output", "").strip() or f"exit code {outcome['exit_code']}"})
    return {"topic": given["topic"], "tried": tried, "found": found, "failed": KEPT_FAILED}
'''


def _summary(kept_failed="failed"):
    return SUMMARY_TEXT.replace("KEPT_FAILED", kept_failed)


REPORT_TEXT = '''\
OFFERS = {"answer": "the lines the logs hold about the question, themselves"}


def final_to_parent(summary, asked):
    found = {"answer": summary["found"]} if summary["found"] else {}
    not_settled = {} if found else {"answer": "nothing_there"}
    needs = [{"what": f"{failed['what']} made where it can run", "why": failed["why"]} for failed in summary["failed"] WHEN]
    return {
        "found": {piece: value for piece, value in found.items() if piece in asked},
        "not_settled": {piece: value for piece, value in not_settled.items() if piece in asked},
        "needs": needs,
    }
'''


def _report(when=""):
    return REPORT_TEXT.replace("WHEN", when)


FILES = {
    "goal.py": 'GOAL = "Find what the logs say about the question."\nRESULT = "The lines found, themselves."\n',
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
    SUMMARY: _summary(),
    REPORT: _report(),
}

MESSAGE = {"settle": "which job timed out in the logs", "for": "a test", "asked": ["answer"], "given": {"topic": "timeouts"}}

# The failure lost, each by the file that loses it.
REPORT_DROPS_IT_WHEN_FOUND = {REPORT: _report(when='if not summary["found"]')}
SUMMARY_DROPS_IT = {SUMMARY: _summary(kept_failed="[]")}
TASK_KEEPS_ONLY_THE_EXIT_CODE = {TASK: _task(kept='"exit_code": ran["exit_code"], "output": ran["output"] if ran["exit_code"] == 0 else ""')}


def write_folder(tmp_path, changed=None):
    folder = tmp_path / "logs"
    for name, text in {**FILES, **(changed or {})}.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return folder


def made_of(path, message=MESSAGE):
    with loaded(path) as folder:
        return failures_reported_made(folder, message)


def test_a_report_that_carries_the_failure_with_the_asked_pieces_found_meets_the_test(tmp_path):
    share, by_file, numbers, seen = made_of(write_folder(tmp_path))

    assert share == 1.0 and by_file == {} and seen == {}
    # The run went on after the failure and found every asked piece by other means.
    assert numbers["asked_found"] == numbers["asked"] == len(MESSAGE["asked"])


@pytest.mark.parametrize(
    ("changed", "where"),
    [(REPORT_DROPS_IT_WHEN_FOUND, REPORT), (SUMMARY_DROPS_IT, SUMMARY), (TASK_KEEPS_ONLY_THE_EXIT_CODE, TASK)],
)
def test_a_folder_that_drops_the_failure_fails_and_is_told_where_and_what_was_dropped(tmp_path, changed, where):
    share, by_file, numbers, seen = made_of(write_folder(tmp_path, changed))

    assert share == 0.0 and list(by_file) == [where]
    said = by_file[where]
    # It names what was dropped: the step that failed and the words it printed, though the asked pieces were found.
    assert "run_command came back failed" in said and WAY_FAILURE_LINE in said
    assert numbers["asked_found"] == numbers["asked"] and f"{numbers['asked_found']} of the {numbers['asked']} asked pieces are found" in said
    assert seen[where] and WAY_FAILURE_LINE in seen[where][0]


def test_a_change_to_final_to_parent_makes_the_test_again_and_a_change_elsewhere_keeps_it(tmp_path):
    path = write_folder(tmp_path, REPORT_DROPS_IT_WHEN_FOUND)
    before = asyncio.run(folder_tests.tests_after_change(path, MESSAGE, None))
    assert before["results"][NAME]["made"] and before["results"][NAME]["share"] == 0.0

    (path / REPORT).write_text(FILES[REPORT], encoding="utf-8")
    elsewhere = asyncio.run(folder_tests.tests_after_change(path, MESSAGE, ["credit.py"], before["results"]))["results"][NAME]
    fixed = asyncio.run(folder_tests.tests_after_change(path, MESSAGE, [REPORT], before["results"]))["results"][NAME]

    assert elsewhere["kept"] and elsewhere["share"] == before["results"][NAME]["share"]
    assert fixed["made"] and not fixed["kept"] and fixed["share"] == 1.0 and fixed["by_file"] == {}
