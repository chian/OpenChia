"""The designing Episode's replay of the recorded real runs of the folder it designs, under other stop-rule settings.

The folder is a small real Episode whose rule expects, of the next go, everything gained since the start plus
"hoped", divided by the goes made plus one, and stops below "stop_below"; its credit follows a list of credits, go by
go. Runs are given as a parent is handed them, and two are read from records the real runner wrote: one the folder
ran to its own stop as a root, and one a parent commissioned with a time, which the runner ended. No model is asked.

The contracts: settings that end a gaining run before its last gain lose credit on it, and settings that end it at or
after its last gain keep all of it; a run that earned nothing shows nothing, whatever the settings; with two runs the
text holds a line for each, and settings that suit one and not the other are said so; a run cut off by the time it
was given is said so, and the cut is not taken for the rule's stop; the same settings and runs give the same result;
the runs of a record are read with how each ended, and only the runs of the code replayed are taken.
"""

from __future__ import annotations

import asyncio
import json
import textwrap
from pathlib import Path
from types import SimpleNamespace

import pytest

from episode_runtime.folder_runner import RECORD, recorded_runs, run_tree
from gpal.episodic_workflow.episode_support.report_reading import PASS_IN
from gpal.episodic_workflow.episode_support.version_tree import read_tree, save
from gpal.episodic_workflow.root.design_child import task_replay
from gpal.episodic_workflow.root.design_child.task_replay import (
    ENDED_WORDS,
    HEADING,
    REPLAYED,
    GOES_ON,
    KEEPS,
    LOSES,
    OWN_STOP,
    SHOWED_NOTHING,
    TIME_GIVEN,
    replay_runs,
    runs_in_record,
    same_code,
)
from gpal.episodic_workflow.root.design_child.versions import standing
from method_loop.episode_folder import SETTINGS_FILE
from tests.gpal.test_design_child import DESIGN_CHILD_FOLDER, NAME, _message, _write
from tests.gpal.test_design_child_real_go import ERRORS, FIXED, PASSED, DesignService
from tests.gpal.test_design_child_tries import SOUND

OWN = {"hoped": 1.5, "stop_below": 0.35}

PARTS = {
    "goal.py": """
        GOAL = "A built Episode."
        RESULT = "What it found."
    """,
    "task.py": """
        import asyncio

        async def go(summary, tools, children):
            await asyncio.sleep({pause})
            return {{"found": len(summary["outcomes"])}}
    """,
    "credit.py": """
        MEANING = "The credit a list gives, go by go."
        CREDITS = {credits!r}

        def credit(summary):
            return CREDITS[min(len(summary["outcomes"]), len(CREDITS) - 1)]
    """,
    "yield_estimator.py": """
        FORMULA = "expected_next_gain = (gained since the start + hoped) / (goes + 1); stop below stop_below."
        SETTINGS = {settings!r}

        def fit(record, settings):
            gained = record[-1]["credit_after"] - record[0]["credit_before"]
            expected = (gained + settings["hoped"]) / (len(record) + 1)
            return {{"fitted": True, "expected_next_gain": expected, "upper": expected}}

        def should_stop(fit_result, settings):
            return fit_result["expected_next_gain"] < settings["stop_below"]
    """,
    "messages/read_from_parent.py": """
        ACCEPTS = {"number": "a number"}
        REQUIRED = ()

        def read_from_parent(message):
            return dict(message["given"])
    """,
    "messages/internal_summary.py": """
        def internal_summary(given, outcomes):
            return {"given": given, "outcomes": outcomes}
    """,
    "messages/final_to_parent.py": """
        OFFERS = {"count": "how many goes it made"}

        def final_to_parent(summary, asked):
            return {"found": {piece: len(summary["outcomes"]) for piece in asked}, "not_settled": {}, "needs": []}
    """,
    "episode.py": "TOOLS = {}\n",
}
FILLED = ("task.py", "credit.py", "yield_estimator.py")
MESSAGE = {"settle": "a test question", "for": "a test", "asked": ["count"], "given": {"number": 1}}

