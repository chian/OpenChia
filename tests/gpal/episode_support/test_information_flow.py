"""How much of what an Episode's tools returned gets through each hop of its chain, and where it stops.

Each folder is written into pytest's tmp_path from the files of a small Episode, with its summary or report file
changed where a test needs it, and loaded as a run loads it; the goes are built by hand in the runner's shape.
"""

import asyncio
import json
import textwrap

import pytest

from gpal.episodic_workflow.episode_support.information_flow import HOPS, STOPS, information_flow, line_stands
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.scripted_goes import scripted_goes
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from episode_runtime.episode_folder import loaded

SUMMARY_FILE, REPORT_FILE, TASK_FILE = "messages/internal_summary.py", "messages/final_to_parent.py", "task.py"


def _library(function):
    return f"{function.__module__}.{function.__qualname__}"


KEEPS_EVERY_OUTPUT = """\
def internal_summary(given, outcomes):
    return {"topic": given["topic"], "outputs": [outcome.get("output") for outcome in outcomes]}
"""
KEEPS_A_COUNT = """\
def internal_summary(given, outcomes):
    return {"topic": given["topic"], "goes": len(outcomes)}
"""
KEEPS_THE_LAST_OUTPUT = """\
def internal_summary(given, outcomes):
    return {"topic": given["topic"], "outputs": [outcomes[-1].get("output")] if outcomes else []}
"""
PASSES_ON = """\
OFFERS = {"outputs": "what the commands printed"}


def final_to_parent(summary, asked):
    return {"found": {piece: summary.get("outputs") for piece in asked}, "not_settled": {}, "needs": []}
"""
SAYS_A_COUNT = """\
OFFERS = {"outputs": "what the commands printed"}


def final_to_parent(summary, asked):
    return {"found": {piece: f"{len(summary.get('outputs') or [])} outputs" for piece in asked}, "not_settled": {}, "needs": []}
"""

