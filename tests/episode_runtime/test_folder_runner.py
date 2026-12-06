"""Behaviour contracts for running and continuing a tree of Episode folders.

Every tree is written by the test. A child Episode takes the steps its message
gives it, one per go, each go calling its tool once; a parent's first go
commissions children by returning ``"commission"``, and its later goes do
nothing. A process ending at any point is played by cutting the record of an
uninterrupted run after that many lines (and leaving half of the next line, as
a write cut short would), which is what a process that ended there leaves,
since every event is written as it happens.
"""

from __future__ import annotations

import asyncio
import json
import textwrap
from collections import Counter
from pathlib import Path

import pytest

from episode_runtime.folder_runner import continue_tree, run_tree
from method_loop.episode_folder import load
from method_loop.episode_folder_run import run_episode

_LAST_GAIN = """
    FORMULA = "The next gain in credit is expected to equal the last one; the most it can reach is the credit now plus that gain."
    SETTINGS = {}

    def fit(record, settings):
        last = record[-1]["credit_after"] - record[-1]["credit_before"]
        return {"fitted": True, "expected_next_gain": last, "upper": record[-1]["credit_after"] + last}

    def should_stop(fit_result, settings):
        return fit_result["expected_next_gain"] <= 0
"""

_STEPPING = {
    "goal.py": """
        GOAL = "Take the steps the message gives, one per go."
        RESULT = "How many steps were taken."
    """,
    "task.py": """
        async def go(summary, tools, children):
            if summary["done"] >= summary["steps"]:
                return {"nothing_done": True}
            noted = await tools["note"](summary["done"] + 1)
            return {"step": noted["step"]}
    """,
    "episode.py": """
        import asyncio

        async def note(step):
            await asyncio.sleep(0)
            return {"step": step}

        TOOLS = {"note": note}
    """,
    "credit.py": """
        MEANING = "The share of the steps it was given that have been taken."

        def credit(summary):
            return summary["done"] / summary["steps"]
    """,
    "yield_estimator.py": _LAST_GAIN,
    "messages/read_from_parent.py": """
        ACCEPTS = {"steps": "how many steps to take"}
        REQUIRED = ("steps",)

        def read_from_parent(message):
            return {"steps": message["given"]["steps"]}
    """,
    "messages/internal_summary.py": """
        def internal_summary(given, outcomes):
            return {"steps": given["steps"], "done": sum(1 for outcome in outcomes if "step" in outcome)}
    """,
    "messages/final_to_parent.py": """
        OFFERS = {"done": "how many steps were taken"}

        def final_to_parent(summary, asked):
            return {"found": {"done": summary["done"]}, "not_settled": {}, "needs": []}
    """,
}

_BROKEN = {
    **_STEPPING,
    "task.py": """
        async def go(summary, tools, children):
            raise ValueError("this child breaks on its first go")
    """,
}

_PARENT = {
    "goal.py": """
        GOAL = "Commission the children named in COMMISSION once."
        RESULT = "What came of each child it commissioned."
    """,
    "episode.py": "TOOLS = {}\n",
    "credit.py": """
        MEANING = "One once the children have been commissioned and what came of them is known."

        def credit(summary):
            return 0.0 if summary["commissioned"] is None else 1.0
    """,
    "yield_estimator.py": _LAST_GAIN,
    "messages/read_from_parent.py": """
        ACCEPTS = {"purpose": "why the tree is run"}
        REQUIRED = ()

        def read_from_parent(message):
            return {}
    """,
    "messages/internal_summary.py": """
        def internal_summary(given, outcomes):
            return {"commissioned": next((outcome["commissioned"] for outcome in outcomes if "commissioned" in outcome), None)}
    """,
    "messages/final_to_parent.py": """
        OFFERS = {"commissioned": "what came of each child it commissioned"}

        def final_to_parent(summary, asked):
            return {"found": {"commissioned": summary["commissioned"]}, "not_settled": {}, "needs": []}
    """,
    "messages/msg_to_child.py": """
        def msg_to_child(child, summary, request):
            return {"settle": "the steps", "for": "the parent's report", "asked": ["done"], "given": {"steps": request["steps"]}}
    """,
    "messages/read_from_child.py": """
        def read_from_child(child, report, summary, goes):
            return {"done": report["found"]["done"], "goes": len(goes)}
    """,
}