# A parent that commissions the folder, under the name "built", with a time, once, and is then ended by its own rule.
PARENT = {
    "goal.py": PARTS["goal.py"],
    "task.py": """
        async def go(summary, tools, children):
            return {{"commission": [{{"child": "built", "request": {{}}, "seconds": {seconds}}}]}}
    """,
    "credit.py": """
        MEANING = "How many goes it made."

        def credit(summary):
            return float(len(summary["outcomes"]))
    """,
    "yield_estimator.py": """
        FORMULA = "stop after the first go."
        SETTINGS = {}

        def fit(record, settings):
            return {"fitted": True, "expected_next_gain": 0.0, "upper": 0.0}

        def should_stop(fit_result, settings):
            return True
    """,
    "messages/read_from_parent.py": """
        ACCEPTS = {}
        REQUIRED = ()

        def read_from_parent(message):
            return {}
    """,
    "messages/internal_summary.py": PARTS["messages/internal_summary.py"],
    "messages/final_to_parent.py": """
        OFFERS = {"done": "how many goes it made"}

        def final_to_parent(summary, asked):
            return {"found": {piece: len(summary["outcomes"]) for piece in asked}, "not_settled": {}, "needs": []}
    """,
    "messages/msg_to_child.py": f"""
        def msg_to_child(child, summary, request):
            return {MESSAGE!r}
    """,
    "messages/read_from_child.py": """
        def read_from_child(child, report, summary, goes):
            return {"goes": len(goes)}
    """,
    "episode.py": "TOOLS = {}\n",
}


def write(at: Path, parts=PARTS, formatted=FILLED, **filled) -> Path:
    for file, source in parts.items():
        target = at / file
        target.parent.mkdir(parents=True, exist_ok=True)
        text = textwrap.dedent(source).lstrip()
        target.write_text(text.format(**filled) if file in formatted else text, encoding="utf-8")
    return at


def folder_at(at: Path, credits=(0.0, 1.0), settings=OWN, pause=0.0) -> Path:
    return write(at, credits=list(credits), settings=dict(settings), pause=pause)


def run(label, credits, ended_by=OWN_STOP, settings=OWN, seconds=10.0):
    """A recorded run as a parent is handed its goes: credit from ``credits``, each go taking ``seconds``."""

    goes = [
        {"go": number, "outcome": {}, "calls": [], "seconds": seconds, "credit_before": before, "credit_after": after, "fit": None, "stop": None}
        for number, (before, after) in enumerate(zip(credits, credits[1:]), start=1)
    ]
    return {"label": label, "goes": goes, "settings": dict(settings), "ended_by": ended_by}


def only(result):
    [one] = result["runs"]
    return one


# Credit comes in goes 1 and 2 and not after: the last gain is go 2. Under the rule, what the next go is expected to
# add after goes 1 to 5 is 1.25, 1.5, 1.125, 0.9, 0.75.
GAINING = [0.0, 1.0, 3.0, 3.0, 3.0, 3.0]


def test_settings_that_end_a_gaining_run_before_its_last_gain_lose_credit_on_it_and_at_or_after_it_keep_all_of_it(tmp_path):
    folder = folder_at(tmp_path / "built")
    runs = [run("the run", GAINING)]

    early = only(replay_runs(folder, runs, {"stop_below": 1.3}))
    late = only(replay_runs(folder, runs, {"stop_below": 1.2}))

    assert early["stopped_at"] < early["last_gain"] <= late["stopped_at"]
    assert early["said"] == LOSES and 0.0 < early["kept"] < 1.0
    assert late["said"] == KEEPS and late["kept"] == 1.0
    # A stop sooner saves more of the run's time; neither is weighed against the other.
    assert early["time_saved"] > late["time_saved"] > 0.0


