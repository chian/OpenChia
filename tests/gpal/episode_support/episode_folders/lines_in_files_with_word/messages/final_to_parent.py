OFFERS = {
    "lines": "the number of lines in the files that contain the word",
    "share": (
        "the share of the given files that hold the word, as a row for the parent's measure holding the sheet of "
        "count_out_of: {measure, sheet, go}"
    ),
}


def _lines(summary):
    if summary["lines"] is not None:
        return summary["lines"], None
    if summary["taken"] is not None and summary["taken"]["not_settled"]:
        return None, "which files contain the word was not settled: " + "; ".join(summary["taken"]["not_settled"].values())
    return None, "; ".join(summary["remarks"]) or "the lines were never counted"


def _share(summary):
    if summary["measure"] is None:
        return None, "no measure was given to report the share for"
    if summary["share"] is None:
        return None, "the share of the files that hold the word was never counted"
    return {"measure": summary["measure"], "sheet": summary["share"]["sheet"], "go": summary["share"]["go"]}, None


def final_to_parent(summary, asked):
    found, not_settled = {}, {}
    for piece in asked:
        value, why = {"lines": _lines, "share": _share}[piece](summary)
        if why is None:
            found[piece] = value
        else:
            not_settled[piece] = why
    return {"found": found, "not_settled": not_settled, "needs": []}
