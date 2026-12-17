"""The measured share of how much of what its commands return a folder passes on, and whether what mattered comes back.

Each test writes a small folder: one go runs one command that counts which text files hold a word, asks its model
whether the count can be taken, and reports the share for its parent's measure with a line of words. The folders differ
only in what the go hands on: what it shows its model, what it puts in its outcome, and how much of the command's
output it reads. The contracts: a go that hands its model the whole output scores lower on pass-through than one that
hands on only the lines it read, and the reason names that hand-off; a go that hands the output on at every hand-off
scores lowest; a go that reads only the start of the output loses what its parent needs once the output is long, and
loses on kept; the one share puts the folder that hands on the lines it read above both; and with nothing a command
could have returned, nothing is measured and the scoring sheet leaves the column out.
"""

from __future__ import annotations

import asyncio

import pytest

from gpal.episodic_workflow.episode_support.episode_folder_checks_messages import COLUMN, HAND_OFFS, passes_on_what_matters
from gpal.episodic_workflow.episode_support.episode_graders import offset_share, scoring_sheet

NEEDS = [
    {"name": "share", "what": "the share of the files that hold the word", "for": "to weigh it", "measure": "share_held"},
    {"name": "counted", "what": "how many hold it, in words", "for": "to read it"},
]
COMMANDS = [{"command": "python3 count.py", "exit_code": 0, "output": "files holding the word: 1 of 2\nshare: 0.5\n"}]
ANSWERS = [{"choice": "take", "why": "the command printed the count"}]

FILES = {
    "goal.py": 'GOAL = "What share of the text files in the working folder hold the word, shown by a command that counts them?"\n'
    'RESULT = "The share as one number for the parent\'s measure, and a line saying how many files hold the word."\n',
    "episode.py": "from gpal.episodic_workflow.episode_support.model_asking import ask_model\n"
    "from gpal.episodic_workflow.episode_support.terminal_command import run_command\n\n"
    'TOOLS = {"run_command": run_command, "ask_model": ask_model}\n',
    "credit.py": 'MEANING = "1 once the share is counted and 0.5 for the line of words; zero means nothing settled."\n\n\n'
    "def credit(summary):\n"
    '    return (1.0 if summary["share"] is not None else 0.0) + (0.5 if summary["counted"] is not None else 0.0)\n',
    "yield_estimator.py": 'FORMULA = "The expected gain of the next go is the mean of prior_gain and the gains so far; stop below worth."\n'
    'SETTINGS = {"prior_gain": 1.0, "worth": 0.2}\n\n\n'
    "def fit(record, settings):\n"
    '    gains = [settings["prior_gain"]] + [entry["credit_after"] - entry["credit_before"] for entry in record]\n'
    "    mean = sum(gains) / len(gains)\n"
    '    return {"fitted": True, "expected_next_gain": mean, "upper": max(gains)}\n\n\n'
    "def should_stop(fit_result, settings):\n"
    '    return fit_result["expected_next_gain"] < settings["worth"]\n',
    "messages/read_from_parent.py": 'ACCEPTS = {"needs": "what the parent needs back", "situation": "optional: what the Episode is built around"}\n'
    "REQUIRED = ()\n\n\n"
    "def read_from_parent(message):\n"
    '    return {"from_parent": {"settle": message["settle"], "for": message["for"]}, "needs": list(message["given"].get("needs") or [])}\n',
    "messages/internal_summary.py": "def internal_summary(given, outcomes):\n"
    '    measure = next((need["measure"] for need in given["needs"] if need.get("measure")), None)\n'
    "    share = counted = printed = None\n"
    "    for go, outcome in enumerate(outcomes, start=1):\n"
    '        if outcome.get("share") is not None:\n'
    '            share = {"value": outcome["share"], "go": go, "shown_by": outcome.get("shown_by")}\n'
    '        counted = outcome.get("counted") or counted\n'
    '        printed = outcome.get("printed") or printed\n'
    '    return {"from_parent": given["from_parent"], "measure": measure, "share": share, "counted": counted, "printed": printed}\n',
    "messages/final_to_parent.py": 'OFFERS = {"share": "the share as one number", "counted": "how many files hold the word", "printed": "what the command printed"}\n\n\n'
    "def final_to_parent(summary, asked):\n"
    "    found, not_settled = {}, {}\n"
    "    for piece in asked:\n"
    '        if piece == "share" and summary["share"] is not None and summary["measure"] is not None:\n'
    '            found["share"] = {"measure": summary["measure"], "value": summary["share"]["value"], "go": summary["share"]["go"], "shown_by": summary["share"]["shown_by"]}\n'
    '        elif piece == "counted" and summary["counted"] is not None:\n'
    '            found["counted"] = summary["counted"]\n'
    "        else:\n"
    '            not_settled[piece] = "no command has counted the files yet"\n'
    '    if summary["printed"] is not None:\n'
    '        found["printed"] = summary["printed"]\n'
    '    return {"found": found, "not_settled": not_settled, "needs": []}\n',
}

