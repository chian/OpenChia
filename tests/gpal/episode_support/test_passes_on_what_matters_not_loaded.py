"""A folder that does not load is measured as nothing by passes_on_what_matters, in the form its other returns use.

Regression: in a real run a patch left the built folder's task.py unable to compile, passes_on_what_matters returned
the not-loaded result every check shares, with no measured column under "seen", and the designing Episode's credit,
which reads that column, raised KeyError. The contract: whatever the folder, the check's result holds the measured
column; a folder that does not load holds it as nothing measured (share None, the column None), still says why (its
load problems and the reason), and the scoring sheet leaves the column out, as it does for every other measurement that
could not be made.
"""

from __future__ import annotations

from gpal.episodic_workflow.episode_support.episode_graders import scoring_sheet
from gpal.episodic_workflow.episode_support.episode_folder_checks_messages import COLUMN
from tests.gpal.episode_support.test_episode_folder_checks_messages import folder, measure


def test_a_folder_that_does_not_load_is_measured_as_nothing_and_says_why(tmp_path):
    made = folder(tmp_path, "broken")
    (made / "task.py").write_text((made / "task.py").read_text() + "\ndef go(:\n", encoding="utf-8")

    found = measure(made)

    assert not found["passed"]
    assert found["seen"]["share"] is None and found["seen"]["measured"] == {COLUMN: None}
    assert any("task.py" in problem for problem in found["seen"]["load_problems"])
    assert "does not load" in found["reason"]
    # The scoring sheet takes it as it takes every other measurement that could not be made: the column left out.
    scored = scoring_sheet({}, 2, 4, found["seen"]["measured"])
    assert COLUMN in scored["left_out"] and scored == {**scoring_sheet({}, 2, 4), "left_out": scored["left_out"]}
