"""What the designing Episode is shown of each library tool agrees with what the tool does.

An Episode the designing Episode builds calls its own copy of each library tool
the way the shown words say. So each tool of the library, the file a copy is
made from, is called for real here and what it returns is held against the
words ``_module_block`` renders for it, the words a designer reads.
"""

import ast
import asyncio
import json
import re

import pytest

from function_library.commands import terminal_command
from function_library.file_tools import file_tools
from function_library.model_asking import model_asking
from function_library.printed_numbers import printed_numbers
from function_library.statistical_tests import statistical_tests
from gpal.episodic_workflow.episode_support.outcome_words import OUTCOME_WORDS
from gpal.episodic_workflow.root.design_child.task import _module_block, public_names
from llm_call_library import ModelTransportResponse

JSON_VALUES = {"string": "some text", "number": 1.5, "integer": 2, "boolean": True, "array": [], "object": {}}


def shown(module, name):
    return _module_block(module, (name,))


def shown_with_its_module(module):
    """The words of a whole module of the library as the designer reads them, every tool of it together."""
    return _module_block(module, public_names(module))


def keys_in(value):
    """Every key of every dict inside ``value``."""
    if isinstance(value, dict):
        return set(value) | {key for item in value.values() for key in keys_in(item)}
    if isinstance(value, (list, tuple)):
        return {key for item in value for key in keys_in(item)}
    return set()


def unnamed(returned, words):
    return sorted(key for key in keys_in(returned) if f'"{key}"' not in words)


@pytest.fixture
def working_folder(tmp_path, monkeypatch):
    folder = tmp_path / "work"
    folder.mkdir()
    supplies = {"terminal": {"backend": "local", "cwd": str(folder)}, "state_dir": str(tmp_path / "state")}
    for module in (file_tools, terminal_command):
        monkeypatch.setattr(module, "supplied", supplies.__getitem__)
    return folder


def test_every_key_a_terminal_or_file_tool_returns_is_named_in_its_shown_words(working_folder):
    do = asyncio.run
    (working_folder / "notes.txt").write_text("rows: 7\n")
    (working_folder / "dup.py").write_text("A = 1\nA = 1\n")
    returned = {
        "run_command": [do(terminal_command.run_command("echo rows: 7; exit 3"))],
        "read_file": [do(file_tools.read_file("notes.txt")), do(file_tools.read_file("nowhere.txt"))],
        "write_file": [
            do(file_tools.write_file("calc.py", "x = y")),
            do(file_tools.write_file("broken.py", "def f(:\n")),
            do(file_tools.write_file("plain.txt", "x")),
            # What "tested" holds when the file written could not be read.
            {"tested": file_tools._test(None, "local")},
        ],
        "patch_file": [do(file_tools.patch_file("calc.py", "x = y", "x = 2")), do(file_tools.patch_file("dup.py", "A = 1", "A = 2"))],
        "search_files": [do(file_tools.search_files("rows")), do(file_tools.search_files("["))],
    }
    module_of = {"run_command": terminal_command}
    for name, answers in returned.items():
        module = module_of.get(name, file_tools)
        assert name in public_names(module)
        # patch_file's "tested" is said to be as write_file gives it, so the module's words are read whole.
        words = shown_with_its_module(module)
        for answer in answers:
            assert unnamed(answer, words) == [], (name, answer)


def test_every_key_a_printed_number_function_returns_is_named_in_its_shown_words(working_folder):
    ran = asyncio.run(terminal_command.run_command("python3 -c 'print(\"rows above 2.0:\", 3 + 4)'; echo 'rows: 9'"))
    call = {"call": 1, "tool": "run_command", "library": printed_numbers.TERMINAL_TOOLS[0], "arguments": {}, "returned": ran}
    goes = [{"go": 1, "outcome": {}, "calls": [call]}]
    returned = {
        "commands_of": [printed_numbers.commands_of(goes[0])],
        "printed_by": [printed_numbers.printed_by(7, goes, 1), printed_numbers.printed_by(9, goes, 1)],
        "where_printed": [printed_numbers.where_printed(9, printed_numbers.commands_of(goes[0]))],
        "traced": [printed_numbers.traced(7, goes), printed_numbers.traced(9, goes)],
    }
    assert returned["printed_by"][0]["printed"] and not returned["printed_by"][1]["printed"]
    for name, answers in returned.items():
        for answer in answers:
            assert unnamed(answer, shown(printed_numbers, name)) == [], (name, answer)


