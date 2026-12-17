"""How long an Episode's own stop rule waits when nothing is gained, and whether it lets a run that is still gaining go on.

The stop rule an Episode's designer writes is set before the Episode has made
a go, and records of built Episodes show rules that end a run within 3 to 8
goes with credit still at 0: one expected 0.019 of its next go at go 1 and
stopped at go 3. Looking at what a task gives takes a few goes before anything
can be earned, so how long a rule waits at the start decides whether the
Episode can get anywhere at all. The checks of a folder answer pass or fail;
this gives the numbers, so the scoring can weigh them later. Each has two
sides and a middle: a rule that waits too little quits before it starts, one
that waits too long wastes the run, and one that stops a run still gaining
throws away what was coming. Nothing here says which side a number is on.

``read_stop_rule`` replays made-up records through the folder's own ``fit``
and ``should_stop`` with ``settings_replay.replay``, the records ending in
goes that gain nothing as far as ``settings_replay.looked_ahead`` extends
them:

- a record in which no go gains: the go at which the rule stops;
- records of 1, 3 and 10 gains of ``step`` and then none: how many goes
  without a gain pass after the last gain before it stops;
- records that gain ``step``, and a tenth of it, on every go: the go at which
  it stops;
- what its fit at go 1 of the record with no gain expects of the next go,
  beside ``step``.

Every made-up go carries one outcome, given by the caller: an estimator may
leave out a go on which nothing could happen, so a made-up go must look like a
go that did something, and the result says which outcome stood in.

``read_stop_rule_robustly`` reads the same with several outcomes, keeping
only those whose made-up goes the estimator counts and saying that nothing
could be read when it counts none; it moves time from go to go for an outcome
that holds one, tries gains of every order of magnitude and the rises of a
real run, and adds a record with a fall.

A rule written for a job with a finite target ends a gaining run when its
credit reaches the target, and that is the right stop; a made-up run that
gains on every go passes any target sooner or later. So where the rule ends
the run gaining the gain a reading is made at, ``read_stop_rule_robustly``
tells a stop at what the credit can reach from a stop of a run still gaining
(``_level``): it makes the same credit be reached in one gain fewer and in
one gain more. A stop at a target comes with the credit crossing one level
whatever the size of the gains; a count of goes, an expectation that falls by
the go or a stop one gain short of the target does not. A rule that goes
wrong on a made-up record is read the same way, since an estimator for a
finite target refuses a credit above its target, which no run gives it.

What the rule does is taken as a run takes it: a fit that is not the dict a
run takes, or a should_stop that answers other than True or False, is a
finding for the measure on whose record it happened, as is anything either
raises. Code only, no model.
"""

from __future__ import annotations

import copy
import json
import statistics
from typing import Any, Callable, Mapping, Sequence

from gpal.episodic_workflow.episode_support.settings_replay import looked_ahead, replay
from episode_runtime.episode_folder import EpisodeFolderError
from episode_runtime.episode_folder_run import check_fit

# How many gains of ``step`` come before the goes that gain nothing, one record each.
GAINS = (1, 3, 10)
# The smaller gain a run that is still gaining is also made of, as a share of ``step``.
A_TENTH = 0.1


class _AsARunTakesIt:
    """The estimator's ``fit`` and ``should_stop``, raising when either returns what a run would refuse, so that the
    replay reports it as it reports anything raised."""

    def __init__(self, estimator: Any) -> None:
        self._estimator = estimator

    def fit(self, record: list[dict[str, Any]], settings: dict[str, Any]) -> Any:
        returned = self._estimator.fit(record, settings)
        try:
            fitted = json.loads(json.dumps(returned, allow_nan=False))
        except (TypeError, ValueError) as wrong:
            raise EpisodeFolderError([f"fit returned what is not JSON: {wrong}."]) from wrong
        check_fit(fitted, "yield_estimator.py")
        return fitted

    def should_stop(self, fit_result: dict[str, Any], settings: dict[str, Any]) -> bool:
        stop = self._estimator.should_stop(fit_result, settings)
        if not isinstance(stop, bool):
            raise EpisodeFolderError([f"yield_estimator.py: should_stop returned {stop!r}; it must return True or False."])
        return stop


