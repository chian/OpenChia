"""The record of a GPAL run and the version trees of its folders, as the interface shows them.

A run writes ``record.jsonl`` in its directory, one event a line, as it
happens (``episode_runtime.folder_runner``). This module reads that record while
the run goes on, turns each event into the lines the conversation streams, and
gathers the runs it holds into the tree the inspector's panes show: each
Episode's run with the version of its folder that ran, who made that version,
its latest credit, its last fit and stop reading, and its report. Nothing here
writes to a record or a tree.
"""

from __future__ import annotations

import datetime
import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Mapping

from episode_runtime.version_tree import read_tree
from episode_runtime.episode_folder import folder_paths_in
from episode_runtime.folder_runner import RECORD, WORK

from .model import Detail, Link, Node, Snapshot, display_text

SHORT = 160


# --- reading the record as it grows -------------------------------------------------------------------------------


def read_events(record: str | os.PathLike[str], offset: int = 0) -> tuple[list[dict[str, Any]], int]:
    """The events written to ``record`` after byte ``offset``, and the offset after the last whole line read.

    A line still being written (no line end yet) is left for the next read, and
    a line that holds no JSON object is passed over, as the runner's own reader
    passes it over."""

    path = Path(record)
    if not path.is_file():
        return [], offset
    with path.open("rb") as handle:
        handle.seek(offset)
        data = handle.read()
    end = data.rfind(b"\n") + 1
    events = []
    for line in data[:end].splitlines():
        try:
            event = json.loads(line.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            continue
        if isinstance(event, dict):
            events.append(event)
    return events, offset + end


class RecordTail:
    """The events of one run directory's record, handed out once each, in the order they were written."""

    def __init__(self, run_dir: str | os.PathLike[str]) -> None:
        self.record = Path(run_dir) / RECORD
        self.offset = 0

    def read_new(self) -> list[dict[str, Any]]:
        events, self.offset = read_events(self.record, self.offset)
        return events


# --- one event as lines of the conversation ----------------------------------------------------------------------


def _short(value: Any, most: int = SHORT) -> str:
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, sort_keys=True, default=repr)
    text = " ".join(display_text(text).split())
    return text if len(text) <= most else text[: most - 1] + "…"


def _name(event: Mapping[str, Any]) -> str:
    return str(event.get("episode", "?"))


def _diff_lines(old: str, new: str, most: int = 12) -> list[tuple[str, str]]:
    lines = [("removed", f"      - {line}") for line in old.splitlines()]
    lines += [("added", f"      + {line}") for line in new.splitlines()]
    if len(lines) > most:
        lines = lines[:most] + [("dim", f"      … {len(lines) - most} more lines")]
    return [(style, display_text(text)) for style, text in lines]


def _tool_call(event: Mapping[str, Any]) -> list[tuple[str, str]]:
    tool, arguments = event.get("tool", "?"), event.get("arguments") or {}
    replayed = " (answered from the record)" if event.get("replayed") else ""
    if tool == "write_file" and isinstance(arguments, dict):
        text = str(arguments.get("text", ""))
        return [("tool", f"    → write_file {arguments.get('path')} ({len(text.splitlines())} lines){replayed}")]
    if tool == "patch_file" and isinstance(arguments, dict):
        head = ("tool", f"    → patch_file {arguments.get('path')}{replayed}")
        return [head, *_diff_lines(str(arguments.get("old", "")), str(arguments.get("new", "")))]
    return [("tool", f"    → {tool} {_short(arguments)}{replayed}")]


def _tool_return(event: Mapping[str, Any]) -> list[tuple[str, str]]:
    tool = event.get("tool", "?")
    if "raised" in event:
        stops = ", which stops the run" if event.get("stops_the_run") else ""
        return [("failed", f"    ✗ {tool} raised {_short(event['raised'])}{stops}")]
    returned = event.get("returned")
    if tool == "save_version" and isinstance(returned, dict) and returned.get("version") is not None:
        new = "new" if returned.get("new") else "already held"
        return [("version", f"    ← saved as version {returned['version']} ({new}, from {returned.get('from')})")]
    return [("dim", f"    ← {tool}: {_short(returned)}")]


