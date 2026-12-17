"""The file tools: one step each on one file in the run's working folder, with no model.

A write or a patch of a Python file comes back with what reading the file as
the edit left it says; any other edit comes back with "tested" None.
"""

import asyncio

import pytest

from function_library.commands import terminal_command
from function_library.file_tools import file_tools
from function_library.file_tools.file_tools import (
    patch_file,
    read_file,
    read_text,
    search_files,
    write_file,
)


@pytest.fixture
def working_folder(tmp_path, monkeypatch):
    folder = tmp_path / "work"
    folder.mkdir()
    supplies = {"terminal": {"backend": "local", "cwd": str(folder)}, "state_dir": str(tmp_path / "state")}
    for module in (file_tools, terminal_command):
        monkeypatch.setattr(module, "supplied", supplies.__getitem__)
    return folder


def do(call):
    return asyncio.run(call)


def test_a_read_gives_the_lines_asked_for_with_their_numbers_and_how_long_the_file_is(working_folder):
    (working_folder / "notes.txt").write_text("".join(f"line {number}\n" for number in range(1, 31)))

    whole = do(read_file("notes.txt"))
    part = do(read_file("notes.txt", first_line=10, lines=3))

    assert whole["found"] and whole["lines_in_file"] == 30 and whole["text"].splitlines()[0] == "1|line 1"
    assert part["text"].splitlines() == ["10|line 10", "11|line 11", "12|line 12"]
    assert part["lines_in_file"] == whole["lines_in_file"]


def test_a_long_file_comes_back_whole_with_nothing_cut(working_folder):
    written = "".join(f"row {number}: {'x' * 90}\n" for number in range(6000))
    (working_folder / "answer.txt").write_text(written)

    whole = do(read_text("answer.txt"))

    assert len(written) > 500_000
    assert whole["found"] and whole["text"] == written


def test_the_whole_text_comes_back_as_written_where_a_read_by_lines_shortens_a_long_line(working_folder):
    # A table handed in as one line of JSON: the judge of it has to see all of it, and the read by lines shows a part.
    written = '{"cells": [' + ", ".join(f'"value {number}"' for number in range(1, 900)) + "]}"
    (working_folder / "answer.txt").write_text(written)

    whole = do(read_text("answer.txt"))
    by_lines = do(read_file("answer.txt"))

    assert whole["found"] and whole["text"] == written and whole["error"] is None
    assert len(by_lines["text"]) < len(written)


def test_the_whole_text_of_a_file_that_is_not_there_is_said_to_be_missing(working_folder):
    missing = do(read_text("nowhere.txt"))

    assert not missing["found"] and missing["text"] == "" and missing["error"]


def test_a_file_that_is_not_there_is_said_to_be_missing_and_nothing_is_made(working_folder):
    missing = do(read_file("nowhere.txt"))

    assert not missing["found"] and missing["text"] == "" and missing["error"]
    assert not (working_folder / "nowhere.txt").exists()


def test_a_write_puts_the_whole_text_in_place_and_makes_the_folders_above_it(working_folder):
    answered = do(write_file("made/here/task.py", "VALUE = 3\n"))

    assert answered["error"] is None and answered["written"] == len("VALUE = 3\n")
    assert (working_folder / "made" / "here" / "task.py").read_text() == "VALUE = 3\n"
    assert do(read_file("made/here/task.py"))["text"] == "1|VALUE = 3"


def test_a_write_over_a_file_already_there_replaces_it_though_no_earlier_call_read_it(working_folder):
    # Every call is a step of its own: a file another call wrote, or one that was there before, is written over whole.
    (working_folder / "credit.py").write_text("OLD = 1\n")
    first = do(write_file("credit.py", "NEW = 2\n"))
    second = do(write_file("credit.py", "NEWER = 3\n"))

    assert first["error"] is None and second["error"] is None
    assert (working_folder / "credit.py").read_text() == "NEWER = 3\n"


def test_a_patch_changes_the_text_named_and_one_that_names_text_not_there_changes_nothing(working_folder):
    (working_folder / "credit.py").write_text("def credit(summary):\n    return 0.0\n")

    changed = do(patch_file("credit.py", "return 0.0", 'return float(summary["found"])'))
    unchanged = do(patch_file("credit.py", "return 1.5", "return 2.5"))

    assert changed["changed"] and changed["error"] is None and "+    return float" in changed["diff"]
    assert not unchanged["changed"] and unchanged["error"] and unchanged["diff"] == ""
    assert (working_folder / "credit.py").read_text() == 'def credit(summary):\n    return float(summary["found"])\n'


