"""One GPAL run: the root Episode is handed the task statement and works until its own stop rule ends it.

A run is kept in its own directory: the record it can be continued from, the
log, the working files of every Episode, the wrapped terminal and file tools'
own files and the result. Running the task again on a directory that already holds its record
continues that run; a run whose root has reported is left as it is.

This module is GPAL's one surface: a conversation with a human acts on
Episodes only through it, the runner's record calls (``send_to_run``,
``RecordTail``) and the library's version tree, and never imports GPAL's
private support. Besides a run of a task it offers the designing Episode
with a human in the root's seat (``design_folder``): the human's words are
what the root would send it, and its report goes to the human. And it offers
the checks, prebuilt tests and graders the designing Episode makes on a
version of a folder, made on a version the human names and attached to it as
its evidence (``version_tested``), so a version a human made is judged as the
designing Episode's own are.
"""

from __future__ import annotations

import inspect
import json
from pathlib import Path
from typing import Any, Callable, Mapping, Sequence

# The runner's own reader of a record and its own way of holding the root, so a record and a root folder
# are looked at here exactly as starting and continuing look at them.
from episode_runtime.folder_runner import RECORD, as_loaded, continue_tree, recorded_runs, run_tree, supplying
from llm_call_library import ModelTransport
from episode_runtime.episode_folder import EpisodeFolder, EpisodeFolderError, content_hash, loaded
from episode_runtime.episode_folder_run import RecordedRun

from . import config

ROOT_FOLDER = Path(__file__).resolve().parent / "episodic_workflow" / "root"
DESIGN_FOLDER = ROOT_FOLDER / "design_child"
# Under the run's directory: where the wrapped terminal and file tools keep their own files, and the root its outputs.
STATE = "state"
RESULT = "result.json"
# Under the run's directory: where a version is checked out to be tested, apart from the folder it is a version of,
# which a human may have open.
TESTED = "tested"

# The designing Episode's message when a human is in its parent's seat. The human's own words are "settle", "needs"
# and "known" under "given", as they wrote them; these frame them, as the root's code frames its own.
DESIGN_SETTLE = "Write the Episode folder '{name}' in {directory} so that it settles: {settle}"
DESIGN_FOR = (
    "A human is in your parent's seat. They read your report once, when your own stop rule has ended your run: the "
    "name of the folder, whether it is ready to run, and the share of each level of the tests. From it they choose "
    "what to do next: run the folder, write to you again, or change the folder themselves. A change of theirs is a "
    "version of the folder made by the human, judged by the same checks, tests and graders as yours, and you find "
    "it in the tree of versions at your next run."
)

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
    terminal: Mapping[str, Any],
    out_dir: str | Path,
    settings: Mapping[str, Any],
) -> dict[str, Any]:
    """What the run is supplied: the model transport, the run's terminal (its backend and working folder), where the
    wrapped terminal and file tools keep their own files, and the run-wide settings."""

    return {
        "model_transport": transport,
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
    terminal: Mapping[str, Any],
    out_dir: str | Path,
    settings: Mapping[str, Any] | None = None,
    root: EpisodeFolder | str | Path | None = None,
) -> dict[str, Any]:
    """Run ``task`` to its end and return the root's result, also written to ``result.json`` in ``out_dir``.

    ``transport`` carries every ``ask_model``, and ``terminal`` is the run's
    terminal, where a single command and a file tool act. The record, the log,
    the working files of every Episode and the wrapped tools' own files are all
    under ``out_dir``.

    When ``out_dir`` already holds the record of a run of ``task``, that run
    is continued with what is supplied now, and no finished go is made again;
    a run whose root had reported is given back as its record holds it, nothing
    runs, and its ``result.json`` is written only if it is missing. ``root`` is
    the root Episode's folder, ``ROOT_FOLDER`` when None. What ``run_to_continue``
    refuses is refused before anything runs or is written.
    """

    root = ROOT_FOLDER if root is None else root
    held = run_to_continue(task, out_dir, root)
    message = root_message(task, root) if held is None else None
    return await _to_its_end(root, message, out_dir, _supplies(transport, terminal, out_dir, settings))


