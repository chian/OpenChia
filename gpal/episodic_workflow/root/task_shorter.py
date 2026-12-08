"""What the root is shown, shown shorter still when even the compact view is longer than the model takes.

The view (task_view.py) already shows only what the root's next choice needs: older goes, rows and reports are
one line each. Over a very long run, or after the model service refused a view as too long, even that can be longer
than the size the view is to be brought under. Then, oldest first within each kind and kind after kind, the latest
carried-out outputs are cut to their first and last lines, the latest reports of built Episodes come down to one
line, those outputs come down to one line, and the oldest lines of goes and task scores are gathered into one line
each, keeping the latest KEPT_WHOLE of each. Every place shown shorter says so and where the whole is: every output
and report is kept as a file in the folder shown under "saved_in", which a command of the root reads, and so does
the view as a whole. The claims, limits, truths, sheets, situation, ways with what the yield estimator expects of
them and the last go are never shortened here. Nothing here asks the model or carries a choice out.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Callable

from .task_words import ENDS_CHARS, ENDS_LINES, KEPT_WHOLE, NOT_SHOWN

# How the root can see again what is shown shorter. Each place that is shortened holds one of these.
SEE_OUTPUT_AGAIN = 'the whole output is in its file under "saved_in", which a command such as grep or sed -n reads'
SEE_REPORT_AGAIN = 'the whole report is in its file under "saved_in"'
SEE_LINES_AGAIN = 'the outputs and reports of those goes stay in their files under "saved_in"'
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
SEE_EPISODE_AGAIN = 'its latest report is in its file under "saved_in"'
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


def _report_line(last: dict[str, Any]) -> Any:
    """A built Episode's latest report as one line: how many pieces it found and could not settle, and its task scores."""

    if not isinstance(last, dict) or "failed" in last or NOT_SHOWN in last:
        return last
    return (
        f"{len(last.get('found') or {})} pieces found, {len(last.get('not_settled') or {})} not settled, "
        f"{len(last.get('task_scores') or [])} task scores; {SEE_REPORT_AGAIN}"
    )


def _episode_line(episode: dict[str, Any]) -> str:
    """A built Episode as one line: what it was built around, how many times it ran, its checks passed and how many
    questions were answered against its folder."""

    design = episode.get("design") if isinstance(episode.get("design"), dict) else {}
    checks = f", checks passed {design['checks_passed']}" if "checks_passed" in design else ""
    against = f", {len(design.get('against') or ())} answers against it" if "elements" in design else ""
    failed = ", its design failed" if "failed" in design else ""
    around = f"built around {episode.get('built_around')}, " if episode.get("built_around") else ""
    return f"{around}ran {episode.get('runs')} times{checks}{against}{failed}; {SEE_EPISODE_AGAIN}"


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
        f"material shorter, oldest first: {said}. Each place says so where it stands. Your claims, limits, truths, "
        "sheets, situation and ways, and your last go, are whole. Every output and report stays whole in its file "
        'under "saved_in", which a command of yours reads. The record keeps everything whole.'
    )
