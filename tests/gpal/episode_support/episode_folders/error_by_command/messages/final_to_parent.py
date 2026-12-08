OFFERS = {"lowest_error": "the lowest held-out error measured, as a row for the claim error"}


def final_to_parent(summary, asked):
    found, not_settled = {}, {}
    if "lowest_error" in asked:
        if summary["best"] is None:
            not_settled["lowest_error"] = "no measuring command printed an error"
        else:
            found["lowest_error"] = {"claim": "error", **summary["best"]}
    return {"found": found, "not_settled": not_settled, "needs": []}