def test_the_example_numbers_in_shows_is_what_it_gives():
    words = shown(printed_numbers, "numbers_in")
    given, gives = re.search(r"numbers_in\((\{.*?\})\) gives (\[.*?\])\.", words).groups()
    assert printed_numbers.numbers_in(ast.literal_eval(given)) == ast.literal_eval(gives)


def test_the_example_where_printed_shows_is_what_it_gives_called_as_shown():
    words = shown(printed_numbers, "where_printed")
    given, gives = re.search(r"For example where_printed\((.*?)\) gives (\[.*?\])\.", words).groups()
    assert printed_numbers.where_printed(*ast.literal_eval(f"({given})")) == ast.literal_eval(gives)


def test_what_a_rejection_holds_is_named_in_its_shown_words():
    words = shown(model_asking, "Rejection")
    assert sorted(name for name in vars(model_asking.Rejection("code", "where", "detail")) if name not in words) == []


def _descriptions(words):
    return [ast.literal_eval(said) for said in re.findall(r"form_and_check\((\{.*?\})\)``", words)]


def _answers_the_form_requires(form):
    """For each branch of ``form``, an answer holding exactly what the form requires for it, each piece of its type."""
    properties = form["properties"]
    branches = form.get("anyOf") or [{}]
    answers = []
    for branch in branches:
        answer = {name: JSON_VALUES[properties[name]["type"]] for name in form.get("required", [])}
        answer.update({name: JSON_VALUES[branch["properties"][name]["type"]] for name in branch.get("required", [])})
        for name, said in branch.get("properties", {}).items():
            if "enum" in said:
                answer[name] = said["enum"][0]
        answers.append(answer)
    return answers


def test_the_shown_description_makes_a_pair_whose_check_admits_every_answer_its_form_requires():
    descriptions = _descriptions(shown(model_asking, "form_and_check")) + _descriptions(shown(model_asking, "ask_model"))
    assert len(descriptions) == 2
    for description in descriptions:
        form, admit = model_asking.form_and_check(description)
        for answer in _answers_the_form_requires(form):
            assert admit(answer) == answer


def test_the_words_the_shown_kind_lists_make_a_piece_that_is_one_of_them_and_are_the_outcome_words():
    words = shown(model_asking, "form_and_check")
    listed = ast.literal_eval(re.search(r"one of \((\[.*?\])\)", words).group(1))
    form, admit = model_asking.form_and_check({"requires": {"outcome": listed}})

    assert form["properties"]["outcome"]["enum"] == listed and set(listed) == set(OUTCOME_WORDS)
    for word in listed:
        assert admit({"outcome": word}) == {"outcome": word}
    with pytest.raises(model_asking.Rejection):
        admit({"outcome": "another"})


class _Answers:
    def __init__(self, answer):
        self.answer = answer

    async def __call__(self, request):
        return ModelTransportResponse(self.answer, {})


def test_the_answer_ask_models_example_gives_is_what_it_returns_for_that_answer(monkeypatch):
    words = shown(model_asking, "ask_model")
    (description,) = _descriptions(words)
    gives = json.loads(re.search(r"FORM\)`` gives ``(\{.*?\})``", words).group(1))
    monkeypatch.setattr(model_asking, "supplied", {"model_transport": _Answers(json.dumps(gives)), "settings": {}}.__getitem__)
    form, admit = model_asking.form_and_check(description)

    assert asyncio.run(model_asking.ask_model("chooses the next step", "Answer in JSON.", "where it stands", admit, form)) == gives


def _sheet_examples():
    """Each statistical test's shown example: its name, the arguments, and the parts of the sheet the words say."""
    found = {}
    for name in statistical_tests.TESTS:
        words = shown(statistical_tests, name)
        called, arguments, parts = re.search(r"``(\w+)\((.*?)\)`` gives a sheet with\s+``(\{.*?\})``", words).groups()
        found[name] = (called, ast.literal_eval(f"({arguments},)"), ast.literal_eval(parts))
    return found


def test_each_statistical_tests_shown_example_is_the_sheet_that_test_gives():
    for name, (called, arguments, parts) in _sheet_examples().items():
        assert called == name
        sheet = statistical_tests.TESTS[name].grader(*arguments)
        for part, said in parts.items():
            assert sheet[part] == pytest.approx(said, abs=5e-5) if said is not None else sheet[part] is None, (name, part)
        # The parts of a sheet are named where the module is shown.
        assert unnamed({key: None for key in sheet}, shown(statistical_tests, name)) == []
