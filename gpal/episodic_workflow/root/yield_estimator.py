"""The root Episode's yield estimator and stop rule: how far each measure is established, and what each way adds.

The stop reads one number for each measure the root named: how far it is
established toward its target, from 0 to 1, as the measure's sheet says it
(``credit._established``): the best, over the task scores that move the
measure, of how far the score's value has moved from the value without work
toward the target, times the weight the sheet gives its row (its certainty as
its test stated it, times the share of the requirements named its entry shows
met). The record the root is shown holds it after each go under ESTABLISHED;
the record the stop rule reads holds whole outcomes, and it is worked out of
them through ``internal_summary.established_by_go``.

Each measure has its own estimator: the library's completion estimator
(``gpal.episodic_workflow.episode_support.completion``), bound as the designing Episode binds
it, on the measure's established, from 0, with target 1. Every registered go
is an observation of the signed change in established it made, a zero
included, at the real time it ended. That time is read from the seconds the
runner hands with each entry of the record: the run starts at 0, and each
registered go's receipt stands at the sum of the seconds of the registered goes
through it. So a pause of a run that was cut off and continued never counts, a
child's run counts as the time it took, and the latest go's end is known. A go
on which nothing could happen (its request refused before it reached the
model, a choice that could not be used, a view too long to send) names no
choice: it is a go that added nothing, counted as a zero with its seconds,
like every other go that added nothing. The estimator reads time in
the mean real time of one observation over the history, never in the length of
the first go. A forecast that is not known (a record whose goes hold no
seconds, a fit that cannot be made) is never a stop.

A measure says stop when the upper bound of what the next go is expected to
add to its established is at or below ``continuation_cost``: it is fulfilled,
either because it stands at its target (the forecast is then exactly 0) or
because it has stopped moving for long enough that more is unlikely. Otherwise
it is lacking. That a measure has stopped moving is read from the goes made,
and goes of one way of working say nothing of another: 36 searches by hand
that found nothing once stopped a root at nothing established, with no Episode
ever built. So short of its target a measure says stop only when no way of
working is left (``ways_left``): of work by hand, having an Episode built and
running one, each that is open and can be chosen is
expected to add, with one more go, no more than ``stopped_paying_share`` of
the starting value. A way never tried stands at the starting value, so a root
is never stopped short of its target with a way of working it can choose
untried. The root is stopped when every measure it named says stop, and
never before a measure is named. It is stopped once the time the task allows
is used up, when every way has closed.
No choice of the root's model stops it, and nothing counts goes.

Each way the root works by (observed, calculated, simulated, child, situation,
design, and its work by hand, the commands it carries out and the
entering of their task scores) has its own record, for steering only: its
goes, how many added credit, what they added to the credit (credit after less
before, a zero included), what they added to each measure's established, and
what one more is expected to add, by the accumulation formula of the library
(``gpal.episodic_workflow.episode_support.accumulation``) on that record with what was left
to earn before each of its goes. A way that keeps earning nothing loses what it
is expected to add. Every way starts from the same starting value, ``first_share``
of what is left to earn, which its own goes then move: a way never tried is
expected to add that starting value alone and is shown as not yet tried. The
starting value stands for ``first_share_goes`` goes, which sets how fast goes
that add nothing bring it down: after n of them a way stands at
first_share_goes / (first_share_goes + n) of where it started. Time is real
here as it is for the stop: each go counts for the time it took, in goes by
hand (its seconds over the mean seconds of a go by hand), so having an Episode
built for as long as thirty goes by hand take, with nothing added, counts as
thirty goes that added nothing. A way
that has closed (its scarce uses spent, or less time left than one use of it has
taken) has no expectation and is shown closed, with why. A way, and work by hand, has stopped paying when it is
open and can be chosen, has had a go, its last go added nothing, and what one more go of it is expected to add is
under ``stopped_paying_share`` of what one more go of the best other open way that can be chosen is expected to add:
a reading of the expectations alone, never a count of goes, and its record says how many of its goes in a row at its
end added nothing. Which way
a go went to, and how long an attempt of it took, are read by ``way_of`` and
``seconds_taken``, which the summary and the view read too: an enter is of the
way it names, a run "child", a design "design", and
sussing out an item or the first use of one "situation".

From the task statement the root named what is limited: uses of something
(submissions to a scorer, say) and the seconds the task allows. A way is
scarce when it uses up a limit of uses: "observed", when a truth it asks
spends one. Uses left are the limit less what the carried-out steps spent. A
free way is open unless the time left is known and less than one use of it
takes. The scarce way is open while it has uses left and any time is left,
however long a use has taken: a use left unused at the end is worth nothing.

The cost of a use is what waiting could still add, in credit. For the scarce
way, the time to spare is the time left less the time its remaining uses need
(never below 0). Each open free way with an expectation and a known time a use
takes is expected to earn, with each use, the same share of what is left to
earn, so the uses of it that fit in the time to spare could add what is left
times 1 - (1 - share) ** uses, never more than what is left. The best free way
is the one that could add the most, and one scarce use costs that divided by
the uses left. With no time limit named, the time to spare is one more use of
the best free way. Every free way has an expectation from the start, but no
seconds a use until a use of it has ended; while no open free way has both,
what waiting could add is taken at its most: what is left to earn, in the share of the time
allowed that is still to spare, and all of it when no time is named. A free
use costs nothing unless there is no time to spare, when it costs the share of
what one scarce use is expected to add that its time would have gone to. Where
nothing is scarce every cost is 0. Cost weighs the ways against each other and
never enters the stop.

A worked example of the cost, each number worked out by this code. A task
allows 10 hours and 3 submissions. The credit can hold 3 and holds 1, so 2 is
left to earn. The calculated way is expected to earn 0.06 a use, a share 0.03
of what is left, and takes 600 seconds a use. A submission takes 1800 seconds.
With 2 submissions left and 9000 seconds left, the time to spare is 5400, in
which 9 calculated uses fit; they could add 2 * (1 - 0.97 ** 9) = 0.48, so one
submission costs 0.24. With 3600 seconds left there is no time to spare, a
submission costs nothing, and a calculated use costs 600 / 1800 of what a
submission is expected to add. With no time limit named, one submission of the
2 costs 0.06 / 2 = 0.03.

``kept`` is the one reading of which parts of an outcome the estimator reads:
the summary keeps its record to them. ``since_credit_rose`` gives, from a
record, the registered goes and the seconds since the credit last rose.
"""

