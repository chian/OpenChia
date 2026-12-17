"""The four words for how what an Episode tried came out, which its parent steers by.

Most of what an Episode tries comes to nothing, and that is what its parent
steers by. What an Episode sends up is what came of the whole run, not of each
step: to its parent, the thing tried is the Episode itself, as it was sent,
what it was asked and with what.

When it found what was asked, it sends the thing itself, with where it stands:

    "times_out": "jobs/run3.sh (jobs/run3.log, line 41: timeout after 300 s)"

never a count of what was found. When it found nothing, it sends one word,
however many goes it made:

    "times_out": "nothing_there"

That is a result: it tells the parent to try another way. It is never left
out, never told as a count of steps, and never the same as not having looked
(the run ended before it got there) or not having been able to look (the step
failed). The words are kept apart because each calls for a different next
choice by whoever reads them. What an Episode tried on the way stays with it,
from go to go, so that it does not repeat itself.

Only where a parent can choose between ways of working does more go up: one
entry for each way, never one for each step.
"""

from __future__ import annotations

FOUND = "found"
NOTHING_THERE = "nothing_there"
NOT_LOOKED = "not_looked"
COULD_NOT_LOOK = "could_not_look"

OUTCOME_WORDS = {
    FOUND: "it was looked at and holds something for what was asked",
    NOTHING_THERE: "it was looked at and holds nothing for what was asked",
    NOT_LOOKED: "it is known of and was not looked at",
    COULD_NOT_LOOK: "the step that would have looked at it failed",
}

# One way of working, where a parent can choose between ways: what it was, how it came out, and what it holds:
# the found thing itself when something was found, what the failure said when it could not look.
ENTRY = ("what", "outcome", "holds")
