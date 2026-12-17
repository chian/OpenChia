"""The task of the Episode that designs one child Episode folder: each go is one step on the folder or a check of it.

Which step a go is, the model chooses from where the folder stands, and it is
shown the contract of a folder to choose by: write one whole file of the
folder, patch one file of it, read a file (of the folder, of the working
folder, or the file an item was seen in) or search for the lines that hold a
pattern, each carried out by code with the library's file tools, look up the
registered example Episodes like the one being designed (bringing the files of
the most alike whole; a read or search takes any of their files, in the
examples place, which nothing writes), or check the
folder on made-up inputs. What a write or patch wrote, changed or removed is
seen by code, from the folder as the last go left it and the folder after, and
kept in its outcome. As soon as a go has changed the folder, code checks the
folder as it stands with the checks of
``gpal.episodic_workflow.episode_support`` (``episode_folder_checks`` and
``episode_folder_checks_work``): those that need nothing but the folder, and
the others on the made-up inputs of the most recent check go once there has
been one. A check go is the model making up new inputs and code trying the
folder with all the checks on them; its outcome keeps those inputs, so every
later change is checked on them too. Which checks a design has is in
credit.py: reports_rows when the parent gave measures, built_around_used when it
gave what the Episode is to be built around, own_grader_behaves when the folder
holds a grader of its own. Once a check go has given made-up commands, what
passes_on_what_matters measures of the folder is one more column of the credit.
As soon as the checks of a change or a check go are made, the folder is
graded (the library's grade_all, bound in TOOLS and called through tools, so
every ask is recorded): each element of a proper Episode is asked basic
questions, answered yes or no by code where code can and by that element's
grader for the rest, with what the checks it reads saw as its facts (a check
tried on made-up inputs by the reason the report gives it, which holds no
value of those inputs, since the sheets go up to the parent). An
element nothing of which has changed since it was last judged keeps its sheet.
The scoring sheet that combines the sheets, with the checks as one more
column, is the credit (see credit.py). The outcome keeps the sheets and the
scoring sheet, and the next go shows, with the part open, the questions
answered against its files, with the lines quoted and why.
So every change moves or confirms the credit at once, and the folder handed back
has always been checked and graded as it stands. A read, a search or a lookup
changes nothing: what it returned is in its outcome. Every file of the folder
written stands whole on every go (task_parts.folder_files_kept), so a read of
one is not shown again; every example's file read or brought by a lookup is
shown on every go, whole as it was last brought (task_parts.examples_kept); what the latest try of
each other thing returned is shown on every go after it, until together they
pass RETURNED_SHOWN characters and the ones tried longest ago give way, whole.
Every go is shown in the list of what was tried (see the internal summary):
one entry for each distinct thing, with how many times and what came of it,
and for each kind of step what its goes have added. The prebuilt tests of the library (``folder_tests``) are made by themselves
after every change, through tools["tests_after_change"]: the static and
scripted tests that change triggers, the results of the others kept from the
time before. A change saved as a new version that is whole and of which a
scripted go could be made gets one real go of its own, commissioned by the go
that made the change (task_real_go), with no bound: it runs until the
folder's own stop rule ends it, so its length is set by that rule's
parameters. A try is the same real run of the folder as it stands, chosen by
this Episode, with a failsafe bound the choice itself sets from what it is
checking (a number of goes, of seconds, or both, and why), so that a folder
that would run on forever cannot hold up the design: the folder is copied
among this Episode's own children and the go returns a commission of it
carrying that bound, which the runner ends between goes once it is reached.
The outcome says under ``versions.SOURCE`` which of the two a run is;
read_from_child keeps what the tests read of each run, with the run as it
happened. What the tests found is shown by file, and their shares by
level are three columns of the credit, the real run's the heaviest.
The model is asked with the form of one answer (ANSWER_FORM), which goes to the
model service with the question. An answer that cannot be used makes a go that
did nothing, holding what was given and why it was refused, so the next go can
show it. Every outcome, whatever the go did, holds the clock's readings when
the go began and when its step had finished ("started", "ended"), read through
tools["now"], for the yield estimator; the model is not shown them.

Something in front of the model service (a firewall) may refuse a request for
what its text holds, and ordinary code can read to it like an attack on a web
site. The same text is refused however often it is sent. When this Episode's
own ask is refused so, the go does nothing and the go before it (the latest
not yet left out whose own ask was not refused) is left out from then on. A go
left out is not shown: the text of the files as it left them, what its step
returned, what the checks it made saw and how the graders answered, and its
made-up inputs, each with one line in its place saying so. Whether each file
loads, whether each check passed, each sheet's counts and the scoring sheet
stay, and the record keeps everything whole. When the next ask is refused too,
one go further back is left out; with none left, the run fails, and its parent
is told why. Nothing is changed in what is sent to get it past the refusal.

The model keeps nothing between goes but what this Episode's summary holds, so
every go it is given what that go needs, read by code from the record (see the
internal summary), so a go made again after a cut shows what it showed before:
the words every go needs, the question, a checklist of the folder's parts as the
last go left them, one part open in full with its share of the words, and
every other file of the folder written, whole (task_parts). The part open is the one the latest answer named under "open", or
else the one its step worked on. Of each check it is shown whether it passed and
why, and what a check that did not pass saw when that is short; the record
keeps all of it. Every word this Episode says to the model is its own and lives
here, so it can be tuned without touching any other Episode. What must match
the system is read at run time: the files an Episode folder has come from
``episode_runtime.episode_folder.PARTS``, the kinds of made-up record the
estimator check takes from ``RECORD_KINDS``, each library tool is described
from its own signature and the first paragraph of its docstring, and each
element's questions from the graders' module. No file of an example
Episode is in these words: what the library holds for a part is listed with
that part when it is shown (``task_parts.library_for``), and so is what the
library teaches of its functions (``task_parts.lessons_for``, the ``LESSONS``
its files hold). The examples (NOT_PYTHON_EXAMPLE, OWN_GRADER_EXAMPLE and
CHECK_EXAMPLE), which use nothing of the library, are held as text so that
what a designer is shown can be tried as it stands; the Python ones state what
they show as asserts, so running one tries everything it says.
"""

from __future__ import annotations

from fractions import Fraction
import importlib
import inspect
import json
import math
import shutil
import textwrap
from pathlib import Path, PurePosixPath
from collections.abc import Collection, Mapping
from typing import Any

from gpal.episodic_workflow.episode_support import example_lookup, library_search
from gpal.episodic_workflow.episode_support.episode_folder_checks import RECORD_KINDS
from gpal.episodic_workflow.episode_support.episode_graders import ELEMENTS
from gpal.episodic_workflow.episode_support.episode_graders import SETTINGS as SCORING_SETTINGS
from gpal.episodic_workflow.episode_support.episode_folder_checks_messages import COLUMN as MEASURED
from gpal.episodic_workflow.episode_support.episode_graders_questions import PRINCIPLE, QUESTIONS, own_graders
from gpal.episodic_workflow.episode_support.file_tools import LINES_AT_ONCE
from gpal.episodic_workflow.episode_support.library_copies import LIBRARY as LIBRARY_PLACE
from gpal.episodic_workflow.episode_support.library_copies import SUPPORT, shared_modules, support_copy
from gpal.episodic_workflow.episode_support.model_asking import RefusedByFirewall, Rejection
from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK, NOT_LOOKED, NOTHING_THERE
from gpal.episodic_workflow.episode_support.statistical_tests import TESTS
from gpal.episodic_workflow.episode_support.version_tree import continue_from
from episode_runtime.episode_folder import PARTS, PARTS_FOR_CHILDREN, problems

from gpal.episodic_workflow.episode_support.report_reading import needs_words

from .credit import CHECKS, MEASURES_CHECK, NEEDS_CHECKS, OWN_GRADER_CHECK, SITUATION_CHECK, checks_of, scoring
from .task_checks import TRIED, reported
from .task_search import told
from .messages.internal_summary import (
    BROUGHT_BY,
    COPIED_FROM,
    LEFT_OUT_GOES,
    MOVES_CREDIT,
    lines as lines_said,
    REFUSED,
    REFUSED_GOES,
    THIS_GO,
    contents,
    part_loads,
    source_folder,
)
from .messages.internal_summary_parts import EXAMPLES_READ, FOLDER_PARTS, OPEN, OPEN_PART, READ_IN_PARTS
from .messages.msg_to_child import request_of
from .task_parts import NOT_SHOWN, SHEETS_NOT_SHOWN, instructions, lesson_said, outside_parts, view
from .task_real_go import failures_kept, real_go_block, with_real_go
from .task_replay import admit_replay, replay_step
from .task_versions import MOVED_PATHS, changed_files, on_version, put_under_try, versioned
from .versions import (
    CHECKED_ON,
    LAST_CHANGE,
    NO_SUCH_VERSION,
    SOURCE,
    SUMMARY_KEYS,
    TRY,
    VERSION,
    VERSIONS,
    VERSIONS_AT_START,
    WORKING,
    WORKING_AT_START,
    block,
)
from .yield_estimator import most

ROLE = "design_child.choice"

# The checks that need nothing but the folder, made after every change even before any check go.
ALWAYS = ("folder_loads", "binds_library_tools", "a_go_can_adjust", SITUATION_CHECK)
# The made-up inputs a check go answers with, which its outcome keeps under "made_up".
MADE_UP = ("asked", "given", "outcomes", "more_established", "unrelated_pairs", "records")
# The made-up inputs a check go may leave out, with what stands for each then.
MADE_UP_OPTIONAL = {
    "better_pairs": [],
    "improving": [],
    "commands": [],
    "answers": [],
    "grader_measurements": None,
    "filled_pairs": [],
}
NEEDS_COME_BACK, CREDIT_RISES_WITH_NEEDS = NEEDS_CHECKS

# What each check sees, in one line, as the model is shown it.
CHECK_LINES = {
    "folder_loads": "every file loads and defines what it must.",
    "binds_library_tools": "every tool in TOOLS is the Episode's own copy, in its support, of a function the library "
    "holds, and every tool the task calls is bound.",
    "a_go_can_adjust": "a trial go asks a model through its tools, so it can look at what came back and adjust "
    "(before any check go, only what TOOLS binds).",
    SITUATION_CHECK: "the mark of each thing the Episode is to be built around stands in its files or in what a trial go "
    'hands its tools; whether its ACCEPTS names "situation", which its parent gives in every run\'s message, is shown, '
    "not judged (made when your parent named such things).",
    "runs_its_own_chain": "read_from_parent, internal_summary, credit and final_to_parent driven in the order a run "
    "drives them, each reading what the one before wrote.",
    "a_go_can_be_made": "one go of the task with stand-ins for its tools: every call fits what its tool takes, every "
    "command a go hands its command tool can be read (a Python program in it compiles), and go returns a dict.",
    "credit_responds": "credit rises along summaries from less established to more, and is the same on two that differ "
    "only in what the goal is not about.",
    "credit_rises_with_better": "credit is higher when one measured result is better and nothing else differs; a credit "
    "that only counts that a result exists fails it.",
    "work_of_a_command_counts": "when a go's command printed a measured result, the go's outcome lets credit rise: the "
    "task reads what its command returned and keeps it.",
    "estimator_behaviour": "the stop rule stops when nothing more comes and not before, ends an Episode that never earns "
    "(it says at which go), and answers to the credits, not to a count of goes.",
    "stop_holds_while_improving": "on a run of goes whose measured result keeps improving, credit worked out by the "
    "folder's own credit, the stop rule does not stop.",
    "asked_is_offered": "the pieces the parent will ask for are in OFFERS.",
    "report_is_a_report": "what final_to_parent returns is a report a run takes.",
    MEASURES_CHECK: "a report holds a row for one of the measures your parent counts (made when you were given measures).",
    NEEDS_COME_BACK: "the message your parent's own code builds for a run (what you were given under given, "
    "every need asked) is taken, and the report after a trial go is one a run takes: every asked need in found or in "
    "not_settled with why (made after every change).",
    CREDIT_RISES_WITH_NEEDS: "credit is higher on a made-up summary whose report fills one more need, and nothing else "
    "differs in what the report answers.",
    OWN_GRADER_CHECK: "a grader of the folder's own returns a whole sheet with a certainty from 0 to 1, the same twice, "
    "and is more certain of surer measurements (made when the folder holds one).",
}

# What each name a folder file defines is, exactly. The files and which names each must define come from PARTS.
NAME_MEANINGS = {
    "GOAL": "text: what is being settled, and what will show that it has been",
    "RESULT": "text: the form of what it comes back with",
    "go": (
        "async def go(summary, tools, children) -> dict: one go at the task, returning that go's outcome as a JSON "
        "dict. A go does the Episode's own work with its tools (for hands-on work, one step its model chose: a "
        "command, or a file read, written or changed), or it commissions children by returning \"commission\" (see A "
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
    "ACCEPTS": (
        "dict piece -> meaning: the pieces it knows by name that the message that commissions this Episode may give "
        "it; a piece it does not name is taken too"
    ),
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
        "child, once that child's run has ended: what the run found, from the report alone. goes is the record of "
        "that run, which the system keeps; a parent does not read it"
    ),
    "TOOLS": (
        "dict name -> function: the Episode's own copies of library tools only, each copied from the library into "
        "the folder's support/ by a copy step and imported from that copy by the line THE LIBRARY TOOLS gives for it "
        '(the function, from the copy of its module) and bound by name; go calls each as await tools["name"](...), '
        "as THE LIBRARY TOOLS shows. "
        "episode.py defines no function of its own, and the folder imports nothing of the library, of GPAL or of "
        "another Episode. A function written elsewhere in the folder is no copy of a library tool: the checks and "
        "tests cannot stand in for it, and nothing it returns is a command of the run, so no number from it can "
        "become a row"
    ),
}

# Examples the words show, each held as text so that it can be tried as it stands: what a designer copies from
# these words must be something the library takes. The Python ones assert what they show.


# A grader of the folder's own, for a kind of result no library test covers: a file beside task.py.
OWN_GRADER_EXAMPLE = """\
def grade(measurements):
    \"\"\"In largest_of_runs.py: the largest error over repeated runs, from the errors the runs printed.\"\"\"
    errors = [float(error) for error in measurements]
    runs = len(errors)
    return {
        "test": "largest_of_runs",
        "measured": {"errors": errors},  # only what the commands printed: the parent finds each number printed
        "value": max(errors) if errors else None,
        "certainty": runs / (runs + 1),
        "certainty_how": "the chance that one more run's error is at or below the largest of n runs, n / (n + 1)",
        "assumptions": ["every run is of the same program on the same data, with randomness of its own"],
    }


less_sure, surer = [0.061, 0.058], [0.061, 0.058, 0.064, 0.059, 0.060]
assert grade(surer)["certainty"] > grade(less_sure)["certainty"]  # more runs, surer of the largest
assert grade(less_sure) == grade(less_sure)  # pure: the same measurements give the same sheet
assert grade(less_sure[::-1])["certainty"] == grade(less_sure)["certainty"]  # order does not matter
"""

