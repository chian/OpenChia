"""Behaviour of the stand-in judge (``function_library.judging.judging``, the library's copy) on its own, with a scripted ask.

The contracts: what the judge would check is written by the stand-in judge's own ask, once, as versions of yes-or-no
questions, and versions handed in are never asked for again; a version's score is its share of yes, the value is the
mean of the versions' scores and its certainty falls as they differ; a file that answers more of a version's questions
scores higher; a version over the cap is asked its first questions and the sheet says so; the questions answered no
are listed those most versions ask first; an ask that cannot be used leaves the judging unmade with why, the versions
made before it kept, and raises nothing.
"""

from __future__ import annotations

import asyncio
import re
import statistics

import pytest

from function_library.judging import judging
from function_library.model_asking.model_asking import Rejection, RequestRefused

JUDGE = {"who": "someone who knows the record", "file": "birds.json", "said": "inferred", "quoted_from_task": "the species"}
STATEMENT = "Give the species seen at each pond in birds.json."


def _q(species: str, pond: str) -> str:
    return f"Does it give {species} for {pond} pond?"


VERSIONS = [
    [_q("heron", "Mill"), _q("coot", "Reed"), _q("swan", "Long")],
    [_q("heron", "Mill"), _q("grebe", "Reed"), _q("swan", "Long")],
    [_q("heron", "Mill"), _q("coot", "Reed"), _q("swan", "Long"), _q("wren", "Ash")],
]


def _ask(versions=VERSIONS, fails=()):
    """An ask that writes ``versions`` when asked what the judge would check, and answers a question yes when the
    species it names stands in the file's content; it refuses with what cannot be used for a role in ``fails``, and
    keeps the roles asked and the texts shown."""

    asked, shown = [], []

    async def ask(role, instructions, text, admit, form):
        asked.append(role)
        shown.append(text)
        if role in fails:
            raise Rejection("unusable_answer", "answer", "it gave nothing to use")
        if role == judging.QUESTIONS_ROLE:
            return admit({"versions": [{"questions": list(questions)} for questions in versions]})
        content, listed = text.split("\n\nTHE QUESTIONS\n\n", 1)
        numbered = re.findall(r"^(\d+)\. Does it give (\w+) for", listed, re.MULTILINE)
        return admit({"answers": [{"question": int(number), "answer": "yes" if species in content else "no"} for number, species in numbered]})

    ask.asked, ask.shown = asked, shown
    return ask


def _judge(content, ask, versions=None):
    return asyncio.run(judging.judge_file(STATEMENT, JUDGE, content, versions, {}, ask))


def test_what_the_judge_would_check_is_written_by_its_own_ask_once_and_versions_handed_in_are_not_asked_again():
    ask = _ask()
    first = _judge('{"Mill": "heron"}', ask)

    assert [version["questions"] for version in first["versions"]] == VERSIONS
    # Shown only the statement and the judge.
    assert ask.asked.count(judging.QUESTIONS_ROLE) == 1 and STATEMENT in ask.shown[0] and JUDGE["who"] in ask.shown[0]
    # The answers ask is shown the file and the questions, and nothing of the statement.
    assert all(STATEMENT not in text for role, text in zip(ask.asked, ask.shown) if role == judging.ANSWERS_ROLE)

    again = _ask()
    later = _judge('{"Mill": "heron", "Reed": "coot"}', again, first["versions"])
    assert judging.QUESTIONS_ROLE not in again.asked and "versions" not in later and "sheet" in later


def test_the_value_is_the_mean_of_the_versions_shares_and_its_certainty_falls_as_they_differ():
    sheet = _judge('{"Mill": "heron", "Reed": "coot"}', _ask())["sheet"]
    shares = [2 / 3, 1 / 3, 2 / 4]

    assert [version["share"] for version in sheet["measured"]["versions"]] == pytest.approx(shares)
    assert sheet["value"] == pytest.approx(statistics.fmean(shares))
    assert sheet["lower"] < sheet["value"] < sheet["upper"]

    # The same mean from versions that agree is more certain than from versions that differ.
    agreeing = [[_q("heron", "Mill"), _q("swan", "Long")]] * 3
    differing = [[_q("heron", "Mill")], [_q("swan", "Long")], [_q("heron", "Mill"), _q("swan", "Long")]]
    near = _judge('{"Mill": "heron"}', _ask(agreeing))["sheet"]
    far = _judge('{"Mill": "heron"}', _ask(differing))["sheet"]
    assert near["value"] == pytest.approx(far["value"])
    assert judging.certainty_of_judging(near, 1.0)["certainty"] > judging.certainty_of_judging(far, 1.0)["certainty"]


