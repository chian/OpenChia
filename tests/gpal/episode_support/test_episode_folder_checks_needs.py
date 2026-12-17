"""The checks that a folder takes the message its parent's code builds and that its credit follows its needs.

The example ``share_with_needs`` counts, with one command its model gives, how
many text files hold a word, and reports the share for its parent's measure; ``lines_in_files_with_word``
requires "word" and "files", which no parent's code gives. The contracts:
``needs_come_back`` builds its trial message only from the needs and the
situation, as the root's msg_to_child adds them, so a folder that requires a
piece code never gives is refused before any go, in the loop's own sentences;
a folder that takes the message and whose trial report a run takes passes,
whether each need was found or truthfully not settled, with why; and
``credit_rises_with_needs`` passes only when credit gives more to the summary
whose report fills one more need, trying no pair that differs in anything else.
"""

from __future__ import annotations

import asyncio
import shutil
from pathlib import Path

from gpal.episodic_workflow.episode_support.episode_folder_checks_needs import credit_rises_with_needs, needs_come_back, run_message
from gpal.episodic_workflow.root.messages.msg_to_child import msg_to_child

FOLDERS = Path(__file__).parent / "episode_folders"
SHARE = FOLDERS / "share_with_needs"
LINES = FOLDERS / "lines_in_files_with_word"
NEEDS = [
    {"name": "share", "what": "the share of the files that hold the word", "for": "to weigh it", "measure": "share_held"},
    {"name": "counted", "what": "how many hold it, in words", "for": "to read it"},
]
RAN = [{"command": "python3 count.py", "exit_code": 0, "output": "files holding the word: 1 of 2\nshare: 0.5\nlines in a.txt: 3\n"}]
# What the folder's model answers when it is asked for the counting command.
ANSWERS = [{"command": "python3 count.py", "why": "it counts the files"}]


def _check(folder, ran=RAN, answers=ANSWERS):
    return asyncio.run(needs_come_back(folder, "what share of the files hold the word", NEEDS, [], ["share_held"], ran, answers))


def test_the_trial_message_gives_under_given_exactly_what_the_roots_code_adds_to_a_run():
    subject = ["the text files in the working folder"]
    conditions = [{"name": "text_only", "quoted_from_task": "only the text files"}]
    summary = {
        "measures": [], "subject": subject, "conditions": conditions, "situation": [],
        "episodes": {"built": {"needs": NEEDS, "built_around": []}},
    }
    root = msg_to_child("built", summary, {"settle": "s", "for": "f", "given": {}})
    trial = run_message("s", NEEDS, (), (), subject, conditions)
    assert trial["given"] == root["given"] and trial["asked"] == root["asked"]


def test_a_folder_that_requires_what_the_roots_code_never_gives_is_refused_before_any_go():
    found = _check(LINES)
    assert not found["passed"]
    refused = found["seen"]["message_refused"]
    assert any(line.startswith("'word' is required by") and "as a piece under 'given'" in line for line in refused)
    # "needs", which the folder's ACCEPTS does not name, is taken: only what it requires and is not given is refused.
    assert not any(line.startswith("'needs'") for line in refused)


def test_a_folder_that_takes_the_message_and_whose_trial_report_a_run_takes_passes_found_or_not_settled():
    found = _check(SHARE)
    assert found["passed"], found["reason"]
    assert {"share", "counted"} <= set(found["seen"]["found"]) and found["seen"]["not_settled"] == {}
    # With no made-up commands nothing was counted, and the report truthfully says so of each need: that passes too.
    unsettled = _check(SHARE, ran=[])
    assert unsettled["passed"], unsettled["reason"]
    assert set(unsettled["seen"]["not_settled"]) == {"share", "counted"} and "no command has counted" in unsettled["reason"]


def _summaries():
    sheet = {"test": "count_out_of", "value": 0.5}
    base = {"from_parent": {}, "word": "needle", "measure": "share_held", "share": None, "counted": None, "lines_per_file": None}
    counted = {**base, "counted": "1 of the 2 files hold the word"}
    shown = {"command": "python3 count.py", "line": ["files holding the word: 1 of 2", "share: 0.5"]}
    both = {**counted, "share": {"sheet": sheet, "value": 0.5, "go": 1, "shown_by": shown}}
    return base, counted, both


def test_credit_rises_with_one_more_need_filled_and_a_pair_that_differs_otherwise_is_not_tried(tmp_path):
    base, counted, both = _summaries()
    found = asyncio.run(credit_rises_with_needs(SHARE, NEEDS, [[base, counted], [counted, both], [base, both]]))
    assert found["passed"], found["reason"]
    assert [each.get("one_more") for each in found["seen"]["pairs"]] == ["counted", "share", None]
    # A credit that pays nothing for the line of words does not rise when that need is filled.
    flat = tmp_path / "flat"
    shutil.copytree(SHARE, flat, ignore=shutil.ignore_patterns("__pycache__"))
    (flat / "credit.py").write_text(
        'MEANING = "1 once the share is counted; zero means nothing."\n\n\ndef credit(summary):\n    return 1.0 if summary["share"] else 0.0\n',
        encoding="utf-8",
    )
    assert not asyncio.run(credit_rises_with_needs(flat, NEEDS, [[base, counted]]))["passed"]
