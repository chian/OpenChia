"""Behaviour contracts for running and continuing a tree of Episode folders.

Every tree is written by the test. A parent's first go commissions children by
returning ``"commission"``, its second go writes down what ``children.goes``
answers for each child that ran, and its third does nothing. A stepping child
takes the steps its message gives, one per go, each go calling its ``mark``
tool twice; a breaking child calls ``mark`` once and then raises. ``mark``
writes a line to the file supplied under ``"marks"`` every time it is really
called, and every report writes one when it is built, so the marks file says
what was really done, whatever the record says.

A process ending at any point is played by cutting the record of a run after
that many lines and leaving half of the next line, as a write cut short would,
or all of the next event without its line end: that is what a process that
ended there leaves, since every event is written as it happens. What had really come back before the cut is what the complete lines
hold: each return of a call made live, and each report.
"""

from __future__ import annotations

import asyncio
import json
import textwrap
from collections import Counter
from pathlib import Path

import pytest

from episode_runtime.folder_runner import continue_tree, recorded_runs, run_tree
from episode_runtime.episode_folder import EpisodeFolderError, load
from episode_runtime.episode_folder_run import run_episode

_LAST_GAIN = """
    FORMULA = "The next gain in credit is expected to equal the last one; the most it can reach is the credit now plus that gain."
    SETTINGS = {}

    def fit(record, settings):
        last = record[-1]["credit_after"] - record[-1]["credit_before"]
        return {"fitted": True, "expected_next_gain": last, "upper": record[-1]["credit_after"] + last}

    def should_stop(fit_result, settings):
        return fit_result["expected_next_gain"] <= 0
"""

_MARK = """
    import asyncio
    from pathlib import Path

    from episode_runtime.episode_folder_run import supplied

    async def mark(entry):
        await asyncio.sleep(0)
        with Path(supplied("marks")).open("a", encoding="utf-8") as marks:
            marks.write(entry + "\\n")
        return {"marked": entry}

    TOOLS = {"mark": mark}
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
            step = summary["done"] + 1
            first = await tools["mark"](f"{summary['tag']}:{step}:a")
            second = await tools["mark"](f"{summary['tag']}:{step}:b")
            return {"step": step, "marked": [first["marked"], second["marked"]]}
    """,
    "episode.py": _MARK,
    "credit.py": """
        MEANING = "The share of the steps it was given that have been taken."

        def credit(summary):
            return summary["done"] / summary["steps"]
    """,
    "yield_estimator.py": _LAST_GAIN,
    "messages/read_from_parent.py": """
        ACCEPTS = {"steps": "how many steps to take", "tag": "the word its marks start with"}
        REQUIRED = ("steps", "tag")

        def read_from_parent(message):
            return {"steps": message["given"]["steps"], "tag": message["given"]["tag"]}
    """,
    "messages/internal_summary.py": """
        def internal_summary(given, outcomes):
            return {**given, "done": sum(1 for outcome in outcomes if "step" in outcome)}
    """,
    "messages/final_to_parent.py": """
        from pathlib import Path

        from episode_runtime.episode_folder_run import supplied

        OFFERS = {"done": "how many steps were taken"}

        def final_to_parent(summary, asked):
            with Path(supplied("marks")).open("a", encoding="utf-8") as marks:
                marks.write(f"report:{summary['tag']}\\n")
            return {"found": {"done": summary["done"]}, "not_settled": {}, "needs": []}
    """,
}

_BROKEN = {
    **_STEPPING,
    "task.py": """
        async def go(summary, tools, children):
            await tools["mark"](f"{summary['tag']}:1:a")
            raise ValueError("this child breaks on its first go")
    """,
}

_PARENT = {
    "goal.py": """
        GOAL = "Commission the children named in COMMISSION once, then note what each child's last run did."
        RESULT = "What came of each child it commissioned, and the goes of each."
    """,
    "episode.py": "TOOLS = {}\n",
    "credit.py": """
        MEANING = "Half once the children have been commissioned, the other half once their goes are noted."

        def credit(summary):
            return 0.5 * (summary["commissioned"] is not None) + 0.5 * (summary["seen"] is not None)
    """,
    "yield_estimator.py": _LAST_GAIN,
    "messages/read_from_parent.py": """
        ACCEPTS = {"purpose": "why the tree is run"}
        REQUIRED = ()

        def read_from_parent(message):
            return {}
    """,
    "messages/internal_summary.py": """
        def _first(outcomes, key):
            return next((outcome[key] for outcome in outcomes if key in outcome), None)

        def internal_summary(given, outcomes):
            return {"commissioned": _first(outcomes, "commissioned"), "seen": _first(outcomes, "seen")}
    """,
    "messages/final_to_parent.py": """
        from pathlib import Path

        from episode_runtime.episode_folder_run import supplied

        OFFERS = {
            "commissioned": "what came of each child it commissioned",
            "seen": "the goes of each child's last run, as children.goes gave them",
        }

        def final_to_parent(summary, asked):
            with Path(supplied("marks")).open("a", encoding="utf-8") as marks:
                marks.write("report:parent\\n")
            return {"found": {piece: summary[piece] for piece in asked}, "not_settled": {}, "needs": []}
    """,
    "messages/msg_to_child.py": """
        def msg_to_child(child, summary, request):
            return {"settle": "the steps", "for": "the parent's report", "asked": ["done"], "given": {"steps": request["steps"], "tag": child}}
    """,
    "messages/read_from_child.py": """
        def read_from_child(child, report, summary, goes):
            return {"done": report["found"]["done"], "goes": len(goes)}
    """,
}