def _record(gains: list[float], start: float, outcome_at: Callable[[int], Any], ahead: bool = False) -> list[dict[str, Any]]:
    """A record from credit ``start`` whose go n gains ``gains[n - 1]`` and carries ``outcome_at(n)``; with ``ahead``,
    followed by the goes that gain nothing that ``settings_replay.looked_ahead`` adds."""

    record, credit = [], start
    for go, gain in enumerate(gains, start=1):
        record.append({"go": go, "credit_before": credit, "credit_after": credit + gain, "outcome": None})
        credit += gain
    if ahead:
        record = looked_ahead(record)
    for go in record:
        go["outcome"] = copy.deepcopy(outcome_at(go["go"]))
    return record


def _same(outcome: Any) -> Callable[[int], Any]:
    return lambda go: outcome


def _walker(
    estimator: Any, settings: Mapping[str, Any], findings: dict[str, str], credit_then: dict[str, float] | None = None
) -> Callable[[str, list[dict[str, Any]]], dict[str, Any]]:
    """``replay`` of a record under ``settings``, as a run takes the estimator, keeping what went wrong under the
    name of the measure whose record it was, and in ``credit_then`` the made-up credit after the go it went wrong on."""

    checked = _AsARunTakesIt(estimator)

    def walk(name: str, record: list[dict[str, Any]]) -> dict[str, Any]:
        walked = replay(checked, record, settings)
        if walked["raised"] is not None:
            findings[name] = walked["raised"]
            if credit_then is not None:
                credit_then[name] = record[len(walked["fits"])]["credit_after"]
        return walked

    return walk


def _number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def read_stop_rule(estimator: Any, settings: Mapping[str, Any], outcome: Any, step: float, start: float = 0.0) -> dict[str, Any]:
    """What the stop rule of ``estimator`` (anything with ``fit`` and ``should_stop``) does under ``settings`` on
    made-up records from credit ``start`` whose every go carries ``outcome`` and whose gains are ``step``.

    Returns::

        {"outcome": the outcome every made-up go carried, "start", "step",
         "waits_at_start": the go at which it stops when no go gains, None when it does not within the look,
         "waits_after_gains": {g: goes without a gain after the last of g gains before it stops, or None},
         "after_gains_stopped_at": {g: the go at which it stops on that record, or None},
         "stops_while_gaining": the go at which it stops a run that gains step on every go, or None,
         "stops_while_gaining_a_tenth": the same for a run that gains a tenth of step on every go,
         "expected_at_start": what the fit at go 1 of the record with no gain expects of the next go, or None,
         "looked": {"at_start", "after_gains": {g: goes without a gain looked at}, "while_gaining"}: goes walked,
         "findings": {measure: "at go n: Type: message"} for each measure whose record the rule went wrong on,
         "words": the numbers in one plain sentence}

    For g in ``GAINS``, ``waits_after_gains[g]`` is None also when the rule stops before the g gains are over
    (``after_gains_stopped_at`` then names a go at or before g); ``words`` says which.
    """

    findings: dict[str, str] = {}
    walk = _walker(estimator, settings, findings)
    nothing = _record([0.0], start, _same(outcome), ahead=True)
    at_start = walk("waits_at_start", nothing)
    first = at_start["fits"][0]["expected_next_gain"] if at_start["fits"] else None

    waits: dict[int, int | None] = {}
    stopped: dict[int, int | None] = {}
    looked_after: dict[int, int] = {}
    for gains in GAINS:
        line = _record([step] * gains, start, _same(outcome), ahead=True)
        stop = walk(f"waits_after_gains[{gains}]", line)["stopped_at"]
        stopped[gains] = stop
        waits[gains] = stop - gains if stop is not None and stop >= gains else None
        looked_after[gains] = len(line) - gains

    span = len(nothing)
    gaining = walk("stops_while_gaining", _record([step] * span, start, _same(outcome)))["stopped_at"]
    tenth = walk("stops_while_gaining_a_tenth", _record([step * A_TENTH] * span, start, _same(outcome)))["stopped_at"]

    read = {
        "outcome": copy.deepcopy(outcome),
        "start": start,
        "step": step,
        "waits_at_start": at_start["stopped_at"],
        "waits_after_gains": waits,
        "after_gains_stopped_at": stopped,
        "stops_while_gaining": gaining,
        "stops_while_gaining_a_tenth": tenth,
        "expected_at_start": first if _number(first) else None,
        "looked": {"at_start": span, "after_gains": looked_after, "while_gaining": span},
        "findings": findings,
    }
    read["words"] = _words(read)
    return read


def _plural(count: int, one: str, many: str) -> str:
    return f"{count} {one if count == 1 else many}"


