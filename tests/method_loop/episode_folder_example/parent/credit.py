MEANING = (
    "One when the root is known; one half when it is known only that the child cannot take the number as given "
    "(finding that out counts); nothing before that."
)


def credit(summary):
    if summary["root"] is not None:
        return 1.0
    return 0.5 if summary["needs"] else 0.0
