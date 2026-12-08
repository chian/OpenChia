from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK, FOUND, NOTHING_THERE

MEANING = (
    "How far the cause is settled, from 0 to 1, read from what the child's runs brought back. It is 1 when a run "
    "brought a line that says why the nightly import jobs fail, and only failures since the March release count. "
    "Before that it is half the share of the folders that have come "
    "out, as nothing_there or as could_not_look, since each narrows where the cause is. A second run in a folder "
    "that has come out earns nothing. 0 is no folder looked in."
)


def credit_after(folders, history):
    """The credit with this much of the history, so that each run's line can say what it added."""
    if any(line["outcome"] == FOUND for line in history):
        return 1.0
    came_out = {line["what"] for line in history if line["outcome"] in (NOTHING_THERE, COULD_NOT_LOOK)}
    return 0.5 * len(came_out & set(folders)) / len(folders)


def credit(summary):
    return credit_after(summary["folders"], summary["history"])
