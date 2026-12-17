"""Sessions of the OpenChia interface: what the conversation is about, found on disk and picked up again.

A session is one of two things, both of which already live on disk:

- **A run directory**: a directory holding a ``record.jsonl`` written by the
  runner (``episode_runtime/folder_runner.py``), as ``python -m gpal`` writes one.
  The conversation's history is that record, event by event: the human's
  words are its ``message`` events (the root's task, and every further
  message the human sent), and everything else is what the Episodes did
  (goes, tool calls, commissions, credit, fits, stop decisions, reports).
- **A folder with its version tree**: an Episode folder ``<dir>/<name>`` whose
  versions are kept in ``<dir>/.versions/<name>/``
  (``episode_runtime/version_tree.py``). Its history is that tree.

So there is nothing to save, rewind or compress: the record and the tree are
only ever added to, by the runner and by ``version_tree.save``. Going back is
``/use <n>`` on a version; a run is never rewound. ``/resume`` lists sessions
from disk, and closing the interface leaves a run going in its own process.

Mixin bound onto ``OpenChiaCLIBase`` via the MRO. The shell's helpers are
imported lazily inside methods, never at module load (import cycle).
"""

from __future__ import annotations

import json
import os
import sys
import time
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Mapping, Optional

from episode_runtime.episode_folder import problems
from episode_runtime.folder_runner import RECORD, WORK
from episode_runtime.version_tree import STORE, VERSIONS, read_tree

# The repository: GPAL keeps every run record inside it (``python -m gpal`` refuses an --out outside it),
# so it is where sessions are looked for.
REPOSITORY = Path(__file__).resolve().parents[1]
# Directories that never hold a session: Python's caches and installed packages. A directory whose name
# begins with a dot is never walked either (a version store is read where it sits, never walked into).
_NEVER_SESSIONS = frozenset({"__pycache__", "node_modules", "venv"})
# How deep under the repository a run directory or a folder with a tree is looked for.
_DEPTH = 8
# Where ``python -m gpal`` keeps the wrapped tools' own files inside a run directory: never a session.
_RUN_STATE = "state"
_RUN_RESULT = "result.json"
_LISTED = 10
# The ``from`` a ``message`` event carries when the human typed it (see the module docstring of
# ``episode_runtime/folder_runner.py`` once the runner takes a message to a live run).
HUMAN = "human"
_ESTIMATOR = "yield_estimator"


def _say(text: str = "") -> None:
    from openchia_cli.cli_render import _cprint

    _cprint(text)


def _squash(text: str, limit: int = 120) -> str:
    """Collapse whitespace and cap to *limit* cells with an ellipsis."""
    text = " ".join(str(text).split())
    return text[: limit - 1] + "…" if len(text) > limit else text


def _ago(seconds_since_epoch: float) -> str:
    """How long ago, in the largest whole unit."""
    gone = max(0, int(time.time() - seconds_since_epoch))
    for size, unit in ((86_400, "d"), (3_600, "h"), (60, "m")):
        if gone >= size:
            return f"{gone // size}{unit} ago"
    return f"{gone}s ago"


# --- sessions on disk -------------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Session:
    """One session found on disk. ``kind`` is ``"run"`` (``path`` is the run directory) or ``"folder"``
    (``path`` is the Episode folder, its tree beside it). ``title`` is the run's task or the folder's name;
    ``detail`` says how it stands; ``changed`` is when it was last added to."""

    kind: str
    path: Path
    title: str
    detail: str
    changed: float


