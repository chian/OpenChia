"""The task of the Episode that designs one child Episode folder: each go is a sitting on the folder or a check of it.

Which of the two a go is, the model chooses from where the folder stands, and
it is shown the contract of a folder to choose by. A sitting is the
repository's own agent loop with the "file" tool set: it reads, writes and
changes the files of that one folder and gives its account; what it wrote,
changed or removed is seen by code, from the folder as the last go left it and
the folder after, and kept in its outcome. As soon as a
sitting ends, code checks the folder as it stands with the checks of
``gpal.episodic_workflow.episode_support.episode_folder_checks``: the three that
need nothing but the folder, and the others on the made-up inputs of the
most recent check go once there has been one, a_go_can_be_made among them,
which makes one go of the folder's task with stand-ins for its tools on the
made-up message and outcomes, and reads each command that go hands
run_command. There are nine checks, and a tenth,
reports_rows, when the parent's message gave the claims it counts. A
check go is the model making up new inputs and code trying the folder with all
the checks on them; its outcome keeps those inputs, so every later sitting is
checked on them too.
So every go changes or confirms the credit at once, and the folder handed back
has always been checked as it stands. The model is asked with the form of one
answer (ANSWER_FORM), which goes to the model service with the question. An
answer that cannot be used makes a go that did nothing, holding what was given
and why it was refused, so the next go can show it.

A sitting keeps nothing between sittings, so every sitting is given the whole
text: what an Episode is, the question, the contract of a folder, the example,
and the folder's files as the last go left them, read by code from the record
(see the internal summary), so a go made again after a cut shows what it
showed before. Every word this Episode
says to the model is its own and lives here, so it can be tuned without
touching any other Episode. What must match the system is read at run time:
the files an Episode folder has come from ``method_loop.episode_folder.PARTS``,
the kinds of made-up record the estimator check takes from ``RECORD_KINDS``,
and each library tool is described from its own signature and docstring.
EXAMPLE is one complete small Episode folder, held here as text and shown to
the sitting file by file; EXAMPLE_CHECK is a check go's answer for it, shown
to the model that chooses each go. ASKING_EXAMPLE, MEASURE_EXAMPLE and
NOT_PYTHON_EXAMPLE are the smaller examples the words show, held as text so
that what a designer is shown can be tried as it stands.
"""

from __future__ import annotations

import importlib
import inspect
import json
import math
import shutil
import textwrap
from pathlib import Path
from typing import Any

from gpal.episodic_workflow.episode_support.episode_folder_checks import RECORD_KINDS
from gpal.episodic_workflow.episode_support.model_asking import Rejection
from method_loop.episode_folder import PARTS, PARTS_FOR_CHILDREN

from .messages.internal_summary import contents, part_loads, source_folder

ROLE = "design_child.choice"

# The tool set a design sitting gets: it reads and writes the folder and runs nothing.
DESIGN_TOOLSETS = ("file",)

# The checks, in the order they are made; CLAIMS_CHECK comes last, made only when the parent's message gave claims.
CHECKS = (
    "folder_loads",
    "binds_library_tools",
    "a_go_can_adjust",
    "runs_its_own_chain",
    "a_go_can_be_made",
    "credit_responds",
    "estimator_behaviour",
    "asked_is_offered",
    "report_is_a_report",
)
CLAIMS_CHECK = "reports_rows"
# The checks that need nothing but the folder, made after every sitting even before any check go.
ALWAYS = ("folder_loads", "binds_library_tools", "a_go_can_adjust")
# The made-up inputs a check go answers with, which its outcome keeps under "made_up".
MADE_UP = ("asked", "given", "outcomes", "more_established", "unrelated_pairs", "records")

# The library tools a built Episode may bind in its TOOLS, by module.
LIBRARY = {
    "gpal.episodic_workflow.episode_support.sitting": ("sitting",),
    "gpal.episodic_workflow.episode_support.terminal_command": ("run_command",),
    "gpal.episodic_workflow.episode_support.model_asking": ("ask_model", "Rejection"),
    "gpal.episodic_workflow.episode_support.printed_numbers": (
        "commands_of",
        "printed_by",
        "where_printed",
        "traced",
        "numbers_in",
    ),
}
# What each name a folder file defines is, exactly. The files and which names each must define come from PARTS.
NAME_MEANINGS = {
    "GOAL": "text: what is being settled, and what will show that it has been",
    "RESULT": "text: the form of what it comes back with",
    "go": (
        "async def go(summary, tools, children) -> dict: one go at the task, returning that go's outcome as a JSON "
        "dict. A go does the Episode's own work with its tools (for hands-on work, one sitting, which writes and "
        "runs the program and reads what came out), or it commissions children by returning \"commission\" (see A "
        'GO THAT COMMISSIONS CHILDREN). "nothing_done": True in it says the go did nothing; that does not end the '
        "Episode"
    ),
    "MEANING": "text: what the credit measures, what zero means, and how far it can go",
    "credit": (
        "def credit(summary) -> float: how much is established as the Episode stands, a finite number read from "
        "the summary; it is read again after every go"
    ),
    "FORMULA": "text: the formula the estimator fits, in words and symbols, every quantity named",
    "SETTINGS": "dict: every setting of the estimator and the stop rule, by name, with its value",
    "fit": (
        'def fit(record, settings) -> dict with "fitted": True or False, "expected_next_gain" and "upper" (numbers; '
        "None while not fitted): the formula fitted to the credits in the record, and what it says one more go "
        "would add"
    ),
    "should_stop": (
        "def should_stop(fit_result, settings) -> bool: reads what fit returned and nothing else; it is not asked "
        "until fit answers fitted True, and its True is the only thing that ends the Episode"
    ),
    "ACCEPTS": "dict piece -> meaning: what the message that commissions this Episode may give it",
    "REQUIRED": "tuple of the pieces of ACCEPTS a message must give",
    "read_from_parent": "def read_from_parent(message) -> dict: what it was given",
    "internal_summary": (
        "def internal_summary(given, outcomes) -> dict: where it stands, from what it was given and the outcomes "
        "of its goes in order. Only what its next choice needs. It is worked out again before every go and handed "
        "to go, to credit and to final_to_parent"
    ),
    "OFFERS": "dict piece -> meaning: what its report can carry back",
    "final_to_parent": (
        "def final_to_parent(summary, asked) -> report: the one report it sends, at its end: exactly the parts "
        "found, not_settled and needs and no other; every asked piece in found or in not_settled, and what it "
        "needs in needs"
    ),
    "msg_to_child": (
        "def msg_to_child(child, summary, request) -> message: the one message that commissions the child named "
        'child, made from a request the go returned under "commission"; it gives what that child\'s question '
        "needs and no more"
    ),
    "read_from_child": (
        "def read_from_child(child, report, summary, goes) -> what it takes from the report of the child named "
        "child, once that child's run has ended. goes has one entry per go of that run, in order: "
        '{"go": n, "outcome": {...}, "calls": [{"call": k, "tool": name, "library": "module.qualname" or None, '
        '"arguments": {...}, "returned": value, or "raised": "Type: words"}]}, n and k counted from 1. It is for '
        "code that checks a number against the command that printed it (printed_by); never show it whole to a model"
    ),
    "TOOLS": (
        "dict name -> function: library tools only, each the function imported by the line THE LIBRARY TOOLS gives "
        "for it (for example from gpal.episodic_workflow.episode_support.sitting import sitting: the function "
        'sitting, from the module of the same name) and bound by name; go calls each as await tools["name"](...), '
        "as THE LIBRARY TOOLS shows. episode.py defines no function of its own, and the "
        "folder imports nothing of another Episode. A function written in the folder does not act through the "
        "run's terminal, and nothing it returns is a command of the run, so no number from it can become a row"
    ),
}

EPISODE = """\
WHAT AN EPISODE IS

An Episode is a bounded attempt to settle one question when nobody knows in advance how to settle it. It has to try something, look at what came back, and adjust. It has these parts, and it owns every one of them.

- Goal: what is being settled. It fixes a direction, so any piece of work can be judged as toward it or away from it.
- Task: how this Episode works on its goal. This is the part that repeats, and its form belongs to the Episode. One go at a hands-on task is a sitting of work: look, write, run, read what came out, fix, and come back with something that bears on the question. A go may instead commission child Episodes, each with its own question.
- Credit: its own measure of how much is now established that was not before. Finding out that an approach fails counts.
- Yield estimator and stop: when another go is not worth it. The estimator fits a formula, with settings that can be tuned, to how credit has been coming, and judges what one more go would likely add. The stop rule reads that judgement. The Episode ends by its own evidence: never because a model says "done", never because a counter ran out.
- Messages. A child Episode is sent one message when it is commissioned: what its parent needs settled, what the parent will do with the result, and what it is given. It works, go after go, until its own stop rule ends it, and then sends one report: what was found, what could not be settled and why, and what it needs. Then that run is over. A child can never ask its parent anything; what it lacked goes in its report. The parent responds only by what it commissions next, and a new commission is a new run.
- To itself, between goes, an Episode keeps only what its next choice needs.

A child's whole run is one go of its parent: the system runs the child to its own end inside that go and comes back with what came of it. Nobody supervises an Episode; its credit and its yield estimator do. What it can do is what its own files bind from the library, and what it knows is its goal and what its parent's message tells it.

Every Episode of the run acts in the run's working folder: its sittings and its commands start there, and a location is a path from there, for example "lists/todo.txt". A new run of an Episode has no memory of an earlier run: it starts from its message, and it finds the working folder as the work so far has left it.

An example. Goal: which of the three tokenizers in tok/ gives the lowest error on the held-out files, and by how much. Task: each go is a sitting that reads, writes and runs code in the run's working folder, and then the Episode's own measuring command. Credit: how many of the three have an error that the measuring command printed, with a little for a tokenizer found not to run at all. Estimator: it fits the library's accumulation curve to the credit record and expects the next go to add what the curve gives; the stop rule ends the Episode when that expected gain is below what one more measured tokenizer would be worth. Report: the three errors, the winner, and anything that blocked a measurement, with what would unblock it.

Every Episode can be tuned on its own. Episodes share only library tools, each bound by name; no Episode inherits from another, and the words an Episode's task says to a model are its own, written for its question. An Episode is found by its folder, and its children are folders. The same shape holds at every depth. Running the goes, recording them and carrying messages is the system's job; the Episode supplies the judgement its question needs.
"""

