"""The root Episode's go: one choice, asked of the model and carried out.

The choices come in no fixed order and none is forced or forbidden: name the
claims the task is judged on, read the task statement, commission
design_child to write a new Episode folder or a revision of one under a new
name, run built Episodes, carry out one exact command, enter numbers that a
carried-out command printed, look inside the goes of a built Episode's last
run, or end. Choosing end is a go that did nothing; it does not end the
Episode, only the yield estimator and stop rule do. An answer of the model that
cannot be used as it stands is a go that did nothing too: its outcome holds
what the model gave and why it could not be used, so the next go shows both.

Each ask of the model goes with the form of its answer as a JSON schema, which
is sent to the model service with the question. For a choice it is
CHOICE_SCHEMA: "choice", one of the names in ADMIT, the table the admitter
reads, and "why". For read_task's question it is READ_TASK_SCHEMA: an object
whose one part, JUDGED_ON, is the list of entries. Every form is an object at
its top, which every Responses service takes. A form holds
only what every reply has; the further parts of each choice are the admitter's
to check.

A design or run go does not run anything itself: it returns a "commission",
and the system, as part of that same go, runs each commissioned child to its
own end and records what read_from_child took from its report, or, when the
child's run failed by its own doing, plain words saying so. When the go is
over every child it commissioned has ended. A child reports once, at its end,
and can never ask the root anything; the root responds only by what it
commissions next, a new run that has no memory of an earlier one: it starts
from its message and finds the working folder as the work so far has left it.

Every Episode of the run acts in the run's working folder, so a location the
root gives a child is relative to it. The directory where Episode folders are
written is a matter for design_child alone: code adds it to design_child's
request and takes it out of everything the root's model is shown, so the model
can never hand it to a built Episode as a place to work.

The root does the spending itself. A step that uses up something finite or
cannot be undone is never given to a child, and a child is never told how to
take it: a child works out what the step should be and reports it prepared
and ready, with what it expects to come of it. The root decides when:
carry_out runs that one exact command with ``tools["run_command"]`` in the
run's working folder and records what it printed. enter names numbers from
that output for the root's claims, and code (``where_printed`` on that go's
command) keeps as rows only those the command printed and its own text does
not hold, and that are no larger in size than the credit can weigh, stamped "episode": "root", "go" the carry_out go, "command": 1, its
exit code and, as "run", which of the root's carried-out commands it was,
counted from 1.

When a go is made again after a cut, the system answers every tool call that
came back from the record, so a command that came back is never carried out
twice. A run_command call that never came back with a return, or raised a
failure that stopped the run, stands in summary["interrupted"]. The made-again
go records each such command in its outcome under "cut_off", whatever it
chose, and the summary keeps it under "cut_off" until a carry_out go names it.
Choosing a command still on that list holds it back for that go, with words
saying it may already have been carried out, and takes it off the list, so
choosing it once more carries it out.

A design choice may name in "rows_for" the claims the new Episode's report is
to hold rows for; left out, it is all of them, and [] suits an Episode that
only plans a step or looks something up.

What the root tells a child is all the control there is, so the words below
teach the model to give each child what its question needs and no more.

Every word the root's model is shown is in this file and is the root's own,
so it can be tuned with the root and with nothing else.
"""

from __future__ import annotations

import json
import math
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Awaitable, Callable

from gpal.episodic_workflow.episode_support.model_asking import Rejection
from gpal.episodic_workflow.episode_support.printed_numbers import commands_of, where_printed
from method_loop.episode_folder import EpisodeFolderError, loaded
from method_loop.episode_folder_run import supplied

from .messages.internal_summary import NOT_WEIGHED, weighable
from .messages.msg_to_child import DESIGN_CHILD, DESIGN_PIECES, ROWS_FOR

ROLE = "chooses the root Episode's next go"
WHOLE, ALL = "whole", "all"
FOLDER_NAME = re.compile(r"[A-Za-z][A-Za-z0-9_]*\Z")
HIGHER, LOWER = "higher", "lower"
CLAIM_TEXTS = ("name", "meaning", "quoted_from_task")
CLAIM_NUMBERS = ("without_work", "target", "change_that_matters", "weight")
# The name a row carries when the number came from a command the root carried out itself.
ROOT = "root"
# The root's own binding of the library's run_command, as its episode.py names it and its tool calls are recorded.
RUN_COMMAND = "run_command"


def _spaced(text: str) -> str:
    """Text with every run of spaces and line breaks as one space: a model quoting a sentence rarely keeps its line breaks."""

    return " ".join(text.split())


# -- the words the root's model is shown --------------------------------------

EPISODE = """\
WHAT AN EPISODE IS

An Episode is a bounded attempt to settle one question when nobody knows in advance how to settle it: it tries something, looks at what came back, and adjusts. It owns each of these parts, and each can be tuned on its own:
- Goal: what is being settled.
- Task: how it works on the goal, one go at a time. A go is either its own work or the commissioning of child Episodes. Its own work on a hands-on question is a sitting: the repository's own agent loop, with the tool sets its task names, in the run's working folder, looks, writes, runs, reads what came out, fixes, and comes back with its account and the commands it ran with what they printed.
- Credit: its own measure of how much is now established. Finding out that an approach fails counts.
- Yield estimator and stop rule: the estimator fits a formula, whose settings can be tuned, to how its credit has been coming, and judges what one more go would add; the stop rule reads that judgement and ends the Episode. Nothing else ends it: not a model saying it is done, not a count of goes.
- Messages: an Episode talks to its parent only at its end, and can never ask its parent anything. It is sent one message when it is commissioned: what it is to settle, what the parent will do with the report, what it is asked for, and what it is given. It works until its own stop rule ends it, and then sends one report, {"found": {piece: value}, "not_settled": {piece: why}, "needs": [{"what": ..., "why": ...}]}: what it found, what it could not settle and why, and what was missing that it would need to go further. The parent responds only by what it commissions next. A new run has no memory of an earlier run: it starts from its message, and finds the working folder as the work so far has left it. Between goes an Episode keeps for itself only what its next choice needs. It talks with children of its own, when it has any, in the same way.
What an Episode can do is what its own files bind from the library, and what it knows is its goal and what its parent's message tells it. Episodes share only tools from a central library, each bound by name. Nothing of one Episode is inherited by another, and a changed Episode is a new Episode.

An example. Goal: which of the three tokenizers in tok/ gives the lowest error on the files in data/check/, and by how much. Task: each go is a sitting with the "file" and "terminal" tool sets, which reads, writes and runs code and comes back with what it showed. Credit: how many of the three have an error its own commands printed, with a little for a tokenizer found not to run at all. Estimator and stop: it fits how fast credit has been rising, expects the next go to add about what recent goes added, and stops when that is below what one more measured tokenizer would be worth. Report: the three errors, the winner, and, if one could not be measured, why and what would let it be.
"""