def _message(event: Mapping[str, Any]) -> list[tuple[str, str]]:
    if "message" not in event:
        return [("human", f"  ✉ to {_name(event)}: {_short(event.get('said', event), 400)}")]
    message = event.get("message") or {}
    where = f", commissioned in go {event['parent_go']} of its parent" if event.get("parent_run") else ""
    settle = message.get("settle") if isinstance(message, dict) else None
    lines = [("episode", f"▶ {_name(event)} begins{where}")]
    if settle:
        lines.append(("dim", f"    to settle: {_short(settle, 300)}"))
    return lines


def _go(event: Mapping[str, Any]) -> list[tuple[str, str]]:
    outcome = event.get("outcome") or {}
    seconds = event.get("seconds")
    took = f" ({seconds:.1f} s)" if isinstance(seconds, (int, float)) else ""
    said = "nothing done; " if isinstance(outcome, dict) and outcome.get("nothing_done") else ""
    return [("go", f"◆ {_name(event)} go {event.get('go')}{took}: {said}{_short(outcome)}")]


def _credit(event: Mapping[str, Any]) -> list[tuple[str, str]]:
    before, after = event.get("credit_before"), event.get("credit_after")
    return [("credit", f"    credit {_number(before)} → {_number(after)}")]


def _number(value: Any) -> str:
    return f"{value:.4g}" if isinstance(value, (int, float)) else str(value)


def _stop(event: Mapping[str, Any]) -> list[tuple[str, str]]:
    said = "stop" if event.get("stop") else "go on"
    return [("stop", f"    stop rule after go {event.get('go')}: {said}")]


def _report(event: Mapping[str, Any]) -> list[tuple[str, str]]:
    return [
        (
            "report",
            f"■ {_name(event)} reported after {event.get('goes')} goes, ended by {event.get('ended_by')}; "
            f"credit {_number(event.get('credit'))}",
        )
    ]


_LINES = {
    "message": _message,
    "continued": lambda e: [("episode", f"↻ {_name(e)} continues after {e.get('goes_already_made')} goes")],
    "go": _go,
    "tool_call": _tool_call,
    "tool_return": _tool_return,
    "commission": lambda e: [("tool", f"    ⇒ commissions {', '.join(str(c.get('child')) for c in e.get('commission') or []) or 'nothing'}")],
    "taken": lambda e: [("report", f"    ⇐ took {e.get('child')}'s report: {_short(e.get('taken'))}")],
    "credit": _credit,
    "fit": lambda e: [("dim", f"    fit after go {e.get('go')}: {_short(e.get('fit'))}")],
    "stop": _stop,
    "report": _report,
    "failed": lambda e: [("failed", f"✗ {_name(e)} failed: {_short(e.get('failed'), 400)}")],
    "message_refused": lambda e: [("failed", f"✗ {_name(e)} refused its message: {_short(e.get('problems'), 400)}")],
}


def event_lines(event: Mapping[str, Any], seen_runs: set[str] | None = None) -> list[tuple[str, str]]:
    """The lines one record event streams as, each ``(style, text)``.

    ``seen_runs`` holds the runs whose first event was already shown: a later
    ``message`` event for one of them is a message from its parent at work, and
    is shown as that."""

    kind = event.get("event")
    if kind == "message" and seen_runs is not None:
        if event.get("run") in seen_runs:
            return [("human", f"  ✉ to {_name(event)}: {_short(event.get('message'), 400)}")]
        seen_runs.add(str(event.get("run")))
    if kind in _LINES:
        return _LINES[kind](event)
    rest = {key: value for key, value in event.items() if key not in ("event", "episode", "run")}
    return [("dim", f"    {_name(event)} {kind}: {_short(rest)}")]


# --- the runs a record holds ---------------------------------------------------------------------------------------


@dataclass
class RunState:
    """One Episode's run as far as the record has gone."""

    run: str
    path: str
    parent_run: str | None
    parent_go: int | None
    folder_hash: str | None
    message: Any
    goes: int = 0
    credit: float | None = None
    fit: Any = None
    stop: dict[str, Any] | None = None  # {"go", "stop"} of the last stop reading
    reported: dict[str, Any] | None = None
    failed: str | None = None
    lines: list[tuple[str, str]] = field(default_factory=list)
    parent_messages: list[Any] = field(default_factory=list)

    @property
    def name(self) -> str:
        return self.path.rsplit("/", 1)[-1]

    @property
    def ended(self) -> bool:
        return self.reported is not None or self.failed is not None


