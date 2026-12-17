"""The record of a GPAL run as the interface shows it: the turn that streams it closes only with the stop of the
Episode it is about, and the panes show the tree of runs a record holds, with each run's own record."""

from __future__ import annotations

import asyncio
import json
import threading
import time
from pathlib import Path

import pytest
from prompt_toolkit.input.defaults import create_pipe_input
from prompt_toolkit.output import DummyOutput

from episode_runtime.folder_runner import RECORD
from openchia_cli.cli_episode_turn_mixin import CLIEpisodeTurnMixin
from openchia_cli.inspector.gpal_record import GpalRecordProvider, read_events, runs_of, stop_in_words, top_run
from openchia_cli.inspector.terminal import InspectorTerminal

ROOT, CHILD = "r00t", "ch11d"

BEFORE_THE_STOP = [
    {"event": "message", "episode": "root", "run": ROOT, "folder": "f0", "settings": {}, "tuned": [],
     "message": {"settle": "why do the jobs fail"}},
    {"event": "go", "episode": "root", "run": ROOT, "go": 1, "outcome": {"chose": "look in logs"}, "seconds": 2.5},
    {"event": "commission", "episode": "root", "run": ROOT, "go": 1, "commission": [{"child": "child", "request": {}}]},
    {"event": "message", "episode": "root/child", "run": CHILD, "parent_run": ROOT, "parent_go": 1, "folder": "f1",
     "settings": {}, "tuned": [], "message": {"settle": "search one folder"}},
    {"event": "go", "episode": "root/child", "run": CHILD, "go": 1, "outcome": {"found": 3}, "seconds": 1.0},
    {"event": "credit", "episode": "root/child", "run": CHILD, "go": 1, "credit_before": 0.0, "credit_after": 0.4},
    {"event": "stop", "episode": "root/child", "run": CHILD, "go": 1, "stop": True},
    {"event": "report", "episode": "root/child", "run": CHILD, "asked": [], "report": {"lines": 3}, "credit": 0.4,
     "goes": 1, "ended_by": "stop_rule"},
    {"event": "credit", "episode": "root", "run": ROOT, "go": 1, "credit_before": 0.0, "credit_after": 0.7},
    {"event": "fit", "episode": "root", "run": ROOT, "go": 1, "fit": {"fitted": True, "remaining": 0.01}},
    {"event": "stop", "episode": "root", "run": ROOT, "go": 1, "stop": True},
]
THE_ROOT_REPORTS = {"event": "report", "episode": "root", "run": ROOT, "asked": [], "report": {}, "credit": 0.7,
                    "goes": 1, "ended_by": "stop_rule"}


def _write(run_dir: Path, events) -> None:
    with (run_dir / RECORD).open("a", encoding="utf-8") as record:
        for event in events:
            record.write(json.dumps(event) + "\n")


def _until(predicate, seconds: float = 15) -> None:
    deadline = time.monotonic() + seconds
    while not predicate():
        if time.monotonic() > deadline:
            raise AssertionError("the state asked for was not reached")
        time.sleep(0.02)


class _Shell(CLIEpisodeTurnMixin):
    def __init__(self):
        self.said: list[tuple[str, str]] = []
        self._follower = None
        self._stop_following = threading.Event()
        self.run_dir = self.process = self._turn_episode = None
        self.config = {}

    def _say(self, style, text):
        self.said.append((style, text))

    def _invalidate(self):
        pass


def test_the_turn_stays_open_until_the_top_episode_reports_and_closes_with_its_stop(tmp_path):
    _write(tmp_path, BEFORE_THE_STOP)
    shell = _Shell()
    shell._follow(tmp_path)
    _until(lambda: sum("stop rule after go 1: stop" in text for _, text in shell.said) == 2)
    # The child reported and the root's stop rule read stop, but the root has not reported: the turn is open.
    time.sleep(1)
    assert shell._turn_open()
    assert shell._turn_episode == "root"

    _write(tmp_path, [THE_ROOT_REPORTS])
    shell._follower.join(15)
    assert not shell._turn_open()
    top = top_run(runs_of(read_events(tmp_path / RECORD)[0]))
    assert shell.said[-1] == ("report", stop_in_words(top))
    assert "ended by stop_rule" in shell.said[-1][1]


def test_a_line_still_being_written_is_left_for_the_next_read(tmp_path):
    _write(tmp_path, BEFORE_THE_STOP[:1])
    with (tmp_path / RECORD).open("a", encoding="utf-8") as record:
        record.write(json.dumps(BEFORE_THE_STOP[1])[:20])
    events, offset = read_events(tmp_path / RECORD)
    assert len(events) == 1
    assert offset == len((json.dumps(BEFORE_THE_STOP[0]) + "\n").encode())


def test_the_panes_hold_the_tree_of_runs_and_each_runs_own_record(tmp_path):
    _write(tmp_path, [*BEFORE_THE_STOP, THE_ROOT_REPORTS])
    provider = GpalRecordProvider(tmp_path, tmp_path / "no_root_folder_here")
    view = provider.capture()
    nodes = {node.identity: node for node in view.snapshot.nodes}
    assert nodes[CHILD].parent == ROOT and nodes[ROOT].parent is None
    assert provider.live is False  # the root reported: the record will not grow
    root = view.detail(ROOT)
    child = view.detail(CHILD)
    assert [link.identity for link in root.links] == [CHILD]
    assert any("credit 0 → 0.4" in line for line in child.sections["record"])
    assert not any("credit 0 → 0.4" in line for line in root.sections["record"])

    async def browse():
        with create_pipe_input() as pipe:
            terminal = InspectorTerminal(provider, input=pipe, output=DummyOutput())
            running = asyncio.create_task(terminal.application.run_async(pre_run=lambda: terminal.task(terminal.watch())))
            try:
                deadline = asyncio.get_running_loop().time() + 15
                while terminal.detail is None or terminal.loading:
                    assert asyncio.get_running_loop().time() < deadline
                    await asyncio.sleep(0.02)
                await terminal.select(CHILD)
                while terminal.detail is None or terminal.detail.identity != CHILD:
                    assert asyncio.get_running_loop().time() < deadline
                    await asyncio.sleep(0.02)
                first = terminal.page
                pipe.send_text("n")
                while terminal.page == first:
                    assert asyncio.get_running_loop().time() < deadline
                    await asyncio.sleep(0.02)
                pipe.send_text("q")
                await asyncio.wait_for(running, 15)
            finally:
                if not running.done():
                    terminal.application.exit()
                    await running

    asyncio.run(browse())
