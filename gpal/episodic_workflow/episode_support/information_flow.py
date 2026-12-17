"""How much of what an Episode's tools returned gets through each hop of its chain, and where it stops.

Every Episode is the same chain: its tools return something on a go, ``task.py``'s
``go`` returns an outcome, ``internal_summary(given, outcomes)`` makes the summary,
the next go's model is asked with a text the task builds from that summary, and
``final_to_parent(summary, asked)`` makes the report the parent reads. Records of
Episodes the designing Episode built show what was found dying along it: one ran
searches that returned 0, 6 and 10 hits, located 9 papers, and its report sent the
parent one sentence with a count in it. How little is handed on is to be set
against how much of what matters gets through; code cannot judge what matters, but
it can say exactly what got through each hop, what did not, and at which file the
flow stopped. That is what this says, with no judgment of whether it is good.

The units that flow are the lines the library's tools returned on a go (a terminal
command's output, a file read's text without its line numbers, a search's matched
lines), non-empty, runs of white space counted as one, of at least ``LINE_CHARS``
characters (a shorter line, a number or a word, stands anywhere by chance), and new
when they came: no earlier go's tools had returned them. The reading is
``trial_run_reading``'s, made here with one difference: a search match is its bare
text, where that reading puts its path and line number before it, a form no
outcome or summary would hold it in.

A line stands at a station when it is found in the station written as JSON text,
with runs of white space counted as one and JSON escaping handled on both sides
(``pieces_read``'s matching), not inside a longer word. The stations: the outcome
of the go that got the line; the summary after that go and the summary at the end
of the run; the text the model was shown at the next go (the ``instructions`` and
``text`` of the ``ask_model`` calls recorded in that go); the report. A station is
read as it stands and also with one level of JSON string escaping undone in its
text, since a task that shows its model the summary often writes it in with
``json.dumps``, and a line then stands in the ask escaped once more.

The folder's ``read_from_parent`` and ``internal_summary`` are called, each on its
own deep copy, as the runner calls them; ``task.go`` is never called and no model
is asked. When no report is handed in, it is made here as the runner makes it,
``final_to_parent(last summary, asked)``, so scripted goes can be read too.
Whatever those functions do, this does not raise: a station a function could not
make is said under its file, and every hop that does not need it is still
measured. No line a tool returned is ever put in the result: only counts.
"""

from __future__ import annotations

import copy
import json
import re
from typing import Any, Mapping

from gpal.episodic_workflow.episode_support.file_tools import read_file, search_files
from gpal.episodic_workflow.episode_support.library_copies import tool_key
from gpal.episodic_workflow.episode_support.pieces_read import REPORT_FILE, SUMMARY_FILE, _as_in_json, _flat, _stands_in, _text
from gpal.episodic_workflow.episode_support.printed_numbers import commands_of
from gpal.episodic_workflow.episode_support.trial_run_reading import _ASK, _LINE_NUMBER, TASK, _library_name, _plain
from episode_runtime.episode_folder import EpisodeFolder

__all__ = ["HOPS", "LINE_CHARS", "STOPS", "information_flow", "line_stands"]

READER_FILE = "messages/read_from_parent.py"

# The shortest line followed: shorter text (a number, a word, a short label) would stand in a station by chance.
LINE_CHARS = 12

HOPS = (
    "returned_to_outcome",
    "returned_to_summary",
    "kept_to_the_end",
    "summary_to_next_ask",
    "summary_to_report",
    "whole_path",
)

# Where a line that did not reach the report was last seen, in the order a line travels; the last is for a line
# whose next station a function of the folder could not make.
STOPS = (
    "never_in_the_outcome",
    "in_the_outcome_not_the_summary",
    "in_the_summary_gone_by_the_end",
    "in_the_last_summary_not_the_report",
    "before_a_station_not_made",
)

_READ, _SEARCH = _library_name(read_file), _library_name(search_files)

# One JSON string escape, as text written with json.dumps holds it.
_JSON_ESCAPE = re.compile(r'\\(["\\/bfnrt]|u[0-9a-fA-F]{4})')

