"""The time now, read through an Episode's tools so the reading is a recorded call.

An Episode whose choices weigh how much time is left binds ``now`` in its
``TOOLS`` and calls it through ``tools``. The call and what it returned are
then in the record like any other tool call, so a go made again after a cut is
answered with the reading the cut attempt had, and the go sees the same time it
saw then.
"""

from __future__ import annotations

import time


def now() -> float:
    """Seconds since the epoch."""

    return time.time()