ROOT_PART = """\
YOUR PART

You are the root Episode for one task. You stay for the whole task and nobody is there to ask. You work by having child Episodes built for the questions the task turns on, running them, and reading the report each sends when its run ends.

You do the spending yourself. A step that uses up something finite or cannot be undone is taken by you, with one command you carry out, and never by a child: a child works out what the step should be and reports it prepared and ready, and you decide when to take it.

Each go of yours is one choice, and it is carried out at once. Most choices are short steps of your own: naming claims, reading the task, carrying out a command, entering numbers, looking inside a run. A design or run choice commissions child Episodes: your go names them, each with what it is asked, and as part of that same go each one is sent its message, works until its own stop rule ends it, and sends its one report, which is read and comes back to you. When several Episodes are named in one run choice they run at the same time, each its own run, and the go is over when all of them have ended. So when you are next asked, every child you commissioned has ended: there is nothing running, nothing to wait for and nothing to stop. A child can never ask you anything. When a report says what it could not settle or what was missing, you respond by what you commission next: run the same Episode again with what was missing in its message, or commission a different Episode.

After each go your credit is read, and your yield estimator, fitted to how your credit has been coming, judges whether another go is worth it. You cannot end yourself by saying so. When you have nothing further to do, choose end: that go does nothing. Your stop rule ends you, and until it does you are asked again and may choose anything, end included.
"""

CLAIM_FORM = (
    '{"name": "<short name>", "meaning": "<what the quantity is and how it is measured>", '
    f'"better": "{HIGHER}" or "{LOWER}", "without_work": <the value it has with no work done>, '
    '"target": <the value the task statement says is enough; when it names none, the value you take as enough>, '
    '"change_that_matters": <the smallest change in it worth a go of work, above 0>, '
    '"weight": <how much this claim counts beside your other claims, above 0>, '
    '"quoted_from_task": "<the words of the task statement that say the work is judged on this quantity, copied exactly>"}'
)

CLAIM_EXAMPLE = (
    '{"name": "lines_copied", "meaning": "how many lines of the files in src/ the finished tool copies to out/ '
    'unchanged, counted by the task\'s own check script", "better": "higher", "without_work": 0, "target": 5000, '
    '"change_that_matters": 50, "weight": 1, "quoted_from_task": "The result is judged on how many lines are copied '
    'unchanged."}'
)

ROW_EXAMPLE = '{"claim": "lines_copied", "value": 4120, "go": 3}'

CLAIMS = f"""\
YOUR CLAIMS AND WHAT THEY HOLD

Nobody above you says what your work is worth, so you say it once, from the task statement: you name your claims, the quantities the statement says the work is judged on. Once named they are fixed for the whole task; naming them again keeps the ones named first. Your credit is 0 until they are named.

A claim is
{CLAIM_FORM}
Code checks each claim: the names differ, the target is on the better side of without_work, change_that_matters and weight are above 0, and the quoted words are in the task statement as written (a run of spaces and line breaks counts as one space). For example:
{CLAIM_EXAMPLE}

A number for a claim reaches you only as a row, in one of two ways:
- From a built Episode you run: its report puts {{"claim": "<claim name>", "value": <number>, "go": <go>}} inside a piece it found, where go is the go of its run in which a command printed the number, counted from 1, for example {ROW_EXAMPLE}. The message it gets names your claims and this form, so it can. Code looks through what the commands of that go printed and finds the one that printed the number.
- From a command you carried out yourself: in an enter choice you name numbers from that command's output for your claims, and code looks for each in what that command printed.
Either way, a number is a row when the command printed it and the same number does not also stand in that command's own text; a number that was only written, in an account, in a report, or in the text of the command that printed it, has been shown by nothing and is not a row. What a child expects of a step it prepared is not a row either: it writes that as a plain number, for example {{"expected_accuracy": 0.71}}, which is listed as written beside the step. A row is {{"claim", "value", "episode": the Episode whose run showed it, or "{ROOT}" for a command you carried out, "run": which run of it, from 1 (for "{ROOT}", which of your carried-out commands), "go", "command": which command of that go, from 1 (for "{ROOT}", the go under "carried_out" and 1), "exit_code" and "printed_by": the command's exit code and text}}. A row's exit_code is that command's exit code: when it is not 0 the command failed, and what it printed may not be a measurement. Every other number is listed under "written", with where it stood and why it is not a row.

For each claim your sheet holds two things, each between 0 and 1:
- moving: the furthest any row has shown the quantity from without_work toward the target, as a share of the way (past the target counts as the target);
- knowing: 1 - 1/sqrt(1 + n), where n is how many different results showed a row for the claim: each run of a built Episode is one, and each command you carried out is one. A result counts whichever way it came out, and a second number from the same result adds nothing.
Your credit is held: the sum over claims of weight * (knowing + moving). The most it can be is twice the sum of the weights. For example, one claim of weight 1 with without_work 0 and target 5000: a run that printed 2500 for it holds 1 - 1/sqrt(2) = 0.29 for knowing and 0.5 for moving, 0.79 in all; a second run that printed 1000 raises knowing to 0.42 and leaves moving at 0.5, 0.92 in all.

So a run, a file or a report is worth nothing by existing. Only a number a command printed, for a quantity the task is judged on, moves your credit.
"""