# The longest error message of the folder's code said in the result; a longer one is named by its kind only.
_SAID_ERROR = 120


# -- the lines ------------------------------------------------------------------------------------------------------


def _lines_returned(entry: Any) -> list[str]:
    """The lines a go's library tools returned, runs of white space as one, empty ones left out, each once."""
    entry = entry if isinstance(entry, Mapping) else {}
    calls = entry.get("calls") if isinstance(entry.get("calls"), list) else []
    texts = [command["output"] for command in commands_of(dict(entry))]
    for call in calls:
        returned = call.get("returned") if isinstance(call, Mapping) else None
        if not isinstance(returned, Mapping):
            continue
        if tool_key(call.get("library")) == _READ and isinstance(returned.get("text"), str):
            texts.append("\n".join(_LINE_NUMBER.sub("", line) for line in returned["text"].splitlines()))
        elif tool_key(call.get("library")) == _SEARCH and isinstance(returned.get("matches"), list):
            texts.extend(
                match["text"] for match in returned["matches"] if isinstance(match, Mapping) and isinstance(match.get("text"), str)
            )
    return list(dict.fromkeys(plain for text in texts for plain in map(_plain, text.splitlines()) if plain))


def _ask_texts(entry: Any) -> list[str] | None:
    """The instructions and text of each ``ask_model`` call recorded in a go; None when the go recorded no ask."""
    calls = entry.get("calls") if isinstance(entry, Mapping) and isinstance(entry.get("calls"), list) else []
    asks = [call for call in calls if isinstance(call, Mapping) and tool_key(call.get("library")) == _ASK]
    if not asks:
        return None
    texts = []
    for ask in asks:
        arguments = ask.get("arguments") if isinstance(ask.get("arguments"), Mapping) else {}
        texts.extend(arguments[key] for key in ("instructions", "text") if isinstance(arguments.get(key), str))
    return texts


def _unescaped(value: Any) -> Any:
    """``value`` with one level of JSON string escaping undone in every text it holds."""
    if isinstance(value, str):
        return _JSON_ESCAPE.sub(lambda match: json.loads(f'"\\{match.group(1)}"'), value)
    if isinstance(value, dict):
        return {key: _unescaped(inner) for key, inner in value.items()}
    if isinstance(value, (list, tuple)):
        return [_unescaped(inner) for inner in value]
    return value


def _station(value: Any) -> tuple[str, ...]:
    """A station as the texts a line is looked for in: as it stands, and with one level of escaping undone."""
    written = _flat(_text(value))
    try:
        undone = _flat(_text(_unescaped(value)))
    except RecursionError:  # a value the folder's code made to hold itself is read as it stands
        return (written,)
    return (written,) if undone == written else (written, undone)


def _stands(needle: str, station: tuple[str, ...] | None) -> bool:
    return station is not None and any(_stands_in(needle, text) for text in station)


def line_stands(line: str, value: Any) -> bool:
    """Whether ``line`` stands in ``value`` as a station holds a line: in its JSON text, runs of white space as one,
    as it stands or with one level of escaping undone, and not inside a longer word."""
    return _stands(_as_in_json(_plain(line)), _station(value))


# -- the stations the folder's functions make -----------------------------------------------------------------------


def _said_error(exc: BaseException, needles: list[str]) -> str:
    """The kind of what was raised, with its message when that is short and holds no line a tool returned."""
    message = " ".join(str(exc).split())
    flat = _flat(_text(message))
    if not message or len(message) > _SAID_ERROR or any(_stands_in(needle, flat) for needle in needles):
        return type(exc).__name__
    return f"{type(exc).__name__}: {message}"


def _given(folder: EpisodeFolder, message: Any, needles: list[str], said: dict[str, list[str]]) -> dict | None:
    try:
        given = folder.parts["read_from_parent"].read_from_parent(copy.deepcopy(message))
    except Exception as exc:  # the Episode's own code: said under its file
        said.setdefault(READER_FILE, []).append(f"read_from_parent raised {_said_error(exc, needles)}, so no summary could be made")
        return None
    if not isinstance(given, dict):
        said.setdefault(READER_FILE, []).append(
            f"read_from_parent returned a {type(given).__name__}, not a dict, so no summary could be made"
        )
        return None
    return given


