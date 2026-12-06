MEANING = "One for knowing which files contain the word, and one more for knowing how many lines they hold."


def credit(summary):
    taken = summary["taken"]
    knows_files = taken is not None and "containing" in taken["found"]
    return float(knows_files) + float(summary["lines"] is not None)
