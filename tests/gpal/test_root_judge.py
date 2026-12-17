"""Behaviour of the judge the root names, and of a measure whose truth is with that judge.

The root names the judge in name_measures beside its measures: who or what will score the work and against what, the
file it reads, and the words of the statement that say how the work is scored or that the judge is read from, which
code finds in the statement or refuses the naming for, as it does a measure's; sussing credit pays for it as a part
found. A measure marked held by the judge is a share from 0 to 1 of what the judge would count: an enter for it is
refused, saying why. At the end of each go the root's code reads the judge's file through the library's file tool, and
when it holds content the stand-in judge was not last asked about, that judge reads it (``episode_support.judging``):
once a run it writes, from the statement and the judge alone, versions of what that judge would check as yes-or-no
questions, and each reading has them answered of the file; its row on each measure held by the judge is the mean of
the versions' shares of yes. A file that answers more of them stands higher, one that answers fewer lower; the same
content saved with other spacing is judged again and stands where it stood; an ask that cannot be used leaves the go
as it was, and the same content is not asked about again. The root is shown the value, the lowest and highest
version and questions answered no, and nothing else of the versions. A root that holds no measure held by the judge
reads no file and asks no judge. The first step's examples, held as data, include one whose statement says nothing of
how the work is scored, its measure of content quoting what is asked for and held by the judge read from it.

Each case runs the real root through the real runner and real commands, as in test_root_planner.py, with a model
that answers the root's asks from a script and the stand-in judge's asks by their role.
"""

from __future__ import annotations

import asyncio
import json
import re
from types import SimpleNamespace

import pytest

from episode_runtime.folder_runner import run_tree
from gpal.config import settings_from, terminal_from
from gpal.episodic_workflow.episode_support import judging
from gpal.episodic_workflow.root import credit as root_credit
from gpal.episodic_workflow.root import task_admit as root_admit
from gpal.episodic_workflow.root import task_words as root_words
from gpal.episodic_workflow.root.messages.internal_summary import internal_summary
from gpal.episodic_workflow.root.task_view import _GoContext
from gpal.run import ROOT_FOLDER, root_message, supplies_for
from llm_call_library.transport import ModelTransportResponse
from tests.gpal.test_root_planner import Cut, _carry_out, _enter

PONDS = "For each of the 3 ponds listed in ponds.csv, give the bird species seen there"
TASK = f"{PONDS}, as a JSON object with one key per pond, in birds.json. You have 2 hours."
TIME = {"name": "time", "what": "the time allowed", "unit": "seconds", "amount": 7200, "quoted_from_task": "You have 2 hours."}
GIVEN = {
    "name": "ponds_given",
    "meaning": "how many of the 3 ponds birds.json has a key for",
    "better": "higher",
    "without_work": 0,
    "target": 3,
    "change_that_matters": 1,
    "weight": 1,
    "quoted_from_task": "For each of the 3 ponds listed in ponds.csv",
}
COUNTED = {
    "name": "species_counted",
    "meaning": "the share of the entries of birds.json the judge would count as right",
    "better": "higher",
    "without_work": 0,
    "target": 1,
    "change_that_matters": 0.05,
    "weight": 2,
    "quoted_from_task": "give the bird species seen there",
    "held_by_judge": True,
}
JUDGE = {
    "who": "someone who knows which species were recorded at each pond",
    "file": "birds.json",
    "said": "inferred",
    "quoted_from_task": "give the bird species seen there",
}


def _naming(measures=(GIVEN, COUNTED), judge=JUDGE):
    return {"choice": "name_measures", "measures": list(measures), "limits": [TIME], **({"judge": judge} if judge else {})}


def _writes(birds):
    """A command that writes birds.json with ``birds`` and prints nothing."""

    return f"python3 -c 'import json; json.dump({json.dumps(birds)}, open(\"birds.json\", \"w\"))'"


def _q(species, pond):
    return f"Does birds.json give {species} for {pond} pond?"


# What the stand-in judge writes the judge would check: three versions, each a list of questions.
VERSIONS = [
    [_q("heron", "Mill"), _q("coot", "Reed"), _q("swan", "Long")],
    [_q("heron", "Mill"), _q("grebe", "Reed"), _q("swan", "Long")],
    [_q("heron", "Mill"), _q("coot", "Reed"), _q("swan", "Long"), _q("wren", "Ash")],
]
FIRST = {"Mill": "heron", "Reed": "coot"}
BETTER = {"Mill": "heron", "Reed": "coot", "Long": "swan"}
WORSE = {"Mill": "duck"}


