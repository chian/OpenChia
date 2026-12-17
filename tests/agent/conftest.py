"""Fast-path fixtures shared across tests/agent/.

Many tests in this directory exercise retry/backoff paths. Production code
uses ``jittered_backoff(base_delay=5.0)`` with a ``while time.time() <
sleep_end`` loop — a single retry test spends 5+ seconds of real wall-clock
time on backoff waits.

Mocking ``jittered_backoff`` to return 0.0 collapses the while-loop
to a no-op (``time.time() < time.time() + 0`` is false immediately),
which handles the most common case without touching ``time.sleep``.

We deliberately DO NOT mock ``time.sleep`` here — some tests use the real
``time.sleep`` for threading coordination or assert that it was called with
specific values.
"""

from __future__ import annotations

import pytest


@pytest.fixture(autouse=True)
def _fast_retry_backoff(request, monkeypatch):
    """Short-circuit retry backoff for all tests in this directory.

    Tests that assert on the real backoff value opt out with
    ``@pytest.mark.real_retry_backoff``.
    """
    if request.node.get_closest_marker("real_retry_backoff"):
        return
    # Retry paths import ``jittered_backoff`` lazily from ``agent.retry_utils``;
    # patch it there so rate-limit / invalid-response / server-error retries
    # don't burn real wall-clock seconds.
    from agent import retry_utils as _retry_utils
    monkeypatch.setattr(_retry_utils, "jittered_backoff", lambda *a, **k: 0.0)
