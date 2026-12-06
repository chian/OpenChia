OFFERS = {
    "containing": "the files found to contain the word",
    "not_containing": "the files found not to contain the word",
}


def final_to_parent(summary, asked):
    found, not_settled = {}, {}
    pieces = {
        "containing": [file for file, contains in summary["settled"].items() if contains],
        "not_containing": [file for file, contains in summary["settled"].items() if not contains],
    }
    for piece in asked:
        if summary["left"]:
            not_settled[piece] = f"{len(summary['left'])} files were not looked at: {', '.join(summary['left'])}"
        else:
            found[piece] = pieces[piece]
    return {"found": found, "not_settled": not_settled, "needs": []}
