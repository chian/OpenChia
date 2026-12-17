"""The approval request of a command an Episode runs, carried between the run's process and the interface.

A run is always its own ``python -m gpal`` process; the human sits at the
interface, another process that follows the run. When the interface starts or
follows a run it names a folder in the run's directory through
``OPENCHIA_APPROVALS`` (``env_for``) and keeps its approval settings there. In
the run's process a command that needs approval is written into that folder as
a request, and the command waits for the answer; the answer goes back to the
command as its result, recorded like any other, so the Episode's credit, not the
prompt, decides what it does next. Without the variable (a benchmark run, or any
run started with ``python -m gpal`` alone) no human can answer, and the
configured mode applies.

The folder::

    settings.json        the interface's: {"approvals": {...}, "command_allowlist": [...]}
    granted.json         the keys the human granted for the whole run ("session")
    asked/<id>.json      one request
    answered/<id>.json   its settlement, made once: the human's answer, or the run's own
                         word that nobody answered when its wait ended first

A settlement is created by hard-linking a finished file into place, which fails
when one is there already, so whichever side settles first is the answer and the
other learns it was too late. Nothing here reads a config: the run's side and the
interface's side each bring their own.
"""

from __future__ import annotations

import json
import os
import time
import uuid
from pathlib import Path
from typing import Any, Iterable

from utils import atomic_json_write, read_json_or_empty

APPROVALS_ENV = "OPENCHIA_APPROVALS"
# Under a run's directory.
FOLDER = "approvals"
SETTINGS = "settings.json"
GRANTED = "granted.json"
ASKED = "asked"
ANSWERED = "answered"
CHOICES = ("once", "session", "always", "deny")
_POLL_SECONDS = 0.25


# --- Both sides -----------------------------------------------------------------------------------------------------

def bridge_dir() -> Path | None:
    """The approval folder this process answers through; None when no interface follows the run."""
    named = os.environ.get(APPROVALS_ENV, "").strip()
    return Path(named) if named else None


def read_settings(folder: Path) -> dict:
    """The interface's approval settings as last written; empty before it wrote any."""
    return read_json_or_empty(folder / SETTINGS)


def granted(folder: Path) -> set[str]:
    """The approval keys the human granted for the whole run."""
    keys = read_json_or_empty(folder / GRANTED).get("keys") or []
    return {key for key in keys if isinstance(key, str)}


def _settle(folder: Path, request_id: str, settlement: dict) -> bool:
    """Create ``answered/<request_id>.json`` unless a settlement is there already; True when this one is it."""
    answered = folder / ANSWERED
    answered.mkdir(parents=True, exist_ok=True)
    final = answered / f"{request_id}.json"
    staged = answered / f".{request_id}.{uuid.uuid4().hex}.tmp"
    staged.write_text(json.dumps({**settlement, "settled_at": time.time()}, ensure_ascii=False), encoding="utf-8")
    try:
        os.link(staged, final)
        return True
    except FileExistsError:
        return False
    finally:
        staged.unlink(missing_ok=True)


# --- The run's side -------------------------------------------------------------------------------------------------

def ask(folder: Path, request: dict, *, timeout: float, interrupted=lambda: False) -> dict:
    """Write ``request`` and wait for its settlement, at most ``timeout`` seconds.

    Returns ``{"choice", "by", "reason"}`` as the interface answered, or
    ``{"choice": None, "unanswered": <why>}`` when the wait ended first (``"timeout"``,
    or ``"interrupted"`` when ``interrupted()`` turned true).
    """
    request_id = uuid.uuid4().hex
    asked = folder / ASKED
    asked.mkdir(parents=True, exist_ok=True)
    atomic_json_write(asked / f"{request_id}.json", {**request, "id": request_id, "asked_at": time.time(),
                                                     "pid": os.getpid()})
    final = folder / ANSWERED / f"{request_id}.json"
    deadline = time.monotonic() + max(timeout, 0)
    while True:
        if final.is_file():
            return read_json_or_empty(final)
        why = "interrupted" if interrupted() else "timeout" if time.monotonic() >= deadline else None
        if why is not None and _settle(folder, request_id, {"choice": None, "unanswered": why}):
            return {"choice": None, "unanswered": why}
        if why is not None:
            # The human's answer landed between the check and the settlement: it is the answer.
            return read_json_or_empty(final)
        time.sleep(_POLL_SECONDS)


# --- The interface's side -------------------------------------------------------------------------------------------

def env_for(run_dir: str | os.PathLike[str]) -> dict[str, str]:
    """What the interface adds to the environment of a run it starts, so the run's requests reach it."""
    return {APPROVALS_ENV: str(Path(run_dir).resolve() / FOLDER)}


def write_settings(folder: Path, *, approvals: dict, command_allowlist: Iterable[str]) -> None:
    """Hand the run the interface's ``approvals`` block and permanent allowlist; read at every check."""
    folder.mkdir(parents=True, exist_ok=True)
    atomic_json_write(folder / SETTINGS, {"approvals": dict(approvals),
                                          "command_allowlist": sorted(set(command_allowlist))})


def grant(folder: Path, keys: Iterable[str]) -> None:
    """Grant ``keys`` for the rest of the run (the human chose "session" or "always")."""
    atomic_json_write(folder / GRANTED, {"keys": sorted(granted(folder) | set(keys))})


def pending(folder: Path) -> list[dict]:
    """The requests not yet settled, oldest first."""
    asked = folder / ASKED
    if not asked.is_dir():
        return []
    settled = {path.stem for path in (folder / ANSWERED).glob("*.json")}
    waiting = [read_json_or_empty(path) for path in asked.glob("*.json") if path.stem not in settled]
    return sorted((request for request in waiting if request.get("id")), key=lambda r: r.get("asked_at", 0))


def answer(folder: Path, request_id: str, choice: str, *, by: str = "human", reason: str | None = None) -> bool:
    """Settle one request with ``choice`` (one of ``CHOICES``); False when it was settled already (the run's wait
    ended first), so the interface can say the answer came too late."""
    if choice not in CHOICES:
        raise ValueError(f"an approval answer is one of {', '.join(CHOICES)}, not {choice!r}")
    return _settle(folder, request_id, {"choice": choice, "by": by, "reason": reason})


def settlement(folder: Path, request_id: str) -> dict[str, Any] | None:
    """How a request was settled; None while it waits."""
    final = folder / ANSWERED / f"{request_id}.json"
    return read_json_or_empty(final) if final.is_file() else None
