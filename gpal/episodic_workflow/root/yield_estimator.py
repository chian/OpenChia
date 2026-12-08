"""The root Episode's yield estimator and stop rule: what each way of learning is expected to add, and what a use costs.

The estimator reads credit, go by go. Every go of the root is registered with
the credit it added (credit after less credit before), so a root whose own work
has stopped paying is shown that, and for how long. Only a go on which nothing
could happen is no observation, never a zero: its request was refused before it
reached the model, its choice could not be used, or its view was too long to
send. Such a go names no choice; it is left out of the fit, does not count
among the goes held, and only its time and what it spent are read. A go whose
credit fell (a truth that showed a confident forecast wrong lowers the
credit) is registered with that gain below 0: the fit of its way reads it as it
is, what a way is expected to add is never below 0, and for what an untried way
holds and for how long credit has not risen it counts as a go that added
nothing.

Some goes are attempts of a way of learning: an enter by the way it names
(observed, when the step it enters asked the task's own truth or its command
read what a truth that was asked had returned; calculated, worked out from what
the run already has, such as a model scored on a hold-out part of the data the
run has; simulated, from running a model the run built of what the task would
return), a run by "child", sussing out an item or the first use of one by
"situation", a design by "design" and a refine by "refine": what the designing
and the refining Episode earn is part of the root's credit, so those goes add
to it. A go whose choice was end is an idle go: it says the root had nothing
further to try. Other registered goes (reading the task, naming measures)
are attempts of no way. Each way is fitted from its own
attempts alone, with one formula: how much of what is left one of its attempts
earns, fitted from what each gained against what was left before it, times how
often the way's attempts and the end goes are attempts of it. The fit starts
from imagined attempts, each of which gained ``imagined_share`` of the most the
credit can hold, so a way's record takes over from them as their weight fades.
A way not yet tried has no record and nothing is expected of it, but for two.
"design": in its name_measures choice the root states how hard it judges the
task to be ("how_hard": easy, medium or hard), and each imagined design gained
the starting value the setting ``episode_starts_at`` gives for that, in the
units of the credit. So from the go after the measures are named the "design"
line holds the root's own estimate, the starting value times what is left to
earn over the most the credit can hold, times the share of goes working,
whether or not the fit has goes enough to be fitted; once designs are made,
they are fitted in with those imagined designs as any way's attempts are. A
record whose naming states no "how_hard" leaves "design" as any way. "refine":
each imagined refine gained ``refine_starts_at``, and what the fit expects is
taken times how much of that a built Episode still stands to gain, worked out
by code from the record (``refine_need``): all of it for an Episode whose run
reported and that was never refined; for one refined, the share of the time of
its latest run after that run's last gain, when that run came after the
refine, and nothing otherwise. The largest over the Episodes built is taken,
and the line names its Episode. So the "refine" line holds that starting value
while a built Episode that has run stands unrefined, before any fit, falls to
nothing once each has been refined, rises again when a later run of one spent
time after its last gain, and, once refines are made, reads what they added as
any way's attempts are read. "child", running a built Episode, is as any way.
A use of a way
also takes time: its seconds per use are the mean, over its attempts, of the
time from the end of the attempt or end go before it to the end of the attempt,
the goes leading up to it included (a carried-out command is counted in the
enter of its numbers). An attempt's end is the start of the next go, so the
last go's time is known one go later.

The root's work by its own hand, the commands it carries out and the entering
of their task scores, is fitted the same way over its own goes and the end
goes: how many goes, how many added credit, what they added in all and what one
more is expected to add, which falls as goes that add nothing pile up. Its
seconds per use are each such go's own time. A go by hand that added nothing
says nothing against a way never tried: it does not wear down what an untried
way is taken to hold. So a root whose commands never pay sees its work by hand
fall below what an untried way still holds, and below what the root's own
estimate of an Episode starts from, which a go by hand never wears down.

From the task statement the root named what is limited: uses of something
(submissions to a scorer, say) and the seconds the task allows. A way is
scarce when it uses up a limit of uses: "observed", when a truth it asks
spends one; every other way is free, "situation" among them (a first use that
spends something spends it as any carried-out step does, and is read here only
as an attempt of the situation). Uses left are the limit less what the
carried-out steps spent. A free way is open unless the time left is known and
less than one use of it takes. The scarce way is open while it has uses left
and any time is left, however long a use has taken: a use left unused at the
end is worth nothing, so the last ones are worth trying even when they may not
finish. A way that is not open has nothing expected of it.

The cost of a use is what waiting could still add, in credit. For the scarce
way, the time to spare is the time left less the time its remaining uses need
(never below 0). Each open free way with an expectation and a known time a use
takes is expected to earn, with each use, the same share of what is left to
earn (its expected gain over what is left now), so its uses earn less and
less: the uses of it that fit in the time to spare could add what is left
times 1 - (1 - share) ** uses, never more than what is left. The best free way is the one that could add the
most, and one scarce use costs that divided by the uses left: plenty of time
and few uses make it costly now, but never more than what is left to earn
divided by the uses left; no time to spare makes it free; many uses left and
little time make each cheap. With no time limit named, the time to spare is
one more use of the best free way, so one scarce use costs what that way is
expected to add divided by the uses left. While no free way has an expectation
yet (at a run's start, or while none has been tried), nothing has shown that
waiting adds less than everything, so what waiting could add is taken at its
most: what is left to earn, in the share of the time allowed that is still to
spare, and all of it when no time is named. So a run's first scarce uses, with
all its time ahead, are its dearest, and are not free for want of an
expectation. A free use costs nothing unless there is no time to spare, when it
takes time the remaining scarce uses need and costs that share of what one
scarce use is expected to add, a share never above the uses left. Where
nothing is scarce every cost is 0. Cost weighs the ways against each other: it
decides what is worth doing next and never whether to go on.

The expectation reported is that of the open way whose expected gain less its
cost is highest, "design" and "refine" among them while they hold a value of
their own. The
stop rule reads only expectations: stop when the hopeful upper end of every
open way, and of work by hand while it is open, is below the smallest gain
worth having, where an open way with no expectation (one not yet tried) holds
what every way starts from (the share the imagined attempts earn), so that a
way is never taken to add nothing merely for not having been tried. That is worn
down by goes that chose to end and by attempts of a way, not by hand, that added
nothing, and not by attempts that added something: a root busy with what works
has said nothing against what it has not come to yet. The "design" line that
holds the root's estimate stands for itself: while no Episode has been
designed, the root is not stopped while that estimate reaches the smallest gain
worth having, and only goes that chose to end wear it down. So does the
"refine" line: while a built Episode that has run stands unrefined, the root
is not stopped while what a refine of it is expected to add reaches the
smallest gain worth having, and goes by hand never wear that down, while goes
that chose to end do. The smallest gain worth
having is what one change that matters really pays on the measure where that is
least, but never more than a coarse share of the whole limit. And the root is
never stopped while a scarce use that can still be made is left: a limit of
uses with a known amount and uses left, while any time is left (a limit no
truth spends among them, since a carried-out step can still spend it). A root
that has attempted no way is read by the formula with its imagined goes alone.

A change that matters pays its measure's share of the way in full when a truth
names the measure, and only as far as the measure is known when the run's own
numbers move it: times the measure's "counts" on its sheet. The estimator reads
each measure's "counts" from the latest go of the record that holds them (the
record the root is shown holds them under COUNTS), and works them out of the
record's outcomes through the summary's ``counts_at`` when none holds them, as
in the record the stop rule reads. A measure with no task score yet would have
"counts" 0, and a smallest gain of 0 would never let a root that enters
nothing stop; so "counts" is taken at no less than what one first single
measurement of the run's own would give that measure (``credit.least_counts``,
0.061 with the settings as they stand). A record whose goes hold no task score
at all has no "counts", and reads 1 for every measure.

What there is to earn is the most the credit can hold, as the credit's own
``most`` says it (1 while no measure is named).

``way_of``, ``by_hand``, ``registered`` and ``seconds_taken`` are the one
reading of which way a go went to, whether it was work by hand, whether it is
registered, and how long each attempt took; the summary and the view the root
is shown read them too, so what they say is what this estimator fits.
``kept`` is the one reading of which parts of an outcome it reads: the summary
keeps its record to them.
``since_credit_rose`` gives, from a record, the registered goes and the seconds
since the credit last rose.

A worked example, with the settings as they stand, each number worked out by
this code. A task allows 10 hours (36000 seconds) and 3 submissions to a
scorer, which returns accuracy. The credit can hold 3 and holds 1, so 2 is
left to earn. The calculated way, a model scored on a hold-out part of the
data, is expected to earn 0.06 a use, a share 0.06 / 2 = 0.03 of what is
left, and takes 600 seconds a use. A submission takes 1800 seconds and is
expected to earn 0.3. With 2 submissions left and 9000 seconds left, the time
to spare is 9000 - 2 * 1800 = 5400, in which 9 calculated uses fit; they
could add 2 * (1 - 0.97 ** 9) = 0.48, so one submission costs 0.48 / 2 =
0.24 and by expected gain less cost stands at 0.3 - 0.24 = 0.06, as the
calculated way does. With 7200 seconds left the time to spare is 3600, 6
uses fit and could add 0.33, and a submission costs 0.17 and stands above
it (0.13). With 3600 seconds left there is no time to spare and it costs
nothing, and a calculated use now costs 600 / 1800 * 0.3 = 0.1, more than
the 0.06 it is expected to earn. With 30000 seconds left 44 uses fit in the
26400 to spare and could add 1.48 of the 2 left: a submission costs 0.74
(stretched in a straight line, 0.0001 a second for 26400 seconds over 2
uses, it would have been 1.32), and however long the time it never costs
more than 2 / 2 = 1. With no time
limit named, one submission of the 2 costs 0.06 / 2 = 0.03.
"""