_ASK = {"settle": "what came of the children", "for": "the test", "asked": ["commissioned", "seen"], "given": {}}


def _write(folder: Path, parts: dict[str, str]) -> None:
    for file, source in parts.items():
        target = folder / file
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(textwrap.dedent(source).lstrip(), encoding="utf-8")


def _tree(tmp_path: Path, commission: list[dict], children: dict[str, dict[str, str]]) -> Path:
    """A parent that commissions ``commission`` in its first go, over the child folders ``children``."""
    root = tmp_path / "parent"
    task = f"""
        COMMISSION = {commission!r}

        async def go(summary, tools, children):
            if summary["commissioned"] is None:
                return {{"commission": COMMISSION}}
            if summary["seen"] is None:
                names = children.names()
                # Without the seconds each go took, which differ from one process to the next.
                untimed = lambda goes: [{{key: value for key, value in go.items() if key != "seconds"}} for go in goes]
                return {{"seen": {{entry["child"]: untimed(children.goes(entry["child"])) for entry in COMMISSION if entry["child"] in names}}}}
            return {{"nothing_done": True}}
    """
    _write(root, {**_PARENT, "task.py": task})
    for name, parts in children.items():
        _write(root / name, parts)
    return root


def _supplies(marks: Path) -> dict[str, str]:
    return {"marks": str(marks)}


def _marks(marks: Path) -> Counter:
    """What was really done, one mark per tool call made and per report built."""
    return Counter(marks.read_text(encoding="utf-8").splitlines()) if marks.is_file() else Counter()


def _lines(record_dir: Path) -> list[str]:
    return (record_dir / "record.jsonl").read_text(encoding="utf-8").splitlines(keepends=True)


def _events(record_dir: Path) -> list[dict]:
    return [json.loads(line) for line in _lines(record_dir)]


def _log(record_dir: Path) -> list[str]:
    return (record_dir / "log.txt").read_text(encoding="utf-8").splitlines()


