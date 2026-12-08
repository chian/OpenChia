"""Statistical tests an Episode can choose, each with its own grader and its own sheet. Each takes numbers a command
of the run printed, as printed, and returns its sheet {"test", "measured", "value", "lower", "upper", "level",
"measured_by", "missing", "parameters", "assumptions"}, which a report gives unchanged as {"measure", "sheet", "go"};
a measurement that is not a finite number, or a level not between 0 and 1, raises ValueError.

A test's grader knows that one test. It takes the test's own measurements,
numbers a command of the run printed, and fills that test's sheet: what was
measured with its denominators, the value the test gives, the uncertainty of
that value as this test measures it, and what is missing, with nothing made
up. Uncertainty is measured in a different way by each test (the spread of
scores over splits is not the range of a count out of a number tried), so no
one rule reads every test's output: each test has its own grader, and a
scoring sheet combines the graders' sheets afterwards.

Which test fits, on what, and when is the choice of the Episode that knows the
situation. Nothing here runs unasked.

Each test also owns how its sheet becomes certainty: a number from 0 to 1 that
says how sure the sheet's value is, the same in meaning whatever test gave it,
so that a scoring sheet can combine pieces of different tests alike. A test's
interpretation takes that test's own sheet and the scale of the quantity it is
read for (for a measure, the way from its value with no work to its target) and
gives {"certainty", "certainty_how": one sentence saying how it was reached}.
Scores over splits and a count out of a number tried each reach it from their
own range in their own way; a single measurement has nothing to measure its
uncertainty from, so it states its own low certainty, which SETTINGS names, and
neither other test is ever less certain than one measurement. A scoring sheet
reads only the certainty, never a test's range.

A result that comes out differently each time it is measured (a model trained
with another random seed, a stochastic simulation run again) has two tests,
because two questions can be asked of the same runs and they have different
answers. ``average_of_repeats`` is what the procedure gives on average: its
range is of that average and closes in as runs are added, which fits a measure
about the procedure. ``one_more_run`` is what one further run is expected to
give: its range is of a single run and does not close in, it settles at the
spread of the runs, which fits a measure about one thing made once, such as the
single model that will be handed in; read through the average, that measure
would look surer than it is. Both differ from ``scores_over_splits`` in what
they take for granted, not in the arithmetic of the average: hold-out parts of
one data set share the cases a model was fitted on, so scores over them are
not independent, while each run here has randomness of its own. Each sheet's
``measured`` holds both ranges, so whoever reads one sees the other beside it.

Every sheet holds the same parts, so that whatever combines sheets can read
any of them:

  test          the test's name
  measured      the measurements it was given, and what it worked out from them
  value         the value the test gives; None when there is nothing to give one from
  lower, upper  the ends of the range the value is expected to lie in; None when
                this test has nothing to measure its uncertainty from
  level         the share of cases that range is meant to hold (0.95 is 19 in 20);
                None when there is no range
  measured_by   in words, how this test measures its uncertainty
  missing       in words, what could not be said; a sheet with any is partial
  parameters    the settings the calculation used, each of which can be changed
                and the sheet worked out again from ``measured``
  assumptions   in words, what the calculation takes for granted

One sheet of each test, as the graders fill them:

``scores_over_splits([0.41, 0.38, 0.44, 0.40, 0.43])``::

  {'test': 'scores_over_splits',
   'measured': {'scores': [0.41, 0.38, 0.44, 0.4, 0.43],
                'count': 5,
                'spread': 0.02387467277262664,
                'standard_error': 0.010677078252031309,
                'degrees_of_freedom': 4,
                'quantile': 2.776445105197794},
   'value': 0.41200000000000003,
   'lower': 0.38235567834933387,
   'upper': 0.4416443216506662,
   'level': 0.95,
   'measured_by': 'the standard error of the mean of the scores (their sample standard deviation, with one less than '
                  "the number of scores as divisor, over the square root of the number of scores), times Student's t "
                  'quantile at (1 + level) / 2 with one less than the number of scores as its degrees of freedom',
   'missing': [],
   'parameters': {'level': 0.95},
   'assumptions': ['every score is of the same model by the same rule, each on a different hold-out part',
                   'the scores are taken as drawn independently from one normal distribution around the true mean; '
                   'with few scores that are skewed or hold an outlier, the range holds the mean less often than the '
                   'level says',
                   'splits that share cases agree more than independent ones would, so the range is on the narrow '
                   'side',
                   'a hold-out part unlike the data the judge uses gives a mean that is off by more than this range '
                   'says']}

``count_out_of(6, 20)``::

  {'test': 'count_out_of',
   'measured': {'count': 6, 'tried': 20, 'share': 0.3},
   'value': 0.3,
   'lower': 0.1454772448676043,
   'upper': 0.5189728183535234,
   'level': 0.95,
   'measured_by': 'the Wilson score range for a share, from the count and the number tried, at the level',
   'missing': [],
   'parameters': {'level': 0.95},
   'assumptions': ['every try is taken as alike and independent of the others']}

``single_measurement(0.4)``::

  {'test': 'single_measurement',
   'measured': {'value': 0.4},
   'value': 0.4,
   'lower': None,
   'upper': None,
   'level': None,
   'measured_by': 'not measured by this test',
   'missing': ['one measurement: there is nothing to measure its uncertainty from; a repeat, or a test built to give '
               'a range, would'],
   'parameters': {},
   'assumptions': []}

``average_of_repeats([0.21, 0.19, 0.22, 0.20, 0.23])`` gives value 0.21 with
lower 0.1904 and upper 0.2296, the range of the procedure's average;
``one_more_run`` of the same runs gives value 0.21 with lower 0.1619 and upper
0.2581, the range of one further run.
"""

