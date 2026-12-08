"""Behaviour of the root's task credit against the subject and the conditions it named.

A task score the root worked out itself counts by the share of the requirements named (the subject, each
condition) its entry shows met, each by words a command it carried out printed, which code finds in that output;
each requirement not shown counts for the credit's setting "nothing_shown_counts", in its column, in the measure's
knowing and in its "counts", which the yield estimator reads, so an entry is a gain before anything is shown and each
requirement then shown a further one. A line the run found (a file the task provides, read back) shows the subject or
a condition met; words the root typed into any command it carried out, or the task's own words, show nothing, and
the reason given says what would count and the word "nothing_there". A task score the task's truth returned counts
whole, and so does one that holds no reading of requirements (none named, or a built Episode's report). Nothing said
under "meets" refuses an enter: what was said is kept beside what code found. The root is shown, on the measure's
sheet, what shows each requirement met or its word. When the subject or a condition is not shown again, after an
earlier entry of the run gave something for it that was not taken as shown and none since showed it, the reason goes
on with what that trouble might mean, never cut on its way to the root; a thing to hand in gets no such words.
Once in a run the task can be read again, by a reader sent the statement and nothing of the run, for up to three
different readings of its subject and conditions: what the root holds does not change, and the view shows each
reading against what it holds and which readings hold each requirement. Taking a reading, at any later go, makes the
root hold it, applied to what it named at its first go (a requirement whose words the reading's overlap is kept as
named, one it does not hold is left out, one it adds is added), or with 0 what it named; the task scores already
entered, the view and what a built Episode is handed follow what it holds then, and what is handed in never moves. A
refusal from the reading on says that every reading holds the requirement, or which readings do not.

The first cases run the real root through the real runner and real commands, as in test_root_planner.py.
"""

from __future__ import annotations

import json
from types import SimpleNamespace

import pytest

from gpal.episodic_workflow.episode_support.outcome_words import NOTHING_THERE
from gpal.episodic_workflow.root import credit as root_credit
from gpal.episodic_workflow.root import task_admit as root_admit
from gpal.episodic_workflow.root import task_view as root_view
from gpal.episodic_workflow.root import task_words as root_words
from gpal.episodic_workflow.root.messages.internal_summary import internal_summary
from gpal.episodic_workflow.root.messages.msg_to_child import DESIGN_CHILD, msg_to_child
from tests.gpal.test_root_planner import HOURS, JUDGED, MEASURE, TASK, TIME, _carry_out, _enter, _naming, _standing, root  # noqa: F401
from tests.gpal.test_root_view import Children

CONDITION_WORDS = "judged on the error on the held-out files"
NAMED = {
    **_naming(truths=(), limits=(TIME,)),
    "subject": ["the held-out files"],
    "conditions": [{"name": "held_out_only", "quoted_from_task": CONDITION_WORDS}],
}
# A file the task provides: what a command reading it prints, the root never typed.
PROVIDED = "survey.txt", "source: the held-out files\nkept: held-out cases only\nmatching: 6 of 11\n"
READS = "cat survey.txt"
COUNT = {"measure": MEASURE["name"], "test": "count_out_of", "count": 6, "tried": 11}
SUBJECT_SHOWN = {"go": 2, "text": "source: the held-out files"}
CONDITION_SHOWN = {"go": 2, "text": "kept: held-out cases only"}


def _summaries(outcomes):
    return [internal_summary({"task": TASK}, outcomes[:count]) for count in range(1, len(outcomes) + 1)]


def _provide(root, name, text):
    (root.working / name).write_text(text, encoding="utf-8")


