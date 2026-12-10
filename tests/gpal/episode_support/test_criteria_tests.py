"""Criteria tests: whether an Episode folder, and a run of it, carry the criteria its request hands over.

Each folder is written into pytest's tmp_path from the files of a small Episode that searches with a tool marked
"lit-tool", with one file changed where a test needs it; real runs are goes built by hand in the runner's shape.
"""

import asyncio
import json
import math
import shutil
import textwrap

import pytest

from gpal.episodic_workflow.episode_support.criteria_tests import (
    KINDS,
    SEEN_SHARE,
    TESTS,
    criteria_of,
    criteria_tests,
    criteria_tests_of_real_run,
    seen_in,
    telling_words,
)
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.terminal_command import run_command

GOAL_FILE, TASK_FILE, CREDIT_FILE = "goal.py", "task.py", "credit.py"
SUMMARY_FILE, REPORT_FILE = "messages/internal_summary.py", "messages/final_to_parent.py"

SUBJECT_WORDS = "B16-F10 melanoma cells expressing ovalbumin"
CONDITION = {"name": "female_mice", "quoted_from_task": "measured in female mice housed under a light-dark cycle"}
NEED = {"name": "evidence", "what": "the quoted passages that settle it", "for": "the answer"}
ITEM = {"name": "lit_tool", "kind": "command", "what": "a literature search", "how": "lit-tool search <words>", "mark": "lit-tool"}
GIVEN = {
    "measures": [{"name": "peak_time", "meaning": "when the count is highest"}],
    "subject": [SUBJECT_WORDS],
    "conditions": [CONDITION],
    "needs": [NEED],
    "situation": [ITEM],
}
MESSAGE = {"settle": "when the count is highest", "for": "a test", "asked": ["evidence"], "given": GIVEN}

CARRYING_GOAL = (
    'GOAL = "Find when the count is highest for B16-F10 melanoma cells expressing ovalbumin."\n'
    'RESULT = "Passages measured in female mice housed under a light-dark cycle."\n'
)
SILENT_GOAL = 'GOAL = "Run one search."\nRESULT = "What it printed."\n'

TASK = """\
import json

from gpal.episodic_workflow.episode_support.model_asking import Rejection

MARK = "lit-tool"
INSTRUCTIONS = "INSTRUCTION_WORDS"
FORM = {
    "type": "object",
    "properties": {"choice": {"type": "string", "enum": ["search"]}, "query": {"type": "string"}},
    "required": ["choice", "query"],
}


def admit(value):
    if not value.get("query"):
        raise Rejection("missing_part", "query", "a search needs a query")
    return value


async def go(summary, tools, children):
    \"\"\"One search; this docstring names B16-F10 melanoma cells expressing ovalbumin and is never shown.\"\"\"
    try:
        answer = await tools["ask"]("step", INSTRUCTIONS, "so far: " + json.dumps(summary), admit, FORM)
    except Rejection as refused:
        return {"refused": refused.detail}
    ran = await tools["run"](f"{MARK} search {answer['query']}")
    return {"output": ran["output"]}
"""
CARRYING_TASK = TASK.replace(
    "INSTRUCTION_WORDS",
    "Search with lit-tool for B16-F10 melanoma cells expressing ovalbumin, measured in female mice housed under a "
    "light-dark cycle; keep the evidence.",
)
SILENT_TASK = TASK.replace("INSTRUCTION_WORDS", "Run one search and say what it printed.").replace(
    "this docstring names B16-F10 melanoma cells expressing ovalbumin and ", ""
)

KEEPS_OUTPUTS = """\
def internal_summary(given, outcomes):
    return {"outputs": [outcome["output"] for outcome in outcomes if "output" in outcome]}
"""
KEEPS_A_COUNT = """\
def internal_summary(given, outcomes):
    return {"outputs": [], "goes": len(outcomes)}
"""
COUNTS_EVIDENCE = """\
MEANING = "Lines of evidence on B16-F10 melanoma cells expressing ovalbumin, measured in female mice housed under a light-dark cycle."
WORDS = ("female mice", "ovalbumin")


def credit(summary):
    lines = [line for output in summary["outputs"] for line in output.splitlines()]
    return float(sum(1 for line in lines if any(word in line for word in WORDS)))
"""
COUNTS_OUTPUTS = """\
MEANING = "How many searches printed something."


def credit(summary):
    return float(len(summary["outputs"]))
"""