from __future__ import annotations

import math
from typing import Any, Mapping, Sequence

from .credit import least_counts, most

FORMULA = (
    "Every go with a choice is registered with the credit it added; a go on which nothing could happen (its request "
    "refused, its choice unusable, its view too long) names no choice and is no observation, only its time and what "
    "it spent read. An attempt is an enter (its way is the one it names: observed, calculated or simulated), a run "
    "(its way is child), a design (design), a refine (refine), or sussing out an item or a carried-out command whose "
    "outcome names under first_use_of an item no command had used before (its way is situation); a go whose choice "
    "was end is an idle go. Work by hand is "
    "every carry_out and enter go. It is fitted once more than 2 goes are registered. limit is the most the credit "
    "can hold, credit.most of the measures named (1 while none is named), and left_to_earn is limit minus the credit "
    "now. For each way, and for work by hand, from its own goes only: share_earned_per_use is fitted by least squares "
    "through the origin, gain(go) = share_earned_per_use * (what was left before it), each go weighing rate_memory "
    "times the one after it, starting from imagined_goes imagined goes that each gained imagined_share of the limit, "
    "for the way design, when the name_measures outcome holds how_hard, episode_starts_at[how_hard] each, and for the "
    "way refine refine_starts_at each; "
    "share_of_goes_working is the mean of 1 for a go of it and 0 for an idle go over those goes, each weighing "
    "acting_memory times the one after it, starting from imagined_goes imagined goes; expected_gain = "
    "share_of_goes_working * max(share_earned_per_use, 0) * left_to_earn and upper = share_of_goes_working * "
    "max(share_earned_per_use + error_widths * its standard error, 0) * left_to_earn. For refine both are then "
    "multiplied by need, the largest over the built Episodes whose run reported of: 1 for one never refined (a refine "
    "whose refining Episode failed refines nothing); for one refined, the after_last_gain its latest run's "
    "where_it_stopped holds (the share of that run's seconds, or of its goes where a go holds no time, after its "
    "last go that gained, settings_replay.last_gain, all of it when none gained) when that run came after its "
    "latest refine, and 0 otherwise; the line names that Episode. A way with no attempts has no expected_gain, but "
    "for design when how_hard is named, at every go after the measures are named, and for refine while need is above "
    "0, each from its imagined goes and its attempts, fitted or not. seconds_per_use is the mean over the way's "
    "attempts of (start of the go after the attempt) - "
    "(start of the go after the attempt or idle go before it, or 0 for the first), from the outcomes' at; for work by "
    "hand, each go's own time. A way is scarce when it spends a limit of uses (observed, when a truth it asks has "
    "one); uses_left is the least over those limits of amount minus what the carried-out steps spent. time_left is "
    "the seconds limit minus the latest at. A free way, and work by hand, is open unless time_left is known and below "
    "its seconds_per_use (or 0); the scarce way is open unless uses_left is 0 or time_left is known and 0; a way that "
    "is not open has no expected_gain. For the scarce way: time_to_spare = max(time_left - uses_left * its "
    "seconds_per_use, 0). For each open free way with an expected_gain and a seconds_per_use above 0: share = "
    "min(expected_gain / left_to_earn, 1) (0 when left_to_earn is 0), uses_that_fit = time_to_spare / seconds_per_use "
    "(1 with no seconds limit), and could_add = left_to_earn * (1 - (1 - share) ** uses_that_fit); the best free way is the "
    "one with the highest could_add, and with no seconds limit time_to_spare is its "
    "seconds_per_use; while no free way has an expected_gain, could_add is taken at its most, left_to_earn * "
    "(time_to_spare / the seconds the task allows), or left_to_earn with no seconds limit. The scarce way's cost = "
    "could_add / uses_left. For a free way: cost = "
    "min(its seconds_per_use / the scarce way's seconds_per_use, uses_left) * the scarce way's expected_gain when "
    "time_left is known and time_to_spare is 0, and 0 otherwise. expected_next_gain and upper are those of the open way with the highest "
    "expected_gain - cost (with no way holding an expected_gain and no attempt yet, the formula over the idle goes with the imagined attempts "
    "alone). smallest_gain is weight * change_that_matters / |target - without_work| * counts on the measure where it "
    "is smallest (1 while no measure is named), counts being the measure's \"counts\" at the latest go whose outcome "
    "holds them under counts, else worked out from the record's outcomes by internal_summary.counts_at; counts is "
    "taken at no less than credit.least_counts(measure), what one first single measurement of the run's own gives it, "
    "and is 1 for a measure the record holds none for. untried_upper is what the imagined attempts alone earn, "
    "imagined_share * left_to_earn, times the weighted share of goes working taken over the idle goes and the "
    "attempts not by hand that added nothing (all counted as not working); it stands for every open way with no "
    "expected_gain. Stop when every open way has upper (untried_upper for one with no expected_gain), and work by hand while "
    "open has upper, < stop_below_gains * min(smallest_gain, coarsest_gain * limit), and never while a limit of uses "
    "with a known amount has uses left and time_left is unknown or above 0. Cost never enters the stop."
)