def test_a_count_the_root_worked_out_counts_by_the_share_of_the_requirements_it_shows_met(root):
    _provide(root, *PROVIDED)
    model = root.run(
        [
            NAMED,
            _carry_out(READS),
            _enter(2, [COUNT]),
            _enter(2, [{**COUNT, "meets": {"subject": SUBJECT_SHOWN, "held_out_only": "not_looked"}}]),
            _enter(2, [{**COUNT, "meets": {"subject": SUBJECT_SHOWN, "held_out_only": CONDITION_SHOWN}}]),
        ]
    )
    outcomes = root.outcomes()
    summaries = _summaries(outcomes)
    before, nothing, one, both = (summaries[go - 1] for go in (2, 3, 4, 5))
    sheets = [summary["sheets"][MEASURE["name"]] for summary in (nothing, one, both)]

    # Every enter was admitted and made a row; the one that said nothing has each requirement written not_looked.
    rows = [outcomes[go - 1]["rows"][0] for go in (3, 4, 5)]
    assert all(row["meets"].keys() == {"subject", "held_out_only"} for row in rows)
    assert rows[0]["meets"] == {"subject": {"word": "not_looked", "left_out": True}, "held_out_only": {"word": "not_looked", "left_out": True}}
    assert rows[1]["meets"]["subject"]["shown_by"]["command"] == READS and rows[1]["meets"]["held_out_only"] == {"word": "not_looked"}
    assert rows[2]["meets"]["held_out_only"]["shown_by"]["command"] == READS
    assert rows[2]["meets_said"] == {"subject": SUBJECT_SHOWN, "held_out_only": CONDITION_SHOWN}

    # With nothing shown the count counts for the setting's share of its weight; one of two shown for half of it more
    # and both shown whole, as with nothing named. Each is a gain on the one before.
    share = root_credit.SETTINGS["nothing_shown_counts"]
    whole = root_credit.sheets([MEASURE], [{**rows[2], "meets": {}}])[MEASURE["name"]]
    held = [sheet["columns"]["calculated"]["held"] for sheet in sheets]
    whole_held = whole["columns"]["calculated"]["held"]
    assert held[0] == pytest.approx(share * whole_held) and held[1] == pytest.approx((0.5 + 0.5 * share) * whole_held)
    assert sheets[2]["knowing"] == pytest.approx(whole["knowing"]) and sheets[2]["counts"] == pytest.approx(whole["counts"])
    assert 0.0 < sheets[0]["counts"] < sheets[1]["counts"] < sheets[2]["counts"]
    assert before["held"] < nothing["held"] < one["held"] < both["held"]
    established = [sheet["established"]["value"] for sheet in sheets]
    assert 0.0 < established[0] < established[1] < established[2]

    # The sheet the root is shown names what shows each requirement met, or its word.
    shown = [_standing(model.asked[go])["sheets"][MEASURE["name"]]["requirements"] for go in (3, 4, 5)]
    assert shown[0] == {
        "subject": {"word": "not_looked", "rows_showing_it": "0 of 1"},
        "held_out_only": {"word": "not_looked", "rows_showing_it": "0 of 1"},
    }
    assert shown[1]["subject"] == {"shown_by": SUBJECT_SHOWN, "rows_showing_it": "1 of 2"} and shown[1]["held_out_only"]["word"] == "not_looked"
    assert shown[2] == {
        "subject": {"shown_by": SUBJECT_SHOWN, "rows_showing_it": "2 of 3"},
        "held_out_only": {"shown_by": CONDITION_SHOWN, "rows_showing_it": "1 of 3"},
    }


def test_words_the_root_typed_into_any_command_or_the_tasks_own_words_show_no_requirement_and_say_what_would(root):
    """The case of a real run: the root wrote the words a requirement needs into a file, or echoed the task's words,
    and quoted them back."""

    _provide(root, "readme.txt", f"{JUDGED}\n")
    writes = "printf 'source: the held-out files\\nmatching: 6 of 11\\n' > notes.txt"
    root.run(
        [
            NAMED,
            _carry_out(writes),
            _carry_out("cat notes.txt"),
            _carry_out("cat readme.txt"),
            _enter(
                3,
                [{**COUNT, "meets": {"subject": {"go": 3, "text": "source: the held-out files"}, "held_out_only": {"go": 4, "text": CONDITION_WORDS}}}],
            ),
        ]
    )
    outcomes = root.outcomes()
    assert "source: the held-out files" in outcomes[2]["output"] and CONDITION_WORDS in outcomes[3]["output"]
    [row] = outcomes[4]["rows"]
    subject, condition = row["meets"]["subject"], row["meets"]["held_out_only"]
    # Neither is shown; each keeps what was given, with why, and says what would count and the word to give.
    assert "shown_by" not in subject and "shown_by" not in condition
    assert subject["said"] == {"go": 3, "text": "source: the held-out files"} and "typed yourself" in subject["why"] and "go 2" in subject["why"]
    assert "task's own words" in condition["why"]
    for reading, words in ((subject, '"the held-out files"'), (condition, f'"{CONDITION_WORDS}"')):
        assert "a search, a paper or a measurement of the run returned" in reading["why"] and words in reading["why"]
        assert f'"{NOTHING_THERE}"' in reading["why"] and "does not meet what was asked" in reading["why"]
    # The entry is kept and counts as one with nothing shown.
    sheet = internal_summary({"task": TASK}, outcomes)["sheets"][MEASURE["name"]]
    assert sheet["established"]["requirements_shown"] == pytest.approx(root_credit.SETTINGS["nothing_shown_counts"])


def _row(meets, way="calculated", value=0.545):
    row = {"measure": MEASURE["name"], "value": value, "test": "single_measurement", "way": way, "episode": "root", "run": 1, "go": 3}
    return {**row, "meets": meets} if meets is not None else row


