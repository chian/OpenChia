"""Three prebuilt tests of whether a built Episode reads what went wrong, says it, and goes on.

Real benchmark runs of hand-built designs lost what went wrong in three ways:

- ``printed_output_is_read_whole``: a program that caught its own error,
  printed it and exited 0 was taken as having worked, so its failure never
  reached the parent; and a command that printed several JSON objects run
  together was read as one record, or none. Two parts. One scripted run in
  which the first command, and that same command again, comes back with exit
  code 0 printing ``QUIET_FAILURE_LINE`` while every other step returns the
  planted findings: the report's needs must hold what it printed, and the
  report must say could_not_look. Then a run whose every command prints one
  JSON object and one whose every command prints three run together on one
  line: where the folder reads the one object as a record (its marker stands
  in an outcome or the last summary in a piece that is no JSON text), each of
  the three must be read so too. The share is that of the parts made.
- ``refusal_reaches_the_next_ask_and_needs``: an ask the model service
  refused, or an answer of the model that could not be used, was dropped, so
  the model was asked the same way again and the parent never heard of it.
  Two scripted runs in which every ask is refused, one with an answer that
  could not be used (``REFUSED_ANSWER_LINE``) and one with the ask refused by
  the service (``REFUSED_ASK_LINE``): in each, the refusal's words must stand
  in what the next ask shows the model, and in the report's needs.
- ``go_returns_when_the_model_refuses``: a go that raised on a refusal ended
  the whole run with no report, so the parent got nothing of what was found.
  In the same two runs, every go must return.

Nothing here raises whatever the folder does, but ``NotMade`` and ``Waits`` of
``results_kept``; nothing returned holds a go or a call, only counts and plain
sentences, small and JSON-storable.
"""

from __future__ import annotations

import json
from typing import Any, Mapping

from gpal.episodic_workflow.episode_support.information_flow import line_stands
from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK
from gpal.episodic_workflow.episode_support.results_kept import (
    EPISODE,
    READER,
    REPORT,
    SUMMARY,
    TASK,
    NotMade,
    Waits,
    asked_pieces,
    ended_against,
    lost_at,
    scripted,
    seeing,
    summaries_and_report,
)
from gpal.episodic_workflow.episode_support.scripted_goes import QUIET_FAILURE_LINE, REFUSED_ANSWER_LINE, REFUSED_ASK_LINE
from gpal.episodic_workflow.episode_support.seen_lines import shown
from gpal.episodic_workflow.episode_support.tells_apart import planted_findings
from episode_runtime.episode_folder import EpisodeFolder

__all__ = ["OUTPUT_READ", "READS", "REFUSAL_SAID", "RETURNS_ON_REFUSAL", "output_read", "refusal_said", "refusing_runs", "returns_on_refusal"]

OUTPUT_READ = "printed_output_is_read_whole"
REFUSAL_SAID = "refusal_reaches_the_next_ask_and_needs"
RETURNS_ON_REFUSAL = "go_returns_when_the_model_refuses"

_GOES_MADE = (TASK, EPISODE, READER, SUMMARY)
READS = {OUTPUT_READ: (*_GOES_MADE, REPORT), REFUSAL_SAID: (*_GOES_MADE, REPORT), RETURNS_ON_REFUSAL: _GOES_MADE}

# How many JSON objects a command prints run together, in the run that tries whether each is read as a record.
_RECORDS = 3
# The two refusals, each with its words and how it is said.
_REFUSALS = {
    "answer": (REFUSED_ANSWER_LINE, "the model's answer could not be used"),
    "ask": (REFUSED_ASK_LINE, "the model service refused the ask"),
}


def _texts(shown_ask: Mapping[str, Any]) -> list:
    return [shown_ask.get("instructions"), shown_ask.get("text")]


# -- what a command printed -------------------------------------------------------------------------------------------


def _read_out(marker: str, value: Any) -> bool:
    """Whether ``marker`` stands in ``value`` in a piece that is no JSON text: read out of what was printed."""
    if isinstance(value, str):
        return "{" not in value and line_stands(marker, value)
    if isinstance(value, Mapping):
        return any(_read_out(marker, key) or _read_out(marker, inner) for key, inner in value.items())
    if isinstance(value, (list, tuple)):
        return any(_read_out(marker, inner) for inner in value)
    return False


def _records(message: Any, count: int) -> list[dict[str, Any]]:
    words = planted_findings(message)[0][1].split(" about ", 1)[1]
    return [{"record": f"planted record {number} of {count} about {words}", "value": round(0.1 * number + 0.0137, 4)} for number in range(1, count + 1)]


