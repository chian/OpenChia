"""How the designing Episode judges the versions of the folder it designs, and the block its model is shown of them.

A version is judged on its own evidence: what the tests, checks and graders made of it and what a real run of that
very version showed. The ranking must never put a version nobody ran above one that ran and held up, whatever their
scores, and must otherwise follow the score. The block must say which version the Episode works from, which is best
and what was tried from where it stands, and must say "not run" of a version never run. The versions and evidence
here are made with the library's store from outcomes shaped as the designing Episode's goes make them.
"""

from __future__ import annotations

import asyncio
import re
import shutil
from pathlib import Path

import copy

from gpal.episodic_workflow.episode_support.folder_tests import TESTS
from gpal.episodic_workflow.episode_support.outcome_words import NOT_LOOKED
from gpal.episodic_workflow.episode_support.version_tree import (
    attach_evidence,
    check_out_version,
    files_of,
    read_tree,
    save_version,
    version_files_of,
)
from gpal.episodic_workflow.root.design_child.messages.final_to_parent import HEAVY
from gpal.episodic_workflow.root.design_child.versions import (
    BEST,
    NO_SUCH_VERSION,
    REAL_GO,
    TRY,
    VERSION,
    VERSIONS,
    VERSIONS_AT_START,
    WORKING,
    WORKING_AT_START,
    best_version,
    block,
    evidence_of,
    ranked,
    standing,
    standings,
)
from tests.gpal.test_design_child import ALL_MET, TINY, Designing, _write, design, designing  # noqa: F401
from tests.gpal.test_design_child_tries import SOUND, Children, _good_run, _try

REPO = Path(__file__).resolve().parents[2]
EXAMPLE_CHILD = REPO / "tests" / "episode_runtime" / "episode_folder_example" / "parent" / "child"
GIVEN = {"settle": "the square root of a number", "needs": [], "known": "nothing yet", "directory": "", "name": "square_root"}
HEAVY_TEST = next(name for name, test in TESTS.items() if test["worth"] >= HEAVY and test["level"] == "scripted")


def _changed(criteria: float, failing: bool = False) -> dict:
    """The outcome of a write whose tests gave ``criteria`` as the criteria share, with a heavy test failing or not."""

    share = 0.5 if failing else 1.0
    results = {HEAVY_TEST: {"level": "scripted", "made": True, "kept": False, "share": share, "by_file": {"task.py": "it failed here"}}}
    return {
        "did": "write",
        "file": "task.py",
        "tests": {"levels": {"static": 1.0, "scripted": share, "criteria": criteria}, "results": results},
        "checks": {"folder_loads": {"passed": True, "seen": {}, "reason": ""}},
        "sheets": {},
        "measured": None,
    }


def _tried(goes: int = 3) -> dict:
    """The outcome of a try whose real run made ``goes`` goes, ended by its own stop, with no real test failing."""

    taken = {"results": {}, "by_file": {}, "levels": {"real": 1.0}, "not_made": {}, "goes": goes, "seconds": 2.0, "ended_by": "yield_stop"}
    return {"did": "try", "bound": {"seconds": 240.0}, "why": "to see its goes learn", "commission": [], "commissioned": [{"child": "square_root", "request": {}, "taken": taken}]}


class Tree:
    """A folder with a tree beside it, changed one line at a time, each version given the evidence of outcomes."""

    def __init__(self, tmp_path: Path) -> None:
        self.folder = tmp_path / "children" / "square_root"
        shutil.copytree(EXAMPLE_CHILD, self.folder, ignore=shutil.ignore_patterns("__pycache__"))
        self.count = 0

    def version(self, made_from, *outcomes) -> int:
        if made_from is not None:
            asyncio.run(check_out_version(str(self.folder), made_from))
        self.count += 1
        task = self.folder / "task.py"
        task.write_text(task.read_text(encoding="utf-8") + f"\n# change {self.count}\n", encoding="utf-8")
        number = asyncio.run(save_version(str(self.folder), made_from, f"change {self.count}", "a test"))["version"]
        for outcome in outcomes:
            for evidence in evidence_of(outcome, None):
                asyncio.run(attach_evidence(str(self.folder), number, evidence))
        return number

    def nodes(self) -> list[dict]:
        return read_tree(self.folder)


