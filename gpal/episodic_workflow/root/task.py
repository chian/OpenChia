"""The root Episode's go: one choice, asked of the model and carried out.

The choices come in no fixed order and none is forced or forbidden: name the
measures the task is judged on, note what the task provides, read the task
statement, commission design_child to write a new Episode folder or a
revision of one under a new name, run built Episodes, carry out one exact
command, or enter measurements that a carried-out command printed. No choice
ends the Episode: only the yield estimator and stop rule do. An answer of the
model that cannot be used as it stands is a go that did nothing too: its outcome holds
what the model gave and why it could not be used, so the next go shows both.

The root sets up its own reading of the task once, in the choice that names its
measures: the measures the work is judged on, the subject and the conditions on
what counts, what the task limits (a number of uses of something, and the
seconds it allows), and the truths the task returns during the run (a scorer
that answers a submission, say), each telling about one measure or several (its
"measure" is one name or a list, read only through
``credit.told_about``) and each asking spending one use of a limit or nothing. Every one is
quoted from the task statement, checked by code against it, and fixed once
made; the run's credit, the stop and the cost of a scarce use follow from them.
The one exception is the subject and the conditions. The choice
read_requirements, made once in a run, has the statement read again by a
separate ask, shown only the statement and one fixed question, for up to three
different readings of its subject and conditions; code keeps of each the entries
whose words stand in the statement, shows a reading that restricts the same as
an earlier one once (``task_admit.read_again``), and changes nothing the root
holds. The choice take_reading, at any later go and as often as the root
chooses, makes it hold one reading, or with 0 what it named itself, applied by
code always to what it named at its first go (``task_admit.take_reading``): from
then on its task scores are weighed against what it holds. What is handed in is
no reading's, and stays as named.

Each go starts by reading the clock through ``tools["now"]``, so the reading is
a recorded call that a go made again after a cut is answered with. Every
outcome holds "at", the seconds from the start of the run's first go to the
start of this go (0.0 for the first), and "started", the clock's reading at the
start of the first go, which the next go reads from "last".

Each ask of the model goes with the form of its answer as a JSON schema, which
is sent to the model service with the question. For a choice it is
CHOICE_SCHEMA: "choice", one of the names in ADMIT, the table the admitter
reads, and in the branch of "anyOf" each choice falls in, that
choice's own pieces, each with the form the admitter requires of it. For read_task's
question it is READ_TASK_SCHEMA: an object whose three parts are the lists of
what the statement says the result is judged on, what it limits, and what
truths it returns. Every form is an object at its top, which every Responses
service takes. A form states what the admitter requires of an answer's shape,
so that the model is not refused for what it was never told; what only the
run can tell (a quote in the statement, an Episode built, a go carried out)
and what the form's keywords cannot say stay the admitter's to check.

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
run's working folder and records what it printed, the truth it asked and what
it spends of a limit of uses, spent only when the command's exit code was 0.

enter names, for one carried-out step, measurements for the root's measures, each
through a statistical test of the library, and the way of learning they came
by. Observed means the task's own truth returned it. What a truth returns is
often a file or a long listing, and the number that bears on a measure is printed
by a later command that reads it, so an enter may name "truth": a truth whose
returned results the step's command read. Code checks what it can: the truth is
one named at the start, and a step that asked it with exit code 0 was carried
out at or before the entered step. The way is then "observed", whatever the
model said, and the rows hold that truth's name; the entered step need not have
asked anything, and the enter spends nothing. A step that itself asked a truth
is observed with that truth. "observed" for a step that asked none, with no
truth named, is refused, and so is a truth not named at the start or not asked
by then: each is an answer that could not be used, a go that did nothing whose
"why" says what would be taken, so the estimator leaves it out rather than
reading an enter that could not have added a task score as a zero. A measurement
counts when ``printed_in`` finds that step's command printed it worked out, not
written in the command's own text; when every measurement of an entry counts,
the test's own grader fills its sheet and the entry becomes a row holding the
sheet; any other entry is listed under "written" with why and what would count.
An entry may say under "meets", for the subject and each condition named, where
the output of a carried-out command shows it met (a "seen_in", whose words code
looks for there, as for an item) or one of the outcome words; the admitter reads
each, writes "not_looked" for one left out, and the row keeps that reading
beside what was said. Nothing said there refuses the entry: the credit counts a
row the run worked out itself by the share shown met.

The naming may name the judge too: who or what will score the work and against
what, the file it reads, and the statement's words that say how the work is
scored or that the judge is read from, checked and fixed as the rest. A measure
it marks held by the judge has its truth with the judge, not returned during the
work; an enter for it is refused, with why. At the end of every go, whatever was
chosen, code reads that file through ``tools["read_text"]`` (``judged``), and when
it holds content the stand-in judge was not last asked about, the library's
``judging.judge_file`` reads it, its asks through ``tools["ask_model"]`` so each is
recorded: the outcome holds the reading under "judged", with a row on each
measure held by the judge, or why it could not be made, which leaves the go as
it was. What an Episode a go commissions writes is read at the end of the next
go, since the commission runs after the go's own code has returned.

The root is shown where it stands with what its yield estimator reads of each
measure (how far it is established, whether it is fulfilled or lacking and what
it lacks) and expects of each way of learning and of its work by hand, and what
one more use of each would cost, with how many goes and seconds have passed
since its credit last rose. That is worked out by calling the estimator's own
``fit`` on the record its stop rule read after the last go, which the summary
holds under "record", each go with the seconds the run's record holds for it
(``task_saved.go_seconds``), and with this go added as begun: its "at", and
nothing done yet. A go begun names no choice and is no observation, so the fit
is the stop rule's own but for what is read as of now: the time left, and how
long the last attempt of a way took. The elapsed time and what is left of the
seconds the task allows are shown as of now too.

The root is shown what its next choice needs and no more, however much the
model could take (task_view.py): the task statement, its measures, subject,
conditions, limits, truths, sheets, situation and ways with what is expected of them, and its last
go whole; what it has tried, one line for each distinct thing with how many
times, at which goes and what came of the latest, and one line for each kind of
step with what its goes added (task_tried.py); what the latest try of each thing
printed while those outputs fit a size, a long one cut where the cut says how
much it leaves out and which file holds it whole; and every task score and built
Episode as one line each. The whole output of every command it carries out is
kept as a file (task_saved.py), named in the line of what it tried, so a
command of the root reads any part of it again. An enter may name any go on
which a command was carried out: what it names is checked against that
command's whole output, as the outcome of its go holds it. A built Episode's report is not kept as a file: its asked pieces stand
whole in the view. Only when even that is longer than the run's
setting "whole_view_chars" (a property of the model like "shown_text_chars",
which cuts each text alone) is it shown shorter still (task_shorter.py), each
place saying so and how to see it whole again; the record keeps everything
whole. When the service still refuses the view as too long (``too_long``) and it
can be shown shorter, the go did nothing and says so under "too_long", and its
outcome holds under VIEW_CHARS the smaller size the next go's view is brought
under; later outcomes carry it, so a continued run does the same. Any other
refusal, or one of a view that cannot be shown shorter, fails the root's run as
a request wrong in itself.

Something in front of the model service (a firewall) may refuse a request for
what its text holds: ordinary code can read to it like an attack on a web
site. Such a request is refused however often it is sent, and a request that
passed and the next one that is refused differ in what the go between added.
So when the root's view is refused that way (``RefusedByFirewall``), the go
does nothing, says so under "refused", and lists under "left_out_goes" the go
before it, the latest go not yet left out whose own ask was not refused, with
those left out earlier. From the next go on, what those goes added is not
shown: their commands' text and output, what the checks of a design they
brought said and what its graders answered against it, the last run they brought,
and what can be commissioned of a built Episode beyond
the names of its pieces. One line
stands in each place saying so, that what the go did still happened and is
whole in the record, and how to have what is needed of it again. What code
works out (the measures, subject, conditions, limits, truths, sheets, credit, ways with what is
expected of them, how many checks passed and each element's counts) stays. When the
next ask is refused too, one go further back is left out; with no go left to
leave out, the root's run fails. Later outcomes need not repeat the list: the
summary gathers every go any outcome left out, so a continued run shows the
same view. Nothing here changes what is sent to get it past the refusal: what
was refused is only no longer sent.

When a go is made again after a cut, the system answers every tool call that
came back from the record, so a command that came back is never carried out
twice. A run_command call that never came back with a return, or raised a
failure that stopped the run, stands in summary["interrupted"]. The made-again
go records each such command in its outcome under "cut_off", whatever it
chose, and the summary keeps it under "cut_off" until a carry_out go names it.
Choosing a command still on that list holds it back for that go, with words
saying it may already have been carried out, and takes it off the list, so
choosing it once more carries it out.

The choice "note" susses out what the task provides (a tool, a file of data,
anything else), each item quoted from the task statement or from what a
command the root carried out printed. task_admit checks each item; the outcome
holds "noted", the items taken, and "not_noted", each refused item's name with
why, and one that takes none is an answer that could not be used. An item's
"can_show", "covers" and "leaves_out" are kept as given, "parts_found" naming
the entries whose words code found, which alone the credit pays for, and
"parts_not_found" listing each other with why and where code looked; naming an
item sussed out before adds under "parts_added" only those parts it does not
hold yet. A carried-out
command whose text holds the mark of an item no command had used before
names those items under FIRST_USE_OF, which the yield estimator reads as an
attempt of the way "situation", since the credit pays for that first use.

A design choice may name in "scores_for" the measures the new Episode's report
is to hold task scores for; left out, it is all of them, and [] suits an Episode
that only plans a step or looks something up. It names in "needs" what the root
needs back, each by name, which msg_to_child hands to design_child and to every
run of the Episode built; msg_to_child hands both the measures it concerns, and
the subject and the conditions whatever "scores_for" says. It may name in "built_around" items of the
situation that spend nothing, which msg_to_child hands to design_child, and later
to every run of the Episode built, as "situation", each item with the command it
was seen in and the file that holds that command's whole output when it has a
"seen_in". Code adds "time" to the
request: the seconds the task allows (None when it names none) and the
seconds elapsed at the start of this go.

What the root tells a child is all the control there is, so the words below
teach the model to give each child what its question needs and no more.

Every word the root's model is shown is in this folder and is the root's own
(the instructions and forms in task_words.py, what it is shown at a go in
task_view.py), so it can be tuned with the root and with nothing else.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any, Awaitable, Callable

from gpal.episodic_workflow.episode_support import judging
from gpal.episodic_workflow.episode_support.model_asking import Rejection, RefusedByFirewall, RequestRefused
from gpal.episodic_workflow.episode_support.printed_numbers import printed_in
from gpal.episodic_workflow.episode_support.statistical_tests import TESTS
from method_loop.episode_folder_run import supplied

from .credit import CALCULATED, JUDGE, JUDGED, certainty_for, held_by_judge, scale_of
from .messages.internal_summary import JUDGING, NOT_WEIGHED, weighable
from .messages.msg_to_child import DESIGN_CHILD, DESIGN_PIECES, OWN_CHILDREN, TIME
from .task_admit import CHOICE_SCHEMA, MEETS, MEETS_SAID, _admitter, _read, marked, read_again, read_requirements_reply, refused, take_reading
from .task_view import (
    VIEW_CHARS,
    View,
    _built,
    _cut_off,
    _cut_off_here,
    _GoContext,
    _refused_as_too_long,
    _refused_in_front,
    _view_size,
    too_long,
)
from .task_saved import SAVED, go_seconds, save_output, saved_folder
from .task_words import (
    CLOCK,
    INSTRUCTIONS,
    READ_REQUIREMENTS_INSTRUCTIONS,
    READ_REQUIREMENTS_ROLE,
    READ_REQUIREMENTS_SCHEMA,
    READ_TASK_INSTRUCTIONS,
    READ_TASK_ROLE,
    READ_FILE,
    READ_TASK_SCHEMA,
    ROOT,
    RUN_COMMAND,
    SECONDS,
)
from .yield_estimator import FIRST_USE_OF

ROLE = "chooses the root Episode's next go"


# -- carrying the choice out --------------------------------------------------


async def _name_measures(chosen: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    return chosen


async def _note(chosen: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    return chosen


async def _read_task(chosen: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    statement = context.summary["task"]
    try:
        read = await context.tools["ask_model"](
            READ_TASK_ROLE, READ_TASK_INSTRUCTIONS, f"THE STATEMENT OF THE TASK\n\n{statement}", _read, READ_TASK_SCHEMA
        )
    except Rejection as rejection:
        return {**chosen, "nothing_done": True, "rejected": refused(rejection)}
    return {**chosen, "found": {part: marked(entries, statement) for part, entries in read.items()}}


async def _read_requirements(chosen: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    # The reader is shown the statement and its one fixed question, and nothing of the run: what the root named, its
    # scores, commands and entries stay out, so the reading cannot be fitted to the evidence the run happens to have.
    statement = context.summary["task"]
    try:
        read = await context.tools["ask_model"](
            READ_REQUIREMENTS_ROLE,
            READ_REQUIREMENTS_INSTRUCTIONS,
            f"THE STATEMENT OF THE TASK\n\n{statement}",
            read_requirements_reply,
            READ_REQUIREMENTS_SCHEMA,
        )
    except Rejection as rejection:
        return {**chosen, "nothing_done": True, "rejected": refused(rejection)}
    return {**chosen, **read_again(context.summary, read)}


async def _take_reading(chosen: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    return {**chosen, **take_reading(context.summary, chosen["reading"])}


async def _design(chosen: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    # msg_to_child shapes this into the message to design_child; "revise" stays the name of a built Episode.
    # The directory is added here, by code, and never comes from or goes to the model.
    allowed = next((limit["amount"] for limit in context.summary["limits"] if limit["unit"] == SECONDS), None)
    request = {
        **{piece: chosen[piece] for piece in DESIGN_PIECES if piece in chosen},
        "directory": str(Path(context.children.folder).resolve()),
        TIME: {"allowed": allowed, "elapsed": context.at},
    }
    return {
        "choice": "design",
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
            "command": chosen["command"],
            "nothing_done": True,
            "held_back": HELD_BACK,
        }
    printed = await context.tools[RUN_COMMAND](chosen["command"])
    saved = save_output(saved_folder(), len(context.summary["outcomes"]) + 1, printed["output"])
    spends = chosen["spends"]
    first_use = [item["name"] for item in context.summary["situation"] if not item["tried"] and item["mark"] in printed["command"]]
    return {
        **({FIRST_USE_OF: first_use} if first_use else {}),
        "choice": "carry_out",
        "command": printed["command"],
        "truth": chosen["truth"],
        "spends": spends,
        "exit_code": printed["exit_code"],
        "output": printed["output"],
        SAVED: saved,
        "spent": spends["amount"] if spends is not None and printed["exit_code"] == 0 else 0,
    }


# What would count, at the end of the reason a measurement of an enter does not.
ENTER_AGAIN = "carry out a command that works it out and prints it, then enter from that go"


def _not_counted(name: str, number: Any, step: dict[str, Any]) -> str | None:
    """Why one measurement does not count, in one sentence that ends with what would, or None when the step's
    command printed it worked out, as ``printed_in`` judges it."""

    if not weighable(number):
        return f"{name} {number}: {NOT_WEIGHED}."
    found = printed_in(number, step, f"the command of go {step['go']}", ENTER_AGAIN)
    return None if found["printed"] else f"{name} {number}: {found['why']}."


def entered(
    entries: list[dict[str, Any]], step: dict[str, Any], run: int, way: str, truth: str | None, measures: list[dict[str, Any]] = ()
) -> dict[str, Any]:
    """Rows and written entries from entries named for measures out of one carried-out command.

    ``step`` is that command as it stands under "carried_out" ({"go", "command", "exit_code", "output", "truth",
    ...}), ``run`` its place among the carried-out commands, counted from 1, ``way`` the way of learning of the
    whole enter and ``truth`` the truth whose returned results it shows, or None. An entry is a row when every one of
    its measurements was printed worked out by the command, not written in its own text, and its test's grader fills
    its sheet with a value; the row holds that sheet and the certainty its test reads it as for the measure among
    ``measures`` (the summary gives a row of a measure not among them its certainty), names the step's go, its one command
    (1) and its exit code, and the truth, with what the admitter read of the entry's "meets" for each requirement
    named and that "meets" as given. Any other entry is written, with why: one sentence for each measurement that
    does not count.
    """

    rows: list[dict[str, Any]] = []
    written: list[dict[str, Any]] = []
    for entry in entries:
        test = entry["test"]
        grader, names = TESTS[test].grader, TESTS[test].measures
        measured = [(name, number) for name in names for number in (entry[name] if isinstance(entry[name], list) else [entry[name]])]
        whys = [why for why in (_not_counted(name, number, step) for name, number in measured) if why is not None]
        if whys:
            written.append({**entry, "why": " ".join(whys)})
            continue
        try:
            sheet = grader(*(entry[name] for name in names))
        except (ValueError, TypeError) as error:
            written.append({**entry, "why": f'the grader of "{test}" could not fill its sheet: {error}'})
            continue
        if sheet["value"] is None:
            written.append({**entry, "why": f'the sheet of "{test}" has no value: ' + "; ".join(sheet["missing"])})
            continue
        ranged = {"lower": sheet["lower"], "upper": sheet["upper"]} if sheet["lower"] is not None and sheet["upper"] is not None else {}
        measure = next((measure for measure in measures if measure["name"] == entry["measure"]), None)
        row = {
            "measure": entry["measure"],
            "value": sheet["value"],
            **ranged,
            "test": test,
            "sheet": sheet,
            **(certainty_for(measure, sheet) if measure is not None else {}),
            "way": way,
            "truth": truth,
            "episode": ROOT,
            "run": run,
            "go": step["go"],
            "command": 1,
            "exit_code": step["exit_code"],
            "printed_by": step["command"],
            # What code read of what the entry said shows each requirement named met, and what it said, as given.
            **{part: entry[part] for part in (MEETS, MEETS_SAID) if part in entry},
        }
        if row not in rows:
            rows.append(row)
    return {"rows": rows, "written": written}


async def _enter(chosen: dict[str, Any], context: _GoContext) -> dict[str, Any]:
    carried = context.summary["carried_out"]
    run = next(count for count, step in enumerate(carried, start=1) if step["go"] == chosen["from_go"])
    return {
        "choice": "enter",
        "from_go": chosen["from_go"],
        "way": chosen["way"],
        "truth": chosen["truth"],
        **entered(chosen["entries"], carried[run - 1], run, chosen["way"], chosen["truth"], context.summary["measures"]),
    }


# -- the stand-in judge's reading of the file the judge reads ------------------------------------------------------------

# What a row made from the stand-in judge's reading says graded it.
GRADED_BY_JUDGE = "the stand-in judge"
# The parts of the stand-in judge's sheet a row keeps: the pieces and which failed stand once, in the reading.
_SHEET_IN_ROW_LEFT_OUT = ("pieces", "failed")


def _judged_by(summary: dict[str, Any], outcome: dict[str, Any]) -> tuple[dict[str, Any] | None, list[dict[str, Any]]]:
    """The judge and the measures held by it, as they stand after this go (a first naming names them in its own
    outcome); (None, []) while no measure is held by a judge."""

    if outcome.get("choice") == "name_measures" and not outcome.get("already_fixed") and outcome.get("measures"):
        judge, measures = outcome.get(JUDGE), outcome["measures"]
    else:
        judge, measures = summary.get(JUDGE), summary["measures"]
    held = [measure for measure in measures if held_by_judge(measure)]
    return (judge, held) if judge and held else (None, [])


def _shown_lines(value: Any) -> list[tuple[str, str]]:
    """Every line a report says a command printed, with that command: each line under a "shown_by" {"command",
    "line"} of the report's found pieces, wherever it stands."""

    found: list[tuple[str, str]] = []
    if isinstance(value, dict):
        shown = value.get("shown_by")
        if isinstance(shown, dict) and isinstance(shown.get("command"), str):
            lines = shown.get("line")
            found += [(line, shown["command"]) for line in (lines if isinstance(lines, list) else [lines]) if isinstance(line, str)]
        for item in value.values():
            found += _shown_lines(item)
    elif isinstance(value, list):
        for item in value:
            found += _shown_lines(item)
    return found