WHAT_YOU_TELL_A_CHILD = """\
WHAT YOU TELL A CHILD EPISODE

What a child Episode can do is what its own files bind from the library: its task names the tools it uses and the tool sets its sittings use. What it knows is its goal and what your message tells it, and nothing more. So what you tell it is all the control there is.

Every Episode of the run, you included, acts in the run's working folder, and the paths in the task statement are relative to it. A child never needs to be told where the working folder is, and a location you give it is relative to it: "data/check/", not a full path.

Give each child what its question needs and no more:
- the facts its question turns on: where things are, what was tried and what came of it, how its own result will be judged;
- never the whole task statement: a child handed the whole task works on the whole task, not on its question;
- never how to take a step that uses up something finite or cannot be undone, such as how a submission to the scorer is made or how the old data is deleted: such a step is yours.
For example, for a child settling which of four models in models/ to submit first: say where the models and the check data are, that the scorer judges accuracy, and that you want the exact command that would submit the best one with the accuracy its own program expects. Do not paste the task statement, and do not say how a submission is made or which command makes it.
"""

SETTLING_A_CHILD = f"""\
WHAT SETTLING A CHILD EPISODE MEANS

To build a child Episode is to settle each of its parts for its own question and write them as that Episode's folder: goal.py (its goal and the form of what it comes back with), task.py (what one go of it is), credit.py (its own measure of what is established), yield_estimator.py (its formula with its settings, and its stop rule), its messages (what it accepts from you and requires, what it offers back, what it keeps for itself between goes, and what it sends to and takes from children of its own, if it has any) and episode.py (the library tools it uses, by name). {DESIGN_CHILD} does the writing and checks what it wrote. What you give it in "settle", "parent_needs" and "known" is all it knows of your task, and what it writes is all the new Episode will know, so say there what each part should be about, and hold to what you tell a child: what its question needs and no more.

- The goal names what is to be settled and what will show that it has been. "Improve the parser" names an activity: every go is toward it, and nothing tells a good go from a bad one. "Does the parser handle every file in samples/, shown by a run over all of them that prints how many failed" names a question and what settles it. An Episode sent a choice you made without looking settles nothing; give it the question, and let the looking, weighing and choosing be its own. When the best move is a step that uses up something finite or cannot be undone, the question is which step and what will come of it: the Episode ends with a report of the exact step, prepared and ready, and what it expects, and you carry the step out.
- The task says what one go is, for example a sitting with the "file" and "terminal" tool sets, which reads, writes and runs code and gives its account, or the commissioning of children of its own.
- The credit is how the Episode tells a good go from a bad one. A child does not see your sheets: it works for what its own credit pays, and knows of your claims only what its message says. So its credit should pay for numbers its own commands print about what your claims are about. When your claim is lines_copied, a child whose credit pays for the line counts its own runs of the check script printed is pulled toward what fills your sheets; one whose credit pays for a file written or a command having run is pulled away from it.
- The yield estimator fits a formula to how its credit has been coming. The first goes of an Episode are often spent looking, before anything can be credited, so say what it should expect before its record can tell it anything.
- The messages: everything it is to know from you comes in its one message, and it can never ask you anything. Ask that its report give each number its own commands printed for one of your claims as {ROW_EXAMPLE} inside a piece it found, an expectation as a plain number such as {{"expected_accuracy": 0.71}}, and that it say what it could not settle and why, and what was missing that it would need to go further.
"""

SPENDING = """\
SPENDING WHAT CANNOT BE HAD BACK

Some tasks give a fixed amount of something that is used up (submissions to a scorer, hours on a machine), or hold a step that cannot be undone (deleting the old data, handing in the final result). You do that spending yourself. A child works out WHAT the best move is; you decide WHEN to take it, and you take it. A child is never given such a step and never told how to take one. One way to set this up, yours to use or not:
1. Design and run an Episode whose question is the best move. It builds something that runs over the whole remaining course of the task, a simulation, a model, or logic worked out in a program, and ends with a report of the exact step to take, prepared and ready (the files it needs and the one command), and what it expects to come of it, as plain numbers such as {"expected_accuracy": 0.71}: an expectation is not a row, since the step has not been taken.
2. When you decide to take the step, choose carry_out: you run that one command yourself, and you get back everything it printed.
3. Choose enter to name the numbers in that output for your claims. What the child expected and what came of the step then stand side by side in WHERE YOU STAND: its last report under "episodes", and your command with what it printed under "carried_out".
For example, "settle" for step 1: "Of the four models in models/, which one should take the first of three submissions to the scorer, worked out by a program that simulates all three submissions and prints the accuracy it expects from each choice; report the exact command that would submit the best one." When it reports "python submit.py models/b.pt" with {"expected_accuracy": 0.71}, you may carry out that command, and enter {"claim": "accuracy", "value": 0.68} from that go if the scorer printed 0.68.
"""

