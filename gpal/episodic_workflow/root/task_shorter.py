"""What the root is shown, shown shorter still when even the compact view is longer than the model takes.

The view (task_view.py) already shows only what the root's next choice needs: one line for each distinct thing tried
and for each task score, and what the latest tries printed while they fit a size. Over a very long run, or after the
model service refused a view as too long, even that can be longer than the size the view is to be brought under.
Then, oldest first within each kind and kind after kind, the outputs of the things tried longest ago are no longer
shown, each whole, all but the latest command's, which is always shown, if only by its first and last lines; the
latest reports of built Episodes come down to one line (each asked piece as the found thing or the word for how it
came out); and the oldest lines of what was tried and of task scores are gathered into one line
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
SEE_LINES_AGAIN = 'the outputs of their goes stay in their files under "saved_in"'
SEE_DROPPED_AGAIN = 'each is whole in its file under "saved_in", which its line of "tried" names'
# The kinds of shortening, in the order they are made: each kind is made oldest first before the next kind begins.
OUTPUT_DROPPED, OUTPUT_ENDS, REPORT_LINE, EPISODE_LINE, TRIED_LINES, ROW_LINES = (
    "output_dropped",
    "output_ends",
    "report_line",
    "episode_line",
    "tried_lines",
    "row_lines",
)
ORDER = (OUTPUT_DROPPED, OUTPUT_ENDS, REPORT_LINE, EPISODE_LINE, TRIED_LINES, ROW_LINES)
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
    """The carried-out step with its output down to its first and last lines, saying how much of the whole output is
    left out between, and where it is kept: an output shown cut already says its whole size by its file."""

    output = step["output"]
    lines = output.splitlines()
    first = "\n".join(lines[:ENDS_LINES])[:ENDS_CHARS]
    last = "\n".join(lines[max(ENDS_LINES, len(lines) - ENDS_LINES) :])[-ENDS_CHARS:]
    saved = step.get("saved")
    whole = saved["chars"] if isinstance(saved, dict) else len(output)
    where = f"the whole output is in {saved['path']}, which a command such as grep or sed -n reads" if isinstance(saved, dict) else SEE_OUTPUT_AGAIN
    return {**step, "output": f"{first}\n[... {whole - len(first) - len(last)} of {whole} characters left out; {where} ...]\n{last}"}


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
    """A built Episode as one line: what it was built around, how many times it ran, whether its design said it
    is ready to run, and the measures it is connected to."""

    design = episode.get("design") if isinstance(episode.get("design"), dict) else {}
    ready = ", ready to run" if "ready" in design or design.get("is_ready") else ", not ready to run" if "not_ready" in design or "is_ready" in design else ""
    failed = ", its design failed" if "failed" in design else ""
    around = f"built around {episode.get('built_around')}, " if episode.get("built_around") else ""
    connected = f", connected for {episode['connected']}" if episode.get("connected") else ""
    return f"{around}ran {episode.get('runs')} times{ready}{failed}{connected}; {SEE_EPISODE_AGAIN}"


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
    latest = len(standing["carried_out"]) - 1
    for place in steps:
        step = standing["carried_out"][place]
        if place != latest:
            by_kind[OUTPUT_DROPPED].append(("carried_out", place, step, GATHERED, step["go"]))
        by_kind[OUTPUT_ENDS].append(("carried_out", place, step, _output_ends(step), step["go"]))
    for name in reports:
        last = standing["episodes"][name]["last_run"]
        by_kind[REPORT_LINE].append(("last_run", name, last, _report_line(last), name))
    names = list(standing["episodes"])
    for name in (names[place] for place in _older(len(names))):
        by_kind[EPISODE_LINE].append(("episodes", name, standing["episodes"][name], _episode_line(standing["episodes"][name]), name))
    for part, kind in (("tried", TRIED_LINES), ("task_scores", ROW_LINES)):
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

    shorter = {**standing, **{part: list(standing[part]) for part in ("carried_out", "tried", "task_scores")}}
    shorter["episodes"] = dict(standing["episodes"])
    for each in made:
        if each.part == "last_run" and isinstance(shorter["episodes"][each.key], dict):
            shorter["episodes"][each.key] = {**shorter["episodes"][each.key], "last_run": each.shorter}
        else:
            shorter[each.part][each.key] = each.shorter
    shorter["carried_out"] = _gathered(shorter["carried_out"], f"outputs of things tried longest ago are no longer shown; {SEE_DROPPED_AGAIN}")
    shorter["tried"] = _gathered(shorter["tried"], f"lines of what you tried longest ago are left out here; {SEE_LINES_AGAIN}")
    shorter["task_scores"] = _gathered(shorter["task_scores"], "task scores are left out here; each still counts in your sheets")
    return shorter


def _named(called: list[Any]) -> str:
    return str(called[0]) if len(called) == 1 else f"{called[0]} to {called[-1]}"


# What the view says of each kind of shortening made, given what was shortened, oldest first.
SAID_OF: dict[str, Callable[[list[Any]], str]] = {
    OUTPUT_DROPPED: lambda called: f"the outputs of {len(called)} things tried longest ago (goes {_named(called)}) are no longer shown",
    OUTPUT_ENDS: lambda called: f"the outputs of {len(called)} carried-out commands (goes {_named(called)}) are cut to their first and last lines",
    REPORT_LINE: lambda called: f"the latest reports of {len(called)} built Episodes ({_named(called)}) are each one line",
    EPISODE_LINE: lambda called: f"{len(called)} older built Episodes ({_named(called)}) are each one line",
    TRIED_LINES: lambda called: f"the lines of {len(called)} things tried longest ago are gathered",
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