def printed_and_typed(summary: dict[str, Any], outcome: dict[str, Any]) -> tuple[list[dict[str, str]], list[str]]:
    """What commands of the run printed, as the stand-in judge reads it, each {"where", "text"}: the whole output of
    each command the root carried out, this go's among them, and each line a built Episode's report shows its command
    printed; and the texts the run typed: each of those commands and the task statement."""

    carried = list(summary["carried_out"])
    if outcome.get("choice") == "carry_out" and "output" in outcome:
        carried.append({"go": len(summary["outcomes"]) + 1, "command": outcome["command"], "output": outcome["output"]})
    printed = [{"where": f"the output of the command of go {step['go']}", "text": step["output"]} for step in carried]
    typed = [*(step["command"] for step in carried), summary["task"]]
    for number, past in enumerate(summary["outcomes"], start=1):
        for entry in past.get("commissioned", ()):
            if entry["child"] in OWN_CHILDREN or "taken" not in entry:
                continue
            for line, command in _shown_lines(entry["taken"].get("found")):
                printed.append({"where": f"a line the report of {entry['child']} (go {number}) shows its command printed", "text": line})
                typed.append(command)
    return printed, typed


def judged_row(measure: dict[str, Any], sheet: dict[str, Any], go: int, reading: int) -> dict[str, Any]:
    """The row the stand-in judge's sheet makes on a measure held by the judge, at go ``go``, its ``reading``-th
    reading made: calculated, worked out by code, with the certainty its range gives on the measure's scale."""

    return {
        "measure": measure["name"],
        "value": sheet["value"],
        "lower": sheet["lower"],
        "upper": sheet["upper"],
        "test": judging.TEST,
        "sheet": {part: value for part, value in sheet.items() if part not in _SHEET_IN_ROW_LEFT_OUT},
        **judging.certainty_of_judging(sheet, scale_of(measure)),
        "graded_by": GRADED_BY_JUDGE,
        "way": CALCULATED,
        "truth": None,
        "episode": judging.TEST,
        "run": reading,
        "go": go,
    }