class Judge:
    """Answers the stand-in judge's asks by their role: VERSIONS when asked what the judge would check, and a question
    yes when the species it names stands in the file's content. ``fails`` says, by role, how many of its first asks
    are answered with what cannot be used."""

    def __init__(self, fails=None):
        self.fails = dict(fails or {})
        self.asked: list[str] = []
        self.shown: list[str] = []

    def reply(self, role, text):
        self.asked.append(role)
        self.shown.append(text)
        if self.fails.get(role):
            self.fails[role] -= 1
            return {"nothing": True}
        if role == judging.QUESTIONS_ROLE:
            return {"versions": [{"questions": list(questions)} for questions in VERSIONS]}
        content, listed = text.split("\n\nTHE QUESTIONS\n\n", 1)
        numbered = re.findall(r"^(\d+)\. Does birds.json give (\w+) for", listed, re.MULTILINE)
        return {"answers": [{"question": int(number), "answer": "yes" if species in content else "no"} for number, species in numbered]}


class Routed:
    """A model transport: the stand-in judge's asks go to ``judge``, the root's to the next scripted reply; when those
    run out it cuts the process."""

    def __init__(self, replies, judge):
        self.replies, self.judge = list(replies), judge

    async def __call__(self, request):
        role = request.call_role or ""
        if role.startswith(judging.TEST):
            reply = self.judge.reply(role, request.messages[-1]["content"])
        elif self.replies:
            reply = self.replies.pop(0)
        else:
            raise Cut()
        return ModelTransportResponse(text=json.dumps(reply), route={"model": "scripted"})


@pytest.fixture
def root(tmp_path):
    working = tmp_path / "working"
    working.mkdir()
    out = tmp_path / "run"

    def run(replies, judge):
        supplies = supplies_for(
            transport=Routed(replies, judge),
            terminal=terminal_from({"GPAL_WORKING_DIRECTORY": str(working)}),
            out_dir=out,
            settings=settings_from({}),
        )
        with pytest.raises(Cut):
            asyncio.run(run_tree(ROOT_FOLDER, root_message(TASK), record_dir=out, supplies=supplies))

    def events(kind):
        lines = (out / "record.jsonl").read_text(encoding="utf-8").splitlines()
        return [event for event in map(json.loads, lines) if event["event"] == kind and event["episode"] == ROOT_FOLDER.name]

    def outcomes():
        return [event["outcome"] for event in events("go")]

    return SimpleNamespace(run=run, events=events, outcomes=outcomes, working=working)


def _summary(outcomes):
    return internal_summary({"task": TASK}, outcomes)


def _established(outcomes, count, name=COUNTED["name"]):
    return _summary(outcomes[:count])["sheets"][name]["established"]["value"]


# -- the judge named -----------------------------------------------------------------------------------------------


def test_the_judge_is_taken_when_its_words_stand_in_the_statement_and_refused_when_they_do_not(root):
    elsewhere = {**JUDGE, "quoted_from_task": "the judge counts each species once"}
    root.run([_naming(judge=elsewhere), _naming(judge=None), _naming(), _naming(judge={**JUDGE, "who": "another"})], Judge())
    outcomes = root.outcomes()

    assert outcomes[0]["nothing_done"] and outcomes[0]["rejected"]["why"].startswith("at judge.quoted_from_task:")
    # A measure held by the judge with no judge named beside it is refused, saying the judge is named with it.
    assert outcomes[1]["nothing_done"] and outcomes[1]["rejected"]["why"].startswith("at judge:")
    assert outcomes[2]["judge"] == JUDGE and outcomes[2]["measures"][1]["held_by_judge"] is True
    # Once made it is fixed, as the measures are.
    assert outcomes[3]["already_fixed"] and outcomes[3]["judge"] == JUDGE
    assert _summary(outcomes)["judge"] == JUDGE


def test_sussing_credit_pays_for_the_judge_as_for_a_part_found():
    without = {"choice": "name_measures", "measures": [GIVEN], "limits": [TIME], "truths": []}
    named = {**without, "judge": JUDGE}
    plain, judged = _summary([without]), _summary([named])

    assert judged["situation_sheet"]["held"] == pytest.approx(plain["situation_sheet"]["held"] + root_credit.SETTINGS["part"])
    assert judged["held"] > plain["held"]


# -- an enter for a measure held by the judge --------------------------------------------------------------------------


