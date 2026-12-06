from numeric_control_library.accumulation import accumulation_curve, accumulation_yield

FORMULA = (
    "The library's accumulation curve fitted to the credit record: accumulation_yield on the credit held after "
    "each go, expecting initial_expectation rows of a go before any go is seen. It expects of the next go what "
    "the curve gives, and stops when that is below score_resolution, one row, or when the credit has reached "
    "max_score, every undamaged row there is."
)
SETTINGS = {"initial_expectation": 40.0, "score_resolution": 1.0, "max_score": 240.0}


def fit(record, settings):
    held = accumulation_curve([record[0]["credit_before"], *(entry["credit_after"] for entry in record)])
    report = accumulation_yield(
        held,
        initial_expectation=settings["initial_expectation"],
        max_score=settings["max_score"],
        score_resolution=settings["score_resolution"],
    )
    return {
        "fitted": True,
        "expected_next_gain": report.yield_expectation,
        "upper": max(settings["max_score"] - report.score, 0.0),
        "should_yield": report.should_yield,
    }


def should_stop(fit_result, settings):
    return fit_result["should_yield"]
