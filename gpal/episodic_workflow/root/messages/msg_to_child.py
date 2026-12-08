"""What the root Episode sends down to a child Episode it commissions.

A child is sent this one message when it is commissioned; it works until its
own stop rule ends it and then sends one report. Nothing passes between them in
between, so everything the child is to know from the root is here, and nothing
more than its question needs: never the whole task statement, and never how to
take a step that uses up something finite or cannot be undone. Such a step is
the root's to take.

The model chose, in its go, what the child is to settle and what the root will
do with the report; the task hands that choice here as ``request``. This file
only shapes it into a message, keeping the model's words as they are, so that
whatever is wrong with them is named back by the system's check of the message
rather than hidden here.

Two kinds of child are sent to. ``design_child`` is the root's own child that
writes one child Episode folder; it is given the pieces it accepts and asked
for every piece it offers. Its request carries "directory", the absolute path
where the folder is written, which the root's code adds and the root's model is
never shown; "revise", the name of a built Episode, is given as that folder's
path. The claims the new Episode's report is to hold rows for, those the
design choice names in "rows_for" or, when it leaves "rows_for" out, every
claim the root has named, are given as "claims", each by name and meaning,
with what it is about and its conditions, so the designing Episode knows which
numbers the root counts and which particular thing each concerns, and its words say
that the root counts one only in row form. With no such claim, as for an
Episode that only plans a step ("rows_for": []), "claims" is not given, so no
check asks the folder for rows. The needs of the design choice, the list of
what the root needs back from the new Episode ({"name", "what", "for"}, and
"claim" for a task score for one of the root's claims), are given as "needs". The items in the root's
situation that a design choice names in "built_around" are given as
"situation", each {"name", "kind", "what", "how", "mark"}, from the root's
summary, so the new Episode is built around what the root sussed out the task
provides, each with what it can show for each claim, what it covers and what it
leaves out when the root gave them. The claims are given with
what each is about and its conditions, and every run of the Episode built is
given them too. An item sussed from what a command printed also holds "seen_in":
{"command", "file", "chars"}, the command the root carried out, the file that
keeps its whole output (an absolute path, as "saved_in" is the root's, readable
by a command run in the working folder) and its size, and "text", the words the
root copied from it, when they are short; so the item's own account of how it is
used (a listing, a help text) goes with it and is read rather than guessed. An
item taken on the task statement's words alone is given as before. "time" is
always given, {"allowed": the seconds the task allows, or null when it names
none, "elapsed": the seconds since the root's first go began, at the start of
the design go}, which the root's code adds to the request. Every other child is an Episode built during the run; the model wrote
its message, and what the report is for is told how the root reads it, that an
expectation of a step it prepared is a plain number, and, when it was built for
any claim, those claims with how a task score is reported for one, marked "simulated" when a
model the run built of what the task would return printed it, or as the filled
sheet of the test that measured it. Code adds under "given", whatever the model
wrote there, the needs the Episode was built for as "needs" and, when it was
built around items of the situation, those as "situation", and the claims it
was built for (those of its design's "rows_for", or all), each with what it is
about and its conditions, as "claims" (``report_reading.code_given``, which the designing Episode's check
``needs_come_back`` builds its trial message with too); and "asked" is the
needs' names unless the model's request names the pieces itself. A built
Episode is given no location but the file an item was seen in: it acts in the
run's working folder, and any other location in its message is relative to it.

``refine_child`` is the root's other own child, which tunes the numbers of one
built Episode's stop rule for that Episode's next run in this task. Its request
is what the root's code made of a refine choice: "episode", "folder" (the
absolute path of the built folder, which the root's model is never shown),
"message" (what a run of that Episode is sent: its last run's, or one built
from the choice's "run" the way a run choice's message is built), "run" (its
last ended run as the system hands it, left out when it has never run),
"refine_for" (the root's own weights) and "why". It is given them as they
stand and asked for every piece it offers.
"""

from __future__ import annotations

import os
from typing import Any

from gpal.episodic_workflow.episode_support.episode_folder_checks_work import OWN_SHEET
from gpal.episodic_workflow.episode_support.report_reading import NEEDS, asked_of, code_given

from ..credit import ABOUT, CAN_SHOW, CONDITIONS, COVERS, LEAVES_OUT