from __future__ import annotations

import math
from fractions import Fraction
from typing import Any, Collection, Mapping, Sequence

from gpal.episodic_workflow.episode_support.accumulation import accumulation_curve
from gpal.episodic_workflow.episode_support.completion import (
    MEAN_SPAN,
    PROGRESS_TIME_VERSION,
    STATUS_NORMAL,
    YieldParameters,
    estimate_bounded_credit_yield,
    predicted_gain_upper_bound,
)

from .credit import most

FORMULA = (
    "For each measure named, established e after each go is read from its sheet: the highest, over the task scores "
    "that move the measure (observed ones for a measure a truth names, otherwise calculated ones), of progress * "
    "weight, where progress = (value - without_work) / (target - without_work), held between 0 and 1, and weight is "
    "the row's certainty as its test stated it times the share of the requirements named its entry shows met. Every "
    "go is registered; one whose outcome names no choice (its request refused, its choice unusable, "
    "its view too long) is a go that added nothing, counted as a zero with its seconds. For each measure the fit is the library's "
    "completion estimate (gpal.episodic_workflow.episode_support.completion.estimate_bounded_credit_yield) with initial credit 0, "
    "target 1 and time_unit mean_receipt_span; each registered go is observed with its signed change in e, and with a "
    "receipt at the sum of the seconds the record's entries hold for the registered goes through it, the run starting "
    "at 0 (receipts not known when any registered go holds no seconds). The estimator forecasts the next go's change "
    "in e as a band (expected_next_gain, upper) at the certainty uncertainty_alpha sets, limited by 1 - e and exactly "
    "0 at e = 1. A measure says stop when its band is known and upper <= continuation_cost and either 1 - e is 0 "
    "(fulfilled at its target) or ways_left is empty (fulfilled because it stopped moving); otherwise it is lacking. "
    "ways_left holds each of by_hand, design and child that is open, can be chosen (child once a design that "
    "did not fail is registered, unless the caller names what cannot be chosen yet; a run that did not fail also "
    "shows a run can be chosen) and has expected_gain (below) > "
    "stopped_paying_share * first_share * L_now. Stop when every measure says "
    "stop; never before a measure is named, and never while a limit of uses with a known amount has uses left and "
    "time_left is unknown or above 0; stop once time_left is known and 0. fitted is whether a measure is named and a go "
    "is registered; expected_next_gain and upper are the largest over the measures whose band is known, 0 when none is. "
    "For steering only, each way (observed, calculated, simulated, child, situation, design, and by_hand, "
    "every carry_out and enter go) is read from its own registered goes: gains g_i = credit_after - credit_before, "
    "L_i what was left to earn before each (credit.most of the measures, 1 while none is named, less credit_before, "
    "never below 0) and L_now what is left now; expected_gain is the accumulation formula of the library "
    "(gpal.episodic_workflow.episode_support.accumulation, whose starting value stands for one go) over the curve of the most the "
    "running sum of the g_i has held, from 0, with the starting value first_share * L_1 standing for first_share_goes goes "
    "and each go counting as w_i goes by the real time it took (its seconds over the mean seconds of the registered "
    "by_hand goes that hold seconds; 1 where either is not known): "
    "(first_share_goes * first_share * L_1 + gained) / (first_share_goes * L_1 + w_1 * L_1 + ... + w_n * L_n) * L_now. A way "
    "with no goes has expected_gain first_share * L_now; a way that is not open has none. A free way, and work by hand, is open unless "
    "time_left is known and below its seconds_per_use (or 0); the scarce way (observed, when a truth it asks spends a "
    "limit of uses) is open unless uses_left is 0 or time_left is known and 0. The cost of a use is as before and "
    "never enters the stop. A way, or by_hand, has stopped_paying when it is open and can be chosen, has a go, its last "
    "go added nothing, and its expected_gain < stopped_paying_share * the largest expected_gain of the other open ways "
    "that can be chosen (child before an Episode is built cannot); it never enters the stop."
)

