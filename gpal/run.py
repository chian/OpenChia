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

from episode_runtime.folder_runner import RECORD, continue_tree, run_tree
from llm_call_library import ModelTransport
from method_loop.episode_folder import EpisodeFolder, load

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

    folder = root if isinstance(root, EpisodeFolder) else load(root)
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


def recorded_run(out_dir: str | Path) -> dict[str, Any] | None:
    """The run recorded in ``out_dir``: ``{"task", "ended"}``, its task statement and whether its root has
    reported; None when ``out_dir`` holds no record.

    A record that holds no run of a root is refused with ``config.ConfigError``.
    """

    record = Path(out_dir) / RECORD
    if not record.is_file() or not record.stat().st_size:
        return None
    root_run, task, ended = None, None, False
    for line in record.read_text(encoding="utf-8").splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            break  # the last line, cut short when the process ended while writing it
        if root_run is None:
            if event.get("event") == "message" and event.get("parent_run") is None:
                root_run, task = event["run"], event["message"]["given"]["task"]
        elif event.get("run") == root_run and event.get("event") == "report":
            ended = True
    if root_run is None:
        raise config.ConfigError(f"{record} holds no run of a root Episode to continue; name another directory for the run")
    return {"task": task, "ended": ended}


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
    the root Episode's folder, ``ROOT_FOLDER`` when None. An empty task statement,
    or a record of another task, is refused with ``config.ConfigError`` before
    anything runs.
    """

    if not task.strip():
        raise config.ConfigError("the task statement is empty")
    root = ROOT_FOLDER if root is None else root
    out = Path(out_dir)
    supplies = supplies_for(
        transport=transport,
        model=model,
        terminal=terminal,
        out_dir=out,
        settings=config.settings_from({}) if settings is None else settings,
    )
    held = recorded_run(out)
    if held is None:
        out.mkdir(parents=True, exist_ok=True)
        result = await run_tree(root, root_message(task, root), record_dir=out, supplies=supplies)
    elif held["task"] != task:
        raise config.ConfigError(
            f"{out} holds the record of a run of another task statement; continue it with its own task file, "
            "or name another directory for this task"
        )
    else:
        result = await continue_tree(root, record_dir=out, supplies=supplies)
    written = out / RESULT
    if not written.is_file():
        written.write_text(json.dumps(result, indent=1, ensure_ascii=False, default=repr) + "\n", encoding="utf-8")
    return result