SETTINGS = {
    "rate_memory": 0.7,
    "acting_memory": 0.5,
    "imagined_goes": 2.0,
    "imagined_share": 0.25,
    "error_widths": 2.0,
    "stop_below_gains": 0.5,
    "coarsest_gain": 0.1,
    # Where what the root expects of designing an Episode starts, by how hard it named the task: what each imagined
    # design gained, in the units of the credit.
    "episode_starts_at": {"easy": 0.1, "medium": 0.2, "hard": 0.3},
    # What each imagined refine gained, in the units of the credit: what refining an Episode that has run and was
    # never refined is expected to add; the share of it a later run spent after its last gain, for one refined.
    "refine_starts_at": 0.1,
}

FITTED_PARAMETERS = 2

# The ways of learning. OBSERVED is the task's own truth; CHILD is a run of built Episodes; SITUATION is sussing out
# what the task provides and the first use of an item; DESIGN is having an Episode built, and REFINE having the
# numbers of a built Episode's stop rule tuned. DESIGN and REFINE are also the choices that make them.
OBSERVED, CALCULATED, SIMULATED, CHILD, SITUATION = "observed", "calculated", "simulated", "child", "situation"
DESIGN, REFINE = "design", "refine"
WAYS = (OBSERVED, CALCULATED, SIMULATED, CHILD, SITUATION, DESIGN, REFINE)
# Where what the root took from a run of a built Episode says where that run stopped: how many goes, the seconds, the
# last go that gained and the share of the run's time after it.
STOPPED = "where_it_stopped"
COMMISSIONED = "commissioned"
# Where a carried-out command's outcome names the items of the situation it was the first use of.
FIRST_USE_OF = "first_use_of"
# The root's work by its own hand: the commands it carries out and the entering of their task scores. It is fitted
# as a way is, over its own goes, beside the ways.
BY_HAND = "by_hand"
HAND_CHOICES = ("carry_out", "enter")
USES, SECONDS = "uses", "seconds"
IDLE = "end"
# Where the name_measures outcome holds how hard the root judges the task to be, one of the keys of episode_starts_at.
HOW_HARD = "how_hard"
# The parts of a go's outcome this estimator reads; every other part of an outcome leaves the fit as it is.
# Where an entry's outcome holds each measure's "counts" after that go, in the record the root is shown.
COUNTS = "counts"
READS = (
    "choice", "way", "at", "measures", "limits", "truths", HOW_HARD, "truth", "spends", "exit_code", FIRST_USE_OF, COUNTS,
    "episode", COMMISSIONED,
)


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