def _supplies(
    transport: ModelTransport, terminal: Mapping[str, Any], out_dir: str | Path, settings: Mapping[str, Any] | None
) -> dict[str, Any]:
    chosen = config.settings_from({}) if settings is None else settings
    return supplies_for(transport=transport, terminal=terminal, out_dir=Path(out_dir), settings=chosen)


async def _to_its_end(
    root: EpisodeFolder | str | Path, message: Mapping[str, Any] | None, out_dir: str | Path, supplies: Mapping[str, Any]
) -> dict[str, Any]:
    """Start the tree at ``root`` on ``message``, or continue the one recorded in ``out_dir`` when ``message`` is
    None, to the root's own stop; the result is written to ``result.json`` when it is missing."""

    out = Path(out_dir)
    if message is not None:
        out.mkdir(parents=True, exist_ok=True)
        result = await run_tree(root, message, record_dir=out, supplies=supplies)
    else:
        result = await continue_tree(root, record_dir=out, supplies=supplies)
    written = out / RESULT
    if not written.is_file():
        written.write_text(json.dumps(result, indent=1, ensure_ascii=False, default=repr) + "\n", encoding="utf-8")
    return result


# -- the designing Episode, a human in the root's seat --------------------------------------------------------------


def design_message(
    folder: str | Path,
    settle: str,
    needs: Sequence[Mapping[str, Any]],
    known: str,
    pieces: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """The message the designing Episode is started with on ``folder`` when a human is its parent.

    ``settle``, ``needs`` (each ``{"name", "what", "for"}``) and ``known`` are
    the human's own words, given as they wrote them; ``pieces`` holds any other
    piece the designing Episode accepts (measures, situation, what a run is to
    be passed in, ...). Code fills in the directory and the name of ``folder``,
    as the root's code does, and asks for every piece the designing Episode
    offers.
    """

    folder = Path(folder).resolve()
    given = {**dict(pieces or {}), "settle": settle, "needs": [dict(need) for need in needs], "known": known}
    given |= {"directory": str(folder.parent), "name": folder.name}
    with loaded(DESIGN_FOLDER) as design:
        offers = design.parts["final_to_parent"].OFFERS
    return {
        "settle": DESIGN_SETTLE.format(name=folder.name, directory=folder.parent, settle=settle),
        "for": DESIGN_FOR,
        "asked": list(offers),
        "given": given,
    }


def design_to_continue(message: Mapping[str, Any], out_dir: str | Path) -> dict[str, Any] | None:
    """What a design on ``message`` in ``out_dir`` takes up: None when it starts a new run of the designing Episode,
    otherwise ``{"message", "ended"}`` of the recorded run on the same message that it continues. Nothing is written.

    A record of another tree or of another message is refused with
    ``config.ConfigError``: new words to a design that has ended start a new
    run directory, and words to one going on are sent to it with
    ``episode_runtime.folder_runner.send_to_run``. A damaged record, and a designing
    Episode whose files have changed since its record began, are refused with
    ``EpisodeFolderError``.
    """

    recorded = _root_run(out_dir)
    if recorded is None:
        return None
    if recorded.path != DESIGN_FOLDER.name or recorded.message != json.loads(json.dumps(message)):
        raise config.ConfigError(
            f"{out_dir} holds the record of another run; send words to a design going on with send_to_run, or name "
            "another directory for a new design"
        )
    ended = recorded.reported is not None
    if not ended:
        with as_loaded(DESIGN_FOLDER) as folder:
            if recorded.folder != content_hash(folder.path):
                raise EpisodeFolderError(
                    [
                        f"The files of the designing Episode {folder.path} have changed since the run recorded in "
                        f"{Path(out_dir) / RECORD} began. A changed Episode is a new Episode: start a new run directory."
                    ]
                )
    return {"message": recorded.message, "ended": ended}


async def design_folder(
    message: Mapping[str, Any],
    *,
    transport: ModelTransport,
    terminal: Mapping[str, Any],
    out_dir: str | Path,
    settings: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Run the designing Episode on ``message`` (``design_message``) to its own stop, with the human in the root's
    seat, and return its result, also written to ``result.json`` in ``out_dir``.

    The designing Episode is the root of its own tree here, so its record path
    is ``DESIGN_FOLDER.name``; the real goes it commissions of the folder it
    designs are its children, recorded in the same record. A run of the same
    message cut off in ``out_dir`` is continued; one that has reported is given
    back as its record holds it. What ``design_to_continue`` refuses is
    refused before anything runs.
    """

    held = design_to_continue(message, out_dir)
    supplies = _supplies(transport, terminal, out_dir, settings)
    return await _to_its_end(DESIGN_FOLDER, message if held is None else None, out_dir, supplies)


# -- testing a version and attaching what was found ---------------------------------------------------------------


def _awaited(tool: Callable[..., Any]) -> Callable[..., Any]:
    """``tool`` called as a go calls it, awaited whether it is a plain function or an async one."""

    async def call(*args: Any, **kwargs: Any) -> Any:
        returned = tool(*args, **kwargs)
        return await returned if inspect.isawaitable(returned) else returned

    return call


async def version_tested(
    folder: str | Path,
    number: int,
    message: Mapping[str, Any],
    *,
    transport: ModelTransport,
    terminal: Mapping[str, Any],
    out_dir: str | Path,
    settings: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Make on version ``number`` of ``folder``'s tree what the designing Episode makes on a version after a change,
    and attach what was found to that version as its evidence, in the form the designing Episode attaches its own.

    ``message`` is the designing Episode's message for the folder
    (``design_message``): what the folder is to settle and what is needed back,
    which the checks, tests and graders judge it against. Made are the checks
    that need no made-up inputs, every prebuilt static and scripted test, and
    every element's grader. The version is checked out apart, under
    ``out_dir``, so the folder itself is left as it is. Returns ``{"version",
    "evidence", "scoring", "attached"}``: the evidence attached, the scoring
    sheet the designing Episode's credit would read of it, and whether the
    evidence was new. Raises LookupError when the tree holds no such version.
    """

    # Imported only now: the checks reach the wrapped tools, which read their home as they load (see __main__).
    from episode_runtime.version_tree import attach, check_out
    from gpal.episodic_workflow.episode_support.folder_tests import tests_after_change
    from gpal.episodic_workflow.root.design_child import episode as design_episode
    from gpal.episodic_workflow.root.design_child import task as design_task
    from gpal.episodic_workflow.root.design_child.messages.internal_summary import contents
    from gpal.episodic_workflow.root.design_child.messages.msg_to_child import request_of
    from gpal.episodic_workflow.root.design_child.messages.read_from_parent import read_from_parent
    from gpal.episodic_workflow.root.design_child.versions import judged_evidence

    folder = Path(folder).resolve()
    place = Path(out_dir).resolve() / TESTED / str(number) / folder.name
    check_out(folder, number, into=place)
    given = read_from_parent(json.loads(json.dumps(message)))
    tools = {name: _awaited(tool) for name, tool in design_episode.TOOLS.items()}
    with supplying(_supplies(transport, terminal, out_dir, settings)):
        checks = await design_task._checked(tools, place, given, None)
        tests = await tests_after_change(str(place), request_of(given), None, None)
        judged = await design_task._judged(tools, contents(place), given, checks, {}, None, tests["levels"])
    evidence = judged_evidence({"tests": tests, "checks": checks, "sheets": judged["sheets"]}, None)
    attached = attach(folder, number, evidence)
    return {"version": number, "evidence": evidence, "scoring": judged["scoring"], "attached": attached}
