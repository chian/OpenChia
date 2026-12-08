"""Whatever test the library holds and describes, the root can enter through it with nothing in the root naming it."""

from __future__ import annotations

import pytest

from gpal.episodic_workflow.episode_support import library_entries
from gpal.episodic_workflow.episode_support.statistical_tests import TESTS
from gpal.episodic_workflow.root import task as root_task

MEASURE = {"name": "error_on_heldout", "meaning": "error on held-out cases", "better": "lower", "without_work": 1.0,
         "target": 0.15, "change_that_matters": 0.01, "weight": 1.0, "quoted_from_task": "the error on held-out cases"}


def _printed(entry) -> str:
    """What a command would print for an entry's measurements: each number on a line with words beside it."""

    lines = []
    for measure in entry.measures:
        given = entry.example[measure]
        for place, number in enumerate(given if isinstance(given, list) else [given], start=1):
            lines.append(f"{measure} {place}: {number}")
    return "\n".join(lines) + "\n"


@pytest.mark.parametrize("entry", library_entries.ENTRIES, ids=lambda entry: entry.name)
def test_the_root_enters_through_each_test_the_library_describes(entry):
    step = {"go": 3, "command": "python3 measure.py", "exit_code": 0, "output": _printed(entry), "truth": None}
    asked = {**entry.example, "measure": MEASURE["name"]}

    came = root_task.entered([asked], step, 1, "calculated", None, [MEASURE])

    assert not came["written"]
    (row,) = came["rows"]
    sheet = TESTS[entry.name].grader(*(entry.example[measure] for measure in entry.measures))
    assert row["test"] == entry.name and row["value"] == sheet["value"]
    # The row carries the certainty its own test states for this measure, and nothing else decides it.
    scale = abs(MEASURE["target"] - MEASURE["without_work"])
    assert row["certainty"] == pytest.approx(TESTS[entry.name].certainty(sheet, scale)["certainty"])


def test_a_measurement_no_command_printed_is_not_entered_through_any_test():
    entry = next(entry for entry in library_entries.ENTRIES if entry.name == "average_of_repeats")
    step = {"go": 3, "command": "python3 measure.py", "exit_code": 0, "output": "nothing measured\n", "truth": None}
    came = root_task.entered([{**entry.example, "measure": MEASURE["name"]}], step, 1, "calculated", None, [MEASURE])
    assert not came["rows"] and came["written"]