def refine_need(outcomes: Sequence[Mapping[str, Any]]) -> tuple[float, str | None]:
    """How much of the starting value of a refine the built Episode that most needs one stands to gain, and its name.

    For each built Episode whose run reported: 1 when it has never been refined; when it has, the share of the time
    of its latest run that came after that run's last gain, if that run came after its latest refine, and 0 if not.
    The largest, with the Episode it is of (the first such in the order they ran, on a tie); (0, None) when none
    stands to gain.
    """

    ran: dict[str, tuple[int, Mapping[str, Any] | None]] = {}
    refined: dict[str, int] = {}
    for number, outcome in enumerate(outcomes, start=1):
        for entry in outcome.get(COMMISSIONED, ()):
            if "taken" not in entry:
                continue
            if outcome.get("choice") == "run":
                ran[entry["child"]] = (number, entry["taken"].get(STOPPED))
            elif outcome.get("choice") == REFINE:
                refined[outcome["episode"]] = number
    best: tuple[float, str | None] = (0.0, None)
    for name, (go, stopped) in ran.items():
        if name not in refined:
            need = 1.0
        elif go > refined[name] and stopped is not None:
            need = float(stopped["after_last_gain"])
        else:
            need = 0.0
        if need > best[0]:
            best = (need, name)
    return best


def _named(record: list[dict[str, Any]]) -> dict[str, Any]:
    """The outcome that first named the measures: the measures, limits and truths are fixed with it."""

    return next(
        (entry["outcome"] for entry in record if entry["outcome"].get("choice") == "name_measures" and entry["outcome"].get("measures")),
        {},
    )