class Runs(dict):
    """The runs a record describes, by run, in the order they began; events are folded in one at a time, as they
    are read, so a follower keeps up with a growing record without reading it again."""

    def __init__(self) -> None:
        super().__init__()
        self._seen: set[str] = set()

    def fold(self, event: Mapping[str, Any]) -> tuple[RunState | None, list[tuple[str, str]]]:
        """Take one event: the run it belongs to (None for an event of no begun run) and the lines it shows as."""

        ident, kind = event.get("run"), event.get("event")
        lines = event_lines(event, self._seen)
        if ident not in self:
            if kind != "message":
                return None, lines  # a message refused, or a child that could not be started: no run was begun
            self[ident] = RunState(
                run=ident,
                path=str(event.get("episode")),
                parent_run=event.get("parent_run"),
                parent_go=event.get("parent_go"),
                folder_hash=event.get("folder"),
                message=event.get("message"),
            )
        elif kind == "message":
            self[ident].parent_messages.append(event.get("message", event.get("said")))
        state = self[ident]
        state.lines.extend(lines)
        if kind == "go":
            state.goes = max(state.goes, int(event.get("go") or 0))
        elif kind == "credit":
            state.credit = event.get("credit_after")
        elif kind == "fit":
            state.fit = event.get("fit")
        elif kind == "stop":
            state.stop = {"go": event.get("go"), "stop": event.get("stop")}
        elif kind == "report":
            state.reported = {key: event.get(key) for key in ("report", "credit", "goes", "ended_by")}
        elif kind == "failed":
            state.failed = str(event.get("failed"))
        return state, lines


def runs_of(events: Iterable[Mapping[str, Any]]) -> Runs:
    """The runs the events describe, by run, in the order they began, each with its lines of the conversation."""

    runs = Runs()
    for event in events:
        runs.fold(event)
    return runs


def top_run(runs: Mapping[str, RunState]) -> RunState | None:
    """The run at the top of the tree: the first one no parent commissioned."""

    return next((run for run in runs.values() if run.parent_run is None), None)


def stop_in_words(run: RunState) -> str:
    """How the run's own stop rule ended it, in words, for closing a turn."""

    if run.failed is not None:
        return f"{run.path} failed: {run.failed}"
    reported = run.reported or {}
    reading = ""
    if run.stop is not None:
        reading = f"; its stop rule read stop after go {run.stop['go']}"
        if run.fit is not None:
            reading += f" on the fit {_short(run.fit, 200)}"
    return (
        f"{run.path} stopped after {reported.get('goes')} goes, ended by {reported.get('ended_by')}{reading}; "
        f"credit {_number(reported.get('credit'))}."
    )


# --- where each run's folder is, and which version of it ran -------------------------------------------------------


def folder_of(run: RunState, runs: Mapping[str, RunState], run_dir: Path, root_folder: Path) -> Path | None:
    """The folder a run ran: the root folder for the top run; for a child, the folder of that name inside its
    parent's folder, or among the folders its parent's run wrote under the run directory's work folder."""

    if run.parent_run is None:
        return root_folder
    parent = runs.get(run.parent_run)
    if parent is None:
        return None
    parent_folder = folder_of(parent, runs, run_dir, root_folder)
    places = [run_dir / WORK / Path(*parent.path.split("/")) / parent.run]
    if parent_folder is not None:
        places.insert(0, parent_folder)
    for place in places:
        found = folder_paths_in(place).get(run.name)
        if found is not None:
            return found
    return None


def version_ran(folder: Path | None, folder_hash: str | None) -> dict[str, Any] | None:
    """The version of the folder's tree a run with this folder hash ran, or None when the tree holds none."""

    if folder is None or folder_hash is None:
        return None
    return next(
        (node for node in read_tree(folder) if folder_hash in (node.get("id"), node.get("run_hash"))),
        None,
    )


def version_lines(folder: Path) -> list[str]:
    """The folder's version tree, one version a line, newest last, with its evidence counted."""

    lines = []
    for node in read_tree(folder):
        said = (node.get("changed") or {}).get("said", "")
        evidence = node.get("evidence") or []
        made = f" from {node['from']}" if node.get("from") is not None else ""
        reached = f", reached again {len(node['reached'])}×" if node.get("reached") else ""
        lines.append(
            display_text(
                f"v{node['number']} by {node.get('by')}{made}: {_short(said, 120)} · {len(evidence)} pieces of evidence{reached}"
            )
        )
    return lines or ["(no versions yet: /save makes the first)"]