def _words(read: Mapping[str, Any]) -> str:
    """The numbers of a reading in one plain sentence, worked out by code."""

    step, findings, looked = read["step"], read["findings"], read["looked"]
    told = json.dumps(read["outcome"], sort_keys=True, default=repr)
    parts = []
    if "waits_at_start" in findings:
        parts.append(f"with no gain from the start it went wrong {findings['waits_at_start']}")
    elif read["waits_at_start"] is None:
        parts.append(f"this stop rule does not end a run in {looked['at_start']} goes without a gain from the start")
    else:
        parts.append(f"this stop rule ends a run after {_plural(read['waits_at_start'], 'go', 'goes')} without a gain at the start")
    for gains in GAINS:
        after = _plural(gains, "gain", "gains")
        name = f"waits_after_gains[{gains}]"
        stop, wait = read["after_gains_stopped_at"][gains], read["waits_after_gains"][gains]
        if name in findings:
            parts.append(f"after {after} it went wrong {findings[name]}")
        elif stop is None:
            parts.append(f"after {after} it does not stop in the {looked['after_gains'][gains]} goes without a gain that follow")
        elif wait is None:
            parts.append(f"after {after} it stops at go {stop}, before the gains are over")
        else:
            parts.append(f"after {after} it waits {_plural(wait, 'more go', 'more goes')}")
    for name, gain in (("stops_while_gaining", step), ("stops_while_gaining_a_tenth", step * A_TENTH)):
        if name in findings:
            parts.append(f"on a run that gains {gain:g} on every go it went wrong {findings[name]}")
        elif read[name] is None:
            parts.append(f"it does not stop a run that gains {gain:g} on every go, in {looked['while_gaining']} goes")
        else:
            parts.append(f"it stops a run that gains {gain:g} on every go at go {read[name]}")
    expected = read["expected_at_start"]
    parts.append(
        f"at go 1 with nothing gained it expects {expected:g} of the next go, against a gain of {step:g}"
        if expected is not None
        else f"at go 1 with nothing gained its fit gives no number for the next go, against a gain of {step:g}"
    )
    return "; ".join(parts) + f" (every made-up go carried the outcome {told}, from credit {read['start']:g})."


# -- read_stop_rule_robustly ------------------------------------------------------------------------------------------

# Gains of each order of magnitude a credit may be counted in, each tried as the gain of every go of a run.
SIZES = (0.001, 0.01, 0.1, 1.0)
# How many gains come before the one fall of the same size.
GAINS_BEFORE_FALL = 3
# The length of one go, in seconds, for made-up goes whose outcome holds a time but shows no length.
GO_SECONDS = 60.0
# How many times the gain is halved to find one the rule lets a run past, where it ended a run at its first gain: down
# to about a thousandth of the gain, the span of SIZES.
HALVINGS = 10


def _moving(outcome: Any) -> Callable[[int], Any] | None:
    """``outcome`` at each go with its own "started" and "ended", one go's length after the go before; None when the
    outcome holds no numbers under both. The length is the one the outcome shows, or ``GO_SECONDS``."""

    if not isinstance(outcome, Mapping) or not all(_number(outcome.get(name)) for name in ("started", "ended")):
        return None
    first = outcome["started"]
    length = outcome["ended"] - first if outcome["ended"] > first else GO_SECONDS

    def at(go: int) -> Any:
        began = first + (go - 1) * length
        return {**outcome, "started": began, "ended": began + length}

    return at


def _counted(walked: Mapping[str, Any]) -> bool:
    """Whether the fit took the made-up goes as observations: what it gives changed from one go to the next, or the
    rule stopped, or the estimator went wrong on them (then it read them, and that is a finding)."""

    if walked["stopped_at"] is not None or walked["raised"] is not None:
        return True
    return len({(fit["fitted"], fit["expected_next_gain"]) for fit in walked["fits"]}) > 1


def _try(estimator: Any, settings: Mapping[str, Any], outcome_at: Callable[[int], Any], start: float, sizes: list[float]) -> dict[str, Any]:
    """The record with no gain and a record gaining each size on every go, carrying ``outcome_at``."""

    findings: dict[str, str] = {}
    credit_then: dict[str, float] = {}
    walk = _walker(estimator, settings, findings, credit_then)
    line = _record([0.0], start, outcome_at, ahead=True)
    nothing, span = walk("waits_at_start", line), len(line)
    gaining = [walk(_gaining(size), _record([size] * span, start, outcome_at)) for size in sizes]
    return {
        "counted": any(_counted(walked) for walked in (nothing, *gaining)),
        "nothing": nothing,
        "gaining": gaining,
        "findings": findings,
        "credit_then": credit_then,
        "span": span,
    }


