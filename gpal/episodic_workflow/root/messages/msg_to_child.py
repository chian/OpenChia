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
claim the root has named, are given as "claims", each by name and meaning, so
the designing Episode knows which numbers the root counts, and its words say
that the root counts one only in row form. With no such claim, as for an
Episode that only plans a step ("rows_for": []), "claims" is not given, so no
check asks the folder for rows. Every other child is an Episode built during
the run; the model wrote its message whole, and what the report is for is told
how the root reads it, that an expectation is a plain number and not a row,
and the claims the root counts with how a number is reported for one. A built
Episode is given no location: it acts in the run's working folder, and a
location in its message is relative to it.
"""

from __future__ import annotations

import os
from typing import Any

# The root's child that writes and checks one Episode folder, found in the root's own folder.
DESIGN_CHILD = "design_child"
# What the root asks of design_child: every piece it offers.
DESIGN_ASKED = ("episode", "checks")
# The piece of a design choice naming the claims the new Episode's report is to hold rows for; left out, all of them.
ROWS_FOR = "rows_for"
# The pieces of a design choice that design_child's message is made from, besides the directory the root's code adds.
DESIGN_PIECES = ("name", "settle", "parent_needs", "known", "revise", "went_wrong", ROWS_FOR)
# The pieces of a message.
MESSAGE = ("settle", "for", "asked", "given")

DESIGN_SETTLE = "Write the Episode folder '{name}' in {directory} so that, run by the root Episode, it settles: {settle}"
DESIGN_REVISE_SETTLE = (
    "Write the Episode folder '{name}' in {directory}, starting from the folder {revise}, so that, run by the root "
    "Episode, it settles: {settle}"
)
DESIGN_FOR = (
    "The root reads your report once, when your run has ended: the name of the folder and what each check saw of "
    "it. Then it commissions what it chooses next: a run of the Episode in that folder, with one message the folder "
    "accepts, or a new run of this designing Episode that revises the folder under a new name. The root runs the "
    "Episode in the folder to its own stop as one go of the root; that Episode sends one report at its end and can "
    "never ask the root anything, so what it could not settle and what it needs belong in that report. It acts in "
    "the run's working folder, and a location in its message is relative to it. A new run of it has no memory of "
    "an earlier run: it starts from its message and finds the working folder as the work so far has left it. "
    'The root counts a number for one of its claims (those given to you as "claims", when there are any) only when the '
    'report gives it in row form, {"claim": <claim name>, "value": <number>, "go": <go>}, for example '
    '{"claim": "undamaged_rows", "value": 240, "go": 2}, where go is the go of that Episode\'s own run, counted '
    "from 1, in which a command run through the library's terminal tools (run_command, or the terminal of a "
    "sitting) printed the number; code finds which command of that go it was. The same number given plainly, "
    '{"undamaged_rows": 240}, is only written, and the root counts nothing from it. A step '
    "that uses up something finite or cannot be undone is the root's to take: the Episode reports such a step "
    "prepared and ready (the files and the one command) with what it expects of it as plain numbers, for example "
    '{"command": "python submit.py models/b.pt", "expected_accuracy": 0.71}. An expectation is never written in '
    "the row form: that form is only for a value the quantity actually took, printed by a command of the run."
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
    " The root counts numbers for these claims: {claims}. A number counts only when it is a value the quantity "
    "actually took and a command of your run printed it. To report one, put "
    '{{"claim": <claim name>, "value": <number>, "go": <go>}} inside a piece you found, where go is the go of '
    "your run, counted from 1, in which a command run through the library's terminal tools (run_command, or the "
    'terminal of a sitting) printed it. For example {{"claim": "{example}", "value": 0.5, "go": 3}} says that a '
    "command of your third go printed 0.5; code finds which command it was. It counts when a command of that go "
    "printed it and that command's own text does not hold it; any other number in your report, an expectation "
    "among them, is read as only written."
)


def _rows_for(summary: dict[str, Any], request: dict[str, Any]) -> list[dict[str, Any]]:
    """The claims the new Episode's report is to hold rows for, in the order they were named: those in "rows_for", or all."""

    if ROWS_FOR not in request:
        return list(summary["claims"])
    return [claim for claim in summary["claims"] if claim["name"] in request[ROWS_FOR]]


def _design_message(summary: dict[str, Any], request: dict[str, Any]) -> dict[str, Any]:
    directory = os.path.abspath(request["directory"])
    given = {piece: request[piece] for piece in DESIGN_PIECES if piece in request and piece != ROWS_FOR}
    given["directory"] = directory
    claims = _rows_for(summary, request)
    if claims:
        given["claims"] = [{"name": claim["name"], "meaning": claim["meaning"]} for claim in claims]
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


def _claims(summary: dict[str, Any]) -> str:
    return "; ".join(f'"{claim["name"]}" ({claim["meaning"]})' for claim in summary["claims"])


def msg_to_child(child: str, summary: dict[str, Any], request: dict[str, Any]) -> dict[str, Any]:
    """The message to the child Episode named ``child`` that carries what the root chose in ``request``.

    For design_child the request holds the pieces of the design choice and "directory", the directory the folder
    goes in, added by the root's code; that directory, and "revise" as a folder in it, are given as absolute paths,
    and the claims named in "rows_for" (all the root has named when it is left out), if any, by name and meaning.
    For a built Episode the request is the message the model wrote; what the report is for is told that the root
    reads it once, that a step that cannot be undone is the root's to take with what is expected of it as plain
    numbers, and the claims with how to report a number for one.
    """

    if child == DESIGN_CHILD:
        return _design_message(summary, request)
    # A piece the model left out or gave in the wrong form stays so, for the system's check of the message to name.
    message = {piece: request[piece] for piece in MESSAGE if piece in request}
    if isinstance(message.get("for"), str):
        message["for"] += BUILT_FOR
        if summary["claims"]:
            message["for"] += CLAIMS_FOR.format(claims=_claims(summary), example=summary["claims"][0]["name"])
    return message