from __future__ import annotations

import functools
import math
import statistics
from typing import Any, Callable, NamedTuple, Sequence

SETTINGS = {
    # The certainty of one measurement taken once, which has nothing to measure its uncertainty from; no test that
    # measured more is less certain than this.
    "single_measurement_certainty": 0.5,
}


def _number(value: Any, what: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{what} must be a finite number, got {value!r}")
    return float(value)


def _whole(value: Any, what: str) -> int:
    # A program that parsed "6 20" may hand over 6.0 and 20.0; those are the whole numbers 6 and 20.
    whole = int(value) if isinstance(value, float) and value.is_integer() else value
    if isinstance(whole, bool) or not isinstance(whole, int) or whole < 0:
        raise ValueError(f"{what} must be a whole number, 0 or more, got {value!r}")
    return whole


def _level(value: Any) -> float:
    level = _number(value, "level")
    if not 0.0 < level < 1.0:
        raise ValueError(f"level is the share of cases the range is meant to hold, between 0 and 1, got {value!r}")
    return level


def _incomplete_beta(x: float, y: float, a: float, b: float) -> float:
    """The regularised incomplete beta function I_x(a, b), with ``y`` = 1 - x given apart so that neither end loses
    precision. Evaluated by its continued fraction (modified Lentz), on the side of the symmetry
    I_x(a, b) = 1 - I_y(b, a) where the fraction converges fast."""

    if x == 0.0:
        return 0.0
    if y == 0.0:
        return 1.0
    if x > (a + 1.0) / (a + b + 2.0):
        return 1.0 - _incomplete_beta(y, x, b, a)
    front = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(y)) / a
    tiny = 1e-300
    c = 1.0
    d = 1.0 - (a + b) * x / (a + 1.0)
    d = 1.0 / (d if abs(d) > tiny else tiny)
    fraction = d
    for m in range(1, 1_000_000):
        even = m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m))
        odd = -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))
        for term in (even, odd):
            d = 1.0 + term * d
            d = 1.0 / (d if abs(d) > tiny else tiny)
            c = 1.0 + term / c
            c = c if abs(c) > tiny else tiny
            step = c * d
            fraction *= step
        if abs(step - 1.0) < 1e-15:
            return front * fraction
    raise ArithmeticError(f"the incomplete beta fraction did not settle for x={x}, a={a}, b={b}")


