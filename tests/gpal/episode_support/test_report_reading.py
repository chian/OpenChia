"""What a parent takes from a child's report: ``report_reading``.

The contracts: one measurement given twice, alone and as the sheet of a test of
several measurements, from the same go and command, is counted once, the more
certain kept and the other listed with why, on the real shape a run gave (a
single 0.428155 beside a scores_over_splits sheet whose value is
0.42815440000000005); a value further off than the digits it was written with
is no copy and both stand; a need is answered when its piece is found, and a
need of a claim when its piece holds a row for that claim; a list of needs the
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
from gpal.episodic_workflow.episode_support.terminal_command import run_command

RUN_COMMAND = f"{run_command.__module__}.{run_command.__qualname__}"
CLAIM = {"name": "log_loss", "without_work": 0.7, "target": 0.3}
# Five fold scores, each printed with words beside it, and their mean as the command printed it.
FOLDS = [0.428154, 0.428155, 0.428154, 0.428154, 0.428155]
OUTPUT = "".join(f"fold {place} log loss {score}\n" for place, score in enumerate(FOLDS, start=1)) + "mean log loss 0.428155\n"


def _goes(output=OUTPUT):
    returned = {"command": "python3 cv.py", "exit_code": 0, "output": output}
    call = {"call": 1, "tool": "run_command", "library": RUN_COMMAND, "arguments": {"command": "python3 cv.py"}, "returned": returned}
    return [{"go": 1, "outcome": {}, "calls": [call]}]


NEED = {"name": "loss", "what": "the cross-validated log loss", "for": "to weigh it", "claim": "log_loss"}


def _read(found, goes=None):
    report = {"found": found, "not_settled": {}, "needs": []}
    return read_report("built", report, [CLAIM], _goes() if goes is None else goes, 1)


def test_a_single_measurement_beside_the_sheet_it_is_the_mean_of_is_counted_once_on_the_real_shape():
    sheet = scores_over_splits(FOLDS)
    assert sheet["value"] == 0.42815440000000005
    read = _read({"loss": [{"claim": "log_loss", "sheet": sheet, "go": 1}, {"claim": "log_loss", "value": 0.428155, "go": 1}]})

    [row] = read["rows"]
    assert row["test"] == "scores_over_splits" and row["value"] == sheet["value"]
    [once] = [each for each in read["written"] if each.get("counted_once")]
    assert once["value"] == 0.428155 and "counted once" in once["why"]


def test_a_single_further_off_than_its_written_digits_is_no_copy_and_both_stand():
    sheet = scores_over_splits(FOLDS)
    output = OUTPUT + "best fold log loss 0.428152\n"
    read = _read({"loss": [{"claim": "log_loss", "sheet": sheet, "go": 1}, {"claim": "log_loss", "value": 0.428152, "go": 1}]}, goes=_goes(output))
    assert sorted(row["test"] for row in read["rows"]) == ["scores_over_splits", "single_measurement"]


def test_a_need_is_answered_when_its_piece_is_found_and_a_need_of_a_claim_when_its_piece_holds_a_row_for_it():
    needs = [NEED, {"name": "step", "what": "the command", "for": "to carry it out"}]
    good = {"loss": {"claim": "log_loss", "value": 0.428155, "go": 1}, "step": "python3 submit.py model.pkl"}
    assert needs_answered(needs, good) == ["loss", "step"]
    # A plain number names no claim, so the claim's need is not answered by it; the other need is, by its piece alone.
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
