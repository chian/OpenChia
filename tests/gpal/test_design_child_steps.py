"""The designing Episode's steps, each one a go: write, patch, read and search, and the measured column of its credit.

Its goes are made as ``test_design_child`` makes them, with the real file tools acting in a working folder of the
test's own and a scripted model service. The contracts: a check go that gives made-up commands and answers adds what
passes_on_what_matters measured to the credit, as a column left out before it; a patch changes the text named and one
whose text is not there changes nothing and says why on the next go; a read or a search changes nothing, is not
checked again, and what it returned is shown on the next go only; a path outside the folder is not written.
"""

from __future__ import annotations

import pytest

from gpal.episodic_workflow.episode_support.episode_folder_checks_messages import COLUMN
from tests.gpal.test_design_child import ALL_MET, ANSWERS, CHECK, COMMANDS, READ, TINY, _write, built_around, design, designing  # noqa: F401


# TINY's read_from_parent taking the message the root's own code builds for a run: its needs under "given".
TAKES_THE_ROOTS_MESSAGE = (
    'ACCEPTS = {"folder": "where the tokenizers are", "needs": "what the parent needs back"}\n'
    "REQUIRED = ()\n\n\n"
    "def read_from_parent(message):\n"
    '    return dict(message["given"])\n'
)


def test_a_check_go_that_gives_commands_and_answers_adds_the_measured_column_to_the_credit(designing):
    designing.write_all({**TINY, "messages/read_from_parent.py": TAKES_THE_ROOTS_MESSAGE}, ALL_MET)
    without = designing.go(CHECK, verdicts=ALL_MET)
    measured = designing.go({**CHECK, "commands": COMMANDS, "answers": ANSWERS}, verdicts=ALL_MET)

    # Before a check go gives commands nothing is measured and the column is left out, not counted as nothing.
    assert without["measured"] is None and COLUMN in without["scoring"]["left_out"]
    share = measured["measured"]["seen"]["share"]
    assert share is not None and measured["scoring"]["columns"][COLUMN] == share
    # It is in the credit as it is in the scoring sheet, and every later change is measured again on the same inputs.
    assert designing.credit() == measured["scoring"]["credit"]
    again = designing.go(_write("goal.py", TINY["goal.py"] + "# again\n"), ALL_MET)
    assert again["measured"]["seen"]["share"] == share
    designing.go(READ, ALL_MET)
    assert f"WHAT WAS MEASURED\npasses_on_what_matters: {share:.2f}" in designing.shown()


def test_a_patch_changes_the_text_named_and_one_whose_text_is_not_there_changes_nothing_and_says_why(designing):
    designing.write_all(TINY, ALL_MET)
    changed = designing.go(
        {"choice": "patch", "why": "say what is measured", "file": "credit.py", "old": "How many measuring", "new": "The measuring"}, ALL_MET
    )
    assert changed["did"] == "patch" and changed["error"] is None and list(changed["wrote"]) == ["credit.py"]
    assert "The measuring outputs" in (designing.folder / "credit.py").read_text() and "checks" in changed

    missing = designing.go({"choice": "patch", "why": "no such text", "file": "credit.py", "old": "not in it", "new": "x"}, ALL_MET)
    assert missing["error"] and missing["wrote"] == {} and missing["nothing_done"] is True and "checks" not in missing
    # The credit holds, and the next go is shown why the patch did not go through.
    assert designing.record[-1]["credit_after"] == designing.record[-2]["credit_after"]
    designing.go(READ, ALL_MET)
    assert missing["error"] in designing.shown().split("EACH GO SO FAR", 1)[1]


def test_a_read_or_a_search_changes_nothing_and_what_it_returned_is_shown_on_the_next_go_only(designing):
    designing.write_all(TINY, ALL_MET)
    graded = len(designing.service.graded)
    read = designing.go({"choice": "read", "why": "the listing", "file": "notes/listing.txt", "where": "working_folder"}, ALL_MET)
    searched = designing.go({"choice": "search", "why": "where FORM is", "pattern": "^FORM ="}, ALL_MET)
    graded_after_looks = len(designing.service.graded)
    designing.go(_write("goal.py", TINY["goal.py"] + "# again\n"), ALL_MET)
    after_search = designing.shown()
    designing.go(READ, ALL_MET)

    assert read["read"]["found"] and "1|measure: python3 tok/measure.py NAME" in read["read"]["text"]
    assert searched["found"]["count"] == 1 and searched["found"]["matches"][0]["path"].endswith("task.py")
    # Neither was checked or judged again, nor moved the credit.
    assert "checks" not in read and "checks" not in searched
    assert [entry["credit_after"] - entry["credit_before"] for entry in designing.record[-4:-2]] == [0, 0]
    assert graded_after_looks == graded
    # What the read returned was shown on the go after it, and is gone once another go came between.
    assert "prints: error N" in designing.service.chooser_saw[-3] and "prints: error N" not in designing.shown()
    assert "task.py:" in after_search.split("WHAT THE LAST STEP RETURNED", 1)[1]


@pytest.mark.parametrize("path", ["../outside.py", "/tmp/outside.py"])
def test_a_write_to_a_path_outside_the_folder_is_an_answer_that_could_not_be_used(designing, path):
    outcome = designing.go(_write(path, "X = 1\n"))
    assert outcome["did"] == "nothing" and outcome["rejected"]["why"] and not (designing.folder.parent / "outside.py").exists()
