def read_from_child(child, report, summary, goes):
    return {
        "root": report["found"].get("root"),
        "why_not": report["not_settled"].get("root"),
        "needs": report["needs"],
        "goes": [entry["go"] for entry in goes],
    }