@functools.lru_cache(maxsize=1024)
def _t_quantile(degrees_of_freedom: int, level: float) -> float:
    """The t > 0 with P(|T| <= t) = level for Student's t with these degrees of freedom: its quantile at
    (1 + level) / 2. Found by bisection between a bracket, down to the last bit a double holds.

    P(|T| <= t) is I_{t^2/(v+t^2)}(1/2, v/2) and P(|T| > t) is I_{v/(v+t^2)}(v/2, 1/2); a level up to one half is
    matched on the first and a higher one on the second, so that a level near 0 or near 1 keeps its precision."""

    v = float(degrees_of_freedom)

    def short(t: float) -> bool:
        t2 = t * t
        if level <= 0.5:
            return _incomplete_beta(t2 / (v + t2), v / (v + t2), 0.5, v / 2.0) < level
        return _incomplete_beta(v / (v + t2), t2 / (v + t2), v / 2.0, 0.5) > 1.0 - level

    low, high = 0.0, 1.0
    while short(high):
        low, high = high, high * 2.0
    while True:
        middle = (low + high) / 2.0
        if not low < middle < high:
            return high
        if short(middle):
            low = middle
        else:
            high = middle


def _sheet(test: str, measured: dict, value, ends, level, measured_by: str, missing: list, parameters: dict, assumptions: list) -> dict:
    lower, upper = ends if ends is not None else (None, None)
    return {
        "test": test,
        "measured": measured,
        "value": value,
        "lower": lower,
        "upper": upper,
        "level": level if ends is not None else None,
        "measured_by": measured_by,
        "missing": missing,
        "parameters": parameters,
        "assumptions": assumptions,
    }


def scores_over_splits(scores: Sequence[float], level: float = 0.95) -> dict:
    """The sheet of one model scored on several different hold-out splits, ``scores`` one for each split: "value",
    the mean score; "lower" and "upper", the range the mean is expected to lie in at ``level``, from the spread of
    the scores (None, with "missing" saying why, for fewer than two). For example
    ``scores_over_splits([0.41, 0.38, 0.44, 0.40, 0.43])`` gives a sheet with
    ``{"value": 0.412, "lower": 0.3824, "upper": 0.4416, "level": 0.95}``.

    ``scores`` are the scores the splits gave, one for each split, all by the same scoring rule. The uncertainty is
    the standard error of their mean times Student's t quantile at (1 + ``level``) / 2 with one less than the number
    of scores as degrees of freedom, so that the range holds the true mean in ``level`` of cases however few the
    scores are (when they are normal and independent).

    The sheet's keys: test, measured, value, lower, upper, level, measured_by, missing, parameters, assumptions.
    ``measured`` holds scores and count, and with two scores or more also spread, standard_error,
    degrees_of_freedom and quantile. ``value`` is the mean, None when no score was given. ``lower``, ``upper`` and
    ``level`` are None when fewer than two scores were given, and ``missing`` then says why; scores that are all
    the same give lower == upper == the mean, with nothing missing.
    """

    given = [_number(score, "a score") for score in scores]
    level = _level(level)
    parameters = {"level": level}
    measured_by = (
        "the standard error of the mean of the scores (their sample standard deviation, with one less than the number "
        "of scores as divisor, over the square root of the number of scores), times Student's t quantile at "
        "(1 + level) / 2 with one less than the number of scores as its degrees of freedom"
    )
    assumptions = [
        "every score is of the same model by the same rule, each on a different hold-out part",
        "the scores are taken as drawn independently from one normal distribution around the true mean; with few "
        "scores that are skewed or hold an outlier, the range holds the mean less often than the level says",
        "splits that share cases agree more than independent ones would, so the range is on the narrow side",
        "a hold-out part unlike the data the judge uses gives a mean that is off by more than this range says",
    ]
    if not given:
        return _sheet("scores_over_splits", {"scores": [], "count": 0}, None, None, level, measured_by, ["no score was given"], parameters, assumptions)
    mean = statistics.fmean(given)
    if len(given) < 2:
        missing = ["one score: there is no spread to measure its uncertainty from; score more splits"]
        return _sheet("scores_over_splits", {"scores": given, "count": 1}, mean, None, level, measured_by, missing, parameters, assumptions)
    spread = statistics.stdev(given)
    if spread == 0.0:
        assumptions.append(
            "every score is the same, so the range has no size; different splits rarely give exactly the same score, "
            "so this usually means the splits were not different (the same part scored again) or the score is too "
            "coarse to move, and then the true uncertainty is larger than this range says"
        )
    degrees_of_freedom = len(given) - 1
    quantile = _t_quantile(degrees_of_freedom, level)
    standard_error = spread / math.sqrt(len(given))
    reach = quantile * standard_error
    measured = {
        "scores": given,
        "count": len(given),
        "spread": spread,
        "standard_error": standard_error,
        "degrees_of_freedom": degrees_of_freedom,
        "quantile": quantile,
    }
    return _sheet("scores_over_splits", measured, mean, (mean - reach, mean + reach), level, measured_by, [], parameters, assumptions)