CHOICES = f"""\
YOUR CHOICES

Each go you make exactly one choice. They come in no fixed order and each can be made at any go.

- name_claims: name the quantities the task is judged on, as above.
  {{"choice": "name_claims", "why": "one sentence", "claims": [<claims, each in the form above>]}}

- read_task: one fixed question is put to the task statement: what does it say the result will be judged on? You are shown one entry for each quantity found, each quoting the sentence it comes from, with "quoted_sentence_found": true when code finds that sentence in the statement and false when it does not.
  {{"choice": "read_task", "why": "one sentence"}}

- design: commission {DESIGN_CHILD}, the Episode that writes and checks one Episode folder, to build a new child Episode for you. You say what the new Episode must settle, what you need back from it and what you will do with it, and what you know that its question needs; {DESIGN_CHILD} writes the folder under the name you give, where the Episodes you build are kept, and checks it. It ends within this go, and you get back the folder's name and what each check saw. The checks are facts for you to weigh, not a verdict. It writes and checks that folder and does nothing else in the task. If {DESIGN_CHILD}'s own run fails, you get back only "failed": what went wrong, in plain words.
  {{"choice": "design", "why": "one sentence", "name": "<a new folder name: a letter, then letters, digits and _>", "settle": "<the question the new Episode settles, and what will show it is settled>", "parent_needs": "<what you need back from it and what you will do with the report>", "known": "<what you know that its question needs: where things are, what was tried and what came of it>", "revise": "<optional: the name of an Episode you built, to start from>", "went_wrong": "<optional: what was wrong with that Episode's last run>", "rows_for": <optional: [names of your claims]>}}
  "rows_for" names the claims whose rows its report is to bring, all of them when left out; give [] to an Episode that only plans a step or looks something up, such as one that works out which model to submit. An example of "settle": "Which of the three models in models/ scores best on the files in data/check/, measured by the task's scoring script, shown by that script's printed score for each." A changed Episode is a new Episode: to change one, design a revision under a new name, with the old one in "revise" and what went wrong in "went_wrong". The new one knows nothing of the old one's runs except what you say there and in "known".

- run: commission one or several Episodes you built, each named once; several run at the same time, each its own run, and all have ended when this go is over. Each one's message says what you need settled and what you will do with the report, asks for pieces it offers, and gives it pieces it accepts, every required one among them; put there whatever an earlier report said was missing, and what its question needs and no more. Each sends its one report when its own stop rule ends it. You get back, for each, what it found, what it could not settle and why, what was missing, the rows from its report, and the numbers in it that were only written.
  A run can fail by the child's own doing: its folder does not load, its message or its report is refused (a report is exactly {{"found", "not_settled", "needs"}}, with every asked piece in found or not_settled), or one of its files raises or answers in a form a run cannot take. Then that run came to nothing: you get back only "failed", which says in plain words which Episode failed, in which file where that is known, and what was seen, and it stands under that Episode's "last_run". A built Episode whose run failed is revised by a design choice under a new name, with it in "revise" and what went wrong in "went_wrong"; looking inside shows the goes it made before it failed.
  {{"choice": "run", "why": "one sentence", "runs": [{{"episode": "<the name of an Episode you built>", "settle": "<what you need settled, in your words>", "for": "<what you will do with the report>", "asked": ["<pieces it offers>"], "given": {{"<a piece it accepts>": <its value>}}}}]}}

- carry_out: run one exact command yourself, through the repository's terminal tool, in the run's working folder, with no model in between. It is how you take a step a child Episode prepared, or take one look that tells you where things are, for example "ls data". You get back its exit code and everything it printed, and it stays under "carried_out" with the number of this go (your first go is 1).
  {{"choice": "carry_out", "why": "one sentence", "command": "<the one exact command>"}}

- enter: name numbers that a command you carried out printed, each for one of your claims. "from_go" is that command's go number under "carried_out". Code looks for each number in what that command printed: one it printed, and whose command text does not hold it, becomes a row; any other is listed under "written" with why.
  {{"choice": "enter", "why": "one sentence", "from_go": <a go number under carried_out>, "numbers": [{{"claim": "<claim name>", "value": <number>}}]}}

- look_inside: see chosen goes of the last run of an Episode you built, which has ended: each go's number, its outcome as that Episode recorded it, and the commands the library's terminal tools ran in it, numbered from 1 as a row names them, with what they printed. Nothing of a run's goes reaches you unless you ask here. You choose which goes, numbered from 1, and how much of each text: "{WHOLE}", or its first n and last m characters with the count of what lies between left in their place.
  {{"choice": "look_inside", "why": "one sentence", "episode": "<the name of an Episode you have run>", "goes": "{ALL}" or [<go numbers>], "text": "{WHOLE}" or {{"first": n, "last": m}}}}

- end: you have nothing further to do. Nothing is done in this go. It does not end you: only your stop rule does.
  {{"choice": "end", "why": "one sentence"}}

What you chose, and what came of it, is in "last" when you are next asked.
"""

WORTH_KNOWING = """\
WORTH KNOWING

None of these is a rule. What you commission, and how, is yours to choose.
- Work that takes looking, writing, running and fixing, such as writing a program and checking what it prints, is a child Episode's, given whole: each of its sittings does all of that within one go. You have no sitting; a command you carry out is one command, a whole go. A decision you make without looking and write into a message is tested by nothing.
- A child Episode knows its goal and what its one message gives it, and nothing else. What helps it choose well is what its question needs of what you know: where things are, what was tried and what came of it, how its result will be judged.
- When a report says what was missing, running the same Episode again with that in its message is a new run: it remembers nothing of the earlier one but finds the working folder as that left it, and it counts as one more result toward knowing.
- When a run falls short, its report says what it could not settle and why; looking inside shows what its goes did. A revision under a new name, told what went wrong, starts from that. A run that failed sent no report; what failed is under "failed", and a revision told that starts from it.
- When WHERE YOU STAND holds "cut_off", a go of yours was cut off while carrying out these commands ("raised" says how one failed), and each may already have run: {"command": "python submit.py models/b.pt"} means that submission may already have been made. First carry out a command that looks at what it would have left, such as "ls submissions/" or reading the scorer's log, then decide. Choosing carry_out with a listed command carries out nothing and takes it off the list; choosing it once more carries it out.
- What you were shown is cut to a length the model can take, its first and last parts kept; the record keeps every text whole.
- What is handed in at the end is judged by the task, not by your credit.
"""

REPLY_FORM = """\
THE FORM OF YOUR REPLY

One JSON object, in one of the forms under YOUR CHOICES, and nothing else. A reply that cannot be used as it stands (not one of the forms, a claim whose quoted words are not in the task statement, a folder name already taken, an Episode you did not build) makes a go that does nothing: "last" then shows under "rejected" what you gave ("gave") and why it could not be used ("why"), and you choose again."""

INSTRUCTIONS = "\n".join(
    (EPISODE, ROOT_PART, CLAIMS, WHAT_YOU_TELL_A_CHILD, SETTLING_A_CHILD, SPENDING, CHOICES, WORTH_KNOWING, REPLY_FORM)
)