def _summaries(
    folder: EpisodeFolder, given: dict | None, outcomes: list, numbers: list[int], needles: list[str], said: dict[str, list[str]]
) -> list[dict | None]:
    """The summary after each go, as the runner makes it; None where none could be made."""
    if given is None:
        return [None] * len(outcomes)
    summarize = folder.parts["internal_summary"].internal_summary
    made: list[dict | None] = []
    for k in range(1, len(outcomes) + 1):
        try:
            summary = summarize(copy.deepcopy(given), copy.deepcopy(outcomes[:k]))
        except Exception as exc:  # the Episode's own code: said under its file
            said.setdefault(SUMMARY_FILE, []).append(f"it raised {_said_error(exc, needles)} on the summary after go {numbers[k - 1]}")
            made.append(None)
            continue
        if not isinstance(summary, dict):
            said.setdefault(SUMMARY_FILE, []).append(
                f"on the summary after go {numbers[k - 1]} it returned a {type(summary).__name__}, not a dict"
            )
            made.append(None)
            continue
        made.append(summary)
    return made


def _report(
    folder: EpisodeFolder, report: Any, last: dict | None, asked: list, needles: list[str], said: dict[str, list[str]]
) -> tuple[Any, str | None]:
    """The report and where it came from: the run, or made here from the last summary; (None, None) when neither."""
    if report is not None:
        return report, "the run"
    if last is None:
        said.setdefault(REPORT_FILE, []).append("no report was handed in and none could be made, since there is no last summary")
        return None, None
    try:
        made = folder.parts["final_to_parent"].final_to_parent(copy.deepcopy(last), list(asked))
    except Exception as exc:  # the Episode's own code: said under its file
        said.setdefault(REPORT_FILE, []).append(f"it raised {_said_error(exc, needles)} on the last summary")
        return None, None
    if not isinstance(made, dict):
        said.setdefault(REPORT_FILE, []).append(f"on the last summary it returned a {type(made).__name__}, not a dict")
        return None, None
    return made, "made here"


# -- the measure ----------------------------------------------------------------------------------------------------


def _hop(through: int, of: int) -> dict[str, Any]:
    return {"share": through / of if of else None, "through": through, "of": of}


def _count(number: int, one: str, many: str) -> str:
    return f"{number:,} {one if number == 1 else many}"


