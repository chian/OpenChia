def internal_summary(given, outcomes):
    measure = next((need["measure"] for need in given["needs"] if need.get("measure")), None)
    share, counted, per_file, failed = None, None, None, []
    for go, outcome in enumerate(outcomes, start=1):  # the n-th outcome is go n
        if outcome.get("failed") and outcome["failed"] not in failed:
            failed.append(outcome["failed"])
        if outcome.get("sheet") is not None:
            share = {"sheet": outcome["sheet"], "value": outcome.get("share"), "go": go, "shown_by": outcome.get("shown_by")}
        counted = outcome.get("counted") or counted
        per_file = outcome.get("lines_per_file") or per_file
    return {
        "go": len(outcomes) + 1,
        "from_parent": given["from_parent"],
        "word": given["word"],
        "measure": measure,
        "share": share,
        "counted": counted,
        "lines_per_file": per_file,
        "failed": failed,
    }
