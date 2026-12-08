"""Where the root keeps, whole, what its view shows only in part: every carried-out command's output.

The root is shown the latest outputs, each long one cut, and every older go as
one line. What it may want again later is not shown again: it is kept as a
file, and the root's own commands read any part of it (grep, sed -n, tail). So
history in the view is positions, where each thing is and how long it is, and
only what the next choice needs.

The files are in the run's state folder (the run's "state_dir", under the
directory the run's record is kept in), in SAVED: the output of the command of
go n as ``go_<n>_output.txt``. Behind a benchmark's wall the record's directory
is bound at its own path, writable, beside the working folder the commands run
in, so a command there reads these files by the path the view gives. A go made
again after a cut writes the same file with the same text. Nothing is kept
anywhere else. A built Episode's report is not kept here: its asked pieces are
shown whole in the view, and the root has no need to search one.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from episode_runtime.folder_runner import RECORD
from method_loop.episode_folder_run import supplied

SAVED = "saved"


def record_place() -> Path:
    """The file the run's record is kept in: beside the run's state folder, where the runner writes it."""

    return Path(supplied("state_dir")).parent / RECORD


def saved_folder() -> Path:
    """The folder the run keeps the root's outputs in."""

    return Path(supplied("state_dir")) / SAVED


def output_place(folder: Path, go: int) -> Path:
    return folder / f"go_{go}_output.txt"


def save_output(folder: Path, go: int, output: str) -> dict[str, Any]:
    """The whole output of the command of go ``go``, kept; where it is and how many characters it has."""

    place = output_place(folder, go)
    place.parent.mkdir(parents=True, exist_ok=True)
    place.write_text(output, encoding="utf-8")
    return {"path": str(place), "chars": len(output)}
