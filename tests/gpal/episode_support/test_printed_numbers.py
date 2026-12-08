"""A reported number counts only where a library terminal tool of the run printed it and did not also have it typed in."""

import asyncio
import re
from decimal import Decimal

import pytest

from gpal.episodic_workflow.episode_support import terminal_command
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.printed_numbers import (
    LINE_IN_TEXT,
    LONG,
    LONG_NUMBER_IN_TEXT,
    TERMINAL_TOOLS,
    WHAT_COUNTS,
    WRITTEN,
    commands_of,
    numbers_in,
    printed_by,
    printed_in,
    row_forms,
    traced,
    where_printed,
)
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from tools.tool_output_limits import get_max_bytes
from tools.tool_output_truncate import truncation_notice


def _library(function):
    return f"{function.__module__}.{function.__qualname__}"


RUN_COMMAND = _library(run_command)


def _command(text, output, exit_code=0):
    return {"command": text, "exit_code": exit_code, "output": output}


def _call(k, library, returned, tool):
    return {"call": k, "tool": tool, "library": library, "arguments": {}, "returned": returned}


def _ran(k, text, output, exit_code=0):
    """A recorded call of the library's run_command that came back."""
    return _call(k, RUN_COMMAND, _command(text, output, exit_code), "run_command")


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
    for module in (terminal_command,):
        monkeypatch.setattr(module, "supplied", supplies.__getitem__)
    return supplies


def test_terminal_tools_name_run_command_as_it_names_itself():
    assert set(TERMINAL_TOOLS) == {f"{run_command.__module__}.{run_command.__qualname__}"}


def test_a_number_a_recorded_run_command_call_returned_is_found_with_its_line_text_and_exit_code(supply):
    command = "python3 -c \"print('score', 6 * 7); raise SystemExit(3)\""
    returned = asyncio.run(run_command(command))
    goes = [_go(1, _call(1, RUN_COMMAND, returned, "run_command"))]

    result = printed_by(42, goes, 1, 1)

    assert result["printed"] is True
    assert "42" in result["line"] and result["line"] in returned["output"]
    assert result["command"] == command
    assert result["exit_code"] == returned["exit_code"] == 3


def test_a_number_only_in_the_commands_an_outcome_wrote_is_not_found():
    written = {"commands": [_command("python measure.py", "score 42\n")]}
    goes = [_go(1, outcome=written)]

    assert commands_of(goes[0]) == []
    assert printed_by(42, goes, 1, 1)["printed"] is False
    assert traced(42, goes)["traced"] is False

    goes[0]["calls"].append(_ran(1, "python measure.py", "score 42\n"))
    assert printed_by(42, goes, 1, 1)["printed"] is True


@pytest.mark.parametrize("library", [None, _library(ask_model)])
def test_a_call_that_is_not_a_library_terminal_tool_gives_no_command_whatever_its_name(library):
    goes = [
        _go(
            1,
            _call(1, library, _command("python measure.py", "score 42\n"), "run_command"),
            _call(2, library, {"commands": [_command("python measure.py", "score 42\n")]}, "run_commands"),
        )
    ]

    assert commands_of(goes[0]) == []
    assert printed_by(42, goes, 1, 1)["printed"] is False
    assert traced(42, goes)["traced"] is False


