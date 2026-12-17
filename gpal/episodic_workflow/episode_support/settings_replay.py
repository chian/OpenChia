"""Replaying an Episode's recorded run under other settings of its own stop rule, and measuring what that would have done.

An Episode's stop rule is its own: ``fit(record, settings)`` and
``should_stop(fit_result, settings)`` in its ``yield_estimator.py``, with its
numbers in ``SETTINGS``. Those numbers are set before the Episode has made a
go, so they can be far off: a rule that expects a third of a point from the
next go and stops below 0.35 runs twenty goes past its last gain when its
first go earned six and a half. What its settings should have been is in its
own record, and this reads it there.

``replay`` walks a recorded run go by go exactly as the runner does (fit on
the record so far, then should_stop when the fit is fitted) under the settings
it is given, and says at which go the Episode's own rule would have ended the
run. Nothing is run again: the record already holds what every go earned, and
a rule that stops sooner changes nothing about the goes before its stop. That
is also its limit. A replay can only shorten a run: what a go never made would
have earned is not in the record.

``measure`` says what a stop at a go would have kept and saved, as two shares
that pull against each other:

- ``kept``: the most credit held up to that go, out of the most the run ever
  held. Held credit is the running most of the credit, so a credit that
  wobbles from go to go does not pay for stopping on a high point.
- ``time_saved``: the share of the run's time that came after that go. A
  record that holds no time for its goes counts every go as taking the same.

A record can end before the rule it ran under would have ended it: a run cut
off part-way, say, or one an old record holds that was given a time and cut. Then the time a sooner stop saves is not in
the record, since the goes it saves were never made. So when the settings the
run ran under are given, the record is looked ahead over goes that gain
nothing and take the run's mean time, as far as ``LOOK_AHEAD`` says, both rules
are walked over that, and the time saved is counted up to where the run's own
settings would have ended it had nothing more come. That is a statement about
the stop rule and not a forecast of the work: it asks only how long each rule
would have gone on with nothing coming.

``score`` combines them by the offset product the scoring sheets use, with a
weight for each that the caller gives: what the tuning is for. The weights
are a balance: only how they stand to each other counts. With equal
weights, stopping at once (all the time saved, nothing kept) and never
stopping (all kept, nothing saved) both score a third; keeping everything in
a quarter of the time scores 0.83.

``replay_settings`` is the whole of it as one step: a folder, a record,
settings to try and what to weigh, in; the replay, its measures and its score,
out. Code only, no model.
"""

from __future__ import annotations

import copy
from pathlib import Path
from typing import Any, Mapping, Sequence

from episode_runtime.folder_runner import recorded_runs
from gpal.episodic_workflow.episode_support import episode_graders
from episode_runtime.episode_folder import loaded

# A rise in held credit counts as a gain still coming when it is at least this share of the most the run held. A
# credit that graders fill wobbles, and without a floor one small wobble late in a run would count as its last gain.
STILL_GAINING = 0.05
# How far past its end a record is looked ahead, in goes that gain nothing: this many times its length, and never
# fewer than this many goes. It bounds what is measured, never an Episode.
LOOK_AHEAD = {"times_the_record": 10, "goes_at_least": 50}
# What each measure weighs when the caller names no weight for it.
EVEN = {"kept": 1.0, "time_saved": 1.0}


def _entry(go: Mapping[str, Any]) -> dict[str, Any]:
    """One go as the runner hands it to ``fit``: with the seconds it took (None when the record holds none), since a
    rule may count a go by its real time."""

    return {name: copy.deepcopy(go[name]) for name in ("go", "credit_before", "credit_after", "outcome")} | {"seconds": go.get("seconds")}


def replay(estimator: Any, goes: Sequence[Mapping[str, Any]], settings: Mapping[str, Any]) -> dict[str, Any]:
    """Where the Episode's own rule ends the recorded run under ``settings``.

    ``estimator`` holds ``fit`` and ``should_stop`` (a folder's ``yield_estimator`` part). Returns ``{"stopped_at":
    the go after which the rule stops, or None when it does not within the record, "fits": one {"go", "fitted",
    "expected_next_gain", "stop"} for each go walked, "raised": None, or what the rule raised and at which go}``.
    """

    record: list[dict[str, Any]] = []
    fits: list[dict[str, Any]] = []
    for go in goes:
        record.append(_entry(go))
        try:
            fitted = estimator.fit(copy.deepcopy(record), copy.deepcopy(dict(settings)))
            stop = bool(fitted["fitted"]) and estimator.should_stop(fitted, copy.deepcopy(dict(settings)))
        except Exception as raised:  # the Episode's own code under settings it was not written for: said, not hidden
            return {"stopped_at": None, "fits": fits, "raised": f"at go {go['go']}: {type(raised).__name__}: {raised}"}
        fits.append({"go": go["go"], "fitted": bool(fitted["fitted"]), "expected_next_gain": fitted.get("expected_next_gain"), "stop": stop})
        if stop:
            return {"stopped_at": go["go"], "fits": fits, "raised": None}
    return {"stopped_at": None, "fits": fits, "raised": None}