FILES = {
    "goal.py": 'GOAL = "Run commands and keep what they print."\nRESULT = "What the commands printed."\n',
    "episode.py": textwrap.dedent(
        """\
        from gpal.episodic_workflow.episode_support.model_asking import ask_model
        from gpal.episodic_workflow.episode_support.terminal_command import run_command

        TOOLS = {"ask": ask_model, "run": run_command}
        """
    ),
    "task.py": textwrap.dedent(
        """\
        from gpal.episodic_workflow.episode_support.model_asking import Rejection

        FORM = {
            "type": "object",
            "properties": {"choice": {"type": "string", "enum": ["run"]}, "command": {"type": "string"}},
            "required": ["choice", "command"],
        }


        def admit(value):
            if not value.get("command"):
                raise Rejection("missing_part", "command", "a run needs a command")
            return value


        async def go(summary, tools, children):
            try:
                answer = await tools["ask"]("step", "Answer in JSON.", f"so far: {summary}", admit, FORM)
            except Rejection as refused:
                return {"refused": refused.detail}
            ran = await tools["run"](answer["command"])
            return {"output": ran["output"]}
        """
    ),
    "credit.py": 'MEANING = "How many goes printed something."\n\n\ndef credit(summary):\n    return float(len(summary.get("outputs") or []))\n',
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
        ACCEPTS = {"topic": "what the commands are about"}
        REQUIRED = ("topic",)


        def read_from_parent(message):
            return dict(message["given"])
        """
    ),
    SUMMARY_FILE: KEEPS_EVERY_OUTPUT,
    REPORT_FILE: PASSES_ON,
}

MESSAGE = {"settle": "what the commands print", "for": "a test", "asked": ["outputs"], "given": {"topic": "lines"}}

# Two new lines a go, each long enough to be followed, one with the quotes and white space JSON escapes.
LINES = {
    1: ["alpha first finding of go one", 'beta "quoted"\tfinding of go one'],
    2: ["gamma first finding of go two", "delta second finding of go two"],
    3: ["epsilon first finding of go three", "zeta second finding of go three"],
}


def write_folder(tmp_path, changed=None):
    folder = tmp_path / "printer"
    for name, text in {**FILES, **(changed or {})}.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return folder


def _go(number, lines, outcome=None, shown="so far: nothing"):
    output = "\n".join(lines)
    command = f"python step_{number}.py"
    return {
        "go": number,
        "outcome": {"output": output} if outcome is None else outcome,
        "calls": [
            {
                "call": 1,
                "tool": "ask",
                "library": _library(ask_model),
                "arguments": {"role": "step", "instructions": "Answer in JSON.", "text": shown, "admit": "task.admit", "form": {}},
                "returned": {"choice": "run", "command": command},
            },
            {
                "call": 2,
                "tool": "run",
                "library": _library(run_command),
                "arguments": {"command": command},
                "returned": {"command": command, "exit_code": 0, "output": output},
            },
        ],
        "seconds": 1.0,
        "credit_before": 0.0,
        "credit_after": 0.0,
        "fit": None,
        "stop": None,
    }


def _goes(shows_the_summary=True, outcome=None):
    """Three goes; each ask after the first shows the model what the earlier goes printed, or only a count."""
    goes, printed = [], []
    for number, lines in LINES.items():
        shown = f"so far: {json.dumps(printed)}" if shows_the_summary else f"so far: {len(printed)} outputs"
        goes.append(_go(number, lines, outcome=outcome, shown=shown))
        printed.append("\n".join(lines))
    return goes


def _flow(tmp_path, goes, changed=None, report=None):
    with loaded(write_folder(tmp_path, changed)) as folder:
        return information_flow(folder, MESSAGE, goes, report)


def _every_line():
    return [line for lines in LINES.values() for line in lines]


def test_a_summary_that_keeps_every_line_and_a_report_that_passes_it_on_let_everything_through(tmp_path):
    result = _flow(tmp_path, _goes())

    assert result["lines"]["new"] == len(_every_line())
    for name in HOPS:
        assert result["hops"][name]["share"] == 1.0, name
        assert result["hops"][name]["through"] == result["hops"][name]["of"] > 0
    assert sum(result["where_it_stops"].values()) == 0
    assert result["report_from"] == "made here"
    assert result["not_made"] == {}


def test_the_report_of_the_run_is_read_as_it_was_handed_in(tmp_path):
    handed = {"found": {"outputs": "nothing of it"}, "not_settled": {}, "needs": []}

    result = _flow(tmp_path, _goes(), report=handed)

    assert result["report_from"] == "the run"
    assert result["hops"]["summary_to_report"]["through"] == 0
    assert result["sizes"]["report"] == len(json.dumps(handed, ensure_ascii=False, sort_keys=True))


@pytest.mark.parametrize("outcome_holds_lines, stop", [(True, "in_the_outcome_not_the_summary"), (False, "never_in_the_outcome")])
def test_a_summary_that_keeps_nothing_stops_every_line_before_it(tmp_path, outcome_holds_lines, stop):
    goes = _goes(outcome=None if outcome_holds_lines else {"printed": True})

    result = _flow(tmp_path, goes, {SUMMARY_FILE: KEEPS_A_COUNT})

    hops = result["hops"]
    assert hops["returned_to_outcome"]["share"] == (1.0 if outcome_holds_lines else 0.0)
    assert hops["returned_to_summary"] == {"share": 0.0, "through": 0, "of": result["lines"]["new"]}
    for downstream in ("kept_to_the_end", "summary_to_next_ask", "summary_to_report"):
        assert hops[downstream] == {"share": None, "through": 0, "of": 0}
    assert hops["whole_path"]["share"] == 0.0
    assert result["where_it_stops"] == {key: result["lines"]["new"] if key == stop else 0 for key in STOPS}


def test_a_task_whose_ask_does_not_show_what_the_summary_keeps_is_said_under_task_py(tmp_path):
    result = _flow(tmp_path, _goes(shows_the_summary=False))

    ask = result["hops"]["summary_to_next_ask"]
    followed = len(LINES[1]) + len(LINES[2])
    assert ask == {"share": 0.0, "through": 0, "of": followed}
    assert result["hops"]["returned_to_summary"]["share"] == 1.0
    assert f"{followed} lines that stood in the summary after a go a next go followed" in result["by_file"][TASK_FILE]
    assert "holds 0" in result["by_file"][TASK_FILE]


def test_a_report_that_drops_what_the_last_summary_holds_says_both_counts(tmp_path):
    result = _flow(tmp_path, _goes(), {REPORT_FILE: SAYS_A_COUNT})

    every = len(_every_line())
    assert result["hops"]["summary_to_report"] == {"share": 0.0, "through": 0, "of": every}
    assert result["where_it_stops"]["in_the_last_summary_not_the_report"] == every
    sentence = result["by_file"][REPORT_FILE]
    assert f"the last summary held {every} of the lines the tools returned and the report" in sentence
    assert "holds 0 of them" in sentence
    assert f"{result['sizes']['report']:,} characters against {result['sizes']['returned']:,} characters returned" in sentence


def test_a_line_kept_after_its_go_and_dropped_later_counts_against_kept_to_the_end(tmp_path):
    result = _flow(tmp_path, _goes(), {SUMMARY_FILE: KEEPS_THE_LAST_OUTPUT})

    dropped = len(LINES[1]) + len(LINES[2])
    assert result["hops"]["returned_to_summary"]["share"] == 1.0
    assert result["hops"]["kept_to_the_end"] == {"share": 0.0, "through": 0, "of": dropped}
    assert result["where_it_stops"]["in_the_summary_gone_by_the_end"] == dropped
    assert result["hops"]["summary_to_report"]["share"] == 1.0


def test_a_line_an_earlier_go_returned_is_followed_once(tmp_path):
    goes = _goes()
    goes[2] = _go(3, LINES[1] + LINES[3])

    result = _flow(tmp_path, goes)

    assert result["lines"]["new"] == len(_every_line())
    assert result["lines"]["returned"] == len(_every_line()) + len(LINES[1])


def test_a_run_whose_tools_returned_no_line_measures_nothing_and_does_not_raise(tmp_path):
    goes = [_go(number, ["short", "", "7"]) for number in (1, 2)]

    result = _flow(tmp_path, goes)

    assert result["lines"]["new"] == 0
    assert all(result["hops"][name]["share"] is None for name in HOPS)
    assert sum(result["where_it_stops"].values()) == 0
    assert all(isinstance(sentence, str) and sentence for sentence in result["by_file"].values())


def test_a_summary_that_raises_on_one_go_is_said_there_and_the_other_hops_are_still_measured(tmp_path):
    raises_at_two = KEEPS_EVERY_OUTPUT.replace("    return", "    if len(outcomes) == 2:\n        raise KeyError('papers')\n    return")

    result = _flow(tmp_path, _goes(), {SUMMARY_FILE: raises_at_two})

    assert any("after go 2" in words and "KeyError" in words for words in result["not_made"][SUMMARY_FILE])
    assert "after go 2" in result["by_file"][SUMMARY_FILE]
    assert result["hops"]["returned_to_outcome"] == {"share": 1.0, "through": 6, "of": 6}
    assert result["hops"]["returned_to_summary"] == {"share": 1.0, "through": 4, "of": 4}
    assert result["hops"]["summary_to_report"]["share"] == 1.0


def test_a_report_that_raises_is_said_under_its_file_and_the_summary_hops_are_still_measured(tmp_path):
    raises = PASSES_ON.replace("    return", "    raise ValueError('no report')\n    return")

    result = _flow(tmp_path, _goes(), {REPORT_FILE: raises})

    assert result["report_from"] is None
    assert result["not_made"][REPORT_FILE]
    assert result["hops"]["whole_path"]["share"] is None
    assert result["hops"]["returned_to_summary"]["share"] == 1.0
    assert result["where_it_stops"]["before_a_station_not_made"] == result["lines"]["new"]
    assert "ValueError" in result["by_file"][REPORT_FILE]


def test_a_reader_that_returns_no_dict_leaves_no_summary_and_the_outcome_hop_is_still_measured(tmp_path):
    reader = FILES["messages/read_from_parent.py"].replace("return dict(message[\"given\"])", "return [message]")

    result = _flow(tmp_path, _goes(), {"messages/read_from_parent.py": reader})

    assert result["hops"]["returned_to_outcome"]["share"] == 1.0
    assert result["hops"]["returned_to_summary"]["share"] is None
    assert "messages/read_from_parent.py" in result["not_made"]
    assert "read_from_parent" in result["by_file"][SUMMARY_FILE]


def test_a_summary_that_holds_itself_does_not_make_the_reading_raise(tmp_path):
    holds_itself = """\
def internal_summary(given, outcomes):
    summary = {"outputs": [outcome.get("output") for outcome in outcomes]}
    summary["itself"] = summary
    return summary
"""

    result = _flow(tmp_path, _goes(), {SUMMARY_FILE: holds_itself, REPORT_FILE: SAYS_A_COUNT})

    assert result["hops"]["returned_to_outcome"]["share"] == 1.0
    assert set(result["by_file"]) == {TASK_FILE, SUMMARY_FILE, REPORT_FILE}


def test_nothing_in_the_result_holds_a_line_a_tool_returned(tmp_path):
    raises_with_a_line = KEEPS_EVERY_OUTPUT.replace(
        "    return", f"    if len(outcomes) == 3:\n        raise ValueError({LINES[3][0]!r})\n    return"
    )

    for index, changed in enumerate(({}, {SUMMARY_FILE: raises_with_a_line}, {REPORT_FILE: SAYS_A_COUNT})):
        written = json.dumps(_flow(tmp_path / str(index), _goes(), changed))
        assert not any(line in written for line in _every_line())
        assert not any(json.dumps(line)[1:-1] in written for line in _every_line())


def test_the_goes_scripted_goes_makes_can_be_read(tmp_path):
    with loaded(write_folder(tmp_path)) as folder:
        made = asyncio.run(scripted_goes(folder, MESSAGE))
        result = information_flow(folder, MESSAGE, made["goes"])

    assert made["goes"]
    assert set(result["hops"]) == set(HOPS) and set(result["where_it_stops"]) == set(STOPS)
    assert result["report_from"] == "made here"
    assert result["lines"]["new"] > 0
    assert result["hops"]["returned_to_summary"]["share"] == 1.0


def test_a_line_stands_in_a_value_through_white_space_and_one_level_of_escaping_and_not_inside_a_longer_word():
    line = 'the job "run3" timed out   after 300 s'

    assert line_stands(line, {"kept": ["before", 'the job "run3" timed out after 300 s']})
    # A task that writes its summary into the ask with json.dumps holds the line escaped once more.
    assert line_stands(line, {"ask": json.dumps({"kept": 'the job "run3" timed out after 300 s'})})
    assert not line_stands("timed out after 300", {"kept": "it timed out after 3000 s"})
    assert not line_stands(line, {"kept": "nothing of it"})