def count_out_of(count: int, tried: int, level: float = 0.95) -> dict:
    """The sheet of ``count`` out of ``tried`` (files that pass among files run): "value", the share; "lower" and
    "upper", the range the true share is expected to lie in at ``level`` (None when nothing was tried). A count over
    the number tried raises ValueError. For example ``count_out_of(6, 20)`` gives a sheet with
    ``{"value": 0.3, "lower": 0.1455, "upper": 0.519, "level": 0.95}``.

    ``count`` and ``tried`` are whole numbers, 0 or more, with ``count`` no more than ``tried``; a float that is a
    whole number (6.0) is taken as that number, and any other float, a negative or a boolean is refused. The
    uncertainty is the Wilson score range for a share, at ``level``; it always lies within 0 and 1.

    The sheet's keys: test, measured, value, lower, upper, level, measured_by, missing, parameters, assumptions.
    ``measured`` holds count and tried, and share when anything was tried. ``value`` is the share; it, ``lower``,
    ``upper`` and ``level`` are None when nothing was tried, and ``missing`` then says so.
    """

    count, tried, level = _whole(count, "count"), _whole(tried, "tried"), _level(level)
    if count > tried:
        raise ValueError(f"count {count} is more than the number tried, {tried}")
    parameters = {"level": level}
    measured_by = "the Wilson score range for a share, from the count and the number tried, at the level"
    assumptions = ["every try is taken as alike and independent of the others"]
    if tried == 0:
        return _sheet("count_out_of", {"count": 0, "tried": 0}, None, None, level, measured_by, ["nothing was tried"], parameters, assumptions)
    share = count / tried
    z = statistics.NormalDist().inv_cdf((1.0 + level) / 2.0)
    centre = (share + z * z / (2 * tried)) / (1 + z * z / tried)
    reach = z * math.sqrt(share * (1 - share) / tried + z * z / (4 * tried * tried)) / (1 + z * z / tried)
    # The Wilson range always holds the share, and reaches 0 or 1 exactly at no hits or all; this keeps it so when the
    # arithmetic rounds (centre - reach is 1e-17, not 0, for no hits in 2).
    ends = (min(max(centre - reach, 0.0), share), max(min(centre + reach, 1.0), share))
    return _sheet("count_out_of", {"count": count, "tried": tried, "share": share}, share, ends, level, measured_by, [], parameters, assumptions)


def single_measurement(value: float) -> dict:
    """The sheet of one measurement taken once: "value", ``value``; "lower", "upper" and "level" None, since one
    number has nothing to measure its uncertainty from ("missing" says so). For example ``single_measurement(0.4)``
    gives a sheet with ``{"value": 0.4, "lower": None, "upper": None, "level": None}``.

    The sheet's keys: test, measured, value, lower, upper, level, measured_by, missing, parameters, assumptions.
    ``measured`` holds value. ``lower``, ``upper`` and ``level`` are always None, and ``missing`` always says why.
    """

    measured = _number(value, "the measurement")
    missing = ["one measurement: there is nothing to measure its uncertainty from; a repeat, or a test built to give a range, would"]
    return _sheet("single_measurement", {"value": measured}, measured, None, None, "not measured by this test", missing, {}, [])


