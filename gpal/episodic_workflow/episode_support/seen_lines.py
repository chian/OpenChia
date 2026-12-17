"""What a prebuilt test of an Episode folder saw, in a few lines beside the sentence it says.

A failing test's sentence says what is wrong, not what the test did. Recorded runs of the designing Episode showed it
rewriting a file five times against one sentence and then searching its working folder about ninety times for the
test's own code: what it was missing is what the test itself saw. These lines show that, worked out by code from what
the test already has in hand when it judges: the thing it planted or handed in, where that stood after the go that
returned it (the piece it stood under and that piece's value), the same place in the last summary, and the piece of
the report where it should have been.

Every value is written whole as one line of JSON text; nothing of it is dropped. Nothing here judges: a test's verdict is made before its lines are, from the
same readings, and nothing in them changes it.
"""

from __future__ import annotations

import json
from typing import Any, Callable, Mapping, Optional, Sequence

from gpal.episodic_workflow.episode_support.information_flow import line_stands

__all__ = [
    "at_the_place", "cut", "difference", "measured", "named", "piece_at", "pieces", "returned_by", "shown", "shown_at", "stands_at",
    "trail",
]

# What ``piece_at`` gives when the path leads to nothing.
_NOTHING = object()


def cut(text: str) -> str:
    """``text`` whole as one line, runs of white space as one."""
    return " ".join(text.split())


def shown(value: Any) -> str:
    """``value`` as one line of JSON text (its repr where JSON cannot hold it), whole, as ``cut`` writes a line."""
    try:
        text = json.dumps(value, ensure_ascii=False, default=repr)
    except (TypeError, ValueError, RecursionError):  # a value the folder's code made that JSON cannot write
        text = repr(value)
    return cut(text)


def measured(value: Any) -> str:
    """What ``value`` holds, piece by piece, each with its size and none of its content: a text by its characters and
    lines, a list by how many things of each kind it holds, a number as it is. It is how a line says what a go or a
    tool returned. What is done next turns on which pieces there are and how large each is; the content is as long
    as the tool made it, and a line that carried it would hand a tool's whole return on."""
    if isinstance(value, str):
        lines = len(value.splitlines())
        return f"a text of {len(value):,} characters" + (f" in {lines:,} lines" if lines > 1 else "")
    if isinstance(value, Mapping):
        return "{" + ", ".join(f"{shown(str(key))}: {measured(inner)}" for key, inner in value.items()) + "}"
    if isinstance(value, (list, tuple)):
        kinds: dict[str, int] = {}
        for inner in value:
            kind = _kind(inner)
            kinds[kind] = kinds.get(kind, 0) + 1
        of = f" ({', '.join(f'{count:,} {kind}' for kind, count in kinds.items())})" if kinds else ""
        return f"a list of {len(value):,}{of}"
    return shown(value)


def _kind(value: Any) -> str:
    if isinstance(value, str):
        return "text"
    if isinstance(value, Mapping):
        return "of named pieces"
    if isinstance(value, (list, tuple)):
        return "list"
    if isinstance(value, bool) or value is None:
        return shown(value)
    return "number" if isinstance(value, (int, float)) else type(value).__name__


def named(path: Sequence[Any]) -> str:
    """A path into a value as it is said: keys joined by dots, a place in a list in brackets (``things[0]``)."""
    said = ""
    for part in path:
        said += f"[{part}]" if isinstance(part, int) else (str(part) if not said else f".{part}")
    return said or "the whole of it"


def _inner(value: Any) -> list[tuple[Any, Any]]:
    if isinstance(value, Mapping):
        return list(value.items())
    if isinstance(value, (list, tuple)):
        return list(enumerate(value))
    return []


def stands_at(line: str, value: Any) -> Optional[tuple[tuple, Any]]:
    """The innermost piece of ``value`` in which ``line`` stands, as ``information_flow.line_stands`` finds a line, with
    its path; None when it stands nowhere in ``value``."""
    if not line_stands(line, value):
        return None
    for key, inner in _inner(value):
        found = stands_at(line, inner)
        if found is not None:
            return (key, *found[0]), found[1]
    return (), value


def piece_at(value: Any, path: Sequence[Any]) -> Any:
    """The piece of ``value`` at ``path``, or ``_NOTHING`` when the path leads to nothing there."""
    for part in path:
        if isinstance(value, Mapping) and part in value:
            value = value[part]
        elif isinstance(value, (list, tuple)) and isinstance(part, int) and 0 <= part < len(value):
            value = value[part]
        else:
            return _NOTHING
    return value


def shown_at(value: Any, path: Sequence[Any]) -> str:
    """The piece of ``value`` at ``path``, shown; "nothing" when the path leads to nothing there."""
    held = piece_at(value, path)
    return "nothing" if held is _NOTHING else shown(held)


