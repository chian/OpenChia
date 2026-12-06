"""What the root Episode takes from a child Episode's report.

A child sends its report once, when its own stop rule has ended its run, so
every report read here closes one whole run, and ``goes`` are the outcomes of
that run's goes, in order.

From ``design_child`` the root takes what was found as it stands: the name of
the folder that was written and what each check of it saw, with what could not
be settled and what is needed. Those are the facts the root weighs before
running the folder or having it revised.

From an Episode built during the run it takes what was found, what could not be
settled and why, and what is needed, and it sorts every number in what was
found. A number is reported for a claim when it stands as the value of an
object ``{"claim": <claim name>, "value": <number>, "go": <go>, "command":
<command>}`` inside a found piece, where go and command (both counted from 0)
name the command of that run that printed it. Such a number becomes a row when
``gpal.episodic_workflow.episode_support.printed_numbers.printed_by`` confirms that this one command
printed it and that the command's own text does not hold it; the row is
stamped with the Episode, which of its runs this is, and the text of the
command. Every other number, whether reported for a claim and not confirmed or
standing anywhere else, was only written, by whoever wrote the report, and is
listed under "written" with where it stood and why it is not a row. The go and
command of a reported number say where to look; they are not numbers of their
own.
"""

from __future__ import annotations

from typing import Any, Mapping, Sequence

from gpal.episodic_workflow.episode_support.printed_numbers import numbers_in, printed_by

from .msg_to_child import DESIGN_CHILD

# The parts of an object that reports a number for a claim.
REPORTED = ("claim", "value", "go", "command")


def _where(path: Sequence[Any]) -> str:
    """A path into what was found, as text: ``scores.held_out[0].value``."""

    text = str(path[0])
    for step in path[1:]:
        text += f"[{step}]" if isinstance(step, int) else f".{step}"
    return text


def _at(value: Any, path: Sequence[Any]) -> Any:
    for step in path:
        value = value[step]
    return value


def _reported(found: Mapping[str, Any], path: Sequence[Any]) -> Mapping[str, Any] | None:
    """The object a number stands in, when the number is one of the parts of an object that reports a value for a claim."""

    if len(path) < 2 or path[-1] not in REPORTED:
        return None
    holder = _at(found, path[:-1])
    if isinstance(holder, Mapping) and isinstance(holder.get("claim"), str) and "value" in holder:
        return holder
    return None


def _run(child: str, summary: Mapping[str, Any]) -> int:
    """This run's count among the runs of ``child``: the runs the summary has seen end, and this one."""

    return summary["episodes"].get(child, {"runs": 0})["runs"] + 1


def _row_or_why(
    reported: Mapping[str, Any], claims: set[str], goes: Sequence[Mapping[str, Any]], child: str, run: int
) -> tuple[dict[str, Any] | None, str | None]:
    """The row a number reported for a claim makes, or why it makes none."""

    claim, value = reported["claim"], reported["value"]
    if claim not in claims:
        return None, f'the root has named no claim "{claim}"'
    missing = [part for part in ("go", "command") if part not in reported]
    if missing:
        return None, (
            f"it is reported for \"{claim}\" without {' and '.join(missing)}, so nothing names the command that "
            "printed it"
        )
    printed = printed_by(value, goes, reported["go"], reported["command"])
    if not printed["printed"]:
        return None, printed["why"]
    go, command = reported["go"], reported["command"]
    row = {
        "claim": claim,
        "value": value,
        "episode": child,
        "run": run,
        "go": go,
        "command": command,
        "printed_by": goes[go]["commands"][command]["command"],
    }
    return row, None


def _from_built(child: str, report: Mapping[str, Any], summary: Mapping[str, Any], goes: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    found = report["found"]
    claims = {claim["name"] for claim in summary["claims"]}
    run = _run(child, summary)
    rows: list[dict[str, Any]] = []
    written: list[dict[str, Any]] = []
    for path, number in numbers_in(found):
        reported = _reported(found, path)
        if reported is not None and path[-1] in ("go", "command"):
            continue
        if reported is None:
            why = (
                "it does not stand as the value of an object "
                '{"claim", "value", "go", "command"}, so nothing names the command that printed it'
            )
        else:
            row, why = _row_or_why(reported, claims, goes, child, run)
            if row is not None:
                if row not in rows:
                    rows.append(row)
                continue
        written.append({"where": _where(path), "value": number, "why": why})
    return {
        "found": found,
        "not_settled": report["not_settled"],
        "needs": report["needs"],
        "rows": rows,
        "written": written,
    }


def read_from_child(
    child: str, report: Mapping[str, Any], summary: Mapping[str, Any], goes: Sequence[Mapping[str, Any]]
) -> dict[str, Any]:
    """What the root takes from the report of the child Episode named ``child``; for a built Episode, with its rows and what was only written."""

    if child == DESIGN_CHILD:
        return {"found": report["found"], "not_settled": report["not_settled"], "needs": report["needs"]}
    return _from_built(child, report, summary, goes)
