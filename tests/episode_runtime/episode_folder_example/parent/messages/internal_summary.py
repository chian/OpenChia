def internal_summary(given, outcomes):
    """What the child last reported, the numbers sent to it so far, and the runs of it that failed."""
    taken = None
    sent, failed = [], []
    for outcome in outcomes:
        for commission in outcome.get("commissioned", []):
            sent.append(commission["request"]["number"])
            if "taken" in commission:
                taken = commission["taken"]
            else:
                failed.append(commission["failed"])
    return {
        "number": given["number"],
        "taken": taken,
        "root": None if taken is None else taken["root"],
        "needs": [] if taken is None else taken["needs"],
        "sent": sent,
        "failed": failed,
    }
