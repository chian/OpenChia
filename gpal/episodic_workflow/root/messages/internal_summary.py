"""Where the root Episode stands before each choice, folded from the outcomes of its goes.

Nothing is kept between goes but the outcomes themselves, so this is worked
out again before every go from what the root was given and what each go
came back with. The claims are the ones its first naming fixed. The rows are
every row that came back, in the order they came: those a run of a built
Episode showed, and those the root's own enter goes traced to what its own
carry_out goes printed. Every row says its run, go and command counted from 1,
and the exit code of the command that printed it. A whole number of any size
can be printed and reported, but the credit weighs numbers as floats, so a row
whose value is larger in size than a float holds is not among the rows: it
stands under "not_weighed" with why, and adds nothing. The sheets, what is held and the most that can be held
are the root's own credit worked out on those claims and rows.

Each built Episode is shown by what the checks of its design saw, how many
times it ran, and its last run: the request it was commissioned with and what
it reported, which is where it says what it expects to come of the step it
prepared. A run that failed reported nothing: its last run is the request and
the plain words under "failed", and a design that failed is shown by those
words in place of what was found. Beside that stand the steps the root carried
out itself, each with the go it was (the first go is 1), its command, exit code
and everything it printed, so what was expected and what came can be read side
by side, and so an enter choice can name numbers from that output by the go. A
carry_out go that was held back (its command may already have been carried out
in a go that was cut off) carried nothing out, so it is listed apart under
"held_back" and is neither a carried-out step nor a run of the rows.

The directory where Episode folders are written is code's business: it is in
the request code makes for design_child and so in a design go's outcome here,
and the task takes it out of everything the model is shown. A built Episode
acts in the run's working folder.

When the system makes a go again after an interruption, it adds to this
summary, under "interrupted", the calls the earlier attempts began and never
saw come back with a return; that is the system's, so nothing here keeps it.
What the root keeps of it is in the made-again go's outcome: under "cut_off",
each command it shows was begun and cut off. Those stand under "cut_off" here,
each with the go that was made again (the first go is 1), until a carry_out
go, that one or a later one, names the same command: held back or carried
out, it is off the list, so the root is reminded of a command that may already
have run until it has dealt with it, and choosing it once more after it was
held back carries it out.
"""

from __future__ import annotations

import sys
from typing import Any, Mapping, Sequence

from ..credit import held, most, sheets
from .msg_to_child import DESIGN_CHILD


NOT_WEIGHED = (
    f"the number is larger in size than {sys.float_info.max:.4g}, the largest number your credit can weigh, so it is "
    "not a row"
)


def weighable(value: int | float) -> bool:
    """Whether the credit, which works in floats, can weigh ``value``: a float, or an int no larger in size than a float holds."""

    return isinstance(value, float) or abs(value) <= sys.float_info.max


def _claims(outcomes: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """The claims as first named. Once named they are fixed, so a later naming changes nothing here."""

    return next(
        (list(outcome["claims"]) for outcome in outcomes if outcome.get("choice") == "name_claims" and outcome.get("claims")),
        [],
    )


def _commissioned(outcomes: Sequence[Mapping[str, Any]]):
    """Every commissioned child of every go, in order: its entry as the go recorded it."""

    for outcome in outcomes:
        yield from outcome.get("commissioned", ())


def _rows(outcomes: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Every row traced, in the order the goes brought them: from a run's report, or from the root's own carried-out output."""

    rows: list[dict[str, Any]] = []
    for outcome in outcomes:
        for entry in outcome.get("commissioned", ()):
            if entry["child"] != DESIGN_CHILD and "taken" in entry:
                rows.extend(entry["taken"]["rows"])
        if outcome.get("choice") == "enter":
            rows.extend(outcome["rows"])
    return rows


def _episodes(outcomes: Sequence[Mapping[str, Any]]) -> dict[str, dict[str, Any]]:
    """Each built Episode by name: what its design's checks saw, its count of runs, and its last run or failure."""

    episodes: dict[str, dict[str, Any]] = {}
    for entry in _commissioned(outcomes):
        if entry["child"] == DESIGN_CHILD:
            design = {"failed": entry["failed"]} if "failed" in entry else entry["taken"]["found"]
            episodes[entry["request"]["name"]] = {"design": design, "runs": 0, "last_run": None}
            continue
        episode = episodes.setdefault(entry["child"], {"design": None, "runs": 0, "last_run": None})
        episode["runs"] += 1
        if "failed" in entry:
            came = {"failed": entry["failed"]}
        else:
            came = {part: entry["taken"][part] for part in ("found", "not_settled", "needs")}
        episode["last_run"] = {"request": entry["request"], **came}
    return episodes


def _carried_out(outcomes: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """The steps the root carried out itself, each by its go number (the first go is 1), kept whole so it can be read and entered from."""

    return [
        {"go": number, **{part: outcome[part] for part in ("command", "exit_code", "output")}}
        for number, outcome in enumerate(outcomes, start=1)
        if outcome.get("choice") == "carry_out" and "held_back" not in outcome
    ]


def _held_back(outcomes: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """The carry_out goes that carried nothing out because the command may already have been carried out, by go number (the first go is 1)."""

    return [
        {"go": number, "command": outcome["command"], "held_back": outcome["held_back"]}
        for number, outcome in enumerate(outcomes, start=1)
        if outcome.get("choice") == "carry_out" and "held_back" in outcome
    ]


def _cut_off(outcomes: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """The commands cut off in a go that no carry_out go has since held back or carried out, in the order they were cut off.

    A go records what was cut off before the choice it then made, so a go that
    held back the very command it was shown cut off has dealt with it. A command
    cut off again stands once, as it was last cut off.
    """

    standing: dict[str, dict[str, Any]] = {}
    for number, outcome in enumerate(outcomes, start=1):
        for entry in outcome.get("cut_off", ()):
            standing.pop(entry["command"], None)
            standing[entry["command"]] = {"go": number, **entry}
        if outcome.get("choice") == "carry_out":
            standing.pop(outcome["command"], None)
    return list(standing.values())


def internal_summary(given: Mapping[str, Any], outcomes: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Where the root stands: the task, its claims, rows and those too large to weigh, sheets, what it holds, the
    Episodes it built, the steps it carried out or held back, the commands cut off that it has not yet dealt with,
    and its last go."""

    claims = _claims(outcomes)
    traced = _rows(outcomes)
    rows = [row for row in traced if weighable(row["value"])]
    return {
        "task": given["task"],
        "claims": claims,
        "rows": rows,
        "not_weighed": [{**row, "why": NOT_WEIGHED} for row in traced if not weighable(row["value"])],
        "sheets": sheets(claims, rows),
        "held": held(claims, rows),
        "most": most(claims),
        "episodes": _episodes(outcomes),
        "carried_out": _carried_out(outcomes),
        "held_back": _held_back(outcomes),
        "cut_off": _cut_off(outcomes),
        "last": outcomes[-1] if outcomes else None,
    }
