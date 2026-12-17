"""#85125 Phase 4d — site-local tree-kills delegate to agent.deadline.

Each migrated wrapper keeps its caller-facing contract (signature, all
failures swallowed, ``None`` return) while routing the actual tree
termination through :func:`agent.deadline.kill_process_tree`:

* ``openchia_cli._subprocess_compat.kill_process_tree(proc)`` — also consumed
  by ``agent.shell_hooks`` by name; falls back to
  ``_legacy_kill_process_tree`` when delegation fails.
* ``tools.browser_tool_lifecycle._kill_process_tree(proc)`` — same pattern.
* ``tools.code_execution_tool._kill_process_group(proc, escalate=...)`` —
  SIGTERM tree first, then (escalate) bounded wait + SIGKILL tree.

Plus one real end-to-end probe: a setsid'd grandchild must die through the
compat wrapper (i.e. the psutil descendant sweep in agent.deadline is
actually reached from the delegating call site).
"""

from __future__ import annotations

import subprocess
import sys
import time

import pytest


# ---------------------------------------------------------------------------
# End-to-end: setsid grandchild dies through the compat wrapper
# ---------------------------------------------------------------------------

@pytest.mark.live_system_guard_bypass
@pytest.mark.platforms("posix")  # POSIX session semantics
def test_e2e_setsid_grandchild_killed_via_compat_wrapper(tmp_path):
    """The delegating wrapper must reach descendants that setsid'd out of the
    child's process group — the exact capability the shared primitive adds
    over the old local killpg-only body (scaffold shape lifted from
    tests/agent/test_deadline.py::test_kills_descendant_in_its_own_session).
    """
    pytest.importorskip("psutil")
    import psutil

    from openchia_cli._subprocess_compat import kill_process_tree

    started = tmp_path / "grandchild_started"
    marker = tmp_path / "grandchild_survived"
    grandchild_py = tmp_path / "grandchild.py"
    grandchild_py.write_text(
        "import pathlib, time\n"
        f"pathlib.Path({str(started)!r}).write_text('x')\n"
        "time.sleep(10)\n"
        f"pathlib.Path({str(marker)!r}).write_text('x')\n"
    )
    parent_py = tmp_path / "parent.py"
    parent_py.write_text(
        "import subprocess, sys, time\n"
        f"subprocess.Popen([sys.executable, {str(grandchild_py)!r}], start_new_session=True)\n"
        "time.sleep(10)\n"
    )
    proc = subprocess.Popen([sys.executable, str(parent_py)], start_new_session=True)
    try:
        deadline = time.monotonic() + 10
        while not started.exists() and time.monotonic() < deadline:
            time.sleep(0.05)
        assert started.exists(), "grandchild never spawned — test harness broken"
        # Snapshot the tree BEFORE the kill so we can assert zero survivors.
        descendants = psutil.Process(proc.pid).children(recursive=True)

        kill_process_tree(proc)

        proc.wait(timeout=5)
        gone, alive = psutil.wait_procs(descendants, timeout=5)
        assert not alive, f"survivors after tree kill: {alive}"
        time.sleep(1.0)
        assert not marker.exists()
    finally:
        if proc.poll() is None:
            proc.kill()