# The root's child that writes and checks one Episode folder, found in the root's own folder.
DESIGN_CHILD = "design_child"
# What the root asks of design_child: every piece it offers.
DESIGN_ASKED = ("episode", "checks", "sheets", "scoring", "tests")
# The root's child that tunes the numbers of one built Episode's stop rule, found in the root's own folder.
REFINE_CHILD = "refine_child"
# The root's own children; every other child it commissions is an Episode it built during the run.
OWN_CHILDREN = (DESIGN_CHILD, REFINE_CHILD)
# What the root asks of refine_child: every piece it offers; and the pieces of its request it is given as they stand.
REFINE_ASKED = ("settings", "replay", "tests", "about_the_episode")
REFINE_PIECES = ("episode", "folder", "message", "run", "refine_for", "why")
# The piece of a design choice naming the claims the new Episode's report is to hold rows for; left out, all of them.
ROWS_FOR = "rows_for"
# The piece of a design choice naming the items of the situation the new Episode is built around.
BUILT_AROUND = "built_around"
# Where a message to a child holds the items it is built around, and where design_child's holds the time.
SITUATION, TIME = "situation", "time"
# What a child is given of each item: what it is and how it is used; and, when the item holds them, what it can show
# for each claim, what it covers and what it leaves out.
SITUATION_PARTS = ("name", "kind", "what", "how", "mark")
SHOWN_PARTS = (CAN_SHOW, COVERS, LEAVES_OUT)
# What a child is given of each claim it is built for: what it is, which particular thing it concerns and the
# conditions the statement puts on what counts.
CLAIM_HANDED = ("name", "meaning", ABOUT, CONDITIONS)
# Where an item sussed from what a command printed says so, and what a child is given of it: the command, and the
# file its whole output is kept in with its size, so the child goes back to the item's own account of its use rather
# than guess at it. The words the root copied from that output go too while they are no longer than SEEN_TEXT_HANDED.
SEEN_IN, SEEN_HANDED, SEEN_TEXT_HANDED = "seen_in", ("command", "file", "chars"), 500
# The pieces of a design choice that design_child's message is made from, besides the directory and the time the
# root's code adds.
DESIGN_PIECES = ("name", "settle", NEEDS, "known", "revise", "went_wrong", ROWS_FOR, BUILT_AROUND)
# The pieces of a design request that are not given as they stand: they name what code hands over in their place.
NOT_GIVEN_AS_THEY_STAND = (ROWS_FOR, BUILT_AROUND, TIME)
# The pieces of a message.
MESSAGE = ("settle", "for", "asked", "given")