FILES = {
    GOAL_FILE: CARRYING_GOAL,
    "episode.py": textwrap.dedent(
        """\
        from gpal.episodic_workflow.episode_support.model_asking import ask_model
        from gpal.episodic_workflow.episode_support.terminal_command import run_command

        TOOLS = {"ask": ask_model, "run": run_command}
        """
    ),
    TASK_FILE: CARRYING_TASK,
    CREDIT_FILE: COUNTS_EVIDENCE,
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
        ACCEPTS = {
            "measures": "the measures", "subject": "the subject", "conditions": "the conditions",
            "needs": "what must come back", "situation": "the tools",
        }
        REQUIRED = ()


        def read_from_parent(message):
            return dict(message["given"])
        """
    ),
    SUMMARY_FILE: KEEPS_OUTPUTS,
    REPORT_FILE: textwrap.dedent(
        """\
        OFFERS = {"evidence": "the lines the searches printed"}


        def final_to_parent(summary, asked):
            return {"found": {piece: summary["outputs"] for piece in asked}, "not_settled": {}, "needs": []}
        """
    ),
}


def write_folder(tmp_path, changed=None, left_out=()):
    folder = tmp_path / "searcher"
    for name, text in {**FILES, **(changed or {})}.items():
        if name in left_out:
            continue
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return folder


def made_for(path, message=MESSAGE):
    return asyncio.run(criteria_tests(path, message))


def rows(result, test, criterion=None):
    return [row for row in result["tests"] if row["test"] == test and (criterion is None or row["criterion"] == criterion)]


def row(result, test, criterion):
    (found,) = rows(result, test, criterion)
    return found


def _library(function):
    return f"{function.__module__}.{function.__qualname__}"


# -- the criteria of a request --------------------------------------------------------------------------------------


def test_one_criterion_for_each_subject_entry_condition_need_and_item():
    criteria = criteria_of(GIVEN)

    by_kind = {kind: [c for c in criteria if c["kind"] == kind] for kind in KINDS}
    assert [c["words"] for c in by_kind["subject"]] == [SUBJECT_WORDS]
    assert by_kind["condition"] == [{"name": "female_mice", "kind": "condition", "words": CONDITION["quoted_from_task"]}]
    assert by_kind["comes_back"] == [{"name": "evidence", "kind": "comes_back", "words": NEED["what"]}]
    assert by_kind["tool"] == [{"name": "lit_tool", "kind": "tool", "words": "lit-tool"}]


def test_criteria_named_alike_are_made_unique_and_a_need_keeps_its_name():
    given = {**GIVEN, "subject": [SUBJECT_WORDS, SUBJECT_WORDS], "conditions": [CONDITION, {**CONDITION, "name": "evidence"}]}

    names = [c["name"] for c in criteria_of(given)]

    assert len(names) == len(set(names))
    assert "evidence" in [c["name"] for c in criteria_of(given) if c["kind"] == "comes_back"]


@pytest.mark.parametrize("given", [None, {}, {"measures": [], "subject": [], "conditions": [], "needs": [], "situation": []}, "not a dict"])
def test_a_request_that_hands_nothing_has_no_criteria(given):
    assert criteria_of(given) == []


# -- seen in a text -------------------------------------------------------------------------------------------------


CONDITION_CRITERION = {"name": "female_mice", "kind": "condition", "words": CONDITION["quoted_from_task"]}


def test_telling_words_leave_out_the_common_small_words():
    assert telling_words(CONDITION["quoted_from_task"]) == ["measured", "female", "mice", "housed", "light", "dark", "cycle"]


def test_most_telling_words_in_another_order_count_and_the_count_is_said():
    seen = seen_in(CONDITION_CRITERION, "The cycle of light and dark: MICE, all female, were housed there.")

    assert seen["met"] is True
    assert seen["found"] == "6 of 7 telling words"


def test_a_text_with_a_single_word_of_it_does_not_count():
    seen = seen_in(CONDITION_CRITERION, "the mice")

    assert seen["met"] is False
    assert seen["found"] == "1 of 7 telling words"


def test_a_word_inside_a_longer_word_is_not_counted():
    assert seen_in(CONDITION_CRITERION, "femaleness mice-like housedness")["found"] == "1 of 7 telling words"


def test_the_share_of_telling_words_decides():
    telling = telling_words(CONDITION["quoted_from_task"])
    enough = math.ceil(SEEN_SHARE * len(telling))

    assert seen_in(CONDITION_CRITERION, " ".join(telling[:enough]))["met"] is True
    assert seen_in(CONDITION_CRITERION, " ".join(telling[: enough - 1]))["met"] is False


def test_a_tool_is_seen_by_its_mark_and_a_need_by_its_name_as_a_word_of_its_own():
    tool = {"name": "lit_tool", "kind": "tool", "words": "lit-tool"}
    need = {"name": "evidence", "kind": "comes_back", "words": NEED["what"]}

    assert seen_in(tool, "run lit-tool search x")["met"] is True
    assert seen_in(tool, "run lit tool search x")["met"] is False
    assert seen_in(need, '{"evidence": 1}')["met"] is True
    assert seen_in(need, "evidence_count")["met"] is False


def test_a_criterion_with_nothing_to_be_seen_by_is_not_a_no():
    assert seen_in({"name": "x", "kind": "condition", "words": "in the"}, "in the")["met"] is None
    assert seen_in({"name": "x", "kind": "tool", "words": ""}, "anything")["met"] is None


# -- the folder's text ----------------------------------------------------------------------------------------------


def test_a_goal_and_task_that_carry_the_condition_have_those_file_tests_met(tmp_path):
    result = made_for(write_folder(tmp_path))

    for test in ("goal_carries_it", "task_words_carry_it", "credit_meaning_carries_it"):
        assert row(result, test, "female_mice")["met"] is True, test
    assert row(result, "report_can_hold_it", "evidence")["met"] is True
    assert row(result, "task_words_carry_it", "lit_tool")["met"] is True


def test_a_folder_that_never_mentions_the_condition_has_them_not_met_said_under_goal_and_task(tmp_path):
    result = made_for(write_folder(tmp_path, {GOAL_FILE: SILENT_GOAL, TASK_FILE: SILENT_TASK, CREDIT_FILE: COUNTS_OUTPUTS}))

    for test, file in (("goal_carries_it", GOAL_FILE), ("task_words_carry_it", TASK_FILE), ("credit_meaning_carries_it", CREDIT_FILE)):
        found = row(result, test, "female_mice")
        assert found["met"] is False and found["where"] == file
        assert any("'female_mice'" in said for said in result["by_file"][file])


def test_a_docstring_of_the_task_is_not_words_the_model_is_given(tmp_path):
    silent_but_docstring = SILENT_TASK.replace('"""One search; ', '"""One search on B16-F10 melanoma cells expressing ovalbumin; ')

    result = made_for(write_folder(tmp_path, {TASK_FILE: silent_but_docstring}))

    assert row(result, "task_words_carry_it", SUBJECT_WORDS)["met"] is False


def test_file_tests_are_made_for_a_folder_that_does_not_load(tmp_path):
    result = made_for(write_folder(tmp_path, left_out=("yield_estimator.py",)))

    assert row(result, "goal_carries_it", "female_mice")["met"] is True
    assert row(result, "task_words_carry_it", "female_mice")["met"] is True
    scripted = [found for found in result["tests"] if found["level"] == "scripted"]
    assert scripted and all(found["met"] is None and "does not load" in found["why_not"] for found in scripted)
    assert result["by_level"]["scripted"]["made"] == 0 and result["by_level"]["scripted"]["share"] is None


# -- scripted goes --------------------------------------------------------------------------------------------------


PLANTED_TESTS = ("planted_line_reaches_summary", "planted_line_shown_on_next_ask", "planted_line_reaches_report")


def test_a_summary_that_keeps_what_tools_return_has_the_planted_line_tests_met(tmp_path):
    result = made_for(write_folder(tmp_path))

    for criterion in (SUBJECT_WORDS, "female_mice"):
        for test in PLANTED_TESTS:
            assert row(result, test, criterion)["met"] is True, (test, criterion)
    assert row(result, "told_on_first_ask", "female_mice")["met"] is True
    assert row(result, "scripted_report_holds_it", "evidence")["met"] is True
    assert row(result, "scripted_command_holds_mark", "lit_tool")["met"] is True


def test_a_summary_that_keeps_nothing_has_the_planted_line_tests_not_met_under_internal_summary(tmp_path):
    result = made_for(write_folder(tmp_path, {SUMMARY_FILE: KEEPS_A_COUNT}))

    for test in PLANTED_TESTS:
        found = row(result, test, "female_mice")
        assert found["met"] is False and found["where"] == SUMMARY_FILE, test
    assert sum("'female_mice'" in said for said in result["by_file"][SUMMARY_FILE]) == len(PLANTED_TESTS)


def test_a_credit_that_counts_evidence_holding_the_words_differs_with_the_planted_line(tmp_path):
    result = made_for(write_folder(tmp_path))

    assert row(result, "credit_tells_planted_line_apart", "female_mice")["met"] is True


def test_a_credit_that_ignores_what_the_evidence_holds_is_not_met_under_credit(tmp_path):
    result = made_for(write_folder(tmp_path, {CREDIT_FILE: COUNTS_OUTPUTS}))

    found = row(result, "credit_tells_planted_line_apart", "female_mice")
    assert found["met"] is False and found["where"] == CREDIT_FILE
    assert any("'female_mice'" in said for said in result["by_file"][CREDIT_FILE])


# The same Episode looking in a file with read_file where the other runs a command.
READS_A_FILE = {
    "episode.py": textwrap.dedent(
        """\
        from gpal.episodic_workflow.episode_support.file_tools import read_file
        from gpal.episodic_workflow.episode_support.model_asking import ask_model

        TOOLS = {"ask": ask_model, "run": read_file}
        """
    ),
    TASK_FILE: CARRYING_TASK.replace("""f"{MARK} search {answer['query']}\"""", '"papers/found.txt"').replace('ran["output"]', 'ran["text"]'),
}


