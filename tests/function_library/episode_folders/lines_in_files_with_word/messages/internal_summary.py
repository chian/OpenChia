def internal_summary(given, outcomes):
    commissioned = [entry for outcome in outcomes for entry in outcome.get("commissioned", [])]
    return {
        "word": given["word"],
        "files": list(given["files"]),
        "taken": next((entry["taken"] for entry in reversed(commissioned) if "taken" in entry), None),
        "lines": next((outcome["lines"] for outcome in reversed(outcomes) if "lines" in outcome), None),
        "remarks": [outcome["remark"] for outcome in outcomes if "remark" in outcome]
        + [entry["failed"] for entry in commissioned if "failed" in entry],
    }