def test_a_run_that_earned_nothing_shows_nothing_and_no_settings_come_out_better_on_it(tmp_path):
    folder = folder_at(tmp_path / "built")
    runs = [run("the empty run", [0.0, 0.0, 0.0, 0.0])]

    replayed = [replay_runs(folder, runs, {"stop_below": below}) for below in (0.1, 0.5, 0.8, 5.0)]

    stops = {only(result)["stopped_at"] for result in replayed}
    assert len(stops) > 1  # the settings do end it at different goes
    for result in replayed:
        one = only(result)
        assert one["said"] == SHOWED_NOTHING and not one["earned"]
        assert one["kept"] is None and one["time_saved"] is None
        assert result["summary"]["earned"] == 0
    # Apart from where each would end it, every result says the same of the run: none is better than another.
    seen = [{part: value for part, value in only(result).items() if part != "stopped_at"} for result in replayed]
    assert all(each == seen[0] for each in seen)
    assert all(result["summary"] == replayed[0]["summary"] for result in replayed)


# Credit comes all in the first go: the last gain is go 1. Under the rule: 3.25, 2.17, 1.625, 1.3, 1.08.
EARLY_GAIN = [0.0, 5.0, 5.0, 5.0, 5.0, 5.0]
# Credit comes in every go: the last gain is go 5. Under the rule: 1.25, 1.17, 1.125, 1.1, 1.08.
STEADY_GAIN = [0.0, 1.0, 2.0, 3.0, 4.0, 5.0]


def test_with_two_recorded_runs_the_text_holds_a_line_for_each_and_settings_that_suit_one_and_not_the_other_are_said_so(tmp_path):
    folder = folder_at(tmp_path / "built")
    runs = [run("the quick run", EARLY_GAIN), run("the steady run", STEADY_GAIN)]

    mixed = replay_runs(folder, runs, {"stop_below": 2.5})
    neither = replay_runs(folder, runs, {"stop_below": 1.0})

    for result in (mixed, neither):
        lines = [line for line in result["text"].splitlines() if line.startswith("- ")]
        assert [[run["label"] in line for run in runs] for line in lines] == [[True, False], [False, True]]
    quick, steady = mixed["runs"]
    assert quick["said"] == KEEPS and steady["said"] == LOSES and mixed["summary"]["mixed"] is True
    assert all(run["label"] in mixed["summary"]["line"] for run in runs)
    # Settings that end neither run within its goes suit both alike: nothing is said of one against the other.
    assert {each["said"] for each in neither["runs"]} == {GOES_ON} and neither["summary"]["mixed"] is False
    assert not any(run["label"] in neither["summary"]["line"] for run in runs)


RISING = [0.0, 2.0, 4.0, 6.0]


def test_a_run_ended_by_the_time_it_was_given_is_said_to_be_cut_off_and_the_cut_is_not_taken_for_the_rules_stop(tmp_path):
    folder = folder_at(tmp_path / "built")
    cut, stopped = run("the cut run", RISING, ended_by=TIME_GIVEN), run("the stopped run", RISING, ended_by=OWN_STOP)

    result = replay_runs(folder, [cut, stopped], {})
    as_cut, as_stopped = result["runs"]
    lines = [line for line in result["text"].splitlines() if line.startswith("- ")]

    last = cut["goes"][-1]["go"]
    assert ENDED_WORDS[TIME_GIVEN].format(last=last) in lines[0] and ENDED_WORDS[OWN_STOP].format(last=last) in lines[1]
    # The rule does not stop the rising run within its goes; that the record ends at the cut is not a stop.
    assert as_cut["stopped_at"] is None and as_cut["said"] == GOES_ON and as_cut["kept"] is None and as_cut["time_saved"] is None
    assert lines[0] != lines[1].replace("the stopped run", "the cut run")