# One whole check answer of the model that chooses, for the tokenizer illustration: what _admit_check takes.
CHECK_EXAMPLE = """\
{"choice": "check",
 "asked": ["errors"],
 "given": {"folder": "tok", "heldout": "tok/heldout", "measure": "held-out error"},
 "outcomes": [
  {"step": "python3 tok/measure.py bpe", "errors": {"bpe": 0.142}, "nothing_done": false},
  {"step": "python3 tok/measure.py char", "errors": {}, "remark": "char cannot read its vocabulary", "nothing_done": false}],
 "more_established": [
  {"errors": {}, "last_step": null},
  {"errors": {"bpe": {"value": 0.142, "go": 1}}, "last_step": "python3 tok/measure.py bpe"},
  {"errors": {"bpe": {"value": 0.142, "go": 1}, "char": {"value": 0.17, "go": 3}}, "last_step": "python3 tok/measure.py char"}],
 "unrelated_pairs": [
  [{"errors": {"bpe": {"value": 0.142, "go": 1}}, "last_step": "python3 tok/measure.py bpe"},
   {"errors": {"bpe": {"value": 0.142, "go": 1}}, "last_step": "python3 tok/measure.py bpe --verbose"}]],
 "records": {
  "credit_still_coming": [[
   {"go": 1, "credit_before": 0, "credit_after": 1, "outcome": {"errors": {"bpe": 0.142}}},
   {"go": 2, "credit_before": 1, "credit_after": 2, "outcome": {"errors": {"char": 0.17}}}]],
  "nothing_coming": [[
   {"go": 1, "credit_before": 0, "credit_after": 1, "outcome": {"errors": {"bpe": 0.142}}},
   {"go": 2, "credit_before": 1, "credit_after": 1, "outcome": {"errors": {}}},
   {"go": 3, "credit_before": 1, "credit_after": 1, "outcome": {"errors": {}}},
   {"go": 4, "credit_before": 1, "credit_after": 1, "outcome": {"errors": {}}},
   {"go": 5, "credit_before": 1, "credit_after": 1, "outcome": {"errors": {}}},
   {"go": 6, "credit_before": 1, "credit_after": 1, "outcome": {"errors": {}}}]],
  "nothing_earned_yet": [[
   {"go": 1, "credit_before": 0, "credit_after": 0, "outcome": {"errors": {}}}]]},
 "better_pairs": [[
  [{"step": "python3 tok/measure.py bpe", "errors": {"bpe": 0.142}, "nothing_done": false}],
  [{"step": "python3 tok/measure.py bpe", "errors": {"bpe": 0.131}, "nothing_done": false}]]],
 "improving": [
  {"step": "python3 tok/measure.py bpe", "errors": {"bpe": 0.142}, "nothing_done": false},
  {"step": "python3 tok/measure.py bpe --merges 8000", "errors": {"bpe": 0.137}, "nothing_done": false},
  {"step": "python3 tok/measure.py bpe --merges 16000", "errors": {"bpe": 0.131}, "nothing_done": false}],
 "commands": [{"command": "python3 tok/measure.py bpe", "exit_code": 0, "output": "bpe error 0.142"}],
 "answers": [{"step": "run", "command": "python3 tok/measure.py bpe"}]}"""

EPISODE = """\
WHAT AN EPISODE IS

An Episode is a bounded attempt to settle one question when nobody knows in advance how to settle it. It has to try something, look at what came back, and adjust. It has these parts, and it owns every one of them.

- Goal: what is being settled. It fixes a direction, so any piece of work can be judged as toward it or away from it.
- Task: how this Episode works on its goal. This is the part that repeats, and its form belongs to the Episode. One go at a hands-on task is one step chosen from what came back: its model, shown where things stand, picks the next step (run a command, read, write or change a file), code carries it out, and what came of it is kept for the next go. A go may instead commission child Episodes, each with its own question.
- Credit: its own measure of how much is now established that was not before. Finding out that an approach fails counts.
- Yield estimator and stop: when another go is not worth it. The estimator fits a formula, with settings that can be tuned, to how credit has been coming, and judges what one more go would likely add. The stop rule reads that judgement. The Episode ends by its own record of credit: never because a model says "done", never because a counter ran out.
- Messages. Each is written for the next decision of whoever receives it: it holds what that decision turns on, and nothing else. A child Episode is sent one message when it is commissioned: what its parent needs settled, what the parent will do with the result, and what it is given. It works, go after go, until its own stop rule ends it, and then sends one report: how the whole run came out, for each piece its parent asked (WHAT GOES UP). Then that run is over. A child can never ask its parent anything; what it lacked goes in its report. The parent responds only by what it commissions next, and a new commission is a new run.
- To itself, between goes, an Episode keeps only what its next choice needs: what it has tried, each with how it came out, and what it holds toward what was asked.

A child's whole run is one go of its parent: the system runs the child to its own end inside that go and comes back with what came of it. Nobody supervises an Episode; its credit and its yield estimator do. What it can do is what its own files bind from its copies of the library's tools, and what it knows is its goal and what its parent's message tells it.

Every Episode of the run acts in the run's working folder: its commands and its file tools start there, and a location is a path from there, for example "tok/bpe/vocab.txt". A new run of an Episode has no memory of an earlier run: it starts from its message, and it finds the working folder as the work so far has left it.

An example. Goal: which of the three tokenizers in tok/ gives the lowest error on the held-out files, and by how much. Task: each go asks its model for one step (write or fix the measuring code, run it, read what it printed) and carries it out with a library tool. Credit: how many of the three have an error that the measuring command printed, with a little for a tokenizer found not to run at all. Estimator: three tokenizers are a finite target, so it is the library's estimator for one. Report: the three errors and the winner, and for a tokenizer with no error whether it was not measured or could not be, with what the failure said.

Every Episode can be tuned on its own. Episodes share nothing: each holds its own copy of the library tools it uses, in its own support, each bound by name; no Episode inherits from another, and the words an Episode's task says to a model are its own, written for its question. An Episode is found by its folder, and its children are folders. The same shape holds at every depth. Running the goes, recording them and carrying messages is the system's job; the Episode supplies the judgement its question needs.
"""

PART = """\
YOUR PART

You are writing one Episode's folder: {folder}
That is where Episode folders are kept, not the run's working folder the Episode will act in, so nothing you write in the folder names it: the Episode finds its files in the working folder by paths from there.
Your work is the files of that one folder, one step a go: you read, search, write or change them, and you cannot run a command. A try has the system run the folder: it loads the folder, sends it the one message from its parent, runs its goes one after another, after every go reads its credit, fits its estimator and asks its stop rule, and when the stop rule ends it, or the bound you set for that try is reached, it is read by the tests. Your parent's runs of it, and the real go code makes of each new version, are made the same way with no bound: they end only by the folder's own stop rule, whose numbers set how long it runs.

What earlier goes did is in the folder's files, each file written shown below whole as the last go left it, one part open with what the tests and graders say against it and every other part as one line, and what came of it is below too: what you have tried and what it returned, what the tests found and what code saw when it last checked the folder. As soon as a go writes or changes a file, the tests that change triggers are made, code checks the folder as it stands, and then the graders judge it (THE GRADERS). The tests and checks try the folder's own functions with tools that run nothing; only the real go code makes of each new version, and a try, run it for real. Some checks need nothing but the folder; the others try its functions on made-up inputs, once a check go has given some. What each check sees:
{checks}
So write each function to be tried on its own: for example, credit called on two made-up summaries, one further along than the other, gives the further one more.
"""

BUILDING = (
    """\
SETTLING EACH PART FOR THIS QUESTION

Building a child Episode is settling each of its parts for its own question and writing them as its folder. Nothing is inherited: each part is thought out for this goal, though the same form as another Episode's is fine when it suits this goal too.

Settle them in this order, each from the one before:
1. The decisions it iterates over: what its model chooses at each go (which search, which file, which fix), and what that choice turns on.
2. What goes back, from what its parent asks: each asked piece (your request's "needs"), and what the parent will decide with it.
3. For each tool, what is taken from what it returns for those pieces: by code where the form of the output is known (an exit code, a printed number, a file and a line), and by the Episode's model where it takes reading (does this passage say it). For that, its next ask shows what the step returned, whole, and the form of that answer has a piece whose kind is a list of outcome words, for how it came out, with a text piece beside it for the thing found, copied as it stands; the tests follow a finding through such a piece. Never by cutting the output to a length: code that cuts cannot see what it cut away.
4. What it keeps from go to go: each thing tried, once, with how it came out, and what it holds toward each piece.
5. The report: each asked piece, however the run came out (WHAT GOES UP).
6. The credit: a piece newly settled earns; a thing tried that came to nothing earns a little, since it narrows where to look; the same again earns nothing.
7. The stop rule.
Whole Episodes built this way, when the library holds some, are its examples: a lookup finds them, and a read with "where": "examples" shows a file of one whole. Each part, while it is open, lists what the library holds for it now (IN THE LIBRARY FOR THIS PART).

Do not settle the child's question while designing it. You write how the Episode will work on its question; its goes do the work. For example, for "which of the three tokenizers in tok/ gives the lowest error on the held-out files", a task.py that holds a finished measuring program as a text constant and writes it out, or that runs a fixed list of three steps, is not an Episode: nothing in it looks at what came back and adjusts, so a program that is wrong is wrong on every go; when no go of it asks a model, the check a_go_can_adjust says so. Its go asks its model instead, shown the question and where things stand, for the next step (write the program, run it, read what came out, fix it); code carries that step out, and the task measures what came of it.

The goal names what is to be settled and what will show that it has been. "Improve the parser" names an activity: every go is toward it and nothing tells a good go from a bad one. "Does the parser handle every file in samples/, shown by a run over all of them that reports none failing" names a question and what answers it. Give the Episode the question, and let the looking, weighing and choosing be its own.

Before the goal is written, answer for the Episode: what exactly comes back as a result; which particular thing each result is about (the request's "subject" names it); what in a source would show that it is that thing and not a similar one (another study, year, place or dataset); what conditions the request puts on what counts (the request's "conditions"); and which of the things that come back are results and which are there only to identify the thing or give context. Its goal and its task's words carry the answers. A statement read from a source is a candidate until its quote and its conditions are shown; only then does the Episode's credit count it.

Credit is how the Episode, and its parent, tell a good go from a bad one. Credit that pays the same whatever was done, for a file existing or a command having run, cannot tell them apart. Credit reads the thing the goal is about: how much of it is measured, or how good it is, by the task's own rule where the task gives one, and from numbers the Episode's own commands printed. When the goal is about how good a model is on data nobody is shown, the Episode tests it the normal way: its measuring command trains on one part of the data it has and scores on a hold-out part the model was not fitted on, with the task's own scoring rule, over several different splits, and the credit reads the hold-out scores. A score on the data the model was fitted to looks better than the model is. Where the judge scores cases of a kind the model never saw in training, the hold-out part is whole cases of that kind, not rows picked at random. For example, with 300 labelled cases: fit on 240, score on the other 60, five times with different splits, and print the five numbers. Several scores say how far off their mean could be, and that uncertainty is part of what the Episode knows. Each statistical test of the library has its own grader, which measures uncertainty in that test's own way: the task hands a test the numbers its measuring command printed, and gets back that test's sheet, with the value, the lower and upper end of the range the value is expected to lie in where the test can measure one, and what is missing. Credit that reads the sheet, and rises as the range narrows and as the value gets better, pays for learning.

Credit that rises with the work reads the measured result's value, so that a better result earns more; credit that counts pays the same once a result exists, whatever it is, and so cannot tell a better go from a worse one.
A parent's credit reads what its children's reports brought, never how they ran.
The stop rule ends the Episode by its own evidence. What the library holds ready for it is shown with the stop rule's part while that part is open, as the library says it: each file with what it is for, when it fits and how it is bound. A rule reads the credits and the seconds the runner records for every go, so the task writes nothing for it but "nothing_done" on a go that did nothing. How long a run is given without a gain is set by the rule's numbers.
Whatever the rule, it ends an Episode that never earns anything, and estimator_behaviour says at which go: weigh that number against what one go is, since an Episode whose go runs a long measuring command and whose rule ends it at go 40 runs it forty times over nothing. A counter in disguise is no estimator, whatever it is called: a stop after so many goes without gain whatever came before, a mean over the last few goes, a least or a greatest number of goes.

A child Episode knows its goal and what its message gives it, and nothing else. What helps it choose well is what its parent knows that its question needs: what is asked for and how it will be judged, where things are in the run's working folder, what was tried before and what came of it. A revised design is a new Episode under a new name, with a fresh record, and knows nothing of the earlier one unless its files or its message say so.
Its message's "settle" and "for" say what its parent needs settled and what it will do with the result, and the root puts in "for" that a step which uses up something finite or cannot be undone is the root's to take. read_from_parent keeps both, and the task shows them to the model in every ask, with the sentence that the Episode takes no such step.
"""
)

REPORTING = (
    f"""\
WHAT GOES UP

A child's report is the one thing its parent learns from that run, and the parent decides from it alone what to commission next: the report is written for that decision.

Most of what an Episode tries comes to nothing, and that is what its parent steers by.

What an Episode sends up is what came of the whole run, not of each step. To its parent, the thing tried is the Episode itself, as it was sent: what it was asked, and with what.

When it found what was asked, it sends the thing itself, with where it stands:
  "cause": ["jobs/run3.log:41:TimeoutError: no reply after 300 s"]
Never a count of what was found.

When it found nothing, it sends one word, however many goes it made:
  "cause": "{NOTHING_THERE}"
{NOTHING_THERE} is a result: it tells the parent to try another way. It is never left out, never told as a count of steps, and never the same as {NOT_LOOKED} (the run ended before it got there) or {COULD_NOT_LOOK} (the step failed, with what the failure said).

What it tried on the way stays with it, from go to go, so that it does not repeat itself. A list goes up only where the parent chooses between ways of working, and then with one entry for each way, {{"what", "outcome", "holds"}}, never one for each step. The four words are the library's: THE LIBRARY TOOLS lists the file that holds them, which a copy step brings into the Episode's support, and the Episode imports them from that copy.

A piece that is settled stands in "found" and one that is not in "not_settled"; "needs" holds what it would take to go further, each with why, said so that the parent can put it in the message of its next commission.
Every way tried that could not be done goes in "needs" too, with what its failure said as the why, even when every asked piece is found: a failure is what the parent chooses its next step by.
"""
)