DESIGN_SETTLE = "Write the Episode folder '{name}' in {directory} so that, run by the root Episode, it settles: {settle}"
DESIGN_REVISE_SETTLE = (
    "Write the Episode folder '{name}' in {directory}, starting from the folder {revise}, so that, run by the root "
    "Episode, it settles: {settle}"
)
DESIGN_FOR = (
    "The root reads your report once, when your run has ended: the name of the folder, whether each code check of "
    "it passed and why, in words that hold nothing made up (a check never made is not passed), each element's sheet "
    "from its grader, and the scoring sheet that combines them. Of the sheets it is shown, for each element, how many "
    "principles the folder follows and how many violations were found, and each question answered against the "
    "folder with why. Then it commissions what it chooses next: a run of the Episode in that folder, with one message the folder "
    "accepts, or a new run of this designing Episode that revises the folder under a new name. The root runs the "
    "Episode in the folder to its own stop as one go of the root; that Episode sends one report at its end and can "
    "never ask the root anything, so what it could not settle and what it needs belong in that report. It acts in "
    "the run's working folder, and a location in its message is relative to it. A new run of it has no memory of "
    "an earlier run: it starts from its message and finds the working folder as the work so far has left it. "
    'The root counts a number for one of its claims (those given to you as "claims", when there are any) only when the '
    'report gives it in row form, {"claim": <claim name>, "value": <number>, "go": <go>}, for example '
    '{"claim": "error_on_heldout", "value": 0.142, "go": 2}, where go is the go of that Episode\'s own run, counted '
    "from 1, in which a command run through the library's run_command printed the number; code finds which command of that go it was. The root's sheet goes by how certain "
    "a result is, and each statistical test says that in its own way, so what it takes best is a result as the "
    "sheet of the test that measured it, the sheet a library test returned when called on what the commands of that "
    'go printed: {"claim": "error_on_heldout", "sheet": <what scores_over_splits([0.15, 0.13, 0.14]) returned>, '
    '"go": 2}. The root checks that every measurement the sheet was filled from was printed by a command of that go '
    "and that the sheet is what the library's test gives for them. For a kind of result no library test covers, the "
    "folder may hold a grader of its own, whose sheet holds "
    + ", ".join(f'"{part}"' for part in OWN_SHEET)
    + ": the same form, with a certainty from 0 to 1 and a sentence saying how it was reached, every number under "
    '"measured" printed by a command of that go. A single number is one measurement, the least certain. '
    "The same number given plainly, "
    '{"error_on_heldout": 0.142}, is only written, and the root counts nothing from it. A number printed by running '
    "a model the Episode built of what the task would return (a program that imitates the scorer, say) goes in the "
    'same form marked "way": "simulated", {"claim": "error_on_heldout", "value": 0.16, "go": 2, "way": "simulated"}, '
    "and the root counts it as simulated: what the run expects, apart from what was measured. A step "
    "that uses up something finite or cannot be undone is the root's to take: the Episode reports such a step "
    "prepared and ready (the files and the one command) with what it expects of it as plain numbers, for example "
    '{"command": "python submit.py models/b.pt", "expected_accuracy": 0.71}. A number no command of the run printed '
    "is never written in the row form."
)
BUILT_FOR = (
    " The root reads your report once, when your run has ended, and answers only by what it commissions next. You "
    "act in the run's working folder, and every location in this message is relative to it. A step that uses up "
    "something finite or cannot be undone is the root's to take: when the best move is such a step, report it "
    "prepared and ready (the files and the one command) with what you expect of it as plain numbers, for example "
    '{"command": "python submit.py models/b.pt", "expected_accuracy": 0.71}; the root reads them as what you '
    "expect, beside the step."
)
CLAIMS_FOR = (
    " The root counts numbers for these claims: {claims}. A number counts only when a command of your run printed "
    "it. To report one, put "
    '{{"claim": <claim name>, "value": <number>, "go": <go>}} inside a piece you found, where go is the go of '
    "your run, counted from 1, in which a command run through the library's run_command printed it. For "
    'example {{"claim": "{example}", "value": 0.5, "go": 3}} says that a '
    "command of your third go printed 0.5; code finds which command it was. A number printed by running a model "
    "your run built of what the task would return (a program that imitates the scorer, say) is marked "
    '{{"way": "simulated"}} in its row, {{"claim": "{example}", "value": 0.5, "go": 3, "way": "simulated"}}, and the '
    "root counts it as what the run expects, apart from what was measured. The root's sheet goes by how certain a "
    "result is, and each statistical test says that in its own way, so what the root's sheet takes best is a "
    "result as the sheet of the test that measured it, the sheet that test from the library returned when it was "
    "called on what the commands printed: for scores over hold-out splits that a command of your third go printed, "
    '{{"claim": "{example}", "sheet": <what scores_over_splits([0.52, 0.49, 0.55]) returned>, "go": 3}}. The root '
    "checks that every measurement the sheet was filled from was printed by a command of that go and that the sheet "
    "is what the library's test gives for them. A result of a kind no library test covers can come in the sheet of "
    "a grader of your own, holding "
    + ", ".join(f'"{part}"' for part in OWN_SHEET)
    + ": the same form, with its certainty from 0 to 1 and a sentence saying how it was "
    'reached, every number under "measured" printed by a command of that go. A single number is taken too, as one '
    "measurement, the least certain. A number counts when a "
    "command of that go worked it out and printed it. It was written in the command, not worked out, when the line that shows it "
    'stands whole in the command\'s own text (echo "count: 2") or when it has three or more digits and that text '
    "holds it written the same way (a script that holds 0.142 and prints 0.142); a script that counts and prints "
    '"count above 2.0: 2" worked that 2 out, and a number is best printed with words beside it. Any other number in your '
    "report is read as only written."
)


REFINE_SETTLE = (
    "Settle the numbers of the stop rule of the Episode '{episode}' for its next run in this task, weighing the "
    "credit a run keeps against the time it saves as the root's weights say: {weights}."
)
REFINE_FOR = (
    "The root reads your report once, when your run has ended: the settings now and what changed, where the replay "
    "stops the run and what that keeps and saves, how each test run ended, and only what is relevant about the "
    "Episode (that it is broken, that it earned nothing, what it needs), each with its evidence. The next run of that "
    "Episode in this task runs under the settings you took. The root answers only by what it commissions next, and "
    "weighs your report against the time a run of that Episode takes and the time the task has left."
)


def _refine_message(request: dict[str, Any]) -> dict[str, Any]:
    weights = ", ".join(f"{name} {weight}" for name, weight in request["refine_for"].items())
    return {
        "settle": REFINE_SETTLE.format(episode=request["episode"], weights=weights),
        "for": REFINE_FOR,
        "asked": list(REFINE_ASKED),
        "given": {piece: request[piece] for piece in REFINE_PIECES if piece in request},
    }


def _rows_for(summary: dict[str, Any], rows_for: Any) -> list[dict[str, Any]]:
    """The claims an Episode is built for, in the order they were named: those ``rows_for`` names, or all when None."""

    if rows_for is None:
        return list(summary["claims"])
    return [claim for claim in summary["claims"] if claim["name"] in rows_for]