NOT_FOUND = {"said": {"go": 3, "text": "words it never printed"}, "why": "the command of go 3 did not print these words"}
SHOWN = {"shown_by": {"go": 3, "text": "source: the held-out files"}}


@pytest.mark.parametrize("reading", [{"word": "nothing_there"}, {"word": "could_not_look"}, NOT_FOUND])
def test_a_requirement_not_shown_met_counts_the_same_however_it_was_said(reading):
    shown_one = root_credit.sheets([MEASURE], [_row({"subject": SHOWN, "held_out_only": reading})])[MEASURE["name"]]
    left_out = root_credit.sheets([MEASURE], [_row({"subject": SHOWN, "held_out_only": {"word": "not_looked"}})])[MEASURE["name"]]
    assert shown_one["knowing"] == pytest.approx(left_out["knowing"]) and shown_one["counts"] == pytest.approx(left_out["counts"])


def test_a_score_the_truth_returned_and_one_holding_no_reading_count_whole():
    nothing_shown = {"subject": {"word": "not_looked"}, "held_out_only": {"word": "not_looked"}}
    truth = {"name": "scorer", "measure": MEASURE["name"], "limit": None}
    observed = root_credit.sheets([MEASURE], [_row(nothing_shown, way="observed")], [truth])[MEASURE["name"]]
    plain = root_credit.sheets([MEASURE], [_row(None, way="observed")], [truth])[MEASURE["name"]]
    assert plain["knowing"] > 0.0 and observed["knowing"] == pytest.approx(plain["knowing"]) and observed["moving"] == plain["moving"]
    # A built Episode's row holds no reading of requirements; one with none named holds an empty one.
    for meets in (None, {}):
        assert root_credit.sheets([MEASURE], [_row(meets)])[MEASURE["name"]]["knowing"] > 0.0


def test_the_share_a_row_with_nothing_shown_counts_for_is_the_credits_setting(monkeypatch):
    nothing_shown = _row({"subject": {"word": "not_looked"}})
    whole = root_credit.sheets([MEASURE], [_row(None)])[MEASURE["name"]]["columns"]["calculated"]["held"]
    for share in (0.0, 0.25):
        monkeypatch.setitem(root_credit.SETTINGS, "nothing_shown_counts", share)
        held = root_credit.sheets([MEASURE], [nothing_shown])[MEASURE["name"]]["columns"]["calculated"]["held"]
        assert held == pytest.approx(share * whole)


# -- what repeated trouble showing a requirement might mean ----------------------------------------------------------

# Words go 2 never printed, as a title of the work the run is part of would be: they can show no requirement.
TITLE = {"go": 2, "text": "The Held-Out Files Challenge 2026"}
OTHER_TITLE = {"go": 2, "text": "Held-Out Files Challenge, citation"}


def _trouble(kind, nth, name):
    """What the refusal of a requirement says of repeated trouble while the task has not been read again."""

    return root_admit.TROUBLE_SAID[kind].format(nth=nth, name=name) + root_admit.NAMED_WRONGLY[kind]


def _reasons(outcomes, name, goes):
    return [outcomes[go - 1]["rows"][0]["meets"][name]["why"] for go in goes]


def test_a_subject_refused_again_and_again_says_what_the_trouble_might_mean_and_counts_as_before(root, tmp_path):
    """The case of a real run: the root named a title as its subject and quoted, entry after entry, words that could
    never show it."""

    _provide(root, *PROVIDED)
    entry = {**COUNT, "meets": {"subject": TITLE, "held_out_only": CONDITION_SHOWN}}
    model = root.run([NAMED, _carry_out(READS), _enter(2, [entry]), _enter(2, [entry]), _enter(2, [entry])])
    outcomes = root.outcomes()
    first, second, third = _reasons(outcomes, "subject", (3, 4, 5))

    # The first refusal says only what it says today; each later one says that, then what the trouble might mean.
    assert "This is the" not in first and "named wrongly" not in first
    assert second.startswith(first) and second.endswith(_trouble(root_admit.SUBJECT, "second", "subject"))
    assert third.startswith(first) and third.endswith(_trouble(root_admit.SUBJECT, "third", "subject"))
    assert 'This is the second time "subject" was not shown.' in second and 'This is the third time "subject"' in third
    # The condition shown each time is never trouble.
    assert all("shown_by" in outcomes[go - 1]["rows"][0]["meets"]["held_out_only"] for go in (3, 4, 5))

    # Each entry is admitted and kept with what was given, and counts as one with the subject not shown.
    rows = [outcomes[go - 1]["rows"][0] for go in (3, 4, 5)]
    assert all(row["meets_said"] == entry["meets"] and row["meets"]["subject"]["said"] == TITLE for row in rows)
    plain = [{**row, "meets": {**row["meets"], "subject": rows[0]["meets"]["subject"]}} for row in rows]
    sheet = internal_summary({"task": TASK}, outcomes)["sheets"][MEASURE["name"]]
    as_before = root_credit.sheets([MEASURE], plain)[MEASURE["name"]]
    assert sheet["knowing"] == pytest.approx(as_before["knowing"]) and sheet["counts"] == pytest.approx(as_before["counts"])
    assert sheet["established"]["requirements_shown"] == pytest.approx((1 + root_credit.SETTINGS["nothing_shown_counts"]) / 2)

    # The sheet the root is shown gives the latest reason whole, even where every long text is cut to a short length.
    assert _standing(model.asked[5])["sheets"][MEASURE["name"]]["requirements"]["subject"]["not_shown"] == third
    summary = internal_summary({"task": TASK}, outcomes)
    shown = _standing(SimpleNamespace(messages=[{"content": root_view.view(summary, Children(tmp_path), 50.0, 200, tmp_path / "saved").under(None)}]))
    assert shown["sheets"][MEASURE["name"]]["requirements"]["subject"]["not_shown"] == third