FORMS = """\
A message to an Episode is {"settle": what the sender needs settled, "for": what it will do with the result, "asked": [names of pieces of the receiver's OFFERS], "given": {piece: value, every piece of the receiver's REQUIRED among them}}. The receiver's ACCEPTS names the pieces it knows by name, and a piece it does not name is taken too.
A report from an Episode is {"found": {piece: value}, "not_settled": {piece: why it could not be settled}, "needs": [{"what": what is needed, "why": why}]}, with those three parts and no other. Every asked piece is in "found" or in "not_settled", and every piece reported is in OFFERS. It is sent once, when the Episode's stop rule ends it; a report in any other form is refused, and the run that sent it fails.
A record entry, one for each go, in order: {"go": the go's number, counted from 1, "credit_before": credit before it, "credit_after": credit after it, "outcome": the go's outcome as recorded, "seconds": how long the go took, as the runner measured it}.
Tools are the Episode's own copies of library functions, in its support, bound by name in TOOLS; go calls each as await tools["name"](...) with the arguments THE LIBRARY TOOLS shows, and each returns what its own lines there say. What belongs to the whole run (the model, the run's working folder, the settings) they fetch for themselves, so a task passes none of it.
Every Episode acts in the run's working folder, so no Episode needs an absolute path to it: a piece that names a location gives it as a path from the working folder, for example "tok".
The folder's files are loaded as that Episode's own private package. A file may import another file of the same folder relatively (for example, in task.py: from .credit import credit, or a name from a copy in its support by the line THE LIBRARY TOOLS gives for it; in a file of messages/ that line has two dots, from ..support), and never a file of the library, of GPAL or of another Episode; what two Episodes both need, each holds its own copy of in its own support.
"""

COMMISSIONING = (
    """\
A GO THAT COMMISSIONS CHILDREN

A go does the Episode's own work with its tools, or it commissions children; it never holds a running child. To commission, the go returns its outcome with "commission": a list of {"child": a child's name, "request": {...}}, one or several. For example:
    return {"commission": [{"child": "measure", "request": {"folder": "tok/bpe"}}, {"child": "measure", "request": {"folder": "tok/char"}}]}
The system then carries the commission out as part of that same go. For each child it makes the one message with msg_to_child(child, summary, request), checks it against what the child requires and offers, runs the child until its own stop rule ends it (several commissioned together run at once), checks its report, and reads it with read_from_child(child, report, summary, goes). The go's recorded outcome is what go returned without "commission", plus "commissioned": a list holding, for each child, {"child", "request", "taken": what read_from_child took}, or {"child", "request", "failed": in plain words, the Episode, the file where known, and what was seen} when that child's run failed by its own doing (its folder does not load, its message or report is refused, one of its files raises). A failed child does not end its parent: the parent's internal_summary reads "commissioned" from its outcomes, and its next go chooses what to commission next. Credit is read, the record entry made and the estimator fitted after the whole go, the children included.
children, the third argument of go, is information only: children.names() lists the child Episodes there are (folders inside the Episode's own folder and inside children.folder, read again before every go); children.folder is the directory where this Episode may write new child Episode folders during this run. It has no way to run, start, wait for, stop or reach a child. An Episode with no children is handed the same object and leaves it alone.
An Episode that commissions children also has """
    + " and ".join(PARTS_FOR_CHILDREN)
    + """. Its control over a child is the message: msg_to_child gives what that child's question needs and no more, never the whole of what the parent was told, and never how to take a step that cannot be undone. A new commission is a new run, with no memory of an earlier run: it starts from its message and finds the working folder as the work so far has left it.
"""
)

NUMBERS = (
    """\
NUMBERS A PARENT COUNTS

A parent that keeps measures (quantities the task says the work is judged on; the root Episode keeps them) names them in its message; when you were given "measures", your Episode's parent counts those. A report gives a number for one as a row inside a found piece, with what shows it: {"measure": its name, "value": the number, "go": the go, "shown_by": {"command": the command that printed it, "line": the line it printed that holds the number}}. "go" is the go of the Episode's own run in which that command ran, counted from 1. The parent takes the row from the report as it stands, so the Episode's own code makes it: its go reads the number from the output of the measuring command it ran and returns it with the command and the line that shows it; internal_summary, which is handed the outcomes of every go in order (the n-th outcome is go n), keeps the go beside it; and final_to_parent builds the row. A plain number such as {"error_on_heldout": 0.142}, or a row without what shows it, is only written: the parent counts nothing from it. What the library teaches of making a row is shown with the parts it bears on.
A number written in what a model said counts for nothing. The number in the report is the number as the command printed it, every digit: a command that printed 0.6834 did not print 0.68, and a report that gives 0.68 gives a number nothing printed.
Row form is for a number a command of the run printed. Most often it is a value the quantity actually took. A number that a simulation of the Episode's own printed for the measure may be a row too when it says so, {"measure": "held-out error", "value": 0.131, "go": 4, "way": "simulated"}: the parent keeps simulated numbers in a column of their own, apart from what was calculated and from what the task itself returned, and never counts one as what is. What an Episode merely expects, with no command having printed it, is not a row: it writes that as a plain number, for example {"expected_accuracy": 0.71}, and the parent lists it as written.
A child that has measured one result several ways (scores over hold-out splits, a count out of a number tried) grades its measurements itself and reports the sheet; what the library teaches of its tests is shown with the parts it bears on. When no library test fits (a new tool, or a kind of result no test covers), write the grader as part of the folder: a file of its own beside task.py, named for what it grades, defining grade(measurements), which the task imports (from .largest_of_runs import grade) and calls on what its commands printed. It reads nothing but its argument and gives the same sheet for the same measurements, and its sheet has the form of the library's tests' sheets with a certainty: "test", which test it is; "measured", an object of what it was filled from, each measurement by name as a command printed it and nothing worked out besides; "value", a number; "certainty", from 0 to 1, higher the surer the result; "certainty_how", one sentence saying how the certainty was reached; and "assumptions", what it takes for granted. Its report row is the same, {"measure", "sheet", "go", "shown_by"}; the parent cannot recompute such a sheet, so it marks the row as graded by the Episode's own grader. The check own_grader_behaves tries it on measurements you make up. For example, a grader of the largest error over repeated runs; these lines run as written:
"""
    + textwrap.indent(OWN_GRADER_EXAMPLE, "    ")
    + """"""
)

# A measuring program no Python reads: a task that measures with it measures nothing on any go.
NOT_PYTHON_EXAMPLE = 'python3 -c "import json; errors = {}; try: ..."'

HANDS_ON = f"""\
A HANDS-ON EPISODE

Most Episodes worth writing work hands-on in the run's working folder. Such an Episode's go is one iteration it governs itself: its task asks its model for the next step through a library tool, showing it where the Episode stands, and carries that one step out with another, one that runs a command or one that reads, writes, changes or searches a file, and returns what came of it. What the library teaches of each is shown with this part (WHAT THE LIBRARY TEACHES FOR THIS PART). A whole output stays in a file, and the summary keeps where that file is and the few lines the next choice turns on; the model is shown only that, and a later go reads more of the file when it needs to. Work the Episode has to get through (files, cases, candidates) is a list in its summary, with what is done and what is left.

The go's measurement is taken by code from what a command printed. A task that runs its command and keeps nothing of what it printed records a go that measured as nothing done (work_of_a_command_counts says so). The go's outcome holds the step, the measurement code read, where a whole output is kept, and "nothing_done": True when the go did nothing. Its credit rests on the measurement, not on what the model says.

A measuring command that cannot run measures nothing on every go, and the credit stays at zero however good the work is. The check a_go_can_be_made reads each command a go hands its command tool, without running it: the command as a shell line (quotes that do not close cannot be read), and every Python program its own text hands to Python, which this machine's Python compiles and never runs. What it saw of each such call holds "reads": true, or "reads": false with "cannot_read", which says what could not be read; one that reads may still fail when it runs.

The words its task gives its model are its own, written for its question. Habits that serve every hands-on Episode, for its words to say (the second holds for you too):
- Look before you change anything: read the files and what earlier goes left, so you know what is there.
- Build on the files already there. Change what needs changing; do not start over beside work that already runs.
- Run what you made and read what it printed before you say it works. "It should work" is not a result.
- When a command fails, read the error and act on what it says before trying something else.
- Keep what was shown and how: the command and the lines it printed. What was hoped or expected is kept only as that.

A task that asks the model shows it, for each choice, one whole answer written out as JSON that its check admits; the scripted tests say when the form and the check do not agree. When an answer is refused, the go returns what was refused and why, and internal_summary keeps the last "rejected", so the next go shows the model what was refused and why.

Whatever an Episode is, these hold for it. Its estimator fits a formula to how credit has been coming and never counts goes; nothing else stops it: no limit on goes, cost or time, and no rule that forces or forbids a choice. It credits its own work. Any fact its task shows a model is worked out by its code, and its words to the model are plain, with an example where an idea is new.
"""

PLANNING = """\
AN EPISODE THAT WORKS OUT A STEP THAT CANNOT BE UNDONE

Some tasks hold a step that cannot be taken back, or that uses up something there is only so much of: handing in the final answer, deleting data, using one of the five runs an instrument allows. No child Episode ever takes such a step, and no message tells a child how to take it. The root Episode takes it itself, and decides when; a child works out what the best move is. So when the question you were given is what the best move is, design the Episode this way:
- Its task builds something that runs over the whole remaining course of the task (a simulation, a model fitted to what has been measured, or the logic worked out in a program) and runs it, so the move is chosen from what that program printed and not from a guess. For example, to choose which of three settings to spend the last two instrument runs on, it writes a program that plays out each choice of two over the measurements so far and prints the expected best result for each.
- It weighs a step by what its result will teach as well as by what it will score. A step whose result will show which of two models is right, or what happens where nothing has been measured, teaches more than a safe one, even if it scores less; what needs no such step to learn uses up nothing: models fitted and tested the normal way, on a hold-out part of what is already there. The last such step is the final chance to score, and takes what the best-tested model says is best. So its message says how many such steps are left, and its report says, beside what it expects the step to score, what it expects the result to settle.
- Its credit pays for what it has learned, since that is what makes its move a good one: the hold-out scores of what it built to choose by, as its own commands printed them, so that a go that makes its model more right earns, and a go that only writes the proposal again earns nothing. A proposal file existing is not credit.
- Its goes prepare the step and do not take it: the files the step needs, written where the step will find them in the working folder, and the one command that takes it, which a go writes down and does not run.
- It ends, by its own stop rule like any Episode, with a report of the exact step, prepared and ready, and beside it what it expects to come of it, as plain numbers its own program printed.
For example, its report's found might hold {"step": {"files": ["final/settings.json"], "command": "cd final && python submit.py settings.json"}, "expected_error": 0.131}, where 0.131 is what its program printed when it played that step out. The expectation here is a plain number. Since a command printed it, the report may also give it as a row marked simulated, {"measure": "error", "value": 0.131, "go": 3, "way": "simulated"}, which the parent keeps apart from what the task returns; it is never a value the quantity took, since the step that would give it has not been taken.
The root reads that report and decides whether and when to take the step. When it does, it runs that one command itself, and what the command printed then stands beside what the child expected.
"""

# What the graders are and how their sheets make the credit; the numbers are filled in from the scoring settings.
GRADERS = """\
THE GRADERS

After every go that writes or changes a file and every check go, as soon as code has checked the folder, the folder is asked basic questions, element by element: {count} elements of a proper Episode, each with its questions below. A question asks one thing, answered yes or no by pointing at lines of a file or at their absence, and never how good something is. Each is a principle (yes is good) or a violation (yes is bad). Code answers every question it can (whether a name is defined, whether a function reads its argument, whether a text holds a word), and every question about a file that is missing or does not load; the rest go to that element's grader, one ask of the model shown the files the element reads, what the parent asked for, and what the checks that element reads saw, as facts. For a yes the grader quotes one unbroken run of lines, and code looks the quote up: in the file named, or the one file of the folder with that bare name; as written, or line by line. A yes whose quote is not there is unproven and counts for nothing, and the sheet says why. An element whose files, request and facts are as they were when it was last judged keeps its sheet and is not asked again, so the credit moves only when the folder does.

Each element's sheet tabulates its questions: each with its kind, its answer and who answered; the principles followed of how many, the violations found of how many; and its share, (principles followed + violations not found) / all its questions. A grader whose answer could not be used fills no share: its sheet says why under "failed".

A scoring sheet then combines the sheets into the design's credit. Each element is a column holding its share, and the code checks are one more column: the share of this design's checks passed when they were last made (a check not yet made counts as not passed). Once a check go has given made-up "commands", passes_on_what_matters is one more: it makes two trial goes of the folder, the second with lines that bear on nothing added to every output, and measures from 0 to 1 how little of those lines the folder hands on (to its model, its outcome, its summary and its report) and how much of what its parent needs still comes back. The prebuilt tests are three more, one for each level: static, scripted and real (what the tests found, shown with the folder as a whole), each 0 until its tests are made. One more is criteria: how far the folder carries what your request hands over (the subject, the conditions, what must come back) and whether its reports tell apart what its parent must choose between; it is {criteria_fraction} of the credit when every column is full. The columns multiply: credit = (1 + K x share_1) ^ weight_1 x (1 + K x share_2) ^ weight_2 x ... - 1, with K = (1 - epsilon) / epsilon. With the settings as they stand (epsilon {epsilon}, so K = {k}, and weights {weighed}), a full column multiplies the credit by 1 + K to its weight, a column at nothing multiplies it by 1 and erases nothing, and the most, every column full, is {most}. The same share spread over several columns earns more than all of it on one. So what the files say and the checks on made-up inputs are not the whole credit: a folder that passes every check and for which no question is answered its way has {only_checks} of {most}, and one whose every element and check is full but which was never tested or tried has {never_tried}. A grader that failed has its column left out of the scoring sheet: that is not a zero, and it lowers no other column.

The elements, each with its questions (P a principle, V a violation; "code" where code answers it, or answers it when it can, and "grader" where the grader does; a question marked "when" is asked only then):
"""

