"""Behaviour of the judge the root names, and of a measure whose truth is with that judge.

The root names the judge in name_measures beside its measures: who or what will score the work and against what, the
file it reads, and the words of the statement that say how the work is scored or that the judge is read from, which
code finds in the statement or refuses the naming for, as it does a measure's; sussing credit pays for it as a part
found. A measure marked held by the judge is a share from 0 to 1 of what the judge would count: an enter for it is
refused, saying why. At the end of each go the root's code reads the judge's file through the library's file tool, and
when it holds content the stand-in judge was not last asked about, that judge reads it (``episode_support.judging``):
its reading is a row on each measure held by the judge, between the share of the file's statements backed by words
a command of the run printed and the share backed or said by an answer written blind. A yes whose quoted words no
command printed backs nothing; a backing passage printed later raises the low end once the file is judged again; an
ask that cannot be used leaves the go as it was, and the same content is not asked about again. A root that holds no
measure held by the judge reads no file and asks no judge.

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
from gpal.episodic_workflow.root.messages.internal_summary import internal_summary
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


FIRST = {"Mill": "heron", "Reed": "coot", "Long": "swan"}
PIECES = ["Mill pond: heron", "Reed pond: coot", "Long pond: swan"]
# A file the task provides: what reading it prints, the root never typed.
NOTES = "Mill pond survey: heron seen twice in May\n"


class Judge:
    """Answers the stand-in judge's asks by their role: the blind answers, the statements of the file, whether a blind
    answer says each, and whether a passage backs each, quoting ``backs[piece]`` words of its first passage. ``fails``
    says, by role, how many of its first asks are answered with what cannot be used."""

    def __init__(self, said=("Reed pond: coot",), backs=None, fails=None):
        self.said, self.backs, self.fails = set(said), dict(backs or {}), dict(fails or {})
        self.asked: list[str] = []
        self.shown: list[str] = []

    def reply(self, role, text):
        self.asked.append(role)
        self.shown.append(text)
        if self.fails.get(role):
            self.fails[role] -= 1
            return {"nothing": True}
        if role == judging.BLIND_ROLE:
            return {"answers": [json.dumps(FIRST), json.dumps({"Mill": "duck"}), json.dumps({"Reed": "coot"})]}
        if role == judging.PIECES_ROLE:
            return {"pieces": list(PIECES)}
        numbered = dict((int(number), piece) for number, piece in re.findall(r"^(\d+)\. (.+)$", text, re.MULTILINE))
        if role == judging.SAID_ROLE:
            return {"answers": [{"piece": number, "answer": "yes" if piece in self.said else "no"} for number, piece in numbered.items()]}
        answers = []
        for number, piece in numbered.items():
            words = self.backs.get(piece)
            answers.append({"piece": number, "answer": "yes", "passage": 1, "words": words} if words else {"piece": number, "answer": "no"})
        return {"answers": answers}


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


def test_the_file_is_judged_after_a_go_that_changed_it_and_not_again_for_the_same_content(root):
    judge = Judge()
    root.run([_naming(), _carry_out(_writes(FIRST)), _carry_out("ls"), _carry_out(_writes(FIRST))], judge)
    outcomes = root.outcomes()

    # No file at the naming: nothing to judge. The go that wrote it is judged; the go that left it as it was, and the
    # one that wrote the same content again, ask nothing.
    assert [root_credit.JUDGED in outcome for outcome in outcomes] == [False, True, False, False]
    [reading] = outcomes[1][root_credit.JUDGED]
    assert reading["file"] == "birds.json" and "sheet" in reading and reading["blind"]
    assert judge.asked.count(judging.BLIND_ROLE) == 1 and judge.asked.count(judging.PIECES_ROLE) == 1
    # Its row stands on the measure held by the judge, between its low and high ends; the form measure has none.
    [row] = reading["rows"]
    assert row["measure"] == COUNTED["name"] and row["lower"] <= row["value"] <= row["upper"]
    summary = _summary(outcomes)
    assert [each["measure"] for each in summary["rows"]] == [COUNTED["name"]]
    assert summary["sheets"][COUNTED["name"]]["established"]["value"] > 0.0
    # The file read through the library's file tool, at the end of every go once the judge was named.
    reads = [event for event in root.events("tool_call") if event["tool"] == "read_text"]
    assert {event["go"] for event in reads} == {1, 2, 3, 4}


def test_a_yes_whose_words_no_command_printed_backs_nothing_and_a_passage_printed_later_raises_the_low_end(root):
    (root.working / "notes.txt").write_text(NOTES, encoding="utf-8")
    # The judge says the heron is backed, quoting words that stand in the notes; and the coot backed by words that
    # stand nowhere a command printed.
    judge = Judge(backs={"Mill pond: heron": "heron seen twice", "Reed pond: coot": "coot nesting"})
    root.run(
        [
            _naming(),
            _carry_out(_writes(FIRST)),
            _carry_out("cat notes.txt"),
            _carry_out(_writes({**FIRST, "Long": "mute swan"})),
        ],
        judge,
    )
    outcomes = root.outcomes()
    before = outcomes[1][root_credit.JUDGED][0]["sheet"]
    after = outcomes[3][root_credit.JUDGED][0]["sheet"]

    # Before the notes were printed no passage shares a word with any statement, so none is backed.
    assert before["measured"]["backed"] == 0 and before["lower"] == 0.0
    # After, the heron is backed by the words the notes printed; the coot's words were printed by no command.
    backed = {piece["piece"]: piece for piece in after["pieces"]}
    assert backed["Mill pond: heron"]["backed_by"]["words"] == "heron seen twice"
    assert "backed_by" not in backed["Reed pond: coot"]
    assert after["measured"]["backed"] == 1 and after["lower"] > before["lower"]
    assert _established(outcomes, 4) > _established(outcomes, 2)
    # Only the latest reading's row stands: the file is judged as it is now.
    assert [row["go"] for row in _summary(outcomes)["rows"]] == [4]


def test_the_root_is_shown_where_the_measure_stands_and_the_statements_neither_backs(root):
    judge = Judge(said=())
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
    assert judged["read_at_go"] == 2 and judged["low_end"] == judged["high_end"] == 0.0
    assert judged["neither_backed_nor_said_blind"] == PIECES
    assert root_credit.JUDGED not in standing["sheets"][GIVEN["name"]]
    # What the judge asks is shown nothing of what the root reasons: the blind answers see the statement and the judge.
    blind_text = judge.shown[judge.asked.index(judging.BLIND_ROLE)]
    assert TASK in blind_text and "WHERE YOU STAND" not in blind_text


def test_an_ask_that_cannot_be_used_leaves_the_go_whole_and_the_content_is_judged_when_it_next_changes(root):
    judge = Judge(fails={judging.PIECES_ROLE: 1})
    root.run([_naming(), _carry_out(_writes(FIRST)), _carry_out("ls"), _carry_out(_writes({**FIRST, "Reed": "grebe"}))], judge)
    outcomes = root.outcomes()

    # The go is the carried-out command it chose, whole, with the reading that could not be made beside it.
    assert outcomes[1]["choice"] == "carry_out" and outcomes[1]["exit_code"] == 0 and "nothing_done" not in outcomes[1]
    [reading] = outcomes[1][root_credit.JUDGED]
    assert "failed" in reading and "rows" not in reading and reading["blind"]
    # The same content is not asked about again; no row stands.
    assert root_credit.JUDGED not in outcomes[2]
    assert _summary(outcomes[:3])["rows"] == []
    assert _summary(outcomes[:3])["judging"]["latest_failed"]["go"] == 2
    # Once the file holds other content it is judged again, with the answers written blind kept from before.
    [again] = outcomes[3][root_credit.JUDGED]
    assert "sheet" in again and "blind" not in again and judge.asked.count(judging.BLIND_ROLE) == 1
    assert _summary(outcomes)["judging"]["latest_failed"] is None


def test_a_root_with_no_measure_held_by_the_judge_reads_no_file_and_asks_no_judge(root):
    judge = Judge()
    root.run([_naming(measures=(GIVEN,), judge=None), _carry_out(_writes(FIRST)), _carry_out("ls")], judge)
    outcomes = root.outcomes()

    assert judge.asked == []
    assert all(root_credit.JUDGED not in outcome for outcome in outcomes)
    assert not [event for event in root.events("tool_call") if event["tool"] == "read_text"]
    assert "judging" in _summary(outcomes) and _summary(outcomes)["judging"] is None