def way_of(outcome: Mapping[str, Any]) -> str | None:
    """The way of learning of an attempt: an enter's own (calculated when it names none), "child" for a run,
    "situation" for sussing out an item and for a carried-out command that was the first use of one, "design" for a
    design and "refine" for a refine; None for a go that was no attempt."""

    choice = outcome.get("choice")
    if choice == "enter":
        return outcome.get("way") or CALCULATED
    if choice == "run":
        return CHILD
    if choice in (DESIGN, REFINE):
        return choice
    if choice == "note" or (choice == "carry_out" and outcome.get(FIRST_USE_OF)):
        return SITUATION
    return None


def registered(outcome: Mapping[str, Any]) -> bool:
    """Whether the go is registered, an observation of how credit comes: every go on which something could happen.
    A go on which nothing could (its request refused before it reached the model, a choice that could not be used, a
    view too long to send) names no choice, and is left out of the fit, never a zero."""

    return outcome.get("choice") is not None


def by_hand(outcome: Mapping[str, Any]) -> bool:
    """Whether the go was the root's work by its own hand: a command it carried out, or the entering of task scores."""

    return outcome.get("choice") in HAND_CHOICES


def _attempt_or_end(outcome: Mapping[str, Any]) -> bool:
    """Whether the go is an attempt of a way, or an end: the goes whose times bound an attempt's seconds."""

    return way_of(outcome) is not None or outcome.get("choice") == IDLE


def _at(entry: dict[str, Any]) -> float | None:
    at = entry["outcome"].get("at")
    return None if at is None else float(at)


def _credit_limit(measures: list[dict[str, Any]]) -> float:
    return most(measures) if measures else 1.0


def _counts(record: list[dict[str, Any]]) -> dict[str, float]:
    """Each measure's "counts" as of the latest go that holds them, else worked out of the record's whole outcomes."""

    for entry in reversed(record):
        if COUNTS in entry["outcome"]:
            return entry["outcome"][COUNTS]
    # Imported here: the summary reads this module's names when it is loaded.
    from .messages.internal_summary import counts_at

    return counts_at([entry["outcome"] for entry in record])


def _smallest_gain(measures: list[dict[str, Any]], counts: Mapping[str, float]) -> float:
    """What one change that matters on a measure really pays of held, where it is least: the measure's share of the way
    times its "counts", taken at no less than ``least_counts``; 1 for a measure ``counts`` does not name."""

    if not measures:
        return 1.0
    return min(
        float(measure["weight"])
        * float(measure["change_that_matters"])
        / abs(float(measure["target"]) - float(measure["without_work"]))
        * (max(float(counts[measure["name"]]), least_counts(measure)) if measure["name"] in counts else 1.0)
        for measure in measures
    )


def _starts_at(way: str | None, named: Mapping[str, Any], settings: dict[str, Any]) -> float | None:
    """What each imagined go of a way that starts from a value of its own gained: for "design", the root's own
    estimate for how hard it named the task (None for a naming that states none); for "refine", refine_starts_at;
    None for any other way."""

    if way == DESIGN:
        return settings["episode_starts_at"].get(named.get(HOW_HARD))
    return settings["refine_starts_at"] if way == REFINE else None


def _imagined_gain(way: str | None, named: Mapping[str, Any], limit: float, settings: dict[str, Any]) -> float:
    """What each imagined go of a way gained: its own starting value when it has one, else imagined_share of the
    limit."""

    start = _starts_at(way, named, settings)
    return settings["imagined_share"] * limit if start is None else float(start)


def _estimated(way: str, named: Mapping[str, Any], need: float, settings: dict[str, Any]) -> bool:
    """Whether the way holds an expectation before any fit: "design" from the go after the measures are named with a
    "how_hard", and "refine" while a built Episode stands to gain from one."""

    if way == REFINE:
        return need > 0.0
    return way == DESIGN and _starts_at(way, named, settings) is not None


def _share_earned(working: list[dict[str, Any]], limit: float, imagined_gain: float, settings: dict[str, Any]) -> tuple[float, float]:
    """The share of what is left that an attempt earns, and its standard error, starting from imagined goes that
    each gained ``imagined_gain``."""

    gains = [float(entry["credit_after"]) - float(entry["credit_before"]) for entry in working]
    left_before = [max(limit - float(entry["credit_before"]), 0.0) for entry in working]
    count = len(working)
    weights = [settings["rate_memory"] ** (count - 1 - index) for index in range(count)]
    imagined_weight = settings["imagined_goes"] * settings["rate_memory"] ** count
    squares = imagined_weight * limit * limit + math.fsum(w * left * left for w, left in zip(weights, left_before))
    products = imagined_weight * limit * imagined_gain + math.fsum(
        w * left * gain for w, left, gain in zip(weights, left_before, gains)
    )
    share = products / squares
    spread = imagined_weight * (imagined_gain - share * limit) ** 2 + math.fsum(
        w * (gain - share * left) ** 2 for w, left, gain in zip(weights, left_before, gains)
    )
    # The imagined goes count as observations, so the fit has some freedom even before any go is working.
    freedom = max(imagined_weight + math.fsum(weights) - 1.0, 1e-9)
    return share, math.sqrt(spread / freedom / squares)


