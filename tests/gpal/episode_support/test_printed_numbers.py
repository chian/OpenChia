"""A reported number counts only where a library terminal tool of the run printed it and did not also have it typed in."""

import asyncio
import re

import pytest

from gpal.episodic_workflow.episode_support import sitting as sitting_module
from gpal.episodic_workflow.episode_support import terminal_command
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.printed_numbers import (
    TERMINAL_TOOLS,
    commands_of,
    numbers_in,
    printed_by,
    row_forms,
    traced,
    where_printed,
)
from gpal.episodic_workflow.episode_support.sitting import sitting
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from tools.tool_output_limits import get_max_bytes


def _library(function):
    return f"{function.__module__}.{function.__qualname__}"


RUN_COMMAND = _library(run_command)
SITTING = _library(sitting)


def _command(text, output, exit_code=0):
    return {"command": text, "exit_code": exit_code, "output": output}


def _call(k, library, returned, tool):
    return {"call": k, "tool": tool, "library": library, "arguments": {}, "returned": returned}


def _ran(k, text, output, exit_code=0):
    """A recorded call of the library's run_command that came back."""
    return _call(k, RUN_COMMAND, _command(text, output, exit_code), "run_command")


def _sat(k, *commands):
    """A recorded call of the library's sitting that came back with these commands."""
    returned = {"account": "done", "calls": [], "commands": list(commands), "failure": None}
    return _call(k, SITTING, returned, "sitting")


def _go(n, *calls, outcome=None):
    return {"go": n, "outcome": outcome or {}, "calls": list(calls)}


@pytest.fixture
def working_folder(tmp_path):
    folder = tmp_path / "work"
    folder.mkdir()
    return folder


@pytest.fixture
def supply(monkeypatch, tmp_path, working_folder):
    supplies = {
        "terminal": {"backend": "local", "cwd": str(working_folder)},
        "state_dir": str(tmp_path / "state"),
    }
    for module in (sitting_module, terminal_command):
        monkeypatch.setattr(module, "supplied", supplies.__getitem__)
    return supplies


def test_terminal_tools_name_the_two_functions_as_they_name_themselves():
    assert set(TERMINAL_TOOLS) == {
        f"{function.__module__}.{function.__qualname__}" for function in (run_command, sitting)
    }


def test_a_number_a_recorded_run_command_call_returned_is_found_with_its_line_text_and_exit_code(supply):
    command = "python3 -c \"print('rows', 6 * 7); raise SystemExit(3)\""
    returned = asyncio.run(run_command(command))
    goes = [_go(1, _call(1, RUN_COMMAND, returned, "run_command"))]

    result = printed_by(42, goes, 1, 1)

    assert result["printed"] is True
    assert "42" in result["line"] and result["line"] in returned["output"]
    assert result["command"] == command
    assert result["exit_code"] == returned["exit_code"] == 3


def test_a_number_only_in_the_commands_an_outcome_wrote_is_not_found():
    written = {"commands": [_command("python clean.py", "rows 42\n")]}
    goes = [_go(1, outcome=written)]

    assert commands_of(goes[0]) == []
    assert printed_by(42, goes, 1, 1)["printed"] is False
    assert traced(42, goes)["traced"] is False

    goes[0]["calls"].append(_ran(1, "python clean.py", "rows 42\n"))
    assert printed_by(42, goes, 1, 1)["printed"] is True


@pytest.mark.parametrize("library", [None, _library(ask_model)])
def test_a_call_that_is_not_a_library_terminal_tool_gives_no_command_whatever_its_name(library):
    goes = [
        _go(
            1,
            _call(1, library, _command("python clean.py", "rows 42\n"), "run_command"),
            _call(2, library, {"commands": [_command("python clean.py", "rows 42\n")]}, "sitting"),
        )
    ]

    assert commands_of(goes[0]) == []
    assert printed_by(42, goes, 1, 1)["printed"] is False
    assert traced(42, goes)["traced"] is False