def held_credit(goes: Sequence[Mapping[str, Any]]) -> list[float]:
    """The most credit held up to each go."""

    held: list[float] = []
    for go in goes:
        after = float(go["credit_after"])
        held.append(max(after, held[-1]) if held else after)
    return held


def last_gain(goes: Sequence[Mapping[str, Any]], still_gaining: float = STILL_GAINING) -> int | None:
    """The last go whose rise in held credit was at least ``still_gaining`` of the most the run held; None when no
    go rose that much. A stop before it would have ended the run while its credit was still coming."""

    held = held_credit(goes)
    if not held or held[-1] <= 0.0:
        return None
    floor = still_gaining * held[-1]
    found = None
    before = float(goes[0]["credit_before"])
    for go, now in zip(goes, held):
        if now - before >= floor:
            found = go["go"]
        before = max(before, now)
    return found


def _timed(goes: Sequence[Mapping[str, Any]]) -> bool:
    return all(_number(go.get("seconds")) for go in goes)


def looked_ahead(goes: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """``goes`` followed by goes that gain nothing, as far as ``LOOK_AHEAD`` says: each holds the last credit, the
    last go's outcome and the run's mean time, and is marked "ahead"."""

    line = [dict(go) for go in goes]
    if not line:
        return line
    last = line[-1]
    timed = _timed(line)
    mean = sum(float(go["seconds"]) for go in line) / len(line) if timed else None
    further = max(LOOK_AHEAD["times_the_record"] * len(line), LOOK_AHEAD["goes_at_least"])
    for number in range(last["go"] + 1, last["go"] + 1 + further):
        ahead = {"go": number, "credit_before": last["credit_after"], "credit_after": last["credit_after"],
                 "outcome": copy.deepcopy(last["outcome"]), "ahead": True}
        if timed:
            ahead["seconds"] = mean
        line.append(ahead)
    return line


def measure(goes: Sequence[Mapping[str, Any]], stopped_at: int | None, ends_at: int | None = None) -> dict[str, Any]:
    """What a stop after go ``stopped_at`` keeps and saves of a run that ends after go ``ends_at``; None for either
    means the last go there is.

    Returns ``{"kept", "time_saved", "timed"}``. ``kept`` is None when the run never held any credit: there was
    nothing to keep, and a share of nothing is left out, not counted as 0. ``time_saved`` is the share of the time
    up to ``ends_at`` that comes after ``stopped_at``, 0 for a stop at or after it. ``timed`` says whether every go
    held its own seconds; when not, every go counts the same.
    """

    if not goes:
        return {"kept": None, "time_saved": 0.0, "timed": False}
    numbers = [go["go"] for go in goes]

    def at(go: int | None) -> int:
        return len(goes) - 1 if go is None or go not in numbers else numbers.index(go)

    stop, end = at(stopped_at), at(ends_at)
    held = held_credit(goes)
    timed = _timed(goes)
    took = [float(go["seconds"]) if timed else 1.0 for go in goes]
    whole = sum(took[: end + 1])
    return {
        "kept": held[stop] / held[-1] if held[-1] > 0.0 else None,
        "time_saved": sum(took[stop + 1 : end + 1]) / whole if whole > 0.0 else 0.0,
        "timed": timed,
    }


def balance(weigh: Mapping[str, Any] | None = None) -> dict[str, float]:
    """What each measure weighs, as the caller's balance between them: the weights given, scaled so that they add up
    to the number of measures. Only the balance counts: 0.5 and 0.5 is the same as 1 and 1, and 0.4 and 0.6 leans to
    the second by the same amount whatever the size of the numbers. A measure the caller does not name weighs what an
    even one does. Raises ValueError, in words, for a name that is no measure, a weight that is not a number of 0 or
    more, and weights that are all 0.
    """

    given = dict(weigh or {})
    unknown = sorted(name for name in given if name not in EVEN)
    if unknown:
        raise ValueError(f"there is no measure named {', '.join(unknown)} to weigh; the measures are: {', '.join(EVEN)}")
    for name, weight in given.items():
        if not _number(weight) or weight < 0:
            raise ValueError(f"the weight of '{name}' is a number of 0 or more, got {weight!r}")
    weights = {**EVEN, **{name: float(weight) for name, weight in given.items()}}
    whole = sum(weights.values())
    if whole <= 0.0:
        raise ValueError("the weights are all 0, so there is nothing to tune for")
    return {name: weight * len(EVEN) / whole for name, weight in weights.items()}


def score(measured: Mapping[str, Any], weigh: Mapping[str, float] | None = None) -> float | None:
    """The measures as one share from 0 to 1, each weighing what the caller's ``balance`` gives it.

    It is the offset product of the scoring sheets: ``prod((1 + K * share) ** weight) - 1`` out of the most that can
    be, with the sheets' own K. A measure that is None is left out; None when none is left.
    """

    weights = balance(weigh)
    epsilon = episode_graders.SETTINGS["epsilon"]
    k = (1.0 - epsilon) / epsilon
    earned = most = 1.0
    counted = False
    for name in EVEN:
        share = measured.get(name)
        if share is None:
            continue
        counted = True
        earned *= (1.0 + k * float(share)) ** weights[name]
        most *= (1.0 + k) ** weights[name]
    return (earned - 1.0) / (most - 1.0) if counted and most > 1.0 else None


def overlaid(settings: Mapping[str, Any], changes: Mapping[str, Any]) -> dict[str, Any]:
    """``settings`` with ``changes`` put over them, key by key, a nested object the same way. Raises ValueError,
    naming the key, for a key the settings do not hold or a value of another kind than the one it replaces."""

    out = copy.deepcopy(dict(settings))
    for key, value in changes.items():
        if key not in out:
            raise ValueError(f"the settings hold no '{key}'; they hold: {', '.join(sorted(out))}")
        was = out[key]
        if isinstance(was, Mapping):
            if not isinstance(value, Mapping):
                raise ValueError(f"'{key}' is an object of settings, so its change is one too")
            out[key] = overlaid(was, value)
        elif _number(was):
            if not _number(value):
                raise ValueError(f"'{key}' is a number, so its change is one too, got {value!r}")
            out[key] = value
        elif type(value) is not type(was):
            raise ValueError(f"'{key}' is {type(was).__name__}, so its change is too, got {value!r}")
        else:
            out[key] = value
    return out


def _number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def replayed(
    estimator: Any,
    goes: Sequence[Mapping[str, Any]],
    settings: Mapping[str, Any],
    weigh: Mapping[str, float] | None = None,
    ran: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """The replay of ``goes`` under ``settings`` with what it keeps and saves and its score.

    With ``ran``, the settings the run ran under, the record is looked ahead and the time saved is counted up to
    where those settings would have ended the run had nothing more come; without, up to the record's last go.
    Returns ``{"settings", "stopped_at", "within_the_record", "ran_would_stop_at", "last_gain",
    "stops_while_gaining", "kept", "time_saved", "timed", "score", "fits", "raised"}``. ``stopped_at`` can be a go
    past the record's end when the record was looked ahead (``within_the_record`` says which), and is None when the
    rule does not stop as far as was looked. ``ran_would_stop_at`` is None without ``ran`` and when those settings
    do not stop as far as was looked. ``stops_while_gaining`` is whether the stop comes before the run's last gain.
    """

    line = looked_ahead(goes) if ran is not None else list(goes)
    walked = replay(estimator, line, settings)
    ends = replay(estimator, line, ran)["stopped_at"] if ran is not None else None
    measured = measure(line, walked["stopped_at"], ends)
    gained = last_gain(goes)
    stop = walked["stopped_at"]
    return {
        "settings": copy.deepcopy(dict(settings)),
        "stopped_at": stop,
        "within_the_record": stop is not None and bool(goes) and stop <= goes[-1]["go"],
        "ran_would_stop_at": ends,
        "last_gain": gained,
        "stops_while_gaining": stop is not None and gained is not None and stop < gained,
        **measured,
        "score": None if walked["raised"] else score(measured, weigh),
        "fits": [fit for fit in walked["fits"] if not goes or fit["go"] <= goes[-1]["go"]],
        "raised": walked["raised"],
    }


def recorded_run(record: str, run: str) -> dict[str, Any]:
    """One ended run as the record file at ``record`` holds it: ``{"settings", "goes"}``, the settings its stop rule
    was given and its goes as a parent is handed them. An Episode that tunes another's stop rule is told where that
    run is kept, never handed the run, and reads it here. Raises OSError when the file cannot be read and LookupError
    when it holds no such run."""

    for each in recorded_runs(record):
        if each.run == run:
            return {"settings": copy.deepcopy(each.settings), "goes": [copy.deepcopy(dict(go)) for go in each.goes]}
    raise LookupError(f"the record {record} holds no run {run}")


async def replay_settings(folder: str, goes: list, changes: dict, weigh: dict | None = None, ran: dict | None = None) -> dict:
    """One replay of an Episode's recorded run under changed settings of its own stop rule, with no model.

    ``folder`` is the Episode's folder, ``goes`` the goes of one run of it as its parent is handed them (each with
    "go", "credit_before", "credit_after", "outcome" and, when the run recorded it, "seconds"), ``changes`` the
    settings to try, put over the settings the run ran under, ``weigh`` what the tuning is for (a weight for "kept"
    and for "time_saved"), and ``ran`` the settings that run ran under, the folder's own (its tuned settings file included) when left out. Returns what
    ``replayed`` returns, with ``"refused"``: None, or why the changes could not be tried (a key the settings do not
    hold, a value of another kind, or a weight for something that is no measure), in which case nothing was replayed.
    """

    with loaded(Path(folder)) as episode:
        estimator = episode.parts["yield_estimator"]
        own = episode.settings if ran is None else ran  # the folder's SETTINGS with its tuned settings file over them
        try:
            balance(weigh)
            settings = overlaid(own, changes)
        except ValueError as refused:
            return {"refused": str(refused), "settings": copy.deepcopy(dict(own))}
        return {**replayed(estimator, goes, settings, weigh, own), "refused": None}
