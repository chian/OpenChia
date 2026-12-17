"""Carry a Kanban worker's write fence across a process spawn.

A process started from inside a Hermes Kanban worker (``HERMES_KANBAN_TASK`` set) or from one
of its descendants (the marker set) must not act as that worker: its children lose the worker
identity and keep the fence marker, so a later exec cannot promote itself to the worker. Nothing
in OpenChia sets either variable; this only keeps the fence when OpenChia itself is started from
such a process. In-process delegation does not exist here, so only the environment is read.
"""

from __future__ import annotations

import os
from typing import Mapping

DELEGATED_CHILD_ENV_MARKER = "HERMES_DELEGATED_CHILD_CONTEXT"

KANBAN_ENV_KEYS: tuple[str, ...] = (
    "HERMES_KANBAN_TASK", "HERMES_KANBAN_RUN_ID", "HERMES_KANBAN_CLAIM_LOCK",
    "HERMES_KANBAN_GOAL_MODE", "HERMES_KANBAN_GOAL_MAX_TURNS",
)


def delegated_child_subprocess_env(env: Mapping[str, str]) -> dict[str, str]:
    """``env`` as a dict, with Kanban worker identity removed and the fence marker kept when
    this process or ``env`` belongs to a worker's lineage. Location and credentials are
    untouched; callers keep their own secret policy. An inherited marker naming a fenced board
    root is kept as it is; otherwise the marker is ``"1"`` (fence every board)."""
    in_lineage = (os.environ.get(DELEGATED_CHILD_ENV_MARKER) or os.environ.get("HERMES_KANBAN_TASK")
                  or env.get("HERMES_KANBAN_TASK") or env.get(DELEGATED_CHILD_ENV_MARKER))
    if not in_lineage:
        return dict(env)
    cleaned = {k: v for k, v in env.items() if k not in KANBAN_ENV_KEYS}
    inherited = str(env.get(DELEGATED_CHILD_ENV_MARKER) or os.environ.get(DELEGATED_CHILD_ENV_MARKER) or "")
    cleaned[DELEGATED_CHILD_ENV_MARKER] = inherited or "1"
    return cleaned