def test_a_search_names_the_lines_that_hold_the_pattern_in_the_files_whose_names_fit(working_folder):
    (working_folder / "tool_listing.txt").write_text("name: search\narguments: keyword, limit\nname: fetch\narguments: ids\n")
    (working_folder / "other.md").write_text("arguments are not listed here\n")

    found = do(search_files("^arguments:", name="*.txt"))
    none = do(search_files("no such words anywhere"))

    assert found["count"] == 2 and [match["line"] for match in found["matches"]] == [2, 4]
    assert all(match["path"].endswith("tool_listing.txt") and match["text"].startswith("arguments:") for match in found["matches"])
    assert none["count"] == 0 and none["matches"] == []


def test_a_search_that_finds_many_lines_brings_every_one_back_with_its_count(working_folder):
    # The wrapped tool answers five lines or more in a dense text in place of its list; a search once came back from
    # it as "50 lines hold ..." with no line at all.
    (working_folder / "errors.txt").write_text("".join(f"bpe error 0.1{number}\n" for number in range(7)))
    (working_folder / "notes.md").write_text("no number here\nchar error 0.17\n")

    found = do(search_files("error"))

    assert found["error"] is None and found["count"] == len(found["matches"]) == 8
    by_file = {}
    for match in found["matches"]:
        by_file.setdefault(match["path"].rsplit("/", 1)[-1], []).append((match["line"], match["text"]))
    assert by_file == {"errors.txt": [(number + 1, f"bpe error 0.1{number}") for number in range(7)], "notes.md": [(2, "char error 0.17")]}


def test_a_search_finding_more_lines_than_it_brings_back_says_how_many_hold_the_pattern(working_folder):
    (working_folder / "errors.txt").write_text("".join(f"error {number}\n" for number in range(12)))

    found = do(search_files("error", most=5))

    assert len(found["matches"]) == 5 and found["count"] == 12
    assert [match["text"] for match in found["matches"]] == [f"error {number}" for number in range(5)]


def test_a_search_counts_every_line_that_holds_the_pattern_however_many(working_folder):
    # The count is the real count: more lines than any count the wrapped tool would stop at on its own.
    (working_folder / "errors.txt").write_text("".join(f"error {number}\n" for number in range(3000)))

    found = do(search_files("error", most=5))

    assert len(found["matches"]) == 5 and found["count"] == 3000


def test_a_write_that_fails_says_why_and_reports_nothing_written(working_folder):
    (working_folder / "taken").write_text("a file, not a folder\n")

    refused = do(write_file("taken/inside.txt", "cannot go here\n"))

    assert refused["written"] is None and refused["error"]
    assert not (working_folder / "taken" / "inside.txt").exists()


def test_a_write_to_a_path_that_is_a_folder_says_nothing_was_written(working_folder):
    (working_folder / "models").mkdir()

    refused = do(write_file("models", "cannot be a file\n"))

    assert refused["written"] is None and refused["error"] and refused["tested"] is None
    assert (working_folder / "models").is_dir()


def test_a_python_file_written_with_a_syntax_error_is_written_and_comes_back_naming_the_line(working_folder):
    text = "def train(rows):\n    return sum(rows\n"

    answered = do(write_file("train.py", text))

    assert answered["error"] is None and answered["written"] == len(text) and answered["path"] == "train.py"
    assert (working_folder / "train.py").read_text() == text
    tested = answered["tested"]
    assert tested["clean"] is False
    [problem] = tested["problems"]
    assert problem["line"] == 2 and "compile" in problem["what"]


def test_a_clean_python_file_written_comes_back_clean(working_folder):
    answered = do(write_file("made/here/train.py", "def train(rows):\n    return sum(rows)\n"))

    assert answered["error"] is None
    assert answered["tested"] == {"clean": True, "problems": [], "cannot_read": []}


