"""A reported number counts only if a command printed it and did not also have it typed in."""

from gpal.episodic_workflow.episode_support.printed_numbers import numbers_in, printed_by, traced, where_printed


def _command(text, output, exit_code=0):
    return {"command": text, "exit_code": exit_code, "output": output}


def test_printed_number_is_traced_to_its_go_and_command():
    goes = [
        {"commands": [_command("ls", "a.py\n")]},
        {"commands": [_command("echo hi", "hi\n"), _command("python run.py", "start\nscore 0.8123\n")]},
    ]
    result = traced(0.8123, goes)
    assert result["traced"] is True
    assert (result["go"], result["command"]) == (1, 1)
    assert "0.8123" in result["line"]


def test_number_only_in_an_account_is_not_traced():
    goes = [{"commands": [_command("python run.py", "score 0.5\n")]}]
    result = traced(0.9, goes)
    assert result["traced"] is False
    assert result["why"]


def test_echo_of_a_typed_number_is_not_traced():
    goes = [{"commands": [_command("echo 'score 0.93'", "score 0.93\n")]}]
    result = traced(0.93, goes)
    assert result["traced"] is False
    assert where_printed(0.93, goes[0]["commands"])[0]["also_in_command_text"] is True


def test_a_later_honest_print_traces_after_an_echo():
    goes = [
        {"commands": [_command("echo 12", "12\n")]},
        {"commands": [_command("python count.py", "n=12\n")]},
    ]
    assert traced(12, goes)["go"] == 1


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


def _run():
    return [
        {"commands": [_command("ls", "a.py\n"), _command("python a.py", "score 0.81\n")]},
        {"commands": [_command("python b.py", "other 0.4\n"), _command("echo 0.93", "0.93\n")]},
    ]


def test_a_number_the_named_command_printed_is_found():
    result = printed_by(0.81, _run(), 0, 1)
    assert result["printed"] is True
    assert "0.81" in result["line"]


def test_a_number_printed_only_by_another_command_is_not_found():
    goes = _run()
    assert printed_by(0.81, goes, 0, 0)["printed"] is False
    assert printed_by(0.81, goes, 1, 0)["printed"] is False
    assert printed_by(0.81, goes, 0, 1)["printed"] is True


def test_a_number_in_the_named_commands_own_text_is_not_found():
    result = printed_by(0.93, _run(), 1, 1)
    assert result["printed"] is False
    assert "written" in result["why"]


def test_a_go_or_command_that_does_not_exist_is_said_in_plain_words():
    goes = _run()
    assert "no go 5" in printed_by(0.81, goes, 5, 0)["why"]
    assert "no go -1" in printed_by(0.81, goes, -1, 0)["why"]
    assert "no command 7" in printed_by(0.81, goes, 0, 7)["why"]
    assert printed_by(0.81, goes, 0, 7)["printed"] is False


def test_numbers_are_found_at_any_depth_of_a_report_piece():
    piece = {"claim": "accuracy", "value": 0.7, "by_fold": [{"fold": 1, "score": 0.6}, [2, 0.5]], "note": "10 runs", "ok": True}
    found = dict(numbers_in(piece))
    assert found[("value",)] == 0.7
    assert found[("by_fold", 0, "score")] == 0.6
    assert found[("by_fold", 1, 0)] == 2
    assert found[("by_fold", 1, 1)] == 0.5
    assert ("ok",) not in found and ("note",) not in found
