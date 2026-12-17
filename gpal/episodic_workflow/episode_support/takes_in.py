"""A prebuilt test of whether a built Episode takes in what its parent has learned and passes it.

A root has the designing Episode write a child Episode folder and then runs it,
often more than once, passing in each time what it has learned since. Records
show that intake failing: a root put "paper_id", "known_quote" and
"search_hint" under "given" and the run was refused before its first go, since
the folder's ACCEPTS did not list them, so the Episode never had those facts;
another passed the places of its saved search results to an Episode that had
no way to read them; a third squeezed named papers into the words of its
question, having nowhere else to put them. It is the root's to decide what to
pass; a built Episode must be able to take it in.

A folder's ACCEPTS names the pieces it knows by name; the check of a message
takes any other piece too, so the root passes what it has learned under names
of its own, as roots did. So a run request is made of the message a run of the
folder is sent, with pieces under "given" that the folder was not told of, of
the kinds roots passed (an identifier, a passage already found, a hint about
how to use a tool, the place of something saved). Their names and values are
drawn from the folder's own content (``pieces_for``), so they differ from
folder to folder and change with every change to it: naming them in ACCEPTS,
or writing them into a file, earns nothing.

Code checks two things of each piece: that the request was taken, by the
runner's own check of a message (``message_problems``) and by the folder's
read_from_parent; and that the piece's value was in front of the Episode's
model on its first ask, in the words that ask handed over, as scripted goes
capture them. Each piece is judged by itself, so the share, the pieces met
over the pieces sent, is the same whatever order they stand in.

What a piece not met is said with is worked out by code from what the test
saw: the piece and its value, whole, and the refusal in the runner's own
words, or where the piece was lost on its way to the ask (what read_from_parent
gave, the summary that go was handed, the ask). Whether a piece is still shown
on the next go's ask is counted, not judged.

Nothing here raises whatever the folder does, but ``TakesInNotMade`` when there
is nothing to try; nothing returned holds a go, a call or an ask, only counts
and plain sentences, small and JSON-storable.
"""

from __future__ import annotations

import asyncio
import copy
import json
from pathlib import Path
from typing import Any, Mapping, Optional

from gpal.episodic_workflow.episode_support.episode_graders import CRITERIA
from gpal.episodic_workflow.episode_support.information_flow import line_stands
from gpal.episodic_workflow.episode_support.scripted_goes import scripted_goes
from gpal.episodic_workflow.episode_support.seen_lines import cut, shown
from episode_runtime.episode_folder import EpisodeFolder, EpisodeFolderError, content_hash, load, release
from episode_runtime.episode_folder_messages import message_problems

__all__ = ["LEVEL", "NAME", "READS", "TakesInNotMade", "pieces_for", "takes_in", "takes_in_made"]

# The test's name in the table of prebuilt tests, and its level: how far the folder meets what its request hands it,
# the share the designing Episode's credit keeps a fixed fraction for.
NAME = "takes_in_what_it_is_handed"
LEVEL = CRITERIA

TASK, EPISODE, READER, SUMMARY = "task.py", "episode.py", "messages/read_from_parent.py", "messages/internal_summary.py"
# What decides whether a piece is taken and shown: the check of a message and read_from_parent, the summary the go
# is handed, what the task shows its model, and the tools it is bound to ask with.
READS = (TASK, EPISODE, READER, SUMMARY)
# What a folder that does not load is said to need, in the words of the table of prebuilt tests.
_LOADS = "the folder loads"

# Scripted goes made with the pieces: the first ask, and the next go's ask, which is counted only.
_GOES = 2
# How many characters of the folder's content hash mark its pieces.
_MARK = 8


class TakesInNotMade(Exception):
    """The test could not be made of this folder, for no fault of what it does with the pieces; ``why`` says why."""

    def __init__(self, why: str) -> None:
        super().__init__(why)
        self.why = why


def pieces_for(path: Any) -> dict[str, str]:
    """The pieces sent to the folder at ``path``: one of each kind roots passed, each name and value holding a mark
    drawn from the folder's content, and each value with no double quote, so it stands the same written plainly and
    written as JSON."""
    mark = content_hash(path)[:_MARK]
    return {
        f"paper_id_{mark}": f"{int(mark, 16) % 10**9:09d}",
        f"known_quote_{mark}": f"the nightly import {mark} stopped after the schema change, when the feeds table lost its date column",
        f"search_hint_{mark}": f"the search tool {mark} matches whole words only, so search for one word at a time",
        f"saved_results_{mark}": f"runs/saved/search_results_{mark}.json",
    }


# -- what is looked for -------------------------------------------------------------------------------------------


def _texts(value: Any) -> list[str]:
    """The texts a piece's value is looked for by: each text and number it holds, as written."""
    if isinstance(value, str):
        return [value] if value.strip() else []
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return [json.dumps(value)]
    if isinstance(value, Mapping):
        return [text for inner in value.values() for text in _texts(inner)]
    if isinstance(value, (list, tuple)):
        return [text for inner in value for text in _texts(inner)]
    return []