def test_an_enter_on_a_measure_held_by_the_judge_is_refused_saying_why_and_one_on_a_form_measure_is_taken(root):
    root.run(
        [
            _naming(),
            _carry_out("python3 -c 'print(\"keys:\", 1 + 2)'"),
            _enter(2, [{"measure": COUNTED["name"], "value": 3}]),
            _enter(2, [{"measure": GIVEN["name"], "value": 3}]),
        ],
        Judge(),
    )
    outcomes = root.outcomes()

    refused = outcomes[2]
    assert refused["nothing_done"] and refused["rejected"]["why"].startswith("at entries[0].measure:")
    assert "held by the judge" in refused["rejected"]["why"] and "birds.json" in refused["rejected"]["why"]
    assert outcomes[3]["rows"][0]["measure"] == GIVEN["name"]


# -- the stand-in judge's reading ------------------------------------------------------------------------------------------


def _value(outcome):
    [reading] = outcome[root_credit.JUDGED]
    return reading["rows"][0]["value"]


def test_the_file_is_judged_after_a_go_that_changed_it_and_what_the_judge_checks_is_written_once_a_run(root):
    judge = Judge()
    root.run([_naming(), _carry_out(_writes(FIRST)), _carry_out("ls"), _carry_out(_writes(FIRST)), _carry_out(_writes(BETTER))], judge)
    outcomes = root.outcomes()

    # No file at the naming: nothing to judge. The go that wrote it is judged; the go that left it as it was, and the
    # one that wrote the same content again, ask nothing; the go that wrote other content is judged again.
    assert [root_credit.JUDGED in outcome for outcome in outcomes] == [False, True, False, False, True]
    first, again = outcomes[1][root_credit.JUDGED][0], outcomes[4][root_credit.JUDGED][0]
    assert first["file"] == "birds.json" and [version["questions"] for version in first["versions"]] == VERSIONS
    # What the judge would check is written once in the run, and the later content is read by the same questions.
    assert judge.asked.count(judging.QUESTIONS_ROLE) == 1 and "versions" not in again
    assert [[each["question"] for each in answers] for answers in again["sheet"]["answered"]] == VERSIONS
    # Its row stands on the measure held by the judge; the form measure has none.
    [row] = again["rows"]
    assert row["measure"] == COUNTED["name"] and row["test"] == judging.TEST
    summary = _summary(outcomes)
    assert [each["measure"] for each in summary["rows"]] == [COUNTED["name"]]
    # The file read through the library's file tool, at the end of every go once the judge was named.
    reads = [event for event in root.events("tool_call") if event["tool"] == "read_text"]
    assert {event["go"] for event in reads} == {1, 2, 3, 4, 5}


def test_a_file_that_answers_more_of_the_questions_stands_higher_and_one_that_answers_fewer_lower(root):
    root.run([_naming(), _carry_out(_writes(FIRST)), _carry_out(_writes(BETTER)), _carry_out(_writes(WORSE))], Judge())
    outcomes = root.outcomes()

    first, better, worse = (_value(outcomes[go]) for go in (1, 2, 3))
    assert worse < first < better
    assert _established(outcomes, 3) > _established(outcomes, 2) > _established(outcomes, 4)
    # Only the latest reading's row stands: the file is judged as it is now.
    assert [row["go"] for row in _summary(outcomes)["rows"]] == [4]


def test_the_same_content_saved_with_other_spacing_is_judged_again_and_stands_where_it_stood(root):
    spaced = f"python3 -c 'import json; json.dump({json.dumps(FIRST)}, open(\"birds.json\", \"w\"), indent=4)'"
    root.run([_naming(), _carry_out(_writes(FIRST)), _carry_out(spaced)], Judge())
    outcomes = root.outcomes()

    before, after = outcomes[1][root_credit.JUDGED][0], outcomes[2][root_credit.JUDGED][0]
    assert before["hash"] != after["hash"]
    assert _value(outcomes[2]) == _value(outcomes[1])
    assert _established(outcomes, 3) == _established(outcomes, 2)