TASK = '''import re

SHARE = re.compile(r"^share: ([0-9.]+)$", re.M)
COUNT = re.compile(r"^files holding the word: (\\d+) of (\\d+)$", re.M)
FORM = {{"type": "object", "properties": {{"choice": {{"type": "string", "enum": ["take", "again"]}}, "why": {{"type": "string"}}}}, "required": ["choice", "why"]}}


def admit(value):
    return value


async def go(summary, tools, children):
    if summary["share"] is not None:
        return {{"nothing_done": True}}
    ran = await tools["run_command"]("python3 count.py")
    printed = {read}
    share, count = SHARE.search(printed), COUNT.search(printed)
    lines = "\\n".join(found.group(0) for found in (count, share) if found)
    chosen = await tools["ask_model"]("word count", "Say whether the count can be taken.", {shown}, admit, FORM)
    outcome = {{"why": chosen["why"]}}
    if share:
        outcome["share"] = float(share.group(1))
        outcome["shown_by"] = {{"command": "python3 count.py", "line": share.group(0)}}
    if count:
        outcome["counted"] = count.group(1) + " of the " + count.group(2) + " files hold the word"
    if {keeps_what_was_printed}:
        outcome["printed"] = printed
    return outcome
'''
WHOLE, START = 'ran["output"]', 'ran["output"][:200]'


def folder(tmp_path, name, read=WHOLE, shown="lines", keeps_what_was_printed=False):
    """A folder whose go reads ``read`` of the command's output, shows its model ``shown`` and, when
    ``keeps_what_was_printed``, puts what it read in its outcome, from where its summary and report carry it on."""
    made = tmp_path / name
    (made / "messages").mkdir(parents=True)
    for file, text in FILES.items():
        (made / file).write_text(text, encoding="utf-8")
    (made / "task.py").write_text(TASK.format(read=read, shown=shown, keeps_what_was_printed=keeps_what_was_printed), encoding="utf-8")
    return made


def measure(made, commands=COMMANDS, answers=ANSWERS, needs=NEEDS):
    return asyncio.run(passes_on_what_matters(made, "what share of the files hold the word", needs, [], ["share_held"], commands, answers))


@pytest.fixture
def folders(tmp_path):
    return {
        "hands_on_the_lines_it_read": folder(tmp_path, "lines"),
        "shows_its_model_everything": folder(tmp_path, "model", shown="printed"),
        "hands_everything_on": folder(tmp_path, "everything", shown="printed", keeps_what_was_printed=True),
        "reads_only_the_start": folder(tmp_path, "start", read=START),
    }


def test_a_go_that_hands_on_only_the_lines_it_read_passes_none_of_the_added_lines_on_and_keeps_every_need(folders):
    found = measure(folders["hands_on_the_lines_it_read"])
    assert found["passed"], found["reason"]
    seen = found["seen"]
    assert seen["added"] > 0 and set(seen["passed_on"]) == set(HAND_OFFS)
    assert all(grown == 0 for grown in seen["passed_on"].values())
    assert seen["pass_through"]["share"] == 1 and seen["kept"]["share"] == 1 and seen["share"] == 1
    assert seen["kept"]["answered"] == len(NEEDS) and seen["kept"]["not_answered"] == []