def test_the_kth_command_of_a_go_counts_sitting_and_run_command_commands_in_the_order_they_ran():
    goes = [
        _go(1, _ran(1, "ls", "a.py\n")),
        _go(
            2,
            _sat(1, _command("python a.py", "first 11\n"), _command("python b.py", "second 22\n")),
            _ran(2, "python c.py", "third 33\n"),
            _sat(3, _command("python d.py", "fourth 44\n")),
        ),
    ]
    printed = [11, 22, 33, 44]

    ran = commands_of(goes[1])

    assert [command["output"] for command in ran] == ["first 11\n", "second 22\n", "third 33\n", "fourth 44\n"]
    for k, value in enumerate(printed, start=1):
        assert printed_by(value, goes, 2, k)["printed"] is True
        assert printed_by(value, goes, 2, k)["command"] == ran[k - 1]["command"]
        for other in range(1, len(printed) + 1):
            if other != k:
                assert printed_by(value, goes, 2, other)["printed"] is False
    assert printed_by(11, goes, 1, 1)["printed"] is False


def test_a_call_that_raised_gives_no_command():
    raised = {"call": 1, "tool": "run_command", "library": RUN_COMMAND, "arguments": {}, "raised": "OSError: gone"}
    goes = [_go(1, raised, _ran(2, "python a.py", "n 5\n"))]

    assert [command["command"] for command in commands_of(goes[0])] == ["python a.py"]
    assert printed_by(5, goes, 1, 1)["printed"] is True


def test_a_number_in_the_commands_own_text_is_not_printed_by_it():
    goes = [_go(1, _ran(1, "echo 'score 0.93'", "score 0.93\n"), _ran(2, "python score.py", "score 0.93\n"))]

    assert printed_by(0.93, goes, 1, 1)["printed"] is False
    assert printed_by(0.93, goes, 1, 2)["printed"] is True
    assert where_printed(0.93, commands_of(goes[0]))[0]["also_in_command_text"] is True


def test_a_go_or_command_that_does_not_exist_or_is_not_whole_is_said_in_plain_words():
    goes = [_go(1, _ran(1, "ls", "a.py\n"), _ran(2, "python a.py", "score 0.81\n"))]
    assert printed_by(0.81, goes, 1, 2)["printed"] is True

    for go in (2, 0, -1, 1.0, "1", True, None):
        result = printed_by(0.81, goes, go, 2)
        assert result["printed"] is False
        assert repr(go) in result["why"]
    for command in (3, 0, 2.0, "2", True, None):
        result = printed_by(0.81, goes, 1, command)
        assert result["printed"] is False
        assert repr(command) in result["why"]


_SHAPES_OF_GOES = [
    None,
    5,
    "goes",
    {"go": 1},
    [None],
    [5, "x"],
    [{"calls": None}],
    [{"calls": "x"}],
    [{"calls": [None, 3, "x"]}],
    [{"calls": [{"library": RUN_COMMAND}]}],
    [{"calls": [{"library": RUN_COMMAND, "returned": None}]}],
    [{"calls": [{"library": RUN_COMMAND, "returned": "rows 42"}]}],
    [{"calls": [{"library": RUN_COMMAND, "returned": {"output": 42, "command": 42, "exit_code": "0"}}]}],
    [{"calls": [{"library": SITTING, "returned": None}]}],
    [{"calls": [{"library": SITTING, "returned": {"commands": "rows 42"}}]}],
    [{"calls": [{"library": SITTING, "returned": {"commands": [None, 42, {"output": ["rows 42"]}, {}]}}]}],
    [{"calls": [{"library": ["x"], "returned": {}}]}],
]


