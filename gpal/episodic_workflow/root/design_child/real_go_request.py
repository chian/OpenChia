"""The commission that makes the real go of a new version of the folder being designed.

A real go is a whole run of the built folder with no bound: its commission
carries neither ``"seconds"`` nor ``"goes"``, so the runner runs it until the
folder's own stop rule ends it, and how long that is is set by that rule's
parameters (its ``SETTINGS``, which the folder's
``yield_estimator_settings.json`` may replace). Only a try carries a bound,
the failsafe the designing Episode sets in its choice. The message the run is sent is
made by ``messages.msg_to_child.request_of``, the same for a real go, a try and
the scripted goes.
"""

from __future__ import annotations

from typing import Any

__all__ = ["real_go_commission"]


def real_go_commission(name: str) -> dict[str, Any]:
    """The commission entry that makes the real go of the child Episode ``name``; the request is empty, since
    ``msg_to_child`` makes the message from what the design was given."""

    return {"child": name, "request": {}}