def _cut(lines: list[str], record_dir: Path, cut: int, *, all_but_the_line_end: bool = False) -> list[dict]:
    """Write the record a process leaves that ended while writing line ``cut`` of ``lines``; its complete events.

    The process wrote half of that line, or, with ``all_but_the_line_end``, the
    whole event and not the line end after it, so that event is complete.
    """
    record_dir.mkdir()
    if all_but_the_line_end:
        written, complete = lines[cut].rstrip("\n"), lines[: cut + 1]
    else:
        written, complete = lines[cut][: len(lines[cut]) // 2], lines[:cut]
    (record_dir / "record.jsonl").write_text("".join(lines[:cut]) + written, encoding="utf-8")
    return [json.loads(line) for line in complete]


def _done(events: list[dict]) -> Counter:
    """What the record shows was really done: each return of a call made live, and each report.

    A call answered from the record is recorded again marked ``"replayed"``;
    it was not made, so it is not counted.
    """
    calls: dict[tuple, dict] = {}
    done: Counter = Counter()
    for event in events:
        key = (event.get("run"), event.get("go"), event.get("call"))
        if event["event"] == "tool_call":
            calls[key] = event
        elif event["event"] == "tool_return" and "returned" in event:
            if not (event.get("replayed") or calls.get(key, {}).get("replayed")):
                done[event["returned"]["marked"]] += 1
        elif event["event"] == "report":
            done[f"report:{event['episode'].rsplit('/', 1)[-1]}"] += 1
    return done


def _without_run_ids(events: list[dict]) -> list[dict]:
    """The events with every field naming a run left out, since each run's name is drawn fresh, and the seconds
    each go took, which differ from one run to the next."""
    ids = {event["run"] for event in events if event.get("run")}
    return [
        {key: value for key, value in event.items() if not (isinstance(value, str) and value in ids) and key != "seconds"}
        for event in events
    ]


def _first(events: list[dict], kind: str, episode: str) -> int:
    return next(index for index, event in enumerate(events) if event["event"] == kind and event["episode"] == episode)


def _per_go(events: list[dict], kind: str) -> Counter:
    return Counter((event["run"], event["go"]) for event in events if event["event"] == kind)


def _goes_by_episode(events: list[dict]) -> Counter:
    return Counter(event["episode"] for event in events if event["event"] == "go")


def _child_runs(events: list[dict]) -> set[str]:
    return {event["run"] for event in events if event["episode"] != "parent" and event.get("run")}


def _whole(root: Path, message: dict, tmp_path: Path) -> tuple[dict, list[str], Counter]:
    """An uncut run of ``root``: its result, its record's lines and what it really did."""
    marks = tmp_path / "marks_whole"
    result = asyncio.run(run_tree(root, message, record_dir=tmp_path / "whole", supplies=_supplies(marks)))
    return result, _lines(tmp_path / "whole"), _marks(marks)


def test_the_record_holds_every_event_of_the_tree_in_the_order_it_happened(tmp_path):
    commission = [
        {"child": "stepper", "request": {"steps": 2}},
        {"child": "broken", "request": {"steps": 1}},
        {"child": "absent", "request": {"steps": 1}},
    ]
    root = _tree(tmp_path, commission, {"stepper": _STEPPING, "broken": _BROKEN})
    seen: list[dict] = []
    direct = asyncio.run(
        run_episode(load(root), _ASK, supplies=_supplies(tmp_path / "marks_direct"), work_dir=tmp_path / "direct", on_event=seen.append)
    )

    result = asyncio.run(run_tree(root, _ASK, record_dir=tmp_path / "record", supplies=_supplies(tmp_path / "marks")))

    events = _events(tmp_path / "record")
    assert result == direct
    assert _without_run_ids(events) == _without_run_ids(seen)
    assert events[-1]["event"] == "report" and events[-1]["episode"] == "parent"
    assert {key: events[-1][key] for key in result} == result
    # Each tool call really made is in the record once with what it returned, and each report once.
    assert _done(events) == _marks(tmp_path / "marks")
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
        assert kinds[:5] == ["tool_call", "tool_return", "tool_call", "tool_return", "go"]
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

    result = asyncio.run(run_tree(root, _ASK, record_dir=tmp_path / "record", supplies=_supplies(tmp_path / "marks")))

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
    whole, lines, _ = _whole(root, _ASK, tmp_path)

    with pytest.raises(FileExistsError):
        asyncio.run(run_tree(root, _ASK, record_dir=tmp_path / "whole", supplies=_supplies(tmp_path / "marks_over")))
    again = asyncio.run(continue_tree(root, record_dir=tmp_path / "whole", supplies=_supplies(tmp_path / "marks_again")))

    assert again == whole
    assert _lines(tmp_path / "whole") == lines
    assert _marks(tmp_path / "marks_over") == Counter() and _marks(tmp_path / "marks_again") == Counter()


_MIXED = [
    {"child": "first", "request": {"steps": 3}},
    {"child": "second", "request": {"steps": 2}},
    {"child": "broken", "request": {"steps": 1}},
    {"child": "absent", "request": {"steps": 1}},
]


def _mixed_tree(tmp_path: Path) -> Path:
    return _tree(tmp_path, _MIXED, {"first": _STEPPING, "second": _STEPPING, "broken": _BROKEN})


@pytest.mark.parametrize("all_but_the_line_end", [False, True], ids=["half_a_line", "all_but_the_line_end"])
def test_a_run_cut_at_any_line_continues_to_the_same_result_and_makes_no_call_that_came_back_again(
    tmp_path, all_but_the_line_end
):
    root = _mixed_tree(tmp_path)
    whole, lines, did = _whole(root, _ASK, tmp_path)
    whole_events = [json.loads(line) for line in lines]

    for cut in range(1, len(lines)):
        record_dir = tmp_path / f"cut_{cut}"
        before = _cut(lines, record_dir, cut, all_but_the_line_end=all_but_the_line_end)
        marks = tmp_path / f"marks_{cut}"

        continued = asyncio.run(continue_tree(root, record_dir=record_dir, supplies=_supplies(marks)))

        events = _events(record_dir)
        assert continued == whole, cut
        # The complete events are kept as they were, each on its own line, and a half line is gone.
        assert _lines(record_dir)[: len(before)] == lines[: len(before)], cut
        # Nothing that had come back before the cut was done again, and everything else was done once.
        assert _marks(marks) + _done(before) == did, cut
        assert _done(events) == did, cut
        # Every go of every run is made once and credited once, and each Episode makes as many goes as uninterrupted.
        assert set(_per_go(events, "go").values()) == {1}, cut
        assert _per_go(events, "credit") == _per_go(events, "go"), cut
        assert _goes_by_episode(events) == _goes_by_episode(whole_events), cut
        assert len(_child_runs(events)) == len(_child_runs(whole_events)), cut


def test_children_goes_answers_the_same_after_continuing_as_before_the_cut_also_for_a_run_that_failed(tmp_path):
    root = _mixed_tree(tmp_path)
    whole, lines, _ = _whole(root, _ASK, tmp_path)
    whole_events = [json.loads(line) for line in lines]
    seen = whole["report"]["found"]["seen"]
    # Every child that ran is answered for, the one whose last run failed included, its goes counted from 1.
    assert set(seen) == {"first", "second", "broken"}
    assert [entry["go"] for entry in seen["first"]] == list(range(1, len(seen["first"]) + 1))
    assert [call["returned"] for call in seen["first"][0]["calls"]] == [{"marked": "first:1:a"}, {"marked": "first:1:b"}]

    # Every cut after the children's runs had ended and before the go that asked children.goes was recorded:
    # first with the go that commissioned them made again, then with it kept from the record.
    commissioning_go = _first(whole_events, "go", "parent")
    asking_go = next(
        index
        for index, event in enumerate(whole_events)
        if event["event"] == "go" and event["episode"] == "parent" and event["go"] == 2
    )
    for cut in range(commissioning_go, asking_go + 1):
        record_dir = tmp_path / f"cut_{cut}"
        _cut(lines, record_dir, cut)

        continued = asyncio.run(continue_tree(root, record_dir=record_dir, supplies=_supplies(tmp_path / f"marks_{cut}")))

        assert continued["report"]["found"]["seen"] == seen, cut


def test_a_go_cut_twice_still_makes_each_call_that_came_back_once(tmp_path):
    root = _tree(tmp_path, [{"child": "first", "request": {"steps": 2}}], {"first": _STEPPING})
    whole, lines, did = _whole(root, _ASK, tmp_path)

    tried = 0
    for cut in range(1, len(lines)):
        once = _cut(lines, tmp_path / f"cut_{cut}", cut)
        begun = {(event["run"], event["go"]) for event in once if event["event"] == "tool_call" and event["episode"] == "parent/first"}
        made = {(event["run"], event["go"]) for event in once if event["event"] == "go"}
        if not begun - made:
            continue  # the cut is not inside a go of the child
        ((run, go),) = begun - made
        asyncio.run(continue_tree(root, record_dir=tmp_path / f"cut_{cut}", supplies=_supplies(tmp_path / f"marks_{cut}")))
        again = _lines(tmp_path / f"cut_{cut}")
        events = [json.loads(line) for line in again]
        go_made = next(i for i, event in enumerate(events) if event["event"] == "go" and (event["run"], event["go"]) == (run, go))

        # Every second cut inside the same go, after the first continuing had begun it again.
        for second in range(cut + 1, go_made + 1):
            record_dir = tmp_path / f"cut_{cut}_{second}"
            before = _cut(again, record_dir, second)
            marks = tmp_path / f"marks_{cut}_{second}"

            continued = asyncio.run(continue_tree(root, record_dir=record_dir, supplies=_supplies(marks)))

            assert continued == whole, (cut, second)
            assert _marks(marks) + _done(before) == did, (cut, second)
            assert _done(_events(record_dir)) == did, (cut, second)
            tried += 1
    assert tried


_MARKING = {
    "goal.py": """
        GOAL = "Mark the ledger with two entries in one go."
        RESULT = "What the go that marked it was shown of an earlier attempt."
    """,
    "task.py": """
        async def go(summary, tools, children):
            if summary["saw"] is not None:
                return {"nothing_done": True}
            await tools["mark"]("the step that cannot be undone")
            await tools["mark"]("the entry after it")
            return {"saw": summary["interrupted"] if "interrupted" in summary else "nothing"}
    """,
    "episode.py": _MARK,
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
        from pathlib import Path

        from episode_runtime.episode_folder_run import supplied

        OFFERS = {"saw": "what the go that marked the ledger was shown of an earlier attempt"}

        def final_to_parent(summary, asked):
            with Path(supplied("marks")).open("a", encoding="utf-8") as marks:
                marks.write("report:marker\\n")
            return {"found": {"saw": summary["saw"]}, "not_settled": {}, "needs": []}
    """,
}

_LEDGER = {"settle": "the ledger", "for": "the test", "asked": ["saw"], "given": {}}


def test_a_go_made_again_is_shown_exactly_the_calls_that_never_came_back(tmp_path):
    root = tmp_path / "marker"
    _write(root, _MARKING)
    whole, lines, did = _whole(root, _LEDGER, tmp_path)
    whole_events = [json.loads(line) for line in lines]
    assert whole["report"]["found"]["saw"] == "nothing"
    first_call = _first(whole_events, "tool_call", "marker")
    first_go = _first(whole_events, "go", "marker")

    # Every cut after the first call was recorded and before the go's outcome was.
    shown_any = False
    for cut in range(first_call + 1, first_go + 1):
        record_dir = tmp_path / f"cut_{cut}"
        before = _cut(lines, record_dir, cut)
        marks = tmp_path / f"marks_{cut}"

        continued = asyncio.run(continue_tree(root, record_dir=record_dir, supplies=_supplies(marks)))

        came_back = {event["call"] for event in before if event["event"] == "tool_return"}
        never = [
            {"tool": event["tool"], "library": event["library"], "arguments": event["arguments"]}
            for event in before
            if event["event"] == "tool_call" and event["call"] not in came_back
        ]
        assert continued["report"]["found"]["saw"] == (never or "nothing"), cut
        assert _marks(marks) + _done(before) == did, cut
        assert set(_per_go(_events(record_dir), "go").values()) == {1}, cut
        shown_any = shown_any or bool(never)
    assert shown_any


def test_what_a_go_made_again_is_shown_does_not_grow_over_repeated_cuts(tmp_path):
    root = tmp_path / "marker"
    _write(root, _MARKING)
    whole, lines, did = _whole(root, _LEDGER, tmp_path)

    for turn in range(1, 5):
        events = [json.loads(line) for line in lines]
        # Just after the latest record of the first call of the go, which came back: the second call is not made yet.
        cut = 1 + max(
            index
            for index, event in enumerate(events)
            if event["event"] in ("tool_call", "tool_return") and (event["go"], event["call"]) == (1, 1)
        )
        record_dir = tmp_path / f"round_{turn}"
        before = _cut(lines, record_dir, cut)
        marks = tmp_path / f"marks_{turn}"

        continued = asyncio.run(continue_tree(root, record_dir=record_dir, supplies=_supplies(marks)))

        assert continued == whole, turn
        assert _marks(marks) + _done(before) == did, turn
        lines = _lines(record_dir)
    # Over every round the first call was made once.
    assert _done([json.loads(line) for line in lines])["the step that cannot be undone"] == 1


_LOOK = "a look before the step"

# The stepping Episode, but a go made when "look_first" is supplied first marks a look, a call no earlier attempt made.
_LOOKING = {
    **_STEPPING,
    "task.py": f"""
        from episode_runtime.episode_folder_run import supplied

        async def go(summary, tools, children):
            if summary["done"] >= summary["steps"]:
                return {{"nothing_done": True}}
            if supplied("look_first"):
                await tools["mark"]({_LOOK!r})
            step = summary["done"] + 1
            first = await tools["mark"](f"{{summary['tag']}}:{{step}}:a")
            second = await tools["mark"](f"{{summary['tag']}}:{{step}}:b")
            return {{"step": step, "marked": [first["marked"], second["marked"]]}}
    """,
}

_STEPS = {"settle": "the steps", "for": "the test", "asked": ["done"], "given": {"steps": 2, "tag": "looker"}}


def _without_looks(done: Counter) -> Counter:
    return Counter({entry: count for entry, count in done.items() if entry != _LOOK})


def test_a_go_made_again_that_first_makes_a_new_call_still_has_each_call_that_came_back_answered_from_the_record(
    tmp_path,
):
    root = tmp_path / "looker"
    _write(root, _LOOKING)
    marks_whole = tmp_path / "marks_whole"
    whole = asyncio.run(
        run_tree(root, _STEPS, record_dir=tmp_path / "whole", supplies={"marks": str(marks_whole), "look_first": False})
    )
    lines, did = _lines(tmp_path / "whole"), _marks(marks_whole)

    looked_first = 0
    for cut in range(1, len(lines)):
        record_dir = tmp_path / f"cut_{cut}"
        before = _cut(lines, record_dir, cut)
        marks = tmp_path / f"marks_{cut}"

        continued = asyncio.run(
            continue_tree(root, record_dir=record_dir, supplies={"marks": str(marks), "look_first": True})
        )

        events = _events(record_dir)
        assert continued == whole, cut
        # Leaving the looks aside, nothing that had come back before the cut was done again and the rest was done once.
        assert _without_looks(_marks(marks)) + _done(before) == did, cut
        assert _without_looks(_done(events)) == did, cut
        # A go cut off after one of its calls came back looked first when made again, and was still answered from the record.
        made = {event["go"] for event in before if event["event"] == "go"}
        cut_off = {event["go"] for event in before if event["event"] == "tool_return"} - made
        for go in cut_off:
            again = [
                (event["arguments"]["entry"], event.get("replayed", False))
                for event in events[len(before) :]
                if event["event"] == "tool_call" and event["go"] == go
            ]
            assert again[0] == (_LOOK, False) and any(replayed for _, replayed in again[1:]), cut
            looked_first += 1
    assert looked_first


def test_a_child_whose_run_failed_stays_failed_with_the_same_words_and_is_not_run_again(tmp_path):
    root = _mixed_tree(tmp_path)
    whole, lines, _ = _whole(root, _ASK, tmp_path)
    whole_events = [json.loads(line) for line in lines]
    failed_at = _first(whole_events, "failed", "parent/broken")
    words = whole_events[failed_at]["failed"]
    parent_go = _first(whole_events, "go", "parent")

    for cut in range(failed_at + 1, parent_go + 1):
        record_dir = tmp_path / f"cut_{cut}"
        _cut(lines, record_dir, cut)
        marks = tmp_path / f"marks_{cut}"

        continued = asyncio.run(continue_tree(root, record_dir=record_dir, supplies=_supplies(marks)))

        after = _events(record_dir)[cut:]
        ran = [event for event in after if event["episode"] == "parent/broken" and event["event"] != "failed"]
        assert ran == [], cut
        assert not any(mark.startswith("broken:") for mark in _marks(marks)), cut
        (entry,) = [entry for entry in continued["report"]["found"]["commissioned"] if entry["child"] == "broken"]
        assert entry["failed"] == words, cut


def test_a_child_that_had_reported_is_not_run_again_and_its_recorded_report_is_taken(tmp_path):
    root = _mixed_tree(tmp_path)
    whole, lines, _ = _whole(root, _ASK, tmp_path)
    whole_events = [json.loads(line) for line in lines]
    reported_at = _first(whole_events, "report", "parent/first")
    first_run = whole_events[reported_at]["run"]
    parent_go = _first(whole_events, "go", "parent")

    for cut in range(reported_at + 1, parent_go + 1):
        record_dir = tmp_path / f"cut_{cut}"
        _cut(lines, record_dir, cut)
        marks = tmp_path / f"marks_{cut}"

        continued = asyncio.run(continue_tree(root, record_dir=record_dir, supplies=_supplies(marks)))

        after = _events(record_dir)[cut:]
        assert [event for event in after if event.get("run") == first_run] == [], cut
        assert not any(mark.startswith(("first:", "report:first")) for mark in _marks(marks)), cut
        assert continued == whole, cut

    # The parent takes the report as the record holds it: a report that says something else is what it takes.
    record_dir = tmp_path / "altered"
    _cut(lines, record_dir, reported_at + 1)
    held = _lines(record_dir)
    report = json.loads(held[reported_at])
    report["report"]["found"]["done"] = 99
    held[reported_at] = json.dumps(report) + "\n"
    (record_dir / "record.jsonl").write_text("".join(held), encoding="utf-8")

    continued = asyncio.run(continue_tree(root, record_dir=record_dir, supplies=_supplies(tmp_path / "marks_altered")))

    (entry,) = [entry for entry in continued["report"]["found"]["commissioned"] if entry["child"] == "first"]
    assert entry["taken"]["done"] == 99


def test_an_unfinished_child_run_whose_folder_changed_starts_as_a_new_run(tmp_path):
    root = _tree(tmp_path, [{"child": "first", "request": {"steps": 3}}], {"first": _STEPPING})
    whole, lines, _ = _whole(root, _ASK, tmp_path)
    whole_events = [json.loads(line) for line in lines]
    first_go = _first(whole_events, "go", "parent/first")
    old_run = whole_events[first_go]["run"]
    record_dir = tmp_path / "cut"
    _cut(lines, record_dir, first_go + 1)
    goal = root / "first" / "goal.py"
    goal.write_text(goal.read_text(encoding="utf-8") + "# Changed after the run was cut.\n", encoding="utf-8")
    marks = tmp_path / "marks"

    continued = asyncio.run(continue_tree(root, record_dir=record_dir, supplies=_supplies(marks)))

    after = [event for event in _events(record_dir)[first_go + 1 :] if event["episode"] == "parent/first"]
    assert [event for event in after if event["run"] == old_run] == []
    assert after[0]["event"] == "message" and after[0]["run"] != old_run
    assert [event["go"] for event in after if event["event"] == "go"] == [1, 2, 3, 4]
    # The new run starts from its message: its first step is really made again.
    assert _marks(marks)["first:1:a"] == 1
    (entry,) = continued["report"]["found"]["commissioned"]
    assert entry["taken"]["done"] == 3


def test_continuing_after_the_root_folder_changed_is_refused(tmp_path):
    root = _tree(tmp_path, [{"child": "first", "request": {"steps": 2}}], {"first": _STEPPING})
    _, lines, _ = _whole(root, _ASK, tmp_path)
    record_dir = tmp_path / "cut"
    cut = len(lines) // 2
    _cut(lines, record_dir, cut)
    goal = root / "goal.py"
    goal.write_text(goal.read_text(encoding="utf-8") + "# Changed after the run was cut.\n", encoding="utf-8")
    marks = tmp_path / "marks"

    with pytest.raises(EpisodeFolderError) as refused:
        asyncio.run(continue_tree(root, record_dir=record_dir, supplies=_supplies(marks)))

    assert all(isinstance(words, str) and words.strip() for words in refused.value.problems) and refused.value.problems
    assert _marks(marks) == Counter()
    kept = (record_dir / "record.jsonl").read_text(encoding="utf-8").splitlines(keepends=True)
    assert [line for line in kept if line.endswith("\n")] == lines[:cut]


def test_continuing_with_a_root_of_another_name_is_refused_in_plain_words(tmp_path):
    root = _tree(tmp_path, [{"child": "first", "request": {"steps": 2}}], {"first": _STEPPING})
    _, lines, _ = _whole(root, _ASK, tmp_path)
    record_dir = tmp_path / "cut"
    cut = len(lines) // 2
    _cut(lines, record_dir, cut)
    # The same files under another name: a root the record was not begun by.
    renamed = root.rename(tmp_path / "renamed")
    marks = tmp_path / "marks"

    with pytest.raises(EpisodeFolderError) as refused:
        asyncio.run(continue_tree(renamed, record_dir=record_dir, supplies=_supplies(marks)))

    assert refused.value.problems and all(words.strip() for words in refused.value.problems)
    assert _marks(marks) == Counter()


@pytest.mark.parametrize("all_but_the_line_end", [False, True])
def test_reading_what_a_record_holds_changes_nothing_and_it_can_still_be_continued(tmp_path, all_but_the_line_end):
    root = _tree(tmp_path, [{"child": "first", "request": {"steps": 2}}], {"first": _STEPPING})
    result, lines, _ = _whole(root, _ASK, tmp_path)
    record_dir = tmp_path / "cut"
    complete = _cut(lines, record_dir, len(lines) // 2, all_but_the_line_end=all_but_the_line_end)
    record = record_dir / "record.jsonl"
    as_left = record.read_bytes()

    runs = recorded_runs(record)

    assert record.read_bytes() == as_left
    assert {run.run for run in runs} == {event["run"] for event in complete}
    continued = asyncio.run(continue_tree(root, record_dir=record_dir, supplies=_supplies(tmp_path / "marks_continued")))
    assert continued["report"] == result["report"]


# A child whose one step hands a tool two texts it refuses: the first as the library's check of a model's answer
# refuses, carrying the text as ``rejected``; the second with a plain ValueError.
_REFUSING = {
    **_STEPPING,
    "episode.py": """
        class Refused(ValueError):
            def __init__(self, words, rejected):
                super().__init__(words)
                self.rejected = rejected


        def answer(text):
            if text == "plain":
                raise ValueError("a plain refusal")
            raise Refused("not a number", text)


        TOOLS = {"answer": answer}
    """,
    "task.py": """
        async def go(summary, tools, children):
            if summary["done"] >= summary["steps"]:
                return {"nothing_done": True}
            said = []
            for text in ("seven, I think", "plain"):
                try:
                    await tools["answer"](text)
                except ValueError as refused:
                    said.append(str(refused))
            return {"step": summary["done"] + 1, "said": said}
    """,
}


def test_the_text_a_refused_call_carried_is_read_back_from_the_record_beside_the_refusal(tmp_path):
    root = _tree(tmp_path, [{"child": "refusing", "request": {"steps": 1}}], {"refusing": _REFUSING})
    result, _, _ = _whole(root, _ASK, tmp_path)

    [run] = [run for run in recorded_runs(tmp_path / "whole" / "record.jsonl") if run.path.endswith("/refusing")]
    carried, plain = run.goes[0]["calls"]
    assert carried["rejected"] == "seven, I think" and "rejected" not in plain
    # What the record gives back is what the parent was handed while the run was live.
    handed = result["report"]["found"]["seen"]["refusing"][0]["calls"]
    assert handed == [carried, plain]


def test_a_record_with_a_damaged_line_before_its_end_is_refused_naming_the_line(tmp_path):
    root = _tree(tmp_path, [{"child": "first", "request": {"steps": 2}}], {"first": _STEPPING})
    _, lines, _ = _whole(root, _ASK, tmp_path)
    record_dir = tmp_path / "damaged"
    record_dir.mkdir()
    damaged = len(lines) // 2
    held = lines[: len(lines) - 1]
    held[damaged] = "not an event\n"
    (record_dir / "record.jsonl").write_text("".join(held), encoding="utf-8")
    marks = tmp_path / "marks"

    with pytest.raises(EpisodeFolderError) as refused:
        asyncio.run(continue_tree(root, record_dir=record_dir, supplies=_supplies(marks)))

    assert f"{damaged + 1}" in " ".join(refused.value.problems)
    assert _marks(marks) == Counter()


def _looking_tree(tmp_path: Path, commission: list[dict], children: dict[str, dict[str, str]]) -> Path:
    """A parent like ``_tree``'s whose second go writes down what ``children.last_run`` answers for each child."""
    root = tmp_path / "parent"
    task = f"""
        COMMISSION = {commission!r}

        async def go(summary, tools, children):
            if summary["commissioned"] is None:
                return {{"commission": COMMISSION}}
            if summary["seen"] is None:
                return {{"seen": {{entry["child"]: children.last_run(entry["child"]) for entry in COMMISSION}}}}
            return {{"nothing_done": True}}
    """
    _write(root, {**_PARENT, "task.py": task})
    for name, parts in children.items():
        _write(root / name, parts)
    return root


def _run_as_recorded(events: list[dict], run: str) -> dict:
    """What the record holds of ``run``, as ``children.last_run`` gives it, leaving out each go's calls."""
    of_run = [event for event in events if event.get("run") == run]
    message = next(event for event in of_run if event["event"] == "message")
    goes: dict[int, dict] = {}
    for event in of_run:
        if event["event"] == "go":
            goes[event["go"]] = {"go": event["go"], "outcome": event["outcome"], "seconds": event["seconds"], "fit": None, "stop": None}
    for event in of_run:
        if event["event"] == "credit":
            goes[event["go"]].update(credit_before=event["credit_before"], credit_after=event["credit_after"])
        elif event["event"] in ("fit", "stop"):
            goes[event["go"]][event["event"]] = event[event["event"]]
    return {
        "run": run,
        "folder": message["folder"],
        "message": message["message"],
        "settings": message["settings"],
        "goes": [goes[number] for number in sorted(goes)],
    }


def _without_calls(last_run: dict) -> dict:
    return {**last_run, "goes": [{key: value for key, value in go.items() if key != "calls"} for go in last_run["goes"]]}


def test_a_childs_last_run_after_continuing_from_any_cut_is_what_the_record_holds_of_it_seconds_and_settings_included(
    tmp_path,
):
    tuned = {**_STEPPING, "yield_estimator_settings.json": '{"unused": 2}'}
    estimator = _LAST_GAIN.replace("SETTINGS = {}", 'SETTINGS = {"unused": 1}')
    root = _looking_tree(
        tmp_path,
        [{"child": "first", "request": {"steps": 2}}, {"child": "broken", "request": {"steps": 1}}],
        {"first": {**tuned, "yield_estimator.py": estimator}, "broken": _BROKEN},
    )
    _, lines, _ = _whole(root, _ASK, tmp_path)

    for cut in range(1, len(lines)):
        record_dir = tmp_path / f"cut_{cut}"
        _cut(lines, record_dir, cut)

        continued = asyncio.run(continue_tree(root, record_dir=record_dir, supplies=_supplies(tmp_path / f"marks_{cut}")))

        events = _events(record_dir)
        seen = continued["report"]["found"]["seen"]
        for child in ("first", "broken"):
            assert _without_calls(seen[child]) == _run_as_recorded(events, seen[child]["run"]), (cut, child)
        assert seen["first"]["settings"] == {"unused": 2}, cut
        # Each go of every run is recorded once, with the seconds of the attempt that completed it.
        assert set(_per_go(events, "go").values()) == {1}, cut
        assert all(event["seconds"] >= 0 for event in events if event["event"] == "go"), cut
        for run in recorded_runs(record_dir / "record.jsonl"):
            first = next(event for event in events if event.get("run") == run.run and event["event"] in ("message", "continued"))
            assert run.settings == first["settings"], cut


_SLEEP = 0.3

# The stepping Episode whose every go first sleeps, given far more steps than any time given lets it take.
_SLOW = {
    **_STEPPING,
    "task.py": _STEPPING["task.py"].replace(
        "async def go(summary, tools, children):\n",
        f"async def go(summary, tools, children):\n            import asyncio\n            await asyncio.sleep({_SLEEP})\n",
    ),
}


def _timed_run(events: list[dict]) -> tuple[list[dict], dict]:
    """The go events and the report of the slow child's run."""
    goes = [event for event in events if event["episode"] == "parent/slow" and event["event"] == "go"]
    (report,) = [event for event in events if event["episode"] == "parent/slow" and event["event"] == "report"]
    return goes, report


def test_a_child_ended_by_the_time_given_is_never_run_further_when_its_tree_is_continued(tmp_path):
    given = 2.5 * _SLEEP
    root = _tree(tmp_path, [{"child": "slow", "request": {"steps": 40}, "seconds": given}], {"slow": _SLOW})
    whole, lines, _ = _whole(root, _ASK, tmp_path)
    whole_events = [json.loads(line) for line in lines]
    goes, report = _timed_run(whole_events)
    assert report["ended_by"] == "time_given" and report["seconds_taken"] >= given
    assert sum(event["seconds"] for event in goes[:-1]) < given
    reported_at = whole_events.index(report)

    # Every cut after its report: it is taken as the record holds it.
    for cut in range(reported_at + 1, _first(whole_events, "go", "parent") + 1):
        record_dir = tmp_path / f"cut_{cut}"
        _cut(lines, record_dir, cut)
        marks = tmp_path / f"marks_{cut}"

        continued = asyncio.run(continue_tree(root, record_dir=record_dir, supplies=_supplies(marks)))

        assert [event for event in _events(record_dir)[cut:] if event["episode"] == "parent/slow"] == [], cut
        assert not any(mark.startswith(("slow:", "report:slow")) for mark in _marks(marks)), cut
        (entry,) = continued["report"]["found"]["commissioned"]
        assert entry["ended_by"] == "time_given" and entry["taken"]["done"] == report["report"]["found"]["done"], cut
        assert continued == whole, cut

    # A cut after its first go: the run resumed counts the seconds the record holds as already taken.
    cut = whole_events.index(goes[0]) + 1
    record_dir = tmp_path / "cut_in_the_run"
    _cut(lines, record_dir, cut)

    continued = asyncio.run(continue_tree(root, record_dir=record_dir, supplies=_supplies(tmp_path / "marks_in_the_run")))

    goes_again, report_again = _timed_run(_events(record_dir))
    assert report_again["ended_by"] == "time_given"
    assert sum(event["seconds"] for event in goes_again[:-1]) < given
    (entry,) = continued["report"]["found"]["commissioned"]
    assert entry["ended_by"] == "time_given" and entry["taken"]["done"] == len(goes_again)


# An estimator that gives back, in what it fitted, the seconds of every entry of the record it was handed: the fit
# event then says what each fit was handed, and an entry without them makes the fit raise.
_SECONDS_HANDED = _LAST_GAIN.replace(
    '"upper": record[-1]["credit_after"] + last}',
    '"upper": record[-1]["credit_after"] + last, "seconds_handed": [entry["seconds"] for entry in record]}',
)
_PAUSE = 2.5


def _fits_of(events: list[dict], episode: str) -> list[dict]:
    return [event for event in events if event["episode"] == episode and event["event"] == "fit"]


def _go_seconds(events: list[dict], episode: str) -> list[float]:
    """The seconds of each go of the Episode's run, as its go events recorded them, in order of the goes."""
    goes = {event["go"]: event["seconds"] for event in events if event["episode"] == episode and event["event"] == "go"}
    return [goes[number] for number in sorted(goes)]


def test_each_entry_a_fit_is_handed_holds_its_goes_seconds_the_latest_included_and_a_commissioning_go_the_childs_run(tmp_path):
    root = _tree(tmp_path, [{"child": "slow", "request": {"steps": 2}}], {"slow": _SLOW})
    _write(root, {"yield_estimator.py": _SECONDS_HANDED})

    asyncio.run(run_tree(root, _ASK, record_dir=tmp_path / "record", supplies=_supplies(tmp_path / "marks")))

    events = _events(tmp_path / "record")
    fits = _fits_of(events, "parent")
    seconds = _go_seconds(events, "parent")
    # Each fit is handed every go so far with the seconds its go event recorded, the go just made among them.
    for count, fit in enumerate(fits, start=1):
        assert fit["fit"]["seconds_handed"] == seconds[:count]
    # The go that commissioned the child took at least the child's whole run, which slept in each of its goes.
    child = _go_seconds(events, "parent/slow")
    assert fits[0]["fit"]["seconds_handed"][0] >= sum(child) >= 2 * _SLEEP


def test_the_entries_a_continued_run_hands_its_fit_hold_no_pause(tmp_path):
    import time

    root = _tree(tmp_path, [{"child": "first", "request": {"steps": 2}}], {"first": _STEPPING})
    _write(root, {"yield_estimator.py": _SECONDS_HANDED})
    _, lines, _ = _whole(root, _ASK, tmp_path)
    whole_events = [json.loads(line) for line in lines]
    # Cut after the parent's first go was recorded and before its credit was read, and after its first stop.
    made = _first(whole_events, "go", "parent") + 1
    stopped = _first(whole_events, "stop", "parent") + 1

    for cut in (made, stopped):
        record_dir = tmp_path / f"cut_{cut}"
        _cut(lines, record_dir, cut)
        time.sleep(_PAUSE)

        asyncio.run(continue_tree(root, record_dir=record_dir, supplies=_supplies(tmp_path / f"marks_{cut}")))

        events = _events(record_dir)
        last = _fits_of(events, "parent")[-1]["fit"]["seconds_handed"]
        assert last == _go_seconds(events, "parent"), cut
        # The pause between the cut and the continuing is in no go's seconds.
        assert sum(last) < _PAUSE, cut