ALIKE = (
    "every value is the same quantity measured by the same procedure, each from a fresh run of it; a value from a "
    "run made differently (other data, other settings) does not belong among them"
)
INDEPENDENT = (
    "the runs are independent of each other: each used randomness of its own (a different seed), and none was "
    "chosen, repeated or dropped for what it gave; the best of several runs reported as if it were any run makes "
    "the result look better and surer than it is"
)
NORMAL = (
    "the values are taken as drawn from one normal distribution; with few values that are skewed or hold an outlier, "
    "the range holds what it is of less often than the level says"
)
ALL_THE_SAME = (
    "every value is the same, so the range has no size; a procedure with randomness rarely gives exactly the same "
    "number twice, so this usually means the runs did not differ (the same seed was used again) or the number is too "
    "coarse to move, and then the true uncertainty is larger than this range says"
)


def _repeats(values: Sequence[float], level: float) -> dict:
    """What both tests work out from the same repeats: the values, how many, their mean, and with two or more their
    spread, the range of the average and the range of one further run."""

    given = [_number(value, "a value") for value in values]
    level = _level(level)
    found: dict = {"values": given, "count": len(given), "level": level}
    if not given:
        return found
    found["mean"] = statistics.fmean(given)
    found["least"], found["greatest"] = min(given), max(given)
    if len(given) < 2:
        return found
    spread = statistics.stdev(given)
    degrees_of_freedom = len(given) - 1
    quantile = _t_quantile(degrees_of_freedom, level)
    standard_error = spread / math.sqrt(len(given))
    reach_of_average = quantile * standard_error
    # One further run differs from the mean of these by its own draw and by how far this mean is off: the two add.
    reach_of_one_run = quantile * spread * math.sqrt(1.0 + 1.0 / len(given))
    found.update(
        spread=spread,
        standard_error=standard_error,
        degrees_of_freedom=degrees_of_freedom,
        quantile=quantile,
        range_of_average=(found["mean"] - reach_of_average, found["mean"] + reach_of_average),
        range_of_one_run=(found["mean"] - reach_of_one_run, found["mean"] + reach_of_one_run),
    )
    return found


def _filled(test: str, found: dict, which: str, measured_by: str, assumptions: list[str], too_few: str) -> dict:
    """The sheet of ``test`` from what ``_repeats`` found, with the range named ``which`` as the sheet's own."""

    parameters = {"level": found["level"]}
    assumptions = list(assumptions)
    measured = {key: found[key] for key in ("values", "count")}
    if not found["count"]:
        return _sheet(test, measured, None, None, found["level"], measured_by, ["no value was given"], parameters, assumptions)
    measured.update(least=found["least"], greatest=found["greatest"])
    if found["count"] < 2:
        return _sheet(test, measured, found["mean"], None, found["level"], measured_by, [too_few], parameters, assumptions)
    if found["spread"] == 0.0:
        assumptions.append(ALL_THE_SAME)
    measured.update(
        spread=found["spread"],
        standard_error=found["standard_error"],
        degrees_of_freedom=found["degrees_of_freedom"],
        quantile=found["quantile"],
        range_of_average=list(found["range_of_average"]),
        range_of_one_run=list(found["range_of_one_run"]),
    )
    return _sheet(test, measured, found["mean"], found[which], found["level"], measured_by, [], parameters, assumptions)


