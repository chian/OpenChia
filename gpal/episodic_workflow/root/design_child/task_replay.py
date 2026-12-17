"""Replaying the recorded real runs of the folder being designed under other settings of its stop rule.

The designing Episode gives settings for the built Episode's stop rule (values
for keys of its ``SETTINGS``). Every recorded real run of the folder is walked
again under them, through the folder's own ``fit`` and ``should_stop``, with
the library's ``settings_replay``, and each is said in one line: how it really
ended, where its last gain was, and where these settings would have ended it,
with the share of what it earned that this keeps and the share of its time it
saves. One line then sums the runs up.

What a replay can and cannot show decides every sentence. It can show that an
earlier stop would have lost nothing: the goes after it are in the record. It
cannot show what goes that were never made would have earned. So:

- A run that earned nothing shows nothing. Its line says so, and where these
  settings would have ended it is said only as how many goes it would have had
  to earn anything; nothing is counted as kept or saved on it. Ending such a
  run sooner is never an improvement.
- A run its own rule did not end (a try ended at the bound in seconds or in
  goes it was given, or a run cut off) did not stop there: the cut is never
  taken for a stop of the rule. When these settings do not stop it within its
  goes, nothing is known of where they would have.
- Settings that stop a run later than its own rule did are not stopping it at
  all within the record, and the line says what goes past it would have earned
  is not known.
- One run is one run: a setting fitted to one fits that one. Every run is
  replayed, each in its line, and when the same settings keep all of what one
  run earned and end another while its credit was still coming, the summing up
  says so.

Every number is worked out here. The result is also a plain value of evidence
for the settings it was made with, with a label for the version that would hold
them (the hash of the folder's files other than its settings file, and the
settings). Nothing is written, no model is asked and nothing is run but the
folder's own ``fit`` and ``should_stop``.

**As a step of the designing Episode** (``replay_step``). The runs are found in
the run's own record, which the step reads itself through the run's supply as
the root's own code does (``version_tree.record_of_the_run``), and
``version_tree.runs_of`` ties each run to the versions it ran. The runs replayed
are those of the versions that share the code of the version the step works on
(``same_code``): its tries, its real goes, and the root's runs of the folder.
The step is one of the Episode's actions, like a read: it changes nothing, adds
no credit and has no column of its own. Its text is what the step returned;
its evidence goes onto the version it worked on (``versions.evidence_of``), so
a revision finds it, and no score reads it. Settings worth keeping are written
to the folder's settings file with a write, which is saved as a version like
any change. Nothing is bound in TOOLS: the step is plain code over the record
and the folder, and what it attaches goes through the bound ``attach_evidence``.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

from episode_runtime.folder_runner import recorded_runs
from gpal.episodic_workflow.episode_support.model_asking import Rejection
from gpal.episodic_workflow.episode_support.settings_replay import held_credit, last_gain, measure, overlaid, replay
from gpal.episodic_workflow.episode_support.version_tree import files_of, identity, read_tree, record_of_the_run, runs_of
from episode_runtime.episode_folder import SETTINGS_FILE, EpisodeFolderError, loaded

from .versions import REPLAYED as VERSIONS_REPLAYED

__all__ = [
    "LOSES",
    "KEEPS",
    "GOES_ON",
    "SHOWED_NOTHING",
    "COULD_NOT",
    "REPLAYED",
    "admit_replay",
    "replay_runs",
    "replay_step",
    "replayed_run",
    "run_line",
    "runs_in_record",
    "same_code",
    "summed_up",
]

# How the runner says a run ended: its own stop rule, the bound its commission gave it (a try's, in seconds or in
# goes), a failure; a run with none of these was still going when the record ends.
OWN_STOP, TIME_GIVEN, GOES_GIVEN, FAILED = "yield_stop", "time_given", "goes_given", "failed"
# What these settings did to one run: ended it while its credit was still coming; ended it at or after its last gain;
# did not end it within its goes; nothing could be shown on it (it earned nothing, or failed, or made no go); the
# rule raised under them.
LOSES, KEEPS, GOES_ON, SHOWED_NOTHING, COULD_NOT = "loses", "keeps", "goes_on", "showed_nothing", "could_not"
# What a run's line says of how it really ended, by the runner's words.
ENDED_WORDS = {
    OWN_STOP: "ended by its own rule after go {last}",
    TIME_GIVEN: "cut off by the time it was given after go {last}",
    GOES_GIVEN: "cut off by the goes it was given after go {last}",
    None: "still going when it was cut off after go {last}",
}
HEADING = "REPLAY OF THE STOP RULE UNDER OTHER SETTINGS"
# Where a replay's outcome keeps the evidence it gives the version it worked on (None when nothing was replayed).
REPLAYED = VERSIONS_REPLAYED


def _settings(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def _share(value: float) -> str:
    return f"{value:.2f}"


def _goes(count: int) -> str:
    return f"{count} go{'es' * (count != 1)}"


# -- the runs -------------------------------------------------------------------------------------------------------


def same_code(nodes: Sequence[Mapping[str, Any]], working: int) -> set[int]:
    """The versions of the tree ``nodes`` whose files other than the settings file are those of version ``working``:
    those whose runs a replay of that version's rule can be made on, since their credit was earned and their record
    written by the same code. Empty when there is no such version."""

    def code(node: Mapping[str, Any]) -> dict[str, Any]:
        return {path: blob for path, blob in node["files"].items() if path != SETTINGS_FILE}

    found = next((node for node in nodes if node["number"] == working), None)
    if found is None:
        return set()
    return {node["number"] for node in nodes if code(node) == code(found)}


def runs_in_record(record: str | Path, nodes: Sequence[Mapping[str, Any]], versions: Iterable[int]) -> list[dict[str, Any]]:
    """Every run in the record file at ``record`` that ran one of ``versions`` of the tree ``nodes``, as
    ``version_tree.runs_of`` ties a run to the versions it ran, in the order the record holds them, each ``{"label",
    "goes", "settings", "ended_by"}``: who made it and at which of its goes ("run from root go 8"), its goes as a
    parent is handed them, the settings its stop rule ran under, and how it ended (``"yield_stop"``,
    ``"time_given"``, ``"goes_given"``, ``"failed"``, or None when it was still going where the record ends). Raises OSError when the
    record cannot be read."""

    wanted = set(versions)
    tied = {each["run"] for each in runs_of(record, list(nodes)) if wanted.intersection(each["versions"])}
    found = []
    for run in recorded_runs(record):
        if run.run not in tied:
            continue
        parent = run.path.rsplit("/", 2)[-2] if run.path.count("/") else "nothing"
        label = f"run from {parent} go {run.parent_go}" if run.parent_go is not None else f"run {run.run[:8]}"
        if run.failed is not None:
            ended = FAILED
        else:
            ended = (run.reported or {}).get("ended_by") if run.reported is not None else None
        found.append({"label": label, "goes": [copy.deepcopy(dict(go)) for go in run.goes], "settings": copy.deepcopy(run.settings), "ended_by": ended})
    labels = [run["label"] for run in found]
    for run in found:
        if labels.count(run["label"]) > 1:
            run["label"] = f"{run['label']} ({labels[: found.index(run) + 1].count(run['label'])})"
    return found


# -- one run --------------------------------------------------------------------------------------------------------


def _counted(goes: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """The goes whose credit was read, as the replay walks them."""

    return [dict(go) for go in goes if isinstance(go.get("credit_before"), (int, float)) and isinstance(go.get("credit_after"), (int, float))]


def _last_rise(goes: Sequence[Mapping[str, Any]]) -> int | None:
    """The last go on which the most credit held rose at all."""

    found, before = None, float(goes[0]["credit_before"])
    for go, now in zip(goes, held_credit(goes)):
        if now > before:
            found = go["go"]
        before = max(before, now)
    return found


def replayed_run(estimator: Any, run: Mapping[str, Any], settings: Mapping[str, Any]) -> dict[str, Any]:
    """One recorded run walked again under ``settings`` with the folder's rule ``estimator`` (its ``fit`` and
    ``should_stop``).

    Returns ``{"label", "goes", "ended_by", "last", "earned", "last_gain", "stopped_at", "kept", "time_saved",
    "timed", "said", "rule_changed", "ran_stops_at", "raised"}``: how many goes it made and how it ended; whether it earned anything
    and its last gain (the last go that raised the most it held by the library's floor, or, when no single go did,
    the last that raised it at all); where these settings end it within its goes (None when they do not); the share
    of what it earned that a stop there keeps and the share of its time after it, both None on a run that showed
    nothing; ``said``, one of LOSES, KEEPS, GOES_ON, SHOWED_NOTHING, COULD_NOT; and, for a run its own rule ended,
    whether the rule as it stands ends it elsewhere under the settings it ran under, and where (None: not within its
    goes)."""

    goes = _counted(run.get("goes") or [])
    ended = run.get("ended_by")
    out: dict[str, Any] = {
        "label": run["label"],
        "goes": len(goes),
        "ended_by": ended,
        "last": goes[-1]["go"] if goes else None,
        "earned": False,
        "last_gain": None,
        "stopped_at": None,
        "kept": None,
        "time_saved": None,
        "timed": False,
        "said": SHOWED_NOTHING,
        "rule_changed": False,
        "ran_stops_at": None,
        "raised": None,
    }
    if ended == FAILED or not goes:
        return out
    start = float(goes[0]["credit_before"])
    held = held_credit(goes)
    walked = replay(estimator, goes, settings)
    out["stopped_at"] = walked["stopped_at"]
    if walked["raised"]:
        return out | {"said": COULD_NOT, "raised": walked["raised"]}
    if ended == OWN_STOP and run.get("settings") is not None:
        own = replay(estimator, goes, run["settings"])
        out |= {"rule_changed": own["stopped_at"] != out["last"], "ran_stops_at": own["stopped_at"]}
    if held[-1] <= start:
        return out
    gained = last_gain(goes)
    out |= {"earned": True, "last_gain": gained if gained is not None else _last_rise(goes)}
    stop = walked["stopped_at"]
    if stop is None:
        return out | {"said": GOES_ON}
    measured = measure(goes, stop)
    at = [go["go"] for go in goes].index(stop)
    out |= {"kept": (held[at] - start) / (held[-1] - start), "time_saved": measured["time_saved"], "timed": measured["timed"]}
    return out | {"said": LOSES if stop < out["last_gain"] else KEEPS}


def run_line(result: Mapping[str, Any]) -> str:
    """One run in one line: how it really ended and where its last gain was, then what these settings do to it, or
    why it shows nothing."""

    head = f"- {result['label']}: "
    if result["ended_by"] == FAILED:
        return head + "it failed, so there is nothing of it to replay."
    if not result["goes"]:
        return head + "it made no go whose credit was read, so there is nothing of it to replay."
    ended = ENDED_WORDS.get(result["ended_by"], ENDED_WORDS[None]).format(last=result["last"])
    line = head + f"{_goes(result['goes'])}, {ended}"
    if result["rule_changed"]:
        now = "does not end it" if result["ran_stops_at"] is None else f"ends it after go {result['ran_stops_at']}"
        line += f" (the rule as it stands now {now} under the settings it ran under, so its code or credit has changed since)"
    if result["said"] == COULD_NOT:
        return line + f". Under these settings the rule raised {result['raised']}."
    if not result["earned"]:
        line += ". It earned nothing: a replay cannot show what more goes would have earned, so nothing is counted on it"
        stop = result["stopped_at"]
        given = f"these settings would have given it {_goes(stop)} to earn anything" if stop is not None else f"these settings would not have ended it within its {_goes(result['goes'])}"
        return f"{line}; {given}."
    line += f"; its last gain was at go {result['last_gain']}. "
    if result["said"] == GOES_ON:
        if result["ended_by"] == OWN_STOP:
            return line + (
                f"These settings do not end it within its {_goes(result['goes'])}: they would have run it past where its own "
                "rule ended it, and a replay cannot show what those goes would have earned."
            )
        return line + (
            f"These settings do not end it within the {_goes(result['goes'])} it made before it was cut off, and a replay "
            "cannot show where they would have."
        )
    saved = f"saves {_share(result['time_saved'])} of its {'time' if result['timed'] else 'goes (no times were recorded)'}"
    if result["said"] == LOSES:
        return line + (
            f"These settings end it after go {result['stopped_at']}, before its last gain, while its credit was still coming: "
            f"it keeps {_share(result['kept'])} of what it earned and {saved}."
        )
    return line + f"These settings end it after go {result['stopped_at']}, at or after its last gain: it keeps all it earned and {saved}."


def summed_up(results: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """The runs together: the labels of the runs each kind of result holds, whether the same settings keep all of
    one run and end another while its credit was still coming (``"mixed"``), and the line that says so."""

    by = {said: [result["label"] for result in results if result["said"] == said] for said in (LOSES, KEEPS, GOES_ON, SHOWED_NOTHING, COULD_NOT)}
    earned = [result for result in results if result["earned"]]
    mixed = bool(by[LOSES]) and bool(by[KEEPS] or by[GOES_ON])
    if not results:
        line = "Summed up: there is no recorded real run of this code to replay; a real run or a try makes one."
        return {**by, "runs": 0, "earned": 0, "mixed": False, "line": line}
    def runs(count: int) -> str:
        return f"{count} run{'s' * (count != 1)}"

    did = []
    if by[KEEPS]:
        did.append(f"keep all that {runs(len(by[KEEPS]))} earned")
    if by[LOSES]:
        did.append(f"end {runs(len(by[LOSES]))} while credit was still coming")
    if by[GOES_ON]:
        did.append(f"do not end {runs(len(by[GOES_ON]))} within its goes")
    parts = [f"of {runs(len(results))}, {len(earned)} earned something"]
    if did:
        parts.append("these settings " + ", ".join(did))
    nothing = len(by[SHOWED_NOTHING]) + len(by[COULD_NOT])
    if nothing:
        parts.append(f"{runs(nothing)} show{'s' * (nothing == 1)} nothing")
    line = "Summed up: " + "; ".join(parts) + "."
    if mixed:
        line += (
            f" These settings suit some runs and not others: they end {', '.join(by[LOSES])} while its credit was still "
            f"coming, and do not on {', '.join([*by[KEEPS], *by[GOES_ON]])}."
        )
    if not earned:
        line += " No run earned anything, so no setting can be told apart from another on these runs."
    return {**by, "runs": len(results), "earned": len(earned), "mixed": mixed, "line": line}


# -- the step --------------------------------------------------------------------------------------------------------


def _code_label(folder: Path) -> str:
    """The hash of the folder's files other than its settings file, as a version is identified."""

    return identity({path: data for path, data in files_of(folder).items() if path != SETTINGS_FILE})


