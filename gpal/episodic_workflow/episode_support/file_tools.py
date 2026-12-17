"""Reading, writing, changing and searching files: one step each, with no model.

These are the editing tools of the Hermes code this repository grew from, wrapped
here so that an Episode calls each as a library function of GPAL's own, the way
``terminal_command`` wraps its terminal tool. No agent runs and nothing loops:
one call does one thing to one file and answers with what it did. An Episode
whose go has to look at a file, write one or change one binds these and makes
that one step in the go, so the step is the Episode's own, with its credit, its
yield estimator and its messages around it.

A path is taken from the run's working folder unless it is absolute. Each call
acts in ``supplied("terminal")``, the run's terminal setting, and keeps the
tools' own files under ``supplied("state_dir")``, as ``run_command`` does.

What a call answers is small on purpose. ``read_file`` gives at most the lines
asked for, each with its number, and says how many lines the file has, so a
long file is read in parts and the part wanted is found with ``search_files``
first. Nothing here counts as a command of the run: a number is a measured
result only where ``run_command`` printed it.

A write or a patch of a Python file comes back tested: the file as the edit left
it is read by ``static_reading_of_file`` (whether it compiles, names nothing
defines, imports that cannot work whichever Python runs it), which asks no
model and runs nothing of the file. An editing step used to be followed by a loop that ran or linted what
it wrote; without one, an Episode could write the same broken file go after go
and never learn it did not compile. With the test in the same go as the edit,
the next go chooses with the result in front of it.
"""

from __future__ import annotations

import asyncio
import json
import os
import re
from pathlib import Path
from typing import Any

from gpal.episodic_workflow.episode_support.episode_folder_static import static_reading_of_file
from gpal.episodic_workflow.episode_support.terminal_command import acting_in
from episode_runtime.episode_folder_run import supplied

# The most lines one read answers with when the call names no number; a longer file is read in parts.
LINES_AT_ONCE = 400
def line_said(path: Path, number: int) -> str:
    """ " (that line reads: <the line>)" for line ``number`` of the file at ``path``, whole, its indent left off;
    "" when the file cannot be read or has no such line. A message that names a line of an
    Episode's file says the line with it: the file is shown to whoever wrote it without line numbers, and a designing
    Episode told only "task.py line 160" read around that line 26 times in one run to find it."""

    try:
        lines = Path(path).read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return ""
    if not 1 <= number <= len(lines) or not lines[number - 1].strip():
        return ""
    text = lines[number - 1].strip()
    return f" (that line reads: {text})"
# The most matches one search answers with when the call names no number.
MATCHES_AT_ONCE = 50


async def read_file(path: str, first_line: int = 1, lines: int = LINES_AT_ONCE) -> dict:
    """``{"path", "found", "text", "first_line", "lines_in_file", "cut", "error"}``: ``lines`` lines of the file at
    ``path`` from ``first_line`` (counted from 1), in "text" each as ``<number>|<line>``; "lines_in_file", how many
    it has; "cut", True when it has more after those; when it cannot be read, "found" False, "text" "" and "error"
    why. For example ``await tools["read_file"]("notes.txt")`` gives ``{"path": "notes.txt", "found": True,
    "text": "1|rows: 7", "first_line": 1, "lines_in_file": 1, "cut": False, "error": None}``."""
    answered = await _call("read_file_tool", path=path, offset=int(first_line), limit=int(lines))
    return {
        "path": path,
        "found": not answered.get("not_found") and not answered.get("error"),
        "text": answered.get("content") or "",
        "first_line": int(first_line),
        "lines_in_file": answered.get("total_lines"),
        "cut": bool(answered.get("truncated")),
        "error": answered.get("error"),
    }


async def read_text(path: str) -> dict:
    """``{"path", "found", "text", "error"}``: the whole text of the file at ``path`` exactly as it is written, with no
    line numbers, no line shortened and nothing cut, for code that has to see a file as whoever reads it afterwards
    will (a judge reading what is handed in). ``read_file`` shortens a line past 2000 characters, so a table written as
    one line of JSON came back as its first part only. When it cannot be read as text, "found" is False, "text" is ""
    and "error" says why. For example ``await tools["read_text"]("answer.txt")`` gives ``{"path": "answer.txt",
    "found": True, "text": "{\"answer\": \"B\"}", "error": None}``."""
    terminal = dict(supplied("terminal"))
    state_dir = Path(supplied("state_dir"))
    answered = await asyncio.to_thread(_read_raw, path, terminal, state_dir)
    text = answered.get("content")
    found = isinstance(text, str) and not answered.get("error")
    return {
        "path": path,
        "found": found,
        "text": text if found else "",
        "error": None if found else str(answered.get("error") or f"{path} could not be read as text"),
    }


