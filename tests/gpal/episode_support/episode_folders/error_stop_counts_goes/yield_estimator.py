"""An expectation halved every go, whatever was gained."""

FORMULA = "expected_next_gain = initial_expectation * 0.5 ** goes; stop when it is below score_resolution."
SETTINGS = {"initial_expectation": 0.5, "score_resolution": 0.1}


def fit(record, settings):
    expected = settings["initial_expectation"] * 0.5 ** len(record)
    return {"fitted": True, "expected_next_gain": expected, "upper": expected}


def should_stop(fit_result, settings):
    return fit_result["expected_next_gain"] < settings["score_resolution"]
