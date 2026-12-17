"""Finding what a large library holds for a need (``library_search``).

The contracts: the library is shown as a map of its folders, whose line for a folder changes when a file is put in
it; a word few lessons hold counts for more than a word most hold; a thing the request names outright comes first; a
thing made for Episodes built here ranks above the same lesson of a copy of another system's code that no example
uses; and the lookup returns the lessons the reading says fit, with its summing up, or, when the reading cannot be
made, the leading lessons unread with the failure in its own words.
"""

import asyncio
import json

import pytest

from gpal.episodic_workflow.episode_support import example_lookup, lesson_lookup, library_copies, library_search


def _lesson(topic, use_when="designing an Episode"):
    return f'LESSON = {{"topic": {topic!r}, "use_when": {use_when!r}, "files": ("task.py",), "says": "It is said."}}\n'


@pytest.fixture
def library(tmp_path, monkeypatch):
    """A small library of the test's own: one folder of shared functions with three files and their lessons."""

    place = tmp_path / "library"
    (place / "episodes").mkdir(parents=True)
    (place / "episodes" / example_lookup.INDEX).write_text(json.dumps({"examples": []}), encoding="utf-8")
    for module in (library_copies, lesson_lookup, library_search):
        monkeypatch.setattr(module, "LIBRARY", place)
    monkeypatch.setattr(example_lookup, "EXAMPLES", place / "episodes")
    for name, topic in (("weigh_rows", "Weighing rows by a tally"), ("sum_rows", "Summing rows"), ("count_rows", "Counting rows")):
        _thing(place, name, topic)
    return place


def _thing(place, name, topic, kind="tables"):
    (place / kind).mkdir(exist_ok=True)
    (place / kind / f"{name}.py").write_text(f'"""{topic}."""\n\n\ndef {name}(rows):\n    """{topic}."""\n    return rows\n', encoding="utf-8")
    lessons = place / kind / lesson_lookup.LESSONS / name / name
    lessons.mkdir(parents=True)
    (lessons / "how.py").write_text(_lesson(topic), encoding="utf-8")


def test_the_map_gives_each_folder_once_and_its_line_changes_when_a_file_is_put_in_it(library):
    before = {row["type"]: row for row in library_search.folders()}
    _thing(library, "mean_rows", "Averaging rows")
    _thing(library, "plot_rows", "Drawing rows", kind="drawing")
    after = {row["type"]: row for row in library_search.folders()}

    assert set(before) == {"tables"} and set(after) == {"tables", "drawing"}
    assert (len(after["tables"]["ready"]), after["tables"]["lessons"]) == (len(before["tables"]["ready"]) + 1, before["tables"]["lessons"] + 1)
    # A file that is a copy of another system's code is counted and not read.
    (library / library_search.BROUGHT).write_text(json.dumps({"tables/mean_rows.py": {"original": "x.py"}}), encoding="utf-8")
    now = {row["type"]: row for row in library_search.folders()}["tables"]
    assert now["copied"] == 1 and "tables/mean_rows.py" not in [file["file"] for file in now["ready"]]


def test_a_word_few_lessons_hold_counts_for_more_than_a_word_most_hold(library):
    found = library_search.ranked("rows with a tally", lesson_lookup.lessons())

    # All three hold "rows"; one alone holds "tally", and it comes first by more than the others differ.
    assert [lesson["about"] for lesson in found][0] == "weigh_rows"
    assert found[0]["rank"] > found[1]["rank"] == found[2]["rank"]


def test_a_thing_the_request_names_outright_comes_first(library):
    found = library_search.ranked("how count_rows is called on rows with a tally", lesson_lookup.lessons())

    assert found[0]["about"] == "count_rows" and "names it" in found[0]["why"]


def test_a_copy_of_another_systems_code_that_no_example_uses_ranks_below_a_thing_made_here(library):
    _thing(library, "tally_copied", "Keeping a tally of marks")
    _thing(library, "tally_made", "Keeping a tally of marks")
    (library / library_search.BROUGHT).write_text(json.dumps({"tables/tally_copied.py": {"original": "x.py"}}), encoding="utf-8")
    found = {lesson["about"]: lesson for lesson in library_search.ranked("a tally of marks", lesson_lookup.lessons())}

    assert found["tally_made"]["ready"] and not found["tally_copied"]["ready"]
    assert found["tally_made"]["rank"] > found["tally_copied"]["rank"]


def test_the_lookup_returns_what_the_reading_says_fits_with_its_summing_up(library, monkeypatch):
    asked = []

    async def reading(role, instructions, text, admit, form):
        asked.append(text)
        if "fits" in form["properties"]:
            return admit({"fits": [{"n": 1, "how": "it weighs rows as the need asks"}]})
        return admit({"summary": "Use weigh_rows.", "not_found": "Nothing is missing."})

    monkeypatch.setattr(library_search, "ask_model", reading)
    found = asyncio.run(library_search.find("rows with a tally", lesson_lookup.lessons()))

    assert [(lesson["about"], lesson["why"]) for lesson in found["lessons"]] == [("weigh_rows", "it weighs rows as the need asks")]
    assert found["summary"] == "Use weigh_rows." and found["not_found"] == "Nothing is missing."
    # The summing up was made from the fitting lesson whole, and the count of what holds a word is said.
    assert "It is said." in asked[-1] and found["matched"] == 3 and str(found["matched"]) in found["said"]


def test_when_the_reading_cannot_be_made_the_leading_lessons_come_back_unread_with_why(library, monkeypatch):
    async def down(role, instructions, text, admit, form):
        raise RuntimeError("the model service answered 503")

    monkeypatch.setattr(library_search, "ask_model", down)
    found = asyncio.run(library_search.find("rows with a tally", lesson_lookup.lessons()))

    assert found["lessons"] and found["lessons"][0]["about"] == "weigh_rows" and found["read"] == 0
    assert "the model service answered 503" in found["said"]


def test_a_request_that_holds_no_word_of_any_lesson_brings_nothing_and_asks_nothing(library, monkeypatch):
    async def never(*_):
        raise AssertionError("nothing to read")

    monkeypatch.setattr(library_search, "ask_model", never)
    found = asyncio.run(library_search.find("zzzqqq", lesson_lookup.lessons()))

    assert found["lessons"] == [] and found["matched"] == 0


def test_a_need_that_names_a_folder_is_answered_from_that_folder_alone(library, monkeypatch):
    _thing(library, "plot_rows", "Drawing rows", kind="drawing")

    async def down(role, instructions, text, admit, form):
        raise RuntimeError("not read")

    monkeypatch.setattr(library_search, "ask_model", down)
    everywhere = asyncio.run(library_search.find("rows", lesson_lookup.lessons()))
    narrowed = asyncio.run(library_search.find("rows in drawing/", lesson_lookup.lessons()))

    assert everywhere["matched"] == 4
    assert [lesson["about"] for lesson in narrowed["lessons"]] == ["plot_rows"] and "drawing/" in narrowed["said"]
