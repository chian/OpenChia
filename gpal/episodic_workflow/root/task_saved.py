"""Where the root keeps, whole, what its view shows only in part: every carried-out command's output and every report.

The root is shown the latest outputs, each long one cut, and every older go as
one line. What it may want again later is not shown again: it is kept as a
file, and the root's own commands read any part of it (grep, sed -n, tail). So
history in the view is positions, where each thing is and how long it is, and
only what the next choice needs.

The files are in the run's state folder (the run's "state_dir", under the
directory the run's record is kept in), in SAVED: the output of the command of
go n as ``go_<n>_output.txt``, and the report of a run of a built Episode that
go n commissioned as ``go_<n>_<episode>_report.json``. Behind a benchmark's
wall the record's directory is bound at its own path, writable, beside the
working folder the commands run in, so a command there reads these files by the
path the view gives. A go made again after a cut writes the same file with the
same text. Nothing is kept anywhere else.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping, Sequence

from method_loop.episode_folder_run import supplied

from .messages.msg_to_child import OWN_CHILDREN

SAVED = "saved"


def saved_folder() -> Path:
    """The folder the run keeps the root's outputs and reports in."""

    return Path(supplied("state_dir")) / SAVED


def output_place(folder: Path, go: int) -> Path:
    return folder / f"go_{go}_output.txt"


def report_place(folder: Path, go: int, episode: str) -> Path:
    return folder / f"go_{go}_{episode}_report.json"


def save_output(folder: Path, go: int, output: str) -> dict[str, Any]:
    """The whole output of the command of go ``go``, kept; where it is and how many characters it has."""

    place = output_place(folder, go)
    place.parent.mkdir(parents=True, exist_ok=True)
    place.write_text(output, encoding="utf-8")
    return {"path": str(place), "chars": len(output)}


def report_text(taken: Mapping[str, Any]) -> str:
    """A report as it is kept: its three parts, as JSON."""

    return json.dumps({part: taken[part] for part in ("found", "not_settled", "needs")}, ensure_ascii=False, indent=1)


def save_reports(folder: Path, outcomes: Sequence[Mapping[str, Any]]) -> None:
    """Every report of a run of a built Episode that the goes so far brought and that is not kept yet, kept whole."""

    for number, outcome in enumerate(outcomes, start=1):
        for entry in outcome.get("commissioned", ()):
            if entry["child"] in OWN_CHILDREN or "taken" not in entry:
                continue
            place = report_place(folder, number, entry["child"])
            if not place.is_file():
                place.parent.mkdir(parents=True, exist_ok=True)
                place.write_text(report_text(entry["taken"]), encoding="utf-8")
