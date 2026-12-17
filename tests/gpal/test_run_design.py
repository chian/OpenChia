"""Behaviour contracts for the designing Episode with a human in the root's seat (``gpal.run.design_message``).

The human's words go to the designing Episode as the root's words would: in a
message it takes, under the pieces it reads them from, as they were written,
with the folder's directory and name filled in by code.
"""

from __future__ import annotations

from gpal.run import DESIGN_FOLDER, design_message
from gpal.episodic_workflow.root.design_child.messages.read_from_parent import read_from_parent
from episode_runtime.episode_folder import loaded
from episode_runtime.episode_folder_messages import message_problems

_SETTLE = "Which of the jobs in the queue failed for want of memory"
_NEEDS = [{"name": "failed_jobs", "what": "the jobs that failed for want of memory", "for": "to rerun them"}]
_KNOWN = "The scheduler's logs are in logs/; nothing has been tried yet."


def test_the_humans_words_reach_the_designing_episode_as_written_in_a_message_it_takes(tmp_path):
    folder = tmp_path / "episodes" / "memory_failures"
    message = design_message(folder, _SETTLE, _NEEDS, _KNOWN)

    with loaded(DESIGN_FOLDER) as design:
        assert message_problems(design, message) == []
    read = read_from_parent(message)
    assert (read["settle"], read["needs"], read["known"]) == (_SETTLE, _NEEDS, _KNOWN)
    assert (read["directory"], read["name"]) == (str(folder.parent.resolve()), folder.name)
