OFFERS = {
    "share": "the share of the files that hold the word: the sheet of count_out_of, and the share as one number",
    "counted": "a line saying how many files hold the word out of how many",
    "lines_per_file": "how many lines each file has",
}


def final_to_parent(summary, asked):
    found, not_settled = {}, {}
    share, measure = summary["share"], summary["measure"]
    for piece in asked:
        if piece == "share" and share is not None and measure is not None:
            found["share"] = [
                {"measure": measure, "sheet": share["sheet"], "go": share["go"]},
                {"measure": measure, "value": share["value"], "go": share["go"]},
            ]
        elif piece == "counted" and summary["counted"] is not None:
            found["counted"] = summary["counted"]
        elif piece == "lines_per_file" and summary["lines_per_file"] is not None:
            found["lines_per_file"] = summary["lines_per_file"]
        else:
            not_settled[piece] = "no command has counted the files yet"
    if summary["lines_per_file"] is not None and "lines_per_file" not in found:
        found["lines_per_file"] = summary["lines_per_file"]
    return {"found": found, "not_settled": not_settled, "needs": []}