def _stands(value: Any, place: Any) -> bool:
    """Whether every text of ``value`` stands in ``place``, as a line stands where ``information_flow`` follows it."""
    return all(line_stands(text, place) for text in _texts(value))


def _held(name: str, value: Any) -> str:
    return f"The request held {json.dumps(name, ensure_ascii=False)}: {shown(value)}."


# -- the readings ---------------------------------------------------------------------------------------------------


def _with(message: Mapping[str, Any], pieces: Mapping[str, Any]) -> dict[str, Any]:
    """``message`` with ``pieces`` under "given", beside what it gives there."""
    sent = copy.deepcopy(dict(message))
    sent["given"] = {**dict(sent.get("given") or {}), **copy.deepcopy(dict(pieces))}
    return sent


def _first_asks(run: Mapping[str, Any]) -> tuple[Optional[Mapping], Optional[Mapping]]:
    """The first ask of the goes, and the first ask of a later go."""
    asks = [ask for ask in run["shown"] if isinstance(ask, Mapping)]
    first = asks[0] if asks else None
    later = next((ask for ask in asks if first is not None and ask["go"] > first["go"]), None)
    return first, later


def _where_lost(folder: EpisodeFolder, message: Mapping[str, Any], run: Mapping[str, Any], go: int, value: Any) -> str:
    """Where a piece taken stopped on its way to the ask of ``go``: what read_from_parent gave, the summary that go was
    handed, or the ask. These parts already ran in their time on this message in the scripted goes."""
    parts = folder.parts
    try:
        given = parts["read_from_parent"].read_from_parent(copy.deepcopy(dict(message)))
        if not _stands(value, given):
            return READER
        outcomes = [copy.deepcopy(entry["outcome"]) for entry in run["goes"] if entry["go"] < go]
        summary = parts["internal_summary"].internal_summary(copy.deepcopy(given), outcomes)
    except Exception:  # the folder's code, which ran in the scripted goes: where it stopped is then not said
        return TASK
    return TASK if _stands(value, summary) else SUMMARY


_LOST_WORDS = {
    READER: "read_from_parent did not keep it",
    SUMMARY: "it stood in what read_from_parent gave, not in the summary go {go} was handed",
    TASK: "it stood in the summary go {go} was handed, and the ask did not show it",
}


async def _goes(folder: EpisodeFolder, message: Mapping[str, Any]) -> dict[str, Any]:
    try:
        return await scripted_goes(folder, message, goes=_GOES)
    except (Exception, SystemExit) as exc:  # the folder's code let loose in scripted goes
        raise TakesInNotMade(f"scripted goes could not be made: {type(exc).__name__}: {exc}") from None


def _refused(pieces: Mapping[str, Any], words: str) -> dict[str, dict[str, Any]]:
    return {name: {"taken": False, "shown": False, "file": READER, "value": value, "after": (_REFUSED, words)} for name, value in pieces.items()}


# How a piece not met came out, each with the words its line says after the piece.
_REFUSED, _NO_ASK, _LOST = "refused", "no_ask", "lost"


def _line(name: str, row: Mapping[str, Any]) -> str:
    """What a piece not met is said with: the piece and its value, and the refusal or where it was lost."""
    how, words = row["after"]
    after = {
        _REFUSED: lambda: f"Your read_from_parent.py refused it: {cut(words)}",
        _NO_ASK: lambda: f"It was taken. No go asked the model after it: {cut(words)}",
        _LOST: lambda: f"It was taken. {words}",
    }[how]()
    return f"{_held(name, row['value'])} {after}"


