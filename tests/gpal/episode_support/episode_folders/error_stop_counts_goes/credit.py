"""One minus the lowest error measured."""

MEANING = (
    "One minus the lowest held-out error a measuring command printed: zero means no error has been "
    "measured yet, and it rises as the lowest error falls, to at most 1."
)


def credit(summary):
    if summary["best"] is None:
        return 0.0
    return 1.0 - summary["best"]["value"]
