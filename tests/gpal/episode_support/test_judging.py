"""Behaviour of the stand-in judge (``episode_support.judging``) on its own, with a scripted ask.

The contracts: a yes counts as backed only where its quoted words stand in the passage it names and in no text the
run typed; a passage that stands whole in a content the file has had is the file read back and is never shown as
evidence; the low end is the share backed, the high end the share backed or said blind, and the certainty is read
from the range between them by the rule the statistical tests read a range by, so evidence that closes the range
raises it; more pieces than the cap are judged on the first of them, and the sheet says so; an ask that cannot be
used leaves the judging unmade with why, the blind answers made before it kept, and raises nothing.
"""

from __future__ import annotations

import asyncio
import re

import pytest

from gpal.episodic_workflow.episode_support import judging
from gpal.episodic_workflow.episode_support.model_asking import Rejection
from gpal.episodic_workflow.episode_support.statistical_tests import SETTINGS as TEST_SETTINGS

JUDGE = {"who": "someone who knows the record", "file": "birds.json", "said": "inferred", "quoted_from_task": "the species"}
STATEMENT = "Give the species seen at each pond in birds.json."
CONTENT = '{"Mill": "heron", "Reed": "coot"}'


def _ask(pieces, said=(), backs=None, fails=()):
    """An ask that answers each role as the arguments say, and refuses with what cannot be used for a role in
    ``fails``; it keeps the roles asked."""

    backs = backs or {}
    asked = []

    async def ask(role, instructions, text, admit, form):
        asked.append(role)
        if role in fails:
            raise Rejection("unusable_answer", "answer", "it gave nothing to use")
        if role == judging.BLIND_ROLE:
            return admit({"answers": ["one", "two", "three"]})
        if role == judging.PIECES_ROLE:
            return admit({"pieces": list(pieces)})
        numbered = {int(number): piece for number, piece in re.findall(r"^(\d+)\. (.+)$", text, re.MULTILINE)}
        if role == judging.SAID_ROLE:
            return admit({"answers": [{"piece": number, "answer": "yes" if piece in said else "no"} for number, piece in numbered.items()]})
        return admit(
            {
                "answers": [
                    {"piece": number, "answer": "yes", "passage": 1, "words": backs[piece]} if piece in backs else {"piece": number, "answer": "no"}
                    for number, piece in numbered.items()
                ]
            }
        )

    ask.asked = asked
    return ask


def _judge(ask, printed, typed=(), drafts=(CONTENT,), blind=None):
    return asyncio.run(judging.judge_file(STATEMENT, JUDGE, CONTENT, printed, list(typed), list(drafts), blind, {}, ask))


def test_a_yes_counts_only_for_words_printed_in_its_passage_and_typed_nowhere():
    printed = [{"where": "go 2", "text": "Mill pond: a heron was seen\nReed pond: coot nests by the reeds"}]
    ask = _ask(["Mill: heron", "Reed: coot"], backs={"Mill: heron": "a heron was seen", "Reed: coot": "coot nests"})
    backed = _judge(ask, printed)["sheet"]
    assert backed["measured"]["backed"] == 2

    # The same words typed by the run (a command's own text) back nothing; words not in the passage back nothing.
    typed = _judge(ask, printed, typed=["echo 'coot nests'"])["sheet"]
    assert [piece.get("backed_by") is not None for piece in typed["pieces"]] == [True, False]
    elsewhere = _judge(_ask(["Mill: heron"], backs={"Mill: heron": "a kingfisher"}), printed)["sheet"]
    assert elsewhere["measured"]["backed"] == 0 and "do not stand in that passage" in elsewhere["pieces"][0]["why"]


def test_the_file_read_back_is_no_passage_and_a_piece_with_none_is_not_asked_about():
    ask = _ask(["Mill: heron"], backs={"Mill: heron": "heron"})
    sheet = _judge(ask, [{"where": "go 3", "text": CONTENT}])["sheet"]

    assert sheet["measured"]["backed"] == 0 and "shares a word" in sheet["pieces"][0]["why"]
    assert judging.BACKED_ROLE not in ask.asked


def test_the_ends_and_their_certainty_follow_the_pieces_backed_and_said_blind():
    pieces = ["Mill: heron", "Reed: coot", "Long: swan", "Ash: wren"]
    printed = [{"where": "go 2", "text": "Mill pond: a heron was seen"}]
    loose = _judge(_ask(pieces, said={"Reed: coot", "Long: swan", "Ash: wren"}, backs={"Mill: heron": "a heron was seen"}), printed)["sheet"]
    assert (loose["lower"], loose["upper"], loose["value"]) == (0.25, 1.0, 0.625)
    assert loose["failed"]["neither"] == []

    printed.append({"where": "go 4", "text": "Reed pond: coot nests\nLong pond: a swan pair"})
    backs = {"Mill: heron": "a heron was seen", "Reed: coot": "coot nests", "Long: swan": "a swan pair"}
    close = _judge(_ask(pieces, said={"Ash: wren"}, backs=backs), printed)["sheet"]
    assert close["lower"] == 0.75 and close["upper"] == 1.0
    certainty = [judging.certainty_of_judging(sheet, 1.0)["certainty"] for sheet in (loose, close)]
    # A range of three quarters is below what one measurement states, so it stands at that; a quarter gives 0.75.
    assert certainty == [TEST_SETTINGS["single_measurement_certainty"], pytest.approx(0.75)]


def test_more_pieces_than_the_cap_are_judged_on_the_first_and_the_sheet_says_so(monkeypatch):
    monkeypatch.setitem(judging.SETTINGS, "most_pieces", 2)
    sheet = _judge(_ask(["a: 1", "b: 2", "c: 3"]), [])["sheet"]

    assert sheet["measured"]["pieces"] == 2 and sheet["measured"]["pieces_listed"] == 3
    assert any("only the first 2" in missing for missing in sheet["missing"])


def test_an_ask_that_cannot_be_used_leaves_the_judging_unmade_and_keeps_the_blind_answers():
    made = _judge(_ask(["Mill: heron"], fails={judging.SAID_ROLE}), [])
    assert "sheet" not in made and "could not be used" in made["failed"] and made["blind"] == ["one", "two", "three"]

    blind_failed = _judge(_ask(["Mill: heron"], fails={judging.BLIND_ROLE}), [])
    assert "blind" not in blind_failed and "failed" in blind_failed

    # Blind answers given are not asked for again.
    ask = _ask(["Mill: heron"])
    assert "sheet" in _judge(ask, [], blind=["kept"]) and judging.BLIND_ROLE not in ask.asked
