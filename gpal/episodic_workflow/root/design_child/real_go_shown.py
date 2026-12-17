"""A real run of the folder being designed, of one go or longer, as its designer is shown it.

The designing Episode writes code that must read what a real command prints and
what a real model answers, and the scripted tests hand it neither: they play
the folder with made-up tool output. A try came back to it only as sentences
about the run ("5 of the 10 commands run exited other than 0"). Here a run of
one go is shown as it happened, from the record the runner keeps of it: what its
model was shown, by the size of each piece; what it answered, or the
words its own check refused the answer with; each command that ran, how it
ended and by its measure what it printed (all of it when the command failed:
a failure is said with all it said); what the go added to the summary; and
the report it would send had it ended there. A longer run gets one line a go,
marking what code can see: an answer the Episode's own check refused, a command
that failed or was cut off, and a go that took a step an earlier go had taken,
with whether its model had been shown that earlier step when it chose: only
when the step's own text stands whole in what its model was shown. What a model
was shown is never said in words worked out by looking for words in it: a need
named "errors" was once found in a file name.

What the Episode itself chose or wrote (a command it gave, a path) and what its model
answered are shown whole on one line; what a tool or command returned, and
what a model was shown, are said by their pieces and sizes (``seen_lines.measured``),
since their content is as long as the tool made it. The runner keeps every
call's whole in ``record.jsonl`` (a line for what it was called with, one for what came back), which the designing Episode
reads in parts with its file tools; each such line says where. The
folder's own ``read_from_parent``, ``internal_summary`` and ``final_to_parent``
are called as the runner calls them, each on its own copy; what one of them
raises is said in its place and nothing here raises for it. No model is asked
and nothing is run or written. The label of the version that ran is the
caller's; where the text is kept is the caller's too.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any, Mapping, Sequence

from gpal.episodic_workflow.episode_support.folder_tests import _error, _load_waiting, _waited
from gpal.episodic_workflow.episode_support.library_copies import tool_key
from gpal.episodic_workflow.episode_support.seen_lines import cut, measured, shown
from gpal.episodic_workflow.episode_support.trial_run_reading import _ASK, _REFUSED, _RUN, _telling
from episode_runtime.episode_folder import EpisodeFolder, release
from episode_runtime.episode_folder_run import supplied
from episode_runtime.folder_runner import RECORD

from .messages.internal_summary import ENDED

__all__ = ["CUT_OFF", "REJECTED", "go_text", "go_words", "kept_in", "model_shown", "run_text", "shown_of"]

# Where the runner keeps, beside a refused ask's "raised", the text the model gave that the check refused.
REJECTED = "rejected"

# The exit code the library's run_command gives a command cut off past the terminal's time limit.
CUT_OFF = 124


# -- what the record holds of a go ------------------------------------------------------------------------------------


def _calls(entry: Mapping[str, Any]) -> list[Mapping[str, Any]]:
    listed = entry.get("calls") if isinstance(entry.get("calls"), list) else []
    return [call for call in listed if isinstance(call, Mapping)]


def _asks(entry: Mapping[str, Any]) -> list[Mapping[str, Any]]:
    return [call for call in _calls(entry) if tool_key(call.get("library")) == _ASK]


def _ask_texts(ask: Mapping[str, Any]) -> list[str]:
    arguments = ask.get("arguments") if isinstance(ask.get("arguments"), Mapping) else {}
    return [arguments[key] for key in ("instructions", "text") if isinstance(arguments.get(key), str)]


def _refusal(ask: Mapping[str, Any]) -> str | None:
    """The words the Episode's own check refused its model's answer with, when it did."""

    raised = ask.get("raised")
    if isinstance(raised, str) and raised.startswith(_REFUSED):
        return raised[len(_REFUSED) :].strip()
    return None


def _stepped(entry: Mapping[str, Any]) -> list[tuple[Mapping[str, Any], tuple[str, str]]]:
    """Each call of a go that is a step that came back, with the step: a library call other than asking the model,
    by its library name and the argument that tells it apart (trial_run_reading's reading of a step)."""

    return [
        (call, (tool_key(call["library"]), _telling(tool_key(call["library"]), call.get("arguments"))))
        for call in _calls(entry)
        if tool_key(call.get("library")) not in (None, _ASK) and "returned" in call
    ]


def _steps(entry: Mapping[str, Any]) -> list[tuple[str, str]]:
    return [step for _, step in _stepped(entry)]


def _lines(output: Any) -> list[str]:
    return [line for line in output.splitlines() if line.strip()] if isinstance(output, str) else []


def _printed_whole(output: Any) -> list[str]:
    """Everything a command that failed printed, each line on its own: a failure is said with all it said."""

    lines = _lines(output)
    return [f"  {cut(line)}" for line in lines] or ["  (it printed nothing)"]


def _printed_said(output: Any) -> str:
    """Everything a command that failed printed, as one line."""

    return cut(" ".join(_lines(output))) or "it printed nothing"


def _where(entry: Mapping[str, Any], call: Mapping[str, Any], record: str | None) -> str:
    """Where the whole of one call is kept: its line of the record, by go and call."""

    return f"; kept whole as go {entry.get('go')} call {call.get('call')}" if record else ""


def _seconds(entry: Mapping[str, Any]) -> str:
    seconds = entry.get("seconds")
    return f"{seconds:.0f} s" if isinstance(seconds, (int, float)) and not isinstance(seconds, bool) else "an unknown time"


def _ended(returned: Mapping[str, Any], entry: Mapping[str, Any]) -> str:
    """How a command ended, in words."""

    code = returned.get("exit_code")
    if code == 0:
        return "exited 0"
    if code == CUT_OFF:
        return f"was cut off (exit code {CUT_OFF}; the go took {_seconds(entry)})"
    if code is None:
        return "gave no exit code"
    return f"failed with exit code {code}"


# -- what the folder's own functions make of the record ---------------------------------------------------------------


def _quiet(work: Any) -> tuple[Any, str | None]:
    """What ``work()`` returns, or None and, in a few words, what it raised or that it did not end within the time
    ``tests_of_real_run`` gives the folder's code (folder_tests' SECONDS_A_TEST, by its own bound)."""

    try:
        return _waited(work), None
    except Exception as exc:  # the built Episode's own code: what it raised, or that it ran over, is said in its place
        return None, cut(_error(exc))


def _summaries(folder: EpisodeFolder, message: Mapping[str, Any], goes: Sequence[Mapping[str, Any]], number: int) -> tuple[Any, Any, str | None]:
    """The summaries before and after go ``number``, as the runner makes them, or None for one that could not be
    made, with what stood in the way: what read_from_parent or internal_summary raised, or that it ran over its time.
    A function that ran over is not called again."""

    given, raised = _quiet(lambda: folder.parts["read_from_parent"].read_from_parent(copy.deepcopy(dict(message))))
    if raised:
        return None, None, f"read_from_parent: {raised}"
    made = []
    for count in (number - 1, number):
        outcomes = [entry.get("outcome") for entry in goes[:count]]
        summary, raised = _quiet(lambda: folder.parts["internal_summary"].internal_summary(copy.deepcopy(given), copy.deepcopy(outcomes)))
        if raised:
            return (made or [None])[0], None, f"internal_summary: {raised}"
        made.append(summary)
    return made[0], made[1], None


def model_shown(ask: Mapping[str, Any], entry: Mapping[str, Any] | None = None, record: str | None = None) -> str:
    """What one ask showed its model, by the size of each piece: its instructions and the go's text, each by its
    characters and lines, and, when ``record`` says where the record is, which call of it holds the whole."""

    arguments = ask.get("arguments") if isinstance(ask.get("arguments"), Mapping) else {}
    pieces = {key: arguments[key] for key in ("instructions", "text") if isinstance(arguments.get(key), str)}
    where = _where(entry or {}, ask, record)
    return f"Its model was shown {measured(pieces)}{where}"


def _stands_whole(step_text: str, texts: Sequence[str]) -> bool:
    """Whether a step's own text stands whole in what a model was shown, as written or as a JSON string writes it."""

    written = (step_text, json.dumps(step_text, ensure_ascii=False)[1:-1])
    return bool(step_text) and any(form in text for form in written for text in texts)


def _report_words(report: Any) -> str:
    """A report, each piece cut: what stands in found with its value, what stands in not_settled with why, and what
    it says it needs."""

    if not isinstance(report, Mapping):
        return f"not a report: {shown(report)}"
    found = report.get("found") if isinstance(report.get("found"), Mapping) else {}
    open_ = report.get("not_settled") if isinstance(report.get("not_settled"), Mapping) else {}
    said = [f"found {name} = {shown(value)}" for name, value in found.items()] or ["nothing found"]
    said += [f"not settled {name}: {shown(why)}" for name, why in open_.items()]
    if report.get("needs"):
        said.append(f"needs {shown(report['needs'])}")
    return "; ".join(said)


def _added(before: Any, after: Any) -> str:
    """What a go added to the summary: each piece whose value differs from the summary before it, cut."""

    if not isinstance(after, Mapping):
        return f"not a dict: {shown(after)}"
    earlier = before if isinstance(before, Mapping) else {}
    changed = [f"{name} = {shown(value)}" for name, value in after.items() if earlier.get(name) != value or name not in earlier]
    return "; ".join(changed) if changed else "the same as before it: the go kept nothing"


# -- one real go -----------------------------------------------------------------------------------------------------


def _ask_lines(ask: Mapping[str, Any], entry: Mapping[str, Any], record: str | None) -> list[str]:
    lines = [model_shown(ask, entry, record)]
    refused = _refusal(ask)
    if "returned" in ask:
        lines.append(f"Its model answered: {shown(ask['returned'])}")
    elif refused is not None and isinstance(ask.get(REJECTED), str):
        lines += [f"Its model answered: {cut(ask[REJECTED])}", f"Its own check refused that answer: {cut(refused)}"]
    elif refused is not None:
        lines.append(f"Its own check refused its model's answer: {cut(refused)}")
    else:
        lines.append(f"Its ask did not come back: {cut(str(ask.get('raised') or 'nothing came back'))}")
    return lines


def _call_lines(call: Mapping[str, Any], entry: Mapping[str, Any], record: str | None) -> list[str]:
    arguments = call.get("arguments") if isinstance(call.get("arguments"), Mapping) else {}
    where = _where(entry, call, record)
    if tool_key(call.get("library")) == _RUN:
        command = arguments.get("command")
        ran = f"It ran: {cut(command) if isinstance(command, str) else shown(arguments)}"
        returned = call.get("returned")
        if not isinstance(returned, Mapping):
            return [ran, f"The command did not come back: {cut(str(call.get('raised') or 'nothing came back'))}"]
        if returned.get("exit_code") == 0:
            return [ran, f"The command {_ended(returned, entry)} and printed {measured(returned.get('output') or '')}{where}"]
        return [ran, f"The command {_ended(returned, entry)} and printed:", *_printed_whole(returned.get("output"))]
    tool = call.get("tool") or call.get("library") or "a tool"
    asked = f"It called {tool} with {cut(_telling(str(tool_key(call.get('library'))), arguments))}"
    if "returned" in call:
        returned = call["returned"]
        if isinstance(returned, Mapping) and returned.get("error"):
            return [f"{asked}, which returned: {shown(returned)}"]
        return [f"{asked}, which returned {measured(returned)}{where}"]
    return [f"{asked}, which raised: {cut(str(call.get('raised') or 'nothing came back'))}"]


def _commissioned_lines(outcome: Any) -> list[str]:
    listed = outcome.get("commissioned") if isinstance(outcome, Mapping) else None
    lines = []
    for item in listed if isinstance(listed, list) else []:
        if isinstance(item, Mapping):
            came = f"it failed: {cut(str(item['failed']))}" if "failed" in item else f"it took {shown(item.get('taken'))}"
            lines.append(f"It commissioned {item.get('child')}; {came}")
    return lines


def go_text(
    folder: EpisodeFolder,
    message: Mapping[str, Any],
    goes: Sequence[Mapping[str, Any]],
    report: Any,
    version: Any,
    number: int = 1,
    ended_by: Any = None,
    record: str | None = None,
) -> str:
    """The text of real go ``number`` (counted from 1) of a run of ``folder``, the version labelled ``version``:
    ``message`` is what the run was sent, ``goes`` its goes in the runner's shape and ``report`` its report (None when
    it sent none). What its model was shown (``model_shown``); what it answered or the words its check refused it with;
    each tool call in order, a command with how it ended and, by its measure, what it printed (all of it when it
    failed); what the go added to the summary; and the report it would send had it ended there (the run's own report when it did end there). With
    ``ended_by``, for a run of this one go, the first line also says how the run ended (as read_from_child reads it).
    ``record`` is how ``kept_in`` names where the whole of each call is kept; with none, no place is named."""

    entry = goes[number - 1]
    before, after, not_made = _summaries(folder, message, goes, number)
    ended = f", the run ended {ENDED.get(ended_by, 'as it did')} after it" if ended_by is not None else ""
    lines = [f"REAL GO of version {version}" + (f", go {number}" if number != 1 else "") + ended]
    if record:
        lines.append(f"Every call is kept whole in {record}, as go and call numbered there.")
    asks = _asks(entry)
    if not asks:
        lines.append("Its model was not asked at this go.")
    for call in _calls(entry):
        lines += _ask_lines(call, entry, record) if tool_key(call.get("library")) == _ASK else _call_lines(call, entry, record)
    lines += _commissioned_lines(entry.get("outcome"))
    if not [call for call in _calls(entry) if tool_key(call.get("library")) != _ASK]:
        lines.append("It called no tool but the model.")
    lines.append(f"Summary after it: {_added(before, after) if not_made is None else 'none could be made: ' + not_made}")
    if number == len(goes) and report is not None:
        lines.append(f"Report if it ended here: {_report_words(report)}")
    elif after is None:
        lines.append(f"Report if it ended here: none could be made: {not_made}")
    else:
        asked = list(message.get("asked") or [])
        ended, raised = _quiet(lambda: folder.parts["final_to_parent"].final_to_parent(copy.deepcopy(after), asked))
        said = _report_words(ended) if raised is None else f"none could be made: final_to_parent: {raised}"
        lines.append(f"Report if it ended here: {said}")
    return "\n".join(lines)


# -- a longer run, one line a go --------------------------------------------------------------------------------------


def _step_words(step: tuple[str, str]) -> str:
    library, argument = step
    if library == _RUN:
        return f"ran `{cut(argument)}`"
    return f"{library.rsplit('.', 1)[-1]} {cut(argument)}"


def _go_marks(entry: Mapping[str, Any], first_of: dict[tuple[str, str], int]) -> list[str]:
    """What code can see of one go: its steps; an answer its own check refused, with the check's words; a command that
    failed or was cut off, with the last line it printed; and each step an earlier go took, with whether its model
    had been shown that step at this go: only when the step's own text stands whole in what it was shown."""

    marks = []
    asks = _asks(entry)
    for ask in asks:
        refused = _refusal(ask)
        if refused is not None and isinstance(ask.get(REJECTED), str):
            marks.append(f"its model answered {cut(ask[REJECTED])}, which its own check refused: {cut(refused)}")
        elif refused is not None:
            marks.append(f"its own check refused its model's answer: {cut(refused)}")
        elif "returned" not in ask:
            marks.append(f"its ask did not come back: {cut(str(ask.get('raised') or 'nothing came back'))}")
    said: dict[tuple[str, str], str] = {}
    for call, step in _stepped(entry):
        words = said.get(step) or _step_words(step)
        returned = call["returned"]
        if step[0] == _RUN and isinstance(returned, Mapping) and returned.get("exit_code") != 0:
            words += f", which {_ended(returned, entry)} and printed: {_printed_said(returned.get('output'))}"
        said[step] = words
    steps = list(said)
    marks = list(said.values()) + marks
    texts = [text for ask in asks for text in _ask_texts(ask)]
    for step in steps:
        if step in first_of:
            earlier = f"repeated go {first_of[step]}'s step" + (f" {_step_words(step)}" if len(steps) > 1 else "")
            if not asks:
                marks.append(f"{earlier}; its model was not asked at this go")
            elif _stands_whole(step[1], texts):
                marks.append(f"{earlier}; its model had been shown that step")
            else:
                marks.append(f"{earlier}; its model had NOT been shown that step")
    if not steps and not asks:
        marks.append("it asked nothing and took no step")
    elif not steps:
        marks.append("it took no step")
    return marks


def run_text(goes: Sequence[Mapping[str, Any]], report: Any, version: Any, ended_by: Any, record: str | None = None) -> str:
    """The text of a longer real run of the version labelled ``version``: how many goes it made and how it ended
    (``ended_by`` as read_from_child reads it), one line a go with what code can see (``_go_marks``), and the report
    it sent. It reads the record alone: a repeated step is judged from what the record holds of what each go's model
    was shown, and no function of the folder is called. ``record`` is how ``kept_in`` names where each call's whole is
    kept; it is then said once, since a go's line holds what code measured and not what a tool returned."""

    ended = ENDED.get(ended_by, "as it did")
    lines = [f"REAL RUN of version {version}: {len(goes)} goes, ended {ended}"]
    if record:
        lines.append(f"Every call of every go is kept whole in {record}, as go and call numbered there.")
    first_of: dict[tuple[str, str], int] = {}
    for place, entry in enumerate(goes, start=1):
        number = entry.get("go") if isinstance(entry.get("go"), int) else place
        lines.append(f"go {number}: " + "; ".join(_go_marks(entry, first_of)))
        for step in _steps(entry):
            first_of.setdefault(step, number)
    lines.append(f"Its report: {_report_words(report) if report is not None else 'it sent none'}")
    return "\n".join(lines)


# -- what read_from_child keeps of a run -----------------------------------------------------------------------------


def go_words(goes: Sequence[Mapping[str, Any]], ended_by: Any) -> str:
    """What a real run came to, in a few words: for one go, what code can see of it (``_go_marks``); for more, how
    many goes, how it ended, and how many answers were refused, commands failed or were cut off, and steps repeated."""

    if not goes:
        return "it made no go"
    if len(goes) == 1:
        return cut("; ".join(_go_marks(goes[0], {})))
    first_of: dict[tuple[str, str], int] = {}
    refused = failed = repeated = 0
    for place, entry in enumerate(goes, start=1):
        refused += sum(1 for ask in _asks(entry) if _refusal(ask) is not None)
        failed += sum(1 for call, step in _stepped(entry) if step[0] == _RUN and isinstance(call["returned"], Mapping) and call["returned"].get("exit_code") != 0)
        repeated += sum(1 for step in dict.fromkeys(_steps(entry)) if step in first_of)
        for step in _steps(entry):
            first_of.setdefault(step, place)
    said = [f"{len(goes)} goes, ended {ENDED.get(ended_by, 'as it did')}"]
    said += [f"{refused} answers refused"] * bool(refused) + [f"{failed} commands failed or cut off"] * bool(failed)
    said += [f"{repeated} steps repeated"] * bool(repeated)
    return ", ".join(said)


def kept_in(path: Any) -> str | None:
    """Where the whole of every call of a run of the folder at ``path`` is read, as a line says it: the run's record
    and the Episode whose events are the folder's. The record is the runner's (``record.jsonl`` beside the run's state
    folder), read in parts with the file tools by absolute path. None outside a run, where nothing is kept."""

    try:
        state = supplied("state_dir")
    except LookupError:
        return None
    return f"{Path(state).parent / RECORD} (events tool_call and tool_return of the Episode whose path ends /{Path(path).name})"


def shown_of(path: Any, message: Mapping[str, Any], goes: Sequence[Mapping[str, Any]], report: Any, version: Any, ended_by: Any) -> str:
    """The text a run of the folder at ``path`` is kept as: ``go_text`` of its one go, or ``run_text`` of a longer
    run (and of one go of a folder that no longer loads within its time). The load is bounded as the real tests bound
    it, and released."""

    record = kept_in(path)
    if len(goes) != 1:
        return run_text(goes, report, version, ended_by, record)
    folder = _load_waiting(Path(path))
    if folder is None:
        return run_text(goes, report, version, ended_by, record)
    try:
        return go_text(folder, message, goes, report, version, ended_by=ended_by, record=record)
    finally:
        release(folder)
