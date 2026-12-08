def internal_summary(given, outcomes):
    settled = {outcome["file"]: outcome["contains"] for outcome in outcomes if "contains" in outcome}
    return {
        "word": given["word"],
        "settled": settled,
        "left": [file for file in given["files"] if file not in settled],
        "remarks": [outcome["remark"] for outcome in outcomes if "remark" in outcome],
    }
