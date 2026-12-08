GOAL = (
    "Why the nightly import jobs fail, shown by the log lines that say so, themselves, each with the file and the "
    "line number where it stands, from the logs in the given folders. Only failures since the March release count."
)
RESULT = (
    'Two pieces. "cause": the lines themselves, each as grep printed it (file:line number:text), or the one word '
    'nothing_there when every folder was searched and no line says why. "folders": one entry for each folder given, {"what": the '
    'folder, "outcome": found, nothing_there, not_looked or could_not_look, "holds": the line or what the failure said}.'
)