@pytest.mark.parametrize("goes", _SHAPES_OF_GOES)
def test_no_shape_of_goes_raises(goes):
    for value in (42, 0.5, "42", None, float("nan"), True):
        assert isinstance(traced(value, goes)["traced"], bool)
        for go in (1, 0, 2, 1.0, "1", None):
            for command in (1, 2, 0, "1", None):
                result = printed_by(value, goes, go, command)
                assert result["printed"] is False
                assert result["why"]
    for entry in goes if isinstance(goes, list) else [goes]:
        assert isinstance(commands_of(entry), list)


def test_a_number_in_a_damaged_command_entry_is_not_printed():
    goes = [_go(1, _call(1, RUN_COMMAND, {"command": "run", "output": 42, "exit_code": 0}, "run_command"))]

    assert printed_by(42, goes, 1, 1)["printed"] is False


def test_a_number_inside_the_cut_notice_is_not_counted_and_a_cut_output_says_it_was_cut(supply):
    limit = get_max_bytes()
    filler_lines = 3 * limit // 40
    script = (
        "import sys\n"
        "print('head', 3 * 1717)\n"
        f"for _ in range({filler_lines}):\n"
        "    print('x' * 39)\n"
        "print('middle', 7 * 111)\n"
        f"for _ in range({filler_lines}):\n"
        "    print('x' * 39)\n"
        "print('tail', 2 * 2121)\n"
    )
    command = f"python3 -c \"{script}\""
    returned = asyncio.run(run_command(command))
    goes = [_go(1, _call(1, RUN_COMMAND, returned, "run_command"))]
    notice = next(line for line in returned["output"].splitlines() if "TRUNCATED" in line)
    in_notice = {int(digits) for digits in re.findall(r"\d+", notice)}
    in_notice |= {int(written.replace(",", "")) for written in re.findall(r"[\d,]+\d", notice)}

    assert printed_by(5151, goes, 1, 1)["printed"] is True
    assert printed_by(4242, goes, 1, 1)["printed"] is True
    for number in in_notice:
        assert printed_by(number, goes, 1, 1)["printed"] is False
        assert where_printed(number, [returned]) == []
    cut = printed_by(777, goes, 1, 1)
    assert cut["printed"] is False
    assert "cut" in cut["why"]
    whole = [_go(1, _ran(1, "python3 short.py", "middle 776\n"))]
    assert "cut" not in printed_by(777, whole, 1, 1)["why"]


def test_traced_finds_the_first_go_and_command_counted_from_1():
    goes = [
        _go(1, _ran(1, "echo 12", "12\n")),
        _go(2, _ran(1, "ls", "a.py\n"), _sat(2, _command("python count.py", "n=12\n"))),
    ]

    result = traced(12, goes)

    assert result["traced"] is True
    assert printed_by(12, goes, result["go"], result["command"])["printed"] is True
    assert result["line"] == printed_by(12, goes, result["go"], result["command"])["line"]


def test_where_printed_counts_commands_from_1():
    commands = [_command("ls", "a.py\n"), _command("python a.py", "score 0.81\n")]

    found = where_printed(0.81, commands)

    assert [commands[line["command"] - 1]["command"] for line in found] == ["python a.py"]


def test_precision_is_as_given():
    commands = [_command("run", "a 0.50\nb 0.5\nc 0.51\nd 0.5123\n")]
    shown = [found["line"] for found in where_printed(0.5, commands)]
    assert shown == ["a 0.50", "b 0.5"]
    assert where_printed(0.51, commands)[0]["line"] == "c 0.51"


def test_an_integer_value_is_shown_by_the_same_number_written_with_a_point():
    assert where_printed(3, [_command("run", "n = 3.0\n")])


def test_digits_inside_a_longer_number_or_word_are_not_the_number():
    commands = [_command("run", "id abc5\n15\n5.25\n")]
    assert where_printed(5, commands) == []