def test_a_python_file_importing_a_module_the_running_python_does_not_find_comes_back_clean_with_that_said(working_folder):
    answered = do(write_file("train.py", "import a_module_nobody_wrote\n\nprint(a_module_nobody_wrote.fit())\n"))

    tested = answered["tested"]
    assert tested["clean"] is True and tested["problems"] == []
    [note] = tested["cannot_read"]
    assert "a_module_nobody_wrote" in note and "not known" in note


def test_everything_that_could_not_be_read_is_named(working_folder):
    modules = [f"nobody_wrote_{number}" for number in range(12)]

    tested = do(write_file("many_imports.py", "".join(f"import {module}\n" for module in modules)))["tested"]

    assert tested["clean"] is True
    assert "more_not_read" not in tested
    assert all(any(module in note for note in tested["cannot_read"]) for module in modules)


def test_a_patch_that_uses_a_name_nothing_defines_comes_back_with_that_name_and_its_line(working_folder):
    (working_folder / "credit.py").write_text("def credit(summary):\n    return 0.0\n")

    patched = do(patch_file("credit.py", "return 0.0", "return 0.0 + bonus"))

    assert patched["changed"] and patched["error"] is None and "+    return 0.0 + bonus" in patched["diff"]
    [problem] = patched["tested"]["problems"]
    assert problem["line"] == 2 and "bonus" in problem["what"] and problem["text"] == "return 0.0 + bonus"


def test_a_python_file_with_many_problems_names_every_one(working_folder):
    names = [f"missing_{number}" for number in range(12)]
    text = "".join(f"value_{number} = {name}\n" for number, name in enumerate(names))

    tested = do(write_file("many.py", text))["tested"]

    assert "more" not in tested
    assert [problem["line"] for problem in tested["problems"]] == list(range(1, len(names) + 1))


def test_an_edit_that_is_not_of_python_or_was_refused_comes_back_untested(working_folder):
    (working_folder / "taken").write_text("a file, not a folder\n")

    text_file = do(write_file("notes.txt", "def broken(:\n"))
    refused = do(write_file("taken/inside.py", "def broken(:\n"))
    not_patched = do(patch_file("notes.txt", "not there", "anything"))
    unpatched_python = do(patch_file("absent.py", "not there", "anything"))

    assert text_file["error"] is None and text_file["tested"] is None
    assert refused["written"] is None and refused["error"] and refused["tested"] is None
    assert not not_patched["changed"] and not_patched["tested"] is None
    assert not unpatched_python["changed"] and unpatched_python["error"] and unpatched_python["tested"] is None


def test_a_named_line_is_quoted_without_its_indent_and_a_line_that_is_not_there_is_not(tmp_path):
    # A message that says "task.py line 2" says the line too: its file is shown to its writer without line numbers.
    file = tmp_path / "task.py"
    file.write_text("def go():\n    said.append(', '.join(items))\n\n", encoding="utf-8")

    assert file_tools.line_said(file, 2) == " (that line reads: said.append(', '.join(items)))"
    assert file_tools.line_said(file, 3) == "" and file_tools.line_said(file, 9) == "" and file_tools.line_said(tmp_path / "none.py", 1) == ""


def _wrapped_search_says(monkeypatch, said):
    async def stand_in(tool, **arguments):
        return said

    monkeypatch.setattr(file_tools, "_call", stand_in)


def test_a_search_the_wrapped_tool_stopped_early_says_so_with_the_tools_own_words(monkeypatch):
    said = {
        "total_count": 3,
        "matches": [{"path": "/w/a.py", "line": 1, "content": "error"}],
        "truncated": True,
        "total_count_is_lower_bound": True,
        "limit_reason": "search_timeout",
        "_hint": "Results truncated.",
    }
    _wrapped_search_says(monkeypatch, said)

    found = do(search_files("error"))

    assert found["unfinished"] == {piece: said[piece] for piece in ("truncated", "limit_reason", "total_count_is_lower_bound", "_hint")}
    assert found["count"] >= len(found["matches"]) and len(found["matches"]) == 1


def test_a_search_the_wrapped_tool_finished_says_nothing_of_stopping_early(monkeypatch):
    _wrapped_search_says(monkeypatch, {"total_count": 1, "matches": [{"path": "/w/a.py", "line": 1, "content": "error"}]})

    found = do(search_files("error"))

    assert found["unfinished"] is None and found["count"] == 1 and found["error"] is None
