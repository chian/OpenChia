"""The task of the Episode that designs one child Episode folder: each go is a sitting on the folder or a check of it.

Which of the two a go is, the model chooses from where the folder stands, and
it is shown the contract of a folder to choose by. A sitting is the
repository's own agent loop with the "file" tool set: it reads, writes and
changes the files of that one folder and gives its account; which files it
changed is seen by code, from the folder before and after. A check is code
trying the folder with the checks of ``gpal.episodic_workflow.episode_support.episode_folder_checks``
on inputs the model made up, so what a sitting did is seen by code and not
only by what its account says. An answer of the model that cannot be used
makes a go that did nothing, holding what was given and why it was refused,
so the next go can show it.

A sitting keeps nothing between sittings, so every sitting is given the whole
text: what an Episode is, the question, the contract of a folder, the example,
and the folder's files as they stand, read by code. Every word this Episode
says to the model is its own and lives here, so it can be tuned without
touching any other Episode. What must match the system is read at run time:
the files an Episode folder has come from ``method_loop.episode_folder.PARTS``,
the kinds of made-up record the estimator check takes from ``RECORD_KINDS``,
and each library tool is described from its own signature and docstring.
EXAMPLE is one complete small Episode folder, held here as text and shown to
the sitting file by file.
"""

from __future__ import annotations

import importlib
import inspect
import json
import math
import shutil
from pathlib import Path
from typing import Any

from gpal.episodic_workflow.episode_support.episode_folder_checks import RECORD_KINDS
from gpal.episodic_workflow.episode_support.model_asking import Rejection
from method_loop.episode_folder import PARTS, PARTS_FOR_CHILDREN

from .messages.internal_summary import internal_summary

ROLE = "design_child.choice"

# The tool set a design sitting gets: it reads and writes the folder and runs nothing.
DESIGN_TOOLSETS = ("file",)

# The checks a check go makes, in the order they are made.
CHECKS = (
    "folder_loads",
    "runs_its_own_chain",
    "credit_responds",
    "estimator_behaviour",
    "asked_is_offered",
    "report_is_a_report",
)

# The library tools a built Episode may bind in its TOOLS, by module.
LIBRARY = {
    "gpal.episodic_workflow.episode_support.sitting": ("sitting",),
    "gpal.episodic_workflow.episode_support.terminal_command": ("run_command",),
    "gpal.episodic_workflow.episode_support.model_asking": ("ask_model", "Rejection"),
    "gpal.episodic_workflow.episode_support.printed_numbers": ("printed_by", "where_printed", "traced", "numbers_in"),
}
# What each name a folder file defines is, exactly. The files and which names each must define come from PARTS.
NAME_MEANINGS = {
    "GOAL": "text: what is being settled, and what will show that it has been",
    "RESULT": "text: the form of what it comes back with",
    "go": (
        "async def go(summary, tools, children) -> dict: one go at the task, returning that go's outcome as a JSON "
        "dict. A go does the Episode's own work with its tools, or it commissions children by returning "
        '"commission" (see A GO THAT COMMISSIONS CHILDREN). "nothing_done": True in it says the go did nothing; '
        "that does not end the Episode"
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
        "child, once that child's run has ended. goes are the outcomes of that child's goes in order, for code that "
        "checks a number against the command that printed it (printed_by); never show them whole to a model"
    ),
    "TOOLS": (
        'dict name -> function: the library tools its task uses, bound by name; go calls each as await tools["name"]'
        "(...). The folder imports nothing of another Episode"
    ),
}

EPISODE = """\
WHAT AN EPISODE IS

An Episode is a bounded attempt to settle one question when nobody knows in advance how to settle it. It has to try something, look at what came back, and adjust. It has these parts, and it owns every one of them.

- Goal: what is being settled. It fixes a direction, so any piece of work can be judged as toward it or away from it.
- Task: how this Episode works on its goal. This is the part that repeats, and its form belongs to the Episode. One go at a hands-on task is a sitting of work: look, write, run, read what came out, fix, and come back with something that bears on the question. A go may instead commission child Episodes, each with its own question.
- Credit: its own measure of how much is now established that was not before. Finding out that an approach fails counts.
- Yield estimator and stop: when another go is not worth it. The estimator fits a formula, with settings that can be tuned, to how credit has been coming, and judges what one more go would likely add. The stop rule reads that judgement. The Episode ends by its own evidence: never because a model says "done", never because a counter ran out.
- Messages. A child Episode is sent one message when it is commissioned: what its parent needs settled, what the parent will do with the result, and what it is given. It works, go after go, until its own stop rule ends it, and then sends one report: what was found, what could not be settled and why, and what it needs. Then that run is over. A child can never ask its parent anything; what it lacked goes in its report. The parent responds only by what it commissions next, and a new commission is a new run that starts from nothing but its message.
- To itself, between goes, an Episode keeps only what its next choice needs.

A child's whole run is one go of its parent: the system runs the child to its own end inside that go and comes back with what came of it. Nobody supervises an Episode; its credit and its yield estimator do. What it can do is what its own files bind from the library, and what it knows is its goal and what its parent's message tells it.

An example. Goal: which of the three tokenizers in tok/ gives the lowest error on the held-out files, and by how much. Task: each go is a sitting that reads, writes and runs code in the run's working folder, and then the Episode's own measuring command. Credit: how many of the three have an error that the measuring command printed, with a little for a tokenizer found not to run at all. Estimator: it fits how fast credit has been rising and expects the next go to add about what recent goes added; the stop rule ends the Episode when that expected gain is below what one more measured tokenizer would be worth. Report: the three errors, the winner, and anything that blocked a measurement, with what would unblock it.

Every Episode can be tuned on its own. Episodes share only library tools, each bound by name; no Episode inherits from another, and the words an Episode's task says to a model are its own, written for its question. An Episode is found by its folder, and its children are folders. The same shape holds at every depth. Running the goes, recording them and carrying messages is the system's job; the Episode supplies the judgement its question needs.
"""