def _share_working(goes: list[bool], settings: dict[str, Any]) -> float:
    """The weighted mean of 1 for an attempt and 0 for an idle go, recent goes weighing most."""

    total = len(goes)
    weights = [settings["acting_memory"] ** (total - 1 - index) for index in range(total)]
    imagined = settings["imagined_goes"] * settings["acting_memory"] ** total
    working = math.fsum(w for w, attempt in zip(weights, goes) if attempt)
    return (imagined + working) / (imagined + math.fsum(weights))


def _expected(
    observed: list[dict[str, Any]], way: str | None, limit: float, left_now: float, imagined_gain: float, settings: dict[str, Any]
) -> dict[str, Any]:
    """The formula over one way's attempts and the idle goes, from imagined attempts that each gained
    ``imagined_gain``; way None reads the idle goes with the imagined attempts alone."""

    # An idle go names no way, and with way None it is no attempt of anything: it is then read as the docstring
    # says, the idle goes with the imagined attempts alone, and not as an attempt that gained nothing. Work by hand
    # is fitted over its own goes as a way is over its attempts.
    def attempt(entry: dict[str, Any]) -> bool:
        if way == BY_HAND:
            return by_hand(entry["outcome"])
        return way is not None and way_of(entry["outcome"]) == way

    goes = [entry for entry in observed if entry["outcome"].get("choice") == IDLE or attempt(entry)]
    attempts = [entry for entry in goes if attempt(entry)]
    share, share_error = _share_earned(attempts, limit, imagined_gain, settings)
    acting = _share_working([attempt(entry) for entry in goes], settings)
    return {
        "expected_gain": acting * max(share, 0.0) * left_now,
        "upper": acting * max(share + settings["error_widths"] * share_error, 0.0) * left_now,
        "share_earned_per_use": share,
        "share_of_goes_working": acting,
    }


def _untried(observed: list[dict[str, Any]], limit: float, left_now: float, settings: dict[str, Any]) -> float:
    """What an open way with no attempts is still taken to hold: what every way starts from, worn down.

    Nothing has shown that such a way adds nothing, so it holds the share the imagined attempts earn. What wears
    that down is what shows that the root has nothing left that works: a go that chose to end, and an attempt of a
    way, not by hand, that added nothing. An attempt that added something wears nothing down: a root busy with what works has
    said nothing against what it has not come to yet.
    """

    # A go by hand that added nothing says nothing against a way never tried: the root's own commands not paying is
    # nothing that shows a child, say, would not.
    spent = [
        entry
        for entry in observed
        if entry["outcome"].get("choice") == IDLE
        or (
            way_of(entry["outcome"]) is not None
            and not by_hand(entry["outcome"])
            and float(entry["credit_after"]) <= float(entry["credit_before"])
        )
    ]
    share, share_error = _share_earned([], limit, settings["imagined_share"] * limit, settings)
    acting = _share_working([False] * len(spent), settings)
    return acting * max(share + settings["error_widths"] * share_error, 0.0) * left_now


