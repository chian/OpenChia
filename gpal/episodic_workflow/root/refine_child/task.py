"""One go of the refining Episode: its model picks one step, try or test, and code carries it out.

A try replays the record held under settings put over the best taken so far,
with the library's ``replay_settings``; when it is taken, code writes the tuned
Episode's settings file with ``write_file`` and sees that its folder still
loads. A test returns a commission of the tuned Episode, given
``TEST_SECONDS``, after copying its folder as it stands (settings file
included) into this run's own folder for children, where the runner finds it
under its name. The model never names a path; there is no step that ends the
Episode, which only its own yield estimator ends.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from gpal.episodic_workflow.episode_support.model_asking import Rejection
from method_loop.episode_folder import SETTINGS_FILE, EpisodeFolderError, loaded, problems

from .messages.internal_summary import changed, record_lines, test_line

# The time a test run of the tuned Episode is given, in seconds: one of this Episode's own settings. A run its own
# rule has not ended by then is ended after the go in progress.
TEST_SECONDS = 600.0

STEPS = ("try", "test")

# A try needs its settings, and the model service is told so by the branch of "anyOf" a try falls in; a test falls in
# the other branch, which asks nothing more. A form that left "settings" optional let a service answer a try with the
# two required parts alone, which admit then refuses every time.
FORM = {
    "type": "object",
    "properties": {"choice": {"type": "string", "enum": list(STEPS)}, "why": {"type": "string"}},
    "required": ["choice", "why"],
    "anyOf": [
        {"properties": {"choice": {"enum": ["try"]}, "settings": {"type": "object"}}, "required": ["settings"]},
        {"properties": {"choice": {"enum": ["test"]}}},
    ],
}

INSTRUCTIONS = f"""\
You tune the numbers in one Episode's stop rule. An Episode is ended only by its own stop rule: after every go, its \
yield estimator fits a formula to the credit the Episode has earned so far, and the rule ends the run when the formula \
expects too little of one more go. The numbers in that formula and rule, its SETTINGS, were written before the Episode \
had made a go, so they can be far off: a rule that waits too long spends time after the credit has stopped coming, and \
one that stops too soon ends a run while its credit is still coming. What you settle is used by the next run of that \
same Episode. You change its settings and nothing else of it: not its formula, its words or its code.

You are shown its formula, its settings and the text of its yield_estimator.py; what your parent asks you to weigh; \
the settings the record's run ran under and the best taken so far; the record of one run of it, one line a go; the \
last go that gained and where settings end the run; every try so far, one line each; and every test run so far.

Each go you take one of two steps.

try: replay the record under other settings. Answer {{"choice": "try", "why": "...", "settings": {{"name": value}}}}. \
The settings you name are put over the best taken so far; name only keys its SETTINGS holds, each with a value of the \
same kind as the one it replaces (a number for a number, an object for an object, key by key). Code walks the record \
go by go as a run walks it, fitting the formula and asking the rule after each go, and finds where these settings \
would have ended the run. Past the record's end it looks ahead over goes that gain nothing, so settings that stop \
later than the record are seen too. Nothing is run again, so a replay shows only what stopping sooner keeps and saves, \
never what goes that were not made would have earned.

test: run the Episode for a short test. Answer {{"choice": "test", "why": "..."}}. The Episode, under the best \
settings taken so far, is sent the message it is normally sent and given {TEST_SECONDS:.0f} seconds; if its own rule \
has not ended it by then, it is ended after the go in progress. Its goes then become the record every later try \
replays. A test is for when there is no record yet, or the record cannot settle the settings (a run ended before its \
own rule could stop it, say, or settings taken from a record that may not hold for another run). A test takes real \
time; a try takes almost none.

How a try is scored. A stop at a go keeps a share of the credit: the most held up to that go, out of the most the run \
ever held. It saves a share of the time: the time after that go, out of the time up to where the settings the Episode \
began from would have ended the run. The two are combined, each to the weight your parent gave it, by an offset \
product: with even weights, stopping at once and never stopping each score a third, and keeping everything in a \
quarter of the time scores 0.83. A try is taken when it could be replayed, the rule did not raise under it, it does \
not stop before the record's last gain (that would end a run while its credit is still coming), and its score is \
above the best so far. Settings taken are written to the Episode's settings file at once, and the next try starts \
from them.

Your credit is the share of what there was to gain that the best settings taken gained: the score of the best taken, \
less the score of the settings the Episode began from, out of the score of a stop right after the last go that \
gained, less that same score.

An example. An Episode earned 6.57 of 8 in its first go, then wobbled around 7. Its rule expects (gained + hoped) / \
(goes + 1) of the next go and stops below stop_below, with SETTINGS {{"hoped": 1.5, "stop_below": 0.35}}: it would \
have gone on to go 23. The try {{"choice": "try", "why": "the credit stopped coming after go 2, and by go 3 the rule \
expects about 2.2, so stopping below 2.5 ends the run there", "settings": {{"stop_below": 2.5}}}} stops it at go 3, \
keeping 0.993 of the most it held and saving 87% of the time.

