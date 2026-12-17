"""What a parent takes from a child's report: ``report_reading``.

The contracts: a task score is read from what the report itself holds, the row
with the command and the printed line that show it, and no go of the child;
one measurement given twice, alone and as the sheet of a test of
several measurements, from the same go and command, is counted once, the more
certain kept and the other listed with why, on the real shape a run gave (a
single 0.428155 beside a scores_over_splits sheet whose value is
0.42815440000000005); a value further off than the digits it was written with
is no copy and both stand; a need is answered when its piece is found, and a
need of a measure when its piece holds a row for that measure; a list of needs the
parent cannot use is said why, and a part a need carries beyond its own is no
reason, and is not passed on; and what code adds to a run's message is the
needs and the situation, every need asked unless the request names fewer.
"""

from __future__ import annotations

from gpal.episodic_workflow.episode_support.report_reading import (
    admitted_needs,
    asked_of,
    code_given,
    need_problems,
    needs_answered,
    read_report,
)
from gpal.episodic_workflow.episode_support.statistical_tests import scores_over_splits

MEASURE = {"name": "log_loss", "without_work": 0.7, "target": 0.3}
# Five fold scores, each printed with words beside it, and their mean as the command printed it.
FOLDS = [0.428154, 0.428155, 0.428154, 0.428154, 0.428155]
FOLD_LINES = [f"fold {place} log loss {score}" for place, score in enumerate(FOLDS, start=1)]
MEAN_LINE = "mean log loss 0.428155"
COMMAND = "python3 cv.py"

NEED = {"name": "loss", "what": "the cross-validated log loss", "for": "to weigh it", "measure": "log_loss"}


def _sheet_row(sheet):
    return {"measure": "log_loss", "sheet": sheet, "go": 1, "shown_by": {"command": COMMAND, "line": FOLD_LINES}}


def _row(value, line):
    return {"measure": "log_loss", "value": value, "go": 1, "shown_by": {"command": COMMAND, "line": line}}


def _read(found):
    return read_report("built", {"found": found, "not_settled": {}, "needs": []}, [MEASURE], 1)


def test_a_task_score_is_a_row_when_the_line_its_report_gives_holds_it_worked_out_and_only_written_when_not():
    shown = _read({"loss": _row(0.428155, MEAN_LINE)})
    [row] = shown["rows"]
    assert (row["value"], row["printed_by"], row["line"], row["run"]) == (0.428155, COMMAND, MEAN_LINE, 1) and shown["written"] == []
    # No line, a line that does not hold it, and a line the command's own text holds whole: each is only written, with why.
    bare = {"measure": "log_loss", "value": 0.428155, "go": 1}
    echoed = {**bare, "shown_by": {"command": f"echo {MEAN_LINE}", "line": MEAN_LINE}}
    for found in (bare, _row(0.428155, "done"), echoed):
        read = _read({"loss": found})
        assert read["rows"] == [] and [each["value"] for each in read["written"]] == [0.428155] and read["written"][0]["why"]


def test_a_single_measurement_beside_the_sheet_it_is_the_mean_of_is_counted_once_on_the_real_shape():
    sheet = scores_over_splits(FOLDS)
    assert sheet["value"] == 0.42815440000000005
    read = _read({"loss": [_sheet_row(sheet), _row(0.428155, MEAN_LINE)]})

    [row] = read["rows"]
    assert row["test"] == "scores_over_splits" and row["value"] == sheet["value"]
    [once] = [each for each in read["written"] if each.get("counted_once")]
    assert once["value"] == 0.428155 and "counted once" in once["why"]


def test_a_single_further_off_than_its_written_digits_is_no_copy_and_both_stand():
    sheet = scores_over_splits(FOLDS)
    read = _read({"loss": [_sheet_row(sheet), _row(0.428152, "best fold log loss 0.428152")]})
    assert sorted(row["test"] for row in read["rows"]) == ["scores_over_splits", "single_measurement"]
    assert not any(each.get("counted_once") for each in read["written"])


def test_a_need_is_answered_when_its_piece_is_found_and_a_need_of_a_measure_when_its_piece_holds_a_row_for_it():
    needs = [NEED, {"name": "step", "what": "the command", "for": "to carry it out"}]
    shown = {"command": "python3 score.py", "line": "log loss: 0.428155"}
    good = {"loss": {"measure": "log_loss", "value": 0.428155, "go": 1, "shown_by": shown}, "step": "python3 submit.py model.pkl"}
    assert needs_answered(needs, good) == ["loss", "step"]
    # A row with nothing showing the command that printed it is no task score to the parent, so it answers nothing.
    unshown = {**good, "loss": {"measure": "log_loss", "value": 0.428155, "go": 1}}
    assert needs_answered(needs, unshown) == ["step"]
    # A plain number names no measure, so the measure's need is not answered by it; the other need is, by its piece alone.
    assert needs_answered(needs, {"loss": {"log_loss": 0.428155}, "step": ""}) == ["step"]
    assert needs_answered(needs, {}) == []


def test_a_list_of_needs_the_parent_cannot_use_says_why_and_code_adds_the_needs_and_situation_to_every_message():
    assert need_problems([NEED], ["log_loss"]) == []
    assert need_problems([], ["log_loss"]) and need_problems([{**NEED, "what": ""}], ["log_loss"])
    assert need_problems([NEED], ["accuracy"]) and need_problems([NEED, NEED], ["log_loss"])
    # A need that still carries a form a model gave it is used, and the form is not passed on.
    assert need_problems([{**NEED, "form": "chart"}], ["log_loss"]) == [] and admitted_needs([{**NEED, "form": "chart"}]) == [NEED]
    assert need_problems([{**NEED, "name": "settle"}], ["log_loss"])
    situation = [{"name": "cases", "kind": "data", "what": "w", "how": "h", "mark": "m"}]
    assert code_given([NEED], situation) == {"needs": [NEED], "situation": situation} and code_given([NEED], []) == {"needs": [NEED]}
    assert asked_of([NEED]) == ["loss"] and asked_of([NEED], []) == []


def test_a_piece_says_how_it_came_out_by_the_librarys_word_wherever_the_word_stands_and_a_found_thing_is_itself():
    from gpal.episodic_workflow.episode_support import outcome_words
    from gpal.episodic_workflow.episode_support.report_reading import outcome_of

    thing = "jobs/run3.sh (jobs/run3.log, line 41: timeout after 300 s)"
    # The found thing itself holds no word: it is what it is.
    assert outcome_of(thing) == (None, thing) and outcome_of(0.142) == (None, 0.142)
    for word in outcome_words.OUTCOME_WORDS:
        assert outcome_of(word) == (word, None)
        assert outcome_of(f"{word}: Permission denied") == (word, "Permission denied")
        assert outcome_of({"what": "cat jobs/run7.log", "outcome": word, "holds": "Permission denied"}) == (word, "Permission denied")
        # A longer word that only begins the same is not the word.
        assert outcome_of(f"{word}_at_all") == (None, f"{word}_at_all") and outcome_of(f"{word}ly") == (None, f"{word}ly")
    assert outcome_of({"outcome": "maybe", "holds": 3}) == (None, {"outcome": "maybe", "holds": 3})