def replay_runs(folder: str | Path, runs: Sequence[Mapping[str, Any]], changes: Mapping[str, Any]) -> dict[str, Any]:
    """Every run of ``runs`` walked again under ``changes`` put over the folder's settings as a run is given them
    (its ``SETTINGS`` with its settings file over them), through the folder's own ``fit`` and ``should_stop``.

    ``runs`` are ``{"label", "goes", "settings", "ended_by"}`` as ``runs_in_record`` gives them. Returns
    ``{"refused", "settings", "runs", "summary", "text", "evidence", "label"}``: why the changes could not be tried
    (a key the settings do not hold, a value of another kind, a folder that does not load), with nothing else then
    but the text saying so; or None, the settings replayed, each run as ``replayed_run`` gives it, the runs summed up,
    the text its model is shown (a heading, the settings tried, one line a run and one summing up), and the evidence
    for the version that holds these settings with its label: ``{"code", "settings"}``."""

    folder = Path(folder)
    asked = copy.deepcopy(dict(changes))
    try:
        with loaded(folder) as episode:
            own = episode.settings
            estimator = episode.parts["yield_estimator"]
            settings = overlaid(own, asked)
            results = [replayed_run(estimator, run, settings) for run in runs]
    except (EpisodeFolderError, ValueError) as refused:
        said = " ".join(refused.problems) if isinstance(refused, EpisodeFolderError) else str(refused)
        return {"refused": said, "text": f"{HEADING}\nsettings asked: {_settings(asked)}; not tried: {said}"}
    summary = summed_up(results)
    text = "\n".join([HEADING, f"settings tried: {_settings(asked)}, over {_settings(own)}", *map(run_line, results), summary["line"]])
    label = {"code": _code_label(folder), "settings": settings}
    evidence = {
        "kind": "replay",
        "key": f"replay:{_settings(settings)}:{_settings(sorted(run['label'] for run in results))}",
        "settings": settings,
        "changes": asked,
        "runs": [dict(result) for result in results],
    }
    return {"refused": None, "settings": settings, "runs": results, "summary": summary, "text": text, "evidence": evidence, "label": label}