PART = """\
YOUR PART

You are writing one Episode's folder: {folder}
Your work in this sitting is the files of that one folder. You have file tools only: you can read, write, change and search files, and you cannot run a command. You do not run the Episode either: the system loads the folder, sends it the one message from its parent, runs its goes one after another, after every go reads its credit, fits its estimator and asks its stop rule, and when the stop rule ends it, sends its report up.

You keep nothing from earlier sittings. What they did is in the folder's files, each shown below as it stands, and what came of it is below too: the account the last sitting gave and what code saw when it last checked the folder. The checks load every file; drive the folder's own files in the order a run drives them (read_from_parent on a made-up message, internal_summary on made-up outcomes, credit on each summary, final_to_parent at the end) and say where that chain breaks or what one file writes that the next cannot read; call credit on made-up summaries to see that it rises with what is established and ignores what is not; walk the estimator over made-up records to see that it stops when nothing more is coming and not before, and that its fit follows the credits in the record and not only how many goes there were; compare what the parent will ask for with OFFERS; and call final_to_parent on the made-up summaries to see that what it returns is a report a run takes. So write each function to be tried on its own: for example, credit called on two made-up summaries, one further along than the other, gives the further one more.
"""

BUILDING = """\
SETTLING EACH PART FOR THIS QUESTION

Building a child Episode is settling each of its parts for its own question and writing them as its folder. Nothing is inherited: each part is thought out for this goal, though the same form as another Episode's is fine when it suits this goal too.

The goal names what is to be settled and what will show that it has been. "Improve the parser" names an activity: every go is toward it and nothing tells a good go from a bad one. "Does the parser handle every file in samples/, shown by a run over all of them that reports none failing" names a question and the evidence that answers it. Give the Episode the question, and let the looking, weighing and choosing be its own.

Credit is how the Episode, and its parent, tell a good go from a bad one. Credit that pays the same whatever was done, for a file existing or a command having run, cannot tell them apart. Credit reads the thing the goal is about: how much of it is measured, or how good it is, by the task's own rule where the task gives one, and from numbers the Episode's own commands printed.

The first goes of an Episode are often spent looking, before anything can be credited. An estimator fitted to those goes alone says nothing can be earned and stops the Episode while it is still working; think about what the estimator should expect before the record can tell it anything, and how much of the record it takes to change that. The estimator fits the credits in the record: two records just as long, one with credit rising and one flat, must not give the same answer. A stop rule that ends the Episode after so many goes counts goes, and that is no estimator.

A child Episode knows its goal and what its message gives it, and nothing else. What helps it choose well is what its parent knows that its question needs: what is asked for and how it will be judged, where things are, what was tried before and what came of it. A revised design is a new Episode under a new name and knows nothing of the earlier one unless its files or its message say so.
"""

REPORTING = """\
ONE REPORT, AT THE END

A child reports only at its end, and it can never ask its parent anything, so its report is the one thing its parent learns from that run. The parent decides from it alone what to commission next. So the report carries:
- in "found": what was found, as values the Episode's own code read from what its commands printed;
- in "not_settled": each asked piece that could not be settled, with why;
- in "needs": what it would take to go further, each with why, said so that the parent can put it in the message of its next commission.
The report is exactly these three parts and nothing else, and every asked piece is in "found" or in "not_settled". A report with any other part (an account, say), or that leaves an asked piece out, is refused, and so is a run that raises in one of the folder's files or gets an answer from one of its functions in a form a run cannot take: that run then fails, and its parent receives only that it failed and why, never what it found. Anything worth saying beyond the asked pieces goes inside a piece of "found" that OFFERS lists.
For example, an Episode that found no todo.txt where it was told to look reports the need {"what": "the directory where todo.txt is, given as \\"directory\\" in a new run", "why": "lists/ holds no todo.txt; the measuring command printed: todo.txt missing"}. A new run starts with a fresh record and knows only what its message gives it, so an Episode that may be run again does well to accept a piece for what was learned before (for example "known") and to show it to its sittings.
"""