def test_a_condition_refused_again_says_what_the_trouble_might_mean_in_the_words_for_a_condition(root):
    _provide(root, *PROVIDED)
    entry = {**COUNT, "meets": {"subject": SUBJECT_SHOWN, "held_out_only": TITLE}}
    root.run([NAMED, _carry_out(READS), _enter(2, [entry]), _enter(2, [entry])])
    first, second = _reasons(root.outcomes(), "held_out_only", (3, 4))
    assert "named wrongly" not in first
    assert second.startswith(first) and second.endswith(_trouble(root_admit.CONDITIONS, "second", "held_out_only"))
    assert _trouble(root_admit.SUBJECT, "second", "held_out_only") not in second


def test_trouble_counts_the_refusals_since_the_requirement_was_last_shown_and_entries_of_one_enter_in_order(root):
    _provide(root, *PROVIDED)
    refused = {**COUNT, "meets": {"subject": TITLE, "held_out_only": CONDITION_SHOWN}}
    shown = {**COUNT, "meets": {"subject": SUBJECT_SHOWN, "held_out_only": CONDITION_SHOWN}}
    refused_again = {**COUNT, "meets": {"subject": OTHER_TITLE, "held_out_only": CONDITION_SHOWN}}
    root.run([NAMED, _carry_out(READS), _enter(2, [refused]), _enter(2, [shown]), _enter(2, [refused]), _enter(2, [refused, refused_again])])
    outcomes = root.outcomes()
    # Refused once, then shown by a later entry: the next refusal is told as a first one.
    assert "shown_by" in outcomes[3]["rows"][0]["meets"]["subject"]
    [after_shown] = _reasons(outcomes, "subject", (5,))
    assert "named wrongly" not in after_shown
    # Two entries of one enter, both refused: the later of them counts the earlier.
    first, later = (row["meets"]["subject"]["why"] for row in outcomes[5]["rows"])
    assert first.endswith(_trouble(root_admit.SUBJECT, "second", "subject")) and later.endswith(_trouble(root_admit.SUBJECT, "third", "subject"))


def test_a_thing_to_hand_in_refused_again_and_again_gets_no_such_words(root):
    handed = {"name": "tokenizer_file", "quoted_from_task": "Build a tokenizer for the files in data/."}
    _provide(root, *PROVIDED)
    entry = {**COUNT, "meets": {"subject": SUBJECT_SHOWN, "held_out_only": CONDITION_SHOWN, "tokenizer_file": TITLE}}
    root.run([{**NAMED, "handed_in": [handed]}, _carry_out(READS), _enter(2, [entry]), _enter(2, [entry]), _enter(2, [entry])])
    reasons = _reasons(root.outcomes(), "tokenizer_file", (3, 4, 5))
    assert reasons[0] == reasons[1] == reasons[2] and "named wrongly" not in reasons[2] and "This is the" not in reasons[2]


@pytest.mark.parametrize("count, said", [(1, "first"), (10, "tenth"), (11, "11th"), (21, "21st"), (22, "22nd"), (23, "23rd"), (112, "112th")])
def test_the_count_is_said_in_words_up_to_tenth_then_as_a_number(count, said):
    assert root_admit._ordinal(count) == said


# -- the task read again for the ways it can be read ----------------------------------------------------------------

READ_AGAIN = {"choice": "read_requirements"}
# The words of the statement a title of the work would be: they name no particular thing the result is drawn from.
TITLE_WORDS = "Build a tokenizer"
# A restriction the root never named, in words of the statement that overlap neither its subject nor its condition.
SCORED_WORDS = "Each submission is scored on the held-out files"
HELD_OUT = {"name": "held_out", "quoted_from_task": "the error on the held-out files"}


