"""What the refining Episode is given by its parent, in the one message that commissions it.

The message says where the tuned Episode's last run is kept (the record file
and the run's id), and never holds the run: this Episode reads its goes from
the record itself, once, here.

Besides the pieces given, it reads, once, what its model must see of the
Episode it tunes: the FORMULA and SETTINGS of that Episode's yield estimator and
the text of its yield_estimator.py, cut to its first and last parts when long.
SETTINGS is read from the file's own code, so a settings file this Episode
writes later does not change it. A folder that does not load is no error here:
its problems are kept, so a try does nothing and a test run reports it broken.
"""

from __future__ import annotations

import copy
from pathlib import Path

from gpal.episodic_workflow.episode_support.settings_replay import EVEN, recorded_run
from method_loop.episode_folder import EpisodeFolderError, loaded

ACCEPTS = {
    "episode": "The name of the built Episode whose stop rule is to be tuned.",
    "folder": "The absolute path of that Episode's folder.",
    "message": (
        "The message a run of that Episode is sent, whole ({settle, for, asked, given}): what the root sent its last "
        "run, or would send its first. A test run is sent it unchanged."
    ),
    "run": (
        'Optional: where its last ended run is kept, {"record": the path of the record file, "run": that run\'s id}. '
        "This Episode reads that run's goes from there itself, once; the message never holds them. Left out when it "
        "has never run."
    ),
    "refine_for": (
        'Optional: what the tuning weighs, {"kept": weight, "time_saved": weight}: the credit a run keeps against the '
        "time it saves. Even weights when left out."
    ),
    "why": "Optional: the parent's own words on why it is to be tuned.",
}

REQUIRED = ("episode", "folder", "message")

# The parts of a go of a run that are kept: what fit is given, with the time, fit and stop the runner recorded
# around it. Its calls are left out; no stop rule reads them.
GO_PARTS = ("go", "credit_before", "credit_after", "seconds", "fit", "stop", "outcome")
# Where what was given holds why the run it was pointed to could not be read.
RUN_UNREAD = "run_unread"
# The most of the tuned Episode's yield_estimator.py shown, as its first and last parts.
ESTIMATOR_SHOWN = 6000


def kept_go(go: dict) -> dict:
    """One go of a run as this Episode keeps it."""

    return {part: copy.deepcopy(go.get(part)) for part in GO_PARTS}


def _cut(text: str) -> str:
    if len(text) <= ESTIMATOR_SHOWN:
        return text
    half = ESTIMATOR_SHOWN // 2
    return f"{text[:half]}\n[... {len(text) - 2 * half} characters left out ...]\n{text[-half:]}"


def tuned_estimator(folder: Path) -> dict:
    """The tuned Episode's FORMULA and SETTINGS as its code holds them and the text of its yield_estimator.py, or,
    when the folder does not load, its problems."""

    file = folder / "yield_estimator.py"
    text = _cut(file.read_text(encoding="utf-8")) if file.is_file() else ""
    try:
        with loaded(folder) as episode:
            estimator = episode.parts["yield_estimator"]
            return {"formula": estimator.FORMULA, "settings": copy.deepcopy(estimator.SETTINGS), "text": text, "problems": []}
    except EpisodeFolderError as error:
        return {"formula": None, "settings": None, "text": text, "problems": list(error.problems)}


def read_from_parent(message):
    """The pieces given, with the run read from where the message says it is kept and kept go by go as ``kept_go``
    keeps it (left out when it holds no go; when it could not be read, what the failure said stands under
    RUN_UNREAD), the weights of ``refine_for`` with even ones where none is named, and, under "child", what
    ``tuned_estimator`` reads."""

    given = message["given"]
    read = {
        "episode": str(given["episode"]),
        "folder": str(given["folder"]),
        "message": copy.deepcopy(given["message"]),
    }
    run = given.get("run")
    if isinstance(run, dict):
        try:
            recorded = recorded_run(str(run.get("record")), str(run.get("run")))
        except (OSError, LookupError, ValueError) as failure:
            # A record that cannot be read is no reason to fail: the report says it could not look, with these words.
            read[RUN_UNREAD] = f"{type(failure).__name__}: {failure}"
        else:
            if recorded["goes"]:
                read["run"] = {"settings": recorded["settings"], "goes": [kept_go(go) for go in recorded["goes"]]}
    weights = given.get("refine_for") or {}
    read["refine_for"] = {name: float(weights.get(name, even)) for name, even in EVEN.items()}
    if str(given.get("why") or "").strip():
        read["why"] = str(given["why"]).strip()
    read["child"] = tuned_estimator(Path(read["folder"]))
    return read