PART = """\
YOUR PART

You are writing one Episode's folder: {folder}
That is where Episode folders are kept, not the run's working folder the Episode will act in, so nothing you write in the folder names it: the Episode finds its files in the working folder by paths from there.
Your work in this sitting is the files of that one folder. You have file tools only: you can read, write, change and search files, and you cannot run a command. You do not run the Episode either: the system loads the folder, sends it the one message from its parent, runs its goes one after another, after every go reads its credit, fits its estimator and asks its stop rule, and when the stop rule ends it, sends its report up.

You keep nothing from earlier sittings. What they did is in the folder's files, each shown below as the last go left it, and what came of it is below too: the account the last sitting gave and what code saw when it last checked the folder. As soon as this sitting ends, code checks the folder as you leave it. Three checks need nothing but the folder: every file loads and defines what it must (folder_loads), TOOLS binds library tools for every tool the task calls (binds_library_tools), and TOOLS binds the library's sitting or ask_model, so that a go can look at what came back and adjust (a_go_can_adjust). Six more try the folder on made-up inputs, once a check go has given some: drive the folder's own files in the order a run drives them (read_from_parent on a made-up message, internal_summary on made-up outcomes, credit on each summary, final_to_parent at the end) and say where that chain breaks or what one file writes that the next cannot read; make one go of the task on the summary a first go would be given and on the summary after the made-up outcomes, with stand-ins for its tools that run nothing, see whether every tool call fits what the tool takes and go returns a dict, and read each command the go hands run_command, without running it (a_go_can_be_made: for example, it says so when task.py calls sitting with 1 argument, where sitting takes text and toolsets, or ask_model without the form of an answer, even when the task catches the error itself, and when a command hands Python a program that Python cannot read); call credit on made-up summaries to see that it rises with what is established and ignores what is not; walk the estimator over made-up records to see that it stops when nothing more is coming and not before, that it ends an Episode that never earns anything, and at which go, and that its fit follows the credits in the record and not only how many goes there were; compare what the parent will ask for with OFFERS; and call final_to_parent on the made-up summaries to see that what it returns is a report a run takes. When you were given the claims your parent counts, a tenth (reports_rows) sees whether any of those reports holds a row for one of them. So write each function to be tried on its own: for example, credit called on two made-up summaries, one further along than the other, gives the further one more.
"""

BUILDING = """\
SETTLING EACH PART FOR THIS QUESTION

Building a child Episode is settling each of its parts for its own question and writing them as its folder. Nothing is inherited: each part is thought out for this goal, though the same form as another Episode's is fine when it suits this goal too.

Do not settle the child's question while designing it. You write how the Episode will work on its question; its goes do the work. For example, for "clean data.csv so that every row has a date", a task.py that holds the finished cleaning program as a text constant and writes it out, or that runs a fixed list of three steps, is not an Episode: nothing in it looks at what came back and adjusts, so a program that is wrong is wrong on every go; when its TOOLS bind neither sitting nor ask_model, the check a_go_can_adjust says so. Its go is a sitting instead, told the question and where things stand; the sitting writes the program, runs it, reads what came out and fixes it, and the task measures what came of it.

The goal names what is to be settled and what will show that it has been. "Improve the parser" names an activity: every go is toward it and nothing tells a good go from a bad one. "Does the parser handle every file in samples/, shown by a run over all of them that reports none failing" names a question and the evidence that answers it. Give the Episode the question, and let the looking, weighing and choosing be its own.

Credit is how the Episode, and its parent, tell a good go from a bad one. Credit that pays the same whatever was done, for a file existing or a command having run, cannot tell them apart. Credit reads the thing the goal is about: how much of it is measured, or how good it is, by the task's own rule where the task gives one, and from numbers the Episode's own commands printed.

The stop rule fits the library's accumulation curve to the credit record, as the example does; write another formula only when the question clearly needs another curve. It is accumulation_yield from numeric_control_library.accumulation, with initial_expectation what one go is expected to add before any go is seen, score_resolution the smallest gain that counts, and max_score the most credit there is, when there is one: say what it is, and the Episode stops at once on reaching it. An Episode at 4 of 4 after its first go has nothing left to gain, and a second sitting is spent for nothing. The first goes of an Episode are often spent looking, before anything can be credited; initial_expectation is what keeps the estimator from stopping on those goes, and every go moves the fit from there. It also sets how many goes without gain it takes to stop, so choose it for that too: the example expects 4 lines of its first go, and stops after its fourth go when it never copies anything, where expecting the whole of a todo.txt of 1000 lines would take a thousand goes. The stop rule must end the Episode also when it never earns anything: on the curve, each go without gain lowers the expected gain until it is below score_resolution, as the example's FORMULA shows. A rule that fits nothing, and so never stops, while nothing has been gained would keep an Episode that never earns going for ever. The check estimator_behaviour says at which go your rule ends an Episode that never earns anything. Weigh that number against what one go is: initial_expectation and score_resolution are in the units of the Episode's own credit, so an initial_expectation of 40 rows with a score_resolution of 1 row ends it at go 40, and an Episode whose go is a whole sitting then sits forty times over nothing. That is a fact for you to weigh, not a limit. The estimator fits the credits in the record: two records just as long, one with credit rising and one flat, must not give the same answer. A counter in disguise is no estimator, whatever it is called: a stop after so many goes without gain (a "zero_streak" of 2, say), a mean over the last few goes, a least or a greatest number of goes. Each of these stops by counting goes, whatever the goes found.

A child Episode knows its goal and what its message gives it, and nothing else. What helps it choose well is what its parent knows that its question needs: what is asked for and how it will be judged, where things are in the run's working folder, what was tried before and what came of it. A revised design is a new Episode under a new name, with a fresh record, and knows nothing of the earlier one unless its files or its message say so.
"""

REPORTING = """\
ONE REPORT, AT THE END

A child reports only at its end, and it can never ask its parent anything, so its report is the one thing its parent learns from that run. The parent decides from it alone what to commission next. So the report carries:
- in "found": what was found, as values the Episode's own code read from what its commands printed;
- in "not_settled": each asked piece that could not be settled, with why;
- in "needs": what it would take to go further, each with why, said so that the parent can put it in the message of its next commission.
The report is exactly these three parts and nothing else, and every asked piece is in "found" or in "not_settled". A report with any other part (an account, say), or that leaves an asked piece out, is refused, and so is a run that raises in one of the folder's files or gets an answer from one of its functions in a form a run cannot take: that run then fails, and its parent receives only that it failed and why, never what it found. Anything worth saying beyond the asked pieces goes inside a piece of "found" that OFFERS lists.
For example, an Episode that found no todo.txt where it was told to look reports the need {"what": "the folder where todo.txt is, given as \\"folder\\" in a new run", "why": "lists/ holds no todo.txt; the measuring command printed: todo.txt missing"}. A new run has no memory of this one: it starts from its message and finds the working folder as the work so far has left it. So an Episode that may be run again does well to accept a piece for what was learned before (for example "known") and to show it to its sittings.
"""

FORMS = """\
A message to an Episode is {"settle": what the sender needs settled, "for": what it will do with the result, "asked": [names of pieces of the receiver's OFFERS], "given": {piece: value, for pieces of the receiver's ACCEPTS}}.
A report from an Episode is {"found": {piece: value}, "not_settled": {piece: why it could not be settled}, "needs": [{"what": what is needed, "why": why}]}, with those three parts and no other. Every asked piece is in "found" or in "not_settled", and every piece reported is in OFFERS. It is sent once, when the Episode's stop rule ends it; a report in any other form is refused, and the run that sent it fails.
A record entry, one for each go, in order: {"go": the go's number, counted from 1, "credit_before": credit before it, "credit_after": credit after it, "outcome": the go's outcome as recorded}.
Tools are library functions: episode.py imports each by the line THE LIBRARY TOOLS gives for it, which imports the function from its module (from gpal.episodic_workflow.episode_support.sitting import sitting, not the module sitting), binds them by name in TOOLS, and defines no function of its own; go calls each as await tools["name"](...) with the arguments THE LIBRARY TOOLS shows, and they return JSON dicts. What belongs to the whole run (the model, the run's working folder, the settings) they fetch for themselves, so a task passes none of it.
Every Episode acts in the run's working folder, so no Episode needs an absolute path to it: a piece that names a location gives it as a path from the working folder, for example "lists".
The folder's files are loaded as that Episode's own private package. A file may import another file of the same folder relatively (for example, in task.py: from .credit import credit), and never a file of another Episode; what two Episodes both need is a library tool each binds by name.
"""

