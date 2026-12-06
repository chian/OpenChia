MEANING = (
    "How many undamaged rows clean.csv holds, as the measuring command printed it in the latest go that measured; "
    "zero while nothing has been measured."
)


def credit(summary):
    return float(summary["undamaged_rows"] or 0)