async def _reading(folder: EpisodeFolder, message: Any, pieces: Optional[Mapping[str, Any]]) -> dict[str, Any]:
    """Per piece sent, whether it was taken and shown, with what a piece not met is said with; and the counts."""
    if not isinstance(message, Mapping) or not isinstance(message.get("given", {}), Mapping):
        raise TakesInNotMade("the message a run of the folder is sent is not a dict with a dict under given")
    given = message.get("given") or {}
    pieces = {name: value for name, value in dict(pieces_for(folder.path) if pieces is None else pieces).items() if name not in given and _texts(value)}
    if not pieces:
        raise TakesInNotMade("no piece to send: every piece is already under given in the message, or holds no text to look for")
    before = message_problems(folder, copy.deepcopy(dict(message)))
    if before:
        raise TakesInNotMade("the request without the pieces is refused already, as a run refuses it: " + " ".join(before))
    sent = _with(message, pieces)
    numbers: dict[str, Any] = {"pieces": len(pieces), "first_ask_go": None, "shown_again_on_the_next_ask": None}
    problems = message_problems(folder, copy.deepcopy(sent))
    if problems:
        # The request without the pieces was taken, so what the check refuses came of them.
        rows = _refused(pieces, " ".join(problems))
    else:
        rows = {}
        run = await _goes(folder, sent)
        first, later = _first_asks(run)
        if first is None:
            # Nothing was in front of the model: the pieces are blamed only when the request without them reaches an ask.
            plain = await _goes(folder, copy.deepcopy(dict(message)))
            if not plain["shown"]:
                raise TakesInNotMade(f"no scripted go asked the model, with or without the pieces: {plain['ended']}")
            refusal = " ".join(run["findings"].get(READER) or ()) if not run["goes"] else ""
            if refusal:
                # The folder's own read_from_parent would not take the request (what it raised is said): a run ends
                # there, before its first go.
                rows = _refused(pieces, refusal)
            else:
                rows = {name: {"taken": True, "shown": False, "file": TASK, "value": value, "after": (_NO_ASK, run["ended"])} for name, value in pieces.items()}
        else:
            go, ask = first["go"], [first["instructions"], first["text"]]
            numbers["first_ask_go"] = go
            for name, value in pieces.items():
                if _stands(value, ask):
                    rows[name] = {"taken": True, "shown": True}
                    continue
                file = _where_lost(folder, sent, run, go, value)
                lost = _LOST_WORDS[file].format(go=go)
                said = f"Your model's first ask (go {go}) did not hold it: {lost}."
                rows[name] = {"taken": True, "shown": False, "file": file, "value": value, "after": (_LOST, said)}
            if later is not None:
                again = [later["instructions"], later["text"]]
                numbers["shown_again_on_the_next_ask"] = sum(1 for name, value in pieces.items() if rows[name]["shown"] and _stands(value, again))
    numbers["taken"] = sum(1 for row in rows.values() if row["taken"])
    numbers["shown_on_first_ask"] = sum(1 for row in rows.values() if row["shown"])
    return {"pieces": {name: rows[name] for name in pieces}, "numbers": numbers}


def _judged(reading: Mapping[str, Any]) -> tuple[float, dict[str, str], dict[str, Any], dict[str, list[str]]]:
    """``(share, {file: sentence}, numbers, {file: [line]})``, as a test of the table of prebuilt tests gives them."""
    rows = reading["pieces"]
    share = sum(1 for row in rows.values() if row["shown"]) / len(rows)
    by_file: dict[str, str] = {}
    seen: dict[str, list[str]] = {}
    for file in (READER, SUMMARY, TASK):
        lost = [name for name, row in rows.items() if not row["shown"] and row["file"] == file]
        if not lost:
            continue
        refused = [name for name in lost if not rows[name]["taken"]]
        dropped = [name for name in lost if rows[name]["taken"]]
        clauses = [f"{len(refused)} were refused: {', '.join(refused)}"] if refused else []
        clauses += [f"{len(dropped)} were taken and not in front of the model on its first ask: {', '.join(dropped)}"] if dropped else []
        by_file[file] = (
            f"Of {len(rows)} pieces a run request held under given that this folder was not told of, {'; '.join(clauses)}."
        )
        # The lines of what was seen are made after the verdict, from the same rows, and change nothing of it; one
        # that cannot be made leaves the file without lines.
        try:
            seen[file] = [_line(name, rows[name]) for name in lost]
        except Exception:  # a value that cannot be written back: nothing is said of it
            continue
    return share, by_file, dict(reading["numbers"]), seen


# -- the two ways in ------------------------------------------------------------------------------------------------


def takes_in_made(folder: EpisodeFolder, message: Any, pieces: Optional[Mapping[str, Any]] = None) -> tuple:
    """The test of a folder already loaded, in the form a maker of ``folder_tests`` returns: ``(share, by_file,
    numbers, seen)``; raises ``TakesInNotMade`` when it cannot be made. Made in an event loop of its own, for the
    thread ``folder_tests`` runs a maker in."""
    return _judged(asyncio.run(_reading(folder, message, pieces)))


async def takes_in(path: Any, message: Any, pieces: Optional[Mapping[str, Any]] = None) -> dict[str, Any]:
    """The test of the folder at ``path``, for ``message``, what a run of it is sent, as an entry of the table of
    prebuilt tests: ``{"level", "made", "kept", "needs", "share", "by_file", "numbers", "seen"}``, with ``"why"``
    when it could not be made.

    ``pieces`` (name to value) are sent under "given", beside what the message gives there; by default
    ``pieces_for(path)``. A piece the message already gives is not sent. The share is the pieces taken and shown on the
    first ask over the pieces sent; per file, a sentence naming the pieces lost there, and under it one line a piece:
    the piece with its value, and the refusal or where it was lost.
    """
    entry = {"level": LEVEL, "made": False, "kept": False, "needs": [], "share": None, "by_file": {}, "numbers": {}, "seen": {}}
    try:
        folder = load(Path(path))
    except EpisodeFolderError:
        return {**entry, "needs": [_LOADS]}
    try:
        share, by_file, numbers, seen = _judged(await _reading(folder, message, pieces))
    except TakesInNotMade as not_made:
        return {**entry, "why": not_made.why}
    finally:
        release(folder)
    return {**entry, "made": True, "share": round(share, 4), "by_file": by_file, "numbers": numbers, "seen": seen}
