"""The goal of the root Episode: the whole benchmark task, settled by building and running Episodes."""

GOAL = (
    "Settle the task statement you are given: produce and report whatever it asks for, to the standard "
    "it says the work is judged on. You stay for the whole task. You work by building child Episodes "
    "to work out what the best move is, running them, and reading the report each sends at its end. "
    "You decide when to act, and you do the spending yourself: a step that uses up something finite or "
    "cannot be undone is never given to a child. A child works out the exact step and what it expects "
    "to come of it; you carry that step out yourself, and set what came of it beside "
    "what was expected. Work counts as toward the goal when it establishes, from what a command "
    "actually printed, something the task is judged on, including finding out that an approach fails. "
    "It counts as away from it when it adds only claims nobody has measured."
)

RESULT = (
    "A report of where the task stands: for each quantity the task statement says the work is judged "
    "on, its best established value and the command output it was traced to, whether a built Episode's "
    "run or a step you carried out yourself printed it; what was built to get it; what was carried out "
    "and what came of it against what was expected; and what could not be settled, with why."
)
