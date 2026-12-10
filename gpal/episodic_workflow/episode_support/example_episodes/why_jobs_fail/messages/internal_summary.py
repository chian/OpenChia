from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK, FOUND


def _lines(holds):
    return list(holds) if isinstance(holds, list) else [holds]


def internal_summary(given, outcomes):
    """Where the search stands: one line for each run of the child, as it was sent and how it came out.

    To this Episode the thing tried is the child as it was sent: which folder it was given. What the child searched
    for inside the folder stayed with the child.
    """
    history = []
    for outcome in outcomes:
        for entry in outcome.get("commissioned", []):
            # A run that failed could not look, and what the failure said is what it holds.
            came = entry["taken"] if "taken" in entry else {"outcome": COULD_NOT_LOOK, "holds": entry["failed"]}
            history.append({"what": entry["request"]["folder"], **came})
    return {
        "settle": given["settle"],
        "for": given["for"],
        "folders": list(given["folders"]),
        "counts_only_if": {"subject": given.get("subject", []), "conditions": given.get("conditions", [])},
        # What else the parent passed, under its own names, as it came: shown to the model at every go.
        "passed": dict(given.get("passed", {})),
        "history": history,
        # The lines found, themselves, from every run that found some.
        "cause": [found for line in history if line["outcome"] == FOUND for found in _lines(line["holds"])],
        "rejected": outcomes[-1].get("rejected") if outcomes else None,
    }
