from gpal.episodic_workflow.episode_support.outcome_words import NOT_LOOKED

MEANING = (
    "How far the cause is settled, from 0 to 1: 1 when a line is held that says why the nightly import jobs fail, "
    "and only failures since the March release count. Before that, each "
    "search that came out (it found nothing, or could not look) earns half of what is left of 0.5, since it narrows "
    "where the cause is: 0.25, 0.375, 0.4375. The same search again, or lines no go has read yet, earn nothing."
)


def credit(summary):
    if summary["cause"]:
        return 1.0
    came_out = sum(entry["outcome"] != NOT_LOOKED for entry in summary["tried"])
    return 0.5 * (1.0 - 0.5**came_out)