async def write_file(path: str, text: str) -> dict:
    """``{"path", "written", "error", "tested"}``: ``text`` written as the whole file at ``path`` (folders above it
    are made); "written", how many bytes went in, or None with "error" saying why. "tested", for a ``.py`` file, is
    what reading it without running it says: ``{"clean", "problems", "cannot_read"}``, every problem
    ``{"line", "what", "text"}`` (it does not compile, uses a name nothing defines, or imports a file that is not
    there) and everything that could not be read; or
    ``{"could_not_test": why}``; None for any other file. For example
    ``await tools["write_file"]("calc.py", "x = y")`` gives ``{"path": "calc.py", "written": 5, "error": None,
    "tested": {"clean": False, "problems": [{"line": 1, "what": "y is used here, and nothing defines it: ...",
    "text": "x = y"}], ...}}``."""
    answered = await _call("write_file_tool", path=path, content=text)
    written, error = answered.get("bytes_written"), _error(answered)
    # The wrapped tool answers a write to a path that is a folder as written, and writes nothing: said here as what
    # it is, so an Episode is never told a file is there when none is.
    resolved = answered.get("resolved_path")
    if error is None and isinstance(resolved, str) and os.path.isdir(resolved):
        error = f"{path} is a folder, not a file: nothing was written"
    made = isinstance(written, int) and error is None
    # A write that failed says how many bytes went in as 0; here it is None, so "written" alone tells whether it was.
    return {
        "path": path,
        "written": written if made else None,
        "error": error,
        "tested": await _tested(path, answered) if made else None,
    }


async def patch_file(path: str, old: str, new: str) -> dict:
    """``{"path", "changed", "diff", "error", "tested"}``: ``old``, text that stands exactly once in the file at
    ``path``, replaced by ``new``; "changed" True with the change as a unified "diff", or False with "diff" "" and
    "error" saying why (``old`` is not there or is there more than once, or there is no such file); "tested" as
    write_file gives it. For example ``await tools["patch_file"]("calc.py", "x = y", "x = 2")`` gives
    ``{"path": "calc.py", "changed": True, "diff": "--- a/... -x = y +x = 2", "error": None,
    "tested": {"clean": True, ...}}``."""
    answered = await _call("patch_tool", mode="replace", path=path, old_string=old, new_string=new)
    changed = bool(answered.get("success"))
    return {
        "path": path,
        "changed": changed,
        "diff": answered.get("diff") or "",
        "error": None if changed else _error(answered),
        "tested": await _tested(path, answered) if changed else None,
    }


async def search_files(pattern: str, path: str = ".", name: str | None = None, most: int = MATCHES_AT_ONCE) -> dict:
    """``{"pattern", "matches", "count", "error", "unfinished"}``: the lines that hold ``pattern``, a regular expression, in the
    files under ``path`` whose names fit the glob ``name`` when one is given, at most ``most``, each
    ``{"path": the file's absolute path, "line": its number, "text"}``; "count", how many lines hold it, all of them,
    so a count above the matches says how many were not brought back; "error", why
    the search failed (a pattern that is no regular expression); "unfinished", None for a search that went through
    every file, and for one the wrapped tool stopped early (it timed out) what it said of that, whole ("truncated",
    "limit_reason", "total_count_is_lower_bound", "warning"): the count is then only a lower bound. For example
    ``await tools["search_files"]("rows above", name="*.py")`` gives ``{"pattern": "rows above", "matches":
    [{"path": "/.../count.py", "line": 12, "text": "print('rows above 2.0:', n)"}], "count": 1, "error": None, "unfinished": None}``."""
    # The wrapped tool counts only the lines it gathers for the limit it is given, so a count that fills the limit may
    # have more behind it: it is asked again with twice the limit until it counts fewer than it was allowed.
    limit = max(int(most), 1)
    while True:
        answered = await _call("search_tool", pattern=pattern, path=path, file_glob=name, limit=limit)
        count = answered.get("total_count")
        if not isinstance(count, int) or count < limit:
            break
        limit *= 2
    found = _matches(answered)
    return {
        "pattern": pattern,
        "matches": found[: int(most)],
        "count": max(count, len(found)) if isinstance(count, int) else len(found),
        "error": _error(answered),
        "unfinished": _unfinished(answered),
    }


