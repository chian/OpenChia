"""One once an error has been measured, whatever it is."""

MEANING = "Whether an error has been measured: zero means none has, and it is 1 once one has."


def credit(summary):
    return float(summary["best"] is not None)
