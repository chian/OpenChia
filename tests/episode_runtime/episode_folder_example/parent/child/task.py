async def go(summary, tools, children):
    """Halve the interval known to hold the root, or say the number cannot be taken."""
    number = summary["number"]
    if not summary["takeable"]:
        return {"nothing_done": True, "reason": f"{number} is negative"}
    low, high = summary["interval"]
    middle = (low + high) / 2
    if middle * middle > number:
        high = middle
    else:
        low = middle
    return {"interval": [low, high]}
