"""When this Episode has had enough goes: the library's estimator for a job with a finite target.

The credit runs from 0 to 1 and 1 is the target, so what the next go is expected to add is limited by what is left
and is exactly zero at the target. A go that did nothing is left out. Every other go is observed with the rise of
credit it made and the time it ended, so a quick look weighs as the short time it took, not as a failed try.
"""

from fractions import Fraction

from numeric_control_library.completion import (
    PROGRESS_TIME_VERSION,
    STATUS_NORMAL,
    CompletionYieldEstimator,
    predicted_gain_upper_bound,
)

FORMULA = (
    "The library's completion estimator, with the credit before the first go as its start and TARGET, the most "
    "the credit can be, as its target. Each go that did something is observed with the rise of credit it made and "
    "the seconds from the start of the first go to its own end. The estimator fits a declining rate of gain "
    "against that time and forecasts the next go's gain as a band (expected_next_gain, upper) at the certainty "
    "uncertainty_alpha sets, limited by what is left to the target and zero at it. Stop when the band is known and "
    "upper is at or below continuation_cost. With no go that did something, or no times, it is not fitted."
)
SETTINGS = {
    # The smallest rise of credit worth one more go.
    "continuation_cost": 0.05,
    # The band is the estimator's 1 - uncertainty_alpha band.
    "uncertainty_alpha": 0.05,
}
TARGET = 1.0
CLOCK = "this_record"


def _receipts(record, done):
    """The time of each go that did something, as the estimator reads times; None when a go holds none."""
    times = [record[0]["outcome"].get("started"), *(entry["outcome"].get("ended") for entry in done)]
    if not done or not all(isinstance(value, (int, float)) for value in times):
        return None
    observed, last = [], 1
    for ended in times[1:]:
        last = max(last, round((ended - times[0]) * 1e9))  # whole nanoseconds, never before the go before
        observed.append(last)
    return [
        {"version": PROGRESS_TIME_VERSION, "status": "available", "point_kind": "progress_receipt", "run_id": CLOCK,
         "episode_id": CLOCK, "boot_id": CLOCK, "origin_monotonic_ns": 0, "observed_monotonic_ns": at,
         "reference_observation_monotonic_ns": observed[0], "reference_elapsed_seconds": observed[0] / 1e9,
         "elapsed_seconds": at / 1e9}
        for at in observed
    ]


def fit(record, settings):
    done = [entry for entry in record if not entry["outcome"].get("nothing_done")]
    start = record[0]["credit_before"]
    estimator = CompletionYieldEstimator(start, TARGET, {"uncertainty_alpha": settings["uncertainty_alpha"]})
    held = Fraction(start)
    for entry, receipt in zip(done, _receipts(record, done) or [None] * len(done)):
        # The rise is taken against the exact sum so far, so the sums the estimator makes are the credits themselves.
        rise = float(Fraction(entry["credit_after"]) - held)
        held += Fraction(rise)
        estimator.observe(rise, context=None if receipt is None else {"progress_time": receipt})
    band = estimator.state().expected_next_gain
    known = bool(done) and band.status_code == STATUS_NORMAL
    return {
        "fitted": known,
        "expected_next_gain": band.value if known else None,
        "upper": band.upper if known else None,
        "stop": known and predicted_gain_upper_bound(band, settings["continuation_cost"]).stop,
    }


def should_stop(fit_result, settings):
    return fit_result["stop"]