def seconds_taken(outcomes: Sequence[Mapping[str, Any]]) -> dict[str, list[float]]:
    """For each way, the seconds each of its attempts took with the goes leading up to it, where both ends are known.

    A go ends when the next one starts, so an attempt's time runs from the start of the go after the observed go
    before it (the start of the run for the first) to the start of the go after it: a carried-out command is counted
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
        if not _attempt_or_end(outcome):
            continue
        way, start, finish = way_of(outcome), end(previous), end(index)
        if way is not None and start is not None and finish is not None:
            took[way].append(finish - start)
        previous = index
    return took


def _hand_seconds(record: list[dict[str, Any]]) -> list[float]:
    """The seconds each go by hand took, from its start to the start of the go after it, where both are known."""

    took = []
    for index, entry in enumerate(record[:-1]):
        start, end = _at(entry), _at(record[index + 1])
        if by_hand(entry["outcome"]) and start is not None and end is not None:
            took.append(end - start)
    return took


def _by_hand(record: list[dict[str, Any]], observed: list[dict[str, Any]], fitted: bool, settings: dict[str, Any], time_left: float | None) -> dict[str, Any]:
    """The root's work by its own hand: how many goes, how many added credit and what they added in all, and what the
    estimator expects one more to add, fitted as a way is, over its own goes and the end goes."""

    goes = [entry for entry in observed if by_hand(entry["outcome"])]
    gains = [float(entry["credit_after"]) - float(entry["credit_before"]) for entry in goes]
    took = _hand_seconds(record)
    seconds_per_use = math.fsum(took) / len(took) if took else None
    hand = {
        "uses": len(goes),
        "added_credit": sum(1 for gain in gains if gain > 0),
        "credit_added": math.fsum(gains),
        "seconds_per_use": seconds_per_use,
        "open": _open(None, seconds_per_use, time_left),
        "expected_gain": None,
        "upper": None,
    }
    if fitted and goes and hand["open"]:
        named = _named(record)
        limit = _credit_limit(list(named.get("measures", [])))
        left_now = max(limit - float(record[-1]["credit_after"]), 0.0)
        expected = _expected(observed, BY_HAND, limit, left_now, _imagined_gain(BY_HAND, named, limit, settings), settings)
        hand.update(expected_gain=expected["expected_gain"], upper=expected["upper"])
    return hand


def since_credit_rose(record: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """How long the root's credit has not risen, as of the last entry of ``record`` (a go begun, as the view's record
    has it): the registered goes after the last go that raised it, and the seconds from the end of that go (the start
    of the go after it), or from the run's start when no go has raised it."""

    rose = max((index for index, entry in enumerate(record) if float(entry["credit_after"]) > float(entry["credit_before"])), default=None)
    after = record[rose + 1 :] if rose is not None else record
    now = record[-1]["outcome"].get("at") if record else None
    since = 0.0 if rose is None else record[rose + 1]["outcome"].get("at") if rose + 1 < len(record) else None
    seconds = None if now is None or since is None else max(float(now) - float(since), 0.0)
    return {"goes": sum(1 for entry in after if registered(entry["outcome"])), "seconds": seconds}


def _uses_left(record: list[dict[str, Any]], limits: list[dict[str, Any]], truths: list[dict[str, Any]]) -> dict[str, float | None]:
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


def _time_left(record: list[dict[str, Any]], limits: list[dict[str, Any]]) -> float | None:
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


def _could_add(way: dict[str, Any], seconds: float | None, left_now: float) -> tuple[float, float]:
    """What a free way could still add in ``seconds``, and how many of its uses fit in them (one with no seconds named).

    Each use is expected to earn the same share of what is left as the next one, so its uses earn less and less and
    together never more than what is left: left_now * (1 - (1 - share) ** uses).
    """

    share = min(way["expected_gain"] / left_now, 1.0) if left_now > 0 else 0.0
    uses = 1.0 if seconds is None else seconds / way["seconds_per_use"]
    return left_now * (1.0 - (1.0 - share) ** uses), uses