async def judged(summary: dict[str, Any], tools: dict[str, Callable[..., Any]], outcome: dict[str, Any]) -> dict[str, Any] | None:
    """The stand-in judge's reading of the file the judge reads, when this go leaves it with content it was not last
    asked about; None when no measure is held by a judge, the file holds nothing, or its content was last asked
    about. The reading holds the file, the content's hash and the content, and the judging's sheet with a row for each
    measure held by the judge, or "failed" with why; the answers written blind when they were made in it."""

    judge, held = _judged_by(summary, outcome)
    if judge is None:
        return None
    read = await judging.read_whole(tools[READ_FILE], judge["file"])
    content = read["text"]
    if not content or not content.strip():
        return None
    digest = hashlib.sha256(content.encode("utf-8")).hexdigest()
    state = summary.get(JUDGING)
    if state is not None and state["latest_hash"] == digest:
        return None
    printed, typed = printed_and_typed(summary, outcome)
    drafts = [*(state["contents"] if state else ()), content]
    blind = state["blind"] if state else None
    result = await judging.judge_file(summary["task"], judge, content, printed, typed, drafts, blind, read, tools["ask_model"])
    reading = {"file": judge["file"], "hash": digest, "content": content, **result}
    if "sheet" in result:
        go, count = len(summary["outcomes"]) + 1, (state["made"] if state else 0) + 1
        reading["rows"] = [judged_row(measure, result["sheet"], go, count) for measure in held]
    return reading


