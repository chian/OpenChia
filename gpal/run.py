"""One GPAL run: the root Episode is handed the task statement and works until its own stop rule ends it.

A run is kept in its own directory: the record it can be continued from, the
log, the working files of every Episode, the agent loop's own files and the
result. Running the task again on a directory that already holds its record
continues that run; a run whose root has reported is left as it is.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

# The runner's own reader of a record and its own way of holding the root, so a record and a root folder
# are looked at here exactly as starting and continuing look at them.
from episode_runtime.folder_runner import RECORD, as_loaded, continue_tree, recorded_runs, run_tree
from llm_call_library import ModelTransport
from method_loop.episode_folder import EpisodeFolder, EpisodeFolderError, content_hash, loaded
from method_loop.episode_folder_run import RecordedRun

from . import config

ROOT_FOLDER = Path(__file__).resolve().parent / "episodic_workflow" / "root"
# Under the run's directory: where the agent loop of every sitting keeps its own files.
STATE = "state"
RESULT = "result.json"

SETTLE = "What the task statement asks to be produced and reported, done in the run's working folder as well as it can be."
FOR = (
    "This is the whole run. Your report is the run's result, kept as it is; there is no human to ask and "
    "nothing is commissioned after it."
)


def root_message(task: str, root: EpisodeFolder | str | Path = ROOT_FOLDER) -> dict[str, Any]:
    """The message the root is started with: the task statement, asking for everything the root offers."""

    if isinstance(root, EpisodeFolder):
        offers = root.parts["final_to_parent"].OFFERS
    else:
        with loaded(root) as folder:
            offers = folder.parts["final_to_parent"].OFFERS
    return {"settle": SETTLE, "for": FOR, "asked": list(offers), "given": {"task": task}}


def supplies_for(
    *,
    transport: ModelTransport,
    model: Mapping[str, Any],
    terminal: Mapping[str, Any],
    out_dir: str | Path,
    settings: Mapping[str, Any],
) -> dict[str, Any]:
    """What the run is supplied: the model transport, the sitting's model connection, the run's terminal (its
    backend and working folder), where the agent loop keeps its own files, and the run-wide settings."""

    return {
        "model_transport": transport,
        "model": model,
        "terminal": dict(terminal),
        "state_dir": str(Path(out_dir).resolve() / STATE),
        "settings": dict(settings),
    }


def _root_run(out_dir: str | Path) -> RecordedRun | None:
    """The run of the root the record in ``out_dir`` holds; None when ``out_dir`` holds no record.

    The record is read by the runner's own reader, so a record that could not be
    continued is refused here as continuing would refuse it: a damaged line
    raises ``EpisodeFolderError``. A record that holds no run of a root is refused
    with ``config.ConfigError``.
    """

    record = Path(out_dir) / RECORD
    if not record.is_file() or not record.stat().st_size:
        return None
    root = next((run for run in recorded_runs(record) if run.parent_run is None), None)
    if root is None:
        raise config.ConfigError(f"{record} holds no run of a root Episode to continue; name another directory for the run")
    return root


def _held(root: RecordedRun | None) -> dict[str, Any] | None:
    if root is None:
        return None
    return {"task": root.message.get("given", {}).get("task"), "ended": root.reported is not None}


def recorded_run(out_dir: str | Path) -> dict[str, Any] | None:
    """The run recorded in ``out_dir``: ``{"task", "ended"}``, its task statement and whether its root has
    reported; None when ``out_dir`` holds no record. Refuses what ``_root_run`` refuses."""

    return _held(_root_run(out_dir))


def run_to_continue(task: str, out_dir: str | Path, root: EpisodeFolder | str | Path | None = None) -> dict[str, Any] | None:
    """What running ``task`` in ``out_dir`` takes up: None when it starts a new run, otherwise the recorded run
    of the same task (``recorded_run``) that it continues. Nothing is written.

    An empty task statement, a record of another task and a record that holds no
    run of a root are refused with ``config.ConfigError``; a damaged record, a
    root folder that does not load and, for a run that is to go on, a root folder
    whose files have changed since its record began, with ``EpisodeFolderError``.
    ``root`` is the root Episode's folder, ``ROOT_FOLDER`` when None.
    """

    if not task.strip():
        raise config.ConfigError("the task statement is empty")
    recorded = _root_run(out_dir)
    held = _held(recorded)
    if held is not None and held["task"] != task:
        raise config.ConfigError(
            f"{out_dir} holds the record of a run of another task statement; continue it with its own task file, "
            "or name another directory for this task"
        )
    if held is not None and held["ended"]:
        return held  # nothing runs: the report is given back as the record holds it, whatever the root is now
    # The root is looked at now, as starting or continuing would look at it, so a start refused for its root
    # is refused before anything is made.
    with as_loaded(ROOT_FOLDER if root is None else root) as folder:
        if recorded is not None and recorded.folder != content_hash(folder.path):
            raise EpisodeFolderError(
                [
                    f"The files of the root Episode {folder.path} have changed since the run recorded in "
                    f"{Path(out_dir) / RECORD} began. A changed Episode is a new Episode with a fresh record: "
                    "start a new run directory."
                ]
            )
    return held


async def run_task(
    task: str,
    *,
    transport: ModelTransport,
    model: Mapping[str, Any],
    terminal: Mapping[str, Any],
    out_dir: str | Path,
    settings: Mapping[str, Any] | None = None,
    root: EpisodeFolder | str | Path | None = None,
) -> dict[str, Any]:
    """Run ``task`` to its end and return the root's result, also written to ``result.json`` in ``out_dir``.

    ``transport`` carries every ``ask_model``; ``model`` is the connection a
    sitting's agent loop uses, and ``terminal`` is the run's terminal, where a
    sitting's tools and a single command act. The record, the log, the working
    files of every Episode and the agent loop's own files are all under
    ``out_dir``.

    When ``out_dir`` already holds the record of a run of ``task``, that run
    is continued with what is supplied now, and no finished go is made again;
    a run whose root had reported is given back as its record holds it, nothing
    runs, and its ``result.json`` is written only if it is missing. ``root`` is
    the root Episode's folder, ``ROOT_FOLDER`` when None. What ``run_to_continue``
    refuses is refused before anything runs or is written.
    """

    root = ROOT_FOLDER if root is None else root
    held = run_to_continue(task, out_dir, root)
    out = Path(out_dir)
    supplies = supplies_for(
        transport=transport,
        model=model,
        terminal=terminal,
        out_dir=out,
        settings=config.settings_from({}) if settings is None else settings,
    )
    if held is None:
        message = root_message(task, root)
        out.mkdir(parents=True, exist_ok=True)
        result = await run_tree(root, message, record_dir=out, supplies=supplies)
    else:
        result = await continue_tree(root, record_dir=out, supplies=supplies)
    written = out / RESULT
    if not written.is_file():
        written.write_text(json.dumps(result, indent=1, ensure_ascii=False, default=repr) + "\n", encoding="utf-8")
    return result