When no setting can make the rule stop in the right place (every try either stops before the last gain or not soon \
after it), the formula itself needs a revision. You do not attempt that: your report says so, with the replay as the \
reason.\
"""

# What a try keeps of a replay: where it stops, what it keeps and saves, and its score; not its walk go by go.
REPLAY_PARTS = (
    "settings",
    "stopped_at",
    "within_the_record",
    "ran_would_stop_at",
    "last_gain",
    "stops_while_gaining",
    "kept",
    "time_saved",
    "timed",
    "score",
    "raised",
    "refused",
)


def admit(value):
    if not isinstance(value, dict):
        raise Rejection("not_an_object", "answer", "an answer is one JSON object")
    choice = value.get("choice")
    if choice not in STEPS:
        raise Rejection("unknown_choice", "choice", 'choice is "try" or "test"')
    why = value.get("why")
    if not isinstance(why, str) or not why.strip():
        raise Rejection("missing_part", "why", '"why" is a sentence of text')
    if choice == "test":
        return {"choice": "test", "why": why.strip()}
    settings = value.get("settings")
    if not isinstance(settings, dict) or not settings:
        raise Rejection("missing_part", "settings", '"settings" names at least one setting with its value, {"name": value}')
    return {"choice": "try", "why": why.strip(), "settings": settings}


def _shown(value) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def _where(summary: dict) -> str:
    """The last go that gained on the record, how the record's run ended, and where settings end it."""

    record, standing, on = summary["record"], summary["standing"], summary["best_on_record"]
    goes = record["goes"]
    ended = {"yield_stop": "its own rule stopped it", "time_given": "it was ended by the time it was given"}.get(
        record["ended_by"], "it did not end by its own rule"
    )
    lines = [f"The run ended after go {goes[-1]['go']}: {ended}."]
    if on is None:
        return "\n".join([*lines, "No replay has been made on this record yet."])
    lines.append(f"The last go that gained: {on['last_gain'] if on['last_gain'] is not None else 'none'}.")
    lines.append(f"The settings the Episode began from: {_stop_words(on['ran_would_stop_at'])}.")
    lines.append(f"The best taken so far: {_stop_words(on['stopped_at'])}.")
    if standing is not None and standing["record"] == record["from"]:
        lines.append(
            f"Scores: {standing['began_from']:.4g} where the settings it began from stop, {standing['best']:.4g} for "
            f"the best taken, {standing['after_last_gain']:.4g} for a stop right after the last gain."
        )
    return "\n".join(lines)


def _stop_words(at) -> str:
    return f"stop at go {at}" if at is not None else "do not stop as far as was looked"


def view(summary: dict) -> str:
    """What the model is shown: from the summary, and nothing else."""

    child, record = summary["given"]["child"], summary["record"]
    rule = (
        f"FORMULA:\n{child['formula']}\n\nSETTINGS:\n{_shown(child['settings'])}"
        if not child["problems"]
        else "Its folder does not load:\n" + "\n".join(child["problems"])
    )
    parts = [
        ("ITS STOP RULE", rule),
        ("ITS yield_estimator.py", child["text"] or "(not there)"),
        ("WHAT TO WEIGH", _shown(summary["given"]["refine_for"])),
        (
            "SETTINGS",
            "none yet: there is no record"
            if record is None
            else f"the record's run ran under: {_shown(record['settings'])}\nthe best taken so far: {_shown(summary['best'])}"
            + (f"\nchanged from those it began from: {changed(summary['began_from'], summary['best'])}" if summary["taken"] else ""),
        ),
        (
            "THE RECORD",
            "none: the parent gave no run, and no test run has come back with goes; a try has nothing to replay"
            if record is None
            else ("the run the parent gave" if record["from"] == 0 else f"the test run of go {record['from']}")
            + ":\n"
            + "\n".join(record_lines(record["goes"])),
        ),
        ("WHERE IT GAINED AND WHERE IT ENDS", "none: there is no record" if record is None else _where(summary)),
        ("TRIES", "\n".join(each["line"] for each in summary["tries"]) or "none yet"),
        ("TEST RUNS", "\n".join(test_line(run) for run in summary["tests"]) or "none yet"),
    ]
    if summary["rejected"]:
        parts.append(("YOUR LAST ANSWER COULD NOT BE USED", summary["rejected"]["why"]))
    return "\n\n".join(f"{heading}\n{text}" for heading, text in parts)


def merged(best: dict, settings: dict) -> dict:
    """``settings`` put over ``best``, an object key by key; a key ``best`` does not hold is kept for the replay to
    refuse by name."""

    out = dict(best)
    for name, value in settings.items():
        held = out.get(name)
        out[name] = merged(held, value) if isinstance(held, dict) and isinstance(value, dict) else value
    return out


