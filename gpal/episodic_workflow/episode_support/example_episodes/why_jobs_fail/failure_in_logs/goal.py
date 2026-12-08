GOAL = (
    "Which lines of the logs in the given folder say why the nightly import jobs fail, shown by those lines "
    "themselves with the file and the line number where each stands. Only failures since the March release count."
)
RESULT = (
    'One piece, "cause": the lines themselves, each as grep printed it (file:line number:text), when any says why; '
    "the one word nothing_there when the logs were searched and none does; and, when that could not be settled, "
    "not_looked or could_not_look with what the failure said."
)