def test_a_version_never_run_is_not_ranked_above_one_that_ran_and_worked_whatever_their_scores(tmp_path):
    tree = Tree(tmp_path)
    ran = tree.version(None, _changed(criteria=0.0), _tried())
    unrun = tree.version(ran, _changed(criteria=1.0))
    nodes = tree.nodes()
    by_number = {node["number"]: node for node in nodes}

    ran_stands, unrun_stands = standing(by_number[ran], GIVEN), standing(by_number[unrun], GIVEN)
    assert ran_stands["ready"] and not unrun_stands["ran"]
    assert unrun_stands["score"] > ran_stands["score"]
    assert best_version(nodes, GIVEN) == ran
    assert ranked(nodes, GIVEN) == [ran, unrun]


def test_among_versions_that_ran_and_worked_the_higher_score_is_best(tmp_path):
    tree = Tree(tmp_path)
    lower = tree.version(None, _changed(criteria=0.2), _tried())
    higher = tree.version(lower, _changed(criteria=0.9), _tried())
    nodes = tree.nodes()
    by_number = {node["number"]: node for node in nodes}

    assert standing(by_number[higher], GIVEN)["score"] > standing(by_number[lower], GIVEN)["score"]
    assert all(standing(node, GIVEN)["ready"] for node in nodes)
    assert best_version(nodes, GIVEN) == higher


def test_with_no_version_run_the_higher_score_is_best(tmp_path):
    tree = Tree(tmp_path)
    higher = tree.version(None, _changed(criteria=0.9))
    lower = tree.version(higher, _changed(criteria=0.2))
    nodes = tree.nodes()
    by_number = {node["number"]: node for node in nodes}

    assert standing(by_number[higher], GIVEN)["score"] > standing(by_number[lower], GIVEN)["score"]
    assert not any(standing(node, GIVEN)["ran"] for node in nodes)
    assert best_version(nodes, GIVEN) == higher


def test_a_version_that_ran_with_a_heavy_test_failing_is_not_ready_but_ranks_above_one_never_run(tmp_path):
    tree = Tree(tmp_path)
    failing = tree.version(None, _changed(criteria=0.0, failing=True), _tried())
    unrun = tree.version(failing, _changed(criteria=1.0))
    nodes = tree.nodes()
    by_number = {node["number"]: node for node in nodes}

    assert standing(by_number[failing], GIVEN)["ran"] and not standing(by_number[failing], GIVEN)["ready"]
    assert standing(by_number[unrun], GIVEN)["score"] > standing(by_number[failing], GIVEN)["score"]
    # Its real run did not fail, though a heavy test of it did: a version seen running stands above one nobody ran.
    assert best_version(nodes, GIVEN) == failing and ranked(nodes, GIVEN) == [failing, unrun]


def _run_failed() -> dict:
    """The outcome of a try whose real run failed outright: the runner refused the folder's stop rule."""

    failed = "square_root failed: its yield_estimator gave no upper, which a run requires"
    return {"did": "try", "bound": {"seconds": 240.0}, "why": "to see its goes learn", "commission": [], "commissioned": [{"child": "square_root", "request": {}, "failed": failed}]}


HEAVY_REAL = next(name for name, test in TESTS.items() if test["worth"] >= HEAVY and test["level"] == "real")