SETTINGS: dict[str, Any] = {
    # The least the next go must be expected to add at most to a measure's established, from 0 to 1, for the measure
    # to want another go: a measure whose upper bound is at or below it is fulfilled. It sets how long the root goes
    # on without gain: with goes of equal length, about 35 from nothing established and 25 from 0.8. The designing
    # Episode's 0.02 gives 13 and 19, which suits an Episode whose every go can add; most of the root's goes look,
    # and only an entry moves a measure (roots working by hand took 20 to 24 goes to their first entry). To be tuned.
    "continuation_cost": 0.005,
    # The certainty of each measure's band: its 1 - uncertainty_alpha band. As the designing Episode starts it; to be
    # tuned.
    "uncertainty_alpha": 0.05,
    # Steering only, never the stop: the share of what was left to earn the first go of a way is taken to earn before
    # any of its goes is seen; each go of the way then moves it. To be tuned.
    "first_share": 0.25,
    # Steering only, never the stop: how many goes that starting value stands for, which sets how fast goes that add
    # nothing bring a way down: after n of them it stands at first_share_goes / (first_share_goes + n) of where it
    # started. A search by hand adds nothing until it finds what it looks for. With 1, four roots answering a question
    # from the literature were each told after 20 goes by hand that hand work had stopped paying, and each left it
    # for a design within 9 goes, three of them with an answer found; of the 19 recorded stretches of goes by hand
    # that ended in a first gain, 6 were of 20 goes or more, 2 of more than 30 and the longest of 46. With 2.6 a way
    # that never gained was read as stopped paying after 50 goes, and roots writing a report from the literature made
    # 44 to 55 goes by hand that added nothing and then wrote it, so none ever had an Episode built. With 2.0 it is read
    # as stopped paying after 38 goes: 18 over the 20 that was too early, and under where those roots wrote. To be
    # tuned.
    "first_share_goes": 2.0,
    # Steering only, never the stop: a way that is open, has had a go and whose last go added nothing is read as having
    # stopped paying once what one more go of it is expected to add is under this share of what one more go of the
    # best other open way is expected to add. A root went on by hand for 41 goes that added nothing, shown all the
    # while that hand work was expected to add 0.02 and a design 0.73. With a twentieth, hand work that never gained
    # is read as stopped paying after more than 19 goes for each go ``first_share_goes`` stands for (20 with 1, 38
    # with 2.0) while a way never tried still stands at its starting value. To be tuned.
    "stopped_paying_share": 0.05,
}

# The ways of learning. OBSERVED is the task's own truth; CHILD is a run of built Episodes; SITUATION is sussing out
# what the task provides and the first use of an item; DESIGN is having an Episode built, and is also the choice that
# makes it.
OBSERVED, CALCULATED, SIMULATED, CHILD, SITUATION = "observed", "calculated", "simulated", "child", "situation"
DESIGN = "design"
WAYS = (OBSERVED, CALCULATED, SIMULATED, CHILD, SITUATION, DESIGN)
# Where what the root took from a run of a built Episode says where that run stopped: how many goes, the seconds, the
# last go that gained and the share of the run's time after it.
STOPPED = "where_it_stopped"
COMMISSIONED = "commissioned"
# Where a carried-out command's outcome names the items of the situation it was the first use of.
FIRST_USE_OF = "first_use_of"
# The root's work by its own hand: the commands it carries out and the entering of their task scores, read as a way
# is, over its own goes, beside the ways.
BY_HAND = "by_hand"
HAND_CHOICES = ("carry_out", "enter")
# The ways the root works by to get evidence, which the stop reads: a measure short of its target is not read as
# having stopped moving while one of them is still expected to add something. Entering a score and noting an item
# record what such work brought, and asking the task's truth is held open by its scarce uses.
WAYS_OF_WORKING = (BY_HAND, DESIGN, CHILD)
WAYS_LEFT = "ways_left"
USES, SECONDS = "uses", "seconds"
# Where an outcome of the record the root is shown holds how far each measure is established after that go.
ESTABLISHED = "established"
# The parts of a go's outcome this estimator reads; every other part of an outcome leaves the fit as it is.
READS = (
    "choice", "way", "at", "measures", "limits", "truths", "truth", "spends", "exit_code", FIRST_USE_OF, ESTABLISHED,
    "episode", COMMISSIONED,
)
# How a measure the estimator says stop is fulfilled: it stands at its target, or it has stopped moving.
AT_TARGET, STOPPED_MOVING = "at_target", "stopped_moving"


def kept(outcome: Mapping[str, Any]) -> dict[str, Any]:
    """The parts of a go's outcome this estimator reads, each commissioned child kept to its name, whether it failed,
    and what was taken of where its run stopped: the same reading as of the whole outcome, at a fraction of its size."""

    out = {part: outcome[part] for part in READS if part in outcome and part != COMMISSIONED}
    if COMMISSIONED in outcome:
        out[COMMISSIONED] = [
            {
                "child": entry["child"],
                **({"failed": True} if "failed" in entry else {}),
                **({"taken": {part: entry["taken"][part] for part in (STOPPED,) if part in entry["taken"]}} if "taken" in entry else {}),
            }
            for entry in outcome[COMMISSIONED]
        ]
    return out


def _named(record: Sequence[Mapping[str, Any]]) -> Mapping[str, Any]:
    """The outcome that first named the measures: the measures, limits and truths are fixed with it."""

    return next(
        (entry["outcome"] for entry in record if entry["outcome"].get("choice") == "name_measures" and entry["outcome"].get("measures")),
        {},
    )


def way_of(outcome: Mapping[str, Any]) -> str | None:
    """The way of learning of an attempt: an enter's own (calculated when it names none), "child" for a run,
    "situation" for sussing out an item and for a carried-out command that was the first use of one, and "design" for a
    design; None for a go that was no attempt."""

    choice = outcome.get("choice")
    if choice == "enter":
        return outcome.get("way") or CALCULATED
    if choice == "run":
        return CHILD
    if choice == DESIGN:
        return choice
    if choice == "note" or (choice == "carry_out" and outcome.get(FIRST_USE_OF)):
        return SITUATION
    return None