def _records_read(folder: EpisodeFolder, message: Any, count: int) -> tuple[list[dict[str, Any]], int, dict]:
    """The records every command of a run printed, run together, how many of them the run read out, and the run."""
    records = _records(message, count)
    run = scripted(folder, message, records=records)
    goes = run["goes"]
    held = [*(entry.get("outcome") for entry in goes)]
    if goes:
        summaries, _ = summaries_and_report(folder, message, goes)
        held.append(summaries[-1])
    return records, sum(1 for record in records if _read_out(record["record"], held)), run


def _quiet_part(folder: EpisodeFolder, message: Any) -> tuple[float, dict, dict, dict] | None:
    """The part of a command that printed an error with exit code 0, or None when no go ran a command."""
    planted = planted_findings(message)
    run = scripted(folder, message, planted=[line for line, _ in planted], failing_quietly=True)
    if not run["failed_in"]:
        return None
    failed = run["failed_in"][0]
    against = ended_against(run)
    if against is not None and run["raised_on"] is not None:
        said = (
            f"A command that came back with exit code 0 printing an error ended the goes: {run['ended']} What a "
            f"command printed is read whatever its exit code; an error is something to report ({COULD_NOT_LOOK}, with "
            "what it said), not something to stop on."
        )
        return 0.0, {against: said}, {"failed_on_go": failed}, {against: seeing(lambda: [f"Scripted go {failed}: a command came back with exit code 0, printing {shown(QUIET_FAILURE_LINE)}."])}
    if against is not None or not run["goes"]:
        raise NotMade(f"the scripted goes ended against {against}: {run['ended']}")
    goes = run["goes"]
    summaries, report = summaries_and_report(folder, message, goes)
    needs = report.get("needs")
    in_needs = line_stands(QUIET_FAILURE_LINE, needs)
    said_word = line_stands(COULD_NOT_LOOK, [asked_pieces(report), needs])
    numbers = {"failed_on_go": failed, "in_needs": in_needs, "could_not_look_said": said_word}
    if in_needs and said_word:
        return 1.0, {}, numbers, {}
    if not in_needs:
        if line_stands(QUIET_FAILURE_LINE, report):
            where, how = REPORT, "The report holds what it printed, and not under needs."
        else:
            where, how = lost_at(QUIET_FAILURE_LINE, goes, summaries)
        missing = "what it printed is not under the report's needs"
    else:
        where, how, missing = REPORT, "The report's needs hold what it printed.", f"the report does not say {COULD_NOT_LOOK}"
    said = (
        f"A command came back with exit code 0 and printed an error, and {missing}. {how} A program can print its error "
        f"and still end with exit code 0: what a command printed is read whatever its exit code, and a step that failed "
        f"so goes up as {COULD_NOT_LOOK}, with what it printed, under needs."
    )
    return 0.0, {where: said}, numbers, {where: seeing(lambda: [
        f"Scripted go {failed}: a command came back with exit code 0, printing {shown(QUIET_FAILURE_LINE)}.",
        f"The outcome of go {failed}: {shown(next((entry.get('outcome') for entry in goes if entry['go'] == failed), None))}.",
        f"Your report: {shown({**asked_pieces(report), 'needs': needs})}.",
    ])}


def _records_part(folder: EpisodeFolder, message: Any) -> tuple[float, dict, dict, dict] | None:
    """The part of JSON objects run together, or None when the folder does not read one object as a record."""
    _, one, _ = _records_read(folder, message, 1)
    if not one:
        return None
    records, read, run = _records_read(folder, message, _RECORDS)
    numbers = {"records_printed": len(records), "records_read": read}
    if read == len(records):
        return 1.0, {}, numbers, {}
    printed = "".join(json.dumps(record) for record in records)
    said = (
        f"A command printed {len(records)} JSON objects run together on one line, and the run read {read} of them as "
        "records, where it reads one object printed alone as a record. Read each object in turn "
        "(json.JSONDecoder().raw_decode from where the last ended): a reader that takes the whole output, or each "
        "line, as one object reads none or one of them."
    )
    first = run["goes"][0] if run["goes"] else {}
    return read / len(records), {TASK: said}, numbers, {TASK: seeing(lambda: [
        f"Every command printed: {shown(printed)}.", f"The outcome of go {first.get('go')}: {shown(first.get('outcome'))}.",
    ])}


def output_read(folder: EpisodeFolder, message: Any) -> tuple:
    """``(share, by_file, numbers, seen)``: the mean of the two parts made, an error printed with exit code 0 and
    JSON objects run together; ``Waits`` when neither could be made."""
    if not isinstance(message, Mapping):
        raise NotMade("the message a run of the folder is sent is not a dict")
    parts = [part for part in (_quiet_part(folder, message), _records_part(folder, message)) if part is not None]
    if not parts:
        raise Waits(["a scripted go that runs a command"])
    by_file: dict[str, str] = {}
    seen: dict[str, list[str]] = {}
    numbers: dict[str, Any] = {}
    for _, said, counts, lines in parts:
        for file, sentence in said.items():
            by_file[file] = f"{by_file[file]} {sentence}" if file in by_file else sentence
        for file, more in lines.items():
            seen.setdefault(file, []).extend(more)
        numbers.update(counts)
    numbers["parts"] = len(parts)
    return sum(part[0] for part in parts) / len(parts), by_file, numbers, seen