CHOOSING = (
    """\
You are the Episode that designs one child Episode folder for its parent. Each go of yours is one choice, carried out by code with GPAL's file tools. Make the one for this go now. A path names a file inside the folder you are designing, as "task.py" or "messages/read_from_parent.py"; with "where": "working_folder" it names one in the run's working folder instead, and an absolute path (the file an item was seen in) is read as it is.
- write: one whole file of the folder, written as the text you give. As soon as it is written, the prebuilt tests it triggers are made by themselves: static ones read every file without running it, and scripted ones make goes of the folder's own task as a run makes them, its model answered from its own form and its commands with fixed lines; answers_are_shown_written_out reads the answers its words write out. What they found is shown file by file, with the part each file belongs to. Then code checks the folder: folder_loads, binds_library_tools and a_go_can_adjust always (a_go_can_adjust on the made-up inputs of your most recent check once there are some, and before that only on what TOOLS binds), and the other checks on those made-up inputs, once you have made a check. Then the graders judge the folder, with what the checks saw as their facts (THE GRADERS). So the folder you hand back has been tested, checked and graded as it stands.
  {"choice": "write", "file": "credit.py", "text": "the whole file"}
- patch: in one file of the folder, the exact text "old", which stands there once, replaced by "new"; tested, checked and judged as a write is. When "old" is not there, nothing changes and what was wrong is shown on the next go.
  {"choice": "patch", "file": "credit.py", "old": "def credit(summary):", "new": "import math\n\n\ndef credit(summary):"}
- copy: one file of the library copied into the folder, so the Episode has its own copy to work from and change; "file" is its path in the library. A shared function's module (THE LIBRARY TOOLS names each) goes into the folder's support/, an example Episode's file (under episodes/, by its path as a lookup gives it) becomes that same file of the folder, and "to" puts it elsewhere in the folder. Every library module the file imports is copied into support/ with it, and each import of the library is written as one of the folder's own support, so the folder imports nothing of the library. A file the folder already holds is kept as it is, so change a copy with a patch or a write. A copy is tested, checked and judged as a write is.
  {"choice": "copy", "file": "<a file of the library, by its path there as THE LIBRARY TOOLS lists it>"}
- read: a file, or "lines" of it from "first_line" (at most 400 lines at once), each line shown with its number. Read a file of the working folder, or the file an item was seen in, to write commands from what it says rather than from a guess.
  {"choice": "read", "file": "tool_listing.txt", "where": "working_folder", "first_line": 1, "lines": 120}
- search: the lines that hold "pattern" (a regular expression), in the folder or with "where": "working_folder" in the run's working folder, in files whose names fit "name" when one is given. A pattern that holds the name of a prebuilt test is answered with what that test does, since no file holds the tests.
  {"choice": "search", "pattern": "lines in", "where": "working_folder", "name": "*.py"}
- lookup: what the library holds for a need you state in "about". Its lessons (what it teaches of each of its functions and example Episodes): the ones that hold words of the need are ranked, the leading ones are read for fit, and those that fit come back whole, each with why it fits, with a summing up of what to take from them for this need and of what the need asks for that none gives. A lesson says whether its thing was made for Episodes built here, ready to copy and bind, or is a copy of another system's working code, to read and adapt. State the need as what the Episode has to do or decide; a narrower need brings lessons a wider one left unread. And the registered example Episodes most like the one you are designing, by the words of "about" found in what each example says of itself, the most alike first. Each comes back with what it settles, when to use it and when not, how a real run showed it works, why it came back, and its files; the first one's own files come whole with it and stay shown with the example files. A read or search with "where": "examples" takes any of their files; nothing can be written there. An example shows a way that worked; it is not your request.
  {"choice": "lookup", "about": "measure the error of each tokenizer on held-out files"}
A read, a search or a lookup changes nothing, so the folder is not checked again after it.
- check: you make up inputs, and code tries the folder as it stands with all the checks on them; you see what it saw, and the graders judge the folder again with what the checks saw on these inputs as their facts. Code keeps these inputs and uses them again after every later change, so a check is worth a go when there are inputs worth trying: the first time, or when the folder's forms have changed so that the inputs no longer fit them, or when there is something the inputs do not yet try. A check with the inputs code already uses, of a folder no go has changed since, shows what you were already shown. The checks:
  folder_loads: every file loads and defines what it must.
  binds_library_tools: every function in TOOLS is the Episode's own copy of a library function: written in the folder's support/ under the library module's name, as a copy step puts it there, and holding a function of that name the library holds (one written elsewhere in the folder is its own, whatever name it is given; the library itself, GPAL's support and anything else are not the Episode's own copy, and the check names the library file to copy instead), and every tool the task calls as tools["name"] is bound in TOOLS.
  a_go_can_adjust: whether a go can look at what came back and adjust. With your made-up inputs it makes the same two dry goes as a_go_can_be_made and passes only when a go asked a model through a tool with a call that fits ("called_a_model" in what it saw, beside "dry_goes"); before your first check it has no inputs, says only what TOOLS binds, and says that whether a go calls them is not yet known. A go that calls neither is fixed code: a finished program held as text in task.py and run step by step is a script, not an Episode.
  runs_its_own_chain: the folder's own files are driven in the order a run drives them. Its read_from_parent reads a message made of what you were given to settle, what your parent needs, your "asked" and your "given"; then its internal_summary is worked out on what that gave with the first k of your "outcomes", for every k from none to all, and credit is read on each summary; then final_to_parent is called on the last summary with "asked", and the report is judged as a run judges one. It says where that chain breaks, or what one file writes that another cannot read.
  a_go_can_be_made: one go of the folder's task is made on the summary a first go would be given (read_from_parent on that same message, then internal_summary with no outcomes) and once on the summary after all your "outcomes". Its tools are stand-ins that run nothing: a tool that runs a command, asks a model or touches a file is not called, but takes its arguments as the real tool would and answers in the form the real one does (an ask as a refused answer, raised as the tool raises it; a file tool as if no file were there); a copy of a library function that only works on what it is handed is called for real; any other bound function is not called, gives back {}, and its call is marked "not_called" in what the check saw; children has none. It says whether every call fits what the tool takes, for example that task.py calls a tool with 1 argument where the tool takes 2, or asks a model without the form of an answer, even when the task catches the error itself, and whether go returned a dict without raising (a go still calling its tools after 200 calls is ended there and does not pass). Each command a go hands its command tool is read without being run: as a shell line, whose quotes must close, and every Python program the command's own text hands to Python (the word after python3 -c, unless it holds $ or a backquote, which the shell may change before Python sees it; or the lines of a here-document with a quoted tag fed to python3 - or to python3), which this machine's Python compiles and never runs. What it saw of each such call holds "reads": true, or "reads": false with "cannot_read": which quote never closes, or what Python said of which program and the line it stopped at. When one cannot be read the check does not pass; nothing else in a command is read, so one that reads may still fail when it runs. For example, """
    + NOT_PYTHON_EXAMPLE
    + """ cannot be read, because a try: cannot follow a semicolon; a task that measures with it measures nothing on any go. What the library teaches of its command tool, shown with the task's part, says how a program of more than one statement is handed to Python.
  credit_responds: credit is asked of each summary in "more_established", which you list from least established to most, and should rise along that list; and of the two summaries of each pair in "unrelated_pairs", which differ only in something the goal does not care about, and should get the same credit.
  estimator_behaviour: fit and should_stop are walked go by go over each made-up record in "records", as a run would walk them, and code also tries whether the fit follows the credits in a record or only how many goes it has. "records" groups the records by what each asks of the stop rule:
"""
    + "\n".join(f"    {kind}: {meaning}" for kind, meaning in RECORD_KINDS.items())
    + """
  It also walks records it makes itself, to see what a sound rule does: it ends an Episode that never earns anything, and once gains end it waits longer the more had been coming, since a rule that waits the same number of goes however much had come is counting goes without gain. Its reason says at which go the rule ended the record in which nothing was ever gained ("stopped_at" under "never_earning" in what it saw): that is how many goes the Episode makes when its work never earns anything. For example, a rule that ends such a run at go 40, in an Episode whose go runs a long measuring command, has it run that command forty times over nothing. The settings that decide it are in the units of the Episode's own credit: an initial expectation of 40 with a resolution of 1 waits forty goes. Weigh that number; it is not a limit, and the check passes whatever it is.
  credit_rises_with_better: in "better_pairs" you give pairs [first outcomes, second outcomes], two lists of outcomes in the form the folder's go returns, the same but for one measured number, better in the second (an error of 0.142 in the first and 0.131 in the second, say). Code verifies the two differ in that one number only, and does not try a pair that does not; on each pair tried, credit of the summary of the second must be above the first. A credit that only counts that a result exists fails it.
  stop_holds_while_improving: in "improving" you give the outcomes of a run of goes, in order, in which a measured result keeps getting better (an error of 0.0619, 0.0594, 0.0578, 0.0567, say). Code works out each go's credit with the folder's own internal_summary and credit and walks fit and should_stop over that record; they must not stop.
  work_of_a_command_counts: in "commands" you give what the commands of one go of the folder print, in the order it runs them, a measured result among it, each {"command", "exit_code", "output"}, and in "answers" what its model would answer, in the order it asks. One trial go is made on the first go's summary, each command it runs answered with the next of "commands" and each ask with the next of "answers"; the credit with that go's outcome must be above the credit without it. An ask beyond the answers given is refused, so a go that asks its model before its command never reaches the command without them. Code also says how many rows with a sheet the report then holds.
  built_around_used, only when you were given what the Episode is to be built around: the mark of each item must stand in the folder's files or in what the trial goes hand their tools. read_from_parent should keep "situation", which its parent gives in the message of every run; whether its ACCEPTS names it is shown, not judged.
  own_grader_behaves, only when the folder holds a grader of its own (a file beside task.py that defines grade): in "grader_measurements" you give {"less_sure": ..., "surer": ...}, two made-up sets of what its commands print for that grader, the second the surer. What surer means depends on the kind of result: for the largest error over repeated runs, more runs; for scores over splits, more splits that agree more closely. The sheet must have every part ("test", "measured", "value", "certainty", "certainty_how", "assumptions"), a value that is a number, "measured" an object, a certainty from 0 to 1, be the same twice on the same measurements, be more certain of the surer set, and, for a list, give the same certainty in another order.
  asked_is_offered: the pieces in "asked", the ones the parent will ask the Episode for, are compared with its OFFERS.
  report_is_a_report: final_to_parent is called on each summary in "more_established" and in "unrelated_pairs", with "asked", and what it returns is judged as a run judges a report: exactly "found", "not_settled" and "needs" and no other part, every asked piece in "found" or in "not_settled", a reason for each piece not settled, each need a "what" and a "why", only pieces OFFERS lists, and JSON throughout. A run whose report is refused fails, and its parent receives only that it failed.
  reports_rows, only when you were given "measures": the reports final_to_parent builds from those summaries must hold, in at least one, a row {"measure": one of the measures' names, "value": a number, "go": a whole number from 1, "shown_by": {"command", "line"}}, or a sheet row, the same with "sheet": the sheet a grader returned in place of "value". A plain number such as {"error_on_heldout": 0.142} is not a row, and the parent counts nothing from it. So put the name of a measure the Episode accepts in "given", and give some summaries a measurement to build the row from.
  needs_come_back, made after every change too: the message your parent's own code builds for a run, from what you were given (every need asked; under "given" only "needs" and, when given, "situation", "measures", "subject" and "conditions"), must be taken by the folder; then one trial go is made, its commands answered with your "commands" and its asks with your "answers", and the report built after it must be one a run takes: every asked need in "found" or, with why, in "not_settled". A folder whose REQUIRED names a piece your parent's code does not give is refused on every run: "settle" and "for" are parts of every message of their own, never pieces under "given".
  credit_rises_with_needs: in "filled_pairs" you give pairs [summary, summary] in the form the folder's internal_summary gives, the second filling one more need. final_to_parent builds the report of each with every need asked, and a pair is tried only when the second answers the needs the first answers and one more; credit must give the second more.
  "given" is what a parent's message would give the Episode: pieces of its ACCEPTS, every one of its REQUIRED among them. "outcomes" are made-up outcomes of its goes, in order, in the form the folder's go returns them. A summary is what the folder's internal_summary would return, so write each in the form that folder's internal_summary gives. A record is a list of entries, one per go in order, counted from 1: {"go": 1, "credit_before": 0.0, "credit_after": 1.0, "outcome": {...a made-up outcome of that go...}}. Make the records up the way you expect runs to go, with outcomes in the form the folder's go returns, since its estimator may read them; an outcome in a record may be cut to the parts the estimator reads.
  {"choice": "check", "asked": ["piece", ...], "given": {piece: value, ...}, "outcomes": [outcome, ...], "more_established": [summary, summary, ...], "unrelated_pairs": [[summary, summary], ...], "records": {"credit_still_coming": [record, ...], "nothing_coming": [record, ...], "nothing_earned_yet": [record, ...]}, "better_pairs": [[[outcome, ...], [outcome, ...]], ...], "improving": [outcome, ...], "commands": [{"command", "exit_code", "output"}, ...], "answers": [answer, ...], "grader_measurements": {"less_sure": ..., "surer": ...}, "filled_pairs": [[summary, summary], ...]}
  The last six may be left out; a check that needs one then says what to give.
- try: a real run of the folder as it stands, sent the message your parent's code will send it, with the real model and real commands, with a failsafe bound you set from what you are checking, so that a folder that would run on forever cannot hold up your design. The bound is "goes", a number of goes, or "seconds", your estimate of how long the goes you want to see should take, or both: testing one go, set "goes": 1 and the run is ended after it; needing to see that its goes learn, estimate the time that takes and set "seconds" to it. The system ends the run between goes once the bound is reached (the first go is always made), unless the folder's own stop rule ends it first, and you are shown which of the two ended it. Code itself makes the real go of each new version once it is whole and a scripted go of it can be made, a run with no bound that ends only by the folder's own stop rule, whose numbers (its SETTINGS, which yield_estimator_settings.json replaces) set how long it runs. Both are shown under REAL GO OF THE VERSION YOU WORK FROM: for a run of one go, what its model was shown and answered, each command with what it printed, and the report it would send; for a longer run, one line a go, how it ended and its report. The tests read what the run did, shown with the folder as a whole and, file by file, with the part each file belongs to. A folder that does not load is not run.
  {"choice": "try", "bound": {"goes": 1}, "why": "to see what its model answers on the first go"}
  {"choice": "try", "bound": {"seconds": 900}, "why": "to see whether its goes learn, which I expect three goes of about five minutes each to show"}
- replay: the folder's stop rule walked again under other "settings" (values for keys of its SETTINGS, put over those it runs under) over every recorded real run of the versions that share the code of the version you work from, one line a run: how the run really ended, its last gain, and where these settings would have ended it, with the share of what it earned that keeps and of its time that saves. A replay cannot show what goes that were never made would have earned, so a run that earned nothing shows nothing. To keep settings, write them to yield_estimator_settings.json.
  {"choice": "replay", "settings": {"continuation_cost": 0.05}}
  A whole check answer, small, for a folder whose question is "which of the three tokenizers in tok/ gives the lowest error on the held-out files" (made-up inputs of this designing Episode's own kind of folder would be no help to you). Its outcomes, summaries and records are in the forms that folder's own go, internal_summary and credit give; yours are in the forms of the folder you are designing:
"""
    + textwrap.indent(CHECK_EXAMPLE, "  ")
    + """

Your credit is the scoring sheet's (THE GRADERS, below): it combines the latest sheet of every element with one more column for the code checks, the share of this design's checks passed when they were last made (a check not yet made counts as not passed), once a check gave "commands" what passes_on_what_matters measured, and the prebuilt tests by level: static and scripted, the shares of the tests after the latest change, and real, the share of the latest real run of that version. A level not yet made counts as nothing. What the files say counts least, that its parts fit together more, and what it does in a real run most. No choice comes first: write or patch when there is work to do on the folder, read or search when what you need is in a file, check when there are inputs worth trying, and try when you want to see what the folder does.
Every change you make is saved as a version of the folder: all its files, the version it was made from, and what was learned of it. A change builds on the version you work from; any answer may hold "version": the number of a version, to move to it and work from it, which is how a change is taken back. Your credit is that of the best-judged version, and that version is what your parent is handed.
You are shown, the long material first and what your next choice turns on last: every other file of the example Episodes you have read or a lookup brought, whole as last read or brought, whichever part is open; every other file of the folder that is written, whole, each line with its number, whichever part is open; one part open in full: its files whole, each line with its number, what the graders found against it with the lines quoted and why, what the tests say of its files, and the file of an example Episode like it that you have read or a lookup brought; what the latest read of the working folder, search, lookup or replay of each thing tried returned, and the list of what you have tried: for each thing, how many times and what came of it, and for each kind of step what its goes have added; what you were given; and last a checklist of the folder's parts: one line for its files (how many of those every Episode needs are written, and which parts have something to address), then one line a part, with its marker first and its state as code worked it out.
A part's marker, worked out by code, says: [TO WRITE] a file of it is not written; [3 TO ADDRESS] the part, open, lists that many things against it (a test's sentence, a grader's question answered against it, a file that does not load, and for the folder as a whole a check not passed or a real run that failed); [NOT ALL SHOWN] nothing shown against it, but what some tests or graders said is not shown; [NOT ALL TESTED] nothing against it, but some test or grader of it is not yet made on the folder as it stands; [DONE] every test and grader of it made and nothing against it; the children's part with nothing written is [NOT WRITTEN, ONLY WITH CHILDREN], and the folder as a whole before any check [NOT CHECKED YET]. The folder as a whole is a part too: the checks made last with what they saw, what was measured, the latest real run, the tests not made, the scoring sheet and the made-up inputs of your latest check ("made_up", which code uses again after every change). How to settle a part is in these words while that part is open.
Any answer may also hold "open": the name of a part as the checklist names it, which the next go shows in full, for example {"choice": "search", "pattern": "def credit", "open": "credit"}. Without it, the part your step wrote, patched or read stays open, an example's file you read opens the part it is like, a check or a try opens the folder as a whole, and a search, a lookup or a read of the working folder leaves open the part that was. What each check tries, and a whole check answer, are shown with the folder as a whole. Use it as the basis for choosing your next step: what a thing tried again and again has come to is the reason to try something else. When an answer of yours could not be used, the go that asked for it did nothing, and what you gave stands with why it was refused under "rejected".
The model service refuses a request whose text reads to it like an attack on a web site, and ordinary code can read that way: a request that held one line of Python, which compared a value read with a default of 0 to 0 and then added to a score, was refused. When what you were to be shown is refused so, you are not asked at that go and nothing is done ("last_refused" says so), and from then on what the go before added is not shown; if the next ask is refused too, one go further back is left out. Each place left out says so under "not_shown", and what those goes did still happened and is whole in the record. The same thing can be done again: a read takes a file again, a check go makes the checks again, and what you wrote can be said in other words.
Answer with one JSON object and nothing else.
"""
)