def registered(outcome: Mapping[str, Any]) -> bool:
    """Whether the go named a choice. A go that names none (its request refused before it reached the model, a choice
    that could not be used, a view too long to send) is still a go: it added nothing, and it is counted as a zero
    like every other go that added nothing, its time too. However a go comes to nothing, it is a zero."""

    return outcome.get("choice") is not None


def only_begun(outcome: Mapping[str, Any]) -> bool:
    """Whether the entry is the go now begun, which the root's view adds to the record so that the time is read as of
    now (``task_view.as_of_now``): its outcome holds nothing but when it began. It has not been made, so it is not
    yet a go that added nothing; every go that was made is an observation."""

    return set(outcome) <= {"at"}


def by_hand(outcome: Mapping[str, Any]) -> bool:
    """Whether the go was the root's work by its own hand: a command it carried out, or the entering of task scores."""

    return outcome.get("choice") in HAND_CHOICES


def _at(entry: Mapping[str, Any]) -> float | None:
    at = entry["outcome"].get("at")
    return None if at is None else float(at)


# -- how far each measure is established, go by go -------------------------------------------------------------------


def _established(record: Sequence[Mapping[str, Any]]) -> list[dict[str, float]]:
    """How far each measure is established after each go of the record: as the outcomes hold it under ESTABLISHED,
    where every registered go's does, else worked out of the whole outcomes."""

    if all(ESTABLISHED in entry["outcome"] for entry in record if registered(entry["outcome"])):
        values: list[dict[str, float]] = []
        for entry in record:
            values.append(dict(entry["outcome"].get(ESTABLISHED, values[-1] if values else {})))
        return values
    # Imported here: the summary reads this module's names when it is loaded.
    from .messages.internal_summary import established_by_go

    return established_by_go([entry["outcome"] for entry in record])


def _marks(values: Sequence[float]) -> list[float]:
    """Each go's signed change in a measure's established, from 0, kept so that the running sum stays where the
    estimator can take it: never below 0, never above 1, and exactly 1 where the value is 1. A go that left the
    measure where it stood changed it by exactly 0: what rounding left over from the change before it is carried to
    the next real change. Read as a change of that go, 3e-17 once made a command that changed nothing the latest go
    to have raised a measure."""

    marks: list[float] = []
    exact = Fraction(0)
    before: float | None = None
    for value in values:
        if value == before:
            marks.append(0.0)
            continue
        before = value
        mark = float(Fraction(value) - exact)
        total = math.fsum((*marks, mark))
        if total > 1.0 or (value == 1.0 and total != 1.0):
            mark = float(Fraction(1) - exact)
            if math.fsum((*marks, mark)) > 1.0:
                mark = math.nextafter(mark, -math.inf)
        elif total < 0.0:
            mark = float(-exact)
            if math.fsum((*marks, mark)) < 0.0:
                mark = math.nextafter(mark, math.inf)
        marks.append(mark)
        exact += Fraction(mark)
    return marks


def _seconds(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value) and value >= 0


def _receipts(entries: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]] | None:
    """The progress-time receipt of each registered go, as the estimator reads them, or None when any of their
    seconds is missing: the run starts at 0 and each receipt stands at the sum of the seconds through its go, in
    whole nanoseconds, at least 1 and never before the one before it."""

    seconds = [entry.get("seconds") for entry in entries]
    if not entries or not all(_seconds(value) for value in seconds):
        return None
    observed, previous, total = [], 1, 0.0
    for value in seconds:
        total += float(value)
        previous = max(previous, round(total * 1e9))
        observed.append(previous)
    reference = observed[0]
    return [
        {
            "version": PROGRESS_TIME_VERSION,
            "status": "available",
            "point_kind": "progress_receipt",
            "run_id": "root_record",
            "episode_id": "root_record",
            "boot_id": "root_record",
            "origin_monotonic_ns": 0,
            "observed_monotonic_ns": nanoseconds,
            "reference_observation_monotonic_ns": reference,
            "reference_elapsed_seconds": reference / 1e9,
            "elapsed_seconds": nanoseconds / 1e9,
        }
        for nanoseconds in observed
    ]


def _why_not_known(diagnostics: Mapping[str, Any]) -> str | None:
    """The estimator's reason for a forecast that is not known: its own, or that of its gain or loss part."""

    for part in (diagnostics, *(diagnostics.get(name, {}).get("diagnostics", {}) for name in ("gain_component", "loss_component"))):
        reason = part.get("unavailable_reason") or part.get("fit_status")
        if reason:
            return reason
    return None


