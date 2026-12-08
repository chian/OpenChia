"""The example lookup: what it hands back is decided by what each registered example declares of itself.

The contracts: with no example registered it says so and hands back none; of two registered examples, the one whose
card names words of the request comes back before the one whose card holds them only in what it is for, and one
whose card holds no word of the request does not come back; each example comes back with the paths of its files in
the examples place, and why; a card that does not declare every part, or names a folder that is not there, is
refused with words naming it; and every example registered in the library's own place is a folder that loads.
"""

from __future__ import annotations

import asyncio
import json

import pytest

from gpal.episodic_workflow.episode_support import example_lookup
from gpal.episodic_workflow.episode_support.example_lookup import CARD, look_up_examples
from method_loop.episode_folder import problems


def _card(name, **said):
    card = {
        "name": name,
        "title": f"{name} title",
        "subject": "general",
        "description": "settles one question",
        "use_when": "a question of this kind",
        "do_not_use_when": "a question of another kind",
        "shown_by": "a real run that reached its stop with every need found",
    }
    return card | said


def register(place, *cards):
    """An examples place holding these cards, each with a folder of two files."""

    place.mkdir(exist_ok=True)
    for card in cards:
        (place / card["name"] / "messages").mkdir(parents=True, exist_ok=True)
        (place / card["name"] / "task.py").write_text(f"# the task of {card['name']}\n", encoding="utf-8")
        (place / card["name"] / "messages" / "internal_summary.py").write_text("# its summary\n", encoding="utf-8")
    (place / example_lookup.INDEX).write_text(json.dumps({"examples": list(cards)}), encoding="utf-8")
    return place


@pytest.fixture
def place(tmp_path, monkeypatch):
    monkeypatch.setattr(example_lookup, "EXAMPLES", tmp_path / "examples")
    return tmp_path / "examples"


def _look(about):
    return asyncio.run(look_up_examples(about))


def test_with_no_example_registered_it_says_so_and_hands_back_none(place):
    register(place)

    found = _look("count the lines that hold a word")

    assert found["registered"] == 0 and found["examples"] == []
    assert "no example" in found["said"].casefold()
    json.dumps(found)


def test_the_example_whose_card_names_the_request_comes_back_before_one_that_only_serves_it(place):
    like = _card("lines_with_word", title="Lines that hold a word", subject="counting lines")
    serves = _card("error_by_command", title="Error of a command", use_when="counting lines of output to measure an error")
    unlike = _card("share_of_answers", title="Share of answers", subject="survey", use_when="answers to a survey")
    register(place, serves, unlike, like)

    found = _look("count the lines in each file that hold a word")

    names = [example["name"] for example in found["examples"]]
    assert names == ["lines_with_word", "error_by_command"]
    assert found["registered"] == 3
    first = found["examples"][0]
    assert {part: first[part] for part in CARD} == like
    assert "lines" in first["why"] and "word" in first["why"]
    # Its files are where a read in the examples place finds them.
    assert first["files"] and all((place / file).is_file() for file in first["files"])


def test_a_request_whose_words_no_card_holds_hands_back_none_and_says_so(place):
    register(place, _card("lines_with_word", title="Lines that hold a word"))

    found = _look("simulate the queue of a bank")

    assert found["examples"] == [] and found["registered"] == 1
    assert "none of the 1" in found["said"].casefold()


def test_words_of_the_request_in_do_not_use_when_are_named_and_the_example_still_comes_back(place):
    register(place, _card("lines_with_word", title="Lines that hold a word", do_not_use_when="files too big to read"))

    [example] = _look("lines that hold a word in big files")["examples"]

    assert "do_not_use_when" in example["why"] and "big" in example["why"]


def test_a_card_that_does_not_declare_every_part_or_names_no_folder_is_refused_with_its_name(place):
    register(place, _card("lines_with_word"))
    index = place / example_lookup.INDEX
    for cards, named in (
        ([{**_card("lines_with_word"), "shown_by": ""}], "shown_by"),
        ([_card("not_there")], "not_there"),
        ([_card("lines_with_word"), _card("lines_with_word")], "lines_with_word"),
    ):
        index.write_text(json.dumps({"examples": cards}), encoding="utf-8")
        with pytest.raises(ValueError, match=named):
            _look("lines")


def test_every_example_registered_in_the_librarys_own_place_is_a_folder_that_loads():
    found = asyncio.run(look_up_examples(""))
    for card in json.loads((example_lookup.EXAMPLES / example_lookup.INDEX).read_text(encoding="utf-8"))["examples"]:
        assert problems(example_lookup.folder_of(card, example_lookup.EXAMPLES)) == [], card["name"]
    assert found["examples"] == []


def test_an_example_that_is_anothers_child_is_found_inside_its_parents_folder(place):
    parent = _card("lines_in_folders", title="Lines in several folders")
    child = _card("lines_in_one_folder", title="Lines in one folder") | {example_lookup.INSIDE: "lines_in_folders"}
    (place / "lines_in_folders" / "lines_in_one_folder").mkdir(parents=True)
    (place / "lines_in_folders" / "lines_in_one_folder" / "task.py").write_text("# the child's task\n", encoding="utf-8")
    register(place, parent)
    (place / example_lookup.INDEX).write_text(json.dumps({"examples": [parent, child]}), encoding="utf-8")

    found = asyncio.run(example_lookup.look_up_examples("lines in one folder"))

    by_name = {example["name"]: example for example in found["examples"]}
    assert by_name["lines_in_one_folder"]["files"] == ["lines_in_folders/lines_in_one_folder/task.py"]
    assert "lines_in_folders/lines_in_one_folder/task.py" in by_name["lines_in_folders"]["files"]