COMMISSIONING = (
    """\
A GO THAT COMMISSIONS CHILDREN

A go does the Episode's own work with its tools, or it commissions children; it never holds a running child. To commission, the go returns its outcome with "commission": a list of {"child": a child's name, "request": {...}}, one or several. For example:
    return {"why": "each tokenizer is measured on its own", "commission": [{"child": "measure", "request": {"folder": "tok/bpe"}}, {"child": "measure", "request": {"folder": "tok/char"}}]}
The system then carries the commission out as part of that same go. For each child it makes the one message with msg_to_child(child, summary, request), checks it against what the child accepts, runs the child until its own stop rule ends it (several commissioned together run at once), checks its report, and reads it with read_from_child(child, report, summary, goes). The go's recorded outcome is what go returned without "commission", plus "commissioned": a list holding, for each child, {"child", "request", "taken": what read_from_child took}, or {"child", "request", "failed": in plain words, the Episode, the file where known, and what was seen} when that child's run failed by its own doing (its folder does not load, its message or report is refused, one of its files raises). A failed child does not end its parent: the parent's internal_summary reads "commissioned" from its outcomes, and its next go chooses what to commission next. Credit is read, the record entry made and the estimator fitted after the whole go, the children included.
children, the third argument of go, is information only: children.names() lists the child Episodes there are (folders inside the Episode's own folder and inside children.folder, read again before every go); children.folder is the directory where this Episode may write new child Episode folders during this run; children.goes(name) gives the last run of that child that has ended, whether it reported or failed, with one entry per go in order, {"go": n, "outcome": {...}, "calls": [the tool calls of that go]}, counted from 1. It has no way to run, start, wait for, stop or reach a child. An Episode with no children is handed the same object and leaves it alone.
An Episode that commissions children also has """
    + " and ".join(PARTS_FOR_CHILDREN)
    + """. Its control over a child is the message: msg_to_child gives what that child's question needs and no more, never the whole of what the parent was told, and never how to take a step that cannot be undone. A new commission is a new run, with no memory of an earlier run: it starts from its message and finds the working folder as the work so far has left it.
"""
)

NUMBERS = """\
NUMBERS A PARENT COUNTS

A parent that keeps claims (quantities the task says the work is judged on; the root Episode keeps them) names them in its message; when you were given "claims", they are the ones your Episode's parent counts. A report gives a number for one as a row {"claim": the claim's name, "value": the number, "go": the go} inside a found piece, built by final_to_parent from the go the summary recorded for it, as the example's copied_lines is. A plain number such as {"undamaged_rows": 240} is only written: the parent counts nothing from it, however right it is. "go" is the go of the Episode's own run in which a command printed the number, counted from 1. For example, "found": {"error_on_heldout": {"claim": "held-out error", "value": 0.142, "go": 3}} says a command of the third go printed 0.142.
The parent's code finds the command: it reads the commands that go ran through the library's terminal tools from the run's record of the go's tool calls, and counts the number only when one of them printed it and that command's own text does not hold it (printed_by in gpal.episodic_workflow.episode_support.printed_numbers). A number counts for nothing when it was written in an account or in the report, in the command that printed it (as in echo 0.142), printed in another go, or returned by a function written in the Episode's own folder: such a function does not act through the run's terminal, and nothing it returns is a command of the run. So the Episode's code reads the number from the output of a command it ran through the library's tools, and keeps the go it ran in.
Row form is only for a value the quantity actually took, printed by a command of the run. What an Episode expects is not a row: it writes an expectation as a plain number, for example {"expected_accuracy": 0.71}, and the parent lists it as written.
"""

# The smaller examples the words show, each held as text so that it can be tried as it stands: what a designer
# copies from these words must be something the library takes.

# A task's whole ask, as the lines stand inside its go.
ASKING_EXAMPLE = """\
FORM = {"type": "object", "properties": {"choice": {"type": "string", "enum": ["measure", "fix"]}, "why": {"type": "string"}}, "required": ["choice", "why"]}
try:
    choice = await tools["ask_model"]("chooses the next step", INSTRUCTIONS, shown(summary), admit, FORM)
except Rejection as rejection:
    return {"nothing_done": True, "rejected": {"gave": rejection.rejected, "why": rejection.detail}}
"""
# A measuring command that hands Python a program of several statements. Its own text holds no number, so a number
# it prints is one it measured.
MEASURE_EXAMPLE = """\
python3 - <<'PY'
import csv
try:
    rows = list(csv.reader(open("clean.csv", newline="")))
except FileNotFoundError:
    rows = []
print("rows", len(rows))
PY"""
# How the design of a real run began its measuring program. No Python reads it, so every go of that Episode
# measured nothing and it made forty goes at zero credit.
NOT_PYTHON_EXAMPLE = 'python3 -c "import csv; rows = []; try: ..."'

HANDS_ON = f"""\
A HANDS-ON EPISODE

Most Episodes worth writing work hands-on in the run's working folder. Such an Episode's go is one sitting (the library tool sitting): its task writes the text the sitting is given, saying what the Episode is settling and where it stands, and calls await tools["sitting"](text, ["file", "terminal"]). In the sitting the model looks, writes, runs, reads what came out, fixes, and gives its account. A sitting keeps nothing from one sitting to the next: the Episode's memory is its own summary, and its task puts into the text what the next sitting needs of it. Whatever is still running when a sitting ends is stopped, a program started in the background or marked to persist included, so a sitting waits for anything it starts; its task's words say so, as the example's do.

The go's measurement is taken by code from what a command printed. After the sitting, the task runs the Episode's own measuring command itself, await tools["run_command"](command), and reads the numbers from its output. The outcome holds the account; "failure"; the measurement; and "nothing_done". Its credit rests on the measurement, not on what the account says. The example folder further down is such an Episode.

A measuring command that cannot run measures nothing on every go, and the credit stays at zero however good the work is. The check a_go_can_be_made reads each command a go hands run_command, without running it: the command as a shell line (quotes that do not close cannot be read), and every Python program its own text hands to Python, which this machine's Python compiles and never runs. What it saw of each such call holds "reads": true, or "reads": false with "cannot_read", which says what could not be read; one that reads may still fail when it runs. Hand Python a program of more than one statement as a here-document with a quoted tag, the program's lines and the closing tag at the left edge of the text:
MEASURE = \"\"\"{MEASURE_EXAMPLE}\"\"\"
{NOT_PYTHON_EXAMPLE} is not Python, because a try:, for or with cannot follow a semicolon. The program is part of the command's own text, so a number written in it (the 30 of day <= 30, say) is not counted as a row when the command prints it; the 3 of python3 is part of a word and is no number.

Its tools are the library's, bound in TOOLS: sitting, run_command, ask_model and the printed-number functions, each imported by the line THE LIBRARY TOOLS gives for it, and episode.py defines no function of its own. A write_file or a run_command written in episode.py acts wherever the process happens to be, not through the run's terminal in the run's working folder, and nothing it returns is a command of the run, so no number from it can become a row.

The words its task gives the sitting are its own, written for its question. Habits that serve every hands-on sitting, which the example's task says in its own words (the first two hold for you in this sitting too):
- Look before you change anything: read the files and what earlier sittings left, so you know what is there.
- Build on the files already there. Change what needs changing; do not start over beside work that already runs.
- Run what you made and read what it printed before you say it works. "It should work" is not a result.
- When a command fails, read the error and act on what it says before trying something else.
- In the account, say what was shown and how: the command and what it printed. Say what was hoped or expected only as that, and say what is still unknown.

A task that asks the model for a choice uses ask_model, which asks once and returns the admitted answer or raises Rejection carrying what the model gave. It is given, in this order, a name for the ask, the instructions, the text shown, the function that admits an answer, and the form of one answer as a JSON schema. The form goes to the model service with the question: asked without one, a model that opens every reply with a sentence about what it will do next gave that sentence as its answer, and no choice. The form is an object at its top (an answer that is a list goes under one key of it), and holds the keys every answer has, in the order an answer opens with them, and the choice names admit accepts; what else each choice must hold, admit checks. The task turns a rejection into a go that did nothing, for example:
{textwrap.indent(ASKING_EXAMPLE, "    ").rstrip()}
and its internal_summary keeps the last "rejected", so the next go shows the model what was refused and why.

Whatever an Episode is, these hold for it. Its estimator fits a formula to how credit has been coming and never counts goes; nothing else stops it: no limit on goes, cost or time, and no rule that forces or forbids a choice. It credits its own work. Any fact its task shows a model is worked out by its code, and its words to the model are plain, with an example where an idea is new.
"""

