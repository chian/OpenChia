"""Ready stop rules: a built Episode binds one in its ``yield_estimator.py`` instead of writing its own.

A built Episode holds its own copy of this module, copied from the library
(``function_library/yield_estimators/stop_rules.py``) into its support with the
modules it imports, and binds the rule from there
(``from .support.stop_rules import finite_target``); GPAL's own Episodes bind
it from GPAL's support, and the library's examples from the library.

Each ready rule is a function that takes the rule's numbers and gives back the
four things the runner needs of ``yield_estimator.py``: ``FORMULA``, ``SETTINGS``
(every number of the rule, so ``yield_estimator_settings.json`` can replace any
of them and the designing Episode's replay step can try others), ``fit(record, settings)`` and
``should_stop(fit_result, settings)``. A built Episode's whole file is::

    from .support.stop_rules import finite_target

    RULE = finite_target(target=1.0)
    FORMULA, SETTINGS, fit, should_stop = RULE.FORMULA, RULE.SETTINGS, RULE.fit, RULE.should_stop

There are three, one for each kind of job:

- ``finite_target``: credit runs toward a known most and the job is done there
  (pieces to settle, files to get through).
- ``bounded_quality``: a quality credit whose definition declares the most it
  can be (an accuracy of at most 1, a share of tests passed), which a run may
  never reach; the most limits what is expected of a go, never the credit.
- ``open_search``: credit without a declared limit (things found, with no count
  of how many there are).

The first two are the library's completion estimator
(``gpal.episodic_workflow.episode_support.completion.estimate_bounded_credit_yield``) on the
share of the declared most held: what the next go is expected to add is
limited by what is left, exactly zero at the most. The third is the library's
accumulation formula (``gpal.episodic_workflow.episode_support.accumulation``): the credit
gained over the time spent, with what was hoped of a go before any was seen
standing for one go.

One reading of the record serves all three:

- Credits are each entry's ``credit_before`` and ``credit_after``, and time is
  each entry's ``"seconds"``, which the runner puts there. Nothing is read that
  a task must remember to write into its outcome, so any task's goes give a
  known fit. A replay hands each go's seconds as its run recorded them. A go
  whose seconds are not known (a record written before goes were timed) takes
  the mean of the observed goes whose seconds are; when none is known, every go is
  taken to last the same, as ``settings_replay.measure`` counts a record
  without times.
- Every go is an observation. A go that did nothing (the convention is the
  one ``docs/openchia/episode_folder.md`` states: its outcome holds
  ``"nothing_done"`` with a true value) is a go that added nothing: it counts
  as a zero, its seconds too, however it came to nothing.
- Time is the same in every rule: a go counts for the real time it took, in
  typical goes, the median seconds of the observed goes, as the root weighs its
  ways of working. A long go that adds nothing weighs as the typical goes its
  time would have held. ``open_search`` counts each go as its seconds over the
  typical go's. The completion estimator takes one mark per observation, so the
  first two hand it a go of k typical goes (k its seconds over the typical go's,
  rounded, and at least 1) as k marks spread evenly over its real time: its own
  change of credit at its end and nothing on the k - 1 before. A go shorter
  than the typical go counts as one, at its real time. The estimator then reads
  time in the mean span of one mark (``MEAN_SPAN``), never the span of the
  first.
- A fall of credit: the first two observe it as the signed change it is, which
  reopens the distance left; ``open_search`` holds the most credit held so far
  (``accumulation_curve``), so credit earned back is no new gain and its goes
  still count as time spent.
- A declared most is a promise about the credit. A credit below 0 or above the
  most the rule was declared with is refused with ValueError, in words, as the
  library's estimator refuses it: one of the two is wrong, and a run stops
  there. A credit off by floating-point rounding (a billionth of the most) is
  read as the edge it was meant to reach.

``credit_past_most`` is a prebuilt test of a folder's scripted goes for that
violation, before any real run; ``declared_most`` and ``bound_rule`` say what a
folder's stop rule declares and which ready rule its file binds. The same
record gives the same fit every time; nothing is kept between calls.
"""