def _gaining(size: float) -> str:
    """The name of the measure whose record gains ``size`` on every go."""

    return f"gaining {size:g} on every go"


def _ended_at(walked: Mapping[str, Any]) -> int | None:
    """The go at which the rule ended the walked record: it stopped there, or went wrong there; None when neither."""

    if walked["stopped_at"] is not None:
        return walked["stopped_at"]
    return len(walked["fits"]) + 1 if walked["raised"] is not None else None


def _reaching(reach: float, gains: int, start: float, outcome_at: Callable[[int], Any]) -> list[dict[str, Any]]:
    """A record that goes from credit ``start`` to ``reach`` itself in ``gains`` equal gains."""

    credits = [start + (reach - start) * number / gains for number in range(1, gains)] + [reach]
    return [
        {"go": go, "credit_before": before, "credit_after": after, "outcome": copy.deepcopy(outcome_at(go))}
        for go, (before, after) in enumerate(zip([start, *credits], credits), start=1)
    ]


def _level(
    estimator: Any, settings: Mapping[str, Any], size: float, ended: int, start: float, outcome_at: Callable[[int], Any]
) -> dict[str, Any]:
    """Whether the rule's end of the run gaining ``size`` on every go, at go ``ended``, comes with the credit crossing
    one level whatever the size of the gains: a stop at what the credit can reach, not of a run still gaining.

    The credit the run had when it was ended is reached again in one gain fewer and in one gain more. A rule that
    ends a run at a level of its credit ends the first at its last go, not before and not later, and does not let
    the second past that credit; when it ends the second before the credit the run was let reach, the smaller gains
    were not worth a go to it, which says nothing of the level. A run ended at its first gain was let reach nothing,
    so the same credit is reached in two gains, halving it up to HALVINGS times, until the rule lets one past its
    first gain. An end is a stop or the rule going wrong: on a made-up credit above its target an estimator for a
    finite target raises.

    Returns ``{"at_a_level", "above", "at_most", "shown", "why_not"}``: the level is above ``above`` and at most
    ``at_most`` (both None when there is none), ``shown`` says in words what showed it and ``why_not`` what did not.
    """

    checked = _AsARunTakesIt(estimator)

    def ends(record: list[dict[str, Any]]) -> int | None:
        return _ended_at(replay(checked, record, settings))

    def found(above: float, at_most: float, shown: str) -> dict[str, Any]:
        return {"at_a_level": True, "above": above, "at_most": at_most, "shown": shown, "why_not": None}

    def none(why_not: str) -> dict[str, Any]:
        return {"at_a_level": False, "above": None, "at_most": None, "shown": None, "why_not": why_not}

    last = _record([size] * ended, start, outcome_at)[-1]
    let_reach, reach = last["credit_before"], last["credit_after"]
    for _ in range(HALVINGS if ended == 1 else 0):
        two = _reaching(reach, 2, start, outcome_at)
        second = ends(two)
        if second is None:
            return none(f"reached in 2 gains of {two[0]['credit_after'] - start:g}, the credit {reach:g} it ended that run at does not end a run")
        if second == 2:
            return found(two[0]["credit_after"], reach, f"a run of 2 gains of {two[0]['credit_after'] - start:g} is let past its first gain and ended at its second")
        reach = two[0]["credit_after"]
    if ended == 1:
        return none(f"it ends a run at its first gain whatever the size of the gain, down to {reach - start:g}")
    in_fewer = f"reached in {_plural(ended - 1, 'gain', 'gains')} in place of {ended}"
    fewer = ends(_reaching(reach, ended - 1, start, outcome_at))
    if fewer != ended - 1:
        came = "does not end the run" if fewer is None else f"is not reached: the run is ended at go {fewer}"
        return none(f"{in_fewer}, the credit {reach:g} it ended that run at {came}")
    more = _reaching(reach, ended + 1, start, outcome_at)
    later = ends(more)
    if later is None:
        return none(f"reached in {ended + 1} gains in place of {ended}, the credit {reach:g} it ended that run at does not end the run")
    shown = f"{in_fewer} the same credit ends the run too, and reached in {ended + 1} it is not passed"
    if later < ended:
        return found(let_reach, reach, f"{shown}: with those smaller gains the run is ended at go {later}, under it")
    return found(max(let_reach, more[later - 1]["credit_before"]), min(reach, more[later - 1]["credit_after"]), shown)


