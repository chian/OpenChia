OFFERS = {
    "undamaged_rows": "how many undamaged rows clean.csv holds, as the measuring command printed it, with the go "
    "that printed it",
}


def final_to_parent(summary, asked):
    found, not_settled, needs = {}, {}, []
    for piece in asked:
        if summary["undamaged_rows"] is None:
            not_settled[piece] = "the measuring command printed no count of undamaged rows in any go"
        else:
            found[piece] = {"claim": piece, "value": summary["undamaged_rows"], "go": summary["measured_in_go"]}
    if not_settled:
        needs.append({"what": "a measuring command that prints undamaged_rows and a count", "why": "none was printed"})
    return {"found": found, "not_settled": not_settled, "needs": needs}