def test_the_same_settings_and_runs_give_the_same_result_again(tmp_path):
    folder = folder_at(tmp_path / "built")
    runs = [run("the quick run", EARLY_GAIN), run("the empty run", [0.0, 0.0, 0.0]), run("the cut run", RISING, ended_by=TIME_GIVEN)]

    first, again = replay_runs(folder, runs, {"stop_below": 2.5}), replay_runs(folder, runs, {"stop_below": 2.5})
    other = replay_runs(folder, runs, {"stop_below": 1.2})

    assert first == again
    # The evidence is for the settings it was made with: the same code, other settings, another key.
    assert first["label"]["code"] == other["label"]["code"] and first["label"]["settings"] != other["label"]["settings"]
    assert first["evidence"]["key"] != other["evidence"]["key"] and first["evidence"]["key"] == again["evidence"]["key"]


def test_settings_the_rule_does_not_hold_are_refused_and_nothing_is_replayed(tmp_path):
    folder = folder_at(tmp_path / "built")

    refused = replay_runs(folder, [run("the run", GAINING)], {"stop_under": 1.0})

    assert refused["refused"] and "stop_under" in refused["refused"] and "runs" not in refused


# -- runs read from records the real runner wrote ------------------------------------------------------------------


def test_the_runs_of_a_record_are_read_with_how_each_ended_and_only_the_runs_of_the_code_replayed(tmp_path):
    # The folder run as a root to its own stop: credit comes in the first two goes.
    own = folder_at(tmp_path / "own" / "built", credits=GAINING, settings={"hoped": 1.5, "stop_below": 1.2})
    asyncio.run(run_tree(own, MESSAGE, record_dir=tmp_path / "own_record", supplies={}))
    # The folder commissioned by a parent with a time: its credit keeps coming, so only the time ends it.
    parent = write(tmp_path / "parent", PARENT, ("task.py",), seconds=0.05)
    commissioned = folder_at(parent / "built", credits=[float(step) for step in range(200)], pause=0.02)
    asyncio.run(run_tree(parent, {"settle": "s", "for": "f", "asked": ["done"], "given": {}}, record_dir=tmp_path / "timed_record", supplies={}))

    # Each folder's tree: the version that ran, by which runs_of ties a run to it.
    own_version, commissioned_version = save(own, None, "as it ran", "a test")["version"], save(commissioned, None, "as it ran", "a test")["version"]
    [stopped] = runs_in_record(tmp_path / "own_record" / RECORD, read_tree(own), {own_version})
    [timed] = runs_in_record(tmp_path / "timed_record" / RECORD, read_tree(commissioned), {commissioned_version})
    assert runs_in_record(tmp_path / "own_record" / RECORD, read_tree(commissioned), {commissioned_version}) == []

    assert stopped["ended_by"] == OWN_STOP and stopped["settings"] == {"hoped": 1.5, "stop_below": 1.2}
    assert timed["ended_by"] == TIME_GIVEN and "go 1" in timed["label"] and "parent" in timed["label"]
    # Replayed under the settings it ran under, the run its rule ended is ended where it was: the rule is unchanged.
    as_stopped = only(replay_runs(own, [stopped], {}))
    assert as_stopped["rule_changed"] is False and as_stopped["stopped_at"] == stopped["goes"][-1]["go"]
    # The run the time ended is not stopped by its rule within its goes.
    assert only(replay_runs(commissioned, [timed], {}))["stopped_at"] is None


def test_the_runs_a_replay_can_be_made_on_are_those_of_versions_that_differ_only_in_their_settings_file():
    nodes = [
        {"number": 1, "files": {"task.py": "t1", "yield_estimator.py": "y1"}},
        {"number": 2, "files": {"task.py": "t1", "yield_estimator.py": "y1", SETTINGS_FILE: "s1"}},
        {"number": 3, "files": {"task.py": "t2", "yield_estimator.py": "y1", SETTINGS_FILE: "s1"}},
    ]

    assert same_code(nodes, 2) == {1, 2} and same_code(nodes, 3) == {3} and same_code(nodes, 9) == set()


