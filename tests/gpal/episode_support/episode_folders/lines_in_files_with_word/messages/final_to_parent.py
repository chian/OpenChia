OFFERS = {"lines": "the number of lines in the files that contain the word"}


def final_to_parent(summary, asked):
    found, not_settled = {}, {}
    for piece in asked:
        if summary["lines"] is not None:
            found[piece] = summary["lines"]
        elif summary["taken"] is not None and summary["taken"]["not_settled"]:
            not_settled[piece] = "which files contain the word was not settled: " + "; ".join(
                summary["taken"]["not_settled"].values()
            )
        else:
            not_settled[piece] = "; ".join(summary["remarks"]) or "the lines were never counted"
    return {"found": found, "not_settled": not_settled, "needs": []}