def _ran_lower() -> dict:
    """The outcome of a longer try that ran and read lower than the first: a heavy real test failing, so its version
    is not ready."""

    results = {HEAVY_REAL: {"level": "real", "made": True, "kept": False, "share": 0.0, "by_file": {"task.py": "it failed here"}}}
    taken = {"results": results, "by_file": {}, "levels": {"real": 0.1}, "not_made": {}, "goes": 9, "seconds": 200.0, "ended_by": "time_given"}
    return {"did": "try", "bound": {"seconds": 240.0}, "why": "to see its goes learn", "commission": [], "commissioned": [{"child": "square_root", "request": {}, "taken": taken}]}


def test_a_version_whose_run_failed_is_never_the_best_while_another_version_ran_without_failing(tmp_path):
    # The recorded case: version 8's real run failed outright; version 9 ran, and a longer try of 9 then read lower
    # than its first go. Version 8 was handed on.
    tree = Tree(tmp_path)
    failed = tree.version(None, _changed(criteria=1.0), _run_failed())
    ran = tree.version(failed, _changed(criteria=0.0), _tried(goes=1), _ran_lower())
    never = tree.version(ran, _changed(criteria=1.0))
    nodes = tree.nodes()
    stood = {node["number"]: standing(node, GIVEN) for node in nodes}

    assert stood[failed]["ran"] and not stood[failed]["ran_well"] and stood[ran]["ran_well"] and not stood[never]["ran"]
    assert not any(stood[number]["ready"] for number in stood)
    assert stood[failed]["score"] > stood[ran]["score"]
    assert best_version(nodes, GIVEN) == ran
    # Never run stands above run and failed; run and failed is last, whatever its score.
    assert ranked(nodes, GIVEN) == [ran, never, failed]
    assert best_version([node for node in nodes if node["number"] != ran], GIVEN) == never


class _Checked(Tree):
    """A tree whose versions are judged on made-up inputs named per version."""

    def judged(self, made_from, criteria: float, made_up: dict) -> int:
        number = self.version(made_from)
        for evidence in evidence_of(_changed(criteria), made_up):
            asyncio.run(attach_evidence(str(self.folder), number, evidence))
        return number


def test_once_a_check_is_made_a_version_checked_on_older_inputs_ranks_below_one_checked_on_them_whatever_its_score(tmp_path):
    older_inputs, latest_inputs = {"asked": ["errors"], "given": {"n": 1}}, {"asked": ["errors"], "given": {"n": 2}}
    tree = _Checked(tmp_path)
    older = tree.judged(None, 0.9, older_inputs)
    latest = tree.judged(older, 0.2, latest_inputs)
    nodes = tree.nodes()
    by_number = {node["number"]: node for node in nodes}

    assert standing(by_number[older], GIVEN)["score"] > standing(by_number[latest], GIVEN)["score"]
    assert best_version(nodes, GIVEN) == older
    assert best_version(nodes, GIVEN, made_up=latest_inputs) == latest
    assert best_version(nodes, GIVEN, made_up=older_inputs) == older
    shown = block(nodes, GIVEN, latest, made_up=latest_inputs)
    assert "older checks" in _row(shown, older) and "older checks" not in _row(shown, latest)


def _row(shown: str, number: int) -> str:
    return next(line for line in shown.splitlines() if re.match(rf"{number}\s", line))


def test_the_block_names_the_version_worked_from_the_best_and_what_was_tried_from_there(tmp_path):
    tree = Tree(tmp_path)
    first = tree.version(None, _changed(criteria=0.5))
    best = tree.version(first, _changed(criteria=0.5), _tried())
    worse = tree.version(first, _changed(criteria=0.1))
    working = tree.version(worse, _changed(criteria=0.1))
    nodes = tree.nodes()

    shown = block(nodes, GIVEN, working, last={"from": worse, "to": working, "new": True})

    assert best_version(nodes, GIVEN) == best
    assert "best" in _row(shown, best) and "best" not in _row(shown, working)
    assert "working from" in _row(shown, working)
    assert f"working from version {working}" in shown
    assert f"From version {working} you tried: nothing yet" in shown
    tried_from_first = re.search(rf"From version {worse}, which it was made from, you tried: (.*)\.", shown)
    assert tried_from_first is not None and str(working) in tried_from_first.group(1)
    for node in nodes:
        assert ("not run" in _row(shown, node["number"])) == (not standing(node, GIVEN)["ran"])


