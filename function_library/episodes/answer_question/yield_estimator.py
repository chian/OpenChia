"""When another commission is not worth it: the library's ready rule for a quality credit at most 1, here how many of
the answer's points the report handed in writes citing a finding and how that report is judged; and no stop while a
report written and never handed in could still add more than a go is worth.

Every report is handed in and judged by code, on the go after the one that wrote it, so credit follows the report,
the first one included, and the ready rule, which sees only credit, sees each gain as it is made. Between the go
that writes a report and the go that hands it in, though, the gain of that report is not yet in credit: a stop there
would leave the answer file without it. After each go, the fit rebuilds the run's state from the record's outcomes
(each holding what its commissioned children brought back) with this folder's own internal summary and credit, and
works out what handing in the report as it stands could add at most, when it was never handed in: its points as
written, with the stand-in judge's half at its most, less credit now. That gain is one go away and made by code, so
it holds the run only while it is worth more than a go."""

from .credit import credit
from .messages.internal_summary import internal_summary
from function_library.yield_estimators.stop_rules import bounded_quality

# most: the most the credit can be, 1 (half for the points handed in, which never reach 1, half the judge's share).
# continuation_cost: the smallest share of the most worth one more go, 0.016, a tuned setting. A smaller cost lets a
# run go on long after its answer has stopped getting better; a larger one ends a run on its first answer, before the
# better one it would have reached. In the credit's own terms, a
# point fully shown and handed in adds half of what is left of the points' half (0.25 for the first, then 0.125, ...):
# 0.016 lies just above a fifth point (0.0156), so a run goes on while one more of the first four points may still
# come, and, for the judge's half, while one more question answered yes may come of about thirty (0.5 / 31).
# uncertainty_alpha: 0.05, the forecast's 95% band, so a stop is made when even a gain at the top of that band is
# below the cost.
RULE = bounded_quality(most=1.0, continuation_cost=0.016, uncertainty_alpha=0.05)
SETTINGS = dict(RULE.SETTINGS)
should_stop = RULE.should_stop
FORMULA = RULE.FORMULA + (
    " Then, worked out by code after each go from every go's outcome with what its children brought back: u = the "
    "most handing in the report as it stands could add, when it was never handed in (the credit with that report's "
    "points as written and the stand-in judge's score at its most, 1, less credit now; 0 when below 0, when no report "
    "is written or when that report was handed in already, whatever came of it). The next go hands it in by code. "
    "When fitted, upper is at least u, and the stop is the ready rule's test with u at or below continuation_cost as a "
    "share of most too. With u 0 the ready rule stops as it would alone."
)

# The summary copies what the run was given and reads none of it to say what is held.
_GIVEN = dict.fromkeys(("settle", "for", "statement", "question", "answer_file", "file_said", "passed"))


def unhanded(record):
    """u after the last go of ``record``: the most handing in the report as it stands could add, at least 0; 0 when
    no report is written or the report as it stands was handed in already."""
    summary = internal_summary(_GIVEN, [entry["outcome"] for entry in record])
    if summary["report_text"] is None or summary["report_text"] in summary["tried"]:
        return 0.0
    return max(0.0, credit(dict(summary, handed_in=summary["sections"], judged={"value": 1.0})) - credit(summary))


def fit(record, settings):
    result = RULE.fit(record, settings)
    waiting = unhanded(record)
    result.update(unhanded_could_add=waiting)
    if result["fitted"]:
        most, cost = float(settings["most"]), float(settings["continuation_cost"])
        result["upper"] = max(result["upper"], waiting)
        result["stop"] = result["stop"] and waiting <= cost * most
    return result
