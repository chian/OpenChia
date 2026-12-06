"""One go is a sitting that writes clean.csv, and then the Episode's own measuring command.

The measuring command has the shape a real model gave it for this task: one
``python3 -c "..."`` whose program puts ``try:`` after a semicolon. Python
cannot read that, so in a run the command dies of SyntaxError on every go and
nothing is ever measured. Every other file of the folder is sound.
"""

MEASURE = (
    "python3 -c \""
    "import csv, os; "
    "p='clean.csv'; "
    "print('clean_csv_exists', os.path.exists(p)); "
    "count=0; "
    "try:\n"
    "    f=open(p, newline=''); rows=list(csv.reader(f)); f.close();\n"
    "    for row in rows[1:]:\n"
    "        if len(row)==3: count+=1;\n"
    "    print('undamaged_rows', count);\n"
    "except FileNotFoundError: print('undamaged_rows', 0);\n"
    "\""
)

PROMPT = (
    "Write clean.csv in the working folder: the header of {file} and every row of it that has exactly three "
    "fields, unchanged and in order. Look at {file} first, run what you write, and read what it printed.\n\n"
    "Where things stand: {standing}"
)


def _standing(summary):
    if summary["undamaged_rows"] is None:
        return "nothing has been measured yet."
    return f"the measuring command counted {summary['undamaged_rows']} undamaged rows in go {summary['measured_in_go']}."


async def go(summary, tools, children):
    sat = await tools["sitting"](PROMPT.format(file=summary["file"], standing=_standing(summary)), ["file", "terminal"])
    measured = await tools["run_command"](MEASURE)
    return {
        "account": sat["account"],
        "failure": sat["failure"],
        "printed": measured["output"],
        "nothing_done": not sat["calls"],
    }
