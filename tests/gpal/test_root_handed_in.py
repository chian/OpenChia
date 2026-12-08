"""Behaviour of what the task says must be handed in, a requirement the root names beside the subject and conditions.

The root names it in name_measures under "handed_in", each entry in the form a condition has, its words looked for
in the task statement as a condition's are, fixed with the measures. In an entry's "meets" it is named by its name,
shown by words a command printed or given one of the outcome words, and a task score the root worked out itself
counts by the share of all the requirements named that its entry shows met, this one among them, each not shown
counting the credit's "nothing_shown_counts". What shows a thing handed in is the thing printed back: a command that
writes the file and prints it shows it, though its own text holds the words. So a score whose entry does not show
the result handed in counts for the share of the others and the setting's share of this one; the sheet says what it
would stand at with it shown, and the same score entered again with it shown stands there. The sheet of a lacking
measure says that the result is not shown handed in, apart from evidence not shown to meet the subject or a
condition.

The case runs the real root through the real runner and real commands, as in test_root_planner.py.
"""

from __future__ import annotations

import pytest

from gpal.episodic_workflow.root import credit as root_credit
from gpal.episodic_workflow.root.messages.internal_summary import internal_summary
from tests.gpal.test_root_planner import MEASURE, TASK, TIME, _carry_out, _enter, _naming, _standing, root  # noqa: F401

HANDED = {"name": "tokenizer_file", "quoted_from_task": "Build a tokenizer for the files in data/."}
NAMED = {**_naming(truths=(), limits=(TIME,)), "subject": ["the held-out files"], "handed_in": [HANDED]}
# A file the task provides, read back; and a command that writes the file handed in and prints it back.
PROVIDED = "source: the held-out files\nmatching: 6 of 11\nbetter: 9 of 11\n"
READS = "cat survey.txt"
HANDS_IN = """printf '{"split": "space"}\\n' > tok.json && cat tok.json"""
SUBJECT_SHOWN = {"go": 2, "text": "source: the held-out files"}
HANDED_SHOWN = {"go": 3, "text": '{"split": "space"}'}
COUNT = {"measure": MEASURE["name"], "test": "count_out_of", "count": 6, "tried": 11}
BETTER = {**COUNT, "count": 9}


def _established(outcomes, count):
    return internal_summary({"task": TASK}, outcomes[:count])["sheets"][MEASURE["name"]]["established"]


def test_a_score_counts_by_whether_the_result_is_shown_handed_in_and_the_sheet_says_when_it_is_not(root):
    (root.working / "survey.txt").write_text(PROVIDED, encoding="utf-8")
    model = root.run(
        [
            NAMED,
            _carry_out(READS),
            _carry_out(HANDS_IN),
            _enter(2, [{**COUNT, "meets": {"subject": SUBJECT_SHOWN, "tokenizer_file": "not_looked"}}]),
            _enter(2, [{**COUNT, "meets": {"subject": SUBJECT_SHOWN, "tokenizer_file": HANDED_SHOWN}}]),
            _enter(2, [{**BETTER, "meets": {"subject": SUBJECT_SHOWN, "tokenizer_file": "not_looked"}}]),
        ]
    )
    outcomes = root.outcomes()
    named = outcomes[0]
    assert named[root_credit.HANDED_IN] == [HANDED] and f"{root_credit.HANDED_IN}[0]" in named[root_credit.PARTS_FOUND]
    assert [set(outcomes[go - 1]["rows"][0]["meets"]) for go in (4, 5, 6)] == [{"subject", "tokenizer_file"}] * 3
    # The file written and printed back by one command shows it handed in, though that command's text holds its words.
    assert HANDED_SHOWN["text"] in outcomes[2]["output"] and HANDED_SHOWN["text"] in outcomes[2]["command"]
    assert outcomes[4]["rows"][0]["meets"]["tokenizer_file"]["shown_by"]["command"] == HANDS_IN

    not_handed, handed, better = (_established(outcomes, go) for go in (4, 5, 6))
    share = root_credit.SETTINGS["nothing_shown_counts"]
    # Not shown handed in: the score counts for the share of the requirements shown, one of two, and the setting's
    # share of the other; its sheet says what it would stand at shown.
    assert not_handed["requirements_shown"] == pytest.approx(0.5 + 0.5 * share) and not_handed["not_shown"] == ["tokenizer_file"]
    # The same score entered again, shown handed in, counts whole, and stands where the sheet said it would.
    assert handed["requirements_shown"] == 1.0 and "with_all_shown" not in handed
    assert handed["value"] == pytest.approx(not_handed["with_all_shown"]) and handed["value"] > not_handed["value"]
    # Another score not shown handed in counts by its own share: the measure stands at the higher of the two.
    other_alone = _established(outcomes[:3] + outcomes[5:6], 4)
    assert other_alone["requirements_shown"] == not_handed["requirements_shown"]
    assert better["value"] == pytest.approx(max(handed["value"], other_alone["value"]))

    # The sheet of the measure, lacking, says the result is not shown handed in.
    lacking = _standing(model.asked[4])["sheets"][MEASURE["name"]]["lacking"]
    assert any("not shown handed in" in lack and "tokenizer_file" in lack for lack in lacking)
    # Beside it, what showing it would bring the measure to: the number it then stands at.
    assert any(f"would stand at {handed['value']:.3g}" in lack for lack in lacking)
    assert not any(lack.startswith("evidence that it meets tokenizer_file") for lack in lacking)
    # It is shown beside the subject and the conditions, and counted in the sussing credit as a condition is.
    assert _standing(model.asked[1])[root_credit.HANDED_IN] == [HANDED]
    with_it = internal_summary({"task": TASK}, outcomes[:1])
    without = internal_summary({"task": TASK}, [{**named, root_credit.HANDED_IN: [], root_credit.PARTS_FOUND: [
        part for part in named[root_credit.PARTS_FOUND] if not part.startswith(root_credit.HANDED_IN)
    ]}])
    assert root_credit.situation(with_it)["held"] == pytest.approx(root_credit.situation(without)["held"] + root_credit.SETTINGS["part"])
