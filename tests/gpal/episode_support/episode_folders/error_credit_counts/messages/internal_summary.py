def internal_summary(given, outcomes):
    best = None
    for go, outcome in enumerate(outcomes, start=1):
        for error in outcome.get("errors", []):
            if best is None or error < best["value"]:
                best = {"value": error, "go": go}
    return {"from_parent": given["from_parent"], "folder": given["folder"], "best": best}
