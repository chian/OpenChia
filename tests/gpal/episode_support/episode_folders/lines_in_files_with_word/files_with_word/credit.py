MEANING = "How many of the given files are settled, each found to contain the word or found not to."


def credit(summary):
    return float(len(summary["settled"]))