def test_a_planted_line_is_followed_from_what_a_read_of_a_file_returns_as_from_a_commands_output(tmp_path):
    result = made_for(write_folder(tmp_path, READS_A_FILE))

    for test in (*PLANTED_TESTS, "credit_tells_planted_line_apart"):
        assert row(result, test, "female_mice")["met"] is True, test


# A parent with no tool of its own: every go sends its child, the searcher, and it takes the report as it came.
PARENT_FILES = {
    "episode.py": "TOOLS = {}\n",
    TASK_FILE: 'async def go(summary, tools, children):\n    return {"commission": [{"child": "searcher", "request": summary["given"]}]}\n',
    CREDIT_FILE: (
        'MEANING = "Whether its child found evidence on B16-F10 melanoma cells expressing ovalbumin, measured in female '
        'mice housed under a light-dark cycle."\n\n\ndef credit(summary):\n    return 1.0 if summary["outputs"] else 0.0\n'
    ),
    "messages/msg_to_child.py": (
        "def msg_to_child(child, summary, request):\n"
        '    return {"settle": "when the count is highest", "for": "the parent", "asked": ["evidence"], "given": request}\n'
    ),
    "messages/read_from_child.py": 'def read_from_child(child, report, summary, goes):\n    return {"evidence": report["found"].get("evidence")}\n',
    SUMMARY_FILE: textwrap.dedent(
        """\
        def internal_summary(given, outcomes):
            taken = [entry["taken"]["evidence"] for outcome in outcomes for entry in outcome.get("commissioned", ()) if "taken" in entry]
            return {"given": given, "outputs": [evidence for evidence in taken if evidence]}
        """
    ),
}