def test_the_block_says_when_the_last_change_scored_lower_than_where_it_started(tmp_path):
    tree = Tree(tmp_path)
    start = tree.version(None, _changed(criteria=0.9))
    lower = tree.version(start, _changed(criteria=0.1))
    higher = tree.version(start, _changed(criteria=1.0))
    nodes = tree.nodes()

    fell = block(nodes, GIVEN, lower, last={"from": start, "to": lower, "new": True})
    rose = block(nodes, GIVEN, higher, last={"from": start, "to": higher, "new": True})

    assert f"made version {lower} from version {start}, and the score fell" in fell
    assert "the score fell" not in rose


# --- the designing Episode's goes on the versions of its folder ------------------------------------------------------
#
# Goes made as ``test_design_child`` makes them: the folder loaded as a run loads it, its real tools (the store
# among them), a scripted model service. A grader whose answer cannot be used leaves its column out, so a change
# judged so scores lower than the version it was made from.

LOWER = {**ALL_MET, "credit": "unusable"}


def _view_after(designing, answer) -> str:
    """What the model was shown at the go that answers ``answer``."""

    designing.go(answer, ALL_MET)
    return designing.shown()


def test_a_change_that_scored_lower_is_a_version_of_its_own_and_the_next_view_says_its_score_fell(designing):
    designing.write_all(TINY, ALL_MET)
    best = designing.summary()[WORKING]
    designing.go(_write("credit.py", TINY["credit.py"] + "# read again\n"), LOWER)
    lower = designing.summary()[WORKING]

    shown = _view_after(designing, {"choice": "read", "file": "goal.py"})

    assert lower != best and designing.summary()[BEST] == best
    assert f"made version {lower} from version {best}, and the score fell" in shown
    assert "best" in _row(shown, best) and "working from" in _row(shown, lower)
    assert (designing.folder / "credit.py").read_text() == TINY["credit.py"]


def test_naming_an_earlier_version_moves_to_it_and_a_change_then_builds_on_it(designing):
    designing.write_all(TINY, ALL_MET)
    earlier = designing.summary()[WORKING]
    designing.go(_write("credit.py", TINY["credit.py"] + "# read again\n"), LOWER)

    designing.go({"choice": "read", "file": "credit.py", VERSION: earlier}, ALL_MET)
    moved = designing.summary()
    designing.go({"choice": "patch", "file": "goal.py", "old": "GOAL", "new": "GOAL "}, ALL_MET)
    after = designing.summary()

    assert moved[WORKING] == earlier and moved["files"]["credit.py"]["text"] == TINY["credit.py"]
    assert designing.outcomes[-2]["read"]["found"] and "# read again" not in designing.outcomes[-2]["read"]["text"]
    made = {node["number"]: node for node in after[VERSIONS]}[after[WORKING]]
    assert made["from"] == earlier
    assert f"You are working from version {after[WORKING]}" in _view_after(designing, {"choice": "read", "file": "goal.py"})


def test_a_number_that_names_no_version_has_its_step_made_on_the_version_worked_from_and_is_said_once(designing):
    designing.write_all(TINY, ALL_MET)
    working = designing.summary()[WORKING]
    there = len(designing.summary()[VERSIONS])

    outcome = designing.go({"choice": "read", "file": "goal.py", VERSION: 99}, ALL_MET)
    said = [line for line in _view_after(designing, {"choice": "read", "file": "goal.py"}).splitlines() if '"version": 99' in line]
    after = [line for line in _view_after(designing, {"choice": "read", "file": "goal.py"}).splitlines() if '"version": 99' in line]

    assert outcome["read"]["found"] and outcome[NO_SUCH_VERSION] == 99
    assert designing.summary()[WORKING] == working
    assert len(said) == 1 and f"version {working}" in said[0] and f"1 to {there}" in said[0]
    assert after == []