def test_numbers_are_found_at_any_depth_of_a_report_piece():
    piece = {"claim": "accuracy", "value": 0.7, "by_fold": [{"fold": 1, "score": 0.6}, [2, 0.5]], "note": "10 runs", "ok": True}
    found = dict(numbers_in(piece))
    assert found[("value",)] == 0.7
    assert found[("by_fold", 0, "score")] == 0.6
    assert found[("by_fold", 1, 0)] == 2
    assert found[("by_fold", 1, 1)] == 0.5
    assert ("ok",) not in found and ("note",) not in found


def _row(claim, value, go, command, **extra):
    return {"claim": claim, "value": value, "go": go, "command": command, **extra}


def _stands_at(value, at):
    for key in at:
        value = value[key]
    return value


def test_row_forms_are_found_at_any_depth_in_lists_and_dicts_with_where_each_stands():
    first = _row("held-out error", 0.142, 3, 5)
    second = _row("rows kept", 240, 1, 2)
    third = _row("rows kept", 239, 2, 1)
    report = {
        "found": {
            "error": first,
            "by_part": [{"part": 1, "kept": second}, [7, ("x", third)]],
            "plain": {"undamaged_rows": 240},
        },
        "needs": [],
    }

    found = row_forms(report)

    assert [_stands_at(report, row["at"]) for row in found] == [first, second, third]
    for row in found:
        written = _stands_at(report, row["at"])
        assert {key: row[key] for key in ("claim", "value", "go", "command")} == written


def test_a_whole_value_in_row_form_stands_at_the_empty_path_and_one_inside_it_is_found_too():
    inner = _row("rows kept", 240, 1, 2)
    outer = _row("summary", {"kept": inner}, 1, 1)

    found = row_forms(outer)

    assert [row["at"] for row in found] == [(), ("value", "kept")]
    assert found[1]["value"] == inner["value"]


@pytest.mark.parametrize("missing", ["claim", "value", "go", "command"])
def test_an_object_lacking_one_of_the_four_keys_is_not_in_row_form(missing):
    whole = _row("rows kept", 240, 1, 2)
    lacking = {key: item for key, item in whole.items() if key != missing}

    assert row_forms({"found": {"kept": whole}})
    assert row_forms({"found": {"kept": lacking}}) == []


def test_keys_beside_the_four_do_not_matter_and_what_the_four_hold_is_not_judged():
    plain = _row("rows kept", 240, 1, 2)
    with_more = _row("rows kept", 240, 1, 2, note="from clean.py", unit="rows")
    odd = _row(None, "many", 0, "first")

    assert [row["value"] for row in row_forms([plain, with_more, odd])] == [240, 240, "many"]
    assert row_forms(with_more)[0]["claim"] == row_forms(plain)[0]["claim"]


def _cyclic():
    loop = [_row("rows kept", 240, 1, 2)]
    loop.append(loop)
    held = {"found": {}}
    held["found"]["again"] = held
    return [loop, held]


_SHAPES_OF_VALUES = [
    None,
    5,
    float("nan"),
    "claim value go command",
    b"bytes",
    True,
    [],
    {},
    {1: "x", None: [2], ("a", "b"): {"claim": "c"}},
    {"claim", "value", "go", "command"},
    ["claim", "value", "go", "command"],
    {"claim": [], "value": {}, "go": None, "command": object()},
    {"found": [None, 3, "x", [[[]]], {"k": ()}]},
    *_cyclic(),
]


@pytest.mark.parametrize("value", _SHAPES_OF_VALUES)
def test_no_shape_of_value_raises(value):
    found = row_forms(value)

    assert isinstance(found, list)
    for row in found:
        assert isinstance(row["at"], tuple)


def test_a_value_nested_deeper_than_python_recurses_still_gives_its_row_form():
    deep = _row("rows kept", 240, 1, 2)
    for _ in range(10_000):
        deep = {"inner": [deep]}

    found = row_forms(deep)

    assert [row["value"] for row in found] == [240]
    assert _stands_at(deep, found[0]["at"])["value"] == 240