def _costs(ways: dict[str, dict[str, Any]], time_left: float | None, left_now: float, time_allowed: float | None) -> None:
    """Fill each way's cost, in credit, of one more use, with its parts.

    While no free way has an expectation, nothing has yet shown that waiting adds less than everything, so what waiting
    could add is taken at its most: what is left to earn, in the share of the time allowed that is still to spare
    (all of it when no time is named). A run's first scarce uses, with all its time ahead, are then its dearest,
    and not free for want of an expectation.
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


def _ways(record: list[dict[str, Any]], observed: list[dict[str, Any]], fitted: bool, settings: dict[str, Any]) -> tuple[dict[str, dict[str, Any]], float | None, list[str]]:
    """Each way of learning with what it is expected to add and its cost, the time left, and the limits of uses that can still be spent."""

    named = _named(record)
    measures, limits, truths = list(named.get("measures", [])), list(named.get("limits") or []), list(named.get("truths") or [])
    limit = _credit_limit(measures)
    left_now = max(limit - float(record[-1]["credit_after"]), 0.0) if record else limit
    left = _uses_left(record, limits, truths)
    time_left = _time_left(record, limits)
    took = seconds_taken([entry["outcome"] for entry in record])
    spent_by_asking = sorted({truth["limit"] for truth in truths if truth.get("limit") in left})
    need, needs_it = refine_need([entry["outcome"] for entry in record])
    present = [way for way in WAYS if way != OBSERVED or truths or any(way_of(entry["outcome"]) == OBSERVED for entry in observed)]
    ways: dict[str, dict[str, Any]] = {}
    for name in present:
        scarce = name == OBSERVED and bool(spent_by_asking)
        known = [left[limit_name] for limit_name in spent_by_asking if left[limit_name] is not None] if scarce else []
        uses_left = min(known) if known else None
        seconds_per_use = math.fsum(took[name]) / len(took[name]) if took[name] else None
        uses = sum(way_of(entry["outcome"]) == name for entry in observed)
        # A scarce use left unused is worth nothing, so the scarce way stays open as long as any time is left.
        is_open = _open(uses_left, None if scarce else seconds_per_use, time_left)
        way: dict[str, Any] = {
            "uses": uses,
            "scarce": scarce,
            "uses_left": uses_left,
            "seconds_per_use": seconds_per_use,
            "open": is_open,
            "expected_gain": None,
            "upper": None,
            "share_earned_per_use": None,
            "share_of_goes_working": None,
            "cost": None,
            "cost_parts": None,
        }
        # The root's own estimate of a design, and what code works out a refine stands to gain, need no fit.
        if is_open and ((fitted and uses) or _estimated(name, named, need, settings)):
            way.update(_expected(observed, name, limit, left_now, _imagined_gain(name, named, limit, settings), settings))
            if name == REFINE:
                # What refines have earned, fitted from their own goes, times how much of it a built Episode still
                # stands to gain: nothing once each has been refined and has not run long past its last gain since.
                way.update(expected_gain=way["expected_gain"] * need, upper=way["upper"] * need, need=need, episode=needs_it)
        ways[name] = way
    time_allowed = next((float(limit["amount"]) for limit in limits if limit["unit"] == SECONDS and limit.get("amount")), None)
    _costs(ways, time_left, left_now, time_allowed)
    can_spend = [
        limit_name
        for limit_name, uses_left in left.items()
        if uses_left is not None and uses_left > 0 and (time_left is None or time_left > 0)
    ]
    return ways, time_left, can_spend


def fit(record: list[dict[str, Any]], settings: dict[str, Any]) -> dict[str, Any]:
    """Fit FORMULA to the registered goes of the root's record, each way and work by hand from its own goes, with the
    cost of a use of each."""

    observed = [entry for entry in record if registered(entry["outcome"])]
    fitted = len(observed) > FITTED_PARAMETERS
    ways, time_left, can_spend = _ways(record, observed, fitted, settings)
    shown = {
        "ways": ways,
        BY_HAND: _by_hand(record, observed, fitted, settings, time_left),
        "time_left": time_left,
        "scarce_left": can_spend,
        "observed_goes": len(observed),
    }
    if not fitted:
        return {"fitted": False, "expected_next_gain": None, "upper": None, **shown}
    named = _named(record)
    measures = list(named.get("measures", []))
    limit = _credit_limit(measures)
    left_now = max(limit - float(record[-1]["credit_after"]), 0.0)
    standing = [(way["expected_gain"] - (way["cost"] or 0.0), name) for name, way in ways.items() if way["expected_gain"] is not None]
    best = max(standing, key=lambda pair: pair[0])[1] if standing else None
    if best is not None:
        chosen = ways[best]
    elif not any(way["uses"] for way in ways.values()):
        chosen = _expected(observed, None, limit, left_now, _imagined_gain(None, named, limit, settings), settings)
    else:
        chosen = {"expected_gain": 0.0, "upper": 0.0, "share_earned_per_use": None, "share_of_goes_working": None}
    return {
        "fitted": True,
        "expected_next_gain": chosen["expected_gain"],
        "upper": chosen["upper"],
        "best_way": best,
        "share_earned_per_working_go": chosen["share_earned_per_use"],
        "share_of_goes_working": chosen["share_of_goes_working"],
        "left_to_earn": left_now,
        "limit": limit,
        "smallest_gain": _smallest_gain(measures, _counts(record)),
        "untried_upper": _untried(observed, limit, left_now, settings),
        **shown,
    }


def should_stop(fit_result: dict[str, Any], settings: dict[str, Any]) -> bool:
    """Stop when no open way's hopeful end, nor that of work by hand while it is open, reaches the smallest gain worth
    having; never while a scarce use can still be made. A built Episode that has run and stands unrefined keeps the
    "refine" line's hopeful end up until goes that chose to end wear it down."""

    if fit_result["scarce_left"]:
        return False
    worth_having = settings["stop_below_gains"] * min(fit_result["smallest_gain"], settings["coarsest_gain"] * fit_result["limit"])
    open_ways = [way for way in fit_result["ways"].values() if way["open"]]
    # An open way never tried has no expectation, and that does not show that it would add nothing: on a real task
    # the root was ended the moment its last scarce use was made, with every other way untried and its work
    # unfinished. Such a way holds what every way starts from, worn down by goes that chose to end and by attempts
    # that added nothing (``_untried``). "design" while it holds the root's own estimate, and "refine" while a built
    # Episode stands to gain from one, have an expectation of their own, and their uppers stand for them below.
    if any(way["expected_gain"] is None for way in open_ways) and not fit_result["untried_upper"] < worth_having:
        return False
    # Work by hand is weighed as one more open way: while what it is expected to add reaches the gain worth having,
    # the root is not stopped.
    hand = fit_result[BY_HAND]
    uppers = [way["upper"] for way in open_ways] + ([hand["upper"]] if hand["open"] else [])
    return all(upper < worth_having for upper in uppers if upper is not None)