def _take(number):
    return {"choice": "take_reading", "reading": number}


def _reading(subject=(), conditions=()):
    return {"subject": list(subject), "conditions": list(conditions)}


def _readings(*readings):
    return {"readings": list(readings)}


def _sheet(outcomes):
    return internal_summary({"task": TASK}, outcomes)["sheets"][MEASURE["name"]]


def _held(summary):
    return {part: summary[part] for part in ("subject", "conditions", "handed_in", "parts_found")}


THREE = _readings(
    # The same as the root holds, the condition in other words that overlap the root's.
    _reading(["the held-out files"], [HELD_OUT]),
    # The title as the subject, and no condition.
    _reading([TITLE_WORDS]),
    # No subject; the root's condition, and one it never named.
    _reading([], [HELD_OUT, {"name": "scored", "quoted_from_task": SCORED_WORDS}]),
)


def test_the_reading_changes_nothing_the_root_holds_and_shows_each_reading_against_it_and_which_hold_each_requirement(root):
    model = root.run([NAMED, READ_AGAIN, THREE, _carry_out("true")])
    outcomes = root.outcomes()
    before, after = (internal_summary({"task": TASK}, outcomes[:count]) for count in (1, 2))

    assert _held(after) == _held(before) and after["reading_taken"] is None
    assert "requirements_held" not in outcomes[1] and outcomes[1]["said"] == root_admit.READ_SAID
    # The next go's view shows the three readings beside what the root holds, each against it, worked out by code.
    # Asked: go 1, go 2, the reader at go 2, go 3.
    shown = _standing(model.asked[3])[root_view.READ_AGAIN_SHOWN]
    same, title, added = shown["readings"]
    assert shown["read_at_go"] == 2 and shown["holding"] == root_admit.NAMED_HELD
    assert same.startswith("1: ") and same.endswith("This is what you hold.")
    assert title.startswith(f'2: subject "{TITLE_WORDS}"; no conditions.') and "keeps" not in title
    assert 'leaves out the subject "the held-out files" and held_out_only' in title and f'adds the subject "{TITLE_WORDS}"' in title
    assert "keeps held_out_only" in added and 'leaves out the subject "the held-out files"' in added and "adds scored" in added
    assert shown["held_by"] == {'the subject "the held-out files"': "reading 1", "held_out_only": "readings 1 and 3"}
    # The reading go's own outcome is shown under "last" without the readings, which stand beside the requirements.
    last = _standing(model.asked[3])["last"]
    assert last["choice"] == "read_requirements" and "readings_shown" not in last and "task_readings" not in last


def test_taking_a_reading_that_leaves_out_a_title_lets_a_score_held_down_by_it_count_for_more_without_being_entered_again(root):
    _provide(root, *PROVIDED)
    named = {**NAMED, "subject": [TITLE_WORDS]}
    entry = {**COUNT, "meets": {"subject": TITLE, "held_out_only": CONDITION_SHOWN}}
    root.run([named, _carry_out(READS), _enter(2, [entry]), READ_AGAIN, THREE, _take(3)])
    outcomes = root.outcomes()

    taken = outcomes[4]
    assert taken["left_out"] == [f'the subject, quoted "{TITLE_WORDS}"'] and taken["entries"] == root_admit.ENTRIES_NOW_WEIGHED
    assert taken["added"] == [f'the condition "scored", quoted "{SCORED_WORDS}"']
    summary = internal_summary({"task": TASK}, outcomes)
    assert summary["subject"] == [] and summary["conditions"][0] == NAMED["conditions"][0]

    # The score entered before is weighed against what is held now: the title no longer holds it down.
    before, read, after = _sheet(outcomes[:3]), _sheet(outcomes[:4]), _sheet(outcomes)
    assert read == before
    assert "subject" not in summary["rows"][0]["meets"]
    assert after["established"]["not_shown"] == ["scored"] and "subject" in before["established"]["not_shown"]
    # What the model gave is kept in the record as it was.
    assert outcomes[2]["rows"][0]["meets"]["subject"]["said"] == entry["meets"]["subject"]


def test_taking_a_reading_that_leaves_out_a_title_raises_a_score_that_showed_everything_else(root):
    _provide(root, *PROVIDED)
    named = {**NAMED, "subject": [TITLE_WORDS]}
    entry = {**COUNT, "meets": {"subject": TITLE, "held_out_only": CONDITION_SHOWN}}
    # The reading holds the root's condition and nothing else: with the title left out the score shows all it is asked.
    root.run([named, _carry_out(READS), _enter(2, [entry]), READ_AGAIN, _readings(_reading([], [HELD_OUT])), _take(1)])
    outcomes = root.outcomes()
    before, after = _sheet(outcomes[:4]), _sheet(outcomes)
    assert before["established"]["requirements_shown"] < 1.0 == after["established"]["requirements_shown"]
    assert after["established"]["value"] > before["established"]["value"] and after["counts"] > before["counts"]


