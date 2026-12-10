"""The commission that makes one real go of a new version of the folder being designed.

A real go is one go: the runner ends a run given a time between its goes once
that time has passed, and always makes the first go, so the commission gives it
``REAL_GO_SECONDS``, the least time above 0. A second was not one go when the
first took less than a second. The message the run is sent is made by
``messages.msg_to_child.request_of``, the same for a real go, a try and the
scripted goes.
"""

from __future__ import annotations

from typing import Any

__all__ = ["REAL_GO_SECONDS", "real_go_commission"]

# The time a real go is given: above 0, as the runner requires, and below any go, so exactly the first go is made.
REAL_GO_SECONDS = 0.001


def real_go_commission(name: str) -> dict[str, Any]:
    """The commission entry that makes one real go of the child Episode ``name``; the request is empty, since
    ``msg_to_child`` makes the message from what the design was given."""

    return {"child": name, "request": {}, "seconds": REAL_GO_SECONDS}