def pieces(value: Any) -> str:
    """Every piece a summary holds, by name, for when none of them holds what was looked for."""
    if not isinstance(value, Mapping):
        return f"it is {shown(value)}"
    names = [str(key) for key in value]
    return "its pieces are " + (", ".join(names) if names else "none")


def at_the_place(value: Any, path: Sequence[Any]) -> str:
    """What ``value`` holds at ``path``, as it is said: ``"things": []`` where the path leads as far as ``things``,
    or that it holds nothing on the way there."""
    for end in range(len(path), 0, -1):
        held = piece_at(value, path[:end])
        if held is not _NOTHING:
            short = "" if end == len(path) else f' (it holds no "{named(path)}")'
            return f'"{named(path[:end])}": {shown(held)}{short}'
    return f'no "{named(path)}" ({pieces(value)})'


def difference(one: Any, other: Any, same: Callable[[Any, Any], bool]) -> Optional[tuple]:
    """The path of the first piece at which ``one`` and ``other`` differ by ``same``: a key one holds and the other
    does not, or the innermost piece both hold whose values differ; None when they are the same."""
    if same(one, other):
        return None
    if isinstance(one, Mapping) and isinstance(other, Mapping):
        for key in [*one, *(key for key in other if key not in one)]:
            if key not in one or key not in other:
                return (key,)
            inner = difference(one[key], other[key], same)
            if inner is not None:
                return (key, *inner)
    return ()


def returned_by(line: str, entry: Any) -> str:
    """Which call of a scripted go returned ``line``: the library function it is bound to (``run_command``), the
    folder's own name for the tool when it is bound to none, or a child's report."""
    calls = entry.get("calls") if isinstance(entry, Mapping) else None
    for call in calls if isinstance(calls, list) else []:
        if isinstance(call, Mapping) and "returned" in call and line_stands(line, call["returned"]):
            library = call.get("library")
            return str(library).rsplit(".", 1)[-1] if library else str(call.get("tool"))
    return "a child's report"


def _where(go: Any) -> str:
    return f"after go {go}"


def trail(
    thing: str,
    line: str,
    goes: Sequence[Mapping[str, Any]],
    summaries: Sequence[Any],
    report: Any,
    returned_in: Sequence[int],
) -> list[str]:
    """How a thing planted in what the tools returned went along a scripted run, up to the first place it was lost:
    the go that returned it and by what; the outcome of that go when no outcome held it; the outcome that held it and
    the pieces of the summary after it when no summary held it; else the latest summary that held it, with the piece it
    stood under, and the same place in the last summary when that one no longer holds it; and the report.

    ``thing`` is what is followed and ``line`` the whole line planted that holds it; ``goes`` the run's goes in the
    runner's shape; ``summaries`` the summary after each of them (anything not a dict where none was made);
    ``report`` the report's pieces that are looked at, or None when no report was made; ``returned_in`` the goes on
    which the line came back. Every value is shown whole.
    """
    if not goes or not returned_in:
        return []
    numbers = [entry.get("go") for entry in goes]
    first = returned_in[0]
    index = numbers.index(first) if first in numbers else 0
    lines = [f"Scripted go {first}: {returned_by(line, goes[index])} returned the planted line {shown(line)}."]
    report_line = [] if report is None else [f"Your report: {shown(report)}."]
    held = next((at for at, entry in enumerate(goes) if stands_at(thing, entry.get("outcome")) is not None), None)
    if held is None:
        return [*lines, f"The outcome of go {first}: {shown(goes[index].get('outcome'))}.", *report_line]
    kept = [at for at, summary in enumerate(summaries) if at >= held and stands_at(thing, summary) is not None]
    if not kept:
        path, _ = stands_at(thing, goes[held].get("outcome"))
        after = summaries[held] if held < len(summaries) else None
        where = f'The outcome of go {numbers[held]} held it under "{named(path)}".'
        return [*lines, f"{where} Your summary {_where(numbers[held])} holds it nowhere: {pieces(after)}.", *report_line]
    path, value = stands_at(thing, summaries[kept[-1]])
    if kept[-1] == len(summaries) - 1:
        return [*lines, f'Your last summary ({_where(numbers[-1])}) holds it under "{named(path)}": {shown(value)}.', *report_line]
    lines.append(f'Your summary {_where(numbers[kept[-1]])} held it under "{named(path)}": {shown(value)}.')
    later = [number for number in numbers[kept[-1] + 1 :] if isinstance(number, int) and number > max(returned_in)]
    nothing = (
        f"Goes {later[0]} to {later[-1]} returned nothing for what was asked. " if len(later) > 1
        else f"Go {later[0]} returned nothing for what was asked. " if later else ""
    )
    lines.append(f"{nothing}Your last summary ({_where(numbers[-1])}): {at_the_place(summaries[-1], path)}.")
    return [*lines, *report_line]
