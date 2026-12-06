FORMULA = (
    "The expected next gain is the smaller of an exponentially weighted mean of the credit gains so far "
    "(weight on the newest gain set by SETTINGS['weight']) and the room left below the ceiling credit of one."
)
SETTINGS = {"weight": 0.5, "enough": 0.01}


def fit(record, settings):
    mean = None
    for entry in record:
        gain = entry["credit_after"] - entry["credit_before"]
        mean = gain if mean is None else settings["weight"] * gain + (1 - settings["weight"]) * mean
    if mean is None:
        return {"fitted": False, "expected_next_gain": None, "upper": None}
    room = 1.0 - record[-1]["credit_after"]
    return {"fitted": True, "expected_next_gain": max(0.0, min(mean, room)), "upper": 1.0}


def should_stop(fit_result, settings):
    return fit_result["expected_next_gain"] <= settings["enough"]