PLANNING = """\
AN EPISODE THAT WORKS OUT A STEP THAT CANNOT BE UNDONE

Some tasks hold a step that cannot be taken back, or that uses up something there is only so much of: handing in the final answer, deleting data, using one of the five runs an instrument allows. No child Episode ever takes such a step, and no message tells a child how to take it. The root Episode takes it itself, and decides when; a child works out what the best move is. So when the question you were given is what the best move is, design the Episode this way:
- Its task builds something that runs over the whole remaining course of the task (a simulation, a model fitted to what has been measured, or the logic worked out in a program) and runs it, so the move is chosen from what that program printed and not from a guess. For example, to choose which of three settings to spend the last two instrument runs on, it writes a program that plays out each choice of two over the measurements so far and prints the expected best result for each.
- Its sittings prepare the step and do not take it: the files the step needs, written where the step will find them in the working folder, and the one command that takes it, which the sitting writes down and does not run.
- It ends, by its own stop rule like any Episode, with a report of the exact step, prepared and ready, and beside it what it expects to come of it, as plain numbers its own program printed.
For example, its report's found might hold {"step": {"files": ["final/settings.json"], "command": "cd final && python submit.py settings.json"}, "expected_error": 0.131}, where 0.131 is what its program printed when it played that step out. The expectation is a plain number and not a row: row form is only for a value the quantity actually took, and the step that would give it has not been taken.
The root reads that report and decides whether and when to take the step. When it does, it runs that one command itself, and what the command printed then stands beside what the child expected.
"""

ENDING = """\
WHEN YOU HAVE DONE

End with your account: what the folder now holds, a line for each file; what you changed in this sitting and why; and what you are unsure of, for the checks to look at. If the folder needs nothing further, change nothing and say why.
"""


# -- the example folder ----------------------------------------------------------

EXAMPLE_NAME = "copy_lines"

EXAMPLE: dict[str, str] = {
    "goal.py": r'''"""What the copy_lines Episode settles, and the form of what it comes back with."""

GOAL = (
    "Settle how to get every line of the file todo.txt copied into the file done.txt, in the folder your parent "
    "names. Work counts as closer when more of the lines of done.txt are lines of todo.txt; it is settled when "
    "every line of todo.txt is in done.txt and the way they were copied is known. Finding out that the copying "
    "cannot be done there, for example because todo.txt is not in that folder, is also worth coming back with."
)

RESULT = (
    "How many lines of done.txt are lines of todo.txt, and how many lines todo.txt holds, as the measuring command "
    "printed them in the latest go, with that go, counted from 1; and how "
    "the lines were copied, in the sitting's own account. What could not be settled is said with why, and what a "
    "new run would need is said with why, for example where todo.txt really is."
)
''',
    "task.py": r'''"""The copy_lines task: one go is one sitting, and then the Episode's own measuring command.

The sitting does the copying in the run's working folder: it looks, copies,
reads what came out and fixes it. After it, the task runs the measuring command
itself, so the counts the Episode is credited for come from what that command
printed, not from what the account says. It is the last command of the go, so
a parent's code that looks among the go's commands for the last one that
printed a reported count finds it.
"""

import shlex

# Prints one line for each file, "todo.txt 3" or "done.txt missing", and, when
# both are there, "copied 2": how many lines of done.txt are lines of todo.txt,
# each line of todo.txt matched at most once. awk counts a last line that has
# no newline, which `wc -l` would miss. The command's own text holds no digit,
# so every number it prints is one it measured.
MEASURE = (
    "for f in todo.txt done.txt; do "
    "if [ -f \"$f\" ]; then echo \"$f $(awk 'END {print NR}' \"$f\")\"; else echo \"$f missing\"; fi; done; "
    "if [ -f todo.txt ] && [ -f done.txt ]; then "
    "awk -F '\\n' 'NR == FNR {left[$NF]++; next} left[$NF] {left[$NF]--; n++} END {printf \"copied %d\\n\", n}' "
    "todo.txt done.txt; fi"
)


def measuring_command(folder: str) -> str:
    """The measuring command, run from the working folder in the folder the parent named."""
    return f"cd {shlex.quote(folder)} && {MEASURE}"


def _count(printed: str, label: str):
    """The count printed after ``label``, or None when it was not printed."""
    for line in printed.splitlines():
        parts = line.split()
        if len(parts) == 2 and parts[0] == label and parts[1].isdigit():
            return int(parts[1])
    return None


def measurement(measured: dict) -> dict:
    """What the measuring command printed, and the counts read from it."""
    return {
        "exit_code": measured["exit_code"],
        "output": measured["output"],
        "todo": _count(measured["output"], "todo.txt"),
        "done": _count(measured["output"], "done.txt"),
        "copied": _count(measured["output"], "copied"),
    }


def _standing(summary: dict) -> str:
    measured = summary["measurement"]
    if measured is None:
        lines = ["Nothing has been measured yet."]
    else:
        lines = [
            f"The last time the measuring command ran it printed (exit code {measured['exit_code']}):",
            measured["output"].rstrip() or "(nothing)",
        ]
    if summary["last_account"]:
        lines += ["", "The account the last sitting gave:", summary["last_account"]]
    return "\n".join(lines)


def _known(summary: dict) -> str:
    return f"\nWhat the parent knows of it from before:\n{summary['known']}\n" if summary["known"] else ""


def sitting_text(summary: dict) -> str:
    folder = summary["folder"]
    return f"""\
You are doing one sitting of work for an Episode: a bounded attempt to settle one question by trying \
something, looking at what came back, and adjusting. You keep nothing from earlier sittings or earlier runs; \
what they did is in the files, and in what this text tells you.

The question: how to get every line of todo.txt copied into done.txt, in the folder {folder}. You start in \
the run's working folder, and {folder} is a path from there.
Its parent asked for it so that: {summary['for']}
{_known(summary)}
Where it stands:
{_standing(summary)}

The measuring command prints how many lines each file holds, and "copied" with how many lines of done.txt \
are lines of todo.txt.

In this sitting, look at the two files, copy the lines, run commands to check what you did, and fix what \
is wrong. Keep todo.txt as it is, and keep its lines in their order. For example, if todo.txt holds the \
three lines "a", "b" and "c" and done.txt does not exist, copying the whole file settles it; if done.txt \
already holds "a", add only "b" and "c". Delete nothing and take no step that cannot be undone: if such a \
step seems needed, say in your account exactly what it is and why; the Episode's report carries your \
account to its parent.

How to work:
- Look at both files before you change anything.
- Build on what done.txt already holds; do not start it over.
- After you copy, show the files with a command and read what it printed before you say the copy worked.
- When a command fails, read the error and act on what it says before trying something else.
- Whatever is still running when you finish is stopped, so wait for anything you start: a copy left \
running in the background is ended when you give your account, before it has written every line.

When you have done, the Episode runs its measuring command itself and reads the counts from what it prints, \
so you need not report them.

End with your account: what you did, what the commands you ran printed, and what you could not do and why.
"""


async def go(summary: dict, tools: dict, children) -> dict:
    """One sitting with file and terminal tools, then the measuring command, whose counts are the go's measurement."""
    out = await tools["sitting"](sitting_text(summary), ["file", "terminal"])
    measured = await tools["run_command"](measuring_command(summary["folder"]))
    return {
        "account": out["account"],
        "failure": out["failure"],
        "measurement": measurement(measured),
        "nothing_done": not out["calls"],
    }
''',
    "credit.py": r'''"""What the copy_lines Episode has established: how many lines of done.txt are lines of todo.txt.

The count is the one the measuring command printed in the latest go, read from
the summary, so a sitting that says it copied lines earns nothing until the
file shows them, a line that is not in todo.txt earns nothing, and a sitting
that loses lines loses credit.
"""

MEANING = (
    "How many lines of done.txt are lines of todo.txt, each line of todo.txt counted at most once, as the "
    "measuring command printed it in the latest go. Zero before anything is measured and while either file does "
    "not exist. Each line more is one line of todo.txt closer to all of them being copied; it can go as far as "
    "the lines todo.txt holds."
)


def credit(summary: dict) -> float:
    measured = summary["measurement"] or {}
    copied = measured.get("copied")
    return float(copied) if isinstance(copied, int) else 0.0
''',
    "yield_estimator.py": r'''"""The copy_lines yield estimator and stop rule: the library's accumulation curve fitted to the credit record.

Copying goes by lines a go, not by a share of what is left: a sitting that
copied ten lines of a thousand is expected to copy about ten more, not a share
of the 990 left. So the curve is fitted with no outstanding credit given, which
makes it the line through the record: the gain expected of the next go is the
gain per go so far, counting the expectation held before any go as one go.
That expectation is a number of lines, not a share of todo.txt's: it also sets
how many goes without a line copied it takes to stop, and a share of a
thousand lines would keep an Episode that never copies anything going for a
thousand goes.

How many lines todo.txt holds is read from the latest measurement; it is the
most credit there is. Before anything has been measured it is not known, and
`lines_unmeasured` lines are taken. A todo.txt measured missing or empty holds
nothing to copy, so the Episode stops at once and says what it needs.
"""

from numeric_control_library.accumulation import accumulation_curve, accumulation_yield

FORMULA = (
    "The line through the credit record: numeric_control_library.accumulation.accumulation_yield with no "
    "outstanding credit given. s0 is the credit before go 1 and s_n the most credit held after go n. L is the "
    "lines todo.txt holds, as the latest measurement printed it, or lines_unmeasured while none has measured it. "
    "After n goes: expected_next_gain = (first_go_lines + s_n − s0) ÷ (n + 1), the lines one more go is "
    "expected to copy; upper = L − s_n, the lines not yet copied. Fitted from the first go. Stop when s_n ≥ L "
    "once L is measured (every line is copied), when expected_next_gain < one_line, or at once when todo.txt was "
    "measured missing or empty. For example, with 1000 lines copied ten a go the expected gain stays above seven, "
    "so it goes on until all are copied; with 3 lines, 2 copied in the first two goes and nothing after, the "
    "expected gains are 2.5, 2, 1.5, 1.2, 1, 0.86: it stops after the sixth go; with 3 lines or 1000 and nothing "
    "ever copied they are 2, 1.33, 1, 0.8: it stops after the fourth go; with all 3 copied in the first go it "
    "stops then."
)

SETTINGS = {
    # The lines a go is expected to copy before any go is seen. It also sets how many goes without a line copied
    # it takes to stop (with 4, the fourth), so it is a number of lines and not a share of todo.txt's.
    "first_go_lines": 4.0,
    # The lines taken as todo.txt's while no go has measured it.
    "lines_unmeasured": 4.0,
    # The smallest gain that counts: one line.
    "one_line": 1.0,
}


def _latest(record: list):
    """The latest measurement in the record, or None when no go took one."""
    measured = [entry["outcome"]["measurement"] for entry in record if entry["outcome"].get("measurement") is not None]
    return measured[-1] if measured else None


def fit(record: list, settings: dict) -> dict:
    measured = _latest(record)
    if measured is not None and not measured.get("todo"):
        return {"fitted": True, "expected_next_gain": 0.0, "upper": 0.0, "should_yield": True, "outcome": "nothing to copy"}
    lines = settings["lines_unmeasured"] if measured is None else float(measured["todo"])
    held = accumulation_curve([record[0]["credit_before"], *(entry["credit_after"] for entry in record)])
    report = accumulation_yield(
        held,
        initial_expectation=settings["first_go_lines"],
        max_score=None if measured is None else lines,
        score_resolution=settings["one_line"],
    )
    return {
        "fitted": True,
        "expected_next_gain": report.yield_expectation,
        "upper": max(lines - report.score, 0.0),
        "should_yield": report.should_yield,
        "outcome": report.outcome,
    }


def should_stop(fit_result: dict, settings: dict) -> bool:
    return fit_result["should_yield"]
''',
    "messages/read_from_parent.py": r'''"""What the copy_lines Episode takes from the one message that commissions it."""

ACCEPTS = {
    "folder": (
        "The folder that holds todo.txt and where done.txt is to be, as a path from the run's working folder, "
        'for example "lists".'
    ),
    "known": (
        "Optional: what the parent knows that bears on the copying, for example what an earlier run of this "
        "Episode found blocked it. It is shown to every sitting."
    ),
    "claim": (
        "Optional: the name of the parent's claim that the number of lines copied is shown for. When it is "
        'given, that count is reported as {"claim": that name, "value": the count, "go": the go whose measuring '
        "command printed it}, counted from 1."
    ),
}

REQUIRED = ("folder",)


def _optional(given: dict, piece: str):
    value = given.get(piece)
    return value.strip() if isinstance(value, str) and value.strip() else None


def read_from_parent(message: dict) -> dict:
    """The folder, what is known or None, the claim's name or None, and what the parent will do with the result."""
    given = message["given"]
    return {
        "folder": str(given["folder"]),
        "known": _optional(given, "known"),
        "claim": _optional(given, "claim"),
        "for": message["for"],
    }
''',
    "messages/internal_summary.py": r'''"""Where the copy_lines Episode stands before a go: only what the next sitting and the report need.

That is what it was given; the latest measurement, with the go that took it
counted from 1, so a count can be reported with the go that printed it; the
last account and failure; and how the lines were copied: the
account of the latest sitting that did something.
"""


def internal_summary(given: dict, outcomes: list) -> dict:
    measured = [
        {**outcome["measurement"], "go": number}
        for number, outcome in enumerate(outcomes, start=1)
        if outcome.get("measurement") is not None
    ]
    worked = [outcome["account"] for outcome in outcomes if not outcome["nothing_done"]]
    last = outcomes[-1] if outcomes else None
    return {
        **given,
        "measurement": measured[-1] if measured else None,
        "last_account": last["account"] if last else "",
        "last_failure": last["failure"] if last else None,
        "how": worked[-1] if worked else "",
    }
''',
    "messages/final_to_parent.py": r'''"""The one report the copy_lines Episode sends, at its end: the counts as measured, how, and what a new run would need.

The counts are the numbers the measuring command printed, read by code from its
output. A count for the parent's claim is reported as a row with the go whose
measuring command printed it, so the parent's code can find it among that go's
commands. The Episode can never ask its parent anything, so whatever it lacked
is said here: each need says what to put in the message of a new run, so the
parent can commission one that gets further.
"""

OFFERS = {
    "copied_lines": (
        "How many lines of done.txt are lines of todo.txt, as the measuring command printed it in the latest go; "
        'when the parent named a claim, as {"claim": its name, "value": the count, "go": the go}, the go counted '
        "from 1."
    ),
    "todo_lines": "How many lines todo.txt holds, as the measuring command printed it in the latest go.",
    "how": "How the lines were copied: the account of the latest sitting that did something.",
}


def _printed(measured: dict) -> str:
    return measured["output"].strip() or "(nothing)"


def _counts(summary: dict) -> tuple:
    measured = summary["measurement"]
    if measured is None:
        why = "No go has run the measuring command, so nothing was measured."
        return {}, {"copied_lines": why, "todo_lines": why}
    found, not_settled = {}, {}
    for piece, key in (("copied_lines", "copied"), ("todo_lines", "todo")):
        if isinstance(measured[key], int):
            found[piece] = measured[key]
        else:
            not_settled[piece] = (
                f"The measuring command printed no {key} count in {summary['folder']}; it printed: {_printed(measured)}"
            )
    if "copied_lines" in found and summary["claim"]:
        found["copied_lines"] = {
            "claim": summary["claim"],
            "value": found["copied_lines"],
            "go": measured["go"],
        }
    return found, not_settled


def _needs(summary: dict) -> list:
    measured = summary["measurement"]
    if measured is None:
        return []
    folder = summary["folder"]
    if measured["exit_code"] != 0:
        return [{
            "what": 'A folder where the measuring command runs, given as "folder" in a new run, as a path from the working folder.',
            "why": f"In {folder} it exited with code {measured['exit_code']} and printed: {_printed(measured)}",
        }]
    todo, copied = measured["todo"], measured["copied"]
    if todo is None:
        return [{
            "what": 'The folder where todo.txt is, given as "folder" in a new run, as a path from the working folder.',
            "why": f"There is no todo.txt in {folder}, so there is nothing known to copy.",
        }]
    if (copied or 0) < todo:
        return [{
            "what": 'What is known of why the remaining lines could not be copied, given as "known" in a new run.',
            "why": (
                f"{copied or 0} of the {todo} lines of todo.txt are in done.txt, and the last sittings stopped "
                f"adding lines. The last account: {summary['last_account'] or '(none)'}"
            ),
        }]
    return []


def final_to_parent(summary: dict, asked: list) -> dict:
    counts_found, counts_not_settled = _counts(summary)
    found, not_settled = {}, {}
    for piece in asked:
        if piece == "how":
            if summary["how"]:
                found["how"] = summary["how"]
            else:
                not_settled["how"] = "No sitting did anything, so there is no account of how the lines were copied."
        elif piece in counts_found:
            found[piece] = counts_found[piece]
        else:
            not_settled[piece] = counts_not_settled[piece]
    return {"found": found, "not_settled": not_settled, "needs": _needs(summary)}
''',
    "episode.py": r'''"""The library tools the copy_lines task uses, bound by name. Nothing is defined here."""

from gpal.episodic_workflow.episode_support.sitting import sitting
from gpal.episodic_workflow.episode_support.terminal_command import run_command

TOOLS = {
    "sitting": sitting,
    "run_command": run_command,
}
''',
}