def test_a_try_ties_its_run_to_the_version_that_ran_and_the_report_reads_the_best_version_not_the_latest(designing, tmp_path):
    designing.write_all(SOUND, ALL_MET)
    tried = designing.summary()[WORKING]
    _try(designing, Children(tmp_path), _good_run())
    designing.go(_write("credit.py", SOUND["credit.py"] + "# read again\n"), ALL_MET)
    summary = designing.summary()
    stood = standings(summary[VERSIONS], summary["given"])
    report = designing.design.parts["final_to_parent"].final_to_parent(summary, ["episode", "ready", "levels"])

    assert designing.outcomes[-2]["commissioned"][0]["taken"][VERSION] == tried
    assert stood[tried]["ran"] and not stood[summary[WORKING]]["ran"]
    assert summary[BEST] == tried
    # The report says what is known of the version handed on, the one that ran: never that it changed after its run.
    said = {**report["found"], **report["not_settled"]}["ready"]
    assert said == stood[tried]["said"] and NOT_LOOKED not in said
    assert report["found"]["levels"] == stood[tried]["levels"]
    assert files_of(designing.folder) == version_files_of(designing.folder, tried)
    # The run's evidence is in the store too, for whoever opens the tree next.
    assert any(entry["kind"] == "real" for entry in {node["number"]: node for node in read_tree(designing.folder)}[tried]["evidence"])


def test_the_store_and_the_summary_say_which_real_run_was_codes_real_go_and_which_the_episodes_own_try(designing, tmp_path):
    designing.runs.append(_good_run())
    designing.write_all(SOUND, ALL_MET)
    _try(designing, Children(tmp_path), _good_run())
    made = {
        go: REAL_GO if outcome["did"] in ("write", "patch") else TRY
        for go, outcome in enumerate(designing.outcomes, start=1)
        if "taken" in (outcome.get("commissioned") or [{}])[0]
    }

    stored = {entry["go"]: entry["source"] for node in read_tree(designing.folder) for entry in node["evidence"] if entry["kind"] == "real"}
    summed = {entry["go"]: entry["source"] for node in designing.summary()[VERSIONS] for entry in node["evidence"] if entry["kind"] == "real"}
    assert sorted(made.values()) == sorted([REAL_GO, TRY])
    assert stored == summed == made


class _Revising(Designing):
    """A design of a new folder, under a new name, that revises the folder an earlier design wrote."""

    def __init__(self, design, directory, service, revises):
        super().__init__(design, directory, service, revise=revises)
        self.message["given"]["name"] = f"{revises}_revised"
        self.given = design.parts["read_from_parent"].read_from_parent(copy.deepcopy(self.message))
        self.folder = directory / self.message["given"]["name"]


def test_a_revision_under_a_new_name_opens_the_tree_of_the_folder_it_revises_and_leaves_that_tree_as_it_was(designing, design):
    designing.write_all(TINY, ALL_MET)
    designing.go(_write("credit.py", TINY["credit.py"] + "# read again\n"), LOWER)
    earlier = read_tree(designing.folder)
    handed = designing.summary()[BEST]

    revising = _Revising(design, designing.folder.parent, designing.service, designing.folder.name)
    shown = _view_after(revising, {"choice": "read", "file": "goal.py"})
    revising.go(_write("goal.py", TINY["goal.py"] + "# revised\n"), ALL_MET)
    summary = revising.summary()

    assert [node["number"] for node in revising.given[VERSIONS_AT_START]] == [node["number"] for node in earlier]
    assert revising.given[WORKING_AT_START] == handed
    for node in earlier:
        assert _row(shown, node["number"])
    made = {node["number"]: node for node in summary[VERSIONS]}[summary[WORKING]]
    assert made["from"] == handed and made["number"] > max(node["number"] for node in earlier)
    assert read_tree(designing.folder) == earlier