def _after(walk: Callable[..., dict[str, Any]], name: str, gains: list[float], start: float, outcome_at: Callable[[int], Any]) -> tuple[int | None, int | None, int]:
    """The go at which the rule stops on ``gains`` followed by goes that gain nothing, the goes without a gain it
    waited after the last of ``gains`` (None when it did not stop after them), and how many such goes were looked at."""

    line = _record(gains, start, outcome_at, ahead=True)
    stop = walk(name, line)["stopped_at"]
    return stop, (stop - len(gains) if stop is not None and stop >= len(gains) else None), len(line) - len(gains)


def _spread(values: Sequence[Any]) -> dict[str, Any]:
    """The least and the most of the numbers among ``values``, one for each outcome that counted, and each of them."""

    numbers = [value for value in values if value is not None]
    return {"least": min(numbers) if numbers else None, "most": max(numbers) if numbers else None, "each": list(values)}


def read_stop_rule_robustly(
    estimator: Any, settings: Mapping[str, Any], outcomes: Sequence[Any], start: float = 0.0, rises: Sequence[float] = ()
) -> dict[str, Any]:
    """What the stop rule of ``estimator`` does under ``settings``, read only with outcomes whose made-up goes it
    counts, at gains of several sizes, and after a fall.

    ``outcomes`` are outcomes of goes that took a step, real or scripted, at least one; ``rises`` the single rises of
    credit a run made, maybe none. ``read_stop_rule`` rests on one outcome and one size of gain and says "no end" when
    the estimator never counted a go; this says that it could not tell. An outcome counts when, on the record with no
    gain or a record gaining one of the sizes on every go, what the fit gives changes from go to go or the rule
    stops. An outcome that holds numbers under "started" and "ended" is read first with time moving from go to go,
    since no run has every go start and end at the same instant: an estimator that reads time from outcomes fits a
    record of frozen time, and what it then does is nothing a run can show (the designing Episode's rule waited 47
    goes without a gain at the start on frozen time and 16 with time moving). Only when that does not count is the
    outcome tried as it stands.

    Returns::

        {"readable": whether any outcome counted, "why_not": None, or why nothing could be read,
         "outcomes": [{"outcome", "counted", "time_tried": whether it held a time to move, "time_moved": whether
                       it counted with time moving, and, when it counted: "waits_at_start",
                       "waits_after_gains": {g}, "after_gains_stopped_at": {g}, "waits_after_fall", "fall_stopped_at",
                       "gaining_stopped_at": [the go, or None, for each size in sizes["tried"]],
                       "gaining_ended_at": [the same, with the go the rule went wrong on where it did],
                       "level": what ``_level`` found where the run gaining the gain was ended, else None,
                       "expected_at_start", "findings"}] in the order given,
         "time_moved": whether any outcome counted with time moving, "start",
         "gain": {"size", "from"}: the gain the records after gains and the fall are made of, and where it came from,
         "at_the_gain": {"ended_at": {"least", "most", "each"}: the go at which the run gaining the gain on every
                             go was stopped or the rule went wrong on it, None where it went on,
                         "level": {"above", "at_most"} when, with every outcome that ended it, the end came with
                             the credit crossing one level whatever the size of the gains, else None,
                         "shown": what showed the level, in words, or None,
                         "why_no_level": why an end was at no level, in words, or None,
                         "ends_a_gaining_run": whether, with some outcome, the rule ended that run at no level,
                         "stopped_by": {"outcome": its number from 1, "go", "credit", "expected_next_gain"}: the
                             first outcome with which should_stop ended that run at no level, the go it stopped at,
                             the made-up credit then and what the fit there expected of the next go; else None},
         "waits_at_start", "waits_after_fall": {"least", "most", "each"} over the outcomes that counted (after
             GAINS_BEFORE_FALL gains and a fall of the same size, the goes without a gain after the go that fell),
         "waits_after_gains": {g: {"least", "most", "each"}},
         "expected_at_start": {"least", "most", "each"},
         "sizes": {"tried", "rises": {"median", "largest"} or None,
                   "stopped_at": [{"size", "stopped_at": {"least", "most", "each"}, "ended_at": the same with
                                   the go the rule went wrong on where it did}],
                   "smallest_let_go_on": the smallest size at which no outcome's rule stopped a gaining run, or None,
                   "largest_stopped": {"size", "at_go": {"least", "most", "each"}} or None},
         "depends_on_what_a_go_did": whether outcomes that counted gave different waits,
         "looked": {"at_start", "after_gains": {g}, "after_fall", "while_gaining"}: goes walked without a gain,
         "findings": {"outcome i, measure": "at go n: Type: message"},
         "past_the_level": the findings, by name, on made-up records whose credit had passed the level found: no
             run's credit does, so ``words`` say them once and not as faults,
         "words": the numbers in one plain sentence}

    Every measure is None when no outcome counted; ``why_not`` and ``words`` then say so. Nothing the estimator does
    makes this raise; ValueError only when no outcome is given.
    """

    given = list(outcomes)
    if not given:
        raise ValueError("give at least one outcome of a go that took a step")
    positive = sorted(rise for rise in rises if _number(rise) and rise > 0)
    from_rises = {"median": statistics.median(positive), "largest": positive[-1]} if positive else None
    sizes = sorted({*SIZES, *(from_rises.values() if from_rises else ())})

    tried = []
    for outcome in given:
        moving = _moving(outcome)
        ways = [(moving, True), (_same(outcome), False)] if moving is not None else [(_same(outcome), False)]
        for at, moved in ways:
            one = {"outcome": outcome, "at": at, "time_tried": moving is not None, "time_moved": moved,
                   **_try(estimator, settings, at, start, sizes)}
            if one["counted"]:
                break
        tried.append(one)
    counted = [one for one in tried if one["counted"]]
    readings = [{"outcome": copy.deepcopy(one["outcome"]), "counted": one["counted"], "time_tried": one["time_tried"],
                 "time_moved": one["time_moved"] and one["counted"]} for one in tried]
    if not counted:
        return _not_readable(readings, start, sizes, from_rises)

    let_go = [size for index, size in enumerate(sizes) if all(one["gaining"][index]["stopped_at"] is None and one["gaining"][index]["raised"] is None for one in counted)]
    if from_rises:
        gain = {"size": from_rises["median"], "from": "the median rise given"}
    elif let_go:
        gain = {"size": let_go[0], "from": "the smallest size at which the rule let a gaining run go on"}
    else:
        gain = {"size": sizes[-1], "from": "the largest size tried, since the rule stopped a gaining run at every size"}

    span = counted[0]["span"]
    at_gain = sizes.index(gain["size"])
    looked: dict[str, Any] = {"at_start": span, "after_gains": {}, "while_gaining": span}
    findings: dict[str, str] = {}
    past_the_level: list[str] = []
    for number, (one, reading) in enumerate(zip(tried, readings), start=1):
        if not one["counted"]:
            continue
        walk = _walker(estimator, settings, one["findings"], one["credit_then"])
        ended = [_ended_at(walked) for walked in one["gaining"]]
        reading.update(
            waits_at_start=one["nothing"]["stopped_at"],
            waits_after_gains={},
            after_gains_stopped_at={},
            gaining_stopped_at=[walked["stopped_at"] for walked in one["gaining"]],
            gaining_ended_at=ended,
            level=None if ended[at_gain] is None else _level(estimator, settings, gain["size"], ended[at_gain], start, one["at"]),
        )
        for gains in GAINS:
            stop, wait, ahead = _after(walk, f"waits_after_gains[{gains}]", [gain["size"]] * gains, start, one["at"])
            reading["after_gains_stopped_at"][gains], reading["waits_after_gains"][gains] = stop, wait
            looked["after_gains"][gains] = ahead
        falling = [gain["size"]] * GAINS_BEFORE_FALL + [-gain["size"]]
        stop, wait, looked["after_fall"] = _after(walk, "waits_after_fall", falling, start, one["at"])
        first = one["nothing"]["fits"][0]["expected_next_gain"] if one["nothing"]["fits"] else None
        reading.update(fall_stopped_at=stop, waits_after_fall=wait, expected_at_start=first if _number(first) else None,
                       findings=dict(one["findings"]))
        findings.update({f"outcome {number}, {name}": said for name, said in one["findings"].items()})
        if reading["level"] is not None and reading["level"]["at_a_level"]:
            past_the_level += [f"outcome {number}, {name}" for name, credit in one["credit_then"].items() if credit > reading["level"]["above"]]

    done = [reading for reading in readings if reading["counted"]]
    by_size = [
        {"size": size, "stopped_at": _spread([reading["gaining_stopped_at"][index] for reading in done]),
         "ended_at": _spread([reading["gaining_ended_at"][index] for reading in done])}
        for index, size in enumerate(sizes)
    ]
    stopped = [entry for entry in by_size if entry["stopped_at"]["least"] is not None]
    levels = [reading["level"] for reading in done if reading["level"] is not None]
    no_level = next((level for level in levels if not level["at_a_level"]), None)
    at_a_level = bool(levels) and no_level is None
    stopped_by = None
    for number, (one, reading) in enumerate(zip(tried, readings), start=1):
        walked = one["gaining"][at_gain] if one["counted"] else None
        if stopped_by is None and walked is not None and walked["stopped_at"] is not None and reading["level"] is not None and not reading["level"]["at_a_level"]:
            fit = walked["fits"][-1]
            stopped_by = {"outcome": number, "go": walked["stopped_at"], "credit": start + gain["size"] * walked["stopped_at"],
                          "expected_next_gain": fit["expected_next_gain"] if _number(fit["expected_next_gain"]) else None}
    waits = {"waits_at_start": [reading["waits_at_start"] for reading in done],
             "waits_after_fall": [reading["waits_after_fall"] for reading in done],
             **{f"after {gains}": [reading["waits_after_gains"][gains] for reading in done] for gains in GAINS}}
    read = {
        "readable": True,
        "why_not": None,
        "outcomes": readings,
        "time_moved": any(reading["time_moved"] for reading in readings),
        "start": start,
        "gain": gain,
        "at_the_gain": {
            "ended_at": by_size[at_gain]["ended_at"],
            "level": {"above": min(level["above"] for level in levels), "at_most": max(level["at_most"] for level in levels)} if at_a_level else None,
            "shown": levels[0]["shown"] if at_a_level else None,
            "why_no_level": None if no_level is None else no_level["why_not"],
            "ends_a_gaining_run": no_level is not None,
            "stopped_by": stopped_by,
        },
        "waits_at_start": _spread(waits["waits_at_start"]),
        "waits_after_gains": {gains: _spread(waits[f"after {gains}"]) for gains in GAINS},
        "waits_after_fall": _spread(waits["waits_after_fall"]),
        "expected_at_start": _spread([reading["expected_at_start"] for reading in done]),
        "sizes": {
            "tried": sizes,
            "rises": from_rises,
            "stopped_at": by_size,
            "smallest_let_go_on": let_go[0] if let_go else None,
            "largest_stopped": {"size": stopped[-1]["size"], "at_go": stopped[-1]["stopped_at"]} if stopped else None,
        },
        "depends_on_what_a_go_did": any(len(set(values)) > 1 for values in waits.values()),
        "looked": looked,
        "findings": findings,
        "past_the_level": past_the_level if at_a_level else [],
    }
    read["words"] = _robust_words(read)
    return read