# What the wrapped search tool says when it stopped before it had gone through every file.
_STOPPED_EARLY = ("truncated", "limit_reason", "total_count_is_lower_bound")
_SAID_OF_IT = (*_STOPPED_EARLY, "warning", "_hint")


def _unfinished(answered: dict) -> dict | None:
    """Everything the wrapped tool said of a search that stopped early, or None when it said nothing of the kind."""
    if not any(answered.get(piece) for piece in _STOPPED_EARLY):
        return None
    return {piece: answered[piece] for piece in _SAID_OF_IT if piece in answered}


# A line found, in the wrapped tool's dense form: two spaces, its number, a colon and a space, and its text.
_DENSE_ROW = re.compile(r"^  (\d+): (.*)$")


def _matches(answered: dict) -> list[dict]:
    """Each line the wrapped search tool found, ``{"path", "line", "text"}``. From five lines up it answers them in a
    dense text, "matches_text", each file's path on a line of its own and each line found under it as
    ``  <number>: <text>``, in place of its list "matches"; both are read, so the lines come back however many."""

    listed = [
        {"path": match.get("path"), "line": match.get("line"), "text": match.get("content")}
        for match in answered.get("matches") or []
        if isinstance(match, dict)
    ]
    path, dense = None, []
    for row in (answered.get("matches_text") or "").splitlines():
        found = _DENSE_ROW.match(row)
        if found and path is not None:
            dense.append({"path": path, "line": int(found.group(1)), "text": found.group(2)})
        elif not found:
            path = row
    return listed + dense


async def _call(tool: str, **arguments: Any) -> dict:
    terminal = dict(supplied("terminal"))
    state_dir = Path(supplied("state_dir"))
    return await asyncio.to_thread(_run, tool, arguments, terminal, state_dir)


# The wrapped tools refuse to overwrite a file the same agent conversation has not read whole. Here every call is a
# task of its own with no conversation, so every overwrite would be refused; the Episode that writes has been shown
# what it overwrites by its own summary, so that guard is switched off for the process, as HERMES_HOME is set.
_NO_CONVERSATION_GUARD = "HERMES_DISABLE_FILE_STATE_GUARD"


def _run(tool: str, arguments: dict, terminal: dict, state_dir: Path) -> dict:
    os.environ[_NO_CONVERSATION_GUARD] = "1"
    with acting_in(state_dir, terminal) as task_id:
        from tools import file_tools

        answered = getattr(file_tools, tool)(task_id=task_id, **arguments)
    try:
        value = json.loads(answered) if isinstance(answered, str) else answered
    except ValueError:
        return {"error": str(answered)}
    return value if isinstance(value, dict) else {"error": str(answered)}


def _read_raw(path: str, terminal: dict, state_dir: Path) -> dict:
    with acting_in(state_dir, terminal) as task_id:
        from tools import file_tools

        read = file_tools._get_file_ops(task_id).read_file_raw(path)
    if getattr(read, "is_binary", False) and not read.error:
        return {"error": f"{path} is not a text file"}
    return {"content": read.content, "error": read.error}


async def _tested(path: str, answered: dict) -> dict | None:
    """What the reading of the file an edit just made says of it:
    ``{"clean", "problems", "cannot_read"}``, every problem ``{"line", "what", "text"}`` and everything that could not
    be read;
    ``{"could_not_test"}`` in one sentence when the file could not be read; None when it is not Python."""
    if not path.endswith(".py"):
        return None
    terminal = dict(supplied("terminal"))
    return await asyncio.to_thread(_test, answered.get("resolved_path"), terminal.get("backend", "local"))


def _test(resolved: Any, backend: str) -> dict:
    # The tool answers with the path it wrote, so the file read is the one written, wherever the path was taken from.
    if backend != "local":
        return {"could_not_test": f"The file is in the run's {backend} terminal, not on this machine, so it was not read."}
    if not isinstance(resolved, str):
        return {"could_not_test": "The tool did not say which path it wrote, so the file was not read."}
    try:
        reading = static_reading_of_file(resolved)
    # The edit stands whatever the reading meets: a file gone, or a finder of another package raising on a name.
    except Exception as exc:
        return {"could_not_test": f"Reading {resolved} raised {type(exc).__name__}: {exc}, so it was not tested."}
    return {"clean": reading["clean"], "problems": reading["problems"], "cannot_read": reading["cannot_read"]}


def _error(answered: dict) -> str | None:
    error = answered.get("error")
    return str(error) if error else None
