OFFERS = {
    "root": "the midpoint of the narrowest interval known to hold the square root",
    "interval": "the narrowest interval [low, high] known to hold the square root",
}


def final_to_parent(summary, asked):
    if not summary["takeable"]:
        why = f"{summary['number']} is negative"
        return {
            "found": {},
            "not_settled": {piece: why for piece in asked},
            "needs": [{"what": "a non-negative number", "why": "the root of a negative number is not real"}],
        }
    low, high = summary["interval"]
    pieces = {"root": (low + high) / 2, "interval": [low, high]}
    return {"found": {piece: pieces[piece] for piece in asked}, "not_settled": {}, "needs": []}