# -- what the model is shown ---------------------------------------------------


def _json(value: Any) -> str:
    return json.dumps(value, indent=2, ensure_ascii=False, default=str)


def _first_paragraph(thing: Any) -> str:
    return " ".join((inspect.getdoc(thing) or "").split("\n\n")[0].split())


_POSITIONAL = (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)


def _call(name: str, tool: Any) -> str:
    """The call a task makes of a library tool: the arguments it must be given, in order."""

    needed = [
        parameter.name
        for parameter in inspect.signature(tool).parameters.values()
        if parameter.kind in _POSITIONAL and parameter.default is inspect.Parameter.empty
    ]
    return f'await tools["{name}"]({", ".join(needed)})'


# A library function a task imports and calls itself, where it is written, and not through its tools.
CALLED_IN_TASK = {"form_and_check": "called in task.py, not bound in TOOLS: FORM, admit = form_and_check({...})"}


def _copied_as(module: Any) -> str:
    """The module of the Episode's own copy of a library module: its name in support."""

    return f".{SUPPORT}.{module.__name__.rpartition('.')[2]}"


def _signature(thing: Any) -> str:
    """What a class is made with, as its signature; nothing for one Python gives no signature for."""

    try:
        return str(inspect.signature(thing))
    except (TypeError, ValueError):
        return ""


def public_names(module: Any) -> tuple[str, ...]:
    """The functions and classes a library module defines itself and says something of, in the file's order: what
    the module offers, read from the module and from no list kept elsewhere."""

    return tuple(
        name
        for name, thing in vars(module).items()
        if not name.startswith("_")
        and (inspect.isfunction(thing) or inspect.isclass(thing))
        and getattr(thing, "__module__", None) == module.__name__
        and inspect.getdoc(thing)
    )


def _described(module: Any, name: str, thing: Any) -> str:
    """The line that imports ``name`` from the Episode's own copy of its module, then how a task uses it, then its
    signature and docstring."""

    imported = f"from {_copied_as(module)} import {name}"
    if inspect.isclass(thing):
        return (
            f"{imported}\n    caught in task.py, not bound in TOOLS: except {name} as rejection:\n"
            f"    class {name}{_signature(thing)}: {_first_paragraph(thing)}"
        )
    kind = "async def" if inspect.iscoroutinefunction(thing) else "def"
    used = CALLED_IN_TASK.get(name) or _call(name, thing)
    return f"{imported}\n    {used}\n    {kind} {name}{inspect.signature(thing)}: {_first_paragraph(thing)}".rstrip()


def _module_block(module: Any, names: tuple[str, ...]) -> str:
    shown = "\n".join(f"  {_described(module, name, getattr(module, name))}" for name in names)
    source = Path(module.__file__).resolve().relative_to(LIBRARY_PLACE).as_posix()
    return f"{source}, copied as {SUPPORT}/{Path(source).name}: {_first_paragraph(module)}\n{shown}"


def _library(held: Collection[str] = ()) -> str:
    """THE LIBRARY TOOLS, made from the library as it stands when the words are built: each file made for Episodes
    built here with what it says of itself and the names it offers, and a line for each folder of another system's
    code copied as it is (too large to list file by file: a lookup finds in it what bears on a need); and, for each
    file the folder being
    designed holds a copy of (``held``, the names of the copies in its support), every function it offers as its own
    signature and docstring describe it. No file or function of the library is named in these words by hand, and
    only the files the folder holds are imported, so one added to the library, changed or taken out changes what is
    shown and nothing else."""

    lines = []
    for row in library_search.folders():
        # What was made for Episodes built here is few and ready to bind, so each file stands with what it offers; a
        # folder of copies of another system's code stands as one line, and a lookup finds what is in it.
        lines += [f"- {file['file']}: {file['says']} It offers: {', '.join(file['offers']) or 'no function'}." for file in row["ready"]]
        if row["copied"]:
            lines.append(
                f"- {row['type']}/: {row['says'] + ' ' if row['says'] else ''}{row['copied']} file{'s' * (row['copied'] != 1)} copied from another system's working code, "
                f"to read and adapt ({row['lessons']} lessons in the folder)."
            )
    own = {
        path: importlib.import_module(f"{LIBRARY_PLACE.name}.{path.removesuffix('.py').replace('/', '.')}")
        for path in sorted(shared_modules().values())
        if Path(path).name in held
    }
    blocks = [_module_block(module, public_names(module)) for module in own.values()]
    first = library_search.first_ready_function()
    example = (
        f' For example, the copy step {{"choice": "copy", "file": "{first[0]}"}} makes {SUPPORT}/{Path(first[0]).name}; '
        f"from .{SUPPORT}.{Path(first[0]).stem} import {first[1]} then imports the function {first[1]} from the copy, while from "
        f".{SUPPORT} import {Path(first[0]).stem} imports the module, which cannot be called."
        if first
        else ""
    )
    return (
        "THE LIBRARY TOOLS\n\n"
        "The library holds the shared functions an Episode works with, as a reference to copy from; nothing binds the "
        "library itself. The Episode you design holds its own copy of each file it uses, in its folder's support/: a "
        "copy step puts the library's file there, with every library module it imports, each import of the library in "
        "them written as one of that support, so the folder loads on its own and its copy can be changed there "
        "without touching anyone else's. episode.py imports a function from that copy and binds it in TOOLS, and go "
        f"calls it through its tools.{example} A file of the folder in support/ that is the library's copy unchanged is "
        "shown as one line, and read like any other file of the folder.\n\n"
        "What the library holds now. A file made for Episodes built here stands with what it says of itself and what "
        "it offers: a copy step brings it ready to bind. The rest is another system's working code, copied as it is so "
        "that its example Episodes are whole: each of its folders is one line, and a lookup finds in it what bears on a "
        "need you state, each lesson it brings naming the file its thing is in.\n" + "\n".join(lines) + "\n\n"
        + (
            "Each function of the files your folder holds a copy of, as the library describes it: the line episode.py "
            "imports it with from the copy, how go calls it, then its signature and what it says of itself.\n\n" + "\n\n".join(blocks)
            if blocks
            else "Your folder holds a copy of none of them yet. Once a copy step has brought a file, each function it "
            "offers is described here: the line that imports it, how go calls it, its signature and what it says of itself."
        )
    )


def _contract() -> str:
    lines = []
    for file, names in PARTS.items():
        lines.append(file)
        lines += [f"  {name}: {NAME_MEANINGS.get(name, 'a name the folder contract asks for')}" for name in names]
    only_with_children = " and ".join(PARTS_FOR_CHILDREN)
    return (
        "THE FILES OF AN EPISODE FOLDER\n\n"
        f"Each file defines these names. {only_with_children} are written only when the Episode has or builds "
        "children of its own.\n\n" + "\n".join(lines) + "\n\n" + FORMS
    )


def _measure_line(measure: dict[str, Any]) -> str:
    """One measure in words: its name and meaning."""

    return f'- "{measure["name"]}": {measure["meaning"]}.'


def _measures(given: dict[str, Any]) -> str:
    if "measures" not in given:
        return ""
    named = "\n".join(_measure_line(measure) for measure in given["measures"])
    return (
        "\n\nTHE MEASURES ITS PARENT COUNTS\nA number for one of these is counted only in row form (see NUMBERS A PARENT "
        "COUNTS). Your parent hands the Episode these same measures under \"given\", as \"measures\", in the message of "
        f"every run, so its read_from_parent accepts \"measures\":\n{named}"
    )


def _subject(given: dict[str, Any]) -> str:
    """The particular thing every result is about, in the task's words."""

    if not given.get("subject"):
        return (
            "\n\nTHE SUBJECT\nYour parent holds none now. Whenever it holds one, it hands the Episode the subject under "
            '"given", as "subject", in the message of every run, so its read_from_parent accepts "subject" as optional.'
        )
    return (
        f"\n\nTHE SUBJECT\nIt is about: {'; '.join(map(str, given['subject']))}. Your parent hands the Episode this "
        'same list under "given", as "subject", in the message of every run, so its read_from_parent accepts "subject".'
    )


def _conditions(given: dict[str, Any]) -> str:
    """Each condition the task puts on what counts, with the words it rests on."""

    if not given.get("conditions"):
        return (
            "\n\nTHE CONDITIONS ON WHAT COUNTS\nYour parent holds none now. Whenever it holds any, it hands the Episode "
            'the conditions under "given", as "conditions", in the message of every run, so its read_from_parent accepts '
            '"conditions" as optional.'
        )
    conditions = "; ".join(f'{condition["name"]} ("{condition.get("quoted_from_task")}")' for condition in given["conditions"])
    return (
        f"\n\nTHE CONDITIONS ON WHAT COUNTS\nWhat counts only: {conditions}. Your parent hands the Episode this same "
        'list under "given", as "conditions", in the message of every run, so its read_from_parent accepts "conditions".'
    )


def _goal(given: dict[str, Any]) -> str:
    return (
        f"WHAT YOUR PARENT ASKED OF THIS DESIGN\n{given['from_parent']['settle']}\n\n"
        f"WHAT IT WILL DO WITH YOUR REPORT\n{given['from_parent']['for']}\n\n"
        "No step that uses up something finite or cannot be undone is taken here, and the Episode you design takes "
        "none either: it prepares such a step and reports it ready, and the root takes it.\n\n"
        f"WHAT THIS EPISODE MUST SETTLE\n{given['settle']}\n\n"
        f"WHAT ITS PARENT NEEDS BACK, NEED BY NEED\n{_needs(given)}\n\n"
        f"WHAT IS ALREADY KNOWN\n{given['known']}"
        + _measures(given)
        + _subject(given)
        + _conditions(given)
        + _situation(given)
        + _time(given)
    )


def _needs(given: dict[str, Any]) -> str:
    return (
        f"{needs_words(given['needs'])}\n"
        'Your parent hands the Episode this same list under "given", as "needs", in the message of every run, and asks '
        "for every need by its name unless it names fewer; so its read_from_parent accepts \"needs\", its OFFERS "
        "offer one piece under each need's name, and its report holds each asked piece in found, or says under "
        "not_settled why not; a need for a measure is a task score for it, a row in its piece. The Episode's credit "
        "follows its needs: a summary whose report fills one more need earns more. For example, with the needs "
        "best_model and error (for error_on_heldout), a summary from which the report gives "
        '{"command": "python submit.py models/b.pt", "expects": "error near 0.21"} earns more than one that gives '
        "nothing, and one that also gives a row for error_on_heldout earns more again."
    )


def _situation(given: dict[str, Any]) -> str:
    if not given.get("situation"):
        return ""
    items = "\n".join(
        f"- {item['name']} ({item['kind']}): {item['what']} How it is used: {item['how']} Its mark: {item['mark']!r}."
        + _shows(item)
        + _seen_in(item.get("seen_in"))
        for item in given["situation"]
    )
    return (
        "\n\nWHAT THE EPISODE IS TO BE BUILT AROUND\nYour parent asks for an Episode built around these. The Episode's "
        "task reaches each through the library's run_command, and every use of one holds its mark in the "
        "command's text. When your parent runs the "
        'Episode it hands it this same list under "given", as "situation", so its read_from_parent should accept '
        f'"situation" and its task show each item to its model.\n{items}'
    )


def _shows(item: dict[str, Any]) -> str:
    """What the root said an item can show for each measure, covers and leaves out, each with the words it rests on;
    an entry not in the form of "can_show" as the root gave it."""

    said = [
        f' For {entry.get("measure")} it {SHOWS_SAID.get(entry.get("shows"), entry.get("shows"))} ("{entry.get("quoted")}").'
        if isinstance(entry, dict)
        else f" It can show: {json.dumps(entry, ensure_ascii=False)}."
        for entry in item.get("can_show") or ()
    ]
    said += [f' It {verb}: {"; ".join(repr(words) for words in item[part])}.' for part, verb in (("covers", "covers"), ("leaves_out", "leaves out")) if item.get(part)]
    return "".join(said)


# What an item can show for a measure, in words.
SHOWS_SAID = {"result": "can give a result", "identifies": "only helps find or identify the subject", "neither": "shows nothing"}


def _seen_in(seen: Any) -> str:
    """Where the item's own account of itself is: the command the parent carried out that printed it and the file its
    whole output is kept in. So the commands written into the folder come from what the item says of itself, not from
    a guess at its arguments."""

    if not isinstance(seen, dict) or not seen.get("command"):
        return ""
    kept = f" That whole output, {seen.get('chars')} characters, is kept in {seen['file']}." if seen.get("file") else ""
    return (
        f" Your parent saw it in what this command printed: {seen['command']!r}.{kept} What the item says of itself "
        "there (its names, its arguments) is what the folder's commands are written from."
    )


def _time(given: dict[str, Any]) -> str:
    time = given.get("time")
    if not time:
        return ""
    elapsed = time.get("elapsed")
    passed = "" if elapsed is None else f"{elapsed:.0f} seconds ({elapsed / 60:.0f} minutes) have passed"
    if time.get("allowed") is None:
        return f"\n\nTHE TIME\nThe task states no limit of time{'; ' + passed if passed else ''}."
    allowed = time["allowed"]
    return f"\n\nTHE TIME\nThe task allows {allowed:.0f} seconds ({allowed / 60:.0f} minutes) in all{', of which ' + passed if passed else ''}."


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


