from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK, FOUND, NOT_LOOKED, NOTHING_THERE


def read_from_child(child, report, summary, goes):
    """How the child's whole run came out, as one word with what it holds. Its goes are not read: what it found is
    in its report."""
    came = report["found"].get("cause")
    if came == NOTHING_THERE:
        return {"outcome": NOTHING_THERE}
    if came:
        return {"outcome": FOUND, "holds": came}
    word, _, said = str(report["not_settled"].get("cause", NOT_LOOKED)).partition(": ")
    return {"outcome": COULD_NOT_LOOK if word == COULD_NOT_LOOK else NOT_LOOKED, "holds": said or word}