def _measure_line(values: Sequence[float], receipts: list[dict[str, Any]] | None, ways: Sequence[str | None], settings: Mapping[str, Any]) -> dict[str, Any]:
    """What the stop reads for one measure: its established now, what the next go is expected to add to it and at
    most, whether that is known, what is left to its target, whether it says stop and, if so, how it is fulfilled;
    and the way of the latest go that raised it."""

    # One estimate over the whole history. The library's CompletionYieldEstimator makes one at every observation it is
    # handed, each over all before it, and gives this same estimate last: fed 150 goes one by one it took 13 seconds
    # for one measure, and this takes a fifth of a second.
    marks = _marks(values)
    state = estimate_bounded_credit_yield(
        marks,
        YieldParameters(settings["uncertainty_alpha"], MEAN_SPAN),
        contexts=[None if receipt is None else {"progress_time": receipt} for receipt in receipts or [None] * len(marks)],
        initial_credit=0.0,
        maximum_credit=1.0,
    )
    band = state.expected_next_gain
    known = band.status_code == STATUS_NORMAL
    remaining = 1.0 - math.fsum(marks)
    stop = known and predicted_gain_upper_bound(band, settings["continuation_cost"]).stop
    raised = [way for way, mark in zip(ways, marks) if mark > 0.0]
    return {
        "established": values[-1] if values else 0.0,
        "expected_next_gain": band.value if known else None,
        "upper": band.upper if known else None,
        "known": known,
        "why_not_known": None if known else _why_not_known(state.diagnostics),
        "left_to_target": remaining,
        "continuation_cost": settings["continuation_cost"],
        "stop": stop,
        "fulfilled": (AT_TARGET if remaining == 0.0 else STOPPED_MOVING) if stop else None,
        "moved_last_by": raised[-1] if raised else None,
    }


def _measures(record: Sequence[Mapping[str, Any]], observed: Sequence[int], settings: Mapping[str, Any]) -> tuple[dict[str, dict[str, Any]], list[dict[str, float]]]:
    """Each measure named, by name, with what the stop reads for it; and each registered go's signed change in each
    measure's established, in the order of the registered goes."""

    names = [measure["name"] for measure in _named(record).get("measures", [])]
    if not names:
        return {}, [{} for _ in observed]
    after = _established(record)
    receipts = _receipts([record[index] for index in observed])
    ways = [way_of(record[index]["outcome"]) or (BY_HAND if by_hand(record[index]["outcome"]) else None) for index in observed]
    lines, changes = {}, [dict() for _ in observed]
    for name in names:
        values = [float(after[index].get(name, 0.0)) for index in observed]
        lines[name] = _measure_line(values, receipts, ways, settings)
        for place, (value, before) in enumerate(zip(values, [0.0, *values[:-1]])):
            changes[place][name] = value - before
    return lines, changes


# -- the ways, for steering -----------------------------------------------------------------------------------------


def seconds_taken(outcomes: Sequence[Mapping[str, Any]]) -> dict[str, list[float]]:
    """For each way, the seconds each of its attempts took with the goes leading up to it, where both ends are known.

    A go ends when the next one starts, so an attempt's time runs from the start of the go after the attempt before
    it (the start of the run for the first) to the start of the go after it: a carried-out command is counted
    in the enter of its numbers, and a run's children in the run. The last go's end is known one go later.
    """

    def at(index: int) -> float | None:
        found = outcomes[index].get("at")
        return None if found is None else float(found)

    def end(index: int) -> float | None:
        if index < 0:
            return 0.0
        return at(index + 1) if index + 1 < len(outcomes) else None

    took: dict[str, list[float]] = {way: [] for way in WAYS}
    previous = -1
    for index, outcome in enumerate(outcomes):
        way = way_of(outcome)
        if way is None:
            continue
        start, finish = end(previous), end(index)
        if start is not None and finish is not None:
            took[way].append(finish - start)
        previous = index
    return took


def _hand_seconds(record: Sequence[Mapping[str, Any]]) -> list[float]:
    """The seconds each go by hand took, from its start to the start of the go after it, where both are known."""

    took = []
    for index, entry in enumerate(record[:-1]):
        start, end = _at(entry), _at(record[index + 1])
        if by_hand(entry["outcome"]) and start is not None and end is not None:
            took.append(end - start)
    return took


