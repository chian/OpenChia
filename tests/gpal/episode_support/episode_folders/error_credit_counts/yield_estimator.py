"""A stop rule that reads the size of recent gains."""

import statistics

FORMULA = (
    "The gains are the rises of the credit held at its best, one per go that was an attempt. The expected next "
    "gain is the mean of the gains, the gain of a go weighted memory ** (its age in goes), with a gain of "
    "prior_gain hoped for before any go weighted prior_weight * memory ** (number of goes). The hopeful end, "
    "upper, is the larger of that and the last gain. A go is flat when upper is at or below the larger of "
    "result_size (one step of the measured result) and a tenth of the median of the last window gains; the "
    "rule stops after flat_goes flat goes in a row."
)
SETTINGS = {"memory": 0.3, "prior_gain": 0.05, "prior_weight": 2.0, "result_size": 0.0001, "window": 5, "flat_goes": 3}


def _hope(gains, settings):
    memory = settings["memory"]
    weighted = [(settings["prior_gain"], settings["prior_weight"] * memory ** len(gains))]
    weighted += [(gain, memory ** (len(gains) - 1 - age)) for age, gain in enumerate(gains)]
    expected = sum(gain * weight for gain, weight in weighted) / sum(weight for _, weight in weighted)
    return expected, max(expected, gains[-1])


def fit(record, settings):
    tried = [entry for entry in record if not entry["outcome"].get("nothing_done")]
    if not tried:
        return {"fitted": False, "expected_next_gain": None, "upper": None}
    held = [tried[0]["credit_before"]]
    for entry in tried:
        held.append(max(held[-1], entry["credit_after"]))
    gains = [after - before for before, after in zip(held, held[1:])]
    flat = 0
    for count in range(1, len(gains) + 1):
        expected, upper = _hope(gains[:count], settings)
        recent = gains[max(0, count - settings["window"]) : count]
        flat = flat + 1 if upper <= max(settings["result_size"], statistics.median(recent) / 10) else 0
    return {"fitted": True, "expected_next_gain": expected, "upper": upper, "flat_goes": flat}


def should_stop(fit_result, settings):
    return fit_result["flat_goes"] >= settings["flat_goes"]