def test_a_condition_every_reading_holds_in_other_words_is_kept_by_each_taking_and_its_next_refusal_says_every_reading_holds_it(root):
    _provide(root, *PROVIDED)
    refused = {**COUNT, "meets": {"subject": SUBJECT_SHOWN, "held_out_only": TITLE}}
    # Three readings that differ in what else they restrict, each holding the root's condition in other words.
    every = _readings(
        _reading(["held-out files"], [{"name": "heldout_error", "quoted_from_task": "the error on the held-out files."}]),
        _reading(["on the held-out files"], [{"name": "judged", "quoted_from_task": "judged on the error"}, {"name": "scored", "quoted_from_task": SCORED_WORDS}]),
        _reading(["the held-out files"], [{"name": "error", "quoted_from_task": "error on the held-out files"}, {"name": "in_data", "quoted_from_task": "the files in data/"}]),
    )
    root.run([NAMED, _carry_out(READS), _enter(2, [refused]), _enter(2, [refused]), READ_AGAIN, every, _take(1), _take(2), _take(3), _enter(2, [refused])])
    outcomes = root.outcomes()

    # Each taking keeps both under the root's own names and words, and nothing an entry showed is lost.
    for go in (6, 7, 8):
        summary = internal_summary({"task": TASK}, outcomes[:go])
        assert summary["subject"] == NAMED["subject"] and summary["conditions"][0] == NAMED["conditions"][0]
        assert outcomes[go - 1]["left_out"] == [] and all("held_out_only" not in said for said in outcomes[go - 1]["added"])
        assert all("shown_by" in row["meets"]["subject"] and row["meets"]["held_out_only"]["said"] == TITLE for row in summary["rows"])
    # Before the reading the refusal points to it; after, it says every reading holds the requirement.
    [before] = _reasons(outcomes, "held_out_only", (4,))
    [after] = _reasons(outcomes, "held_out_only", (9,))
    assert before.endswith(root_admit.READ_AGAIN_SAID) and "read_requirements" in root_admit.READ_AGAIN_SAID
    assert after.endswith(root_admit.EVERY_READING_SAID.format(nth="third", name="held_out_only", go=5))
    assert "one of two things" not in after and "take_reading" not in after


def test_a_refusal_after_the_reading_says_which_readings_do_not_hold_the_requirement(root):
    _provide(root, *PROVIDED)
    refused = {**COUNT, "meets": {"subject": TITLE, "held_out_only": CONDITION_SHOWN}}
    root.run([NAMED, _carry_out(READS), _enter(2, [refused]), READ_AGAIN, THREE, _enter(2, [refused])])
    [after] = _reasons(root.outcomes(), "subject", (5,))
    ending = root_admit.READ_WRONGLY.format(go=4, which="readings 2 and 3 do not hold this requirement while reading 1 does")
    assert after.endswith(root_admit.TROUBLE_SAID[root_admit.SUBJECT].format(nth="second", name="subject") + ending)
    assert root_admit.READ_AGAIN_SAID not in after


def test_a_reading_that_adds_a_restriction_makes_entries_already_made_count_for_less_until_it_is_shown(root):
    _provide(root, *PROVIDED)
    # The thing to hand in holds the name the reading gives its condition, so the condition is added under another.
    handed = {"name": "held_out", "quoted_from_task": "Build a tokenizer for the files in data/."}
    named = {**NAMED, "conditions": [], "handed_in": [handed]}
    entry = {**COUNT, "meets": {"subject": SUBJECT_SHOWN, "held_out": "not_looked"}}
    reading = _readings(_reading(["the held-out files"], [{"name": "held_out", "quoted_from_task": CONDITION_WORDS}]))
    root.run([named, _carry_out(READS), _enter(2, [entry]), READ_AGAIN, reading, _take(1), _enter(2, [{**entry, "meets": {**entry["meets"], "held_out_2": CONDITION_SHOWN}}])])
    outcomes = root.outcomes()

    summary = internal_summary({"task": TASK}, outcomes[:5])
    assert summary["conditions"] == [{"name": "held_out_2", "quoted_from_task": CONDITION_WORDS}] and summary["handed_in"] == [handed]
    assert outcomes[4]["added"] == [f'the condition "held_out_2", quoted "{CONDITION_WORDS}"']
    # The entry made before stands with the one added as not_looked, and counts for less.
    [row] = summary["rows"]
    assert row["meets"]["held_out_2"] == {"word": "not_looked", "left_out": True}
    before, after = _sheet(outcomes[:4]), _sheet(outcomes[:5])
    assert after["established"]["requirements_shown"] < before["established"]["requirements_shown"]
    assert after["counts"] < before["counts"]
    # An entry that then shows it counts for more again.
    assert _sheet(outcomes)["established"]["requirements_shown"] > after["established"]["requirements_shown"]