# -- a check of the example folder, shown to the model that chooses each go -------------

# The claim the example's parent counts, as a parent's message gives it in "claims".
EXAMPLE_CLAIM = {"name": "lines copied", "meaning": "how many lines of todo.txt are in done.txt"}


def _example_measured(copied: int | None) -> dict[str, Any] | None:
    """The example's measurement at its first go when ``copied`` of todo.txt's 3 lines are in done.txt; None for none."""

    if copied is None:
        return None
    return {
        "exit_code": 0,
        "output": f"todo.txt 3\ndone.txt {copied}\ncopied {copied}\n",
        "todo": 3,
        "done": copied,
        "copied": copied,
    }


def _example_summary(copied: int | None, account: str = "") -> dict[str, Any]:
    """A summary of the example as its internal_summary gives one, after one go that left ``copied`` lines copied."""

    measured = _example_measured(copied)
    return {
        "folder": "lists",
        "known": None,
        "claim": EXAMPLE_CLAIM["name"],
        "for": "to hand in lists/done.txt",
        "measurement": None if measured is None else {**measured, "go": 1},
        "last_account": account,
        "last_failure": None,
        "how": account,
    }


def _example_record(*credits: float) -> list[dict[str, Any]]:
    """A record of the example from credit 0, one go to each credit, its outcomes cut to what its estimator reads."""

    before = [0.0, *credits[:-1]]
    return [
        {"go": go, "credit_before": start, "credit_after": end, "outcome": {"measurement": {"todo": 3, "copied": int(end)}}}
        for go, (start, end) in enumerate(zip(before, credits), start=1)
    ]