def test_the_root_is_shown_the_value_its_versions_ends_and_the_questions_answered_no_and_nothing_else_of_them(root):
    judge = Judge()
    shown = []

    class Watching(Routed):
        async def __call__(self, request):
            if not (request.call_role or "").startswith(judging.TEST):
                shown.append(request.messages[-1]["content"])
            return await super().__call__(request)

    supplies = supplies_for(
        transport=Watching([_naming(), _carry_out(_writes(FIRST)), _naming()], judge),
        terminal=terminal_from({"GPAL_WORKING_DIRECTORY": str(root.working)}),
        out_dir=root.working.parent / "watched",
        settings=settings_from({}),
    )
    with pytest.raises(Cut):
        asyncio.run(run_tree(ROOT_FOLDER, root_message(TASK), record_dir=root.working.parent / "watched", supplies=supplies))

    standing = json.loads(shown[2].split("WHERE YOU STAND\n", 1)[1].split("\n\nTHE EPISODES YOU HAVE BUILT", 1)[0])
    judged = standing["sheets"][COUNTED["name"]][root_credit.JUDGED]
    assert judged["read_at_go"] == 2 and judged["lowest_version"] <= judged["value"] <= judged["highest_version"]
    # The questions answered no, the one every version asks first; the question every version answered yes is shown
    # nowhere, and nothing else of the versions is.
    assert judged["answered_no"][0] == {"question": _q("swan", "Long"), "asked_by_versions": 3}
    assert {each["question"] for each in judged["answered_no"]} == {_q("swan", "Long"), _q("grebe", "Reed"), _q("wren", "Ash")}
    assert _q("heron", "Mill") not in shown[2] and "versions" not in judged
    assert root_credit.JUDGED not in standing["sheets"][GIVEN["name"]]
    # What the judge asks is shown nothing of what the root reasons: the questions see the statement and the judge,
    # the answers the file and the questions.
    asked = dict(zip(judge.asked, judge.shown))
    assert TASK in asked[judging.QUESTIONS_ROLE] and "WHERE YOU STAND" not in asked[judging.QUESTIONS_ROLE]
    assert TASK not in asked[judging.ANSWERS_ROLE] and "WHERE YOU STAND" not in asked[judging.ANSWERS_ROLE]


def test_an_ask_that_cannot_be_used_leaves_the_go_whole_and_the_content_is_judged_when_it_next_changes(root):
    judge = Judge(fails={judging.QUESTIONS_ROLE: 1})
    root.run([_naming(), _carry_out(_writes(FIRST)), _carry_out("ls"), _carry_out(_writes(BETTER))], judge)
    outcomes = root.outcomes()

    # The go is the carried-out command it chose, whole, with the reading that could not be made beside it.
    assert outcomes[1]["choice"] == "carry_out" and outcomes[1]["exit_code"] == 0 and "nothing_done" not in outcomes[1]
    [reading] = outcomes[1][root_credit.JUDGED]
    assert "could not be used" in reading["failed"] and "rows" not in reading and "versions" not in reading
    # The same content is not asked about again; no row stands, and the root is told why.
    assert root_credit.JUDGED not in outcomes[2]
    assert _summary(outcomes[:3])["rows"] == []
    assert _summary(outcomes[:3])["judging"]["latest_failed"]["go"] == 2
    # Once the file holds other content it is judged again, what the judge would check written then.
    [again] = outcomes[3][root_credit.JUDGED]
    assert "sheet" in again and len(again["versions"]) == 3 and judge.asked.count(judging.QUESTIONS_ROLE) == 2
    assert _summary(outcomes)["judging"]["latest_failed"] is None


def test_a_root_with_no_measure_held_by_the_judge_reads_no_file_and_asks_no_judge(root):
    judge = Judge()
    root.run([_naming(measures=(GIVEN,), judge=None), _carry_out(_writes(FIRST)), _carry_out("ls")], judge)
    outcomes = root.outcomes()

    assert judge.asked == []
    assert all(root_credit.JUDGED not in outcome for outcome in outcomes)
    assert not [event for event in root.events("tool_call") if event["tool"] == "read_text"]
    assert "judging" in _summary(outcomes) and _summary(outcomes)["judging"] is None


# -- the first step's examples -----------------------------------------------------------------------------------------


def test_the_first_steps_examples_include_one_whose_measure_quotes_what_is_asked_and_not_how_it_is_scored():
    examples = root_words.NAMING_EXAMPLES
    for example in examples:
        # Code takes each example's naming from its own statement as written, as it takes a naming of the root's.
        naming = {"measures": example["measures"], **({"judge": example["judge"]} if "judge" in example else {})}
        context = _GoContext(internal_summary({"task": example["statement"]}, []), {}, None, {}, 0.0)
        taken = root_admit._admit_name_measures(naming, context)
        assert taken["measures"] == example["measures"] and taken.get("judge") == example.get("judge")
        assert all(json.dumps(measure, ensure_ascii=False) in root_words.INSTRUCTIONS for measure in example["measures"])

    # One example's statement says nothing of how the work is scored (its judge is read from it): a measure of content
    # held by that judge quotes the words that ask for it, beside a measure of the form that is not held.
    inferred = [example for example in examples if example.get("judge", {}).get("said") == root_words.JUDGE_SAID[1]]
    assert any(
        any(root_credit.held_by_judge(measure) for measure in example["measures"])
        and any(not root_credit.held_by_judge(measure) for measure in example["measures"])
        for example in inferred
    )
    # And one whose statement says how the work is judged, its measures held by no judge.
    assert any(example not in inferred and not any(map(root_credit.held_by_judge, example["measures"])) for example in examples)