from __future__ import annotations

import ast
import math
import statistics
from fractions import Fraction
from typing import Any, Callable, Mapping, NamedTuple, Sequence

from gpal.episodic_workflow.episode_support.accumulation import accumulation_curve
from gpal.episodic_workflow.episode_support.completion import (
    MEAN_SPAN,
    PROGRESS_TIME_VERSION,
    STATUS_NORMAL,
    YieldParameters,
    estimate_bounded_credit_yield,
    predicted_gain_upper_bound,
)

__all__ = [
    "MODULE",
    "NOTHING_DONE",
    "ROUNDING",
    "RULES",
    "StopRule",
    "bound_rule",
    "bounded_quality",
    "credit_past_most",
    "declared_most",
    "finite_target",
    "observations",
    "open_search",
    "spans",
]

# Where a built Episode imports the ready rules from.
MODULE = "gpal.episodic_workflow.episode_support.stop_rules"
# The same module as the library holds it, and as a copy in an Episode's own support is imported relatively.
LIBRARY_MODULE, SUPPORT_MODULE = "function_library.yield_estimators.stop_rules", "support.stop_rules"


def _imports_the_rules(node: ast.ImportFrom) -> bool:
    """Whether an import is of this module: GPAL's, the library's, or a copy in the Episode's own support."""
    return (node.level == 0 and node.module in (MODULE, LIBRARY_MODULE)) or (node.level >= 1 and node.module == SUPPORT_MODULE)
# The key of an outcome that says nothing could happen on the go.
NOTHING_DONE = "nothing_done"
# How far, as a share of the most, a credit may lie outside 0 to the most and still be read as the edge: twenty
# parts of 0.05 add up to 1.0000000000000002, which is rounding and no credit above the most. It is the tolerance the
# user's forecast estimator gives a share of a max potential (FRACTION_TOLERANCE in yield_control).
ROUNDING = 1e-9
# The names a rule's SETTINGS may declare its most under.
MOST_NAMES = ("target", "most")
# Every receipt is of this one record, so its run, Episode and boot are named the same in each.
_SAME_CLOCK = "stop_rules_record"


class StopRule(NamedTuple):
    """The four things the runner needs of ``yield_estimator.py``."""

    FORMULA: str
    SETTINGS: dict[str, float]
    fit: Callable[[list[dict[str, Any]], dict[str, Any]], dict[str, Any]]
    should_stop: Callable[[dict[str, Any], dict[str, Any]], bool]


def _number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _required(rule: str, name: str, value: Any, *, above: float | None = None, below: float | None = None, at_least: float | None = None) -> float:
    """``value`` as a float, or ValueError in words when it is not a number in its range."""

    if not _number(value):
        raise ValueError(f"{rule}: {name} must be a finite number, got {value!r}")
    number = float(value)
    if above is not None and not number > above:
        raise ValueError(f"{rule}: {name} must be above {above:g}, got {number:g}")
    if below is not None and not number < below:
        raise ValueError(f"{rule}: {name} must be below {below:g}, got {number:g}")
    if at_least is not None and not number >= at_least:
        raise ValueError(f"{rule}: {name} must be at least {at_least:g}, got {number:g}")
    return number


# -- the one reading of the record ---------------------------------------------------------------------------------


def observations(record: Sequence[Mapping[str, Any]]) -> list[Mapping[str, Any]]:
    """The goes of the record, in order: every go is an observation. A go that did nothing (its outcome holds
    ``"nothing_done"``: an answer that could not be used, a request refused, a step that could not be made) is a go
    that added nothing, and its time counts like any other's. However a go comes to nothing, it is a zero."""

    return list(record)


# Added to every ready rule's FORMULA: when real time is read at all.
_TIME_ONLY_WITH_A_LIMIT = (
    " Real time is read only when time_limit_seconds is set, which is when the task names a time limit: a run with "
    "time to spend weighs what a go cost of it. With time_limit_seconds None, the task has no time limit, the seconds "
    "of a go are not read, and every observation counts as one go: a go that took long is then no sign that nothing "
    "more will come."
)