# -- the step of the designing Episode -------------------------------------------------------------------------------


def admit_replay(value: dict[str, Any]) -> dict[str, Any]:
    """A replay answer: "settings", an object naming at least one setting with its value. Which keys the rule holds,
    and of what kind each value must be, are said when it is carried out, by the folder itself."""

    settings = value.get("settings")
    if not isinstance(settings, dict) or not settings:
        raise Rejection(
            "missing_part" if settings is None else "malformed_part",
            "settings",
            '"settings" names at least one setting of the stop rule with its value, {"name": value}',
        )
    return {"choice": "replay", "settings": settings}


def _not_replayed(changes: Mapping[str, Any], why: str) -> dict[str, Any]:
    text = f"{HEADING}\nsettings asked: {_settings(changes)}; nothing was replayed: {why}"
    return {"did": "replay", "settings": dict(changes), "text": text, "came": f"nothing replayed: {why}", REPLAYED: None, "nothing_done": False}


def replay_step(choice: Mapping[str, Any], base: int | None, folder: Path) -> dict[str, Any]:
    """A replay go's outcome: the folder (checked out at version ``base``, the version the step works on) replayed
    under ``choice["settings"]`` over every recorded real run of the versions that share its code. Holds "did",
    "settings" (the changes asked), "text" (what the step returned), "came" (the summing up, or why nothing was
    replayed) and REPLAYED, the evidence for version ``base``, None when nothing was replayed."""

    changes = dict(choice["settings"])
    if base is None:
        return _not_replayed(changes, "the folder has no version yet, so no run of it is recorded")
    nodes = read_tree(folder)
    try:
        runs = runs_in_record(record_of_the_run(), nodes, same_code(nodes, base))
    except (OSError, LookupError, ValueError, EpisodeFolderError) as failure:
        return _not_replayed(changes, f"the run's record could not be read ({type(failure).__name__}: {failure})")
    result = replay_runs(folder, runs, changes)
    if result["refused"]:
        return _not_replayed(changes, result["refused"])
    came = result["summary"]["line"].removeprefix("Summed up: ")
    return {"did": "replay", "settings": changes, "text": result["text"], "came": came, REPLAYED: result["evidence"], "nothing_done": False}
