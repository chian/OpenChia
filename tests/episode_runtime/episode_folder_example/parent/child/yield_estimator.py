FORMULA = (
    "Credit gains shrink geometrically, gain_k = g * r**k. The ratio r is fitted from the last two gains "
    "(the prior ratio when the earlier one is zero); the expected next gain is the last gain times r, and the "
    "upper bound is the credit now plus the rest of the geometric series."
)
SETTINGS = {"enough": 1e-4, "prior_ratio": 0.5, "largest_ratio": 0.9}


def fit(record, settings):
    gains = [entry["credit_after"] - entry["credit_before"] for entry in record]
    if len(gains) < 2:
        return {"fitted": False, "expected_next_gain": None, "upper": None}
    earlier, last = gains[-2], gains[-1]
    credit = record[-1]["credit_after"]
    if last <= 0:
        return {"fitted": True, "expected_next_gain": 0.0, "upper": credit}
    ratio = settings["prior_ratio"] if earlier <= 0 else min(last / earlier, settings["largest_ratio"])
    expected = last * ratio
    return {"fitted": True, "expected_next_gain": expected, "upper": credit + expected / (1 - ratio)}


def should_stop(fit_result, settings):
    return fit_result["expected_next_gain"] < settings["enough"]