@pytest.mark.parametrize("ended_by", [None, TIME_GIVEN])
def test_a_run_its_own_rule_did_not_end_is_never_said_to_have_been_ended_by_it(tmp_path, ended_by):
    folder = folder_at(tmp_path / "built")

    one = only(replay_runs(folder, [run("the run", RISING, ended_by=ended_by)], {}))

    assert one["rule_changed"] is False and one["ran_stops_at"] is None
    assert task_replay.ENDED_WORDS[OWN_STOP].format(last=one["last"]) not in task_replay.run_line(one)


# -- the step, wired into the designing Episode and made through the real runner ------------------------------------

REPLAY = {"choice": "replay", "settings": {"score_resolution": 5.0}}


@pytest.fixture(scope="module")
def replayed(tmp_path_factory):
    """SOUND written and its estimator fixed (code makes a real go of it), then a replay, then reads; run with
    run_tree, so the run's record is written as it goes and the replay finds the real go in it."""

    base = tmp_path_factory.mktemp("replayed")
    (base / "working" / "tok").mkdir(parents=True)
    (base / "working" / "tok" / "errors.txt").write_text("\n".join(ERRORS) + "\n", encoding="utf-8")
    choices = [_write(file, text) for file, text in SOUND.items()] + [FIXED, REPLAY]
    service = DesignService(base / "designs" / NAME, choices)
    record_dir = base / "record"
    supplies = {"model_transport": service, "settings": {}, "terminal": {"backend": "local", "cwd": str(base / "working")}, "state_dir": str(record_dir / "state")}
    asyncio.run(run_tree(DESIGN_CHILD_FOLDER, _message(base / "designs", **{PASS_IN: PASSED}), record_dir=record_dir, supplies=supplies))
    runs = recorded_runs(record_dir / RECORD)
    design = next(run for run in runs if run.parent_run is None)
    return SimpleNamespace(design=design, runs=runs, views=service.chooser_saw, folder=base / "designs" / NAME)


def _replay_go(replayed):
    return next(go for go in replayed.design.goes if go["outcome"].get("did") == "replay")


def test_a_replay_go_replays_the_real_runs_of_its_versions_code_from_the_runs_own_record(replayed):
    go = _replay_go(replayed)
    outcome = go["outcome"]
    built = [run for run in replayed.runs if run.parent_run == replayed.design.run]
    assert built, "code made a real go of the folder before the replay"
    assert outcome["text"].startswith(HEADING) and outcome[REPLAYED] is not None
    # One line a run: each run of the folder's code the record holds, and nothing else.
    lines = [line for line in outcome["text"].splitlines() if line.startswith("- ")]
    assert len(lines) == len(outcome[REPLAYED]["runs"]) >= 1
    assert outcome[REPLAYED]["changes"] == REPLAY["settings"] and outcome[REPLAYED]["settings"]["score_resolution"] == 5.0


def test_a_replay_adds_no_credit_and_its_evidence_stands_on_the_version_it_worked_on_where_no_score_reads_it(replayed):
    go = _replay_go(replayed)
    outcome = go["outcome"]
    assert go["credit_after"] == go["credit_before"]
    on = outcome["on_version"]
    stored = {node["number"]: node for node in read_tree(replayed.folder)}[on]["evidence"]
    assert outcome[REPLAYED] in stored
    node = {node["number"]: node for node in read_tree(replayed.folder)}[on]
    without = {**node, "evidence": [entry for entry in node["evidence"] if entry.get("kind") != "replay"]}
    assert standing(node, {"settle": "s", "needs": []})["score"] == standing(without, {"settle": "s", "needs": []})["score"]


def test_the_go_after_a_replay_is_shown_its_text_and_the_replay_in_what_was_tried(replayed):
    go = _replay_go(replayed)
    outcome = go["outcome"]
    # One view a go, the first go's first: the view at the go after the replay.
    assert len(replayed.views) == len(replayed.design.goes)
    after = replayed.views[go["go"]]
    assert outcome["text"] in after
    settings = json.dumps(REPLAY["settings"], sort_keys=True)
    [tried] = [line for line in after.splitlines() if line.startswith(f"- replay under {settings}: once")]
    assert outcome["came"] in tried and "added" not in tried