def test_moving_among_the_readings_and_back_to_0_holds_each_time_what_taking_that_one_first_would(root):
    _provide(root, *PROVIDED)
    entry = {**COUNT, "meets": {"subject": SUBJECT_SHOWN, "held_out_only": CONDITION_SHOWN}}
    root.run([NAMED, _carry_out(READS), _enter(2, [entry]), READ_AGAIN, THREE, _take(2), _take(3), _take(0), _take(1)])
    outcomes = root.outcomes()
    read = internal_summary({"task": TASK}, outcomes[:4])

    for go, number in ((5, 2), (6, 3), (7, 0), (8, 1)):
        moved = internal_summary({"task": TASK}, outcomes[:go])
        first = internal_summary({"task": TASK}, [*outcomes[:4], {"choice": "take_reading", "reading": number, **root_admit.take_reading(read, number)}])
        assert moved["reading_taken"] == first["reading_taken"] == number
        for part in ("subject", "conditions", "handed_in", "parts_found", "rows", "held", "sheets"):
            assert moved[part] == first[part], (number, part)
    # Back to 0, the root holds what it named, and its score counts as it did before the task was read again.
    back = internal_summary({"task": TASK}, outcomes[:7])
    assert back["subject"] == NAMED["subject"] and back["conditions"] == NAMED["conditions"] and back["held"] == read["held"]


def test_taking_a_reading_before_any_is_made_or_by_a_number_that_names_none_does_nothing_and_says_why(root):
    root.run([NAMED, _take(1), READ_AGAIN, _readings(_reading(["the held-out files"]), _reading([TITLE_WORDS])), _take(3), _take(-1)])
    outcomes = root.outcomes()
    for go in (2, 4, 5):
        assert outcomes[go - 1]["nothing_done"] and "choice" not in outcomes[go - 1]
    assert "has not been read again" in outcomes[1]["rejected"]["why"] and "read_requirements" in outcomes[1]["rejected"]["why"]
    assert all("1 to 2, or 0" in outcomes[go - 1]["rejected"]["why"] for go in (4, 5))
    assert internal_summary({"task": TASK}, outcomes)["reading_taken"] is None


def test_a_second_read_requirements_does_nothing_and_says_the_readings_stand_and_the_reader_is_asked_once(root):
    model = root.run([NAMED, READ_AGAIN, THREE, READ_AGAIN])
    outcomes = root.outcomes()
    assert "task_readings" in outcomes[1]
    assert outcomes[2]["nothing_done"] and "choice" not in outcomes[2]
    why = outcomes[2]["rejected"]["why"]
    assert "read again at go 2" in why and "readings stand" in why and "take_reading" in why
    assert sum(1 for request in model.asked if request.call_role == root_words.READ_REQUIREMENTS_ROLE) == 1


def test_a_reply_that_holds_no_reading_is_refused_for_its_shape_and_does_not_use_up_the_reading(root):
    root.run([NAMED, READ_AGAIN, {"readings": []}, READ_AGAIN, _readings(_reading(["the held-out files"]))])
    outcomes = root.outcomes()
    assert outcomes[1]["nothing_done"] and "readings" in outcomes[1]["rejected"]["why"]
    assert internal_summary({"task": TASK}, outcomes)["requirements_read_at"] == 3


def test_a_reading_that_quotes_words_not_in_the_statement_is_not_offered_and_what_it_quoted_is_kept_with_why(root):
    # With its unfound entry dropped the reading would restrict less than the reader said, so it is left out whole.
    made_up = {"name": "adults_only", "quoted_from_task": "counting only adults"}
    root.run([NAMED, READ_AGAIN, _readings(_reading(["the held-out files"], [made_up, HELD_OUT]), _reading([], [HELD_OUT]))])
    read = root.outcomes()[1]
    [not_taken] = read["not_taken"]
    assert not_taken["part"] == "reading 1 as given, conditions[0]" and not_taken["gave"] == made_up and "did not find them" in not_taken["why"]
    assert read["task_readings"] == [_reading([], [HELD_OUT])] and "1 of the readings" in read["left_out"]
    assert all("adults_only" not in line for line in read["readings_shown"]["readings"])


