"""Identity and liveness of a process on this host, by PID.

A ``(pid, start time)`` pair names one process: the kernel recycles PID numbers, so a
stored PID whose start time no longer matches is another process. The terminal tool's
process registry uses both to decide whether a process it started is still its own.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Optional


def get_process_start_time(pid: int) -> Optional[int]:
    """A stable start-time fingerprint for ``pid``, or None when it cannot be read.

    Linux: field 22 of ``/proc/<pid>/stat`` (clock ticks since boot). Without ``/proc``
    (macOS, Windows): ``psutil`` creation time in centiseconds, so repeated reads of one
    process compare equal. Only same-host, same-source equality is ever compared, so the
    differing units are irrelevant.
    """
    try:
        return int(Path(f"/proc/{pid}/stat").read_text(encoding="utf-8").split()[21])  # windows-footgun: ok (/proc is BOM-free)
    except (IndexError, ValueError, OSError):
        pass
    try:
        import psutil

        return int(round(psutil.Process(pid).create_time() * 100))
    except Exception:
        return None


def pid_exists(pid: int) -> bool:
    """Whether ``pid`` names a live process, without signalling it.

    ``os.kill(pid, 0)`` is not a probe on Windows (it sends CTRL_C_EVENT to the console
    group, bpo-14484), so psutil answers. A zombie still sits in the process table but is
    dead, so it reports False; the status read is skipped on Windows, which has none.
    """
    import psutil

    pid = int(pid)
    if os.name != "nt":
        try:
            if psutil.Process(pid).status() == psutil.STATUS_ZOMBIE:
                return False
        except psutil.NoSuchProcess:
            return False
        except Exception:
            pass
    return bool(psutil.pid_exists(pid))