READ_TASK_ROLE = "reads the task statement for what the result is judged on"
# The one part of the reply, which holds the list of entries, and what each entry holds: _judged reads these, the
# form sent with the question requires them, and the words to the model are written from them.
JUDGED_ON = "judged_on"
JUDGED_PARTS = ("quantity", "sentence")
READ_TASK_FORM = (
    f'one JSON object, {{"{JUDGED_ON}": [entries]}}: the list is [] when the statement names nothing the result is '
    "judged on, and each entry is {" + ", ".join(f'"{part}": text' for part in JUDGED_PARTS) + "}"
)
# That form as a JSON schema, which goes to the model service with the question. The reply is an object that holds
# the list, not the list itself: every Responses service takes an object at the top, where some refuse a list
# there, and a request the service refuses fails the run of the Episode that asked.
READ_TASK_SCHEMA = {
    "type": "object",
    "properties": {
        JUDGED_ON: {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {part: {"type": "string"} for part in JUDGED_PARTS},
                "required": list(JUDGED_PARTS),
            },
        }
    },
    "required": [JUDGED_ON],
}
READ_TASK_INSTRUCTIONS = f"""You are reading the statement of a task. Say what the result of the work will be judged on.

For each quantity the statement says the result is judged on, give:
- "quantity": what is measured, in a few words.
- "sentence": the sentence of the statement that says so, copied exactly as it is written there.

Only quantities the statement itself names. If it names none, reply {{"{JUDGED_ON}": []}}.

Example reply:
{{"{JUDGED_ON}": [{{"quantity": "lines copied unchanged", "sentence": "The result is judged on how many lines are copied unchanged."}}]}}

The reply is {READ_TASK_FORM}."""


# -- what one go has in hand --------------------------------------------------


@dataclass(frozen=True)
class _GoContext:
    """What one go has in hand: the summary, the tools bound by name, the children, and the folders built so far."""

    summary: dict[str, Any]
    tools: dict[str, Callable[..., Any]]
    children: Any
    built: dict[str, dict[str, Any]]


def _commissionable(name: str, path: Path) -> dict[str, Any]:
    """What can be commissioned of one built Episode, read from its folder.

    The folder is loaded only for this and released at once, so a long run does
    not pile up a load of every built folder at every go.
    """

    try:
        with loaded(path) as folder:
            reader = folder.parts["read_from_parent"]
            return {
                "episode": name,
                "loads": True,
                "goal": folder.parts["goal"].GOAL,
                "result": folder.parts["goal"].RESULT,
                "accepts": dict(reader.ACCEPTS),
                "required": list(reader.REQUIRED),
                "offers": dict(folder.parts["final_to_parent"].OFFERS),
            }
    except EpisodeFolderError as error:
        return {"episode": name, "loads": False, "problems": list(error.problems)}


def _built(summary: dict[str, Any], children: Any) -> dict[str, dict[str, Any]]:
    """Each Episode folder a design go of this root wrote, by name, with what can be commissioned of it.

    A folder in children.folder that no design go reported, as one left by a
    go cut short before the record was continued, keeps its name taken and is not offered.
    """

    found = {}
    for name in children.names():
        path = Path(children.folder) / name
        if name in summary["episodes"] and path.is_dir():
            found[name] = _commissionable(name, path)
    return found


def _has_run(summary: dict[str, Any], name: Any) -> bool:
    episode = summary["episodes"].get(name) if isinstance(name, str) else None
    return bool(episode) and episode.get("last_run") is not None


def _last_goes(children: Any, name: str) -> list[dict[str, Any]] | None:
    """The goes of the Episode's last run, or None when the system holds no run of it for this run of the root."""

    try:
        return children.goes(name)
    except LookupError:
        return None


