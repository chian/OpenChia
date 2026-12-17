"""Closing the interface: the record is no longer followed, and every run goes on in its own process.

A run is never stopped from here. Its process was started in a session of its
own, so neither closing the interface nor the terminal's hang-up reaches it;
``/watch`` or ``/resume`` follows it again later.
"""

from __future__ import annotations

import sys


def run_cleanup(cli) -> None:
    following = cli._stop_follow()
    if following:
        cli._follower.join(timeout=2)
    if cli.process is not None and cli.process.poll() is None:
        print(f"the run in {cli.run_dir} goes on (process {cli.process.pid}); /watch {cli.run_dir} follows it again")
    sys.stdout.flush()