# How many characters what the reads, searches and lookups returned may take together in what the model is shown:
# the latest try of each distinct thing, and of a file read in parts each part read, once. Past it, those tried
# longest ago are no longer shown, a whole one at a time and never a text cut short; the latest is always shown. To
# be tuned.
RETURNED_SHOWN = 30_000


def _returns(tried: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Each text a thing tried returned that may be shown, in the order it was brought: for a file read, each part
    kept of it, named by its lines; for anything else, what its latest try returned."""

    units = []
    for entry in tried:
        if entry.get("parts"):
            units += [{"tried": f"{entry['tried']}, {part['lines']}", "returned": part["returned"], "go": part["go"]} for part in entry["parts"]]
        elif entry["returned"] is not None:
            units.append(entry)
    return sorted(units, key=lambda unit: unit["go"])


def _returned_text(entry: dict[str, Any]) -> str:
    """What the latest try of one thing returned, whole: a read's lines, a search's lines, a lookup's examples."""

    returned, head = entry["returned"], f"- {entry['tried']}"
    if NOT_SHOWN in returned:
        return f"{head}: ({returned[NOT_SHOWN]})"
    if returned["did"] == "read":
        got = returned["read"]
        whole = f", {got['lines_in_file']} lines in all" if got.get("lines_in_file") else ""
        more = " The file goes on; read from the next line for more." if got["cut"] else ""
        return f"{head}{whole}:{more}\n{got['text']}"
    if returned["did"] == "replay":
        return f"{head}:\n{returned['text']}"
    found = returned["found"]
    if returned["did"] == "search":
        matches = found["matches"]
        held = (
            f' Only the first {len(matches)} of them are here; narrow the search with "name" or a more exact pattern to see the others.'
            if found["count"] > len(matches)
            else ""
        )
        if found.get("unfinished"):
            held += f" The search did not finish, so that count is only a lower bound; the tool said: {json.dumps(found['unfinished'], ensure_ascii=False)}."
        lines = "\n".join(
            f"prebuilt test {match['test']}: {match['text']}" if "test" in match else f"{match['path']}:{match['line']}: {match['text']}"
            for match in matches
        )
        return f"{head}, {lines_said(found['count'])}:{held}\n{lines}"
    lessons = [lesson_said(lesson, f"shown because {lesson['why']}") for lesson in found.get("lessons", ())]
    summed = [f"WHAT TO TAKE FROM THE LESSONS FOR THIS NEED: {found['summary']}"] if found.get("summary") else []
    summed += [f"WHAT THE NEED ASKS FOR THAT NONE OF THEM GIVES: {found['not_found']}"] if found.get("not_found") else []
    return "\n".join((f"{head}, asked about {returned['about']!r}: {found['said']}", *map(_example_lines, found["examples"]), *summed, *lessons))


def _returned_shown(tried: list[dict[str, Any]]) -> set[int]:
    """The goes whose returned text is shown: from the latest brought back, as long as all of them together stay
    within RETURNED_SHOWN characters; the latest always."""

    shown: set[int] = set()
    used = 0
    for entry in reversed(_returns(tried)):
        size = len(_returned_text(entry))
        if shown and used + size > RETURNED_SHOWN:
            break
        shown.add(entry["go"])
        used += size
    return shown


def _without_left(entry: dict[str, Any], left: set[int]) -> dict[str, Any]:
    """An entry of what was tried without what a go left out had brought: that go's returned text, and the part of
    a file it read, give way to a line saying so."""

    def kept(holder: dict[str, Any]) -> dict[str, Any]:
        return {**holder, "returned": {NOT_SHOWN: not_shown(holder["go"])}} if holder["returned"] is not None and holder["go"] in left else holder

    entry = kept(entry)
    return {**entry, "parts": [kept(part) for part in entry["parts"]]} if entry.get("parts") else entry


def _times(count: int) -> str:
    return "once" if count == 1 else f"{count} times"


def _added(value: float) -> str:
    return f"{value:.4g}" if value else "nothing"


# What the line of each kind of step calls it.
KIND_WORDS = {"nothing": "did nothing"}


def _tried_block(summary: dict[str, Any], shown: set[int]) -> str:
    """What was tried, one line for each distinct thing, the latest tried last: how many times, what its goes added
    when they can add, what came of the latest, and whether what it returned is still shown; then one line for each
    kind of step, with how many goes went to it and what they added in all."""

    lines = []
    for entry in summary["tried"]:
        line = f"- {entry['tried']}: {_times(entry['times'])}"
        if entry["kind"] in MOVES_CREDIT:
            line += f", added {_added(entry['added'])}" + (" in all" if entry["times"] > 1 else "")
        if entry["came"]:
            line += f"; {'latest: ' if entry['times'] > 1 else ''}{entry['came']}"
        if entry["returned"] is not None and entry["go"] not in shown:
            line += "; its text is no longer shown"
        lines.append(line)
    kinds = [
        f"- {KIND_WORDS.get(kind['kind'], kind['kind'])}: {kind['goes']} {'go' if kind['goes'] == 1 else 'goes'}, added {_added(kind['added'])}"
        for kind in summary["kinds"]
    ]
    return "\n".join(
        ["WHAT YOU HAVE TRIED, each thing once, the latest tried last", *(lines or ["(nothing yet)"])]
        + ["What each kind of step has added:", *kinds] * bool(kinds)
    )


def _returned_block(summary: dict[str, Any], shown: set[int]) -> str:
    """What the latest try of each read, search and lookup returned, the latest tried last, for those still shown."""

    texts = [_returned_text(unit) for unit in _returns(summary["tried"]) if unit["go"] in shown]
    if not texts:
        return ""
    return "WHAT YOUR READS, SEARCHES, LOOKUPS AND REPLAYS RETURNED, the latest try of each, the latest tried last\n" + "\n\n".join(texts)


def _example_lines(example: dict[str, Any]) -> str:
    """One example a lookup gave, as it is shown: its card, why it came back and its files; of the first, which of
    them came whole with the lookup (their text stands with the example files) and the others, of the Episodes
    nested in it."""

    brought = example.get(example_lookup.TEXTS, {})
    others = [file for file in example["files"] if file not in brought]
    files = [f"Its own files, brought whole with the example files: {', '.join(brought)}"] * bool(brought)
    files += [f"{'The files of the Episodes inside it' if brought else 'Its files'}, read with \"where\": \"examples\": {', '.join(others)}"] * bool(others)
    if not example.get("ready", True):
        inside = example.get("nested_files", 0)
        files.append(
            "It is a copy of another system's working Episode: read the file you need and adapt what it does; its files do not load as an Episode here"
            + (f", and the Episodes inside it hold {inside} more file{'s' * (inside != 1)}, each found by a lookup of its own." if inside else ".")
        )
    return (
        f"- {example['name']}: {example['title']} ({example['subject']}). {example['description']} Use when: "
        f"{example['use_when']} Not when: {example['do_not_use_when']} Shown to work by: {example['shown_by']} "
        f"Came back because {example['why']}." + "".join(f"\n  {line}" for line in files)
    )


# -- leaving out what a refused request carried -----------------------------------

def not_shown(go: int) -> str:
    """The line that stands in place of what ``go`` added."""

    return (
        f"what go {go} added is not shown here: the model service refused a request that carried it. What go {go} did "
        "still happened and is whole in the record, and the folder's files are on the disk as the goes left them. To "
        "have what is needed of it again, a read takes a file again, a check go makes the checks and the graders' "
        "judging again, and what you wrote yourself (made-up inputs) can be said in other words."
    )


def _as_shown(summary: dict[str, Any]) -> dict[str, Any]:
    """The summary as the model is shown it: what the left-out goes added is put out of it, one line in each place
    saying so. Whether each file loads, whether each check passed, each sheet's counts and the scoring sheet are
    code's and stay."""

    left = set(summary[LEFT_OUT_GOES])
    if not left:
        return summary
    brought = summary[BROUGHT_BY]
    shown = dict(summary)
    shown["files"] = {
        path: {"loads": seen["loads"], "text": None, NOT_SHOWN: not_shown(brought["files"][path])}
        if brought["files"].get(path) in left
        else seen
        for path, seen in summary["files"].items()
    }
    if brought["checks"] in left:
        line = not_shown(brought["checks"])
        shown["checks"] = {"passed": {name: found["passed"] for name, found in summary["checks"].items()}, NOT_SHOWN: line}
        shown["sheets"] = {
            element: {part: sheet.get(part) for part in ("principles", "violations", "met", "of", "share", "failed", "kept")}
            for element, sheet in summary["sheets"].items()
        }
        shown[SHEETS_NOT_SHOWN] = f"how each question was answered, with its quoted lines and why: {line}"
        if summary["measured"] is not None:
            shown["measured"] = {**summary["measured"], "reason": line}
    if brought["made_up"] in left:
        shown["made_up"] = {NOT_SHOWN: not_shown(brought["made_up"])}
    if brought["tests"] in left:
        shown["tests"] = {"not_made": summary["tests"]["not_made"], NOT_SHOWN: not_shown(brought["tests"])}
    if brought["real_run"] in left:
        shown["real_run"] = {**summary["real_run"], "by_file": {}, NOT_SHOWN: not_shown(brought["real_run"])}
    # What a thing tried returned is brought by its latest go; its line, which code makes, stays.
    shown["tried"] = [_without_left(entry, left) for entry in summary["tried"]]
    # The lines of an example's file a left-out go brought give way the same way, each part by the go that brought it.
    shown[EXAMPLES_READ] = {
        path: [{**read, NOT_SHOWN: not_shown(read["go"])} if read["go"] in left else read for read in parts]
        for path, parts in summary[EXAMPLES_READ].items()
    }
    return shown


def next_left_out(summary: dict[str, Any]) -> int | None:
    """The go to leave out when this go's ask is refused: the latest earlier go not yet left out whose own ask was
    not refused (such a go added nothing); None when there is none."""

    passed = set(summary[LEFT_OUT_GOES]) | set(summary[REFUSED_GOES])
    return next((go for go in range(summary[THIS_GO] - 1, 0, -1) if go not in passed), None)


def _refused_in_front(refusal: RefusedByFirewall, summary: dict[str, Any]) -> dict[str, Any]:
    """A go that did nothing because what the model was to be shown was refused in front of the model service, with
    the goes left out from now on; with no go left to leave out, this Episode's run fails."""

    go = next_left_out(summary)
    if go is None:
        raise RefusedByFirewall(
            f"{refusal} Every go before this one is already left out of what the designing Episode is shown, or added "
            "nothing to it, so the model service refuses its request with nothing left to leave out."
        ) from refusal
    return {
        "did": "nothing",
        "nothing_done": True,
        REFUSED: (
            f"what you were to be shown at this go was refused: {refusal} So you were not asked and nothing was done. "
            f"From the next go on, what go {go} added is not shown, each place saying so; what it did still happened "
            "and is whole in the record."
        ),
        LEFT_OUT_GOES: sorted({*summary[LEFT_OUT_GOES], go}),
    }


def _question_line(question: dict[str, Any]) -> str:
    kind = "P" if question["kind"] == PRINCIPLE else "V"
    who = "code" if question["code"] is not None else "grader"
    when = f" (when {WHEN[question['when']]})" if question["when"] else ""
    return f"  {kind} {who}: {question['ask']}{when}"


# When a question marked "when" is asked.
WHEN = {
    "measures": "the parent names measures",
    "subject": "the parent names the particular thing a result is about",
    "conditions": "the parent puts conditions on what counts",
    "needs": "the parent names what it needs back",
    "situation": "the parent names what the Episode is built around",
    "own_grader": "the folder holds a grader of its own",
}


def _grading() -> str:
    """What the graders are and how the scoring sheet combines their sheets, with the settings as they stand."""

    epsilon, weights = SCORING_SETTINGS["epsilon"], SCORING_SETTINGS["weights"]
    weighed = ", ".join(f"{name} {weight:g}" for name, weight in weights.items())
    passed = dict.fromkeys(CHECKS, {"passed": True})
    only_checks = scoring({}, passed, {})["credit"]
    full = {element: {"share": 1.0, "failed": None} for element in ELEMENTS}
    never_tried = scoring(full, passed, {})["credit"]
    elements = "\n".join(
        f"{element}: {entry['what']}\n" + "\n".join(_question_line(question) for question in QUESTIONS[element])
        for element, entry in ELEMENTS.items()
    )
    return (
        GRADERS.format(
            epsilon=f"{epsilon:g}",
            k=f"{(1 - epsilon) / epsilon:g}",
            weighed=weighed,
            most=f"{most():g}",
            criteria_fraction=str(Fraction(SCORING_SETTINGS["criteria_fraction"]).limit_denominator(100)),
            only_checks=f"{only_checks:g}",
            never_tried=f"{never_tried:.4g}",
            count=len(ELEMENTS),
        )
        + "\n"
        + elements
    )


def _part(folder: Path) -> str:
    return PART.format(folder=folder, checks="\n".join(f"  {name}: {line}" for name, line in CHECK_LINES.items()))


def _copies_held(summary: Mapping[str, Any]) -> set[str]:
    """The names of the copies of library files the folder holds in its support, as its files stand."""

    return {Path(file).name for file in summary["files"] if support_copy(file) is not None}


def _choosing(held: Collection[str] = ()) -> str:
    """The words of the model that chooses each go, whole: its choices, what an Episode is and how one is built, the
    contract of a folder, the library and the graders. A go is sent what task_parts.instructions takes of them: what
    every go needs, the share of the part open, and what the request or the folder calls for."""

    sections = (
        CHOOSING,
        EPISODE,
        BUILDING,
        REPORTING,
        _contract(),
        COMMISSIONING,
        NUMBERS,
        HANDS_ON,
        PLANNING,
        _library(held),
        _grading(),
    )
    return "\n\n".join(section.rstrip() for section in sections)


# The pieces of what was given that _goal shows in words.
_IN_WORDS = ("from_parent", "settle", "needs", "known", "measures", "subject", "conditions", "situation", "time")


def _shown(summary: dict[str, Any], folder: Path, source: Path | None) -> str:
    """Where this design stands, from its summary alone (as _as_shown leaves it), in the order task_parts.view lays
    it out: the folder it writes, the files, the part open, the versions, the real go, what the reads of the working
    folder, the searches and lookups returned, what was tried, then what it was given and the checklist last."""

    given = summary["given"]
    rest = {piece: value for piece, value in given.items() if piece not in (*_IN_WORDS, VERSIONS_AT_START, WORKING_AT_START)}
    asked = (_goal(given), _revision(given, source), f"THE REST OF WHAT YOU WERE GIVEN\n{_json(rest)}")
    outside = {**summary, "tried": outside_parts(summary["tried"], summary[READ_IN_PARTS])}
    returned = _returned_shown(outside["tried"])
    versions = block(
        summary.get(VERSIONS) or [], given, summary.get(WORKING), summary.get(LAST_CHANGE), summary.get(NO_SUCH_VERSION), summary.get(CHECKED_ON)
    )
    closing = (versions, real_go_block(summary), _returned_block(outside, returned), _tried_block(outside, returned))
    shown = {piece: value for piece, value in summary.items() if piece not in SUMMARY_KEYS}
    return view(shown, summary[OPEN_PART], _part(folder), asked, closing)


# -- the folder ---------------------------------------------------------------


def _folder(given: dict[str, Any]) -> Path:
    return (Path(given["directory"]) / given["name"]).resolve()


def _copy(source: Path | None, folder: Path) -> None:
    """A revision starts as a copy of the folder it revises; the copy is made once, before the folder exists."""

    if source is not None and source.is_dir() and not folder.exists():
        shutil.copytree(source, folder, ignore=shutil.ignore_patterns("__pycache__"))


def _wrote(summary: dict[str, Any], after: dict[str, str]) -> dict[str, str | None]:
    """Each file the go wrote, changed or removed, by its path inside the folder, with its text in ``after``
    (None when removed).

    It is seen against the folder as the last go left it, which the summary
    holds, and not against the disk before the go: a go made again after a cut
    finds on the disk whatever the cut-off attempt wrote, and that is this go's
    writing too.
    """

    return changed_files(summary["files"], after)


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


# Where a read or a search looks: in the folder being designed, in the run's working folder, or among the example
# Episodes a lookup finds, which is read-only, since no write or patch takes a "where".
WHERE = ("folder", "working_folder", "examples")


def _inside(value: dict[str, Any], name: str) -> str:
    """A path inside the folder being designed: relative, and never above it."""

    path = PurePosixPath(_text(value, name))
    if path.is_absolute() or ".." in path.parts:
        raise Rejection(
            "malformed_part", name, f'"{name}" is a path inside the folder you are designing, such as "task.py" or "messages/credit.py"'
        )
    return path.as_posix()


def _string(value: dict[str, Any], name: str) -> str:
    if not isinstance(value.get(name), str):
        raise Rejection("malformed_part", name, f'"{name}" is text')
    return value[name]


def _where(value: dict[str, Any]) -> str:
    where = value.get("where", "folder")
    if where not in WHERE:
        raise Rejection("malformed_part", "where", f'"where" is one of {", ".join(WHERE)}')
    return where


def _file_where(value: dict[str, Any]) -> tuple[str, str]:
    """A read's file and where it is: among the examples, a path inside the examples place, never above it."""

    file, where = _text(value, "file"), _where(value)
    path = PurePosixPath(file)
    if where == "examples" and (path.is_absolute() or ".." in path.parts):
        raise Rejection("malformed_part", "file", 'with "where": "examples", "file" is one a lookup gave, such as "lines_with_word/task.py"')
    return file, where


def _from_1(value: dict[str, Any], name: str, left_out: int) -> int:
    number = value.get(name, left_out)
    if not isinstance(number, int) or isinstance(number, bool) or number < 1:
        raise Rejection("malformed_part", name, f'"{name}" is a whole number from 1')
    return number


def _admit_write(value: dict[str, Any]) -> dict[str, Any]:
    return {"choice": "write", "file": _inside(value, "file"), "text": _string(value, "text")}


def _admit_patch(value: dict[str, Any]) -> dict[str, Any]:
    old = _string(value, "old")
    if not old:
        raise Rejection("malformed_part", "old", '"old" is the exact text to replace, which stands in the file once')
    return {"choice": "patch", "file": _inside(value, "file"), "old": old, "new": _string(value, "new")}


def _admit_copy(value: dict[str, Any]) -> dict[str, Any]:
    to = value.get("to")
    return {"choice": "copy", "file": _text(value, "file"), "to": None if to is None else _inside(value, "to")}


def _admit_read(value: dict[str, Any]) -> dict[str, Any]:
    file, where = _file_where(value)
    return {
        "choice": "read",
        "file": file,
        "where": where,
        "first_line": _from_1(value, "first_line", 1),
        "lines": _from_1(value, "lines", LINES_AT_ONCE),
    }


def _admit_search(value: dict[str, Any]) -> dict[str, Any]:
    name = value.get("name")
    if name is not None and not isinstance(name, str):
        raise Rejection("malformed_part", "name", '"name" is a pattern of file names, such as "*.py", or left out')
    return {"choice": "search", "pattern": _text(value, "pattern"), "where": _where(value), "name": name}


def _admit_lookup(value: dict[str, Any]) -> dict[str, Any]:
    return {"choice": "lookup", "about": _text(value, "about")}


def _optional_list(value: dict[str, Any], name: str, admits: Any, what: str) -> list[Any]:
    return _list_of(value, name, admits, what) if name in value else []


def _pair_of_summaries(item: Any) -> bool:
    return isinstance(item, list) and len(item) == 2 and all(isinstance(side, dict) for side in item)


def _pair_of_lists(item: Any) -> bool:
    return isinstance(item, list) and len(item) == 2 and all(isinstance(side, list) for side in item)


def _admit_check(value: dict[str, Any]) -> dict[str, Any]:
    more_established = _list_of(value, "more_established", lambda item: isinstance(item, dict), "summaries, each a JSON object")
    if len(more_established) < 2:
        raise Rejection("malformed_part", "more_established", "credit rising along a list needs at least two summaries in it")
    measurements = value.get("grader_measurements")
    if measurements is not None and not (isinstance(measurements, dict) and {"less_sure", "surer"} <= set(measurements)):
        raise Rejection("malformed_part", "grader_measurements", '"grader_measurements" is {"less_sure": ..., "surer": ...}')
    return {
        "choice": "check",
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
        "better_pairs": _optional_list(value, "better_pairs", _pair_of_lists, "pairs, each [outcomes, outcomes]"),
        "improving": _optional_list(value, "improving", lambda item: isinstance(item, dict), "outcomes, each a JSON object"),
        "commands": _optional_list(
            value, "commands", lambda item: isinstance(item, dict), 'commands, each {"command", "exit_code", "output"}'
        ),
        "answers": _optional_list(value, "answers", lambda item: True, "answers of the folder's model, in the order it asks"),
        "grader_measurements": measurements,
        "filled_pairs": _optional_list(value, "filled_pairs", _pair_of_summaries, "pairs, each [summary, summary]"),
    }


# What a try's bound is, said when a try comes without one or with one that cannot be used.
TRY_BOUND_WORDS = (
    'a try sets its own failsafe bound, from what it is checking: "bound": {"goes": <a whole number from 1>} to end '
    'the run after that many goes (1 to see one go), or {"seconds": <a number above 0>}, your estimate of how long '
    'the goes you want to see should take, or both, the run ending at whichever comes first; with "why", what you '
    "are checking that sets it"
)


def _admit_try(value: dict[str, Any]) -> dict[str, Any]:
    bound = value.get("bound")
    if not (
        isinstance(bound, dict)
        and bound
        and set(bound) <= {"goes", "seconds"}
        and ("goes" not in bound or (type(bound["goes"]) is int and bound["goes"] >= 1))
        and ("seconds" not in bound or (_number(bound["seconds"]) and bound["seconds"] > 0))
    ):
        raise Rejection("malformed_part" if "bound" in value else "missing_part", "bound", TRY_BOUND_WORDS)
    if not isinstance(value.get("why"), str) or not value["why"].strip():
        raise Rejection("missing_part", "why", TRY_BOUND_WORDS)
    return {"choice": "try", "bound": dict(bound), "why": value["why"]}


_ADMIT = {
    "write": _admit_write,
    "patch": _admit_patch,
    "copy": _admit_copy,
    "read": _admit_read,
    "search": _admit_search,
    "lookup": _admit_lookup,
    "check": _admit_check,
    "try": _admit_try,
    "replay": admit_replay,
}

# The form of each kind of piece, as the JSON schema gives it, stating what the admitter requires of its shape.
# That a text is not empty is left unsaid: sent "minLength", the model service let no double quote into that text,
# so the old text of a patch could not hold a line of Python with one.
_SENTENCE = {"type": "string"}  # as _text reads it: text that is not empty, which the check alone says
_ANY_TEXT = {"type": "string"}  # as _string reads it: text, which may be empty
_WHERE = {"type": "string", "enum": list(WHERE)}
_WHOLE_NUMBER = {"type": "integer"}
_OBJECTS = {"type": "array", "items": {"type": "object"}}
_PAIRS_OF_SUMMARIES = {"type": "array", "items": {"type": "array", "minItems": 2, "items": {"type": "object"}}}
# A try's failsafe bound: a number of goes, of seconds, or both.
_BOUND_FORM = {"type": "object", "properties": {"goes": _WHOLE_NUMBER, "seconds": {"type": "number"}}}
_ENTRY_FORM = {
    "type": "object",
    "properties": {
        "go": {"type": "integer"},
        "credit_before": {"type": "number"},
        "credit_after": {"type": "number"},
        "outcome": {"type": "object"},
    },
    "required": ["go", "credit_before", "credit_after", "outcome"],
}
_RECORDS_FORM = {
    "type": "object",
    "properties": {kind: {"type": "array", "items": {"type": "array", "minItems": 1, "items": _ENTRY_FORM}} for kind in RECORD_KINDS},
}

# What each choice's admitter requires beyond "choice", each piece with its form: the pieces an answer of
# that choice cannot be admitted without.
REQUIRED_PIECES: dict[str, dict[str, dict[str, Any]]] = {
    "write": {"file": _SENTENCE, "text": _ANY_TEXT},
    "patch": {"file": _SENTENCE, "old": _SENTENCE, "new": _ANY_TEXT},
    "copy": {"file": _SENTENCE},
    "read": {"file": _SENTENCE},
    "search": {"pattern": _SENTENCE},
    "lookup": {"about": _SENTENCE},
    "check": {
        "asked": {"type": "array", "items": _SENTENCE},
        "given": {"type": "object"},
        "outcomes": _OBJECTS,
        "more_established": {"type": "array", "minItems": 2, "items": {"type": "object"}},
        "unrelated_pairs": _PAIRS_OF_SUMMARIES,
        "records": _RECORDS_FORM,
    },
    "try": {
        # "goes", "seconds" or both: each branch is the whole object with one of the two required.
        "bound": {"anyOf": [{**_BOUND_FORM, "required": [piece]} for piece in ("goes", "seconds")]},
        "why": _SENTENCE,
    },
    "replay": {"settings": {"type": "object"}},
}
# The pieces a choice's admitter takes when they are there and does without otherwise, each with its form.
OPTIONAL_PIECES: dict[str, dict[str, dict[str, Any]]] = {
    "write": {VERSION: _WHOLE_NUMBER},
    "patch": {VERSION: _WHOLE_NUMBER},
    "copy": {"to": _SENTENCE, VERSION: _WHOLE_NUMBER},
    "read": {"where": _WHERE, "first_line": _WHOLE_NUMBER, "lines": _WHOLE_NUMBER, VERSION: _WHOLE_NUMBER},
    "search": {"where": _WHERE, "name": _ANY_TEXT, VERSION: _WHOLE_NUMBER},
    "try": {VERSION: _WHOLE_NUMBER},
    "replay": {VERSION: _WHOLE_NUMBER},
    "check": {
        VERSION: _WHOLE_NUMBER,
        "better_pairs": {"type": "array", "items": {"type": "array", "minItems": 2, "items": {"type": "array"}}},
        "improving": _OBJECTS,
        "commands": _OBJECTS,
        "answers": {"type": "array"},
        "grader_measurements": {"type": "object", "required": ["less_sure", "surer"]},
        "filled_pairs": _PAIRS_OF_SUMMARIES,
    },
}

# The form of one answer, sent to the model service with the question. Every answer opens with "choice";
# what else a choice needs is required by the branch of "anyOf" that choice falls in, so the model service is told
# of it, in the shape of the root's CHOICE_SCHEMA. A form that asked only for the
# choice and a sentence on it let the service answer a write with no file or text, which the admitter then refused every time;
# one that said only that "more_established" is a list let it answer a check with an empty one, refused the same
# way. So each piece's form states what the admitter requires of its shape: text that is not empty, the fewest
# entries of a list, what an entry holds, the words a piece is one of. The choice names are read from the table the
# admitter reads, so the two cannot drift apart; further keys are not forbidden.
# The keywords the form is written in cannot say all the admitter requires, and the rest it alone says: that text
# is more than spaces, that a path stays inside its folder, that "first_line" and "lines" are 1 or more, that a
# pair is no more than two, that "records" holds at least one kind and no other key, that a replay's "settings"
# names at least one setting, and that a try's "goes" is from 1 and its "seconds" above 0.
ANSWER_FORM = {
    "type": "object",
    # "open", beside any choice, names the part of the folder the next go shows in full.
    "properties": {"choice": {"type": "string", "enum": list(_ADMIT)}, OPEN: {"type": "string", "enum": list(FOLDER_PARTS)}},
    "required": ["choice"],
    "anyOf": [
        {
            "properties": {"choice": {"enum": [choice]}, **pieces, **OPTIONAL_PIECES.get(choice, {})},
            **({"required": list(pieces)} if pieces else {}),
        }
        for choice, pieces in REQUIRED_PIECES.items()
    ],
}


def _admit_choice(value: Any) -> dict[str, Any]:
    """The choice admitted, with "open" and "version" as they were given when they are there. A name that is no part,
    or a number that is no version, is never a reason to refuse a usable step: the step is carried out (on the
    version worked from, for a number that is no version), and the next view says so."""

    if not isinstance(value, dict) or value.get("choice") not in _ADMIT:
        raise Rejection("unknown_choice", "choice", f'the answer is one JSON object whose "choice" is one of {sorted(_ADMIT)}')
    return _ADMIT[value["choice"]](value) | {piece: value[piece] for piece in (OPEN, VERSION) if piece in value}


# -- checking the folder ---------------------------------------------------------


def _summaries(made_up: dict[str, Any]) -> list[Any]:
    """Every made-up summary of a check: those in more_established, then each of every unrelated pair."""

    return [*made_up["more_established"], *(summary for pair in made_up["unrelated_pairs"] for summary in pair)]


def _message(made_up: dict[str, Any], given: dict[str, Any]) -> dict[str, Any]:
    """The made-up message the chain starts from: what this Episode was given to settle, with the made-up asked and given."""

    return {"settle": given["settle"], "for": needs_words(given["needs"]), "asked": made_up["asked"], "given": made_up["given"]}


async def _checked(tools: dict[str, Any], folder: Path, given: dict[str, Any], made_up: dict[str, Any] | None) -> dict[str, Any]:
    """What each check saw of the folder as it stands: on ``made_up`` every check of this design, and before there
    are made-up inputs those that can be made on the folder alone (a_go_can_adjust then says only what TOOLS
    binds, and built_around_used looks only in the folder's files)."""

    path = str(folder)
    situation = given.get("situation") or []
    arguments: dict[str, tuple[Any, ...]] = {name: (path,) for name in ALWAYS}
    arguments[SITUATION_CHECK] = (path, situation)
    measures, subject, conditions = (list(given.get(piece) or []) for piece in ("measures", "subject", "conditions"))
    ran, answers = ((made_up or {}).get(part) or [] for part in ("commands", "answers"))
    arguments[NEEDS_COME_BACK] = (path, given["settle"], given["needs"], situation, measures, ran, answers, subject, conditions)
    if made_up is not None:
        made_up = {**MADE_UP_OPTIONAL, **made_up}
        message = _message(made_up, given)
        arguments |= {
            "a_go_can_adjust": (path, message, made_up["outcomes"]),
            SITUATION_CHECK: (path, situation, message, made_up["outcomes"]),
            "runs_its_own_chain": (path, message, made_up["outcomes"], made_up["asked"]),
            "a_go_can_be_made": (path, message, made_up["outcomes"]),
            "credit_responds": (path, made_up["more_established"], made_up["unrelated_pairs"]),
            "credit_rises_with_better": (path, message, made_up["better_pairs"]),
            "work_of_a_command_counts": (path, message, made_up["commands"], made_up["answers"]),
            "estimator_behaviour": (path, made_up["records"]),
            "stop_holds_while_improving": (path, message, made_up["improving"]),
            "asked_is_offered": (path, made_up["asked"]),
            CREDIT_RISES_WITH_NEEDS: (path, given["needs"], made_up["filled_pairs"]),
            "report_is_a_report": (path, _summaries(made_up), made_up["asked"]),
        }
        if "measures" in given:
            names = [measure["name"] for measure in given["measures"]]
            arguments[MEASURES_CHECK] = (path, _summaries(made_up), made_up["asked"], names)
        if own_graders(contents(folder)):
            arguments[OWN_GRADER_CHECK] = (path, made_up["grader_measurements"])
    names = [*checks_of(given), *((OWN_GRADER_CHECK,) if OWN_GRADER_CHECK in arguments else ())]
    made = {name: await tools[name](*arguments[name]) for name in names if name in arguments}
    return {name: {part: found[part] for part in ("passed", "seen", "reason")} for name, found in made.items()}


async def _measured(tools: dict[str, Any], folder: Path, given: dict[str, Any], made_up: dict[str, Any] | None) -> dict[str, Any] | None:
    """What passes_on_what_matters measured of the folder as it stands, on the made-up commands and answers of the
    latest check go; None before a check go gave commands, since it measures what a go hands on of what they print."""

    if not made_up or not made_up.get("commands"):
        return None
    measures, subject, conditions = (list(given.get(piece) or []) for piece in ("measures", "subject", "conditions"))
    found = await tools[MEASURED](
        str(folder),
        given["settle"],
        given["needs"],
        given.get("situation") or [],
        measures,
        made_up["commands"],
        made_up.get("answers") or [],
        subject,
        conditions,
    )
    return {part: found[part] for part in ("passed", "seen", "reason")}


def _in_words(checks: dict[str, Any], given: dict[str, Any]) -> str:
    """How many checks passed, why each other did not, and which were not made for want of made-up inputs."""

    passed = sum(1 for found in checks.values() if found["passed"])
    lines = [f"{passed} of {len(checks)} checks made passed."]
    lines += [f"{name} not passed: {found['reason']}" for name, found in checks.items() if not found["passed"]]
    waiting = [name for name in checks_of(given) if name not in checks]
    if waiting:
        lines.append(f"Not made: {', '.join(waiting)}; they try the folder on made-up inputs, and no check go has given any yet.")
    return "\n".join(lines)


def _request(given: dict[str, Any]) -> dict[str, Any]:
    """What the parent asked for, as the graders are handed it."""

    request = {piece: given[piece] for piece in ("settle", "needs", "known")}
    return request | {piece: given[piece] for piece in ("measures", "subject", "conditions", "situation") if given.get(piece)}


async def _judged(
    tools: dict[str, Any],
    held: dict[str, str],
    given: dict[str, Any],
    checks: dict[str, Any],
    before: dict[str, Any],
    measured: dict[str, Any] | None,
    levels: dict[str, Any],
) -> dict[str, Any]:
    """Every element's sheet of the folder as it holds ``held``, with what the checks saw as the graders' facts, and
    the scoring sheet that combines them with the checks, what was measured and the tests' ``levels``. An element
    nothing of which has changed since ``before`` keeps its sheet there."""

    files = {file: held.get(file) for file in PARTS} | {file: held[file] for file in own_graders(held)}
    # The graders' words go up to the parent in the sheets, so they are shown each check tried on made-up inputs by
    # the reason the report gives it, which holds no value of those inputs: nothing made up can reach the parent
    # through what a grader repeats.
    facts = {name: {**found, "reason": reported(name, found)["reason"]} if name in TRIED else found for name, found in checks.items()}
    sheets = await tools["grade_all"](files, _request(given), facts, before)
    return {"sheets": sheets, "scoring": scoring(sheets, checks, given, measured, levels)}


# -- carrying the choice out ---------------------------------------------------


async def _tested(tools: dict[str, Any], folder: Path, summary: dict[str, Any], changed: list[str]) -> dict[str, Any]:
    """The prebuilt tests ``changed`` triggers, made on the folder as it stands with the message its parent's code
    will send a run of it; the results of the others are those kept from the time before. The first time nothing is
    kept, so every test is made: a revision starts from a whole folder."""

    kept = summary["tests"]["results"] if summary["tests"] else None
    return await tools["tests_after_change"](str(folder), request_of(summary["given"]), changed if kept else None, kept)


async def _changed(step: dict[str, Any], summary: dict[str, Any], tools: dict[str, Any], folder: Path) -> dict[str, Any]:
    """A write or patch, as the folder stands after it: what it wrote, which parts load, and, when it changed the
    folder, the tests it triggers and the checks made, and the folder graded at once, so the credit follows every
    change."""

    after = contents(folder)
    wrote = _wrote(summary, after)
    done = {**step, "wrote": wrote, "loads": part_loads(folder, after)}
    if not wrote:
        return {**done, "nothing_done": True}
    # A move to a named version changed the files the kept results were made on too.
    tests = await _tested(tools, folder, summary, sorted(set(wrote) | set(summary.get(MOVED_PATHS, ()))))
    checks = await _checked(tools, folder, summary["given"], summary["made_up"])
    measured = await _measured(tools, folder, summary["given"], summary["made_up"])
    # A version a change makes has never run: it has no real share of its own.
    levels = {**tests["levels"], "real": None}
    judged = await _judged(tools, after, summary["given"], checks, summary["sheets"], measured, levels)
    return {
        **done,
        "tests": tests,
        "checks": checks,
        "checked": _in_words(checks, summary["given"]),
        "measured": measured,
        **judged,
        "nothing_done": False,
    }


async def _write(choice: dict[str, Any], summary: dict[str, Any], tools: dict[str, Any], folder: Path) -> dict[str, Any]:
    written = await tools["write_file"](str(folder / choice["file"]), choice["text"])
    step = {"did": "write", "file": choice["file"], "error": written["error"], "tested": written["tested"]}
    return await _changed(step, summary, tools, folder)


async def _patch(choice: dict[str, Any], summary: dict[str, Any], tools: dict[str, Any], folder: Path) -> dict[str, Any]:
    patched = await tools["patch_file"](str(folder / choice["file"]), choice["old"], choice["new"])
    step = {"did": "patch", "file": choice["file"], "error": patched["error"], "tested": patched["tested"]}
    return await _changed(step, summary, tools, folder)


async def _copied(choice: dict[str, Any], summary: dict[str, Any], tools: dict[str, Any], folder: Path) -> dict[str, Any]:
    """A file of the library copied into the folder, with the library modules it imports copied into its support
    (``library_copies``): a change of the folder like a write, named by the file it put where the copy says, so the
    tests, checks and graders follow it as they follow a write."""

    copied = await tools["copy_from_library"](choice["file"], str(folder), choice["to"])
    named = copied["copied"] or copied["kept"]
    file = named[0]["to"] if named else choice["to"] or choice["file"]
    step = {
        "did": "write",
        "file": file,
        COPIED_FROM: choice["file"],
        "copied": [each["to"] for each in copied["copied"]],
        "kept": [each["to"] for each in copied["kept"]],
        "error": copied["error"],
        "tested": None,
    }
    return await _changed(step, summary, tools, folder)


def _looked_in(choice: dict[str, Any], folder: Path, file: str) -> str:
    """Where a read or a search acts: a path among the examples inside the examples place, an absolute path as it
    is, a path of the working folder as it is (the file tools act there), and any other path inside the folder being
    designed."""

    if choice["where"] == "examples":
        return str(example_lookup.EXAMPLES / file)
    if Path(file).is_absolute() or choice["where"] == "working_folder":
        return file
    return str(folder / file)


async def _read(choice: dict[str, Any], summary: dict[str, Any], tools: dict[str, Any], folder: Path) -> dict[str, Any]:
    got = await tools["read_file"](_looked_in(choice, folder, choice["file"]), choice["first_line"], choice["lines"])
    shown = {part: got[part] for part in ("found", "text", "first_line", "lines_in_file", "cut", "error")}
    return {"did": "read", "file": choice["file"], "where": choice["where"], "lines": choice["lines"], "read": shown, "nothing_done": False}


async def _search(choice: dict[str, Any], summary: dict[str, Any], tools: dict[str, Any], folder: Path) -> dict[str, Any]:
    """A search of the files; a pattern that holds the name of a prebuilt test, which no file holds, is answered with
    what that test does (task_search)."""
    named = told(choice["pattern"])
    if named:
        found = {"matches": named, "count": len(named), "error": None}
    else:
        got = await tools["search_files"](choice["pattern"], _looked_in(choice, folder, "."), choice["name"])
        found = {part: got[part] for part in ("matches", "count", "error", "unfinished")}
    return {
        "did": "search",
        "pattern": choice["pattern"],
        "where": choice["where"],
        "name": choice["name"],
        "found": found,
        "nothing_done": False,
    }


async def _lookup(choice: dict[str, Any], summary: dict[str, Any], tools: dict[str, Any], folder: Path) -> dict[str, Any]:
    """One lookup of the example Episodes like the one being designed; their cards are shown with what the latest
    reads, searches and lookups returned, and the files it brought of the first with the example files
    (internal_summary_parts.examples_read)."""

    found = await tools["look_up_examples"](choice["about"])
    return {"did": "lookup", "about": choice["about"], "found": found, "nothing_done": False}


async def _check(choice: dict[str, Any], summary: dict[str, Any], tools: dict[str, Any], folder: Path) -> dict[str, Any]:
    made_up = {part: choice.get(part, MADE_UP_OPTIONAL.get(part)) for part in (*MADE_UP, *MADE_UP_OPTIONAL)}
    checks = await _checked(tools, folder, summary["given"], made_up)
    measured = await _measured(tools, folder, summary["given"], made_up)
    judged = await _judged(tools, contents(folder), summary["given"], checks, summary["sheets"], measured, summary["levels"])
    return {
        "did": "check",
        "checks": checks,
        "checked": _in_words(checks, summary["given"]),
        "measured": measured,
        **judged,
        "made_up": made_up,
        "nothing_done": False,
    }


async def _try(choice: dict[str, Any], summary: dict[str, Any], tools: dict[str, Any], folder: Path, children: Any) -> dict[str, Any]:
    """A real run of the folder as it stands with the failsafe bound the choice set, in goes, seconds or both: the
    folder is copied among this Episode's own children, where the runner finds it under its name, and the go returns
    a commission of it carrying that bound, said under SOURCE to be a try, with the bound and why it was set. The
    runner ends the run between goes once the bound is reached, unless the folder's own stop rule ends it first. A
    folder that does not load cannot be run: the go says so and does nothing."""

    step = {"did": "try", "bound": choice["bound"], "why": choice["why"]}
    wrong = problems(folder) if folder.is_dir() else [f"{folder.name} holds no file yet."]
    if wrong:
        return {**step, "not_tried": "the folder does not load, so it cannot be run: " + " ".join(wrong), "nothing_done": True}
    name = summary["given"]["name"]
    copy_at = Path(children.folder) / name
    if copy_at.exists():
        shutil.rmtree(copy_at)
    shutil.copytree(folder, copy_at, ignore=shutil.ignore_patterns("__pycache__"))
    put_under_try(folder, TRY, choice["bound"])
    return {**step, SOURCE: TRY, "commission": [{"child": name, "request": {}, **choice["bound"]}], "nothing_done": False}


_CARRY_OUT = {"write": _write, "patch": _patch, "copy": _copied, "read": _read, "search": _search, "lookup": _lookup, "check": _check}


async def go(summary: dict[str, Any], tools: dict[str, Any], children: Any) -> dict[str, Any]:
    """One go, with the clock read through ``tools["now"]`` when it begins and when its step has finished.

    Every outcome, whatever the go did, holds the two readings as "started" and
    "ended", in seconds as the clock gives them: the yield estimator fits each
    action's gain against the real time it ended.
    """

    started = await tools["now"]()
    outcome = await _go(summary, tools, children)
    return {**outcome, "started": started, "ended": await tools["now"]()}


async def _go(summary: dict[str, Any], tools: dict[str, Any], children: Any) -> dict[str, Any]:
    """The step of one go: the model chooses one step on the folder (a write or patch, which code checks and tests at
    once, a read, a search or a lookup), a check of it, or a try, a real run of it, and code carries it out.

    An answer that cannot be used makes a go that did nothing, holding what the
    model gave and why it was refused. So does an ask refused in front of the
    model service for what its text held: its outcome says so under "refused"
    and lists under "left_out_goes" the goes whose content the model is not
    shown from then on, the go before added; with none left to leave out the
    run fails.
    """

    # This Episode takes no step that cannot be undone, and its summary already shows every file as the last go
    # left it, so what a cut-off attempt at this go began is no part of what it shows or does.
    summary = {part: value for part, value in summary.items() if part != "interrupted"}
    given = summary["given"]
    folder = _folder(given)
    source = source_folder(given)
    # The summary already shows the folder being revised as the folder before the first go, and its tree.
    _copy(source, folder)
    if source is not None:
        continue_from(source, folder)
    failures_kept(summary, folder)
    try:
        shown = _as_shown(summary)
        choice = await tools["ask_model"](
            ROLE, instructions(_choosing(_copies_held(shown)), shown, shown[OPEN_PART]), _shown(shown, folder, source), _admit_choice, ANSWER_FORM
        )
    except Rejection as rejection:
        return {
            "did": "nothing",
            "nothing_done": True,
            "rejected": {"gave": rejection.rejected, "why": f"{rejection.detail} (at {rejection.where})"},
        }
    except RefusedByFirewall as refusal:
        return _refused_in_front(refusal, summary)
    prepared = await on_version(choice, summary, tools, folder)
    if choice["choice"] == "try":
        done = await _try(choice, prepared["summary"], tools, folder, children)
    elif choice["choice"] == "replay":
        done = replay_step(choice, prepared["base"], folder)
    else:
        done = await _CARRY_OUT[choice["choice"]](choice, prepared["summary"], tools, folder)
    done = with_real_go(await versioned(done, prepared, summary, tools, folder), summary, folder, children)
    # The part the answer named for the next go, kept in the outcome for the summary to read.
    return done | ({OPEN: choice[OPEN]} if OPEN in choice else {})