def _not_readable(readings: list[dict[str, Any]], start: float, sizes: list[float], from_rises: Any) -> dict[str, Any]:
    timed = sum(reading["time_tried"] for reading in readings)
    why = (
        f"with none of the {len(readings)} outcomes tried did this estimator count a made-up go, so how long it waits "
        "could not be read"
        + (f" ({timed} of them held a time and were tried both with time moving from go to go and as they stand)" if timed else "")
    )
    return {
        "readable": False, "why_not": why, "outcomes": readings, "time_moved": False, "start": start, "gain": None,
        "at_the_gain": None, "past_the_level": [], "waits_at_start": None, "waits_after_gains": None, "waits_after_fall": None, "expected_at_start": None,
        "sizes": {"tried": sizes, "rises": from_rises, "stopped_at": None, "smallest_let_go_on": None, "largest_stopped": None},
        "depends_on_what_a_go_did": None, "looked": None, "findings": {}, "words": why + ".",
    }


def _between(spread: Mapping[str, Any]) -> str:
    least, most = spread["least"], spread["most"]
    return f"{least:g}" if least == most else f"{least:g} to {most:g}"


def _wait_words(done: list[dict[str, Any]], spread: Mapping[str, Any], stopped: list[Any], name: str, look: int, where: str, waited: str, early: str) -> str:
    """How long the rule waited, over the outcomes that counted: the range of the waits, and with how many outcomes it
    did not stop within the ``look`` or stopped ``early``. An outcome with which it went wrong on this record (its
    finding is ``name``) is left to the findings."""

    each = spread["each"]
    wrong = [name in reading["findings"] for reading in done]

    def among(count: int) -> str:
        return "" if count == len(done) else f" with {_plural(count, 'outcome', 'outcomes')}"

    waits = sum(wait is not None for wait in each)
    never = sum(stop is None and not bad for stop, bad in zip(stopped, wrong))
    before = sum(stop is not None and wait is None and not bad for stop, wait, bad in zip(stopped, each, wrong))
    parts = [f"{where} {waited.format(_between(spread))}{among(waits)}"] if waits else []
    if never:
        parts.append(f"{where} it does not stop within {look} goes without a gain{among(never)}")
    if before:
        parts.append(f"{where} it stops {early}{among(before)}")
    return ", and ".join(parts)