def test_a_parents_credit_that_reads_its_childs_report_as_it_came_is_not_compared_with_and_without_the_planted_lines(tmp_path):
    parent = tmp_path / "parent"
    for name, text in {**FILES, **PARENT_FILES}.items():
        path = parent / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    shutil.copytree(write_folder(tmp_path), parent / "searcher")

    result = made_for(parent)

    # Its child finds something with the lines planted and without, and the parent rightly counts both as found.
    found = row(result, "credit_tells_planted_line_apart", "female_mice")
    assert found["met"] is None and "children's reports" in found["why_not"]
    assert CREDIT_FILE not in result["by_file"]


def test_a_message_the_folder_refuses_leaves_the_scripted_tests_not_made_and_says_why(tmp_path):
    # A piece ACCEPTS does not name is taken; a piece REQUIRED that the message does not give is refused.
    requires_topic = (
        FILES["messages/read_from_parent.py"]
        .replace('"situation": "the tools",', '"situation": "the tools", "topic": "what is looked for",')
        .replace("REQUIRED = ()", 'REQUIRED = ("topic",)')
    )

    result = made_for(write_folder(tmp_path, {"messages/read_from_parent.py": requires_topic}))

    scripted = [found for found in result["tests"] if found["level"] == "scripted"]
    assert scripted and all(found["met"] is None and "topic" in found["why_not"] for found in scripted)
    assert result["by_level"]["files"]["made"] > 0


