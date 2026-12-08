from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK, NOT_LOOKED, NOTHING_THERE

OFFERS = {
    "cause": (
        "the lines that say why a job failed, themselves, each as grep printed it (file:line number:text); or the one "
        "word nothing_there when the logs were searched and no line says why"
    ),
}


def final_to_parent(summary, asked):
    """How the whole run came out, in the one piece asked: the lines themselves, or one word, however many goes it
    made. Lines and nothing_there are results, under "found"; not_looked and could_not_look settle nothing, so they
    go under "not_settled", the word first and then what it rests on."""
    came_out = [entry for entry in summary["tried"] if entry["outcome"] != NOT_LOOKED]
    failed = [entry for entry in came_out if entry["outcome"] == COULD_NOT_LOOK]
    found, not_settled, needs = {}, {}, []
    if summary["cause"]:
        found["cause"] = summary["cause"]
    elif len(came_out) > len(failed):
        found["cause"] = NOTHING_THERE
    elif failed:
        not_settled["cause"] = f"{COULD_NOT_LOOK}: {failed[-1]['holds']}"
        needs.append({"what": 'a folder whose logs can be read, given as "folder" in a new run', "why": failed[-1]["holds"]})
    else:
        not_settled["cause"] = f"{NOT_LOOKED}: the run ended before a search of {summary['folder']} was read"
    return {
        "found": {piece: found[piece] for piece in asked if piece in found},
        "not_settled": {piece: not_settled[piece] for piece in asked if piece in not_settled},
        "needs": needs,
    }
