"""A view too long for the model service to take at once, read in windows in turn.

Nothing of the view is cut away: it is cut in two, and each part in two again, once for each time the service refused
it whole (``depth`` cuts), and the windows are shown in turn. Each window is cut at the line break nearest its middle,
else at its middle; a window of one character is not cut. A window is found by ``at``, where in the view it starts, so
a window cut again is shown from the same place and the next window starts where the last one shown ended.
"""


def halves(text):
    """``text`` in two parts read in turn, cut at the line break nearest its middle, else at its middle; None when it
    cannot be cut."""
    if len(text) < 2:
        return None
    middle = len(text) // 2
    breaks = [i + 1 for i, c in enumerate(text) if c == "\n" and 0 < i + 1 < len(text)]
    cut = min(breaks, key=lambda i: abs(i - middle)) if breaks else middle
    return [text[:cut], text[cut:]]


def windows(text, depth):
    """``text`` as ``(start, window)`` pairs after ``depth`` cuts, in order; together they are ``text`` whole."""
    parts = [(0, text)]
    for _ in range(depth):
        cut = []
        for start, part in parts:
            two = halves(part)
            cut += [(start, part)] if two is None else [(start, two[0]), (start + len(two[0]), two[1])]
        parts = cut
    return parts


def window_at(text, depth, at):
    """``{"number", "of", "text", "end"}``: the window of ``text`` after ``depth`` cuts that holds place ``at`` (the
    last when ``at`` is at or past the end), its number counted from 1, how many there are, and where it ends."""
    parts = windows(text, depth)
    for number, (start, part) in enumerate(parts, start=1):
        if start <= at < start + len(part) or number == len(parts):
            return {"number": number, "of": len(parts), "text": part, "end": start + len(part)}