# --- the provider the inspector's panes read ------------------------------------------------------------------------


@dataclass
class RecordView:
    """One reading of a run directory (and an open folder): the tree of runs, and the detail of each."""

    snapshot: Snapshot
    runs: dict[str, RunState]
    folders: dict[str, Path | None]

    def detail(self, identity: str) -> Detail:
        run = self.runs.get(identity)
        if run is None:
            folder = self.folders.get(identity)
            if folder is None:
                raise ValueError(f"nothing named {identity} in this view")
            return Detail(identity, "folder", folder.name, {"versions": version_lines(folder)})
        folder = self.folders.get(identity)
        sections: dict[str, Any] = {
            "record": [text for _, text in run.lines] or ["(no events yet)"],
            "shown next": [
                f"message it began with: {_short(run.message, 2000)}",
                *(f"message from its parent: {_short(said, 2000)}" for said in run.parent_messages),
            ],
            "versions": version_lines(folder) if folder is not None else ["(its folder is not on disk)"],
        }
        links = [
            Link(f"child {child.name}", "run", child.run)
            for child in self.runs.values()
            if child.parent_run == run.run
        ]
        return Detail(run.run, "run", run.path, sections, links)


class GpalRecordProvider:
    """What the inspector reads: the runs of one run directory and the versions of their folders, or, with no run,
    one open folder and the folders inside it."""

    def __init__(self, run_dir: str | os.PathLike[str] | None, root_folder: str | os.PathLike[str], *, live: bool = True):
        self.run_dir = Path(run_dir) if run_dir is not None else None
        self.root_folder = Path(root_folder)
        self.live = live

    def capture(self) -> RecordView:
        observed = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
        if self.run_dir is None:
            return self._folder_view(observed)
        events, _ = read_events(self.run_dir / RECORD)
        runs = runs_of(events)
        folders = {ident: folder_of(run, runs, self.run_dir, self.root_folder) for ident, run in runs.items()}
        top = top_run(runs)
        if top is not None and top.ended:
            self.live = False  # the record will not grow: its top Episode has reported or failed
        nodes = [self._node(run, folders[ident]) for ident, run in runs.items()]
        gaps = [] if events else [f"{self.run_dir / RECORD} holds no events yet"]
        snapshot = Snapshot(
            domain="run",
            identity=str(self.run_dir),
            title=top.path if top else self.run_dir.name,
            position={"run_dir": str(self.run_dir), "events": len(events), "observed_at": observed,
                      "ended": bool(top and top.ended)},
            nodes=nodes,
            timeline=[],
            gaps=gaps,
        )
        return RecordView(snapshot, runs, folders)

    def _node(self, run: RunState, folder: Path | None) -> Node:
        version = version_ran(folder, run.folder_hash)
        made = f"v{version['number']} by {version.get('by')}" if version else "version not in a tree"
        status = "reported" if run.reported else "failed" if run.failed else "active" if self.live else "cut_off"
        stop = f" · stop {'yes' if run.stop['stop'] else 'no'} after go {run.stop['go']}" if run.stop else ""
        fit = f" · fit {_short(run.fit, 60)}" if run.fit is not None else ""
        summary = f"{made} · credit {_number(run.credit)}{fit}{stop}"
        return Node(run.run, run.parent_run, run.name, status, summary, {"goes": run.goes})

    def _folder_view(self, observed: str) -> RecordView:
        folders: dict[str, Path | None] = {str(self.root_folder): self.root_folder}
        nodes = [Node(str(self.root_folder), None, self.root_folder.name, "folder", self._folder_summary(self.root_folder))]
        pending = [self.root_folder]
        while pending:
            parent = pending.pop()
            for name, path in folder_paths_in(parent).items():
                folders[str(path)] = path
                nodes.append(Node(str(path), str(parent), name, "folder", self._folder_summary(path)))
                pending.append(path)
        snapshot = Snapshot("folder", str(self.root_folder), self.root_folder.name,
                            {"run_dir": None, "events": 0, "observed_at": observed, "ended": True}, nodes, [])
        return RecordView(snapshot, {}, folders)

    @staticmethod
    def _folder_summary(folder: Path) -> str:
        tree = read_tree(folder)
        if not tree:
            return "no versions yet"
        last = tree[-1]
        return f"{len(tree)} versions · latest v{last['number']} by {last.get('by')}"