_ASK = {"settle": "what came of the children", "for": "the test", "asked": ["commissioned"], "given": {}}


def _write(folder: Path, parts: dict[str, str]) -> None:
    for file, source in parts.items():
        target = folder / file
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(textwrap.dedent(source).lstrip(), encoding="utf-8")


def _tree(tmp_path: Path, commission: list[dict], children: dict[str, dict[str, str]]) -> Path:
    """A parent whose first go commissions ``commission``, over the child folders ``children``."""
    root = tmp_path / "parent"
    task = f"""
        COMMISSION = {commission!r}

        async def go(summary, tools, children):
            if summary["commissioned"] is not None:
                return {{"nothing_done": True}}
            return {{"commission": COMMISSION}}
    """
    _write(root, {**_PARENT, "task.py": task})
    for name, parts in children.items():
        _write(root / name, parts)
    return root


def _lines(record_dir: Path) -> list[str]:
    return (record_dir / "record.jsonl").read_text(encoding="utf-8").splitlines(keepends=True)


def _events(record_dir: Path) -> list[dict]:
    return [json.loads(line) for line in _lines(record_dir)]


def _log(record_dir: Path) -> list[str]:
    return (record_dir / "log.txt").read_text(encoding="utf-8").splitlines()


def _cut(source: Path, record_dir: Path, cut: int) -> None:
    """A record as a process leaves it that ended while writing line ``cut`` of ``source``'s record."""
    lines = _lines(source)
    record_dir.mkdir()
    (record_dir / "record.jsonl").write_text("".join(lines[:cut]) + lines[cut][: len(lines[cut]) // 2], encoding="utf-8")


def _without_run_ids(events: list[dict]) -> list[dict]:
    """The events with every field naming a run left out, since each run's name is drawn fresh."""
    ids = {event["run"] for event in events if event.get("run")}
    return [{key: value for key, value in event.items() if not (isinstance(value, str) and value in ids)} for event in events]


def _first(events: list[dict], kind: str, episode: str) -> int:
    return next(index for index, event in enumerate(events) if event["event"] == kind and event["episode"] == episode)


def _per_go(events: list[dict], kind: str) -> Counter:
    return Counter((event["run"], event["go"]) for event in events if event["event"] == kind)


def _goes_by_episode(events: list[dict]) -> Counter:
    return Counter(event["episode"] for event in events if event["event"] == "go")


def _child_runs(events: list[dict]) -> set[str]:
    return {event["run"] for event in events if event["episode"] != "parent" and event.get("run")}


def test_the_record_holds_every_event_of_the_tree_in_the_order_it_happened(tmp_path):
    commission = [
        {"child": "stepper", "request": {"steps": 2}},
        {"child": "broken", "request": {"steps": 1}},
        {"child": "absent", "request": {"steps": 1}},
    ]
    root = _tree(tmp_path, commission, {"stepper": _STEPPING, "broken": _BROKEN})
    seen: list[dict] = []
    direct = asyncio.run(run_episode(load(root), _ASK, supplies={}, work_dir=tmp_path / "direct", on_event=seen.append))

    result = asyncio.run(run_tree(root, _ASK, record_dir=tmp_path / "record", supplies={}))

    events = _events(tmp_path / "record")
    assert result == direct
    assert _without_run_ids(events) == _without_run_ids(seen)
    assert events[-1]["event"] == "report" and events[-1]["episode"] == "parent"
    assert {key: events[-1][key] for key in result} == result
    # The commission comes before any child is sent its message, and the parent's go after every child has ended.
    commissioned = _first(events, "commission", "parent")
    parent_go = _first(events, "go", "parent")
    for child in ("stepper", "broken", "absent"):
        child_events = [index for index, event in enumerate(events) if event["episode"] == f"parent/{child}"]
        assert commissioned < min(child_events) and max(child_events) < parent_go
    # Each tool call of the child is recorded when made and when it came back, before the go it belongs to.
    (stepper,) = {event["run"] for event in events if event["episode"] == "parent/stepper"}
    for go in (1, 2):
        kinds = [event["event"] for event in events if event.get("run") == stepper and event.get("go") == go]
        assert kinds[:3] == ["tool_call", "tool_return", "go"]
    # Both failures are in the record, under the Episode that failed, and in what the parent's go took.
    failed = {event["episode"]: event["failed"] for event in events if event["event"] == "failed"}
    assert set(failed) == {"parent/broken", "parent/absent"}
    taken = {entry["child"]: entry for entry in events[parent_go]["outcome"]["commissioned"]}
    for episode, words in failed.items():
        assert taken[episode.split("/")[1]]["failed"] == words
    assert taken["stepper"]["taken"] == {"done": 2, "goes": 3}
    # The log holds one line per event, starting with its Episode, and says each failure and tool call.
    log = _log(tmp_path / "record")
    assert len(log) == len(events)
    assert [line.split(" ", 1)[0] for line in log] == [event["episode"] for event in events]
    for line, event in zip(log, events):
        if event["event"] == "failed":
            assert event["failed"][:100] in line
        if event["event"] == "tool_call":
            assert event["tool"] in line


def test_children_commissioned_at_once_are_each_recorded_under_their_own_run(tmp_path):
    commission = [{"child": "first", "request": {"steps": 3}}, {"child": "second", "request": {"steps": 2}}]
    root = _tree(tmp_path, commission, {"first": _STEPPING, "second": _STEPPING})

    result = asyncio.run(run_tree(root, _ASK, record_dir=tmp_path / "record", supplies={}))

    events = _events(tmp_path / "record")
    (parent_run,) = {event["run"] for event in events if event["episode"] == "parent"}
    taken = {}
    for name, steps in (("first", 3), ("second", 2)):
        runs = {event["run"] for event in events if event["episode"] == f"parent/{name}"}
        assert len(runs) == 1
        run_events = [event for event in events if event.get("run") in runs]
        assert {event["episode"] for event in run_events} == {f"parent/{name}"}
        assert run_events[0]["event"] == "message"
        assert (run_events[0]["parent_run"], run_events[0]["parent_go"]) == (parent_run, 1)
        goes = [event["go"] for event in run_events if event["event"] == "go"]
        assert goes == list(range(1, steps + 2))
        (report,) = [event for event in run_events if event["event"] == "report"]
        taken[name] = {"done": report["report"]["found"]["done"], "goes": report["goes"]}
    assert result["report"]["found"]["commissioned"] == [
        {"child": "first", "request": {"steps": 3}, "taken": taken["first"]},
        {"child": "second", "request": {"steps": 2}, "taken": taken["second"]},
    ]
    # Both ran at once: each was sent its message before the other reported.
    assert _first(events, "message", "parent/second") < _first(events, "report", "parent/first")
    assert _first(events, "message", "parent/first") < _first(events, "report", "parent/second")


def test_a_record_already_holding_a_tree_is_not_run_over_and_continuing_it_gives_back_its_report(tmp_path):
    root = _tree(tmp_path, [{"child": "stepper", "request": {"steps": 1}}], {"stepper": _STEPPING})
    whole = asyncio.run(run_tree(root, _ASK, record_dir=tmp_path / "record", supplies={}))
    lines = _lines(tmp_path / "record")

    with pytest.raises(FileExistsError):
        asyncio.run(run_tree(root, _ASK, record_dir=tmp_path / "record", supplies={}))
    again = asyncio.run(continue_tree(root, record_dir=tmp_path / "record", supplies={}))

    assert again == whole
    assert _lines(tmp_path / "record") == lines


def test_a_run_cut_at_any_line_continues_to_the_same_result_without_repeating_a_finished_go(tmp_path):
    commission = [{"child": "first", "request": {"steps": 3}}, {"child": "second", "request": {"steps": 2}}]
    root = _tree(tmp_path, commission, {"first": _STEPPING, "second": _STEPPING})
    whole = asyncio.run(run_tree(root, _ASK, record_dir=tmp_path / "whole", supplies={}))
    lines = _lines(tmp_path / "whole")
    whole_events = _events(tmp_path / "whole")

    for cut in range(1, len(lines)):
        record_dir = tmp_path / f"cut_{cut}"
        _cut(tmp_path / "whole", record_dir, cut)

        continued = asyncio.run(continue_tree(root, record_dir=record_dir, supplies={}))

        events = _events(record_dir)
        assert _lines(record_dir)[:cut] == lines[:cut], cut
        assert continued == whole, cut
        # Every go of every run is made once and credited once, and each Episode makes as many goes as uninterrupted.
        assert set(_per_go(events, "go").values()) == {1}, cut
        assert _per_go(events, "credit") == _per_go(events, "go"), cut
        assert _goes_by_episode(events) == _goes_by_episode(whole_events), cut
        assert len(_child_runs(events)) == len(_child_runs(whole_events)), cut


_MARKING = {
    "goal.py": """
        GOAL = "Mark the ledger with two entries in one go."
        RESULT = "What the go that marked it saw of an earlier attempt."
    """,
    "task.py": """
        async def go(summary, tools, children):
            if summary["saw"] is not None:
                return {"nothing_done": True}
            await tools["mark"]("the step that cannot be undone")
            await tools["mark"]("the entry after it")
            return {"saw": summary.get("interrupted", [])}
    """,
    "episode.py": """
        async def mark(entry):
            return {"marked": entry}

        TOOLS = {"mark": mark}
    """,
    "credit.py": """
        MEANING = "One once the ledger is marked."

        def credit(summary):
            return 0.0 if summary["saw"] is None else 1.0
    """,
    "yield_estimator.py": _LAST_GAIN,
    "messages/read_from_parent.py": """
        ACCEPTS = {}
        REQUIRED = ()

        def read_from_parent(message):
            return {}
    """,
    "messages/internal_summary.py": """
        def internal_summary(given, outcomes):
            return {"saw": next((outcome["saw"] for outcome in outcomes if "saw" in outcome), None)}
    """,
    "messages/final_to_parent.py": """
        OFFERS = {"saw": "the tool calls of an earlier attempt at the go that marked the ledger"}

        def final_to_parent(summary, asked):
            return {"found": {"saw": summary["saw"]}, "not_settled": {}, "needs": []}
    """,
}


def test_an_interrupted_go_that_had_called_a_tool_is_made_again_with_those_calls_shown(tmp_path):
    root = tmp_path / "marker"
    _write(root, _MARKING)
    message = {"settle": "the ledger", "for": "the test", "asked": ["saw"], "given": {}}
    whole = asyncio.run(run_tree(root, message, record_dir=tmp_path / "whole", supplies={}))
    whole_events = _events(tmp_path / "whole")
    assert whole["report"]["found"]["saw"] == []
    first_call = _first(whole_events, "tool_call", "marker")
    first_go = _first(whole_events, "go", "marker")

    # Every cut after the first call was recorded and before the go's outcome was.
    for cut in range(first_call + 1, first_go + 1):
        record_dir = tmp_path / f"cut_{cut}"
        _cut(tmp_path / "whole", record_dir, cut)

        continued = asyncio.run(continue_tree(root, record_dir=record_dir, supplies={}))

        before = whole_events[:cut]
        came_back = {event["call"]: event["returned"] for event in before if event["event"] == "tool_return"}
        shown = [
            {"tool": "mark", "arguments": event["arguments"]}
            | ({"returned": came_back[event["call"]]} if event["call"] in came_back else {})
            for event in before
            if event["event"] == "tool_call"
        ]
        assert continued["report"]["found"]["saw"] == shown, cut
        assert shown[0]["arguments"] == {"entry": "the step that cannot be undone"}, cut
        assert set(_per_go(_events(record_dir), "go").values()) == {1}, cut