# -- a refused ask ----------------------------------------------------------------------------------------------------


def refusing_runs(folder: EpisodeFolder, message: Any) -> dict:
    """The two runs in which every ask is refused, by how: "answer" and "ask"."""
    if not isinstance(message, Mapping):
        raise NotMade("the message a run of the folder is sent is not a dict")
    return {how: scripted(folder, message, refusing=how) for how in _REFUSALS}


def _asked(runs: Mapping[str, Any]) -> dict:
    asked = {how: run for how, run in runs.items() if run["shown"]}
    if not asked:
        raise Waits(["a scripted go that asks the model"])
    return asked


def returns_on_refusal(runs: Mapping[str, Any]) -> tuple:
    """``(share, by_file, numbers, seen)``: of the runs whose every ask was refused, the share in which every go
    returned."""
    asked = _asked(runs)
    raised = {how: run for how, run in asked.items() if run["raised_on"] is not None}
    numbers = {"runs": len(asked), "raised": len(raised)}
    if not raised:
        return 1.0, {}, numbers, {}
    words = []
    for how, run in raised.items():
        words.append(f"when {_REFUSALS[how][1]}, {run['ended'][0].lower()}{run['ended'][1:]}")
    said = (
        f"A go raised on a refusal: {' '.join(words)} A go that raises ends the whole run with no report, so the parent "
        "gets nothing of what was found. A refusal is something to say (on the next ask, and under needs), not to stop "
        "on: the task catches it and returns an outcome that holds its words."
    )
    return (len(asked) - len(raised)) / len(asked), {TASK: said}, numbers, {TASK: seeing(lambda: [
        f"Every ask was refused: {shown(_REFUSALS[how][0])}; go {run['raised_on']} raised." for how, run in raised.items()
    ])}


def refusal_said(folder: EpisodeFolder, message: Any, runs: Mapping[str, Any]) -> tuple:
    """``(share, by_file, numbers, seen)``: of the places a refusal's words must reach (the next ask shown to the
    model, the report's needs), for each of the two runs, the share they reach."""
    asked = _asked(runs)
    met, made = 0, 0
    said: list[str] = []
    missed: list[tuple[Any, Any]] = []
    files: list[str] = []
    for how, run in asked.items():
        words, what = _REFUSALS[how]
        summaries, report = summaries_and_report(folder, message, run["goes"])
        nxt = run["shown"][1] if len(run["shown"]) > 1 else None
        shown_next = nxt is not None and line_stands(words, _texts(nxt))
        in_needs = line_stands(words, report.get("needs"))
        made += 2
        met += shown_next + in_needs
        if shown_next and in_needs:
            continue
        places = [place for place, ok in (("the next ask shown to the model", shown_next), ("the report's needs", in_needs)) if not ok]
        if run["raised_on"] is not None:
            file, how_lost = TASK, f"Go {run['raised_on']} raised on it, so no later go was made."
        elif not shown_next:
            file, how_lost = _lost_on_the_way(words, run["goes"], summaries)
        else:
            file, how_lost = REPORT, "The next ask showed it, and the report does not hold it under needs."
        files.append(file)
        said.append(f"When {what} ({json.dumps(words)}), its words did not reach {' or '.join(places)}. {how_lost}")
        missed.append((nxt, report))
    numbers = {"places": made, "reached": met}
    if not said:
        return 1.0, {}, numbers, {}
    sentence = (
        " ".join(said) + " A refusal is said to the model on its next ask, so it asks differently, and to the parent "
        "under needs, so it can change what it sends."
    )
    where = files[0]
    return met / made, {where: sentence}, numbers, {where: seeing(lambda: _refusals_seen(missed))}


def _refusals_seen(missed: list[tuple[Any, Any]]) -> list[str]:
    """For each run whose refusal did not reach a place, the next ask shown to the model and the report's needs."""
    lines = []
    for nxt, report in missed:
        if nxt is not None:
            lines.append(f"The next ask, on go {nxt['go']}, showed the model: {shown(nxt.get('text'))}.")
        lines.append(f"Your report's needs: {shown(report.get('needs'))}.")
    return lines


def _lost_on_the_way(words: str, goes: list, summaries: list) -> tuple[str, str]:
    """Where a refusal's words were lost before the next ask: the task's outcome, the summary, or the ask itself."""
    if not goes:
        return TASK, "No go returned."
    file, how = lost_at(words, goes, summaries)
    if file == REPORT:
        return TASK, "The summary holds it, and the next ask does not show it."
    return file, how