def test_the_kth_command_of_a_go_counts_run_command_commands_in_the_order_they_ran():
    goes = [
        _go(1, _ran(1, "ls", "a.py\n")),
        _go(
            2,
            _ran(1, "python a.py", "first 11\n"),
            _ran(2, "python b.py", "second 22\n"),
            _ran(3, "python c.py", "third 33\n"),
            _ran(4, "python d.py", "fourth 44\n"),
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
    assert where_printed(0.93, commands_of(goes[0]))[0][WRITTEN] is True


def test_a_go_or_command_that_does_not_exist_or_is_not_whole_is_said_in_plain_words():
    goes = [_go(1, _ran(1, "ls", "a.py\n"), _ran(2, "python a.py", "score 0.81\n"))]
    assert printed_by(0.81, goes, 1, 2)["printed"] is True

    for go in (2, 0, -1, 1.0, "1", True, None):
        result = printed_by(0.81, goes, go, 2)
        assert result["printed"] is False
        assert repr(go) in result["why"]
    for command in (3, 0, 2.0, "2", True):
        result = printed_by(0.81, goes, 1, command)
        assert result["printed"] is False
        assert repr(command) in result["why"]


def test_with_no_command_the_last_command_of_that_go_that_printed_the_number_is_found_and_named():
    goes = [
        _go(1, _ran(1, "python other.py", "score 360\n")),
        _go(
            2,
            _ran(1, "python measure.py", "score 360\n"),
            _ran(2, "ls", "a.py\n"),
            _ran(3, "python measure.py --again", "score: 360\n"),
            _ran(4, "python report.py", "done\n"),
        ),
    ]
    ran = commands_of(goes[1])
    printers = [place for place, command in enumerate(ran, start=1) if where_printed(360, [command])]

    found = printed_by(360, goes, 2)

    assert found["printed"] is True
    assert found["command_number"] == max(printers)
    chosen = ran[found["command_number"] - 1]
    assert (found["command"], found["exit_code"]) == (chosen["command"], chosen["exit_code"])
    assert found["line"] in chosen["output"]
    assert found == printed_by(360, goes, 2, found["command_number"])
    assert printed_by(360, goes, 1)["command_number"] == 1


def test_with_a_command_given_the_answer_is_for_that_command_and_names_it():
    goes = [_go(1, _ran(1, "python a.py", "n 7\n"), _ran(2, "python b.py", "n 7\n"))]

    for command in (1, 2):
        found = printed_by(7, goes, 1, command)
        assert found["printed"] is True
        assert found["command_number"] == command
        assert found["command"] == commands_of(goes[0])[command - 1]["command"]


def test_with_no_command_a_number_only_in_a_commands_own_text_is_not_printed_by_it():
    goes = [_go(1, _ran(1, "python score.py", "score 0.93\n"), _ran(2, "echo 'score 0.93'", "score 0.93\n"))]

    found = printed_by(0.93, goes, 1)

    assert found["printed"] is True
    assert found["command"] == "python score.py"
    assert found["command_number"] == 1

    written = [_go(1, _ran(1, "ls", "a.py\n"), _ran(2, "echo 'score 0.93'", "score 0.93\n"))]
    only_written = printed_by(0.93, written, 1)
    assert only_written["printed"] is False
    assert "command 2" in only_written["why"]


def _go_running(how_many):
    return _go(1, *(_ran(k, f"python step_{k}.py", "nothing here\n") for k in range(1, how_many + 1)))


def test_with_no_command_and_none_that_printed_it_the_answer_says_how_many_the_go_ran():
    counts = (4, 7)
    whys = {}
    for how_many in counts:
        goes = [_go_running(how_many)]
        assert len(commands_of(goes[0])) == how_many
        result = printed_by(0.81, goes, 1)
        assert result["printed"] is False
        whys[how_many] = result["why"]

    for how_many in counts:
        assert str(how_many) in whys[how_many]
        assert all(str(other) not in whys[how_many] for other in counts if other != how_many)
    nothing_ran = printed_by(0.81, [_go_running(0)], 1)
    assert nothing_ran["printed"] is False and nothing_ran["why"]


def test_with_no_command_two_real_run_command_calls_give_the_later_one(supply):
    first = asyncio.run(run_command("python3 -c \"print('score', 12 * 30)\""))
    second = asyncio.run(run_command("python3 -c \"print('score again', 6 * 60); raise SystemExit(2)\""))
    goes = [_go(1, _call(1, RUN_COMMAND, first, "run_command"), _call(2, RUN_COMMAND, second, "run_command"))]

    found = printed_by(360, goes, 1)

    assert found["printed"] is True
    assert (found["command_number"], found["command"], found["exit_code"]) == (
        2,
        second["command"],
        second["exit_code"],
    )
    assert found["line"] in second["output"]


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
    [{"calls": [{"library": RUN_COMMAND, "returned": "score 42"}]}],
    [{"calls": [{"library": RUN_COMMAND, "returned": {"output": 42, "command": 42, "exit_code": "0"}}]}],
    [{"calls": [{"library": RUN_COMMAND, "returned": {"commands": [None, 42, {"output": ["score 42"]}, {}]}}]}],
    [{"calls": [{"library": ["x"], "returned": {}}]}],
    [
        {
            "go": 10**5000,
            "calls": [
                {
                    "call": 10**5000,
                    "library": RUN_COMMAND,
                    "arguments": {"timeout": 10**400},
                    "returned": {"command": "run", "output": "score 7\n", "exit_code": 10**5000},
                }
            ],
        }
    ],
]


@pytest.mark.parametrize("goes", _SHAPES_OF_GOES)
def test_no_shape_of_goes_raises(goes):
    for value in (42, 0.5, "42", None, float("nan"), True, 10**400, -(10**5000), [10**5000]):
        assert isinstance(traced(value, goes)["traced"], bool)
        for go in (1, 0, 2, 1.0, "1", None, 10**5000):
            for command in (1, 2, 0, "1", None, 10**400):
                result = printed_by(value, goes, go, command)
                assert result["printed"] is False
                assert result["why"]
            assert printed_by(value, goes, go) == printed_by(value, goes, go, None)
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
    searched = printed_by(777, goes, 1)
    assert searched["printed"] is False
    assert "cut" in searched["why"]
    whole = [_go(1, _ran(1, "python3 short.py", "middle 776\n"))]
    assert "cut" not in printed_by(777, whole, 1, 1)["why"]


def _cut_output(head, tail, *, flush):
    """An output the terminal cut between `head` and `tail`; with `flush` its notice touches both."""
    notice = truncation_notice(100, 200)
    return head + (notice.strip() if flush else notice) + tail


def _named_as_cut(why):
    """The command numbers a why names as cut, in the order named."""
    clause = re.search(r"of commands? ((?:\d+(?:, | and )?)+) (?:was|were) cut", why)
    return [int(number) for number in re.findall(r"\d+", clause.group(1))] if clause else []


@pytest.mark.parametrize("cut_places", [[2], [1, 3]])
def test_a_why_names_exactly_the_commands_whose_output_was_cut(cut_places):
    goes = [
        _go(
            1,
            *(
                _ran(k, f"python step_{k}.py", _cut_output("head 1\n", "tail 2\n", flush=False))
                if k in cut_places
                else _ran(k, f"python step_{k}.py", "nothing here\n")
                for k in (1, 2, 3)
            ),
        )
    ]

    why = printed_by(777, goes, 1)["why"]

    assert _named_as_cut(why) == cut_places


def test_digits_on_the_two_sides_of_a_cut_are_not_read_as_one_number():
    goes = [_go(1, _ran(1, "python count.py", _cut_output("seen 12", "34 items\n", flush=True)))]

    assert printed_by(1234, goes, 1, 1)["printed"] is False
    assert where_printed(1234, commands_of(goes[0])) == []
    assert printed_by(12, goes, 1, 1)["printed"] is True
    assert printed_by(34, goes, 1, 1)["printed"] is True


@pytest.mark.parametrize(
    "number", [10**400, -(10**400), 10**5000 + 7], ids=["ten_to_400", "minus_ten_to_400", "past_str_limit"]
)
def test_a_whole_number_of_any_size_is_found_where_a_command_printed_it(number):
    written = str(Decimal(number))
    goes = [_go(1, _ran(1, "ls", "a.py\n"), _ran(2, "python big.py", f"total {written}\n", exit_code=10**5000))]

    found = printed_by(number, goes, 1)

    assert found["printed"] is True
    assert found["command_number"] == 2 and written in found["line"]
    assert found["exit_code"] == 10**5000
    assert traced(number, goes) == {"traced": True, "go": 1, "command": 2, "line": found["line"]}
    assert [line["command"] for line in where_printed(number, commands_of(goes[0]))] == [2]
    other = number + 1
    missed = printed_by(other, goes, 1)
    assert missed["printed"] is False
    assert str(Decimal(other)) in missed["why"]
    assert traced(other, goes)["traced"] is False


def test_a_whole_number_of_any_size_as_the_go_or_command_is_said_to_be_missing():
    goes = [_go(1, _ran(1, "python a.py", "n 5\n"))]

    for huge in (10**400, 10**5000):
        no_go = printed_by(5, goes, huge, 1)
        no_command = printed_by(5, goes, 1, huge)
        assert no_go["printed"] is False and str(Decimal(huge)) in no_go["why"]
        assert no_command["printed"] is False and str(Decimal(huge)) in no_command["why"]
    assert printed_by(5, goes, 1, 1)["printed"] is True


def test_traced_finds_the_first_go_and_command_counted_from_1():
    goes = [
        _go(1, _ran(1, "echo 12", "12\n")),
        _go(2, _ran(1, "ls", "a.py\n"), _ran(2, "python count.py", "n=12\n")),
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
    piece = {"measure": "accuracy", "value": 0.7, "by_fold": [{"fold": 1, "score": 0.6}, [2, 0.5]], "note": "10 runs", "ok": True}
    found = dict(numbers_in(piece))
    assert found[("value",)] == 0.7
    assert found[("by_fold", 0, "score")] == 0.6
    assert found[("by_fold", 1, 0)] == 2
    assert found[("by_fold", 1, 1)] == 0.5
    assert ("ok",) not in found and ("note",) not in found


def _row(measure, value, go, command=None, **extra):
    row = {"measure": measure, "value": value, "go": go, **extra}
    if command is not None:
        row["command"] = command
    return row


def _stands_at(value, at):
    for key in at:
        value = value[key]
    return value


def test_row_forms_are_found_at_any_depth_in_lists_and_dicts_with_where_each_stands():
    first = _row("held-out error", 0.142, 3, 5)
    second = _row("score", 360, 1, 2)
    third = _row("score", 359, 2, 1)
    report = {
        "found": {
            "error": first,
            "by_part": [{"part": 1, "kept": second}, [7, ("x", third)]],
            "plain": {"plain_score": 360},
        },
        "needs": [],
    }

    found = row_forms(report)

    assert [_stands_at(report, row["at"]) for row in found] == [first, second, third]
    for row in found:
        written = _stands_at(report, row["at"])
        assert {key: row[key] for key in written} == written


def test_a_whole_value_in_row_form_stands_at_the_empty_path_and_one_inside_it_is_found_too():
    inner = _row("score", 360, 1, 2)
    outer = _row("summary", {"kept": inner}, 1, 1)

    found = row_forms(outer)

    assert [row["at"] for row in found] == [(), ("value", "kept")]
    assert found[1]["value"] == inner["value"]


@pytest.mark.parametrize("missing", ["measure", "value", "go"])
def test_an_object_lacking_measure_value_or_go_is_not_in_row_form(missing):
    whole = _row("score", 360, 1, 2)
    lacking = {key: item for key, item in whole.items() if key != missing}

    assert row_forms({"found": {"kept": whole}})
    assert row_forms({"found": {"kept": lacking}}) == []


def test_a_row_form_without_command_is_found_and_gives_command_none_while_a_given_command_is_kept():
    named = _row("score", 360, 1, 2)
    unnamed = _row("score", 360, 1)
    assert "command" not in unnamed

    found = row_forms({"named": named, "unnamed": unnamed})

    assert [row["at"] for row in found] == [("named",), ("unnamed",)]
    assert [row["command"] for row in found] == [named["command"], None]
    assert {key: found[1][key] for key in unnamed} == unnamed


def test_keys_beside_the_row_keys_do_not_matter_and_what_they_hold_is_not_judged():
    plain = _row("score", 360, 1, 2)
    with_more = _row("score", 360, 1, 2, note="from measure.py", unit="points")
    odd = _row(None, "many", 0, "first")

    assert [row["value"] for row in row_forms([plain, with_more, odd])] == [360, 360, "many"]
    assert row_forms(with_more)[0]["measure"] == row_forms(plain)[0]["measure"]


def _cyclic():
    loop = [_row("score", 360, 1, 2)]
    loop.append(loop)
    held = {"found": {}}
    held["found"]["again"] = held
    return [loop, held]


_SHAPES_OF_VALUES = [
    None,
    5,
    float("nan"),
    "measure value go command",
    b"bytes",
    True,
    [],
    {},
    {1: "x", None: [2], ("a", "b"): {"measure": "c"}},
    {"measure", "value", "go", "command"},
    ["measure", "value", "go", "command"],
    {"measure": [], "value": {}, "go": None, "command": object()},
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
    deep = _row("score", 360, 1, 2)
    for _ in range(10_000):
        deep = {"inner": [deep]}

    found = row_forms(deep)

    assert [row["value"] for row in found] == [360]
    assert _stands_at(deep, found[0]["at"])["value"] == 360


def test_a_count_is_printed_though_the_command_holds_that_value_written_another_way_and_a_number_it_only_repeats_is_not():
    # A run on a benchmark task counted 2 designs above a threshold of 2.0; the count is not the threshold.
    counted = where_printed(2, [_command("python3 count.py --above 2.0", "above 2.0: 2\n")])
    repeated = where_printed(2, [_command("echo above 2.0", "above 2.0\n")])
    typed = where_printed(2, [_command("echo above 2.0: 2", "above 2.0: 2\n")])

    assert [found[WRITTEN] for found in counted] == [False]
    assert [found[WRITTEN] for found in repeated] == [True]
    assert [found[WRITTEN] for found in typed] == [True]


def test_a_number_is_found_on_any_line_a_command_printed_it_not_only_the_first_that_shows_it():
    # A run on a benchmark task printed its threshold on an earlier line and its count, the same value, on a later one.
    goes = [_go(1, _ran(1, "python3 count.py --above 2.0", "above 2.0\ncount: 2\n"))]
    found = printed_by(2, goes, 1)
    named = printed_by(2, goes, 1, 1)
    assert found["printed"] and found["line"] == "count: 2"
    assert named["printed"] and named["line"] == found["line"]
    # A command that only repeats what its own text holds still printed nothing of its own.
    assert not printed_by(2, [_go(1, _ran(1, "echo above 2.0", "above 2.0\n"))], 1)["printed"]


# -- which numbers were written in the command -----------------------------------------


def test_a_line_that_stands_whole_in_the_commands_text_was_written_there_and_the_reason_says_so():
    for text in ('echo "count: 2"', "python3 -c \"print('count: 2')\""):
        goes = [_go(1, _ran(1, text, "count: 2\n"))]
        [found] = where_printed(2, commands_of(goes[0]))
        assert (found[LINE_IN_TEXT], found[LONG_NUMBER_IN_TEXT], found[WRITTEN]) == (True, False, True)
        refused = printed_by(2, goes, 1, 1)
        assert refused["printed"] is False
        assert '"count: 2"' in refused["why"] and refused["why"].endswith(WHAT_COUNTS)
        assert traced(2, goes)["traced"] is False


def test_a_number_of_three_or_more_digits_the_commands_text_holds_was_written_there_and_a_shorter_one_was_not():
    long_one = [_go(1, _ran(1, "python3 score.py --cut 0.142", "error 0.142\n"))]
    [found] = where_printed(0.142, commands_of(long_one[0]))
    assert (found[LINE_IN_TEXT], found[LONG_NUMBER_IN_TEXT], found[WRITTEN]) == (False, True, True)
    refused = printed_by(0.142, long_one, 1, 1)
    assert refused["printed"] is False and f"{LONG} or more digits" in refused["why"]

    short_one = [_go(1, _ran(1, "python3 score.py --cut 0.5", "error 0.5\n"))]
    assert printed_by(0.5, short_one, 1, 1)["printed"] is True
    # The writing matters still: a text that holds 200.0 did not write the 200 a command printed.
    written_otherwise = [_go(1, _ran(1, "python3 count.py --above 200.0", "above: 200\n"))]
    assert printed_by(200, written_otherwise, 1, 1)["printed"] is True


def test_a_long_script_whose_text_holds_small_numbers_counts_the_small_count_it_works_out_and_prints(supply):
    script = (
        "python3 - <<'PY'\n"
        "values = [1.5, 2.7, 3.1, 0.25]\n"
        "first = values[:2]\n"
        "mean = round(sum(first) / len(first), 2)\n"
        "above = sum(1 for value in values if value > 2.0)\n"
        "print('mean of the first two:', mean)\n"
        "print('count above 2.0:', above)\n"
        "PY"
    )
    returned = asyncio.run(run_command(script))
    goes = [_go(1, _call(1, RUN_COMMAND, returned, "run_command"))]
    assert re.search(r"(?<![\w.])2(?![\w.])", script), "the script's own text holds a 2 on its own"

    found = printed_by(2, goes, 1)

    assert found["printed"] is True and found["line"] == "count above 2.0: 2"
    assert printed_by(2, goes, 1, 1) == found
    assert traced(2, goes)["traced"] is True


def test_a_number_shown_on_several_lines_counts_when_any_line_shows_it_worked_out():
    text = 'echo "count: 2"; python3 count.py'
    goes = [_go(1, _ran(1, text, "count: 2\nfound 2 above the line\n"))]

    shown = where_printed(2, commands_of(goes[0]))

    assert [found[WRITTEN] for found in shown] == [True, False]
    assert printed_by(2, goes, 1, 1)["line"] == shown[1]["line"]
    assert printed_by(2, goes, 1)["line"] == shown[1]["line"]


def test_every_reason_a_number_does_not_count_ends_with_what_would():
    commands = {
        "not printed": _command("cat results.csv", "1.5\n2.5\n"),
        "line written": _command('echo "count: 2"', "count: 2\n"),
        "long number written": _command("python3 s.py --cut 0.142", "error 0.142\n"),
    }
    then = "carry out a command that works it out and prints it, then enter from that go"
    for name, command in commands.items():
        value = 0.142 if name == "long number written" else 2
        refused = printed_in(value, command, "the command of go 19", then)
        assert refused["printed"] is False, name
        assert refused["why"].startswith("the command of go 19 ") and refused["why"].endswith(then), name
        goes = [_go(1, _ran(1, command["command"], command["output"]))]
        assert printed_by(value, goes, 1)["why"].endswith(WHAT_COUNTS), name
        assert printed_by(value, goes, 1, 1)["why"].endswith(WHAT_COUNTS), name
