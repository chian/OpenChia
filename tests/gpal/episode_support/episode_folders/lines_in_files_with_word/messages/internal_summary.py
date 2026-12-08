def internal_summary(given, outcomes):
    commissioned = [entry for outcome in outcomes for entry in outcome.get("commissioned", [])]
    shares = [(go, outcome["share"]) for go, outcome in enumerate(outcomes, start=1) if "share" in outcome]
    return {
        "word": given["word"],
        "files": list(given["files"]),
        "measure": given.get("measure"),
        "taken": next((entry["taken"] for entry in reversed(commissioned) if "taken" in entry), None),
        "lines": next((outcome["lines"] for outcome in reversed(outcomes) if "lines" in outcome), None),
        # The latest share counted, with the go whose command printed what it was filled from (the n-th outcome is go n).
        "share": {"sheet": shares[-1][1], "go": shares[-1][0]} if shares else None,
        "remarks": [outcome["remark"] for outcome in outcomes if "remark" in outcome]
        + [entry["failed"] for entry in commissioned if "failed" in entry],
    }