FORMS = """\
A message to an Episode is {"settle": what the sender needs settled, "for": what it will do with the result, "asked": [names of pieces of the receiver's OFFERS], "given": {piece: value, for pieces of the receiver's ACCEPTS}}.
A report from an Episode is {"found": {piece: value}, "not_settled": {piece: why it could not be settled}, "needs": [{"what": what is needed, "why": why}]}, with those three parts and no other. Every asked piece is in "found" or in "not_settled", and every piece reported is in OFFERS. It is sent once, when the Episode's stop rule ends it; a report in any other form is refused, and the run that sent it fails.
A record entry, one for each go, in order: {"go": the go's number, counted from 1, "credit_before": credit before it, "credit_after": credit after it, "outcome": the go's outcome as recorded}.
Tools are plain library functions bound by name in TOOLS; go calls each as await tools["name"](...), and they return JSON dicts. What belongs to the whole run (the model, the run's working folder, the settings) they fetch for themselves, so a task passes none of it.
The folder's files are loaded as that Episode's own private package. A file may import another file of the same folder relatively (for example, in task.py: from .credit import credit), and never a file of another Episode; what two Episodes both need is a library tool each binds by name.
"""

COMMISSIONING = (
    """\
A GO THAT COMMISSIONS CHILDREN

A go does the Episode's own work with its tools, or it commissions children; it never holds a running child. To commission, the go returns its outcome with "commission": a list of {"child": a child's name, "request": {...}}, one or several. For example:
    return {"why": "each tokenizer is measured on its own", "commission": [{"child": "measure", "request": {"directory": "tok/bpe"}}, {"child": "measure", "request": {"directory": "tok/char"}}]}
The system then carries the commission out as part of that same go. For each child it makes the one message with msg_to_child(child, summary, request), checks it against what the child accepts, runs the child until its own stop rule ends it (several commissioned together run at once), checks its report, and reads it with read_from_child(child, report, summary, goes). The go's recorded outcome is what go returned without "commission", plus "commissioned": a list holding, for each child, {"child", "request", "taken": what read_from_child took}, or {"child", "request", "failed": in plain words, the Episode, the file where known, and what was seen} when that child's run failed by its own doing (its folder does not load, its message or report is refused, one of its files raises). A failed child does not end its parent: the parent's internal_summary reads "commissioned" from its outcomes, and its next go chooses what to commission next. Credit is read, the record entry made and the estimator fitted after the whole go, the children included.
children, the third argument of go, is information only: children.names() lists the child Episodes there are (folders inside the Episode's own folder and inside children.folder, read again before every go); children.folder is the directory where this Episode may write new child Episode folders during this run; children.goes(name) gives the outcomes of that child's last run, which has ended. It has no way to run, start, wait for, stop or reach a child. An Episode with no children is handed the same object and leaves it alone.
An Episode that commissions children also has """
    + " and ".join(PARTS_FOR_CHILDREN)
    + """. Its control over a child is the message: msg_to_child gives what that child's question needs and no more, never the whole of what the parent was told, and never how to take a step that cannot be undone.
"""
)

NUMBERS = """\
NUMBERS A PARENT COUNTS

A parent that keeps claims (quantities the task says the work is judged on; the root Episode keeps them) names them in its message, and a report gives a number for one as a row {"claim": the claim's name, "value": the number, "go": the go, "command": the command} inside a found piece. "go" is the go of the Episode's own run, counted from 0 (the first go is 0: the position of its outcome among the outcomes internal_summary is given), and "command" is the position, counted from 0, of the command in that go's outcome's "commands" whose output printed the number. For example: "found": {"error_on_heldout": {"claim": "held-out error", "value": 0.142, "go": 2, "command": 4}} says the fifth command of the third go printed 0.142.
The parent's code counts the number only when that one command printed it and the command's own text does not hold it (printed_by in gpal.episodic_workflow.episode_support.printed_numbers). A number written in an account, in the report, or in the command that printed it (as in echo 0.142) counts for nothing, and so does a number another command printed. So every go's outcome holds "commands", every command the go ran as {"command", "exit_code", "output"}, in the order they ran, and the Episode's code reads the number, and where it stood, from that output.
"""

HANDS_ON = """\
A HANDS-ON EPISODE

Most Episodes worth writing work hands-on in the run's working folder. Such an Episode's go is one sitting (the library tool sitting): its task writes the text the sitting is given, saying what the Episode is settling and where it stands, and calls await tools["sitting"](text, ["file", "terminal"]). In the sitting the model looks, writes, runs, reads what came out, fixes, and gives its account. A sitting keeps nothing from one sitting to the next: the Episode's memory is its own summary, and its task puts into the text what the next sitting needs of it.

The go's measurement is taken by code from what a command printed. After the sitting, the task runs the Episode's own measuring command itself, await tools["run_command"](command), and reads the numbers from its output. The outcome holds the account; "commands", the sitting's commands and then the measuring command, each as {"command", "exit_code", "output"}; "failure"; the measurement, with the position of the measuring command among "commands"; and "nothing_done". Its credit rests on the measurement, not on what the account says. The example folder further down is such an Episode.

The words its task gives the sitting are its own, written for its question. Habits that serve every hands-on sitting, which the example's task says in its own words (the first two hold for you in this sitting too):
- Look before you change anything: read the files and what earlier sittings left, so you know what is there.
- Build on the files already there. Change what needs changing; do not start over beside work that already runs.
- Run what you made and read what it printed before you say it works. "It should work" is not a result.
- When a command fails, read the error and act on what it says before trying something else.
- In the account, say what was shown and how: the command and what it printed. Say what was hoped or expected only as that, and say what is still unknown.

A task that asks the model for a choice uses ask_model, which asks once and returns the admitted answer or raises Rejection carrying what the model gave. The task turns a rejection into a go that did nothing, for example:
    except Rejection as rejection:
        return {"nothing_done": True, "rejected": {"gave": rejection.rejected, "why": rejection.detail}}
and its internal_summary keeps the last "rejected", so the next go shows the model what was refused and why.

Whatever an Episode is, these hold for it. Its estimator fits a formula to how credit has been coming and never counts goes; nothing else stops it: no limit on goes, cost or time, and no rule that forces or forbids a choice. It credits its own work. Any fact its task shows a model is worked out by its code, and its words to the model are plain, with an example where an idea is new.
"""

