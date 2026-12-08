MEANING = (
    "How much of what the parent needs is settled: 1 once the share is counted as a sheet, 0.5 for the line that says "
    "how many files hold the word; zero means nothing settled."
)


def credit(summary):
    return (1.0 if summary["share"] is not None else 0.0) + (0.5 if summary["counted"] is not None else 0.0)