def test_a_file_that_answers_more_of_the_questions_scores_higher_and_one_that_answers_fewer_lower():
    versions = _judge('{"Mill": "heron"}', _ask())["versions"]
    first, better, worse = (
        _judge(content, _ask(), versions)["sheet"]["value"]
        for content in ('{"Mill": "heron", "Reed": "coot"}', '{"Mill": "heron", "Reed": "coot", "Long": "swan"}', '{"Mill": "duck"}')
    )

    assert worse < first < better


def test_every_question_a_version_gives_is_asked_however_many_it_gives():
    many = [[_q(f"bird{n}", "Mill") for n in range(70)], [_q("heron", "Mill")], [_q("swan", "Long")]]
    made = _judge('{"Mill": "heron"}', _ask(many))

    assert [version["questions"] for version in made["versions"]] == many
    assert [version["questions"] for version in made["sheet"]["measured"]["versions"]] == [70, 1, 1]
    assert [len(answered) for answered in made["sheet"]["answered"]] == [70, 1, 1]


def test_every_version_the_stand_in_gives_is_kept_however_many_and_a_reply_with_none_is_refused():
    one = [[_q("heron", "Mill")]]
    five = [[_q("heron", "Mill")], [_q("swan", "Long")], [_q("coot", "Reed")], [_q("grebe", "Reed")], [_q("wren", "Ash")]]

    assert [version["questions"] for version in _judge('{"Mill": "heron"}', _ask(one))["versions"]] == one
    assert [version["questions"] for version in _judge('{"Mill": "heron"}', _ask(five))["versions"]] == five
    assert "maxItems" not in judging.QUESTIONS_FORM["properties"]["versions"]
    with pytest.raises(Rejection):
        judging.admit_versions({"versions": []})


def test_an_answering_ask_that_cannot_take_its_window_is_made_again_over_halves_and_every_question_is_answered():
    many = [[_q(f"bird{n}", "Mill") for n in range(20)], [_q("heron", "Mill")]]
    plain = _ask(many)

    async def takes_at_most_six(role, instructions, text, admit, form):
        if role == judging.ANSWERS_ROLE and len(re.findall(r"^\d+\. ", text.split("\n\nTHE QUESTIONS\n\n", 1)[1], re.MULTILINE)) > 6:
            raise Rejection("unusable_answer", "answers", "too many questions for one reply")
        return await plain(role, instructions, text, admit, form)

    made = _judge('{"Mill": "heron"}', takes_at_most_six)

    assert [len(answered) for answered in made["sheet"]["answered"]] == [20, 1]
    assert made["sheet"]["measured"]["answer_asks"] > 1
    assert made["sheet"]["measured"]["versions"][1]["yes"] == 1


ROWS = "".join(f"row {number}: {'pond' if number % 7 else 'Mill'} {'x' * 30}\n" for number in range(60))


def test_a_window_ends_at_a_natural_boundary_and_the_unit_before_the_seam_is_in_both_windows_marked_as_read():
    first, second = judging._split(judging._Window(ROWS, 0))
    rows = ROWS.splitlines(keepends=True)

    assert first.text.endswith("\n") and ROWS.startswith(first.text)
    # The second window begins with the last row of the first, given again and marked as read already.
    assert second.text[: second.repeated] == first.text.splitlines(keepends=True)[-1]
    assert first.text + second.text[second.repeated :] == ROWS
    # Every row stands whole in one window: no seam cuts one.
    assert all(row in first.text or row in second.text for row in rows)


