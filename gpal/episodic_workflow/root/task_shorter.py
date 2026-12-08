"""What the root is shown, shown shorter still when even the compact view is longer than the model takes.

The view (task_view.py) already shows only what the root's next choice needs: older goes and rows are one line
each. Over a very long run, or after the model service refused a view as too long, even that can be longer
than the size the view is to be brought under. Then, oldest first within each kind and kind after kind, the latest
carried-out outputs are cut to their first and last lines, the latest reports of built Episodes come down to one
line (each asked piece as the found thing or the word for how it came out), those outputs come down to one line, and the oldest lines of goes and task scores are gathered into one line
each, keeping the latest KEPT_WHOLE of each. Every place shown shorter says so and how the whole is had again:
every output is kept as a file in the folder shown under "saved_in", which a command of the root reads, a report is
brought again by another run of its Episode, and the view as a whole says so too. The measures, subject, conditions, limits, truths, sheets, situation, ways with what the yield
estimator expects of them and the last go are never shortened here. Nothing here asks the model or carries a choice out.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Callable

from gpal.episodic_workflow.episode_support.outcome_words import FOUND
from gpal.episodic_workflow.episode_support.report_reading import outcome_of

from .task_words import ENDS_CHARS, ENDS_LINES, KEPT_WHOLE, NOT_SHOWN

# How the root can see again what is shown shorter. Each place that is shortened holds one of these.
SEE_OUTPUT_AGAIN = 'the whole output is in its file under "saved_in", which a command such as grep or sed -n reads'
SEE_REPORT_AGAIN = "a piece too long for this line is brought whole again by another run of the Episode"
SEE_LINES_AGAIN = 'the outputs of those goes stay in their files under "saved_in"'
# The kinds of shortening, in the order they are made: each kind is made oldest first before the next kind begins.
OUTPUT_ENDS, REPORT_LINE, OUTPUT_LINE, EPISODE_LINE, GO_LINES, ROW_LINES = (
    "output_ends",
    "report_line",
    "output_line",
    "episode_line",
    "go_lines",
    "row_lines",
)
ORDER = (OUTPUT_ENDS, REPORT_LINE, OUTPUT_LINE, EPISODE_LINE, GO_LINES, ROW_LINES)
SEE_EPISODE_AGAIN = "its latest report is no longer shown, and another run of it brings one again"
# The longest found thing, or piece a built Episode was sent with, that stands itself in one line; a longer one is
# named there by the word for found, and stands whole under its Episode while that report is the latest.
LINE_THING = 160
# What stands at a line gathered with the lines beside it.
GATHERED = None


def _compact(value: Any) -> int:
    return len(json.dumps(value))


def _older(count: int) -> range:
    """The places, oldest first, of all but the latest KEPT_WHOLE of ``count`` things."""

    return range(max(count - KEPT_WHOLE, 0))


def _output_ends(step: dict[str, Any]) -> dict[str, Any]:
    """The carried-out step with its output down to its first and last lines, saying how much is left out between."""

    output = step["output"]
    lines = output.splitlines()
    first = "\n".join(lines[:ENDS_LINES])[:ENDS_CHARS]
    last = "\n".join(lines[max(ENDS_LINES, len(lines) - ENDS_LINES) :])[-ENDS_CHARS:]
    left = len(output) - len(first) - len(last)
    return {**step, "output": f"{first}\n[... {left} of {len(output)} characters left out; {SEE_OUTPUT_AGAIN} ...]\n{last}"}


def _output_line(step: dict[str, Any]) -> str:
    """The carried-out step as one line: its go, its command, its exit code, and what is left out."""

    command = step["command"]
    if len(command) > ENDS_CHARS:
        command = f"{command[:ENDS_CHARS]}[... {len(command) - ENDS_CHARS} more characters]"
    return (
        f"go {step['go']}: {command!r} exited {step['exit_code']}; the {len(step['output'].splitlines())} lines it printed "
        f"are left out; {SEE_OUTPUT_AGAIN}"
    )


def in_a_line(value: Any) -> str | None:
    """A value as it stands in one line: a number, or a text of one line no longer than LINE_THING; None for
    anything else, which a line names and does not hold."""

    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        return f"{value:g}"
    if isinstance(value, str) and value.strip() and "\n" not in value.strip() and len(value.strip()) <= LINE_THING:
        return value.strip()
    return None


def piece_said(value: Any, found: bool) -> str:
    """How one asked piece came back, for a line: the library's word for how it came out, with what stands beside
    it; or the found thing itself when it fits one line, the word for found when it does not; or that it was not
    settled, for a piece that says no word."""

    word, beside = outcome_of(value)
    if word is None:
        # A piece that is a task score's row stands by its value.
        thing = value["value"] if isinstance(value, dict) and "measure" in value and "value" in value else value
        return (in_a_line(thing) or FOUND) if found else "not settled"
    line = in_a_line(beside)
    return f"{word} ({line})" if line else word


def pieces_said(found: Any, not_settled: Any) -> str:
    """The asked pieces of one report in one line: for each the found thing or the word for how it came out, by its
    name when the report brought more than one."""

    pieces = [(name, piece_said(value, True)) for name, value in (found or {}).items()]
    pieces += [(name, piece_said(value, False)) for name, value in (not_settled or {}).items()]
    if not pieces:
        return "brought no piece"
    return pieces[0][1] if len(pieces) == 1 else ", ".join(f"{name}: {said}" for name, said in pieces)


def _report_line(last: dict[str, Any]) -> Any:
    """A built Episode's latest report as one line: each asked piece as the found thing or the word for how it came
    out, how many task scores it brought, and the credit its run added."""

    if not isinstance(last, dict) or "failed" in last or NOT_SHOWN in last:
        return last
    added = f", credit {last['credit_added']:+g}" if "credit_added" in last else ""
    return f"{pieces_said(last.get('found'), last.get('not_settled'))}; {len(last.get('task_scores') or [])} task scores{added}; {SEE_REPORT_AGAIN}"


def _episode_line(episode: dict[str, Any]) -> str:
    """A built Episode as one line: what it was built around, how many times it ran, and whether its design said it
    is ready to run."""

    design = episode.get("design") if isinstance(episode.get("design"), dict) else {}
    ready = ", ready to run" if "ready" in design or design.get("is_ready") else ", not ready to run" if "not_ready" in design or "is_ready" in design else ""
    failed = ", its design failed" if "failed" in design else ""
    around = f"built around {episode.get('built_around')}, " if episode.get("built_around") else ""
    return f"{around}ran {episode.get('runs')} times{ready}{failed}; {SEE_EPISODE_AGAIN}"


@dataclass(frozen=True)
class Shortening:
    """One place shown shorter: the part of the standing it is in, its key there, what stands there in its place,
    its kind, and what it is called where the view says what was shortened."""

    part: str
    key: Any
    shorter: Any
    kind: str
    called: Any


def shortenings(standing: dict[str, Any]) -> list[Shortening]:
    """Every place that can be shown shorter, in the order it is shortened: each kind of ORDER in turn, oldest first.

    A later kind at a place stands in place of an earlier one, and a place enters only where it is shorter than what
    stands there by then, so each shortening shortens the view.
    """

    steps = [place for place, step in enumerate(standing["carried_out"]) if NOT_SHOWN not in step]
    reports = [name for name, episode in standing["episodes"].items() if isinstance(episode.get("last_run"), dict)]
    by_kind: dict[str, list[tuple[str, Any, Any, Any, Any]]] = {kind: [] for kind in ORDER}
    for place in steps:
        step = standing["carried_out"][place]
        by_kind[OUTPUT_ENDS].append(("carried_out", place, step, _output_ends(step), step["go"]))
        by_kind[OUTPUT_LINE].append(("carried_out", place, step, _output_line(step), step["go"]))
    for name in reports:
        last = standing["episodes"][name]["last_run"]
        by_kind[REPORT_LINE].append(("last_run", name, last, _report_line(last), name))
    names = list(standing["episodes"])
    for name in (names[place] for place in _older(len(names))):
        by_kind[EPISODE_LINE].append(("episodes", name, standing["episodes"][name], _episode_line(standing["episodes"][name]), name))
    for part, kind in (("goes", GO_LINES), ("task_scores", ROW_LINES)):
        for place in _older(len(standing[part])):
            by_kind[kind].append((part, place, standing[part][place], GATHERED, place + 1))
    found, standing_length = [], {}
    for kind in ORDER:
        for part, key, whole, shorter, called in by_kind[kind]:
            length = _compact(shorter)
            if length < standing_length.get((part, key), _compact(whole)):
                found.append(Shortening(part, key, shorter, kind, called))
                standing_length[(part, key)] = length
    return found


def _gathered(lines: list[Any], said: str) -> list[Any]:
    """The lines with each run of gathered lines as one line that says how many and how to see them again."""

    shown, count = [], 0
    for line in [*lines, ""]:
        if line is GATHERED:
            count += 1
            continue
        if count:
            shown.append(f"{count} older {said}")
            count = 0
        shown.append(line)
    return shown[:-1]


def applied(standing: dict[str, Any], made: list[Shortening]) -> dict[str, Any]:
    """The standing with the shortenings ``made``, a later one at a place standing in place of an earlier one."""

    shorter = {**standing, "carried_out": list(standing["carried_out"]), "goes": list(standing["goes"]), "task_scores": list(standing["task_scores"])}
    shorter["episodes"] = dict(standing["episodes"])
    for each in made:
        if each.part == "last_run" and isinstance(shorter["episodes"][each.key], dict):
            shorter["episodes"][each.key] = {**shorter["episodes"][each.key], "last_run": each.shorter}
        else:
            shorter[each.part][each.key] = each.shorter
    shorter["goes"] = _gathered(shorter["goes"], f"goes are left out here, one line each; {SEE_LINES_AGAIN}")
    shorter["task_scores"] = _gathered(shorter["task_scores"], "task scores are left out here; each still counts in your sheets")
    return shorter


def _named(called: list[Any]) -> str:
    return str(called[0]) if len(called) == 1 else f"{called[0]} to {called[-1]}"


# What the view says of each kind of shortening made, given what was shortened, oldest first.
SAID_OF: dict[str, Callable[[list[Any]], str]] = {
    OUTPUT_ENDS: lambda called: f"the outputs of {len(called)} carried-out commands (goes {_named(called)}) are cut to their first and last lines",
    REPORT_LINE: lambda called: f"the latest reports of {len(called)} built Episodes ({_named(called)}) are each one line",
    OUTPUT_LINE: lambda called: f"the outputs of {len(called)} carried-out commands (goes {_named(called)}) are each one line",
    EPISODE_LINE: lambda called: f"{len(called)} older built Episodes ({_named(called)}) are each one line",
    GO_LINES: lambda called: f"the lines of {len(called)} older goes are gathered",
    ROW_LINES: lambda called: f"the lines of {len(called)} older task scores are gathered",
}


def said_shorter(made: list[Shortening], size: int) -> str:
    """The words that say what is shown shorter and how to see it whole again."""

    called: dict[str, list[Any]] = {}
    for each in made:
        called.setdefault(each.kind, []).append(each.called)
    said = "; ".join(SAID_OF[kind](names) for kind, names in called.items())
    return (
        f"SHOWN SHORTER\nWhat you are shown is brought under {size} characters, the most the model takes, by showing "
        f"material shorter, oldest first: {said}. Each place says so where it stands. Your measures, subject, conditions, "
        "limits, truths, sheets, situation and ways, and your last go, are whole. Every output stays whole in its file "
        'under "saved_in", which a command of yours reads. The record keeps everything whole.'
    )