def differing(own: dict, settings: dict) -> dict:
    """The settings that differ from the Episode's own SETTINGS, an object only with its keys that differ: what its
    settings file holds."""

    out = {}
    for name, value in settings.items():
        if isinstance(value, dict) and isinstance(own.get(name), dict):
            inner = differing(own[name], value)
            if inner:
                out[name] = inner
        elif name not in own or own[name] != value:
            out[name] = value
    return out


def _kept(replay: dict) -> dict:
    return {part: replay.get(part) for part in REPLAY_PARTS}


def _why_not(replay: dict, bar: dict | None) -> str | None:
    """Why a replayed try is not taken, or None when it is."""

    if replay["raised"]:
        return f"the stop rule raised under these settings, {replay['raised']}"
    if replay["stops_while_gaining"]:
        return f"it stops at go {replay['stopped_at']}, before the last gain at go {replay['last_gain']}: the credit was still coming"
    best = bar["score"] if bar is not None else None
    if best is not None and replay["score"] <= best:
        return f"its score {replay['score']:.4g} is not above the best so far, {best:.4g}"
    return None


async def _write(tools, given: dict, settings: dict) -> dict:
    """Write the settings file of the tuned Episode and see that its folder still loads; put it back as it was when
    it does not. What the try's outcome records of the writing."""

    path = Path(given["folder"]) / SETTINGS_FILE
    before = path.read_text(encoding="utf-8") if path.is_file() else None
    text = json.dumps(differing(given["child"]["settings"], settings), indent=2, sort_keys=True) + "\n"
    wrote = await tools["write_file"](str(path), text)
    if wrote["error"]:
        return {"taken": False, "not_taken": f"the settings file could not be written: {wrote['error']}", "written": None}
    found = problems(given["folder"])
    if not found:
        return {"taken": True, "not_taken": None, "written": str(path)}
    if before is None:
        path.unlink()
    else:
        await tools["write_file"](str(path), before)
    return {
        "taken": False,
        "not_taken": "with these settings in its file the folder did not load, so the file was put back as it was: " + " ".join(found),
        "written": None,
    }


async def _try(summary: dict, answer: dict, tools) -> dict:
    given, record = summary["given"], summary["record"]
    outcome = {"did": "try", "why": answer["why"], "settings": answer["settings"]}
    if record is None:
        return outcome | {"nothing_done": True, "not_taken": "there is no record to replay yet; a test run makes one"}
    if given["child"]["problems"]:
        return outcome | {"nothing_done": True, "not_taken": "the Episode's folder does not load, so its rule cannot be replayed"}
    outcome["on_record"] = record["from"]
    weigh, began_from = given["refine_for"], summary["began_from"]
    bar = summary["best_on_record"]
    if bar is None:
        bar = _kept(await tools["replay_settings"](given["folder"], record["goes"], summary["best"], weigh, began_from))
        outcome["bar"] = bar
    candidate = merged(summary["best"], answer["settings"])
    replay = await tools["replay_settings"](given["folder"], record["goes"], candidate, weigh, began_from)
    if replay["refused"]:
        return outcome | {"nothing_done": True, "replay": None, "taken": False, "not_taken": f"the settings could not be tried: {replay['refused']}"}
    outcome["replay"] = _kept(replay)
    why_not = _why_not(outcome["replay"], bar)
    if why_not is not None:
        return outcome | {"taken": False, "not_taken": why_not, "written": None}
    return outcome | await _write(tools, given, replay["settings"])


def _settings_of(folder: Path) -> dict | None:
    """The settings a run of the folder is given, its settings file included; None when it does not load."""

    try:
        with loaded(folder) as episode:
            return episode.settings
    except EpisodeFolderError:
        return None


def _test(summary: dict, answer: dict, children) -> dict:
    given = summary["given"]
    name, source = given["episode"], Path(given["folder"])
    copy_at = Path(children.folder) / name
    if copy_at.exists():
        shutil.rmtree(copy_at)
    if source.is_dir():
        shutil.copytree(source, copy_at, ignore=shutil.ignore_patterns("__pycache__"))
    return {
        "did": "test",
        "why": answer["why"],
        "ran": _settings_of(copy_at) if copy_at.is_dir() else None,
        "seconds": TEST_SECONDS,
        "commission": [{"child": name, "request": {}, "seconds": TEST_SECONDS}],
    }


async def go(summary, tools, children):
    try:
        answer = await tools["ask_model"]("refine_child", INSTRUCTIONS, view(summary), admit, FORM)
    except Rejection as rejection:
        return {"did": "nothing", "nothing_done": True, "rejected": {"gave": rejection.rejected, "why": str(rejection)}}
    if answer["choice"] == "test":
        return _test(summary, answer, children)
    return await _try(summary, answer, tools)