PLANNING = """\
AN EPISODE THAT WORKS OUT A STEP THAT CANNOT BE UNDONE

Some tasks hold a step that cannot be taken back, or that uses up something there is only so much of: handing in the final answer, deleting data, using one of the five runs an instrument allows. No child Episode ever takes such a step, and no message tells a child how to take it. The root Episode takes it itself, and decides when; a child works out what the best move is. So when the question you were given is what the best move is, design the Episode this way:
- Its task builds something that runs over the whole remaining course of the task (a simulation, a model fitted to what has been measured, or the logic worked out in a program) and runs it, so the move is chosen from what that program printed and not from a guess. For example, to choose which of three settings to spend the last two instrument runs on, it writes a program that plays out each choice of two over the measurements so far and prints the expected best result for each.
- Its sittings prepare the step and do not take it: the files the step needs, written where the step will find them, and the one command that takes it, which the sitting writes down and does not run.
- It ends, by its own stop rule like any Episode, with a report of the exact step, prepared and ready, and beside it what it expects to come of it, as rows for numbers its own program printed.
For example, its report's found might hold {"step": {"files": ["final/settings.json"], "command": "cd final && python submit.py settings.json"}, "expected": {"claim": "held-out error", "value": 0.131, "go": 3, "command": 1}}, where 0.131 is a number the second command of its fourth go printed when its program played that step out.
The root reads that report and decides whether and when to take the step. When it does, it runs that one command itself, and what the command printed then stands beside what the child expected.
"""

ENDING = """\
WHEN YOU HAVE DONE

End with your account: what the folder now holds, a line for each file; what you changed in this sitting and why; and what you are unsure of, for the checks to look at. If the folder needs nothing further, change nothing and say why.
"""

