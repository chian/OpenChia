"""Where the root keeps, whole, what its view shows only in part: every carried-out command's output.

The root is shown what the latest try of each thing it tried printed, while
those outputs fit a size, each long one cut, and one line for each thing tried.
What it may want again later and is no longer shown is kept as a file, named in
that line, and the root's own commands read any part of it (grep, sed -n,
tail).

The files are in the run's state folder (the run's "state_dir", under the
directory the run's record is kept in), in SAVED: the output of the command of
go n as ``go_<n>_output.txt``. Behind a benchmark's wall the record's directory
is bound at its own path, writable, beside the working folder the commands run
in, so a command there reads these files by the path the view gives. A go made
again after a cut writes the same file with the same text. Nothing is kept
anywhere else. A built Episode's report is not kept here: its asked pieces are
shown whole in the view, and the root has no need to search one.

The seconds each of the root's goes took, as the runner measured them (the runs
of the children it commissioned included, no pause of a run cut off and
continued), are read back from the run's record by ``go_seconds``: the runner
hands them to the stop rule, and the view reads them so that what it shows of
the stop is the stop rule's own fit.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from episode_runtime.folder_runner import RECORD, recorded_runs
from episode_runtime.episode_folder_run import supplied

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


def go_seconds() -> dict[int, float]:
    """The seconds each go of the root's run took, by go number (the first go is 1), as the run's record holds them;
    {} when there is no record yet. The root's run is the one of the record with no parent."""

    place = record_place()
    if not place.is_file():
        return {}
    root = next((run for run in recorded_runs(place) if run.parent_run is None), None)
    if root is None:
        return {}
    return {go["go"]: go["seconds"] for go in root.goes if go.get("seconds") is not None}
