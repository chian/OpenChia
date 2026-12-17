OFFERS = {
    "root": "the square root the child settled",
    "sent": "the numbers sent to the child, one per commission",
}


def final_to_parent(summary, asked):
    found, not_settled = {}, {}
    for piece in asked:
        if piece == "sent":
            found[piece] = summary["sent"]
        elif summary["root"] is not None:
            found[piece] = summary["root"]
        else:
            not_settled[piece] = (summary["taken"] or {}).get("why_not") or "the child has not reported a root"
    return {"found": found, "not_settled": not_settled, "needs": []}
