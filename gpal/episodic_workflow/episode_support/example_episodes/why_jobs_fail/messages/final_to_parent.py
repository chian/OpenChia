from gpal.episodic_workflow.episode_support.outcome_words import FOUND, NOT_LOOKED, NOTHING_THERE

OFFERS = {
    "cause": (
        "the lines that say why a job failed, themselves, each as grep printed it (file:line number:text); or the "
        "one word nothing_there when every folder was searched and no line says why"
    ),
    "folders": (
        'one entry for each folder given, the ways of looking the parent chose between: {"what": the folder, '
        '"outcome": found, nothing_there, not_looked or could_not_look, "holds": the line, or what the failure said}'
    ),
}


def _folders(summary):
    """Each folder with how looking there came out: the last run sent there, a line found standing over the rest."""
    came = {folder: {"what": folder, "outcome": NOT_LOOKED} for folder in summary["folders"]}
    for line in summary["history"]:
        if line["what"] in came and came[line["what"]]["outcome"] != FOUND:
            came[line["what"]] = dict(line)
    return list(came.values())


def final_to_parent(summary, asked):
    """How the whole search came out: the line itself, or one word; and one entry for each folder, never one for
    each run or each search."""
    folders = _folders(summary)
    open_still = [entry for entry in folders if entry["outcome"] not in (FOUND, NOTHING_THERE)]
    found, not_settled = {"folders": folders}, {}
    if summary["cause"]:
        found["cause"] = summary["cause"]
    elif not open_still:
        found["cause"] = NOTHING_THERE
    else:
        not_settled["cause"] = "; ".join(
            f"{entry['outcome']}: {entry['what']}" + (f" ({entry['holds']})" if entry.get("holds") else "") for entry in open_still
        )
    needs = [
        {"what": f'the logs of {entry["what"]} where they can be read, given among "folders" in a new run', "why": entry.get("holds") or entry["outcome"]}
        for entry in open_still
        if not summary["cause"]
    ]
    return {"found": {piece: found[piece] for piece in asked if piece in found},
            "not_settled": {piece: not_settled[piece] for piece in asked if piece in not_settled}, "needs": needs}
