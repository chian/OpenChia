"""The lookup of the library's lessons (``lesson_lookup``) and how the designing Episode shows them.

The contracts: a registered example Episode with no lesson is said to have none, and has one once a lesson file
stands in its place; a file that is no lesson is refused with why; the lessons that hold a word of a request
come back ranked, one whose own subject holds it before one that holds it only in when to use it, and none that holds
no word; the lookup of examples brings the lessons the reading says fit; and a lesson is shown with the part it bears
on, whole when it ranks among the most pertinent to what is being designed or the folder holds a copy of its
function's file, and counted otherwise.
"""

import asyncio
import json

import pytest

from gpal.episodic_workflow.episode_support import example_lookup, lesson_lookup, library_search
from gpal.episodic_workflow.root.design_child import task_parts

LESSON = '''LESSON = {
    "topic": "Counting the rows of a table that meet a condition",
    "use_when": "the Episode reports how many rows hold a value",
    "files": ("task.py",),
    "says": "Count with one command and keep the line that shows the count.",
}
'''
CARD = {"name": "count_rows", "title": "Rows counted in a table", "subject": "a hands-on Episode that counts",
        "description": "Counts rows.", "use_when": "counting", "do_not_use_when": "nothing is counted", "shown_by": "a test"}


@pytest.fixture
def place(tmp_path, monkeypatch):
    place = tmp_path / "episodes"
    (place / "count_rows").mkdir(parents=True)
    (place / "count_rows" / "goal.py").write_text('GOAL = "g"\nRESULT = "r"\n', encoding="utf-8")
    (place / example_lookup.INDEX).write_text(json.dumps({"examples": [CARD]}), encoding="utf-8")
    monkeypatch.setattr(example_lookup, "EXAMPLES", place)
    return place


def _taught(place, text=LESSON, topic="counting_rows"):
    folder = place / lesson_lookup.LESSONS / "count_rows"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{topic}.py").write_text(text, encoding="utf-8")
    return folder / f"{topic}.py"


def test_an_example_episode_has_no_lesson_until_one_stands_in_its_place(place):
    before = [subject["name"] for subject in lesson_lookup.without_lessons()]
    _taught(place)
    held = [lesson for lesson in lesson_lookup.lessons() if lesson["kind"] == "episode"]

    assert "count_rows" in before and "count_rows" not in [subject["name"] for subject in lesson_lookup.without_lessons()]
    assert [(lesson["about"], lesson["of"]) for lesson in held] == [("count_rows", "episodes/count_rows")]


@pytest.mark.parametrize("text", ['LESSON = {"topic": "t"}\n', "LESSON = 3\n", "OTHER = {}\n", LESSON.replace('"says"', '"shows": "x",\n    "says"')])
def test_a_file_that_is_no_lesson_is_refused_with_why(place, text):
    with pytest.raises(ValueError) as refused:
        lesson_lookup.read(_taught(place, text))
    assert "counting_rows.py" in str(refused.value)


def test_the_lessons_that_hold_a_word_come_back_ranked_and_the_examples_lookup_brings_what_the_reading_says_fits(place, monkeypatch):
    _taught(place)
    _taught(place, LESSON.replace("Counting the rows of a table that meet a condition", "Keeping a tally").replace("how many rows hold a value", "rows are tallied"), "a_tally")
    found = library_search.ranked("rows of a table", lesson_lookup.lessons())
    ours = [lesson["path"].rsplit("/", 1)[-1] for lesson in found if lesson["kind"] == "episode"]

    # Both hold "rows"; the one whose topic holds the words comes before the one that holds one only in when to use it.
    assert ours == ["counting_rows.py", "a_tally.py"] and all(lesson["why"] for lesson in found)
    assert not library_search.ranked("zzzqqq", lesson_lookup.lessons())

    async def reading(role, instructions, text, admit, form):
        if "fits" in form["properties"]:
            return admit({"fits": [{"n": text.count("\n", 0, text.index("count_rows of")) - 2, "how": "it counts rows"}]})
        return admit({"summary": "Count with one command.", "not_found": "Nothing is missing."})

    monkeypatch.setattr(library_search, "ask_model", reading)
    with_examples = asyncio.run(example_lookup.look_up_examples("rows of a table"))
    assert [lesson["about"] for lesson in with_examples["lessons"]] == ["count_rows"] and with_examples["summary"] == "Count with one command."


def test_a_lesson_stands_whole_with_its_part_when_pertinent_and_as_a_line_otherwise(place):
    _taught(place)
    summary = {"given": {"settle": "how many rows of the table hold a value above 2", "needs": []}, "files": {}}
    pertinent = task_parts.lessons_for("task", summary)
    other = task_parts.lessons_for("task", {"given": {"settle": "zzzqqq", "needs": []}, "files": {}})
    says = "Count with one command and keep the line that shows the count."

    assert says in pertinent
    # A lesson that holds no word of what is being designed is counted, not shown.
    assert says not in other and "more lesson" in other
    assert "counting_rows.py" not in task_parts.lessons_for("credit", summary)


def test_what_tests_say_of_a_part_comes_with_the_lessons_that_rank_highest_for_their_words_and_nothing_said_brings_none(place):
    _taught(place)
    hint = task_parts.library_hints("the count of rows of the table is not shown by any line", ["task.py"])

    assert "counting_rows.py" in hint and "Counting the rows of a table" in hint
    # Offered as a line, never the lesson whole, and nothing when tests said nothing or the lesson bears on another file.
    assert "Count with one command" not in hint
    assert task_parts.library_hints("", ["task.py"]) == ""
    assert "counting_rows.py" not in task_parts.library_hints("the count of rows of the table is not shown", ["credit.py"])
