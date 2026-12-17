"""The one block of tips the ``openchia`` interface shows: how a human works with Episodes here."""

from __future__ import annotations

import random

TIPS = (
    "Type plain words with nothing open and they are the task of a new GPAL run.",
    "/open <folder>, then plain words go to the designing Episode working on that folder.",
    "While an Episode is at work, plain words are a message from its parent, shown to it at its next go.",
    "A turn closes only when the Episode's own stop rule ends it; closing the interface never stops a run.",
    '/edit task, then /save "what changed": your edit becomes a version by the human, and nothing is lost.',
    "/versions and /diff 3 5 show how a folder came to be; /use 3 goes back to an earlier version.",
    "/test attaches checks, tests and graders to the current version, the same as the designer's own.",
    "/library lists the shelves a designer copies from; /copy brings an entry into the open folder.",
    "/watch <dir> follows a run started anywhere; /continue <dir> takes up one that was cut off.",
    "F2 opens the panes: the Episode tree, each folder's versions, and the record.",
)


def random_tip() -> str:
    return random.choice(TIPS)