def _as_timed(observed: Sequence[Mapping[str, Any]], settings: Mapping[str, Any]) -> list[Mapping[str, Any]]:
    """``observed`` as the rule reads it: with each go's seconds when the rule was given a time limit, and with the
    seconds left out when it was not, so that every go counts as one go."""

    if settings.get("time_limit_seconds") is not None:
        return list(observed)
    return [{key: value for key, value in entry.items() if key != "seconds"} for entry in observed]


def _limit(rule: str, value: Any) -> float | None:
    return None if value is None else _required(rule, "time_limit_seconds", value, above=0.0)


def _credits(observed: Sequence[Mapping[str, Any]]) -> list[float]:
    """The credit before the first observed go, then the credit after each."""

    return [float(observed[0]["credit_before"]), *(float(entry["credit_after"]) for entry in observed)]


def spans(observed: Sequence[Mapping[str, Any]]) -> tuple[list[float], float, list[float]]:
    """How long each observed go took, the typical go's length, and how many typical goes each go counts as.

    A go's length is its ``"seconds"`` where that is a number of 0 or more; else the mean of those that are; and 1
    for every go when none is. The typical go is the median length. A go counts as its length over the typical go's,
    and every go as 1 when the typical go took no time.
    """

    known = [float(entry["seconds"]) for entry in observed if _number(entry.get("seconds")) and entry["seconds"] >= 0]
    fill = math.fsum(known) / len(known) if known else 1.0
    lengths = [
        float(entry["seconds"]) if _number(entry.get("seconds")) and entry["seconds"] >= 0 else fill
        for entry in observed
    ]
    typical = statistics.median(lengths)
    counts = [length / typical for length in lengths] if typical > 0 else [1.0] * len(lengths)
    return lengths, typical, counts


# -- the completion rules: finite_target and bounded_quality ---------------------------------------------------------


def _shares(credits: Sequence[float], top: float, rule: str, name: str) -> list[Fraction]:
    """Each credit as an exact share of the declared most; ValueError, in words, for one outside 0 to the most by more
    than rounding."""

    shares = []
    for place, credit in enumerate(credits):
        share = Fraction(credit) / Fraction(top)
        if share < 0 or share > 1:
            if -ROUNDING <= share < 0:
                share = Fraction(0)
            elif 1 < share <= 1 + ROUNDING:
                share = Fraction(1)
            else:
                where = "before the first go observed" if place == 0 else f"after observed go {place}"
                raise ValueError(
                    f"{rule}: the credit {credit!r} {where} is outside 0 to {name} {top!r}, the most this stop rule "
                    f"was declared with. Either the credit is wrong (credit.py gives more than the most it can be) or "
                    f"the declared {name} is wrong (it must be the most the credit can be); the rule refuses it."
                )
        shares.append(share)
    return shares


def _marks(shares: Sequence[Fraction]) -> list[float]:
    """Each observation's signed change of the share held, as floats whose running sum from ``shares[0]`` the
    estimator takes: never below 0, never above 1, and exactly 1 where the share is 1. A go that left the share where
    it stood changed it by exactly 0, and what rounding left over is carried to the next real change."""

    initial = float(shares[0])
    marks: list[float] = []
    exact = Fraction(initial)
    before = shares[0]
    for share in shares[1:]:
        if share == before:
            marks.append(0.0)
            continue
        before = share
        mark = float(share - exact)
        # fsum rounds the exact sum once; a rounding that leaves the range, or misses 1 where the share is 1, is put
        # right one float step at a time.
        for _ in range(64):
            total = math.fsum((initial, *marks, mark))
            if total > 1.0 or (share == 1 and total < 1.0):
                mark = math.nextafter(mark, -math.inf if total > 1.0 else math.inf)
            elif total < 0.0:
                mark = math.nextafter(mark, math.inf)
            else:
                break
        marks.append(mark)
        exact += Fraction(mark)
    return marks


