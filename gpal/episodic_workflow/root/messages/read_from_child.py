"""What the root Episode takes from a child Episode's report.

A child sends its report once, when its own stop rule has ended its run, so
every report read here closes one whole run, and ``goes`` are that run's goes
in order, one entry each: {"go": n, "outcome", "calls"}, n counted from 1, with
every tool call the go made and what came back.

From ``design_child`` the root takes what was found as it stands: the name of
the folder that was written and what each check of it saw, with what could not
be settled and what is needed. Those are the facts the root weighs before
running the folder or having it revised.

From an Episode built during the run it takes what was found, what could not be
settled and why, and what is needed, and it sorts every number in what was
found. A number is reported for a claim when it stands as the value of an
object ``{"claim": <claim name>, "value": <number>, "go": <go>}`` inside a
found piece, where go is the go of that run, counted from 1. Such objects, the
report's row forms, are found by the library's ``row_forms``, so the root
counts from the same objects the check of a designed folder finds. A row form
may also name "command", which of the commands that go ran through the
library's terminal tools, counted from 1, but need not: a report is code
written before any run, and working out which command of a go printed a number
is where such code goes wrong, so ``printed_by`` finds it from the recorded
calls of the run. A number in a row form becomes a row when the claim is one
the root has named and ``printed_by`` finds a command of that go (the one named,
when one is) that printed it and whose own text does not hold it; the row's
"command" is that command's number. A list of commands the child's own task
wrote into its outcomes is not looked at: what an Episode's own code returned is
not a command of the run.

Every other number was only written, by whoever wrote the report, and is listed
under "written" with where it stood and why it is not a row. What a child
expects of a step it prepared, such as {"expected_accuracy": 0.71}, is listed
there too, beside that step in what was found. The go and command of a reported
number only say where to look; they are listed as written when they cannot be
that, a go or command number beside a "value" that is a number.

Nothing a child's report or goes hold makes this raise: a report the root
cannot read as a row is listed as written, with why.
"""

from __future__ import annotations

from typing import Any, Mapping, Sequence

from gpal.episodic_workflow.episode_support.printed_numbers import printed_by, row_forms

from .msg_to_child import DESIGN_CHILD

# The parts of an object that reports a number for a claim that say where to look: the go, and the command if named.
WHERE_TO_LOOK = ("go", "command")
NOT_REPORTED = 'it does not stand as "value" in an object {"claim", "value", "go"}, so nothing names the go that printed it'


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _is_count(value: Any) -> bool:
    """A go or command number: a whole number from 1."""

    return isinstance(value, int) and not isinstance(value, bool) and value >= 1


def _where(path: Sequence[Any]) -> str:
    """A path into what was found, as text: ``scores.held_out[0].value``."""

    text = str(path[0])
    for step in path[1:]:
        text += f"[{step}]" if isinstance(step, int) else f".{step}"
    return text


def _is_reported(value: Any) -> bool:
    """An object that reports a value for a claim, in row form or missing a part of it."""

    return isinstance(value, Mapping) and isinstance(value.get("claim"), str) and "value" in value


def _run(child: str, summary: Mapping[str, Any]) -> int:
    """This run's count among the runs of ``child``: the runs the summary has seen end, and this one."""

    return summary["episodes"].get(child, {"runs": 0})["runs"] + 1


class _Sorting:
    """The rows and the written numbers of one report of a built Episode, sorted as its found pieces are walked."""

    def __init__(self, child: str, summary: Mapping[str, Any], goes: Any, found: Mapping[str, Any]) -> None:
        self.child = child
        self.run = _run(child, summary)
        self.claims = {claim["name"] for claim in summary["claims"]}
        self.goes = goes
        # The report's row forms by where each stands, keyed as the walk's paths are.
        self.row_forms = {form["at"]: form for form in row_forms(found)}
        self.rows: list[dict[str, Any]] = []
        self.written: list[dict[str, Any]] = []

    def _write(self, path: Sequence[Any], number: Any, why: str) -> None:
        self.written.append({"where": _where(path), "value": number, "why": why})

    def walk(self, value: Any, path: tuple[Any, ...]) -> None:
        if _is_number(value):
            self._write(path, value, NOT_REPORTED)
        elif _is_reported(value):
            self._reported(value, path)
        elif isinstance(value, Mapping):
            for key, item in value.items():
                self.walk(item, path + (key,))
        elif isinstance(value, (list, tuple)):
            for position, item in enumerate(value):
                self.walk(item, path + (position,))

    def _row_or_why(self, reported: Mapping[str, Any], path: tuple[Any, ...]) -> tuple[dict[str, Any] | None, str]:
        """The row a number reported for a claim at ``path`` makes, or why it makes none."""

        claim = reported["claim"]
        if claim not in self.claims:
            return None, f'the root has named no claim "{claim}"'
        form = self.row_forms.get(path)
        if form is None:
            return None, f'it is reported for "{claim}" without "go", so nothing names the go that printed it'
        value, go = form["value"], form["go"]
        printed = printed_by(value, self.goes, go, form["command"])
        if not printed["printed"]:
            return None, printed["why"]
        row = {
            "claim": claim,
            "value": value,
            "episode": self.child,
            "run": self.run,
            "go": go,
            "command": printed["command_number"],
            "exit_code": printed["exit_code"],
            "printed_by": printed["command"],
        }
        if row in self.rows:
            return None, "this report already gave the same row"
        return row, ""

    def _reported(self, reported: Mapping[str, Any], path: tuple[Any, ...]) -> None:
        """An object that reports a value for a claim: its value is a row or written, and so are go and command
        when they cannot say where to look."""

        claim, value = reported["claim"], reported["value"]
        if _is_number(value):
            row, why = self._row_or_why(reported, path)
            if row is not None:
                self.rows.append(row)
            else:
                self._write(path + ("value",), value, why)
        else:
            self.walk(value, path + ("value",))
        for key, item in reported.items():
            if key in ("claim", "value"):
                continue
            if key in WHERE_TO_LOOK and _is_number(item):
                if not _is_number(value):
                    self._write(path + (key,), item, f'it stands under "{key}" beside a "value" for "{claim}" that is not a number')
                elif not _is_count(item):
                    self._write(
                        path + (key,), item, f'it stands under "{key}" for "{claim}" and is not a {key} number (a whole number from 1)'
                    )
                continue
            self.walk(item, path + (key,))


def read_from_child(child: str, report: Mapping[str, Any], summary: Mapping[str, Any], goes: Any) -> dict[str, Any]:
    """What the root takes from the report of the child Episode named ``child``; for a built Episode, with its rows and what was only written."""

    taken = {"found": report["found"], "not_settled": report["not_settled"], "needs": report["needs"]}
    if child == DESIGN_CHILD:
        return taken
    sorting = _Sorting(child, summary, goes, report["found"])
    for piece, value in report["found"].items():
        sorting.walk(value, (piece,))
    return {**taken, "rows": sorting.rows, "written": sorting.written}