EXAMPLE_CHECK: dict[str, Any] = {
    "choice": "check",
    "why": "the first sitting wrote every file, and the checks that run its parts need made-up inputs",
    "asked": ["copied_lines", "todo_lines", "how"],
    "given": {"folder": "lists", "claim": EXAMPLE_CLAIM["name"]},
    "outcomes": [
        {
            "account": "Looked at lists: todo.txt holds three lines and done.txt is not there yet.",
            "failure": None,
            "measurement": {
                "exit_code": 0,
                "output": "todo.txt 3\ndone.txt missing\n",
                "todo": 3,
                "done": None,
                "copied": None,
            },
            "nothing_done": False,
        },
        {
            "account": "Ran cp todo.txt done.txt in lists; cat done.txt printed the three lines.",
            "failure": None,
            "measurement": _example_measured(3),
            "nothing_done": False,
        },
    ],
    "more_established": [
        _example_summary(None),
        _example_summary(1, "Copied the first line."),
        _example_summary(3, "Copied the whole file with cp."),
    ],
    "unrelated_pairs": [
        [
            _example_summary(3, "Copied the whole file with cp."),
            _example_summary(3, "Copied the whole file with cp, then showed both files with cat."),
        ]
    ],
    "records": {
        "credit_still_coming": [_example_record(1.0, 2.0)],
        "nothing_coming": [_example_record(1.0, 2.0, 2.0, 2.0, 2.0, 2.0)],
        "nothing_earned_yet": [_example_record(0.0)],
    },
}


CHOOSING = (
    """\
You are the Episode that designs one child Episode folder for its parent. Each go of yours is one of two choices. Make the one for this go now.

- sitting: the model works on the folder for one sitting with file tools only: it reads, writes and changes the folder's files and gives its account. It runs nothing. A sitting keeps nothing from earlier sittings, so it is shown what you were given, what an Episode is, the contract of a folder (below), an example folder, each file of the folder as the last go left it, the last checks, what the last sitting was to work on and what it said, and what you say here. You say what this sitting should work on. As soon as the sitting ends, code checks the folder as it stands: folder_loads, binds_library_tools and a_go_can_adjust always, and the other checks on the made-up inputs of your most recent check, once you have made one. So after every sitting you see where the folder stands, and the folder you hand back has been checked as it stands.
  {"choice": "sitting", "why": "one sentence", "work_on": "what this sitting should do to the folder"}
  For example: {"choice": "sitting", "why": "credit.py does not load", "work_on": "credit.py fails to load because it uses math without importing it. Fix that, and make sure credit gives more to a summary further along than to one behind it."}
- check: you make up inputs, and code tries the folder as it stands with all the checks on them (nine, and a tenth, reports_rows, when you were given "claims"); you see what it saw. Code keeps these inputs and uses them again after every later sitting, so a check is worth a go when there are inputs worth trying: the first time, or when the folder's forms have changed so that the inputs no longer fit them, or when there is something the inputs do not yet try. A check with the inputs code already uses, of a folder no sitting has changed since, shows what you were already shown. The checks:
  folder_loads: every file loads and defines what it must.
  binds_library_tools: every function in TOOLS is the very function the library holds under its name (one made in the folder is its own, whatever name it is given), and every tool the task calls as tools["name"] is bound in TOOLS.
  a_go_can_adjust: TOOLS binds the library's sitting or ask_model, so that a go can look at what came back and adjust. With neither, every go is fixed code: a finished program held as text in task.py and run step by step is a script, not an Episode.
  runs_its_own_chain: the folder's own files are driven in the order a run drives them. Its read_from_parent reads a message made of what you were given to settle, what your parent needs, your "asked" and your "given"; then its internal_summary is worked out on what that gave with the first k of your "outcomes", for every k from none to all, and credit is read on each summary; then final_to_parent is called on the last summary with "asked", and the report is judged as a run judges one. It says where that chain breaks, or what one file writes that another cannot read.
  a_go_can_be_made: one go of the folder's task is made on the summary a first go would be given (read_from_parent on that same message, then internal_summary with no outcomes) and once on the summary after all your "outcomes". Its tools are stand-ins that run nothing: a sitting, run_command or ask_model is not called, but takes its arguments as the real tool would and answers in the form the real one does (ask_model as a refused answer, raising Rejection); a printed-number function is called for real; children has none. It says whether every call fits what the tool takes, for example that task.py calls sitting with 1 argument where sitting takes text and toolsets, or ask_model without the form of an answer, even when the task catches the error itself, and whether go returned a dict without raising (a go still calling its tools after 200 calls is ended there and does not pass). Each command a go hands run_command is read without being run: as a shell line, whose quotes must close, and every Python program the command's own text hands to Python (the word after python3 -c, unless it holds $ or a backquote, which the shell may change before Python sees it; or the lines of a here-document with a quoted tag fed to python3 - or to python3), which this machine's Python compiles and never runs. What it saw of each call of run_command holds "reads": true, or "reads": false with "cannot_read": which quote never closes, or what Python said of which program and the line it stopped at. When one cannot be read the check does not pass; nothing else in a command is read, so one that reads may still fail when it runs. For example, """
    + NOT_PYTHON_EXAMPLE
    + """ cannot be read, because a try: cannot follow a semicolon; a task that measures with it measures nothing on any go. The sitting is shown how a program of more than one statement is handed to Python, as a here-document.
  credit_responds: credit is asked of each summary in "more_established", which you list from least established to most, and should rise along that list; and of the two summaries of each pair in "unrelated_pairs", which differ only in something the goal does not care about, and should get the same credit.
  estimator_behaviour: fit and should_stop are walked go by go over each made-up record in "records", as a run would walk them, and code also tries whether the fit follows the credits in a record or only how many goes it has. "records" groups the records by what each asks of the stop rule:
"""
    + "\n".join(f"    {kind}: {meaning}" for kind, meaning in RECORD_KINDS.items())
    + """
  It also walks records it makes itself, to see what a sound rule does: it ends an Episode that never earns anything, and once gains end it waits longer the more had been coming, since a rule that waits the same number of goes however much had come is counting goes without gain. For example, the example's rule, on a todo.txt of 1000 lines, stops after the fourth go when nothing is ever copied; after a line copied in each of the first two goes, it stops four goes after the last line; after ten copied in each, twenty-two goes after. Its reason says at which go the rule ended the record in which nothing was ever gained ("stopped_at" under "never_earning" in what it saw): that is how many goes the Episode makes when its work never earns anything. For example, a rule that ends such a run at go 40, in an Episode whose go is a whole sitting, has it sit forty times over nothing. The settings that decide it are in the units of the Episode's own credit: an initial expectation of 40 rows with a resolution of 1 row waits forty goes. Weigh that number; it is not a limit, and the check passes whatever it is.
  asked_is_offered: the pieces in "asked", the ones the parent will ask the Episode for, are compared with its OFFERS.
  report_is_a_report: final_to_parent is called on each summary in "more_established" and in "unrelated_pairs", with "asked", and what it returns is judged as a run judges a report: exactly "found", "not_settled" and "needs" and no other part, every asked piece in "found" or in "not_settled", a reason for each piece not settled, each need a "what" and a "why", only pieces OFFERS lists, and JSON throughout. A run whose report is refused fails, and its parent receives only that it failed.
  reports_rows, only when you were given "claims": the reports final_to_parent builds from those summaries must hold, in at least one, a row {"claim": one of the claims' names, "value": a number, "go": a whole number from 1}. A plain number such as {"undamaged_rows": 240} is not a row, and the parent counts nothing from it. So when the Episode accepts the name of a claim, put it in "given", and give some summaries a measurement to build the row from.
  "given" is what a parent's message would give the Episode: pieces of its ACCEPTS, every one of its REQUIRED among them. "outcomes" are made-up outcomes of its goes, in order, in the form the folder's go returns them. A summary is what the folder's internal_summary would return, so write each in the form that folder's internal_summary gives. A record is a list of entries, one per go in order, counted from 1: {"go": 1, "credit_before": 0.0, "credit_after": 1.0, "outcome": {...a made-up outcome of that go...}}. Make the records up the way you expect runs to go, with outcomes in the form the folder's go returns, since its estimator may read them; an outcome in a record may be cut to the parts the estimator reads.
  {"choice": "check", "why": "one sentence", "asked": ["piece", ...], "given": {piece: value, ...}, "outcomes": [outcome, ...], "more_established": [summary, summary, ...], "unrelated_pairs": [[summary, summary], ...], "records": {"credit_still_coming": [record, ...], "nothing_coming": [record, ...], "nothing_earned_yet": [record, ...]}}
  For example, for the Episode copy_lines, which settles how to copy every line of todo.txt into done.txt in the folder it is given as {"folder": ...}, whose go returns {"account", "failure", "measurement": {"exit_code", "output", "todo", "done", "copied"}, "nothing_done"}, whose summary is what it was given with "measurement" (its go added), "last_account", "last_failure" and "how", whose estimator reads the lines todo.txt holds from the latest measurement, and whose parent counts the claim "lines copied", which it accepts as {"claim": ...}; with "claims" [{"name": "lines copied", ...}] given, this check passes all ten checks:
  """
    + json.dumps(EXAMPLE_CHECK, ensure_ascii=False)
    + """

Your credit is the checks the folder passed when they were last made, after the last sitting or by the last check. Neither choice comes first: have a sitting when there is work to do on the folder, and check when there are inputs worth trying.
You are shown what you were given, each file of the folder as the last go left it with whether it loads, the checks made last with what they saw, the made-up inputs of your latest check ("made_up", which code uses again after every sitting), and the last sitting: what it was to work on, which files it changed, its account and why it failed, if it did. When an answer of yours could not be used, the go that asked for it did nothing, and what you gave stands with why it was refused under "rejected".
Answer with one JSON object and nothing else.
"""
)