def information_flow(folder: EpisodeFolder, message: Mapping[str, Any], goes: list[dict], report: Any = None) -> dict:
    """How much of what the tools returned on each go of a run reaches each station of ``folder``'s chain.

    ``message`` is what the run was sent (``{"settle", "for", "asked", "given"}``), ``goes`` the run's goes in the
    runner's shape, real or scripted, and ``report`` the run's report (``{"found", "not_settled", "needs"}``), or
    None to have it made here from the last summary. Returns::

        {"lines": {"returned", "new"},
         "hops": {hop: {"share", "through", "of"}} for each of HOPS,
         "where_it_stops": {stop: count} for each of STOPS,
         "sizes": {"returned", "last_summary", "last_ask", "report"},
         "report_from": "the run" | "made here" | None,
         "not_made": {file: [plain words]},
         "by_file": {"task.py", "messages/internal_summary.py", "messages/final_to_parent.py": one sentence each}}

    ``lines`` counts the lines the tools returned and the new ones among them (of at least LINE_CHARS characters):
    the units every hop follows. A share is ``through / of`` from 0 to 1, None when ``of`` is 0; a line is counted in
    ``of`` only when both stations of the hop could be made. ``kept_to_the_end`` follows the lines of every go but
    the last, which no later summary could drop. ``summary_to_next_ask`` follows the lines of every go but the last
    whose next go recorded an ask. ``sizes`` are characters: of every line the tools returned (runs of white space
    as one), and of the last summary, the last go's asks (instructions and text) and the report, each None when it
    was not made. ``not_made`` names, under the file whose function it is, each station that function could not make.
    """
    goes = [entry if isinstance(entry, Mapping) else {} for entry in (goes if isinstance(goes, list) else [])]
    numbers = [
        entry["go"] if isinstance(entry.get("go"), int) and not isinstance(entry.get("go"), bool) else place
        for place, entry in enumerate(goes, start=1)
    ]
    outcomes = [entry.get("outcome") for entry in goes]
    asked = message.get("asked") if isinstance(message, Mapping) and isinstance(message.get("asked"), list) else []

    # Each new line: the place of its go, its text as JSON text would hold it.
    units: list[tuple[int, str]] = []
    seen: set[str] = set()
    returned_chars = returned_count = 0
    for place, entry in enumerate(goes):
        lines = _lines_returned(entry)
        returned_count += len(lines)
        returned_chars += sum(len(line) for line in lines)
        units += [(place, _as_in_json(line)) for line in lines if line not in seen and len(line) >= LINE_CHARS]
        seen.update(lines)
    needles = [needle for _, needle in units]

    said: dict[str, list[str]] = {}
    given = _given(folder, message, needles, said)
    summaries = _summaries(folder, given, outcomes, numbers, needles, said)
    last = summaries[-1] if summaries else None
    made_report, report_from = _report(folder, report, last, asked, needles, said)
    asks = [_ask_texts(entry) for entry in goes]

    def written(value: Any) -> tuple[str, ...] | None:
        return None if value is None else _station(value)

    outcome_texts = [_station(outcome) for outcome in outcomes]
    summary_texts = [written(summary) for summary in summaries]
    ask_texts = [written(texts) for texts in asks]
    last_text = summary_texts[-1] if summary_texts else None
    report_text = written(made_report)

    counts = {hop: [0, 0] for hop in HOPS}
    stops = dict.fromkeys(STOPS, 0)
    n = len(goes)

    def hop(name: str, through: bool) -> None:
        counts[name][1] += 1
        counts[name][0] += through

    for place, needle in units:
        in_outcome = _stands(needle, outcome_texts[place])
        after = summary_texts[place]
        in_after = _stands(needle, after)
        in_last = _stands(needle, last_text)
        in_report = _stands(needle, report_text)
        hop("returned_to_outcome", in_outcome)
        if after is not None:
            hop("returned_to_summary", in_after)
        if in_after and place < n - 1 and last_text is not None:
            hop("kept_to_the_end", in_last)
        if in_after and place < n - 1 and ask_texts[place + 1] is not None:
            hop("summary_to_next_ask", _stands(needle, ask_texts[place + 1]))
        if in_last and report_text is not None:
            hop("summary_to_report", in_report)
        if report_text is not None:
            hop("whole_path", in_report)
        if in_report:
            continue
        if in_last:
            stops["in_the_last_summary_not_the_report" if report_text is not None else "before_a_station_not_made"] += 1
        elif in_after:
            stops["in_the_summary_gone_by_the_end" if last_text is not None else "before_a_station_not_made"] += 1
        elif in_outcome:
            stops["in_the_outcome_not_the_summary" if after is not None else "before_a_station_not_made"] += 1
        else:
            stops["never_in_the_outcome"] += 1

    hops = {name: _hop(*counts[name]) for name in HOPS}
    last_asks = next((texts for texts in reversed(asks) if texts is not None), None)
    sizes = {
        "returned": returned_chars,
        "last_summary": None if last_text is None else len(_text(last)),
        "last_ask": None if last_asks is None else sum(len(text) for text in last_asks),
        "report": None if report_text is None else len(_text(made_report)),
    }
    flow = {"units": len(units), "goes_with_units": len({place for place, _ in units}), "goes": n}
    return {
        "lines": {"returned": returned_count, "new": len(units)},
        "hops": hops,
        "where_it_stops": stops,
        "sizes": sizes,
        "report_from": report_from,
        "not_made": said,
        "by_file": {
            TASK: _task_sentence(flow, hops, sizes),
            SUMMARY_FILE: _summary_sentence(flow, hops, sizes, said),
            REPORT_FILE: _report_sentence(flow, hops, sizes, report_from, said),
        },
    }


