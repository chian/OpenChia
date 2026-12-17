"""What the designing Episode shows of the library is read from the library when it is shown.

The contracts: an example registered in the examples place is listed with the part its file is like, under its own
card's words, with nothing changed in GPAL, and is gone from the listing once it is taken out; every file of shared
functions the library holds stands in THE LIBRARY TOOLS with what the file says of itself, and a function is
described in full only for a file the folder being designed holds a copy of.
"""

import json

from gpal.episodic_workflow.episode_support import example_lookup, library_search
from gpal.episodic_workflow.episode_support.library_copies import shared_modules
from gpal.episodic_workflow.root.design_child import task, task_parts

CARD = {"name": "count_rows", "title": "Rows counted in a table", "subject": "a hands-on Episode that counts",
        "description": "Counts the rows that meet a condition and reports the count.", "use_when": "counting",
        "do_not_use_when": "nothing is counted", "shown_by": "a real run"}


def _registered(place, cards):
    place.mkdir(exist_ok=True)
    (place / example_lookup.INDEX).write_text(json.dumps({"examples": cards}), encoding="utf-8")
    for card in cards:
        folder = place / card["name"]
        folder.mkdir(exist_ok=True)
        (folder / "goal.py").write_text('GOAL = "g"\nRESULT = "r"\n', encoding="utf-8")
        (folder / "credit.py").write_text('MEANING = "m"\n\n\ndef credit(summary):\n    return 0.0\n', encoding="utf-8")


def test_an_example_put_in_the_library_is_listed_with_its_part_by_its_own_card_and_gone_when_taken_out(tmp_path, monkeypatch):
    place = tmp_path / "episodes"
    monkeypatch.setattr(example_lookup, "EXAMPLES", place)
    _registered(place, [])
    before = task_parts.library_for("credit")
    _registered(place, [CARD])
    listed = task_parts.library_for("credit")
    _registered(place, [])

    assert "count_rows/credit.py" not in before and task_parts.library_for("credit") == before
    assert "count_rows/credit.py" in listed and CARD["title"] in listed and CARD["description"] in listed
    assert "count_rows/credit.py" not in task_parts.library_for("goal").replace("count_rows/goal.py", "")


def test_what_was_made_here_is_listed_file_by_file_a_copied_folder_is_one_line_and_only_a_held_file_is_described_in_full():
    held = library_search.first_ready_function()[0].rsplit("/", 1)[-1]
    none, some = task._library(), task._library({held})
    rows = library_search.folders()

    # What was made here stands file by file; the words do not grow with the copied code, whose folder is one line.
    assert all(f"- {file['file']}: " in none for row in rows for file in row["ready"])
    assert all((f"- {row['type']}/: " in none) == bool(row["copied"]) for row in rows)
    assert sum(row["copied"] for row in rows) > none.count("\n- ")
    assert f"copied as support/{held}" in some and f"copied as support/{held}" not in none