# -- what the model is shown ---------------------------------------------------


def _json(value: Any) -> str:
    return json.dumps(value, indent=2, ensure_ascii=False, default=str)


def _first_paragraph(thing: Any) -> str:
    return " ".join((inspect.getdoc(thing) or "").split("\n\n")[0].split())


# What a tool's call shows for a parameter whose name alone does not say what to give.
SHOWN_ARGUMENTS = {"toolsets": '["file", "terminal"]'}

_POSITIONAL = (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)


def _call(name: str, tool: Any) -> str:
    """The call a task makes of a library tool: the arguments it must be given, in order."""

    needed = [
        SHOWN_ARGUMENTS.get(parameter.name, parameter.name)
        for parameter in inspect.signature(tool).parameters.values()
        if parameter.kind in _POSITIONAL and parameter.default is inspect.Parameter.empty
    ]
    return f'await tools["{name}"]({", ".join(needed)})'


def _described(module: Any, name: str, thing: Any) -> str:
    """The line that imports ``name`` from its module, then how a task uses it, then its signature and docstring."""

    imported = f"from {module.__name__} import {name}"
    if inspect.isclass(thing):
        return (
            f"{imported}\n    caught in task.py, not bound in TOOLS: except {name} as rejection:\n"
            f"    class {name}{inspect.signature(thing)}: {_first_paragraph(thing)}"
        )
    kind = "async def" if inspect.iscoroutinefunction(thing) else "def"
    doc = (inspect.getdoc(thing) or "").replace("\n", "\n      ")
    return f"{imported}\n    {_call(name, thing)}\n    {kind} {name}{inspect.signature(thing)}: {doc}".rstrip()


def _module_block(module: Any, names: tuple[str, ...]) -> str:
    shown = "\n".join(f"  {_described(module, name, getattr(module, name))}" for name in names)
    return f"{module.__name__}: {_first_paragraph(module)}\n{shown}"


def _library() -> str:
    blocks = [_module_block(importlib.import_module(name), names) for name, names in LIBRARY.items()]
    return (
        "THE LIBRARY TOOLS\n\n"
        "episode.py imports each of these with the line shown first under it, which imports the function from its "
        "module, and binds it in TOOLS; go calls it as the line under that shows. For example, from "
        "gpal.episodic_workflow.episode_support.sitting import sitting imports the function sitting, while from "
        "gpal.episodic_workflow.episode_support import sitting imports the module sitting, which cannot be called. "
        "They are: the sitting, one exact command with no model, asking the model, and the printed-number "
        "functions. "
        'sitting(text, toolsets) returns {"account": the model\'s closing account, "calls": every tool call with its '
        'arguments and result, "commands": [{"command", "exit_code", "output"}, ...], "failure": None, or why the '
        'sitting did not finish}; toolsets are names of the repository\'s tool sets, ["file", "terminal"] or '
        '["file"], and the sitting acts in the run\'s working folder. When a sitting ends, whatever it started has '
        'ended. run_command(command) runs that one command in the run\'s working folder and returns {"command", '
        '"exit_code", "output"}; an Episode you design uses it to measure, never to take a step that cannot be '
        "undone. ask_model asks the model once; the last thing it is given, form, is the form of one answer as a "
        "JSON schema, which goes to the model service with the question, and A HANDS-ON EPISODE shows a whole call. "
        "printed_by is what a parent's code uses on a row: given the go, counted from 1, it finds the last "
        "command of that go that printed the number and whose own text does not hold it.\n\n" + "\n\n".join(blocks)
    )


def _contract() -> str:
    lines = []
    for file, names in PARTS.items():
        lines.append(file)
        lines += [f"  {name}: {NAME_MEANINGS.get(name, 'see the example folder')}" for name in names]
    only_with_children = " and ".join(PARTS_FOR_CHILDREN)
    return (
        "THE FILES OF AN EPISODE FOLDER\n\n"
        f"Each file defines these names. {only_with_children} are written only when the Episode has or builds "
        "children of its own.\n\n" + "\n".join(lines) + "\n\n" + FORMS
    )


def _example() -> str:
    shown = "\n\n".join(f"----- {EXAMPLE_NAME}/{path} -----\n{text}" for path, text in EXAMPLE.items())
    return (
        "THE EXAMPLE FOLDER\n\nA complete small hands-on Episode, shown file by file. Its question is not yours; "
        f"it shows how the parts fit together.\n\n{shown}"
    )


def _claims(given: dict[str, Any]) -> str:
    if "claims" not in given:
        return ""
    named = "\n".join(f'- "{claim["name"]}": {claim["meaning"]}' for claim in given["claims"])
    return (
        "\n\nTHE CLAIMS ITS PARENT COUNTS\nA number for one of these is counted only in row form (see NUMBERS A PARENT "
        f"COUNTS):\n{named}"
    )


def _goal(given: dict[str, Any]) -> str:
    return (
        f"WHAT THIS EPISODE MUST SETTLE\n{given['settle']}\n\n"
        f"WHAT ITS PARENT NEEDS BACK, AND WHAT IT WILL DO WITH IT\n{given['parent_needs']}\n\n"
        f"WHAT IS ALREADY KNOWN\n{given['known']}" + _claims(given)
    )


def _revision(given: dict[str, Any], source: Path | None) -> str:
    if source is None:
        return ""
    began = (
        f"The folder began as a copy of {source}, the folder of an Episode that has run."
        if source.is_dir()
        else f"It was to start from {source}, but no folder is there, so it starts empty."
    )
    went_wrong = given.get("went_wrong", "(the parent did not say)")
    return (
        f"THIS IS A REVISION\n\n{began} What went wrong with its last run:\n{went_wrong}\n"
        "The revised folder is a new Episode under a new name, with a fresh record. Change what that run showed to "
        "be wrong; the new Episode knows what the earlier one found only if its own files or its message say so.\n"
    )


# What a file's "loads" in the summary says: a part loads or does not; any other file is no part of the folder's own.
_LOADS = {True: "loads", False: "does not load", None: "not one of the parts; loaded when a part imports it"}


def _file_block(name: str, file: str, seen: dict[str, Any]) -> str:
    text = seen["text"] if seen["text"] is not None else "(the file is not there)"
    return f"----- {name}/{file} ({_LOADS[seen['loads']]}) -----\n{text}"


def _standing(summary: dict[str, Any]) -> str:
    """The folder's files as the last go left them, then everything else of the summary but what was given."""

    name = summary["given"]["name"]
    files = summary["files"]
    blocks = "\n\n".join(_file_block(name, file, seen) for file, seen in files.items()) or "(the folder holds no files yet)"
    rest = {part: value for part, value in summary.items() if part not in ("given", "files")}
    return (
        "WHERE THE FOLDER STANDS\n\nEach file of the folder as the last go left it, and whether it loads:\n\n"
        f"{blocks}\n\n{_json(rest)}"
    )


def _sitting_text(summary: dict[str, Any], folder: Path, source: Path | None, work_on: str) -> str:
    given = summary["given"]
    sections = (
        EPISODE,
        PART.format(folder=folder),
        _goal(given),
        _revision(given, source),
        BUILDING,
        REPORTING,
        _contract(),
        COMMISSIONING,
        NUMBERS,
        HANDS_ON,
        PLANNING,
        _library(),
        _example(),
        _standing(summary),
        f"THIS SITTING\n\n{work_on}",
        ENDING,
    )
    return "\n\n".join(section.rstrip() for section in sections if section)


def _choosing() -> str:
    """What the model that chooses each go is told: the two choices, then the contract of a folder."""

    return "\n\n".join(section.rstrip() for section in (CHOOSING, _contract(), COMMISSIONING))


def _shown(summary: dict[str, Any]) -> str:
    return f"WHAT YOU WERE GIVEN\n{_json(summary['given'])}\n\n{_standing(summary)}"


# -- the folder ---------------------------------------------------------------


def _folder(given: dict[str, Any]) -> Path:
    return (Path(given["directory"]) / given["name"]).resolve()


def _copy(source: Path | None, folder: Path) -> None:
    """A revision starts as a copy of the folder it revises; the copy is made once, before the folder exists."""

    if source is not None and source.is_dir() and not folder.exists():
        shutil.copytree(source, folder, ignore=shutil.ignore_patterns("__pycache__"))


def _wrote(summary: dict[str, Any], after: dict[str, str]) -> dict[str, str | None]:
    """Each file the sitting wrote, changed or removed, by its path inside the folder, with its text in ``after``
    (None when removed).

    It is seen against the folder as the last go left it, which the summary
    holds, and not against the disk before the sitting: a sitting made again
    after a cut finds on the disk whatever the cut-off attempt wrote, and that
    is this go's writing too.
    """

    before = {path: seen["text"] for path, seen in summary["files"].items() if seen["text"] is not None}
    return {path: after.get(path) for path in sorted(set(before) | set(after)) if before.get(path) != after.get(path)}