def _record_events(record: Path, start: int = 0) -> tuple[list[dict[str, Any]], int]:
    """The events of ``record`` from byte ``start`` on, and the byte after the last whole one.

    A last line without its line end is being written, or was cut short when a
    process ended; it is left for the next read. A line that holds no event
    is passed over: the history shows what the record holds and refuses nothing.
    """
    if not record.is_file():
        return [], start
    with record.open("rb") as held:
        held.seek(start)
        data = held.read()
    end = data.rfind(b"\n") + 1
    events = []
    for line in data[:end].split(b"\n"):
        try:
            event = json.loads(line.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            continue
        if isinstance(event, dict):
            events.append(event)
    return events, start + end


def _first_event(record: Path) -> dict[str, Any]:
    """The record's first event (the root's message), read without reading the rest."""
    with record.open("rb") as held:
        line = held.readline()
    try:
        event = json.loads(line.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return {}
    return event if isinstance(event, dict) else {}


def _task_of(message: Any) -> str:
    """The task a root's message carries, as ``gpal.run.root_message`` puts it."""
    if isinstance(message, Mapping):
        given = message.get("given")
        if isinstance(given, Mapping) and isinstance(given.get("task"), str):
            return given["task"]
    return ""


def run_session(run_dir: Path) -> Session:
    record = run_dir / RECORD
    first = _first_event(record)
    task = _task_of(first.get("message")) or "(no task in the record's first line)"
    ended = (run_dir / _RUN_RESULT).is_file()
    episode = Path(str(first.get("episode") or "?")).name
    detail = f"root {episode}, " + ("ended" if ended else "not ended")
    return Session("run", run_dir, task.strip().splitlines()[0] if task.strip() else task, detail, record.stat().st_mtime)


def folder_session(folder: Path) -> Session:
    store = folder.parent / STORE / folder.name
    numbers = [int(entry.stem) for entry in (store / VERSIONS).glob("*.json") if entry.stem.isdigit()]
    changed = max((entry.stat().st_mtime for entry in store.iterdir()), default=store.stat().st_mtime)
    detail = f"{len(numbers)} version{'s' if len(numbers) != 1 else ''}"
    return Session("folder", folder, folder.name, detail, changed)


def find_sessions(root: Path = REPOSITORY, depth: int = _DEPTH) -> list[Session]:
    """Every run directory and every folder with a version tree under ``root``, last changed first."""
    found: list[Session] = []
    base = len(root.parts)
    for here, dirs, files in os.walk(root):
        place = Path(here)
        if RECORD in files and (place / RECORD).stat().st_size:
            found.append(run_session(place))
            dirs[:] = [name for name in dirs if name != _RUN_STATE]
        store = place / STORE
        if STORE in dirs:
            for name in sorted(os.listdir(store)):
                if (store / name / VERSIONS).is_dir() and (place / name).is_dir():
                    found.append(folder_session(place / name))
        if len(place.parts) - base >= depth:
            dirs[:] = []
        dirs[:] = [name for name in dirs if not name.startswith(".") and name not in _NEVER_SESSIONS]
    return sorted(found, key=lambda session: session.changed, reverse=True)


def session_at(path: Path) -> Optional[Session]:
    """The session a path names: a run directory, or an Episode folder with a tree; None when it is neither."""
    path = path.expanduser().resolve()
    if (path / RECORD).is_file() and (path / RECORD).stat().st_size:
        return run_session(path)
    if (path.parent / STORE / path.name / VERSIONS).is_dir():
        return folder_session(path)
    return None


# --- whether an old session can still be loaded -----------------------------------------------------------------------


def _estimator_words(folder: Path) -> list[str]:
    """Plain sentences for each reason the folder's yield_estimator.py cannot load; empty when it loads."""
    if not folder.is_dir():
        return [f"{folder} is gone, so its yield_estimator.py cannot be loaded."]
    return [sentence for sentence in problems(folder) if _ESTIMATOR in sentence]


def recorded_folders(run_dir: Path, events: list[dict[str, Any]], root_folder: Path) -> dict[str, Optional[Path]]:
    """Each Episode the record began a run of, by its path in the tree, with the folder it ran from on disk
    (None when that folder is gone).

    The root ran from ``root_folder``. A child ran from a folder inside its
    parent's folder, or from one its parent's run wrote under the run
    directory's ``work/<parent's path>/<parent's run>/``, as the runner lays
    them out.
    """
    by_run: dict[Any, Optional[Path]] = {}
    found: dict[str, Optional[Path]] = {}
    for event in events:
        if event.get("event") != "message" or event.get("from") == HUMAN or not event.get("episode"):
            continue
        path, parent_run = str(event["episode"]), event.get("parent_run")
        if parent_run is None:
            folder: Optional[Path] = root_folder
        else:
            parent_path, _, name = path.rpartition("/")
            places = [run_dir / WORK / Path(*parent_path.split("/")) / str(parent_run) / name]
            if by_run.get(parent_run) is not None:
                places.insert(0, by_run[parent_run] / name)
            folder = next((place for place in places if place.is_dir()), None)
        by_run[event.get("run")] = folder
        found.setdefault(path, folder)
    return found


def run_problems(run_dir: Path, events: list[dict[str, Any]]) -> list[str]:
    """What stands in the way of the recorded run going on, in plain words; empty when nothing does.

    Each Episode folder the record ran has its yield_estimator.py loaded now:
    an old run's estimator may import what the repository no longer holds,
    and then that Episode can no longer be stopped by its own rule. The root
    is then asked through GPAL's own check, exactly as continuing would ask it.
    """
    from gpal.config import ConfigError
    from gpal.run import ROOT_FOLDER, run_to_continue
    from episode_runtime.episode_folder import EpisodeFolderError

    said = []
    for path, folder in recorded_folders(run_dir, events, ROOT_FOLDER).items():
        if folder is None:
            said.append(f"The folder {path} ran from is gone, so it cannot be loaded again; a continue starts it anew.")
            continue
        for sentence in _estimator_words(folder):
            said.append(
                f"The yield estimator of {path} ({folder / 'yield_estimator.py'}) cannot load, so that Episode cannot "
                f"go on by its own stop rule: {sentence}"
            )
    first = events[0] if events else {}
    if not said and first.get("parent_run") is None:
        try:
            run_to_continue(_task_of(first.get("message")), run_dir)
        except (ConfigError, EpisodeFolderError) as refused:
            said.append(f"This run cannot be continued: {refused}")
    return said


# --- the history as the record and the tree hold it -------------------------------------------------------------------


def is_human_message(event: Mapping[str, Any]) -> bool:
    """Whether the event is words the human sent: the root's task, or a message marked as the human's."""
    if event.get("event") != "message":
        return False
    return event.get("from") == HUMAN or event.get("parent_run") is None


def _human_words(event: Mapping[str, Any]) -> str:
    words = event.get("words")
    if isinstance(words, str):
        return words
    return _task_of(event.get("message")) or json.dumps(event.get("message"), ensure_ascii=False)


def _shown(value: Any, limit: int = 160) -> str:
    return _squash(value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, default=repr), limit)


_EVENT_LINES: dict[str, Callable[[Mapping[str, Any]], str]] = {
    "message": lambda e: f"commissioned in go {e.get('parent_go')}: {_shown(e.get('message'))}",
    "continued": lambda e: "continued in a later process",
    "go": lambda e: f"go {e.get('go')}: {_shown(e.get('outcome'))}",
    "tool_call": lambda e: f"go {e.get('go')} call {e.get('call')}: {e.get('tool')} {_shown(e.get('arguments'), 100)}",
    "tool_return": lambda e: (
        f"go {e.get('go')} call {e.get('call')}: {e.get('tool')} "
        + (f"raised {_shown(e['raised'], 100)}" if "raised" in e else f"returned {_shown(e.get('returned'), 100)}")
    ),
    "commission": lambda e: f"go {e.get('go')} commissions {_shown(e.get('commission'))}",
    "credit": lambda e: f"go {e.get('go')}: credit {e.get('credit_before')} -> {e.get('credit_after')}",
    "fit": lambda e: f"go {e.get('go')} fit: {_shown(e.get('fit'))}",
    "stop": lambda e: f"go {e.get('go')} stop: {_shown(e.get('stop'))}",
    "report": lambda e: f"reported, ended by {e.get('ended_by')}: {_shown(e.get('report'))}",
    "failed": lambda e: f"failed: {_shown(e.get('failed'))}",
}


def event_line(event: Mapping[str, Any]) -> str:
    """One line for a record event: the human's words as theirs, anything else under the Episode that did it."""
    if is_human_message(event):
        return f"[You] {_squash(_human_words(event), 400)}"
    episode = Path(str(event.get("episode") or "?")).name
    kind = str(event.get("event"))
    line = _EVENT_LINES.get(kind, lambda e: f"{kind}: {_shown(e)}")(event)
    return f"  {episode} {line}"


def version_line(node: Mapping[str, Any]) -> str:
    """One line for a version of a folder's tree: number, who made it, what it was made from, what changed."""
    said = (node.get("changed") or {}).get("said", "")
    made_from = node.get("from")
    source = f"from {made_from}" if made_from is not None else "first"
    evidence = len(node.get("evidence") or ())
    return f"  v{node['number']} by {node.get('by')} ({source}), {evidence} evidence: {_squash(said, 100)}"


# --- the mixin --------------------------------------------------------------------------------------------------------


class CLISessionMixin:
    """The session the conversation is about: none (plain words start a new run of GPAL's root), a run
    directory followed through its record, or a folder with its version tree."""

    session: Optional[Session] = None
    conversation_history: list
    _record_read_to: int = 0

    # -- opening and closing -----------------------------------------------------------------------------------------

    def _open_session(self, session: Session) -> None:
        """Make ``session`` the conversation's, its history read from disk."""
        self.session = session
        self.session_start = datetime.now()
        self._record_read_to = 0
        self.conversation_history = []
        if session.kind == "run":
            self._follow_record()
        else:
            self.conversation_history = read_tree(session.path)

    def _follow_record(self) -> list[dict[str, Any]]:
        """The events added to the open run's record since the last read, appended to the history."""
        session = self.session
        if session is None or session.kind != "run":
            return []
        events, self._record_read_to = _record_events(session.path / RECORD, self._record_read_to)
        self.conversation_history.extend(events)
        return events

    def new_session(self, silent: bool = False) -> None:
        """Leave the open session. Nothing is written or stopped: a run goes on in its own process."""
        left = self.session
        self.session = None
        self.session_start = datetime.now()
        self._record_read_to = 0
        self.conversation_history = []
        if silent:
            return
        if left is not None and left.kind == "run":
            _say(f"  Left the run in {left.path}; if it is running it goes on in its own process.")
        _say("  New session: plain words now start a new run of GPAL's root; /open <folder> works on a folder.")

    # -- /resume -----------------------------------------------------------------------------------------------------

    def _list_recent_sessions(self, limit: int = _LISTED) -> list[Session]:
        return find_sessions()[:limit]

    def _show_recent_sessions(self, *, limit: int = _LISTED) -> bool:
        """List sessions found on disk; False when there are none."""
        sessions = self._list_recent_sessions(limit=limit)
        if not sessions:
            return False
        _say()
        _say("  Sessions on disk (run directories, and folders with their version trees):")
        _say()
        for index, session in enumerate(sessions, start=1):
            where = os.path.relpath(session.path, REPOSITORY)
            _say(f"  {index:<3} {session.kind:<6} {_squash(session.title, 48):<48} {session.detail:<22} "
                 f"{_ago(session.changed):<9} {where}")
        _say()
        _say("  /resume <number> or /resume <path> picks one up.")
        return True

    def _handle_resume_command(self, cmd_original: str) -> None:
        """``/resume`` lists sessions and arms a bare-number reply; ``/resume <number|path>`` opens one."""
        parts = (cmd_original or "").strip().split(None, 1)
        target = parts[1].strip().strip("<>[]\"'") if len(parts) > 1 else ""
        self._pending_resume_sessions = None
        if not target:
            if self._show_recent_sessions():
                self._pending_resume_sessions = self._list_recent_sessions()
            else:
                _say(f"  No run directory or folder with a version tree under {REPOSITORY}.")
            return
        if target.isdigit():
            listed = self._list_recent_sessions()
            index = int(target)
            if not 1 <= index <= len(listed):
                _say(f"  There is no session {index}; /resume lists them.")
                return
            session: Optional[Session] = listed[index - 1]
        else:
            path = Path(target).expanduser()
            session = session_at(path if path.is_absolute() else Path.cwd() / path)
            if session is None:
                _say(f"  {target} is neither a run directory (it holds no {RECORD}) nor a folder with a version tree.")
                return
        self._resume(session)

    def _resume(self, session: Session) -> None:
        if self.session is not None and self.session.path == session.path:
            _say("  That session is already open.")
            return
        if self.session is not None:
            self.new_session(silent=True)
        self._open_session(session)
        if session.kind == "run":
            human = sum(1 for event in self.conversation_history if is_human_message(event))
            _say(f"  Resumed the run in {session.path}: {len(self.conversation_history)} events, {human} from you; "
                 f"{session.detail}.")
            said = run_problems(session.path, self.conversation_history)
        else:
            _say(f"  Opened {session.path} with its version tree: {session.detail}.")
            said = [
                f"The yield estimator of {session.path.name} cannot load, so a run of it cannot be stopped by its own "
                f"rule until it is changed: {sentence}"
                for sentence in _estimator_words(session.path)
            ]
        for sentence in said:
            _say(f"  ⚠ {sentence}")
        _say("  /history shows it.")

    def _consume_pending_resume_selection(self, text: str) -> bool:
        """Take a bare number typed right after a bare ``/resume`` as the pick; one chance only."""
        pending = getattr(self, "_pending_resume_sessions", None)
        self._pending_resume_sessions = None
        if not pending or not isinstance(text, str) or not text.strip().isdigit():
            return False
        index = int(text.strip())
        if not 1 <= index <= len(pending):
            _say(f"  There is no session {index}; /resume lists them.")
            return True
        self._resume(pending[index - 1])
        return True

    # -- what the session holds --------------------------------------------------------------------------------------

    def show_history(self) -> None:
        """The open session's history: a run's record event by event, or a folder's version tree."""
        session = self.session
        if session is None:
            if not self._show_recent_sessions():
                _say("  Nothing is open, and there is no session on disk yet.")
            return
        if session.kind == "run":
            self._follow_record()
            _say(f"  The record of {session.path}:")
            for event in self.conversation_history:
                _say(event_line(event))
            return
        _say(f"  The version tree of {session.path}:")
        for node in read_tree(session.path):
            _say(version_line(node))

    def _show_session_status(self) -> None:
        session = self.session
        lines = ["OpenChia session", ""]
        if session is None:
            lines.append("Open:      nothing (plain words start a new run of GPAL's root)")
        else:
            lines += [f"Open:      {session.kind} {session.path}", f"Title:     {session.title}",
                      f"Standing:  {session.detail}", f"Changed:   {_ago(session.changed)}"]
            if session.kind == "run":
                self._follow_record()
                human = sum(1 for event in self.conversation_history if is_human_message(event))
                lines.append(f"Record:    {len(self.conversation_history)} events, {human} from you")
        for label, value in (("Model", getattr(self, "model", None)), ("Provider", getattr(self, "provider", None))):
            if value:
                lines.append(f"{label + ':':<10} {value}")
        _say("\n".join(lines))

    def _show_status(self) -> None:
        """One startup line: the model and what is open."""
        session = self.session
        model = getattr(self, "model", None) or "no model set (/model)"
        opened = f"{session.kind} {session.title}" if session is not None else "nothing open"
        _say(f"  {model} · {_squash(opened, 60)}")

    # -- prompts and exit --------------------------------------------------------------------------------------------

    def _persist_prompt_summary(self, icon: str, label: str, detail: str, outcome: str) -> None:
        """Print a one-line scrollback summary of a resolved modal prompt (approval/clarify
        panels vanish on repaint); gated by ``display.persist_prompts``."""
        from openchia_cli.banner import _DIM, _RST
        from openchia_cli.cli_config_load import load_cli_config

        if not load_cli_config().get("display", {}).get("persist_prompts", True):
            return
        detail, outcome = (_squash(s) for s in (detail, outcome))
        _say(f"\n{_DIM}{icon} {label}: {detail} → {outcome}{_RST}")

    def _clear_terminal_on_exit(self) -> None:
        """Clear screen and scrollback so nothing is stranded above the exit summary; only after
        prompt_toolkit has restored the terminal, and only on a console."""
        stream = sys.stdout
        if stream is None or not stream.isatty():
            return
        stream.write("\033[3J\033[2J\033[H")
        stream.flush()

    def _print_exit_summary(self, clear_screen: bool = True) -> None:
        """How to pick the session up again. Nothing is saved here: the record and the tree are already on disk."""
        if clear_screen:
            self._clear_terminal_on_exit()
        print()
        session = self.session
        if session is None:
            print("Goodbye.")
            return
        print("Pick this session up again in openchia with:")
        print(f"  /resume {session.path}")
        print()
        print(f"Session:   {session.kind} {session.path}")
        print(f"Title:     {session.title}")
        if session.kind == "run":
            self._follow_record()
            human = sum(1 for event in self.conversation_history if is_human_message(event))
            print(f"Record:    {len(self.conversation_history)} events, {human} from you")
            print("A run that is still going goes on in its own process; closing the interface does not stop it.")
        else:
            print(f"Versions:  {session.detail}")