def test_a_reply_none_of_whose_readings_is_offered_did_nothing_and_leaves_the_reading_to_be_made(root):
    made_up = {"name": "adults_only", "quoted_from_task": "counting only adults"}
    root.run([NAMED, READ_AGAIN, _readings(_reading([], [made_up]), _reading(["the survey of the brook"])), READ_AGAIN, _readings(_reading(["the held-out files"]))])
    outcomes = root.outcomes()
    assert outcomes[1]["nothing_done"] and "none is offered" in outcomes[1]["rejected"]["why"] and len(outcomes[1]["not_taken"]) == 2
    assert internal_summary({"task": TASK}, outcomes[:2])["requirements_read_at"] is None
    assert internal_summary({"task": TASK}, outcomes)["requirements_read_at"] == 3


def test_two_readings_that_restrict_the_same_are_shown_once(root):
    # The second restricts the same stretches of the statement as the first, in other words that overlap them.
    root.run([NAMED, READ_AGAIN, _readings(_reading(["the held-out files"], [HELD_OUT]), _reading(["held-out files"], [{"name": "error", "quoted_from_task": CONDITION_WORDS}]), _reading([TITLE_WORDS]))])
    read = root.outcomes()[1]
    assert read["task_readings"] == [_reading(["the held-out files"], [HELD_OUT]), _reading([TITLE_WORDS])]
    assert [line[:2] for line in read["readings_shown"]["readings"]] == ["1:", "2:"] and "1 of the readings" in read["shown_once"]


def test_the_reader_is_sent_the_statement_and_its_fixed_question_and_nothing_of_the_run(root):
    _provide(root, *PROVIDED)
    entry = {**COUNT, "meets": {"subject": TITLE, "held_out_only": CONDITION_SHOWN}}
    model = root.run([NAMED, _carry_out(READS), _enter(2, [entry]), READ_AGAIN, THREE])
    [request] = [request for request in model.asked if request.call_role == root_words.READ_REQUIREMENTS_ROLE]
    sent = json.dumps([dict(message) for message in request.messages])
    assert request.messages[-1]["content"] == f"THE STATEMENT OF THE TASK\n\n{TASK}"
    assert root_words.READ_REQUIREMENTS_INSTRUCTIONS in [message["content"] for message in request.messages]
    for of_the_run in (READS, "matching: 6 of 11", "kept: held-out cases only", TITLE["text"], MEASURE["name"], "held_out_only", "0.545"):
        assert of_the_run not in sent


def test_what_is_handed_in_is_the_same_before_and_after_a_reading_and_a_taking(root):
    handed = {"name": "answer_file", "quoted_from_task": "Build a tokenizer for the files in data/."}
    # A reading that gives a thing to hand in, as the form of an earlier reader did, moves nothing handed in.
    reading = {**_reading([TITLE_WORDS]), "handed_in": [{"name": "other", "quoted_from_task": HOURS}]}
    root.run([{**NAMED, "handed_in": [handed]}, READ_AGAIN, _readings(reading), _take(1)])
    outcomes = root.outcomes()
    for count in (1, 2, 3):
        assert internal_summary({"task": TASK}, outcomes[:count])["handed_in"] == [handed]
    assert internal_summary({"task": TASK}, outcomes)["subject"] == [TITLE_WORDS]


def test_a_quote_that_differs_from_the_statement_only_in_letter_case_overlaps_it(root):
    assert root_admit._overlap("JUDGED ON THE ERROR", "the error on the held-out files", TASK)
    # A condition the root quoted in other letter case is held by a reading that quotes the statement's words.
    shouted = {"name": "held_out_only", "quoted_from_task": CONDITION_WORDS.upper()}
    root.run([{**NAMED, "conditions": [shouted]}, READ_AGAIN, _readings(_reading(["the held-out files"], [HELD_OUT])), _take(1)])
    taken = root.outcomes()[2]
    assert taken["left_out"] == [] and taken["added"] == [] and taken["requirements_held"]["conditions"] == [shouted]


def test_what_a_built_episode_is_handed_after_a_taking_is_what_is_then_held(root, tmp_path):
    root.run([NAMED, READ_AGAIN, THREE, _take(2)])
    summary = internal_summary({"task": TASK}, root.outcomes())
    request = {"name": "Counting", "settle": "s", "needs": [{"name": "count", "what": "c", "for": "f"}], "known": "k", "directory": str(tmp_path)}
    given = msg_to_child(DESIGN_CHILD, summary, request)["given"]
    assert given["subject"] == [TITLE_WORDS] and "conditions" not in given
    built = {"found": {"episode": "Counting"}, "not_settled": {}, "needs": []}
    designed = {"choice": "design", "commissioned": [{"child": DESIGN_CHILD, "request": request, "taken": built}]}
    run_given = msg_to_child("Counting", internal_summary({"task": TASK}, [*root.outcomes(), designed]), {"settle": "s", "for": "f", "given": {}})["given"]
    assert run_given["subject"] == [TITLE_WORDS] and "conditions" not in run_given