def since_credit_rose(record: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """How long the root's credit has not risen, as of the last entry of ``record`` (a go begun, as the view's record
    has it): the registered goes after the last go that raised it, and the seconds from the end of that go (the start
    of the go after it), or from the run's start when no go has raised it."""

    rose = max((index for index, entry in enumerate(record) if float(entry["credit_after"]) > float(entry["credit_before"])), default=None)
    after = record[rose + 1 :] if rose is not None else record
    now = record[-1]["outcome"].get("at") if record else None
    since = 0.0 if rose is None else record[rose + 1]["outcome"].get("at") if rose + 1 < len(record) else None
    seconds = None if now is None or since is None else max(float(now) - float(since), 0.0)
    return {"goes": sum(1 for entry in after if not only_begun(entry["outcome"])), "seconds": seconds}


def _uses_left(record: Sequence[Mapping[str, Any]], limits: list[dict[str, Any]], truths: list[dict[str, Any]]) -> dict[str, float | None]:
    """Each limit of uses by name: its amount less what the carried-out steps spent, never below 0; None when it has no amount.

    A step spends what its "spends" names, or 1 of the limit of the truth it asks when it names none, and spends
    it only when its command's exit code was 0.
    """

    asks = {truth["name"]: truth.get("limit") for truth in truths}
    spent = {limit["name"]: 0.0 for limit in limits if limit["unit"] == USES}
    for entry in record:
        outcome = entry["outcome"]
        if outcome.get("choice") != "carry_out" or outcome.get("exit_code") != 0:
            continue
        spends = outcome.get("spends") or (
            {"limit": asks[outcome["truth"]], "amount": 1} if asks.get(outcome.get("truth")) else None
        )
        if spends and spends["limit"] in spent:
            spent[spends["limit"]] += float(spends["amount"])
    amounts = {limit["name"]: limit.get("amount") for limit in limits if limit["unit"] == USES}
    return {name: None if amounts[name] is None else max(float(amounts[name]) - spent[name], 0.0) for name in spent}


def _time_left(record: Sequence[Mapping[str, Any]], limits: list[dict[str, Any]]) -> float | None:
    allowed = next((limit.get("amount") for limit in limits if limit["unit"] == SECONDS), None)
    elapsed = _at(record[-1]) if record else None
    if allowed is None or elapsed is None:
        return None
    return max(float(allowed) - elapsed, 0.0)


def _open(uses_left: float | None, seconds_per_use: float | None, time_left: float | None) -> bool:
    if uses_left is not None and uses_left <= 0:
        return False
    if time_left is not None and (time_left <= 0 or (seconds_per_use is not None and time_left < seconds_per_use)):
        return False
    return True


def _closed_because(uses_left: float | None, seconds_per_use: float | None, time_left: float | None) -> str:
    """Why a way is closed, in plain words."""

    if uses_left is not None and uses_left <= 0:
        return "no use of its limit is left"
    if time_left is not None and time_left <= 0:
        return "no time is left"
    return f"one use of it has taken {seconds_per_use:.0f} seconds and {time_left:.0f} are left, so no further use fits"


def _expected(
    gains: Sequence[float], left_before: Sequence[float], counts_as: Sequence[float], left_now: float, settings: Mapping[str, Any]
) -> float:
    """What one more go of a way is expected to add: the library's accumulation formula on the way's own goes, with
    what was left to earn before each and what is left now. It is written out here because the library's starting
    value stands for one go and counts every go as one. Here the starting value stands for ``first_share_goes`` goes,
    so that goes which add nothing bring a way down more slowly, and each go counts for the real time it took
    (``counts_as``, in goes by hand): a child's run of an hour that brings nothing back weighs as the hundred quick
    goes that hour would have held, as the stop's own estimator reads time. Every way starts from the same starting
    value, ``first_share`` of what was left before its first go, and each of its goes moves that. A way with no go
    yet is expected to add what the starting value alone gives, ``first_share`` of what is left now: left with no
    number, there was nothing for a way that earned nothing to be worse than, and a root went on by hand for 35 goes
    that added nothing while every other way read as not tried."""

    start = left_before[0] if left_before else left_now
    if start <= 0.0:
        return 0.0
    running = [0.0]
    for gain in gains:
        running.append(running[-1] + gain)
    stands_for = settings["first_share_goes"]
    gained = accumulation_curve(running)[-1]
    exposure = stands_for * start + math.fsum(counts * left for counts, left in zip(counts_as, left_before))
    return left_now * (stands_for * settings["first_share"] * start + gained) / exposure


def _counts_as(record: Sequence[Mapping[str, Any]], observed: Sequence[int]) -> dict[int, float]:
    """How many goes each registered go counts as, by the real time it took: its seconds over the mean seconds of a
    go by hand, the root's own go. A go that holds no seconds counts as one, and so does every go while no go by
    hand holds any."""

    by_hand_took = [float(record[index]["seconds"]) for index in observed if by_hand(record[index]["outcome"]) and _seconds(record[index].get("seconds"))]
    a_go = math.fsum(by_hand_took) / len(by_hand_took) if by_hand_took else 0.0
    return {
        index: float(record[index]["seconds"]) / a_go if a_go > 0.0 and _seconds(record[index].get("seconds")) else 1.0
        for index in observed
    }


def _way_record(
    record: Sequence[Mapping[str, Any]],
    goes: Sequence[int],
    changes: Mapping[int, Mapping[str, float]],
    limit: float,
    left_now: float,
    is_open: bool,
    settings: Mapping[str, Any],
    counts_as: Mapping[int, float],
) -> dict[str, Any]:
    """One way's own record: its goes, how many added credit, how many in a row at its end added nothing, what they
    added to the credit and to each measure's established, and what one more is expected to add (what its starting
    value alone gives for a way never tried; None for a way that is closed). ``counts_as`` says how many goes each
    registered go counts as, by the real time it took."""

    gains = [float(record[index]["credit_after"]) - float(record[index]["credit_before"]) for index in goes]
    added: dict[str, float] = {}
    for index in goes:
        for name, change in changes.get(index, {}).items():
            added[name] = added.get(name, 0.0) + change
    left_before = [max(limit - float(record[index]["credit_before"]), 0.0) for index in goes]
    in_a_row = next((place for place, gain in enumerate(reversed(gains)) if gain > 0), len(gains))
    return {
        "uses": len(goes),
        "added_credit": sum(1 for gain in gains if gain > 0),
        "added_nothing_in_a_row": in_a_row,
        "credit_added": math.fsum(gains),
        "established_added": added,
        "expected_gain": _expected(gains, left_before, [counts_as[index] for index in goes], left_now, settings) if is_open else None,
    }


def _could_add(way: Mapping[str, Any], seconds: float | None, left_now: float) -> tuple[float, float]:
    """What a free way could still add in ``seconds``, and how many of its uses fit in them (one with no seconds named).

    Each use is expected to earn the same share of what is left as the next one, so its uses earn less and less and
    together never more than what is left: left_now * (1 - (1 - share) ** uses).
    """

    share = min(way["expected_gain"] / left_now, 1.0) if left_now > 0 else 0.0
    uses = 1.0 if seconds is None else seconds / way["seconds_per_use"]
    return left_now * (1.0 - (1.0 - share) ** uses), uses


def _costs(ways: dict[str, dict[str, Any]], time_left: float | None, left_now: float, time_allowed: float | None) -> None:
    """Fill each way's cost, in credit, of one more use, with its parts.

    A free way counts only with the seconds a use of it takes, known once a use of it has ended: its starting
    expectation alone says nothing of what fits in the time to spare. While no open free way has been timed, nothing
    has yet shown that waiting adds less than everything, so what waiting could add is taken at its most: what is left
    to earn, in the share of the time allowed that is still to spare (all of it when no time is named). A run's first
    scarce uses, with all its time ahead, are then its dearest, and not free for want of a timed way.
    """

    free = {
        name: way
        for name, way in ways.items()
        if way["open"] and not way["scarce"] and way["expected_gain"] is not None and way["seconds_per_use"]
    }
    scarce = next((way for way in ways.values() if way["scarce"] and way["open"] and way["uses_left"] is not None), None)
    to_spare = None
    if scarce is not None:
        if time_left is not None:
            to_spare = max(time_left - scarce["uses_left"] * (scarce["seconds_per_use"] or 0.0), 0.0)
        # With no seconds named, the time to spare is one more use of the best free way: of each, one use fits.
        could = {name: _could_add(way, to_spare, left_now) for name, way in free.items()}
        best = max(could, key=lambda name: could[name][0], default=None)
        if best is not None:
            could_add, uses_that_fit = could[best]
        else:
            share_to_spare = to_spare / time_allowed if to_spare is not None and time_allowed else 1.0
            could_add, uses_that_fit = left_now * min(share_to_spare, 1.0), None
        if time_left is None and best is not None:
            to_spare = free[best]["seconds_per_use"]
        scarce["cost"] = could_add / scarce["uses_left"]
        scarce["cost_parts"] = {
            "could_add": could_add,
            "could_add_from": best,
            "taken_at_its_most": best is None,
            "uses_that_fit": uses_that_fit,
            "time_to_spare": to_spare,
            "time_left": time_left,
            "uses_left": scarce["uses_left"],
        }
    no_time_to_spare = scarce is not None and time_left is not None and to_spare == 0.0
    for way in ways.values():
        if way["scarce"] or not way["open"]:
            continue
        way["cost"] = 0.0
        way["cost_parts"] = {"scarce_time_to_spare": to_spare}
        if no_time_to_spare and way["seconds_per_use"] and scarce["seconds_per_use"] and scarce["expected_gain"] is not None:
            # The time one free use takes cannot displace more scarce uses than are left.
            share_of_a_scarce_use = min(way["seconds_per_use"] / scarce["seconds_per_use"], scarce["uses_left"])
            way["cost"] = share_of_a_scarce_use * scarce["expected_gain"]
            way["cost_parts"]["share_of_a_scarce_use"] = share_of_a_scarce_use
            way["cost_parts"]["scarce_expected_gain"] = scarce["expected_gain"]


def _stopped_paying(lines: Mapping[str, dict[str, Any]], cannot_yet: Collection[str], share: float) -> None:
    """Fill each line's reading of whether it has stopped paying: it is open and can be chosen, has had a go, its
    last go added nothing, and what one more go of it is expected to add is under ``share`` of what one more go of
    the best other open way that can be chosen is expected to add. It reads the expectations only."""

    choosable = {name: line for name, line in lines.items() if line["open"] and name not in cannot_yet and line["expected_gain"] is not None}
    for name, line in lines.items():
        best_other = max((other["expected_gain"] for other_name, other in choosable.items() if other_name != name), default=None)
        line["stopped_paying"] = (
            name in choosable
            and line["uses"] > 0
            and line["added_nothing_in_a_row"] > 0
            and best_other is not None
            and line["expected_gain"] < share * best_other
        )


def _ways(
    record: Sequence[Mapping[str, Any]],
    observed: Sequence[int],
    changes: Mapping[int, Mapping[str, float]],
    settings: Mapping[str, Any],
    cannot_yet: Collection[str] = (),
) -> tuple[dict[str, dict[str, Any]], dict[str, Any], float | None, list[str], float, float]:
    """Each way of learning, and work by hand, with its own record, what one more is expected to add and its cost;
    the time left; the limits of uses that can still be spent; what is left to earn and the most the credit holds."""

    named = _named(record)
    measures, limits, truths = list(named.get("measures", [])), list(named.get("limits") or []), list(named.get("truths") or [])
    limit = most(measures) if measures else 1.0
    counts_as = _counts_as(record, observed)
    left_now = max(limit - float(record[-1]["credit_after"]), 0.0) if record else limit
    left = _uses_left(record, limits, truths)
    time_left = _time_left(record, limits)
    took = seconds_taken([entry["outcome"] for entry in record])
    spent_by_asking = sorted({truth["limit"] for truth in truths if truth.get("limit") in left})
    present = [way for way in WAYS if way != OBSERVED or truths or any(way_of(record[index]["outcome"]) == OBSERVED for index in observed)]
    ways: dict[str, dict[str, Any]] = {}
    for name in present:
        scarce = name == OBSERVED and bool(spent_by_asking)
        known = [left[limit_name] for limit_name in spent_by_asking if left[limit_name] is not None] if scarce else []
        uses_left = min(known) if known else None
        seconds_per_use = math.fsum(took[name]) / len(took[name]) if took[name] else None
        # A scarce use left unused is worth nothing, so the scarce way stays open as long as any time is left.
        is_open = _open(uses_left, None if scarce else seconds_per_use, time_left)
        goes = [index for index in observed if way_of(record[index]["outcome"]) == name]
        ways[name] = {
            **_way_record(record, goes, changes, limit, left_now, is_open, settings, counts_as),
            "scarce": scarce,
            "uses_left": uses_left,
            "seconds_per_use": seconds_per_use,
            "open": is_open,
            "closed_because": None if is_open else _closed_because(uses_left, None if scarce else seconds_per_use, time_left),
            "cost": None,
            "cost_parts": None,
        }
    time_allowed = next((float(limit["amount"]) for limit in limits if limit["unit"] == SECONDS and limit.get("amount")), None)
    _costs(ways, time_left, left_now, time_allowed)
    hand_took = _hand_seconds(record)
    hand_seconds = math.fsum(hand_took) / len(hand_took) if hand_took else None
    hand_open = _open(None, hand_seconds, time_left)
    hand_goes = [index for index in observed if by_hand(record[index]["outcome"])]
    hand = {
        **_way_record(record, hand_goes, changes, limit, left_now, hand_open, settings, counts_as),
        "seconds_per_use": hand_seconds,
        "open": hand_open,
        "closed_because": None if hand_open else _closed_because(None, hand_seconds, time_left),
    }
    _stopped_paying({**ways, BY_HAND: hand}, cannot_yet, settings["stopped_paying_share"])
    can_spend = [
        limit_name
        for limit_name, uses_left in left.items()
        if uses_left is not None and uses_left > 0 and (time_left is None or time_left > 0)
    ]
    return ways, hand, time_left, can_spend, left_now, limit


def _cannot_yet_by(record: Sequence[Mapping[str, Any]]) -> frozenset[str]:
    """The ways that cannot be chosen yet, as far as the record alone shows: a run before a design that did not fail
    is registered (or a run, which shows an Episode was built)."""

    def made(way: str) -> bool:
        return any(
            way_of(entry["outcome"]) == way and not any("failed" in child for child in entry["outcome"].get(COMMISSIONED) or [])
            for entry in record
            if registered(entry["outcome"])
        )

    return frozenset() if made(CHILD) or made(DESIGN) else frozenset({CHILD})


def _ways_left(lines: Mapping[str, dict[str, Any]], cannot_yet: Collection[str], left_now: float, settings: Mapping[str, Any]) -> list[str]:
    """The ways of working still expected to add something: each that is open, can be chosen, and is expected to add
    with one more go more than ``stopped_paying_share`` of the starting value, what a way never tried is expected to
    add now. A way never tried stands at the starting value, so it is left."""

    small = settings["stopped_paying_share"] * settings["first_share"] * left_now
    return [
        name
        for name in WAYS_OF_WORKING
        if name in lines and name not in cannot_yet and lines[name]["open"] and lines[name]["expected_gain"] is not None and lines[name]["expected_gain"] > small
    ]


def fit(record: list[dict[str, Any]], settings: dict[str, Any], *, cannot_yet: Collection[str] | None = None) -> dict[str, Any]:
    """Each measure's completion estimator on its established, and each way's own record and what one more of it is
    expected to add, with the cost of a use of each and whether it has stopped paying; and the ways of working still
    expected to add something, while any of which a measure short of its target does not say stop. ``cannot_yet``
    names the ways that cannot be chosen yet, as the view knows them from the folders built (a run before an Episode
    is built); they are never read as the best other way, nor as a way left. It is a
    keyword, so the contract's call, with the record and the settings alone, stays as it is: there they are read from
    the record. The stop rule never reads whether a way has stopped paying."""

    # Every go that was made is an observation: one that came to nothing is a zero.
    observed = [index for index, entry in enumerate(record) if not only_begun(entry["outcome"])]
    lines, by_go = _measures(record, observed, settings)
    changes = dict(zip(observed, by_go))
    if cannot_yet is None:
        cannot_yet = _cannot_yet_by(record)
    ways, hand, time_left, can_spend, left_now, limit = _ways(record, observed, changes, settings, cannot_yet)
    ways_left = _ways_left({**ways, BY_HAND: hand}, cannot_yet, left_now, settings)
    for line in lines.values():
        line[WAYS_LEFT] = list(ways_left)
        if ways_left and line["fulfilled"] == STOPPED_MOVING:
            line["stop"], line["fulfilled"] = False, None
    known = [line for line in lines.values() if line["known"]]
    return {
        "fitted": bool(lines) and bool(observed),
        "expected_next_gain": max((line["expected_next_gain"] for line in known), default=0.0) if lines and observed else None,
        "upper": max((line["upper"] for line in known), default=0.0) if lines and observed else None,
        "measures": lines,
        "ways": ways,
        BY_HAND: hand,
        WAYS_LEFT: ways_left,
        "time_left": time_left,
        "scarce_left": can_spend,
        "observed_goes": len(observed),
        "left_to_earn": left_now,
        "limit": limit,
    }


def should_stop(fit_result: dict[str, Any], settings: dict[str, Any]) -> bool:
    """Stop when every measure named says stop: each is fulfilled, at its target, or no longer moving with no way of
    working left that is still expected to add something. Never before a measure is named; and once the time the
    task allows is used up."""

    if not fit_result["measures"]:
        return False
    if fit_result["time_left"] is not None and fit_result["time_left"] <= 0:
        return True
    return all(line["stop"] for line in fit_result["measures"].values())