CHOOSING = (
    """\
You are the Episode that designs one child Episode folder for its parent. Each go of yours is one of two choices. Make the one for this go now.

- sitting: the model works on the folder for one sitting with file tools only: it reads, writes and changes the folder's files and gives its account. It runs nothing; trying the folder is the other choice. A sitting keeps nothing from earlier sittings, so it is shown what you were given, what an Episode is, the contract of a folder (below), an example folder, each file of the folder as it stands, the last checks, what the last sitting was to work on and what it said, and what you say here. You say what this sitting should work on.
  {"choice": "sitting", "why": "one sentence", "work_on": "what this sitting should do to the folder"}
  For example: {"choice": "sitting", "why": "credit.py does not load", "work_on": "credit.py fails to load because it uses math without importing it. Fix that, and make sure credit gives more to a summary further along than to one behind it."}
- check: code tries the folder as it stands, and you see what it saw. These checks are made, every one each time:
  folder_loads: every file loads and defines what it must.
  runs_its_own_chain: the folder's own files are driven in the order a run drives them. Its read_from_parent reads a message made of what you were given to settle, what your parent needs, your "asked" and your "given"; then its internal_summary is worked out on what that gave with the first k of your "outcomes", for every k from none to all, and credit is read on each summary; then final_to_parent is called on the last summary with "asked", and the report is judged as a run judges one. It says where that chain breaks, or what one file writes that another cannot read.
  credit_responds: credit is asked of each summary in "more_established", which you list from least established to most, and should rise along that list; and of the two summaries of each pair in "unrelated_pairs", which differ only in something the goal does not care about, and should get the same credit.
  estimator_behaviour: fit and should_stop are walked go by go over each made-up record in "records", as a run would walk them, and code also tries whether the fit follows the credits in a record or only how many goes it has. "records" groups the records by what each asks of the stop rule:
"""
    + "\n".join(f"    {kind}: {meaning}" for kind, meaning in RECORD_KINDS.items())
    + """
  asked_is_offered: the pieces in "asked", the ones the parent will ask the Episode for, are compared with its OFFERS.
  report_is_a_report: final_to_parent is called on each summary in "more_established" and in "unrelated_pairs", with "asked", and what it returns is judged as a run judges a report: exactly "found", "not_settled" and "needs" and no other part, every asked piece in "found" or in "not_settled", a reason for each piece not settled, each need a "what" and a "why", only pieces OFFERS lists, and JSON throughout. A run whose report is refused fails, and its parent receives only that it failed.
  "given" is what a parent's message would give the Episode: pieces of its ACCEPTS, every one of its REQUIRED among them. "outcomes" are made-up outcomes of its goes, in order, in the form the folder's go returns them. A summary is what the folder's internal_summary would return, so write each in the form that folder's internal_summary gives. A record is a list of entries, one per go in order: {"go": 1, "credit_before": 0.0, "credit_after": 1.0, "outcome": {...a made-up outcome of that go...}}. Make the records up the way you expect runs to go, with outcomes in the form the folder's go returns, since its estimator may read them.
  {"choice": "check", "why": "one sentence", "asked": ["piece", ...], "given": {piece: value, ...}, "outcomes": [outcome, ...], "more_established": [summary, summary, ...], "unrelated_pairs": [[summary, summary], ...], "records": {"credit_still_coming": [record, ...], "nothing_coming": [record, ...], "nothing_earned_yet": [record, ...]}}
  For example, for an Episode settling which of three tokenizers has the lowest error, which is given {"directory": ...}, whose go returns {"measured": {tokenizer: error}, "failed": [tokenizers that would not run], "commands": [...], "nothing_done": ...} and whose summary is {"directory": ..., "measured": {tokenizer: error}, "failed": [...]}:
  {"choice": "check", "why": "the first sitting wrote every file", "asked": ["errors", "lowest"], "given": {"directory": "tok"}, "outcomes": [{"measured": {}, "failed": [], "commands": [], "nothing_done": true}, {"measured": {"bpe": 0.12}, "failed": ["char"], "commands": [{"command": "python measure.py bpe", "exit_code": 0, "output": "bpe 0.12"}], "nothing_done": false}], "more_established": [{"directory": "tok", "measured": {}, "failed": []}, {"directory": "tok", "measured": {"bpe": 0.12}, "failed": []}, {"directory": "tok", "measured": {"bpe": 0.12, "wordpiece": 0.15}, "failed": ["char"]}], "unrelated_pairs": [[{"directory": "tok", "measured": {"bpe": 0.12}, "failed": [], "last_account": "timed bpe"}, {"directory": "tok", "measured": {"bpe": 0.12}, "failed": [], "last_account": "timed bpe again, same files"}]], "records": {"credit_still_coming": [[{"go": 1, "credit_before": 0.0, "credit_after": 1.0, "outcome": {}}, {"go": 2, "credit_before": 1.0, "credit_after": 2.0, "outcome": {}}]], "nothing_coming": [[{"go": 1, "credit_before": 0.0, "credit_after": 1.0, "outcome": {}}, {"go": 2, "credit_before": 1.0, "credit_after": 2.0, "outcome": {}}, {"go": 3, "credit_before": 2.0, "credit_after": 2.0, "outcome": {}}, {"go": 4, "credit_before": 2.0, "credit_after": 2.0, "outcome": {}}, {"go": 5, "credit_before": 2.0, "credit_after": 2.0, "outcome": {}}, {"go": 6, "credit_before": 2.0, "credit_after": 2.0, "outcome": {}}]], "nothing_earned_yet": [[{"go": 1, "credit_before": 0.0, "credit_after": 0.0, "outcome": {}}]]}}

Your credit is the checks the folder now passes, so a check is how what your sittings did gets counted. Neither choice comes first: check when you want to know where the folder stands, and have a sitting when there is work to do on it.
You are shown what you were given, each file of the folder as it stands with whether it loads, the last checks with what they saw, whether a sitting changed the folder since those checks ("changed_since_check"), and the last sitting: what it was to work on, which files it changed, its account and why it failed, if it did. When an answer of yours could not be used, the go that asked for it did nothing, and what you gave stands with why it was refused under "rejected".
Answer with one JSON object and nothing else.
"""
)


# -- the example folder ----------------------------------------------------------

EXAMPLE_NAME = "copy_lines"