def test_a_go_that_shows_its_model_the_whole_output_scores_lower_on_pass_through_and_the_reason_names_that_hand_off(folders):
    lines, model = measure(folders["hands_on_the_lines_it_read"]), measure(folders["shows_its_model_everything"])
    seen = model["seen"]
    assert seen["pass_through"]["share"] < lines["seen"]["pass_through"]["share"]
    # All of the added lines went to the model, and none of them further.
    assert seen["passed_on"]["model"] >= seen["added"]
    assert seen["pass_through"]["hand_offs"]["model"] == 0
    assert all(seen["pass_through"]["hand_offs"][name] == 1 for name in HAND_OFFS if name != "model")
    assert HAND_OFFS["model"] in model["reason"] and str(seen["passed_on"]["model"]) in model["reason"]
    # What its parent needs still comes back, so it loses on pass-through alone.
    assert seen["kept"]["share"] == 1 and seen["share"] < lines["seen"]["share"]


def test_handing_the_output_on_at_every_hand_off_scores_lowest_on_pass_through(folders):
    model, everything = measure(folders["shows_its_model_everything"])["seen"], measure(folders["hands_everything_on"])["seen"]
    assert all(share == 0 for share in everything["pass_through"]["hand_offs"].values())
    assert everything["pass_through"]["share"] == 0 < model["pass_through"]["share"]
    assert everything["kept"]["share"] == 1


def test_a_go_that_reads_only_the_start_of_the_output_loses_what_its_parent_needs_once_the_output_is_long(folders):
    found = measure(folders["reads_only_the_start"])
    seen = found["seen"]
    # With the made-up output alone every need comes back; with lines before it, none does.
    assert seen["kept"]["without_the_lines"] == len(NEEDS) and seen["kept"]["answered"] == 0 and seen["kept"]["share"] == 0
    assert seen["kept"]["not_answered"] == [need["name"] for need in NEEDS]
    assert "share" in found["reason"] and "counted" in found["reason"]


def test_the_one_share_puts_handing_on_the_lines_read_above_handing_everything_on_and_above_losing_what_mattered(folders):
    share = {name: measure(made)["seen"]["share"] for name, made in folders.items()}
    assert share["hands_on_the_lines_it_read"] > share["shows_its_model_everything"] > share["hands_everything_on"]
    assert share["hands_on_the_lines_it_read"] > share["reads_only_the_start"]
    # It is the offset share of the two parts, the one rule the scoring sheet combines its columns by.
    seen = measure(folders["shows_its_model_everything"])["seen"]
    assert seen["share"] == pytest.approx(offset_share({"pass_through": seen["pass_through"]["share"], "kept": seen["kept"]["share"]}))
    assert seen["pass_through"]["share"] == pytest.approx(offset_share(seen["pass_through"]["hand_offs"]))


def test_the_share_is_a_measured_column_the_scoring_sheet_takes_and_a_better_share_gives_more_credit(folders):
    lines, everything = measure(folders["hands_on_the_lines_it_read"])["seen"], measure(folders["hands_everything_on"])["seen"]
    assert lines["measured"] == {COLUMN: lines["share"]}
    better, worse = scoring_sheet({}, 2, 4, lines["measured"]), scoring_sheet({}, 2, 4, everything["measured"])
    assert better["columns"][COLUMN] == lines["share"] and better["credit"] > worse["credit"] and better["most"] == worse["most"]


def test_with_no_made_up_commands_nothing_is_measured_the_reason_says_what_to_give_and_the_column_is_left_out(folders):
    found = measure(folders["hands_on_the_lines_it_read"], commands=[])
    assert not found["passed"] and found["seen"]["share"] is None
    assert '"commands"' in found["reason"] and '"answers"' in found["reason"]
    scored = scoring_sheet({}, 2, 4, found["seen"]["measured"])
    assert COLUMN in scored["left_out"] and scored == {**scoring_sheet({}, 2, 4), "left_out": scored["left_out"]}


def test_a_go_whose_ask_is_given_no_answer_returns_no_outcome_and_nothing_is_measured(folders):
    found = measure(folders["hands_on_the_lines_it_read"], answers=[])
    assert not found["passed"] and found["seen"]["measured"] == {COLUMN: None}
    assert "did not return an outcome" in found["reason"]


def test_with_no_need_asked_the_share_is_the_pass_through_alone(folders):
    seen = measure(folders["shows_its_model_everything"], needs=[])["seen"]
    assert seen["kept"] is None and seen["share"] == pytest.approx(seen["pass_through"]["share"])
