"""Behaviour contracts for a further message from the parent to a run going on, and for following a record as it grows.

The tree is one Episode written by the test. Its first go sends a message to
its own run through ``send_to_run`` while the run is going on, as a human in
its parent's seat would from another process: the line goes into the same
record beside the run's own events. Its second go does nothing, and its stop
rule ends it.
"""

from __future__ import annotations

import asyncio
import json
import textwrap
from pathlib import Path

import pytest

from episode_runtime.folder_runner import RECORD, ParentMessages, RecordTail, continue_tree, recorded_runs, run_tree, send_to_run

_WORDS = "Keep the file names as they are; I rename them myself."

_TALKER = {
    "goal.py": """
        GOAL = "Make one go that does something, then stop."
        RESULT = "Whether the go was made."
    """,
    "task.py": """
        async def go(summary, tools, children):
            if summary["sent"]:
                return {"nothing_done": True}
            return {"sent": await tools["send_word"]()}
    """,
    "episode.py": f"""
        from episode_runtime.episode_folder_run import supplied
        from episode_runtime.folder_runner import send_to_run

        def send_word():
            return send_to_run(supplied("record_dir"), "talker", {_WORDS!r}, by="human")["said"]

        TOOLS = {{"send_word": send_word}}
    """,
    "credit.py": """
        MEANING = "One once the go was made."

        def credit(summary):
            return 1.0 if summary["sent"] else 0.0
    """,
    "yield_estimator.py": """
        FORMULA = "The next gain equals the last one."
        SETTINGS = {}

        def fit(record, settings):
            gain = record[-1]["credit_after"] - record[-1]["credit_before"]
            return {"fitted": True, "expected_next_gain": gain, "upper": record[-1]["credit_after"] + gain}

        def should_stop(fit_result, settings):
            return fit_result["expected_next_gain"] <= 0
    """,
    "messages/read_from_parent.py": """
        ACCEPTS = {}
        REQUIRED = ()

        def read_from_parent(message):
            return {}
    """,
    "messages/internal_summary.py": """
        def internal_summary(given, outcomes):
            return {"sent": any("sent" in outcome for outcome in outcomes)}
    """,
    "messages/final_to_parent.py": """
        OFFERS = {"sent": "whether the go was made"}

        def final_to_parent(summary, asked):
            return {"found": {"sent": summary["sent"]}, "not_settled": {}, "needs": []}
    """,
}

_ASK = {"settle": "whether a go is made", "for": "the test", "asked": ["sent"], "given": {}}


def _ran(tmp_path: Path) -> Path:
    folder = tmp_path / "talker"
    for file, source in _TALKER.items():
        target = folder / file
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(textwrap.dedent(source).lstrip(), encoding="utf-8")
    record_dir = tmp_path / "record"
    asyncio.run(run_tree(folder, _ASK, record_dir=record_dir, supplies={"record_dir": str(record_dir)}))
    return record_dir


def test_words_sent_to_a_run_going_on_are_what_it_takes_and_leave_its_record_whole(tmp_path):
    record_dir = _ran(tmp_path)
    (run,) = recorded_runs(record_dir / RECORD)

    # The run takes the words as they were written, with who wrote them and how many goes it had made then.
    assert ParentMessages(record_dir / RECORD).to(run.run) == [{"said": _WORDS, "by": "human", "after_go": 0}]
    # The further message is not taken for the run's opening message, and the record still continues as a record.
    assert run.message == _ASK
    assert run.reported is not None
    assert asyncio.run(continue_tree(tmp_path / "talker", record_dir=record_dir, supplies={}))["report"] == run.reported["report"]
    # A run that has reported is going on no longer, so nothing can be sent to it.
    with pytest.raises(LookupError):
        send_to_run(record_dir, "talker", "more words", by="human")


def test_following_a_record_hands_every_event_once_and_none_half_written(tmp_path):
    whole = (_ran(tmp_path) / RECORD).read_bytes()
    events = [json.loads(line) for line in whole.splitlines()]
    growing = tmp_path / "growing.jsonl"
    tail = RecordTail(growing)
    handed = tail.read()  # before the record exists
    # The record is written in pieces cut inside lines, as a process writing it is read part way through a line.
    for cut in range(0, len(whole), 97):
        with growing.open("ab") as written:
            written.write(whole[cut : cut + 97])
        handed += tail.read()
    assert handed == events