# -- the sentences --------------------------------------------------------------------------------------------------


def _chars(size: int | None) -> str:
    return "not made" if size is None else _count(size, "character", "characters")


def _problems(said: dict[str, list[str]], *files: str) -> str:
    words = [f"{file}: {each}" if file != files[0] else each for file in files for each in said.get(file, [])]
    return "; " + "; ".join(words) if words else ""


def _task_sentence(flow: dict, hops: dict, sizes: dict) -> str:
    if not flow["units"]:
        return (
            f"{TASK}: the tools returned no new line of at least {LINE_CHARS} characters on any of the "
            f"{_count(flow['goes'], 'go', 'goes')}, so nothing could be followed from them."
        )
    outcome = hops["returned_to_outcome"]
    said = (
        f"the tools returned {_count(flow['units'], 'new line', 'new lines')} on "
        f"{flow['goes_with_units']} of the {_count(flow['goes'], 'go', 'goes')} and the outcomes of those goes hold "
        f"{outcome['through']:,} of them"
    )
    ask = hops["summary_to_next_ask"]
    if ask["of"]:
        said += (
            f"; of the {_count(ask['of'], 'line', 'lines')} that stood in the summary after a go a next go followed, "
            f"the text the model was shown at that next go holds {ask['through']:,}"
        )
    else:
        said += "; no line stood in the summary after a go that a go with a recorded ask followed, so what the model was shown could not be set against the summary"
    return f"{TASK}: {said}; the last ask is {_chars(sizes['last_ask'])} against {_chars(sizes['returned'])} returned."


def _summary_sentence(flow: dict, hops: dict, sizes: dict, said: dict[str, list[str]]) -> str:
    problems = _problems(said, SUMMARY_FILE, READER_FILE)
    if not flow["units"]:
        return f"{SUMMARY_FILE}: no new line was returned, so what the summary keeps of them could not be seen{problems}."
    summary, kept = hops["returned_to_summary"], hops["kept_to_the_end"]
    if not summary["of"]:
        return f"{SUMMARY_FILE}: no summary after a go could be made, so what it keeps of the {_count(flow['units'], 'new line', 'new lines')} could not be seen{problems}."
    words = f"the summary after each go holds {summary['through']:,} of the {summary['of']:,} new lines its go's tools returned"
    if kept["of"]:
        words += f"; of the {_count(kept['of'], 'line', 'lines')} it held after a go before the last, {kept['through']:,} still stand in the last summary"
    elif summary["through"]:
        words += "; no line it held after a go before the last could be followed to the last summary"
    return f"{SUMMARY_FILE}: {words}; the last summary is {_chars(sizes['last_summary'])} against {_chars(sizes['returned'])} returned{problems}."


def _report_sentence(flow: dict, hops: dict, sizes: dict, report_from: str | None, said: dict[str, list[str]]) -> str:
    problems = _problems(said, REPORT_FILE)
    if report_from is None:
        return f"{REPORT_FILE}: there is no report, so what reaches the parent could not be seen{problems}."
    made = " (made here from the last summary, as the runner makes it)" if report_from == "made here" else ""
    if not flow["units"]:
        return f"{REPORT_FILE}: no new line was returned, so what the report passes on of them could not be seen; the report{made} is {_chars(sizes['report'])}{problems}."
    report, whole = hops["summary_to_report"], hops["whole_path"]
    if report["of"]:
        words = f"the last summary held {report['of']:,} of the lines the tools returned and the report{made} holds {report['through']:,} of them"
    else:
        words = f"the last summary held none of the lines the tools returned, so the report{made} had none of them to pass on"
    return (
        f"{REPORT_FILE}: {words}; of all {_count(whole['of'], 'new line', 'new lines')} returned, "
        f"{whole['through']:,} reach the report; the report is {_chars(sizes['report'])} against "
        f"{_chars(sizes['returned'])} returned{problems}."
    )