CARRY: dict[str, Callable[[dict[str, Any], _GoContext], Awaitable[dict[str, Any]]]] = {
    "name_measures": _name_measures,
    "note": _note,
    "read_task": _read_task,
    "read_requirements": _read_requirements,
    "take_reading": _take_reading,
    "design": _design,
    "run": _run,
    "carry_out": _carry_out,
    "enter": _enter,
}


def working_folder() -> Path | None:
    """The run's working folder, where the view looks for the files the root's commands name, when its commands run on
    this machine; None when they run elsewhere (a container), where code cannot look."""

    terminal = supplied("terminal")
    return Path(terminal["cwd"]) if terminal.get("backend", "local") == "local" else None


async def go(summary: dict[str, Any], tools: dict[str, Callable[..., Any]], children: Any) -> dict[str, Any]:
    """One go: the clock is read, the model is shown the summary and the form of each choice, and the choice it makes
    is carried out.

    An answer that cannot be used as it stands makes a go that did nothing, holding what was given and why. So does
    a view the model service refuses as too long, while it can still be shown shorter: the outcome says so under
    "too_long" and holds the smaller size the next go's view is brought under, which every later outcome carries
    while it is less than the setting. A view refused in front of the model service for what its text holds makes a
    go that did nothing too: the outcome says so under "refused" and lists under "left_out_goes" the goes whose
    content is left out of every later view, the go before added; with no go left to leave out the root's run fails.
    Whatever was chosen, the commands earlier attempts at this go began and never
    saw come back with a return stand in the outcome under "cut_off", so the summary keeps them until a carry_out go
    names them. Every outcome holds "at" and "started".
    """

    reading = float(await tools[CLOCK]())
    started = reading if summary["last"] is None else summary["last"]["started"]
    context = _GoContext(summary, tools, children, _built(summary, children), reading - started)
    settings = supplied("settings")
    setting = settings.get("whole_view_chars")
    size = _view_size(summary, setting)
    folder = saved_folder()
    shown = View(context, settings.get("shown_text_chars"), folder, go_seconds(), working_folder())
    text = shown.under(size)
    try:
        chosen = await tools["ask_model"](ROLE, INSTRUCTIONS, text, _admitter(context), CHOICE_SCHEMA)
    except Rejection as rejection:
        outcome = {"nothing_done": True, "rejected": refused(rejection)}
    except RefusedByFirewall as refusal:
        outcome = _refused_in_front(refusal, summary)
    except RequestRefused as refusal:
        if not too_long(refusal, len(text), size) or len(text) <= shown.shortest(size):
            raise
        outcome = _refused_as_too_long(refusal, len(text))
    else:
        outcome = await CARRY[chosen["choice"]](chosen, context)
    reading = await judged(summary, tools, outcome)
    if reading is not None:
        outcome[JUDGED] = [reading]
    if VIEW_CHARS not in outcome and size is not None and size != setting:
        outcome[VIEW_CHARS] = size
    cut_off = _cut_off_here(summary)
    if cut_off:
        outcome["cut_off"] = cut_off
    return {**outcome, "at": context.at, "started": started}