# -- the choice ---------------------------------------------------------------


def _text(value: dict[str, Any], name: str) -> str:
    if not isinstance(value.get(name), str) or not value[name].strip():
        raise Rejection("missing_part", name, f'"{name}" is a sentence of text')
    return value[name].strip()


def _list_of(value: dict[str, Any], name: str, admits: Any, what: str) -> list[Any]:
    items = value.get(name)
    if not isinstance(items, list) or not all(admits(item) for item in items):
        raise Rejection("malformed_part", name, f'"{name}" is a list of {what}')
    return items


def _object(value: dict[str, Any], name: str, what: str) -> dict[str, Any]:
    if not isinstance(value.get(name), dict):
        raise Rejection("malformed_part", name, f'"{name}" is {what}')
    return value[name]


def _number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _entry(entry: Any) -> bool:
    return (
        isinstance(entry, dict)
        and isinstance(entry.get("go"), int)
        and _number(entry.get("credit_before"))
        and _number(entry.get("credit_after"))
        and isinstance(entry.get("outcome"), dict)
    )


def _record(record: Any) -> bool:
    return isinstance(record, list) and bool(record) and all(_entry(entry) for entry in record)


def _records(value: dict[str, Any]) -> dict[str, list[Any]]:
    records = value.get("records")
    if (
        not isinstance(records, dict)
        or not records
        or any(kind not in RECORD_KINDS for kind in records)
        or not all(isinstance(group, list) and all(_record(record) for record in group) for group in records.values())
    ):
        raise Rejection(
            "malformed_part",
            "records",
            f'"records" is an object whose keys are among {", ".join(RECORD_KINDS)}, each holding a list of records, '
            'each record a non-empty list of entries {"go": whole number, "credit_before": number, "credit_after": '
            'number, "outcome": {...}}',
        )
    return records


def _admit_sitting(value: dict[str, Any]) -> dict[str, Any]:
    return {"choice": "sitting", "why": _text(value, "why"), "work_on": _text(value, "work_on")}


def _admit_check(value: dict[str, Any]) -> dict[str, Any]:
    more_established = _list_of(value, "more_established", lambda item: isinstance(item, dict), "summaries, each a JSON object")
    if len(more_established) < 2:
        raise Rejection("malformed_part", "more_established", "credit rising along a list needs at least two summaries in it")
    return {
        "choice": "check",
        "why": _text(value, "why"),
        "asked": _list_of(value, "asked", lambda item: isinstance(item, str) and item.strip(), "piece names"),
        "given": _object(value, "given", "an object of the pieces a parent's message would give, by name"),
        "outcomes": _list_of(value, "outcomes", lambda item: isinstance(item, dict), "outcomes of goes, each a JSON object"),
        "more_established": more_established,
        "unrelated_pairs": _list_of(
            value,
            "unrelated_pairs",
            lambda item: isinstance(item, list) and len(item) == 2 and all(isinstance(side, dict) for side in item),
            "pairs, each a list of two summaries",
        ),
        "records": _records(value),
    }


_ADMIT = {"sitting": _admit_sitting, "check": _admit_check}

# The form of one answer, sent to the model service with the question: asked only for "a JSON object", a model
# that opens every reply with a sentence about what it will do next gave that sentence as the object, and no
# choice. The choice names are read from the table the admitter reads, so the two cannot drift apart. What else
# each choice must hold is left to the admitter, and further keys are not forbidden.
ANSWER_FORM = {
    "type": "object",
    "properties": {"choice": {"type": "string", "enum": list(_ADMIT)}, "why": {"type": "string"}},
    "required": ["choice", "why"],
}


def _admit_choice(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict) or value.get("choice") not in _ADMIT:
        raise Rejection("unknown_choice", "choice", f'the answer is one JSON object whose "choice" is one of {sorted(_ADMIT)}')
    return _ADMIT[value["choice"]](value)


# -- checking the folder ---------------------------------------------------------


def _summaries(made_up: dict[str, Any]) -> list[Any]:
    """Every made-up summary of a check: those in more_established, then each of every unrelated pair."""

    return [*made_up["more_established"], *(summary for pair in made_up["unrelated_pairs"] for summary in pair)]


def _message(made_up: dict[str, Any], given: dict[str, Any]) -> dict[str, Any]:
    """The made-up message the chain starts from: what this Episode was given to settle, with the made-up asked and given."""

    return {"settle": given["settle"], "for": given["parent_needs"], "asked": made_up["asked"], "given": made_up["given"]}


def _checks_of(given: dict[str, Any]) -> tuple[str, ...]:
    """The checks made of this design: CHECKS, and reports_rows when the parent's message gave claims."""

    return (*CHECKS, CLAIMS_CHECK) if "claims" in given else CHECKS


async def _checked(tools: dict[str, Any], folder: Path, given: dict[str, Any], made_up: dict[str, Any] | None) -> dict[str, Any]:
    """What each check saw of the folder as it stands: the three that need only the folder, and the others of this
    design on ``made_up`` when there are made-up inputs."""

    path = str(folder)
    arguments: dict[str, tuple[Any, ...]] = {name: (path,) for name in ALWAYS}
    if made_up is not None:
        message = _message(made_up, given)
        arguments |= {
            "runs_its_own_chain": (path, message, made_up["outcomes"], made_up["asked"]),
            "a_go_can_be_made": (path, message, made_up["outcomes"]),
            "credit_responds": (path, made_up["more_established"], made_up["unrelated_pairs"]),
            "estimator_behaviour": (path, made_up["records"]),
            "asked_is_offered": (path, made_up["asked"]),
            "report_is_a_report": (path, _summaries(made_up), made_up["asked"]),
        }
        if "claims" in given:
            names = [claim["name"] for claim in given["claims"]]
            arguments[CLAIMS_CHECK] = (path, _summaries(made_up), made_up["asked"], names)
    made = {name: await tools[name](*arguments[name]) for name in _checks_of(given) if name in arguments}
    return {name: {part: found[part] for part in ("passed", "seen", "reason")} for name, found in made.items()}


def _in_words(checks: dict[str, Any], given: dict[str, Any]) -> str:
    """How many checks passed, why each other did not, and which were not made for want of made-up inputs."""

    passed = sum(1 for found in checks.values() if found["passed"])
    lines = [f"{passed} of {len(checks)} checks made passed."]
    lines += [f"{name} not passed: {found['reason']}" for name, found in checks.items() if not found["passed"]]
    waiting = [name for name in _checks_of(given) if name not in checks]
    if waiting:
        lines.append(f"Not made: {', '.join(waiting)}; they try the folder on made-up inputs, and no check go has given any yet.")
    return "\n".join(lines)


# -- carrying the choice out ---------------------------------------------------


async def _sitting(choice: dict[str, Any], summary: dict[str, Any], tools: dict[str, Any], folder: Path, source: Path | None) -> dict[str, Any]:
    text = _sitting_text(summary, folder, source, choice["work_on"])
    out = await tools["sitting"](text, list(DESIGN_TOOLSETS))
    after = contents(folder)
    wrote = _wrote(summary, after)
    checks = await _checked(tools, folder, summary["given"], summary["made_up"])
    return {
        "did": "sitting",
        "why": choice["why"],
        "work_on": choice["work_on"],
        "account": out["account"],
        "failure": out["failure"],
        "wrote": wrote,
        "loads": part_loads(folder, after),
        "checks": checks,
        "checked": _in_words(checks, summary["given"]),
        "nothing_done": not wrote,
    }


async def _check(choice: dict[str, Any], summary: dict[str, Any], tools: dict[str, Any], folder: Path, source: Path | None) -> dict[str, Any]:
    made_up = {part: choice[part] for part in MADE_UP}
    checks = await _checked(tools, folder, summary["given"], made_up)
    return {
        "did": "check",
        "why": choice["why"],
        "checks": checks,
        "checked": _in_words(checks, summary["given"]),
        "made_up": made_up,
        "nothing_done": False,
    }


_CARRY_OUT = {"sitting": _sitting, "check": _check}


async def go(summary: dict[str, Any], tools: dict[str, Any], children: Any) -> dict[str, Any]:
    """One go: the model chooses a sitting on the folder, which code checks at once, or a check of it, and it is carried out.

    An answer that cannot be used makes a go that did nothing, holding what the
    model gave and why it was refused.
    """

    # This Episode takes no step that cannot be undone, and its summary already shows every file as the last go
    # left it, so what a cut-off attempt at this go began is no part of what it shows or does.
    summary = {part: value for part, value in summary.items() if part != "interrupted"}
    given = summary["given"]
    folder = _folder(given)
    source = source_folder(given)
    # The summary already shows the folder being revised as the folder before the first go.
    _copy(source, folder)
    try:
        choice = await tools["ask_model"](ROLE, _choosing(), _shown(summary), _admit_choice, ANSWER_FORM)
    except Rejection as rejection:
        return {
            "did": "nothing",
            "nothing_done": True,
            "rejected": {"gave": rejection.rejected, "why": f"{rejection.detail} (at {rejection.where})"},
        }
    return await _CARRY_OUT[choice["choice"]](choice, summary, tools, folder, source)