def _robust_words(read: Mapping[str, Any]) -> str:
    """The numbers of a robust reading in one plain sentence, worked out by code."""

    done = [reading for reading in read["outcomes"] if reading["counted"]]
    moved = sum(reading["time_moved"] for reading in done)
    looked, size = read["looked"], read["gain"]["size"]
    sizes, at_the_gain = read["sizes"], read["at_the_gain"]
    level = at_the_gain["level"]
    parts = [
        f"{len(done)} of the {_plural(len(read['outcomes']), 'outcome', 'outcomes')} tried counted as goes"
        + (f", {moved} of them only once time moved from go to go" if moved else "")
    ]
    # Where the rule ends the run gaining the gain, what that end is comes first: it is what the reading is for.
    if level is not None:
        parts.append(
            f"a run gaining {size:g} on every go is ended at go {_between(at_the_gain['ended_at'])}, where its credit "
            f"passes a level above {level['above']:g} and at most {level['at_most']:g} ({at_the_gain['shown']}): a "
            "stop at what the credit can reach, whatever the size of the gains, and not of a run still gaining"
        )
        # A smaller gain ended with the credit still under the level was not worth a go to the rule.
        under = [entry for entry in sizes["stopped_at"]
                 if entry["ended_at"]["most"] is not None and read["start"] + entry["ended_at"]["most"] * entry["size"] <= level["above"]]
        if under:
            parts.append(f"one gaining {under[-1]['size']:g} on every go is ended under that level, at go {_between(under[-1]['ended_at'])}")
    elif at_the_gain["ends_a_gaining_run"]:
        parts.append(
            f"it ends at go {_between(at_the_gain['ended_at'])} a run gaining {size:g} on every go, and at no level of "
            f"its credit: {at_the_gain['why_no_level']}, so it ends a run that is still gaining"
        )
    parts.append(
        _wait_words(done, read["waits_at_start"], [reading["waits_at_start"] for reading in done], "waits_at_start",
                    looked["at_start"], "at the start", "this stop rule ends a run after {} goes without a gain", "")
    )
    for gains in GAINS:
        parts.append(_wait_words(done, read["waits_after_gains"][gains], [reading["after_gains_stopped_at"][gains] for reading in done],
                                 f"waits_after_gains[{gains}]", looked["after_gains"][gains],
                                 f"after {_plural(gains, 'gain', 'gains')} of {size:g}", "it waits {} more goes", "before the gains are over"))
    parts.append(_wait_words(done, read["waits_after_fall"], [reading["fall_stopped_at"] for reading in done], "waits_after_fall",
                             looked["after_fall"], f"after {GAINS_BEFORE_FALL} gains and a fall of {size:g}", "it waits {} more goes",
                             "before the fall"))
    if sizes["smallest_let_go_on"] is not None:
        parts.append(f"a run gaining {sizes['smallest_let_go_on']:g} on every go goes on through all {looked['while_gaining']} goes")
    elif level is None:
        parts.append(f"it stops within {looked['while_gaining']} goes a run gaining any of {', '.join(f'{size:g}' for size in sizes['tried'])} on every go")
    if sizes["largest_stopped"] is not None and level is None:
        parts.append(f"one gaining {sizes['largest_stopped']['size']:g} on every go is stopped at go {_between(sizes['largest_stopped']['at_go'])}")
    if sizes["rises"]:
        parts.append(f"the median rise given is {sizes['rises']['median']:g} and the largest {sizes['rises']['largest']:g}")
    expected = read["expected_at_start"]
    if expected["least"] is not None:
        parts.append(f"at go 1 with nothing gained it expects {_between(expected)} of the next go")
    if read["depends_on_what_a_go_did"]:
        parts.append("how long it waits depends on what a go did")
    past = read["past_the_level"]
    if past:
        parts.append(
            f"on {_plural(len(past), 'made-up record', 'made-up records')} whose credit went past that level, which no "
            f"run's credit does, it went wrong there ({read['findings'][past[0]].partition(': ')[2]})"
        )
    parts.extend(f"with {name} it went wrong {said}" for name, said in read["findings"].items() if name not in past)
    return "; ".join(part for part in parts if part) + f" (from credit {read['start']:g}; the gains after which it waits are {size:g}, {read['gain']['from']})."