def average_of_repeats(values: Sequence[float], level: float = 0.95) -> dict:
    """The sheet of a procedure's average result, from ``values``, one for each independent run: "value", their
    mean; "lower" and "upper", the range the procedure's true average is expected to lie in at ``level``, which closes
    in as runs are added (None for fewer than two). For example
    ``average_of_repeats([0.21, 0.19, 0.22, 0.20, 0.23])`` gives a sheet with
    ``{"value": 0.21, "lower": 0.1904, "upper": 0.2296, "level": 0.95}``.

    ``values`` are what the runs gave, one for each run, each run with randomness of its own. The uncertainty is the
    standard error of their mean times Student's t quantile at (1 + ``level``) / 2 with one less than the number of
    values as degrees of freedom, so the range holds the true average in ``level`` of cases however few the runs are
    (when they are normal and independent). It closes in as runs are added.

    The range is of the average over many runs. What one further run gives can fall well outside it: for a measure
    about a single run, ``one_more_run`` is the test.

    The sheet's keys: test, measured, value, lower, upper, level, measured_by, missing, parameters, assumptions.
    ``measured`` holds values and count, with any value also least and greatest, and with two or more also spread,
    standard_error, degrees_of_freedom, quantile, range_of_average and range_of_one_run. ``value`` is the mean, None
    when no value was given. ``lower``, ``upper`` and ``level`` are None with fewer than two values, and ``missing``
    then says why; values that are all the same give lower == upper == the mean, and an assumption says what that
    usually means.
    """

    measured_by = (
        "the standard error of the mean of the values (their sample standard deviation, with one less than the number "
        "of values as divisor, over the square root of the number of values), times Student's t quantile at "
        "(1 + level) / 2 with one less than the number of values as its degrees of freedom"
    )
    assumptions = [
        ALIKE,
        INDEPENDENT,
        NORMAL,
        "the range is of the procedure's average over many runs, not of what any one run gives; one run can fall "
        "well outside it, and one_more_run gives the range of a single run",
    ]
    too_few = "one run: there is no spread to measure its uncertainty from; run the procedure again with other randomness"
    return _filled("average_of_repeats", _repeats(values, level), "range_of_average", measured_by, assumptions, too_few)


def one_more_run(values: Sequence[float], level: float = 0.95) -> dict:
    """The sheet of what one further run of a procedure is expected to give, from ``values``, one for each
    independent run: "value", their mean; "lower" and "upper", the range one more run is expected to fall in at
    ``level``, which does not close in as runs are added (None for fewer than two). For example
    ``one_more_run([0.21, 0.19, 0.22, 0.20, 0.23])`` gives a sheet with
    ``{"value": 0.21, "lower": 0.1619, "upper": 0.2581, "level": 0.95}``.

    ``values`` are what the runs gave, one for each run, each run with randomness of its own. The uncertainty is the
    spread of the values (their sample standard deviation) times the square root of (1 + 1 over the number of
    values), times Student's t quantile at (1 + ``level``) / 2 with one less than the number of values as degrees of
    freedom: the further run differs from this mean by its own draw and by how far this mean is from the true
    average, and the two add. So the range holds one more run in ``level`` of cases (when the runs are normal and
    independent). It does not close in as runs are added; it settles at the spread of the runs.

    This is the test for a measure about one thing made once, such as the single model that will be handed in. The
    range of the procedure's average is narrower and is ``average_of_repeats``.

    The sheet's keys and ``measured`` are those of ``average_of_repeats``; ``lower`` and ``upper`` are here the
    range of one further run.
    """

    measured_by = (
        "the spread of the values (their sample standard deviation, with one less than the number of values as "
        "divisor) times the square root of (1 + 1 over the number of values), times Student's t quantile at "
        "(1 + level) / 2 with one less than the number of values as its degrees of freedom"
    )
    assumptions = [
        ALIKE,
        INDEPENDENT,
        NORMAL,
        "the further run is taken as one more draw from the same distribution as these runs: made the same way, with "
        "randomness of its own",
        "the range is of a single run, so it does not close in as runs are added; average_of_repeats gives the range "
        "of the procedure's average",
    ]
    too_few = "one run: there is no spread to say how far another run would be from it; run the procedure again with other randomness"
    return _filled("one_more_run", _repeats(values, level), "range_of_one_run", measured_by, assumptions, too_few)


def _range_share(sheet: dict, scale: float) -> float | None:
    """The size of a sheet's range as a share of ``scale``; None when the sheet has no range."""

    if sheet.get("lower") is None or sheet.get("upper") is None:
        return None
    size = abs(float(sheet["upper"]) - float(sheet["lower"]))
    if scale == 0.0:
        return 0.0 if size == 0.0 else math.inf
    return size / abs(float(scale))


def _size(scale: float) -> str:
    """The size of a measure's scale as it is said in words: the way from its value without work to its target is
    signed (it runs downward for a measure where lower is better), and its size is what a range is a share of."""

    return f"{abs(float(scale)):.6g}"


