FORMULA = (
    "The expected gain of the next go is a weighted mean of the gains so far, the gain of a go weighted "
    "memory ** (its age in goes), together with an imagined first gain prior_gain weighted "
    "prior_weight * memory ** (number of goes), so the hope held before any go fades as evidence comes. "
    "upper is that mean plus the weighted spread of the gains about it."
)
SETTINGS = {"memory": 0.5, "prior_gain": 1.0, "prior_weight": 2.0, "worth": 0.2}


def fit(record, settings):
    memory = settings["memory"]
    gains = [(settings["prior_gain"], settings["prior_weight"] * memory ** len(record))]
    gains += [
        (entry["credit_after"] - entry["credit_before"], memory ** (len(record) - 1 - index))
        for index, entry in enumerate(record)
    ]
    total = sum(weight for _, weight in gains)
    if total <= 0:
        return {"fitted": False, "expected_next_gain": None, "upper": None}
    mean = sum(gain * weight for gain, weight in gains) / total
    spread = (sum(weight * (gain - mean) ** 2 for gain, weight in gains) / total) ** 0.5
    return {"fitted": True, "expected_next_gain": mean, "upper": mean + spread}


def should_stop(fit_result, settings):
    return fit_result["expected_next_gain"] < settings["worth"]
