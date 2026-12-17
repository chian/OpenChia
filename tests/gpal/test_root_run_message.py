"""What the root's own code makes of a run choice: nothing the root's model wrote is dropped without a word.

The case builds the root's summary from made-up outcomes with its own ``internal_summary``, admits a run choice with
its own admitter, makes the run's message with ``msg_to_child`` and shows it with its own view of the Episodes it
built, a real built folder (the example ``share_with_needs`` of the checks' tests) standing in the directory where
built folders are kept.

The contract: a piece the model wrote beside a run entry's own parts reaches the Episode under "given"; a piece it
wrote under a name code also fills is kept beside code's; the check of the message takes every such piece; and the
root is shown the pieces a built Episode knows by name under "knows_by_name".
"""

from __future__ import annotations

import shutil
from pathlib import Path

from gpal.episodic_workflow.root.messages.internal_summary import internal_summary
from gpal.episodic_workflow.root.messages.msg_to_child import AS_WRITTEN, msg_to_child
from gpal.episodic_workflow.root.task_admit import RUN_ENTRY_PARTS, _admitter
from gpal.episodic_workflow.root.task_view import _built, _GoContext
from episode_runtime.episode_folder import loaded
from episode_runtime.episode_folder_messages import message_problems

TASK = "Count the files that hold the word. The result is judged on the share of files holding it."
EXAMPLE = Path(__file__).parent / "episode_support" / "episode_folders" / "share_with_needs"
NAME = "count_files"
MEASURE = {
    "name": "share", "meaning": "the share of files holding the word", "better": "higher", "without_work": 0.0,
    "target": 1.0, "change_that_matters": 0.05, "weight": 1, "quoted_from_task": "The result is judged on the share of files holding it.",
}
NAMED = {"choice": "name_measures", "measures": [MEASURE], "limits": [], "truths": [], "at": 0.0, "started": 0.0}
NEEDS = [{"name": "share", "what": "the share", "for": "to weigh it", "measure": "share"}]
DESIGNED = {
    "choice": "design",
    "episode": NAME,
    "commissioned": [
        {
            "child": "design_child",
            "request": {"name": NAME, "needs": NEEDS},
            "taken": {"found": {"episode": NAME, "levels": dict.fromkeys(("static", "scripted", "real", "criteria"), 0.5)}, "not_settled": {}, "needs": []},
        }
    ],
    "at": 10.0,
    "started": 0.0,
}
ENTRY = {"episode": NAME, "settle": "what share of the files hold the word", "for": "weighing", "given": {"word": "needle"}}


class Children:
    """What the system tells a go of its children: the built folders kept in ``folder``, and no ended run."""

    def __init__(self, folder):
        self.folder = str(folder)

    def names(self):
        return sorted(path.name for path in Path(self.folder).iterdir() if path.is_dir())

    def goes(self, name):
        raise LookupError(name)

    def last_run(self, name):
        return None


def _context(tmp_path):
    folder = tmp_path / "built"
    shutil.copytree(EXAMPLE, folder / NAME, ignore=shutil.ignore_patterns("__pycache__"))
    summary, children = internal_summary({"task": TASK}, [NAMED, DESIGNED]), Children(folder)
    return _GoContext(summary, {}, children, _built(summary, children), 30.0)


def _sent(context, entry):
    """The message the system sends the built Episode for one run entry, as the root's own code makes it."""
    chosen = _admitter(context)({"choice": "run", "runs": [entry]})
    return msg_to_child(NAME, context.summary, chosen["commission"][0]["request"])


def test_a_piece_written_beside_a_run_entrys_own_parts_reaches_the_episode_under_given(tmp_path):
    context = _context(tmp_path)
    beside = {"paper_id": "100200300", "search_hint": "search for one word at a time"}

    sent = _sent(context, {**ENTRY, **beside})

    assert not set(beside) & set(RUN_ENTRY_PARTS)
    assert {piece: sent["given"][piece] for piece in beside} == beside
    assert sent["given"]["word"] == ENTRY["given"]["word"]
    assert not set(beside) & set(sent)


def test_a_piece_written_both_beside_the_entry_and_under_given_keeps_both(tmp_path):
    sent = _sent(_context(tmp_path), {**ENTRY, "word": "haystack"})

    assert sent["given"]["word"] == ENTRY["given"]["word"] and sent["given"]["word_outside_given"] == "haystack"


def test_a_piece_the_model_wrote_under_a_name_code_fills_is_kept_beside_codes(tmp_path):
    context = _context(tmp_path)
    mine = [{"name": "count", "what": "my own count", "for": "a check"}]

    differs = _sent(context, {**ENTRY, "given": {**ENTRY["given"], "needs": mine}})
    same = _sent(context, {**ENTRY, "given": {**ENTRY["given"], "needs": NEEDS}})
    plain = _sent(context, ENTRY)

    assert differs["given"]["needs"] == plain["given"]["needs"] and differs["given"][f"needs{AS_WRITTEN}"] == mine
    assert same["given"] == plain["given"]


def test_the_check_of_the_message_takes_every_piece_the_model_wrote(tmp_path):
    context = _context(tmp_path)
    sent = _sent(context, {**ENTRY, "paper_id": "100200300", "given": {**ENTRY["given"], "needs": "my own"}})

    with loaded(Path(context.children.folder) / NAME) as folder:
        named = folder.parts["read_from_parent"].ACCEPTS
        assert not {"paper_id", f"needs{AS_WRITTEN}"} & set(named)
        assert message_problems(folder, sent) == []


def test_the_root_is_shown_the_pieces_a_built_episode_knows_by_name(tmp_path):
    context = _context(tmp_path)

    shown = context.built[NAME]

    with loaded(Path(context.children.folder) / NAME) as folder:
        assert shown["knows_by_name"] == dict(folder.parts["read_from_parent"].ACCEPTS)
    assert "accepts" not in shown