def _in_time(marks: Sequence[float], lengths: Sequence[float], counts: Sequence[float]) -> tuple[list[float], list[float]]:
    """The marks the estimator is handed and the time each ends at: a go of k typical goes (rounded, at least 1) as k
    marks spread evenly over its real time, its own mark at its end and 0 on the k - 1 before."""

    handed, ends, now = [], [], 0.0
    for mark, length, count in zip(marks, lengths, counts):
        pieces = max(1, math.floor(count + 0.5))
        for piece in range(1, pieces + 1):
            handed.append(mark if piece == pieces else 0.0)
            ends.append(now + length * piece / pieces)
        now += length
    return handed, ends


def _receipts(ends: Sequence[float]) -> list[dict[str, Any]]:
    """The progress-time receipt of each mark, as the completion estimator reads them: the run starts at 0 and each
    receipt stands at its time, in whole nanoseconds, at least 1 and never before the one before it."""

    observed, previous = [], 1
    for end in ends:
        previous = max(previous, round(end * 1e9))
        observed.append(previous)
    reference = observed[0]
    return [
        {
            "version": PROGRESS_TIME_VERSION,
            "status": "available",
            "point_kind": "progress_receipt",
            "run_id": _SAME_CLOCK,
            "episode_id": _SAME_CLOCK,
            "boot_id": _SAME_CLOCK,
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
            return str(reason)
    return None


def _completion_fit(rule: str, name: str) -> Callable[[list[dict[str, Any]], dict[str, Any]], dict[str, Any]]:
    """The fit of a completion rule whose declared most is ``settings[name]``."""

    def fit(record: list[dict[str, Any]], settings: dict[str, Any]) -> dict[str, Any]:
        top = float(settings[name])
        observed = _as_timed(observations(record), settings)
        if not observed:
            return {"fitted": False, "expected_next_gain": None, "upper": None, "observations": 0, "stop": False}
        shares = _shares(_credits(observed), top, rule, name)
        lengths, typical, counts = spans(observed)
        marks, ends = _in_time(_marks(shares), lengths, counts)
        state = estimate_bounded_credit_yield(
            marks,
            YieldParameters(settings["uncertainty_alpha"], MEAN_SPAN),
            contexts=[{"progress_time": receipt} for receipt in _receipts(ends)],
            initial_credit=float(shares[0]),
            maximum_credit=1.0,
        )
        band = state.expected_next_gain
        known = band.status_code == STATUS_NORMAL
        return {
            "fitted": known,
            "expected_next_gain": band.value * top if known else None,
            "upper": band.upper * top if known else None,
            "left": float((1 - shares[-1]) * Fraction(top)),
            "observations": len(observed),
            "marks": len(marks),
            "typical_go_seconds": typical,
            "why_not_known": None if known else _why_not_known(state.diagnostics),
            "stop": known and predicted_gain_upper_bound(band, settings["continuation_cost"]).stop,
        }

    return fit


def _stop_as_fitted(fit_result: dict[str, Any], settings: dict[str, Any]) -> bool:
    return bool(fit_result["stop"])


_COMPLETION_READING = (
    "Every go is an observation: a go whose outcome says nothing_done is a go that added nothing, and its "
    "seconds count. s is the credit as a share of {name}: s0 = credit_before of the first "
    "observation / {name}, then credit_after / {name} after each. A credit below 0 or above {name} (by more than a "
    "billionth, which is rounding) is refused: the rule raises, saying the credit and {name}, one of which is wrong. "
    "Time: each observation's seconds (a go whose seconds are not known takes the mean of those that are, every go "
    "the same when none is); the typical go is the median; an observation counts as k = its seconds / the typical "
    "go's, rounded, at least 1, and is handed to the estimator as k marks spread evenly over its real time, its "
    "signed change of s at its end and 0 on the k - 1 before, so a long go that adds nothing weighs as the typical "
    "goes its time would have held. The library's completion estimator "
    "(gpal.episodic_workflow.episode_support.completion.estimate_bounded_credit_yield, initial credit s0, most 1, time read in the "
    "mean span of one mark) fits a declining rate of gain against that time to the whole history and forecasts the "
    "next go's change of s as a band at the certainty uncertainty_alpha sets (its 1 - uncertainty_alpha band), "
    "limited by what is left, 1 - s, and exactly 0 at s = 1. expected_next_gain and upper are that band's value and "
    "upper bound times {name}, in credit. Fitted once there is an observation and the band is known. Stop when the "
    "band's upper bound, as a share of {name}, is at or below continuation_cost."
)

FINITE_TARGET_FORMULA = (
    "A job with a finite target: it is done when the credit reaches target. " + _COMPLETION_READING.format(name="target")
)
BOUNDED_QUALITY_FORMULA = (
    "A quality credit whose definition declares the most it can be, most, which a run may never reach: the most "
    "limits what a go is expected to add, never the credit, so a score that stands still short of it is stopped all "
    "the same once more is unlikely. " + _COMPLETION_READING.format(name="most")
)


def finite_target(target: float = 1.0, continuation_cost: float = 0.01, uncertainty_alpha: float = 0.05, time_limit_seconds: float | None = None) -> StopRule:
    """The ready stop rule for a job with a finite target: ``target`` is the most the credit can be.

    ``continuation_cost`` is the smallest share of the target worth one more go: the run ends when even the upper
    bound of what the next go is expected to add, as a share of the target, is at or below it. ``uncertainty_alpha``
    sets the certainty of that band (its 1 - uncertainty_alpha band). ``time_limit_seconds`` is the task's time
    limit when it names one: only then is a go weighed by the real time it took; with None every go counts as one
    go. Raises ValueError, in words, for a number out of its range.
    """

    settings = {
        "target": _required("finite_target", "target", target, above=0.0),
        "continuation_cost": _required("finite_target", "continuation_cost", continuation_cost, at_least=0.0),
        "uncertainty_alpha": _required("finite_target", "uncertainty_alpha", uncertainty_alpha, above=0.0, below=1.0),
        "time_limit_seconds": _limit("finite_target", time_limit_seconds),
    }
    return StopRule(FINITE_TARGET_FORMULA + _TIME_ONLY_WITH_A_LIMIT, settings, _completion_fit("finite_target", "target"), _stop_as_fitted)


def bounded_quality(most: float, continuation_cost: float = 0.005, uncertainty_alpha: float = 0.05, time_limit_seconds: float | None = None) -> StopRule:
    """The ready stop rule for a quality credit that runs from 0 to ``most``, a most a run may never reach.

    ``continuation_cost`` is the smallest share of the most worth one more go; ``uncertainty_alpha`` sets the
    certainty of the band. ``time_limit_seconds`` is the task's time limit when it names one: only then is a go
    weighed by the real time it took; with None every go counts as one go. Raises ValueError, in words, for a number
    out of its range.
    """

    settings = {
        "most": _required("bounded_quality", "most", most, above=0.0),
        "continuation_cost": _required("bounded_quality", "continuation_cost", continuation_cost, at_least=0.0),
        "uncertainty_alpha": _required("bounded_quality", "uncertainty_alpha", uncertainty_alpha, above=0.0, below=1.0),
        "time_limit_seconds": _limit("bounded_quality", time_limit_seconds),
    }
    return StopRule(BOUNDED_QUALITY_FORMULA + _TIME_ONLY_WITH_A_LIMIT, settings, _completion_fit("bounded_quality", "most"), _stop_as_fitted)


# -- open_search -------------------------------------------------------------------------------------------------


OPEN_SEARCH_FORMULA = (
    "An open search, credit without a declared limit: the library's accumulation formula "
    "(gpal.episodic_workflow.episode_support.accumulation), each go counted for the real time it took. Every go is an "
    "observation: a go whose outcome says nothing_done is a go that added nothing, and its seconds count. The "
    "credit runs from credit_before of the first observation through credit_after of each; gained is the most it has "
    "held, less where it started (the library's accumulation_curve: a fall is held at its best, credit earned back "
    "is no new gain, and its goes still count as time spent). Each observation counts as w_i = its seconds / the "
    "typical go's, the median (a go whose seconds are not known takes the mean of those that are, and every go "
    "counts as 1 when none is known or the typical go took no time), so a long go that adds nothing weighs as the "
    "typical goes its time would have held. expected_next_gain = (initial_expectation + gained) / (1 + w_1 + ... + "
    "w_n): initial_expectation, what one go is hoped to add before any is seen, stands for one typical go. upper = "
    "expected_next_gain. Fitted from the first observation; with none, not fitted. Stop when expected_next_gain < "
    "score_resolution, the smallest gain worth one more go. With every go the same length this is the library's "
    "accumulation_yield."
)


def open_search(initial_expectation: float = 1.0, score_resolution: float = 0.035, time_limit_seconds: float | None = None) -> StopRule:
    """The ready stop rule for an open search, credit without a declared limit.

    ``initial_expectation`` is what one go is hoped to add before any go is seen, in the credit's own units;
    ``score_resolution`` is the smallest gain worth one more go, in the same units. With nothing gained the run ends
    once the goes made pass about ``initial_expectation / score_resolution - 1``. ``time_limit_seconds`` is the
    task's time limit when it names one: only then is a go weighed by the real time it took (the count above is then
    in typical goes of time spent); with None every go counts as one go. Raises ValueError, in words, for a number
    out of its range.
    """

    settings = {
        "initial_expectation": _required("open_search", "initial_expectation", initial_expectation, above=0.0),
        "score_resolution": _required("open_search", "score_resolution", score_resolution, above=0.0),
        "time_limit_seconds": _limit("open_search", time_limit_seconds),
    }

    def fit(record: list[dict[str, Any]], settings: dict[str, Any]) -> dict[str, Any]:
        observed = _as_timed(observations(record), settings)
        if not observed:
            return {"fitted": False, "expected_next_gain": None, "upper": None, "observations": 0}
        held = accumulation_curve(_credits(observed))
        gained = held[-1] - held[0]
        _, typical, counts = spans(observed)
        exposure = 1.0 + math.fsum(counts)
        expected = (settings["initial_expectation"] + gained) / exposure
        return {
            "fitted": True,
            "expected_next_gain": expected,
            "upper": expected,
            "gained": gained,
            "typical_go_seconds": typical,
            "goes_counted": exposure - 1.0,
            "observations": len(observed),
        }

    def should_stop(fit_result: dict[str, Any], settings: dict[str, Any]) -> bool:
        return bool(fit_result["expected_next_gain"] < settings["score_resolution"])

    return StopRule(OPEN_SEARCH_FORMULA + _TIME_ONLY_WITH_A_LIMIT, settings, fit, should_stop)


RULES: dict[str, Callable[..., StopRule]] = {
    "finite_target": finite_target,
    "bounded_quality": bounded_quality,
    "open_search": open_search,
}
# What a rule whose numbers cannot be read from a file's text is built with: only its FORMULA and the names of its
# SETTINGS are read from it then, and those do not depend on the numbers.
_STAND_IN = {"bounded_quality": {"most": 1.0}}


# -- what a folder's stop rule binds and declares --------------------------------------------------------------------


def _constants(tree: ast.Module) -> dict[str, Any]:
    """The names the top of a file binds to a constant, the last binding of each."""

    found: dict[str, Any] = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            try:
                found[node.targets[0].id] = ast.literal_eval(node.value)
            except (ValueError, SyntaxError, TypeError):
                found.pop(node.targets[0].id, None)
    return found


def _value(node: ast.AST, constants: Mapping[str, Any]) -> Any:
    if isinstance(node, ast.Name) and node.id in constants:
        return constants[node.id]
    return ast.literal_eval(node)


def bound_rule(text: Any) -> tuple[str, StopRule, str] | None:
    """The ready rule a ``yield_estimator.py`` binds, read from its text: ``(its name, the rule, the line that imports
    it)``, or None when the text imports no rule from this module (GPAL's, the library's or the Episode's own copy). The rule is built with the numbers the file gives
    it where they are constants; where they are not, with the rule's own (its FORMULA and the names of its SETTINGS
    are the same whatever the numbers)."""

    try:
        tree = ast.parse(text) if isinstance(text, str) else None
    except SyntaxError:
        return None
    if tree is None:
        return None
    imported: dict[str, tuple[str, int]] = {}
    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and _imports_the_rules(node):
            for alias in node.names:
                if alias.name in RULES:
                    imported[alias.asname or alias.name] = (alias.name, node.lineno)
    if not imported:
        return None
    lines = text.splitlines()
    constants = _constants(tree)
    calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in imported]
    name, line = imported[calls[0].func.id] if calls else next(iter(imported.values()))
    try:
        if not calls:
            raise ValueError("not called")
        call = calls[0]
        rule = RULES[name](*(_value(arg, constants) for arg in call.args), **{kw.arg: _value(kw.value, constants) for kw in call.keywords if kw.arg})
    except (ValueError, TypeError, SyntaxError):
        rule = RULES[name](**_STAND_IN.get(name, {}))
    return name, rule, lines[line - 1].strip()


def declared_most(settings: Any) -> tuple[str, float] | None:
    """The most a stop rule's settings declare the credit can be, ``(its name, the number)``: SETTINGS' ``target`` or
    ``most``; None when they declare neither."""

    if not isinstance(settings, Mapping):
        return None
    for name in MOST_NAMES:
        if _number(settings.get(name)) and settings[name] > 0:
            return name, float(settings[name])
    return None


def credit_past_most(goes: Sequence[Mapping[str, Any]], settings: Any) -> dict[str, Any]:
    """Whether the credit of a folder's goes stays within the most its stop rule declares.

    ``goes`` are entries with ``"go"``, ``"credit_before"`` and ``"credit_after"`` (a folder's scripted goes, its
    credit read by its own credit.py), ``settings`` what its stop rule is given. Returns ``{"declared": the most, or
    None when the settings declare none, "share": 1.0 when every credit is within 0 to the most (rounding allowed),
    0.0 when one is not, None when nothing is declared, "first": {"go", "credit"} of the first credit outside, or
    None, "said": the finding in words, or None, "lines": what was seen, in lines}``.
    """

    declared = declared_most(settings)
    if declared is None:
        return {"declared": None, "share": None, "first": None, "said": None, "lines": []}
    name, most = declared
    first = None
    for entry in goes:
        for when, key in (("before", "credit_before"), ("after", "credit_after")):
            credit = entry.get(key)
            if _number(credit) and not -ROUNDING * most <= credit <= most * (1 + ROUNDING):
                first = {"go": entry.get("go"), "credit": float(credit), "when": when}
                break
        if first is not None:
            break
    if first is None:
        return {"declared": most, "share": 1.0, "first": None, "said": None, "lines": []}
    where = f"Scripted go {first['go']}" if first["when"] == "after" else f"Before scripted go {first['go']}"
    above = first["credit"] > most
    lines = [
        f"{where}: your credit was {first['credit']:g}. Your stop rule declares a {name} of {most:g}.",
        f"In a real run the stop rule refuses a credit {'above its ' + name if above else 'below 0'}, and the run fails there.",
    ]
    said = (
        f"credit.py gave {first['credit']:g} {'after' if first['when'] == 'after' else 'before'} scripted go "
        f"{first['go']}, outside 0 to the {name} of {most:g} the stop rule declares: either the credit can pass what "
        f"the rule was told is its most, or the {name} given to the rule is not the most the credit can be."
    )
    return {"declared": most, "share": 0.0, "first": first, "said": said, "lines": lines}