def _no_less_than_one_measurement(share: float | None) -> float:
    least = SETTINGS["single_measurement_certainty"]
    return least if share is None else min(max(1.0 - share, least), 1.0)


def certainty_of_scores_over_splits(sheet: dict, scale: float) -> dict:
    """How certain the mean of scores over splits is: 1 less the range the mean is expected to lie in, as a share of
    ``scale``, never below the certainty of one measurement."""

    share = _range_share(sheet, scale)
    return {
        "certainty": _no_less_than_one_measurement(share),
        "certainty_how": (
            "1 less the range the mean of the scores is expected to lie in, from how far the scores differ, as a "
            f"share of the scale {_size(scale)}, never below what one measurement gives"
            if share is not None
            else "the scores gave no range, so as certain as one measurement"
        ),
    }


def certainty_of_count_out_of(sheet: dict, scale: float) -> dict:
    """How certain a share counted out of a number tried is: 1 less its Wilson range as a share of ``scale``, never
    below the certainty of one measurement."""

    share = _range_share(sheet, scale)
    return {
        "certainty": _no_less_than_one_measurement(share),
        "certainty_how": (
            f"1 less the Wilson range of the share, from the count and the number tried, as a share of the scale {_size(scale)}, "
            "never below what one measurement gives"
            if share is not None
            else "the count gave no range, so as certain as one measurement"
        ),
    }


def certainty_of_single_measurement(sheet: dict, scale: float) -> dict:
    """How certain one measurement is: the low certainty SETTINGS names, since it has nothing to measure its
    uncertainty from."""

    return {
        "certainty": SETTINGS["single_measurement_certainty"],
        "certainty_how": "one measurement has nothing to measure its uncertainty from, so it states the low certainty the settings name",
    }


def certainty_of_average_of_repeats(sheet: dict, scale: float) -> dict:
    """How certain a procedure's average is: 1 less the range that average is expected to lie in, as a share of
    ``scale``, never below the certainty of one measurement."""

    share = _range_share(sheet, scale)
    return {
        "certainty": _no_less_than_one_measurement(share),
        "certainty_how": (
            "1 less the range the procedure's average is expected to lie in, from how far its runs differ and how many "
            f"there are, as a share of the scale {_size(scale)}, never below what one measurement gives"
            if share is not None
            else "the runs gave no range, so as certain as one measurement"
        ),
    }


def certainty_of_one_more_run(sheet: dict, scale: float) -> dict:
    """How certain it is what one further run gives: 1 less the range one more run is expected to fall in, as a share
    of ``scale``, never below the certainty of one measurement."""

    share = _range_share(sheet, scale)
    return {
        "certainty": _no_less_than_one_measurement(share),
        "certainty_how": (
            "1 less the range one further run is expected to fall in, from how far the runs differ, as a share of the "
            f"scale {_size(scale)}, never below what one measurement gives"
            if share is not None
            else "the runs gave no range, so as certain as one measurement"
        ),
    }


class Test(NamedTuple):
    """A statistical test: its grader, the names of the measurements the grader takes in order, and its own
    interpretation of its sheet as certainty."""

    grader: Callable[..., dict]
    measures: tuple[str, ...]
    certainty: Callable[[dict, float], dict]


# Each test by name, with its grader, the names of the measurements its grader takes, in order, and its own
# interpretation of its sheet as certainty.
TESTS: dict[str, Test] = {
    "scores_over_splits": Test(scores_over_splits, ("scores",), certainty_of_scores_over_splits),
    "count_out_of": Test(count_out_of, ("count", "tried"), certainty_of_count_out_of),
    "single_measurement": Test(single_measurement, ("value",), certainty_of_single_measurement),
    "average_of_repeats": Test(average_of_repeats, ("values",), certainty_of_average_of_repeats),
    "one_more_run": Test(one_more_run, ("values",), certainty_of_one_more_run),
}


def certainty(sheet: dict, scale: float) -> dict:
    """How certain a sheet of one of TESTS is, read for a quantity of ``scale``, as that sheet's own test says."""

    return TESTS[sheet["test"]].certainty(sheet, scale)