def test_a_request_with_no_criteria_gives_an_empty_result(tmp_path):
    message = {**MESSAGE, "given": {}}

    for result in (made_for(write_folder(tmp_path), message), criteria_tests_of_real_run(tmp_path, message, [], None)):
        assert result["criteria"] == [] and result["tests"] == []
        assert result["share"] is None and result["by_criterion"] == {} and result["by_file"] == {}


# -- a real run -----------------------------------------------------------------------------------------------------


def real_go(number, command, output):
    return {
        "go": number,
        "outcome": {"output": output},
        "calls": [
            {
                "call": 1, "tool": "ask", "library": _library(ask_model),
                "arguments": {"role": "step", "instructions": "Search.", "text": "so far", "admit": "task.admit", "form": {}},
                "returned": {"choice": "search", "query": command},
            },
            {
                "call": 2, "tool": "run", "library": _library(run_command), "arguments": {"command": command},
                "returned": {"command": command, "exit_code": 0, "output": output},
            },
        ],
        "seconds": 1.0, "credit_before": 0.0, "credit_after": 0.0, "fit": None, "stop": None,
    }


ON_THE_THING = [
    real_go(1, "lit-tool search B16-F10 melanoma ovalbumin cells", "Paper 1: B16-F10 melanoma cells expressing ovalbumin grew."),
    real_go(2, "lit-tool search female mice light-dark cycle housed", "Paper 2: measured in female mice housed under a 12 h light-dark cycle."),
]
REPORT_ON_THE_THING = {
    "found": {"evidence": "In female mice housed under a light-dark cycle, B16-F10 melanoma cells expressing ovalbumin were measured."},
    "not_settled": {},
    "needs": [],
}
ELSEWHERE = [real_go(1, "lit-tool search zebrafish period genes", "Paper 9: zebrafish period genes peak at dusk.")]
REPORT_ELSEWHERE = {"found": {}, "not_settled": {"evidence": "nothing on zebrafish settles it"}, "needs": []}


def test_a_run_whose_commands_returns_and_report_carry_the_words_has_every_real_test_met(tmp_path):
    result = criteria_tests_of_real_run(tmp_path, MESSAGE, ON_THE_THING, REPORT_ON_THE_THING)

    assert result["tests"] and all(found["met"] is True for found in result["tests"])
    assert {found["level"] for found in result["tests"]} == {"real"}
    assert result["share"] == 1.0 and result["by_file"] == {}


def test_a_run_that_searched_for_something_else_has_them_not_met(tmp_path):
    result = criteria_tests_of_real_run(tmp_path, MESSAGE, ELSEWHERE, REPORT_ELSEWHERE)

    for test in ("run_looked_for_it", "a_return_carries_it", "report_carries_it"):
        for criterion in (SUBJECT_WORDS, "female_mice"):
            assert row(result, test, criterion)["met"] is False, (test, criterion)
    assert row(result, "it_came_back", "evidence")["met"] is False
    assert row(result, "tool_was_used", "lit_tool")["met"] is True
    assert any(f"'{SUBJECT_WORDS}'" in said for said in result["by_file"][TASK_FILE])


def test_shares_are_met_over_made_and_a_test_not_made_is_left_out(tmp_path):
    result = criteria_tests_of_real_run(tmp_path, MESSAGE, ON_THE_THING, None)

    not_made = [found for found in result["tests"] if found["met"] is None]
    assert {found["test"] for found in not_made} == {"report_carries_it", "it_came_back"}
    made = [found for found in result["tests"] if found["met"] is not None]
    assert result["share"] == sum(found["met"] for found in made) / len(made) == 1.0
    assert result["by_level"]["real"] == {"met": len(made), "made": len(made), "share": 1.0}
    assert result["by_criterion"]["evidence"] == {"met": 0, "made": 0, "share": None}