def _window_reader(limit, claims=()):
    """An answering ask that refuses a file part longer than ``limit`` characters and reads a part as a careful reader
    would: a species named in the part settles yes, quoted; one not named is "so far no". ``claims`` names species it
    wrongly says are settled yes, with words the part does not hold. It keeps what each window's ask was shown."""

    shown = []

    async def ask(role, instructions, text, admit, form):
        part, listed = text.split("\n\nTHE QUESTIONS\n\n", 1)
        if len(part) > limit:
            raise RequestRefused("the request is longer than the model reads")
        shown.append(text)
        answers = []
        for number, species, pond in re.findall(r"^(\d+)\. Does it give (\w+) for (\w+)", listed, re.MULTILINE):
            if species in claims:
                answers.append({"question": int(number), "answer": judging.SETTLED_YES, "note": "seen", "quote": f"{species} at {pond}"})
            elif species in part:
                answers.append({"question": int(number), "answer": judging.SETTLED_YES, "note": "seen", "quote": species})
            else:
                answers.append({"question": int(number), "answer": judging.SO_FAR_NO, "note": "not seen yet"})
        return admit({"answers": answers})

    ask.shown = shown
    return ask


def test_a_file_too_long_for_one_ask_is_read_in_windows_and_a_question_settled_early_is_not_asked_again():
    content = "heron at Mill\n" + ROWS + "swan at Long\n"
    versions = [{"questions": [_q("heron", "Mill"), _q("swan", "Long"), _q("grebe", "Reed")]}]
    ask = _window_reader(limit=900)

    answers, reading = asyncio.run(judging.answers_to(content, versions, ask))

    assert answers == [[True, True, False]]
    assert reading["file_windows"] > 1
    how = {entry["question"]: entry for entry in reading["how"]}
    assert how[_q("heron", "Mill")]["settled_in_window"] == 1 and how[_q("heron", "Mill")]["quote"] == "heron"
    assert how[_q("swan", "Long")]["settled_in_window"] == reading["file_windows"]
    assert how[_q("grebe", "Reed")]["so_far_to_window"] == reading["file_windows"]
    # Once settled, the heron is not asked of a later window.
    assert not any("Does it give heron" in text for text in ask.shown[1:])
    # A later window shows the part repeated from the one before apart, as read already.
    assert any(text.startswith("REPEATED FROM THE END OF THE PART BEFORE") for text in ask.shown[1:])


def test_an_answer_called_settled_on_words_the_window_does_not_hold_is_taken_only_as_so_far():
    content = "heron at Mill\n" + ROWS
    versions = [{"questions": [_q("grebe", "Reed")]}]

    answers, reading = asyncio.run(judging.answers_to(content, versions, _window_reader(limit=900, claims=("grebe",))))

    assert reading["file_windows"] > 1
    assert "settled_in_window" not in reading["how"][0]
    assert reading["how"][0]["quote_not_found"] == judging.SETTLED_YES


def test_the_questions_answered_no_are_listed_once_those_most_versions_ask_first():
    sheet = _judge('{"Mill": "heron", "Reed": "coot"}', _ask())["sheet"]
    listed = sheet["answered_no"]

    # The swan is asked by every version, in the same words, and answered no: it stands first, once.
    assert listed[0] == {"question": _q("swan", "Long"), "versions": 3}
    assert {entry["question"] for entry in listed} == {_q("swan", "Long"), _q("grebe", "Reed"), _q("wren", "Ash")}
    # A question answered yes is not among them.
    assert _q("heron", "Mill") not in {entry["question"] for entry in listed}


def test_an_ask_that_cannot_be_used_leaves_the_judging_unmade_and_keeps_the_versions_made():
    made = _judge('{"Mill": "heron"}', _ask(fails={judging.ANSWERS_ROLE}))
    assert "sheet" not in made and "could not be used" in made["failed"] and len(made["versions"]) == 3

    unmade = _judge('{"Mill": "heron"}', _ask(fails={judging.QUESTIONS_ROLE}))
    assert "versions" not in unmade and "sheet" not in unmade and "could not be used" in unmade["failed"]