def _facts(name: str, commissionable: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    """What can be commissioned of one built Episode, with how many goes its last run made when it has run."""

    goes = _last_goes(context.children, name) if _has_run(context.summary, name) else None
    if goes is None or not commissionable["loads"]:
        return commissionable
    return {**commissionable, "goes_in_last_run": len(goes)}


def _cut_off_here(summary: dict[str, Any]) -> list[dict[str, Any]]:
    """The commands earlier attempts at this go began that never came back with a return, each {"command"}, with "raised" when it raised.

    The system lists every call of those attempts that never came back, and
    each that raised a failure that stopped the run; an ask of the model that
    never came back gave nothing and changed nothing, so only a command, which
    may have been carried out, bears on the next choice.
    """

    cut = []
    for call in summary.get("interrupted", ()):
        if call["tool"] == RUN_COMMAND:
            entry = {"command": call["arguments"]["command"]}
            if "raised" in call:
                entry["raised"] = call["raised"]
            cut.append(entry)
    return cut


def _cut_off(summary: dict[str, Any]) -> list[dict[str, Any]]:
    """Every cut-off command the root has not yet dealt with: those its summary keeps from earlier goes, then this go's own."""

    kept = list(summary.get("cut_off", ()))
    listed = {entry["command"] for entry in kept}
    return kept + [entry for entry in _cut_off_here(summary) if entry["command"] not in listed]


def _unseen(value: Any, hidden: tuple[str, ...]) -> Any:
    """The value with the directory where Episode folders are written taken out of every text, and any entry that is only it left out.

    Every Episode acts in the run's working folder; a path to that directory,
    seen and handed on, would send a built Episode to work in the wrong place.
    """

    if isinstance(value, str):
        for folder in hidden:
            value = value.replace(folder + os.sep, "").replace(folder, "")
        return value
    if isinstance(value, dict):
        return {key: _unseen(item, hidden) for key, item in value.items() if item not in hidden}
    if isinstance(value, list):
        return [_unseen(item, hidden) for item in value]
    return value


def _trimmed(value: Any, text: Any) -> Any:
    """Every text in the value as asked to be seen: whole, or its first and last characters."""

    if text == WHOLE:
        return value
    if isinstance(value, str):
        first, last = text["first"], text["last"]
        if len(value) <= first + last:
            return value
        end = value[len(value) - last :] if last else ""
        return f"{value[:first]}[... {len(value) - first - last} characters left out ...]{end}"
    if isinstance(value, dict):
        return {key: _trimmed(item, text) for key, item in value.items()}
    if isinstance(value, list):
        return [_trimmed(item, text) for item in value]
    return value


def _within_reach(value: Any) -> Any:
    """The value with every text cut to the longest the model takes in one piece, its first and last parts kept."""

    longest = supplied("settings").get("shown_text_chars")
    if longest is None:
        return value
    return _trimmed(value, {"first": longest // 2, "last": longest - longest // 2})


def _shown(context: _GoContext) -> str:
    """The task statement, where the root stands, and each built Episode as its folder says it can be commissioned."""

    standing = {key: value for key, value in context.summary.items() if key not in ("task", "interrupted", "cut_off")}
    cut_off = _cut_off(context.summary)
    if cut_off:
        standing["cut_off"] = cut_off
    episodes = [_facts(name, facts, context) for name, facts in context.built.items()]
    folder = Path(context.children.folder)
    # Longest first, so a path that holds the other is taken out whole.
    hidden = tuple(sorted({str(folder.absolute()), str(folder.resolve())}, key=len, reverse=True))
    return "\n\n".join(
        (
            f"THE TASK STATEMENT\n{context.summary['task']}",
            f"WHERE YOU STAND\n{json.dumps(_within_reach(_unseen(standing, hidden)), indent=1)}",
            "THE EPISODES YOU HAVE BUILT, AS THEIR FOLDERS SAY THEY CAN BE COMMISSIONED\n"
            f"{json.dumps(_within_reach(_unseen(episodes, hidden)), indent=1)}",
            "Make your next choice.",
        )
    )


# -- admitting a choice -------------------------------------------------------


def _text(value: dict[str, Any], name: str, where: str | None = None) -> str:
    text = value.get(name)
    if not isinstance(text, str) or not text.strip():
        raise Rejection("missing_part", where or name, f'"{name}" is non-empty text')
    return text.strip()


def _optional_text(value: dict[str, Any], name: str) -> str | None:
    return None if value.get(name) in (None, "") else _text(value, name)


def _number(value: dict[str, Any], name: str, where: str) -> int | float:
    """The named part as a finite number: an int of any size, or a float that is neither infinite nor NaN."""

    number = value.get(name)
    if isinstance(number, bool) or not isinstance(number, (int, float)) or (isinstance(number, float) and not math.isfinite(number)):
        raise Rejection("malformed_part", where, f'"{name}" is a finite number')
    return number


def _claim_number(value: dict[str, Any], name: str, where: str) -> float:
    """The named part of a claim as a float, the form the root's credit works in."""

    try:
        return float(_number(value, name, where))
    except OverflowError:
        raise Rejection("malformed_part", where, f'"{name}" is a number below {sys.float_info.max:.4g} in size') from None


def _claim(value: Any, where: str, statement: str) -> dict[str, Any]:
    """One claim in its form, with its quote found in the task statement."""

    if not isinstance(value, dict):
        raise Rejection("malformed_part", where, f"a claim is an object: {CLAIM_FORM}")
    claim: dict[str, Any] = {name: _text(value, name, f"{where}.{name}") for name in CLAIM_TEXTS}
    claim.update({name: _claim_number(value, name, f"{where}.{name}") for name in CLAIM_NUMBERS})
    claim["better"] = value.get("better")
    if claim["better"] not in (HIGHER, LOWER):
        raise Rejection("malformed_part", f"{where}.better", f'"better" is "{HIGHER}" or "{LOWER}"')
    if not (claim["target"] > claim["without_work"] if claim["better"] == HIGHER else claim["target"] < claim["without_work"]):
        raise Rejection(
            "malformed_part", f"{where}.target", f'with "better": "{claim["better"]}" the target is {claim["better"]} than without_work'
        )
    for name in ("change_that_matters", "weight"):
        if claim[name] <= 0:
            raise Rejection("malformed_part", f"{where}.{name}", f'"{name}" is above 0')
    if _spaced(claim["quoted_from_task"]) not in _spaced(statement):
        raise Rejection(
            "quote_not_in_task",
            f"{where}.quoted_from_task",
            "these words are not in the task statement; copy the words that say the work is judged on this quantity, exactly",
        )
    return {name: claim[name] for name in ("name", "meaning", "better", *CLAIM_NUMBERS, "quoted_from_task")}


def _admit_name_claims(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    if context.summary["claims"]:
        return {"claims": list(context.summary["claims"]), "already_fixed": True}
    named = value.get("claims")
    if not isinstance(named, list) or not named:
        raise Rejection("missing_part", "claims", "claims is a list of at least one claim")
    claims = [_claim(entry, f"claims[{index}]", context.summary["task"]) for index, entry in enumerate(named)]
    names = [claim["name"] for claim in claims]
    if len(set(names)) != len(names):
        raise Rejection("malformed_part", "claims", f"every claim needs a name of its own; these are given: {names}")
    return {"claims": claims}


def _admit_nothing(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    return {}


def _admit_design(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    name = _text(value, "name")
    if not FOLDER_NAME.match(name):
        raise Rejection("malformed_part", "name", "a folder name is a letter followed by letters, digits and _")
    taken = context.children.names()
    if name in taken:
        raise Rejection("name_in_use", "name", f"{name!r} is taken; a new or revised Episode gets a name of its own. Taken: {taken}")
    chosen = {"name": name, **{piece: _text(value, piece) for piece in ("settle", "parent_needs", "known")}}
    revise = _optional_text(value, "revise")
    if revise is not None:
        if revise not in context.built:
            raise Rejection("unknown_episode", "revise", f"the Episodes you have built: {sorted(context.built)}")
        chosen["revise"] = revise
    went_wrong = _optional_text(value, "went_wrong")
    if went_wrong is not None:
        chosen["went_wrong"] = went_wrong
    if value.get(ROWS_FOR) is not None:
        chosen[ROWS_FOR] = _rows_for(value[ROWS_FOR], context)
    return chosen


def _rows_for(named: Any, context: _GoContext) -> list[str]:
    """The claims a design choice names for the new Episode's report to hold rows for, in the order the claims were named."""

    claims = [claim["name"] for claim in context.summary["claims"]]
    if not isinstance(named, list) or any(name not in claims for name in named):
        raise Rejection("unknown_claim", ROWS_FOR, f'"{ROWS_FOR}" is a list of names of the claims you named: {claims}')
    return [name for name in claims if name in named]


def _message(entry: Any, where: str, context: _GoContext) -> tuple[str, dict[str, Any]]:
    """One entry of a run choice: the built Episode it names and the message the model wrote for it, in its form.

    Whether the Episode accepts that message is checked by the system when the
    commission is carried out; here only its form is, so msg_to_child can
    shape it.
    """

    if not isinstance(entry, dict):
        raise Rejection("malformed_part", where, 'each run is {"episode", "settle", "for", "asked", "given"}')
    name = entry.get("episode")
    if name not in context.built:
        raise Rejection("unknown_episode", f"{where}.episode", f"the Episodes you have built: {sorted(context.built)}")
    asked, given = entry.get("asked"), entry.get("given")
    if not isinstance(asked, list) or any(not isinstance(piece, str) for piece in asked):
        raise Rejection("malformed_part", f"{where}.asked", '"asked" is a list of the names of pieces it offers')
    if not isinstance(given, dict):
        raise Rejection("malformed_part", f"{where}.given", '"given" is an object: {"<a piece it accepts>": <its value>}')
    return name, {"settle": _text(entry, "settle", f"{where}.settle"), "for": _text(entry, "for", f"{where}.for"), "asked": asked, "given": given}


def _admit_run(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    runs = value.get("runs")
    if not isinstance(runs, list) or not runs:
        raise Rejection("missing_part", "runs", '"runs" is a list of at least one {"episode", "settle", "for", "asked", "given"}')
    commission = []
    for index, entry in enumerate(runs):
        name, message = _message(entry, f"runs[{index}]", context)
        if any(earlier["child"] == name for earlier in commission):
            raise Rejection(
                "named_twice",
                f"runs[{index}].episode",
                f"{name} is named twice; each run in one go is a run of its own Episode, and its rows are counted as "
                "that Episode's next run, so a second run of the same Episode is made in a later go",
            )
        commission.append({"child": name, "request": message})
    return {"commission": commission}


def _admit_carry_out(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    return {"command": _text(value, "command")}


def _admit_enter(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    carried = [step["go"] for step in context.summary["carried_out"]]
    from_go = value.get("from_go")
    if isinstance(from_go, bool) or not isinstance(from_go, int) or from_go not in carried:
        raise Rejection("not_carried_out", "from_go", f'"from_go" is the go number of a command you carried out: {carried}')
    numbers = value.get("numbers")
    if not isinstance(numbers, list) or not numbers:
        raise Rejection("missing_part", "numbers", '"numbers" is a list of at least one {"claim": <claim name>, "value": <number>}')
    claims = [claim["name"] for claim in context.summary["claims"]]
    entered = []
    for index, entry in enumerate(numbers):
        where = f"numbers[{index}]"
        if not isinstance(entry, dict):
            raise Rejection("malformed_part", where, 'each entry is {"claim": <claim name>, "value": <number>}')
        if entry.get("claim") not in claims:
            raise Rejection("unknown_claim", f"{where}.claim", f"the claims you named: {claims}")
        entered.append({"claim": entry["claim"], "value": _number(entry, "value", f"{where}.value")})
    return {"from_go": from_go, "numbers": entered}


def _admit_look_inside(value: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    name = value.get("episode")
    if not _has_run(context.summary, name):
        ran = sorted(episode for episode in context.summary["episodes"] if _has_run(context.summary, episode))
        raise Rejection("not_run", "episode", f"the Episodes you have run: {ran}")
    held = _last_goes(context.children, name)
    if held is None:
        raise Rejection(
            "run_not_kept",
            "episode",
            f"no goes of the last run of {name} are held for this run of yours, so it cannot be looked inside; "
            "running it again makes a run that can",
        )
    count = len(held)
    goes = value.get("goes")
    if goes == ALL:
        goes = list(range(1, count + 1))
    elif not isinstance(goes, list) or any(
        isinstance(go, bool) or not isinstance(go, int) or not 1 <= go <= count for go in goes
    ):
        raise Rejection("malformed_part", "goes", f'"goes" is "{ALL}" or a list of go numbers from 1; its last run made {count} goes')
    text = value.get("text")
    if text != WHOLE and not (
        isinstance(text, dict)
        and set(text) == {"first", "last"}
        and all(isinstance(n, int) and not isinstance(n, bool) and n >= 0 for n in text.values())
    ):
        raise Rejection("malformed_part", "text", f'"text" is "{WHOLE}" or {{"first": n, "last": m}} with whole numbers from 0')
    return {"episode": name, "goes": list(goes), "text": text}


ADMIT: dict[str, Callable[[dict[str, Any], _GoContext], dict[str, Any]]] = {
    "name_claims": _admit_name_claims,
    "read_task": _admit_nothing,
    "design": _admit_design,
    "run": _admit_run,
    "carry_out": _admit_carry_out,
    "enter": _admit_enter,
    "look_inside": _admit_look_inside,
    "end": _admit_nothing,
}

# The form of a choice as a JSON schema, which goes to the model service with each ask. Asked only for a JSON
# object, a model that opens every reply with a sentence about what it will do next gave that sentence as the
# object, and no choice; asked the same questions with a form like this one, it gave a choice every time. The
# names are ADMIT's own, so the form names exactly the choices the admitter takes. It holds the two parts every
# choice opens with and forbids no other: the further parts of each are the admitter's.
CHOICE_SCHEMA = {
    "type": "object",
    "properties": {"choice": {"type": "string", "enum": list(ADMIT)}, "why": {"type": "string"}},
    "required": ["choice", "why"],
}


def _admitter(context: _GoContext) -> Callable[[Any], dict[str, Any]]:
    def admit(value: Any) -> dict[str, Any]:
        if not isinstance(value, dict) or value.get("choice") not in ADMIT:
            raise Rejection("unknown_choice", "choice", f'"choice" is one of: {", ".join(ADMIT)}')
        why = value.get("why")
        chosen = ADMIT[value["choice"]](value, context)
        return {"choice": value["choice"], "why": why.strip() if isinstance(why, str) else "", **chosen}

    return admit


def refused(rejection: Rejection) -> dict[str, Any]:
    """What a model answer that could not be used leaves in a go that did nothing: what was given, and why it was not taken."""

    return {"gave": rejection.rejected, "why": f"at {rejection.where}: {rejection.detail}"}


# -- reading the task statement -----------------------------------------------


def _judged(value: Any) -> list[dict[str, str]]:
    """The entries of the reply to read_task's question, each with its quantity and the sentence it quotes."""

    if not isinstance(value, dict) or not isinstance(value.get(JUDGED_ON), list):
        raise Rejection("malformed_part", "reply", f"the reply is {READ_TASK_FORM}")
    entries = []
    for index, entry in enumerate(value[JUDGED_ON]):
        where = f"{JUDGED_ON}[{index}]"
        if not isinstance(entry, dict):
            raise Rejection("malformed_part", where, f"the reply is {READ_TASK_FORM}")
        entries.append({name: _text(entry, name, f"{where}.{name}") for name in JUDGED_PARTS})
    return entries


def marked(entries: list[dict[str, str]], statement: str) -> list[dict[str, Any]]:
    """Each entry with whether the sentence it quotes is in the statement, a run of spaces and line breaks counting as one space."""

    said = _spaced(statement)
    return [{**entry, "quoted_sentence_found": _spaced(entry["sentence"]) in said} for entry in entries]


# -- carrying the choice out --------------------------------------------------


async def _name_claims(chosen: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    return chosen


async def _read_task(chosen: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    statement = context.summary["task"]
    try:
        entries = await context.tools["ask_model"](
            READ_TASK_ROLE, READ_TASK_INSTRUCTIONS, f"THE STATEMENT OF THE TASK\n\n{statement}", _judged, READ_TASK_SCHEMA
        )
    except Rejection as rejection:
        return {**chosen, "nothing_done": True, "rejected": refused(rejection)}
    return {**chosen, "found": marked(entries, statement)}


async def _design(chosen: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    # msg_to_child shapes this into the message to design_child; "revise" stays the name of a built Episode.
    # The directory is added here, by code, and never comes from or goes to the model.
    request = {
        **{piece: chosen[piece] for piece in DESIGN_PIECES if piece in chosen},
        "directory": str(Path(context.children.folder).resolve()),
    }
    return {
        "choice": "design",
        "why": chosen["why"],
        "episode": chosen["name"],
        "commission": [{"child": DESIGN_CHILD, "request": request}],
    }


async def _run(chosen: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    return chosen


HELD_BACK = (
    "this command was begun in a go that was cut off and no return came back from it, so it may already have been "
    "carried out; it was not carried out in this go, and choosing it again carries it out"
)


async def _carry_out(chosen: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    if any(entry["command"] == chosen["command"] for entry in _cut_off(context.summary)):
        return {
            "choice": "carry_out",
            "why": chosen["why"],
            "command": chosen["command"],
            "nothing_done": True,
            "held_back": HELD_BACK,
        }
    printed = await context.tools[RUN_COMMAND](chosen["command"])
    return {
        "choice": "carry_out",
        "why": chosen["why"],
        "command": printed["command"],
        "exit_code": printed["exit_code"],
        "output": printed["output"],
    }


def entered(numbers: list[dict[str, Any]], step: dict[str, Any], run: int) -> dict[str, Any]:
    """Rows and written numbers from numbers named for claims out of one carried-out command.

    ``step`` is that command as it stands under "carried_out" ({"go", "command", "exit_code", "output"}) and
    ``run`` is its place among the carried-out commands, counted from 1. A number is a row when the command printed
    it and the command's own text does not hold it; the row names the step's go, its one command (1) and its exit code.
    A number larger in size than the credit can weigh is written, whatever printed it.
    """

    rows: list[dict[str, Any]] = []
    written: list[dict[str, Any]] = []
    for number in numbers:
        if not weighable(number["value"]):
            written.append({**number, "why": NOT_WEIGHED})
            continue
        lines = where_printed(number["value"], [step])
        shown = [line for line in lines if not line["also_in_command_text"]]
        if shown:
            row = {
                **number,
                "episode": ROOT,
                "run": run,
                "go": step["go"],
                "command": 1,
                "exit_code": step["exit_code"],
                "printed_by": step["command"],
            }
            if row not in rows:
                rows.append(row)
        elif lines:
            why = f"{number['value']} was printed only by a command whose own text already held it, so it was written there"
            written.append({**number, "why": why})
        else:
            written.append({**number, "why": f"{number['value']} was not printed by the command of go {step['go']}"})
    return {"rows": rows, "written": written}


async def _enter(chosen: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    carried = context.summary["carried_out"]
    run = next(count for count, step in enumerate(carried, start=1) if step["go"] == chosen["from_go"])
    return {"choice": "enter", "why": chosen["why"], "from_go": chosen["from_go"], **entered(chosen["numbers"], carried[run - 1], run)}


async def _look_inside(chosen: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    goes = context.children.goes(chosen["episode"])
    shown = [
        {
            "go": number,
            "outcome": _trimmed(goes[number - 1]["outcome"], chosen["text"]),
            "commands": _trimmed(commands_of(goes[number - 1]), chosen["text"]),
        }
        for number in chosen["goes"]
    ]
    return {"choice": "look_inside", "why": chosen["why"], "episode": chosen["episode"], "shown": shown}


async def _end(chosen: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    return {"choice": "end", "why": chosen["why"], "nothing_done": True}


CARRY: dict[str, Callable[[dict[str, Any], _GoContext], Awaitable[dict[str, Any]]]] = {
    "name_claims": _name_claims,
    "read_task": _read_task,
    "design": _design,
    "run": _run,
    "carry_out": _carry_out,
    "enter": _enter,
    "look_inside": _look_inside,
    "end": _end,
}


async def go(summary: dict[str, Any], tools: dict[str, Callable[..., Any]], children: Any) -> dict[str, Any]:
    """One go: the model is shown the summary and the form of each choice, and the choice it makes is carried out.

    An answer that cannot be used as it stands makes a go that did nothing, holding what was given and why.
    Whatever was chosen, the commands earlier attempts at this go began and never saw come back with a return
    stand in the outcome under "cut_off", so the summary keeps them until a carry_out go names them.
    """

    context = _GoContext(summary, tools, children, _built(summary, children))
    try:
        chosen = await tools["ask_model"](ROLE, INSTRUCTIONS, _shown(context), _admitter(context), CHOICE_SCHEMA)
    except Rejection as rejection:
        outcome = {"nothing_done": True, "rejected": refused(rejection)}
    else:
        outcome = await CARRY[chosen["choice"]](chosen, context)
    cut_off = _cut_off_here(summary)
    if cut_off:
        outcome["cut_off"] = cut_off
    return outcome
