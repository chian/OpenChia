"""Lifecycle hook seam, kept for the callers that still announce lifecycle events.

OpenChia loads no plugins and runs no observers: what happens in a run is in that run's
record, written by the runner. So every hook is answered by nobody, and announcing one
loads nothing.
"""

from __future__ import annotations

from typing import Any, List


def invoke_hook(hook_name: str, **kwargs: Any) -> List[Any]:
    """No consumer answers a hook, so there are no results."""
    return []


async def ainvoke_hook(hook_name: str, **kwargs: Any) -> List[Any]:
    """:func:`invoke_hook` for callers on an event loop."""
    return []


def has_hook(hook_name: str) -> bool:
    """No hook has a consumer."""
    return False


def finalize_session(**kwargs: Any) -> List[Any]:
    """A session ends with nothing to notify."""
    return []