def claims_handed(claims: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The claims as a child is given them: each by name and meaning, with what it is about and its conditions when
    it holds them (a claim named before claims had them holds neither)."""

    return [{part: claim[part] for part in CLAIM_HANDED if part in claim} for claim in claims]


def situation_of(summary: dict[str, Any], names: Any) -> list[dict[str, Any]]:
    """The items of the situation named in ``names``, in the order sussed out, each as a child is given it."""

    named = set(names or ())
    return [_item_handed(item) for item in summary.get(SITUATION, ()) if item["name"] in named]


def _item_handed(item: dict[str, Any]) -> dict[str, Any]:
    """One item as a child is given it: its SITUATION_PARTS and, when code kept with it the command it was sussed
    from, that command and where its whole output is, under "seen_in"; never the root's go, which is not the child's."""

    handed = {part: item[part] for part in SITUATION_PARTS} | {part: item[part] for part in SHOWN_PARTS if item.get(part)}
    seen = item.get(SEEN_IN)
    if isinstance(seen, dict) and "command" in seen:
        handed[SEEN_IN] = {part: seen[part] for part in SEEN_HANDED if part in seen}
        if len(seen["text"]) <= SEEN_TEXT_HANDED:
            handed[SEEN_IN]["text"] = seen["text"]
    return handed


def _design_message(summary: dict[str, Any], request: dict[str, Any]) -> dict[str, Any]:
    directory = os.path.abspath(request["directory"])
    given = {piece: request[piece] for piece in DESIGN_PIECES if piece in request and piece not in NOT_GIVEN_AS_THEY_STAND}
    given["directory"] = directory
    built_around = situation_of(summary, request.get(BUILT_AROUND))
    if built_around:
        given[SITUATION] = built_around
    if TIME in request:
        given[TIME] = request[TIME]
    claims = _rows_for(summary, request.get(ROWS_FOR))
    if claims:
        given["claims"] = claims_handed(claims)
    if given.get("revise"):
        # The model names the folder to start from as the Episode it built; the designing Episode is given where it is.
        given["revise"] = os.path.join(directory, given["revise"])
        settle = DESIGN_REVISE_SETTLE.format(
            name=request["name"], directory=directory, revise=given["revise"], settle=request["settle"]
        )
    else:
        given.pop("revise", None)
        settle = DESIGN_SETTLE.format(name=request["name"], directory=directory, settle=request["settle"])
    return {"settle": settle, "for": DESIGN_FOR, "asked": list(DESIGN_ASKED), "given": given}


def _claims(claims: list[dict[str, Any]]) -> str:
    return "; ".join(f'"{claim["name"]}" ({claim["meaning"]})' for claim in claims)


def msg_to_child(child: str, summary: dict[str, Any], request: dict[str, Any]) -> dict[str, Any]:
    """The message to the child Episode named ``child`` that carries what the root chose in ``request``.

    For design_child the request holds the pieces of the design choice and "directory", the directory the folder
    goes in, added by the root's code; that directory, and "revise" as a folder in it, are given as absolute paths,
    and the claims named in "rows_for" (all the root has named when it is left out), if any, by name and meaning with what each is about and its conditions;
    the needs as "needs", the items named in "built_around", if any, as "situation", and the time the request
    holds, as "time". For a built Episode the request is the message the model wrote; what the report is for is told
    that the root reads it once, that a step that cannot be undone is the root's to take with what is expected of it
    as plain numbers, and the claims it was built for, if any, with how to report a task score for one; code adds under "given" the needs it
    was built for, the items it was built around and the claims it was built for, each with what it is about and its
    conditions, and asks for every need when the request names no "asked".
    For refine_child the request's pieces are given as they stand, and every piece it offers is asked.
    """

    if child == DESIGN_CHILD:
        return _design_message(summary, request)
    if child == REFINE_CHILD:
        return _refine_message(request)
    # A piece the model left out or gave in the wrong form stays so, for the system's check of the message to name.
    message = {piece: request[piece] for piece in MESSAGE if piece in request}
    episode = summary["episodes"].get(child, {})
    needs = list(episode.get(NEEDS) or ())
    message["asked"] = asked_of(needs, request.get("asked"))
    claims = _rows_for(summary, episode.get(ROWS_FOR, [])) if episode else []
    added = code_given(needs, situation_of(summary, episode.get(BUILT_AROUND)), claims_handed(claims))
    if added and isinstance(message.get("given"), dict):
        message["given"] = {**message["given"], **added}
    if isinstance(message.get("for"), str):
        message["for"] += BUILT_FOR
        if claims:
            message["for"] += CLAIMS_FOR.format(claims=_claims(claims), example=claims[0]["name"])
    return message
