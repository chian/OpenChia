MEANING = "How much of the starting interval has been ruled out as not holding the root; nothing while the number cannot be taken."


def credit(summary):
    if not summary["takeable"]:
        return 0.0
    low, high = summary["interval"]
    return 1.0 - (high - low) / summary["starting_width"]