EXAMPLE: dict[str, str] = {
    "goal.py": r'''"""What the copy_lines Episode settles, and the form of what it comes back with."""

GOAL = (
    "Settle how to get every line of the file todo.txt copied into the file done.txt, in the directory your "
    "parent names. Work counts as closer when more of the lines of done.txt are lines of todo.txt; it is settled "
    "when every line of todo.txt is in done.txt and the way they were copied is known. Finding out that the "
    "copying cannot be done there, for example because todo.txt is not in that directory, is also worth coming "
    "back with."
)

RESULT = (
    "How many lines of done.txt are lines of todo.txt, and how many lines todo.txt holds, as the measuring command "
    "printed them in the latest go, with the go and the command that printed them; and how the lines were copied, "
    "in the sitting's own account. What could not be settled is said with why, and what a new run would need is "
    "said with why, for example where todo.txt really is."
)
''',
    "task.py": r'''"""The copy_lines task: one go is one sitting, and then the Episode's own measuring command.

The sitting reads, writes and runs commands in the run's working folder. After
it, the task runs the measuring command itself, so the counts the Episode is
credited for come from what that command printed, not from what the account
says. The measuring command stands last in the outcome's "commands", after the
sitting's own, and the measurement says where it stands there, so a parent's
code can check a reported count against the very command that printed it.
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


def measuring_command(directory: str) -> str:
    return f"cd {shlex.quote(directory)} && {MEASURE}"


def _count(printed: str, label: str):
    """The count printed after ``label``, or None when it was not printed."""
    for line in printed.splitlines():
        parts = line.split()
        if len(parts) == 2 and parts[0] == label and parts[1].isdigit():
            return int(parts[1])
    return None


def measurement(measured: dict, command: int) -> dict:
    """What the measuring command printed, the counts read from it, and its position among the go's commands."""
    return {
        "command": command,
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
    directory = summary["directory"]
    return f"""\
You are doing one sitting of work for an Episode: a bounded attempt to settle one question by trying \
something, looking at what came back, and adjusting. You keep nothing from earlier sittings; what they did \
is in the files and in what this text tells you.

The question: how to get every line of todo.txt copied into done.txt, in the directory {directory}.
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

When you have done, the Episode runs its measuring command itself and reads the counts from what it prints, \
so you need not report them.

End with your account: what you did, what the commands you ran printed, and what you could not do and why.
"""


async def go(summary: dict, tools: dict, children) -> dict:
    """One sitting with file and terminal tools, then the measuring command, whose counts are the go's measurement."""
    out = await tools["sitting"](sitting_text(summary), ["file", "terminal"])
    measured = await tools["run_command"](measuring_command(summary["directory"]))
    commands = [*out["commands"], measured]
    return {
        "account": out["account"],
        "commands": commands,
        "failure": out["failure"],
        "measurement": measurement(measured, len(commands) - 1),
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
    "yield_estimator.py": r'''"""The copy_lines yield estimator and stop rule: a share of what is left, copied per go.

What is left at a go is the lines of todo.txt not yet copied: the lines todo.txt
holds less the credit at the go's start. Each go is expected to copy a share r
of it, and its gain is the credit it added. r is fitted to all goes so far,
pooled by lines, with a prior of `prior_lines` lines at `prior_share`, so a
first fruitless go does not end the Episode, while fruitless goes that follow
pull r toward zero and the expected gain with it.

How many lines todo.txt holds is read from each go's measurement. Before
anything has been measured it is not known, and the lines left are taken as
`left_unmeasured`. A todo.txt measured missing holds nothing to copy, so the
expected gain is zero and the Episode stops and says what it needs.
"""

FORMULA = (
    "gain of a go = credit_after − credit_before = r × lines left at its start, where lines left = lines in "
    "todo.txt − credit_before (never below zero; left_unmeasured while todo.txt has not been measured). "
    "r = (prior_share × prior_lines + Σ gains) ÷ (prior_lines + Σ lines left), over all goes so far, held between "
    "0 and 1. The next go's expected gain is r × the lines left now; the most it can add is the lines left now."
)

SETTINGS = {
    # The share a go is expected to copy before any go is seen.
    "prior_share": 0.5,
    # How many lines' worth of evidence that expectation weighs, against the lines left at the goes seen.
    "prior_lines": 4.0,
    # The lines taken as left while no go has measured todo.txt.
    "left_unmeasured": 4.0,
    # A go expected to copy fewer lines than this is not worth making. With one line left the expected gain is
    # the chance of copying it, so a go stays worth making while that chance is one in four or more.
    "worth_a_go": 0.25,
}


def _todo(outcome: dict, todo):
    """How many lines todo.txt holds after this go: what its measurement printed, or as before when it took none."""
    measured = outcome.get("measurement")
    if measured is None:
        return todo
    return measured["todo"] if isinstance(measured.get("todo"), int) else 0


def _left(todo, credit: float, settings: dict) -> float:
    if todo is None:
        return settings["left_unmeasured"]
    return max(todo - credit, 0.0)


def fit(record: list, settings: dict) -> dict:
    if not record:
        return {"fitted": False, "expected_next_gain": None, "upper": None, "share": None}
    gains = 0.0
    left = 0.0
    todo = None
    for entry in record:
        left += _left(todo, entry["credit_before"], settings)
        gains += entry["credit_after"] - entry["credit_before"]
        todo = _todo(entry["outcome"], todo)
    weight = settings["prior_lines"]
    share = (settings["prior_share"] * weight + gains) / (weight + left)
    share = min(max(share, 0.0), 1.0)
    left_now = _left(todo, record[-1]["credit_after"], settings)
    return {"fitted": True, "expected_next_gain": share * left_now, "upper": left_now, "share": share}


def should_stop(fit_result: dict, settings: dict) -> bool:
    return fit_result["expected_next_gain"] < settings["worth_a_go"]
''',
    "messages/read_from_parent.py": r'''"""What the copy_lines Episode takes from the one message that commissions it."""

ACCEPTS = {
    "directory": (
        "The directory that holds todo.txt and where done.txt is to be, as a path from the run's working folder "
        'or an absolute path, for example "lists".'
    ),
    "known": (
        "Optional: what the parent knows that bears on the copying, for example what an earlier run of this "
        "Episode found blocked it. It is shown to every sitting."
    ),
    "claim": (
        "Optional: the name of the parent's claim that the number of lines copied is shown for. When it is "
        'given, that count is reported as {"claim": that name, "value": the count, "go": the go, "command": the '
        "command that printed it}."
    ),
}

REQUIRED = ("directory",)


def _optional(given: dict, piece: str):
    value = given.get(piece)
    return value.strip() if isinstance(value, str) and value.strip() else None


def read_from_parent(message: dict) -> dict:
    """The directory, what is known or None, the claim's name or None, and what the parent will do with the result."""
    given = message["given"]
    return {
        "directory": str(given["directory"]),
        "known": _optional(given, "known"),
        "claim": _optional(given, "claim"),
        "for": message["for"],
    }
''',
    "messages/internal_summary.py": r'''"""Where the copy_lines Episode stands before a go: only what the next sitting and the report need.

That is what it was given; the latest measurement, with the go that took it
counted from 0, so a count can be reported with the go and the command that
printed it; the last account and failure; and how the lines were copied: the
account of the latest sitting that did something.
"""


def internal_summary(given: dict, outcomes: list) -> dict:
    measured = [
        {**outcome["measurement"], "go": number}
        for number, outcome in enumerate(outcomes)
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
output. A count for the parent's claim is reported as a row with the go and the
command that printed it, so the parent's code can find it in that command's
output. The Episode can never ask its parent anything, so whatever it lacked
is said here: each need says what to put in the message of a new run, so the
parent can commission one that gets further.
"""

OFFERS = {
    "copied_lines": (
        "How many lines of done.txt are lines of todo.txt, as the measuring command printed it in the latest go; "
        'when the parent named a claim, as {"claim": its name, "value": the count, "go": the go, "command": the '
        "command}, both counted from 0."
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
                f"The measuring command printed no {key} count in {summary['directory']}; it printed: {_printed(measured)}"
            )
    if "copied_lines" in found and summary["claim"]:
        found["copied_lines"] = {
            "claim": summary["claim"],
            "value": found["copied_lines"],
            "go": measured["go"],
            "command": measured["command"],
        }
    return found, not_settled


def _needs(summary: dict) -> list:
    measured = summary["measurement"]
    if measured is None:
        return []
    directory = summary["directory"]
    if measured["exit_code"] != 0:
        return [{
            "what": 'A directory where the measuring command runs, given as "directory" in a new run.',
            "why": f"In {directory} it exited with code {measured['exit_code']} and printed: {_printed(measured)}",
        }]
    todo, copied = measured["todo"], measured["copied"]
    if todo is None:
        return [{
            "what": 'The directory where todo.txt is, given as "directory" in a new run.',
            "why": f"There is no todo.txt in {directory}, so there is nothing known to copy.",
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
    "episode.py": r'''"""The library tools the copy_lines task uses, bound by name."""

from gpal.episodic_workflow.episode_support.sitting import sitting
from gpal.episodic_workflow.episode_support.terminal_command import run_command

TOOLS = {
    "sitting": sitting,
    "run_command": run_command,
}
''',
}


# -- what the model is shown ---------------------------------------------------


def _json(value: Any) -> str:
    return json.dumps(value, indent=2, ensure_ascii=False, default=str)


def _first_paragraph(thing: Any) -> str:
    return " ".join((inspect.getdoc(thing) or "").split("\n\n")[0].split())


def _described(name: str, thing: Any) -> str:
    if inspect.isclass(thing):
        return f"class {name}{inspect.signature(thing)}: {_first_paragraph(thing)}"
    kind = "async def" if inspect.iscoroutinefunction(thing) else "def"
    doc = (inspect.getdoc(thing) or "").replace("\n", "\n    ")
    return f"{kind} {name}{inspect.signature(thing)}: {doc}".rstrip()


def _module_block(module: Any, names: tuple[str, ...]) -> str:
    shown = "\n".join(f"  {_described(name, getattr(module, name))}" for name in names)
    return f"{module.__name__}: {_first_paragraph(module)}\n{shown}"


def _library() -> str:
    blocks = [_module_block(importlib.import_module(name), names) for name, names in LIBRARY.items()]
    return (
        "THE LIBRARY TOOLS\n\n"
        "A task binds any of these in TOOLS by name (or imports them by name). They are: the sitting, one exact "
        "command with no model, asking the model, and the printed-number checks. "
        'sitting(text, toolsets) returns {"account": the model\'s closing account, "calls": every tool call with its '
        'arguments and result, "commands": [{"command", "exit_code", "output"}, ...], "failure": None, or why the '
        'sitting did not finish}; toolsets are names of the repository\'s tool sets, ["file", "terminal"] or '
        '["file"], and the sitting acts in the run\'s working folder. run_command(command) runs that one command '
        'there and returns {"command", "exit_code", "output"}; an Episode you design uses it to measure, never to '
        "take a step that cannot be undone. printed_by is what the root's code uses on a row: whether that one "
        "command of that go printed the number and its own text does not hold it.\n\n" + "\n\n".join(blocks)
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


def _goal(given: dict[str, Any]) -> str:
    return (
        f"WHAT THIS EPISODE MUST SETTLE\n{given['settle']}\n\n"
        f"WHAT ITS PARENT NEEDS BACK, AND WHAT IT WILL DO WITH IT\n{given['parent_needs']}\n\n"
        f"WHAT IS ALREADY KNOWN\n{given['known']}"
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


def _file_block(name: str, file: str, seen: dict[str, Any]) -> str:
    state = "loads" if seen["loads"] else "does not load"
    text = seen["text"] if seen["text"] is not None else "(the file is not there)"
    return f"----- {name}/{file} ({state}) -----\n{text}"


def _standing(summary: dict[str, Any]) -> str:
    """The folder's files as they stand, read by code, then everything else of the summary but what was given."""

    name = summary["given"]["name"]
    files = summary["files"]
    blocks = "\n\n".join(_file_block(name, file, seen) for file, seen in files.items()) or "(the folder holds no files yet)"
    rest = {part: value for part, value in summary.items() if part not in ("given", "files")}
    return f"WHERE THE FOLDER STANDS\n\nEach file of the folder as it stands, and whether it loads:\n\n{blocks}\n\n{_json(rest)}"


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


def _source(given: dict[str, Any]) -> Path | None:
    """The folder a revision starts from: "revise" as a path, or else as a name inside the directory."""

    if "revise" not in given:
        return None
    as_path = Path(given["revise"])
    return (as_path if as_path.is_dir() else Path(given["directory"]) / given["revise"]).resolve()


def _copied(source: Path | None, folder: Path) -> bool:
    """A revision starts as a copy of the folder it revises; the copy is made once, before the folder exists."""

    if source is None or not source.is_dir() or folder.exists():
        return False
    shutil.copytree(source, folder, ignore=shutil.ignore_patterns("__pycache__"))
    return True


def _contents(folder: Path) -> dict[str, bytes]:
    """Each file under the folder by its path inside it, with what it holds."""

    if not folder.is_dir():
        return {}
    return {
        path.relative_to(folder).as_posix(): path.read_bytes()
        for path in sorted(folder.rglob("*"))
        if path.is_file() and "__pycache__" not in path.parts
    }


def _changed(before: dict[str, bytes], after: dict[str, bytes]) -> list[str]:
    """The files written, changed or removed between the two."""

    return sorted(path for path in set(before) | set(after) if before.get(path) != after.get(path))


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


def _admit_choice(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict) or value.get("choice") not in _ADMIT:
        raise Rejection("unknown_choice", "choice", f'the answer is one JSON object whose "choice" is one of {sorted(_ADMIT)}')
    return _ADMIT[value["choice"]](value)


# -- carrying the choice out ---------------------------------------------------


async def _sitting(choice: dict[str, Any], summary: dict[str, Any], tools: dict[str, Any], folder: Path, source: Path | None) -> dict[str, Any]:
    text = _sitting_text(summary, folder, source, choice["work_on"])
    before = _contents(folder)
    out = await tools["sitting"](text, list(DESIGN_TOOLSETS))
    changed = _changed(before, _contents(folder))
    return {
        "did": "sitting",
        "why": choice["why"],
        "work_on": choice["work_on"],
        "account": out["account"],
        "failure": out["failure"],
        "changed": changed,
        "nothing_done": not changed,
    }


def _summaries(choice: dict[str, Any]) -> list[Any]:
    """Every made-up summary of a check choice: those in more_established, then each of every unrelated pair."""

    return [*choice["more_established"], *(summary for pair in choice["unrelated_pairs"] for summary in pair)]


def _message(choice: dict[str, Any], given: dict[str, Any]) -> dict[str, Any]:
    """The made-up message the chain starts from: what this Episode was given to settle, with the model's asked and given."""

    return {"settle": given["settle"], "for": given["parent_needs"], "asked": choice["asked"], "given": choice["given"]}


async def _check(choice: dict[str, Any], summary: dict[str, Any], tools: dict[str, Any], folder: Path, source: Path | None) -> dict[str, Any]:
    path = str(folder)
    arguments = {
        "folder_loads": (path,),
        "runs_its_own_chain": (path, _message(choice, summary["given"]), choice["outcomes"], choice["asked"]),
        "credit_responds": (path, choice["more_established"], choice["unrelated_pairs"]),
        "estimator_behaviour": (path, choice["records"]),
        "asked_is_offered": (path, choice["asked"]),
        "report_is_a_report": (path, _summaries(choice), choice["asked"]),
    }
    made = {name: await tools[name](*arguments[name]) for name in CHECKS}
    checks = {name: {part: found[part] for part in ("passed", "seen", "reason")} for name, found in made.items()}
    passed = sum(1 for found in checks.values() if found["passed"])
    account = "\n".join(
        [f"{passed} of {len(checks)} checks passed."]
        + [f"{name} not passed: {found['reason']}" for name, found in checks.items() if not found["passed"]]
    )
    return {
        "did": "check",
        "why": choice["why"],
        "account": account,
        "checks": checks,
        "nothing_done": False,
    }


_CARRY_OUT = {"sitting": _sitting, "check": _check}


async def go(summary: dict[str, Any], tools: dict[str, Any], children: Any) -> dict[str, Any]:
    """One go: the model chooses a sitting on the folder or a check of it, and it is carried out.

    An answer that cannot be used makes a go that did nothing, holding what the
    model gave and why it was refused.
    """

    given = summary["given"]
    folder = _folder(given)
    source = _source(given)
    if _copied(source, folder):
        summary = {**summary, "files": internal_summary(given, [])["files"]}
    try:
        choice = await tools["ask_model"](ROLE, _choosing(), _shown(summary), _admit_choice)
    except Rejection as rejection:
        return {
            "did": "nothing",
            "nothing_done": True,
            "rejected": {"gave": rejection.rejected, "why": f"{rejection.detail} (at {rejection.where})"},
        }
    return await _CARRY_OUT[choice["choice"]](choice, summary, tools, folder, source)
