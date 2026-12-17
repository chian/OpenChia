"""A designing Episode whose folder a change breaks after a check go has given made-up commands.

Regression: in a real run, once a check go had given commands, a patch left the built folder's task.py unable to
compile; passes_on_what_matters, measured again after the change, returned no measured column, and the designing
Episode's own credit raised KeyError, ending the whole designing run. Its goes are made as ``test_design_child`` makes
them, with the real library tools and a scripted model service. The contract: the change that breaks the folder is
measured as nothing measured, the column left out of the scoring sheet; it is a version of its own whose score is a
number lower than the best version's, while the credit stays the best version's and the folder on disk stays the best
version, which loads; and the next go, which repairs the file, is measured again and gives back the version it broke.
"""

from __future__ import annotations

import math

from gpal.episodic_workflow.episode_support.episode_folder_checks_messages import COLUMN
from gpal.episodic_workflow.root.design_child.versions import BEST, SAVED, VERSION, VERSIONS, WORKING, standings
from episode_runtime.episode_folder import problems
from tests.gpal.test_design_child import ALL_MET, ANSWERS, CHECK, COMMANDS, TINY, design, designing  # noqa: F401
from tests.gpal.test_design_child_steps import TAKES_THE_ROOTS_MESSAGE

BROKEN = "async def go(summary, tools, children:\n"
WHOLE = "async def go(summary, tools, children):\n"


def test_a_change_that_leaves_the_folder_unable_to_load_is_a_lower_version_the_folder_stays_at_the_best_and_the_next_go_can_repair_it(
    designing,
):
    designing.write_all({**TINY, "messages/read_from_parent.py": TAKES_THE_ROOTS_MESSAGE}, ALL_MET)
    measured = designing.go({**CHECK, "commands": COMMANDS, "answers": ANSWERS}, verdicts=ALL_MET)
    assert measured["measured"]["seen"]["share"] is not None
    whole = designing.summary()[WORKING]

    broken = designing.go({"choice": "patch", "file": "task.py", "old": WHOLE, "new": BROKEN}, ALL_MET)
    credit = designing.credit()
    summary = designing.summary()
    stood = standings(summary[VERSIONS], summary["given"])

    assert broken["error"] is None and broken["measured"]["seen"]["measured"] == {COLUMN: None}
    assert "does not load" in broken["measured"]["reason"]
    assert COLUMN in broken["scoring"]["left_out"]
    assert isinstance(credit, float) and math.isfinite(credit) and credit == designing.record[-2]["credit_after"]
    assert summary[BEST] == whole != summary[WORKING] and stood[summary[WORKING]]["score"] < stood[whole]["score"]
    assert problems(designing.folder) == []

    repaired = designing.go({"choice": "patch", "file": "task.py", "old": BROKEN, "new": WHOLE}, ALL_MET)
    assert repaired["measured"]["seen"]["share"] == measured["measured"]["seen"]["share"]
    assert repaired[SAVED][VERSION] == whole and not repaired[SAVED]["new"]
    assert designing.credit() == credit
