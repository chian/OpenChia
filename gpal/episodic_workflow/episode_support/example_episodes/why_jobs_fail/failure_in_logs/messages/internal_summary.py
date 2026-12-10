from gpal.episodic_workflow.episode_support.outcome_words import FOUND, NOT_LOOKED


def internal_summary(given, outcomes):
    """Each search tried, once, with how it came out; the lines still to be read; the lines found. This stays here,
    from go to go, so that no go repeats a search. It does not go up."""
    tried = {}
    for outcome in outcomes:
        for entry in (outcome.get("judged"), outcome.get("searched")):
            if not entry:
                continue
            held = tried.setdefault(entry["what"], {"what": entry["what"], "outcome": NOT_LOOKED})
            if entry["outcome"] == FOUND:
                lines = held["holds"] if held["outcome"] == FOUND else []
                held.update(outcome=FOUND, holds=[*lines, *(line for line in [entry["holds"]] if line not in lines)])
            elif held["outcome"] == NOT_LOOKED:
                # A search that has come out stays so: the same search again adds nothing and takes nothing away.
                held.update({part: entry[part] for part in ("outcome", "holds") if part in entry})
    last = outcomes[-1] if outcomes else {}
    search = last.get("searched") or {}
    if last.get("left_to_read"):
        to_read = {"what": last["judged"]["what"], "lines": last["left_to_read"]}
    elif search.get("lines") and tried[search["what"]]["outcome"] == NOT_LOOKED:
        to_read = {"what": search["what"], "lines": search["lines"]}
    else:
        to_read = None
    return {
        "settle": given["settle"],
        "for": given["for"],
        "folder": given["folder"],
        "counts_only_if": {"subject": given.get("subject", []), "conditions": given.get("conditions", [])},
        # What else the parent passed, under its own names, as it came: shown to the model at every go.
        "passed": dict(given.get("passed", {})),
        "tried": list(tried.values()),
        # A search's lines, whole, until a go has read them; then only the lines found are kept.
        "to_read": to_read,
        "cause": [line for entry in tried.values() if entry["outcome"] == FOUND for line in entry["holds"]],
        "rejected": last.get("rejected"),
    }