def test_every_test_of_the_table_is_made_for_some_kind_at_its_level(tmp_path):
    scripted = made_for(write_folder(tmp_path))
    real = criteria_tests_of_real_run(tmp_path, MESSAGE, ON_THE_THING, REPORT_ON_THE_THING)

    made = {found["test"] for result in (scripted, real) for found in result["tests"] if found["met"] is not None}
    assert made == set(TESTS)


def test_the_result_is_json_storable_and_holds_no_line_a_tool_returned(tmp_path):
    scripted = json.dumps(made_for(write_folder(tmp_path)))
    real = json.dumps(criteria_tests_of_real_run(tmp_path, MESSAGE, ON_THE_THING, REPORT_ON_THE_THING))

    assert "scripted output of" not in scripted and "planted evidence" not in scripted
    for go in ON_THE_THING:
        for line in go["calls"][1]["returned"]["output"].splitlines():
            assert line not in real


# -- what a test not met saw ------------------------------------------------------------------------------------------


def test_a_planted_line_dropped_by_the_summary_is_shown_with_the_go_that_returned_it_and_the_pieces_the_summary_holds(tmp_path):
    result = made_for(write_folder(tmp_path, {SUMMARY_FILE: KEEPS_A_COUNT}))

    planted = f"planted evidence 2: {CONDITION['quoted_from_task']}"
    for test in PLANTED_TESTS:
        seen = "\n".join(row(result, test, "female_mice")["seen"])
        # The line planted, the outcome that held it, and the pieces of the summary after it, none of which holds it.
        assert planted in seen and 'held it under "output"' in seen and "outputs, goes" in seen, (test, seen)
    assert "Your report" in "\n".join(row(result, "planted_line_reaches_report", "female_mice")["seen"])
    # A row that is met shows nothing.
    assert all(found["seen"] == [] for found in result["tests"] if found["met"] is not False)


def test_a_file_that_does_not_carry_a_criterion_shows_the_telling_words_it_lacks(tmp_path):
    result = made_for(write_folder(tmp_path, {GOAL_FILE: SILENT_GOAL}))

    (seen,) = row(result, "goal_carries_it", "female_mice")["seen"]
    assert "GOAL and RESULT" in seen and all(word in seen for word in telling_words(CONDITION["quoted_from_task"]))


def test_what_a_criteria_test_saw_reaches_the_folder_tests_under_the_file_its_sentence_names(tmp_path):
    from gpal.episodic_workflow.episode_support import folder_tests

    result = asyncio.run(folder_tests.tests_after_change(write_folder(tmp_path, {SUMMARY_FILE: KEEPS_A_COUNT}), MESSAGE, None))

    entry = result["results"]["criteria_carried_in_scripted_goes"]
    assert entry["share"] < 1.0 and SUMMARY_FILE in entry["by_file"]
    assert any("planted evidence" in line for line in entry["seen"][SUMMARY_FILE])
    assert len(entry["seen"][SUMMARY_FILE]) <= 5 and len(set(entry["seen"][SUMMARY_FILE])) == len(entry["seen"][SUMMARY_FILE])


@pytest.mark.parametrize("changed", [{}, {SUMMARY_FILE: KEEPS_A_COUNT}, {GOAL_FILE: SILENT_GOAL, TASK_FILE: SILENT_TASK}])
def test_what_a_criteria_test_saw_changes_no_row_or_share(tmp_path, monkeypatch, changed):
    from tests.gpal.episode_support.test_tells_apart import _without_what_was_seen

    shown = made_for(write_folder(tmp_path / "shown", changed))
    _without_what_was_seen(monkeypatch)
    unshown = made_for(write_folder(tmp_path / "unshown", changed))

    def judged(result):
        return [{key: value for key, value in found.items() if key != "seen"} for found in result["tests"]]

    assert judged(shown) == judged(unshown) and shown["by_level"] == unshown["by_level"] and shown["by_file"] == unshown["by_file"]
    assert all(found["seen"] == [] for found in unshown["tests"])
