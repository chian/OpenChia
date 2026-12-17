"""What each slash command of the ``openchia`` interface does: one handler per row of ``commands.COMMAND_REGISTRY``.

A handler is called as ``handler(cli, args)``, with ``cli`` the running shell and
``args`` the words after the command. Every handler acts on an Episode: the open
folder and its versions (through ``episode_runtime.version_tree``),
a run and its record (through GPAL and ``episode_runtime.folder_runner``), or the
library. None ends, stops or approves anything an Episode does.
"""

from __future__ import annotations

import shlex
from pathlib import Path
from typing import Any, Callable

from gpal import config as gpal_config
from gpal.run import ROOT_FOLDER, recorded_run
from episode_runtime.episode_folder import EpisodeFolderError
from episode_runtime.folder_runner import RECORD

from openchia_cli.cli_chat_error_copy import turn_failure_text
from openchia_cli.cli_episode_turn_mixin import REPOSITORY, gpal_entry, run_environment
from openchia_cli.commands import help_lines
from openchia_cli.inspector.gpal_record import read_events, runs_of, top_run, version_lines
from openchia_cli.openchia_episode_editor import (
    copy_from_library,
    diff_versions,
    held_version,
    latest_version,
    library_entries,
    library_shelves,
    load_problems,
    open_in_editor,
    part_file,
    parts_present,
    save_human_version,
    use_version,
)
from openchia_cli.tips import TIPS

# What /setup names, and the GPAL setting each one is.
SETTING_NAMES = {
    "model_url": "GPAL_MODEL_URL",
    "model_name": "GPAL_MODEL_NAME",
    "effort": "GPAL_MODEL_EFFORT",
    "token_command": "GPAL_MODEL_TOKEN_COMMAND",
    "working_directory": "GPAL_WORKING_DIRECTORY",
    "terminal": "GPAL_TERMINAL",
}


class CommandError(ValueError):
    """A command that cannot be carried out as typed; its words are shown to the human."""


def _words(args: str) -> list[str]:
    try:
        return shlex.split(args)
    except ValueError as exc:
        raise CommandError(f"cannot read the arguments: {exc}") from exc


def _open_folder(cli) -> Path:
    if cli.folder is None:
        raise CommandError("no folder is open: /open <folder>")
    return cli.folder


def _number(word: str) -> int:
    try:
        return int(word.lstrip("v"))
    except ValueError as exc:
        raise CommandError(f"{word} is not a version number") from exc


def _path(word: str) -> Path:
    return Path(word).expanduser().resolve()


# --- the folder ------------------------------------------------------------------------------------------------------


def open_cmd(cli, args: str) -> None:
    words = _words(args)
    if len(words) != 1:
        raise CommandError("/open <folder>")
    folder = _path(words[0])
    if not folder.is_dir():
        raise CommandError(f"{folder} is not a folder")
    cli.folder = folder
    cli.viewing = held_version(folder) or latest_version(folder)
    cli._say("episode", f"opened {folder}")
    for part, files in parts_present(folder).items():
        cli._say("dim", f"  {part}: {', '.join(files) or '(missing)'}")
    for line in version_lines(folder):
        cli._say("version", f"  {line}")
    for problem in load_problems(folder):
        cli._say("error", f"  does not load: {problem}")
    cli._say("dim", "plain words now go to the designing Episode working on this folder")


def edit_cmd(cli, args: str) -> None:
    folder = _open_folder(cli)
    words = _words(args)
    if len(words) != 1:
        raise CommandError("/edit <part>: goal, task, credit, yield_estimator, settings, messages/<file>, episode")
    try:
        path = part_file(folder, words[0])
    except ValueError as exc:
        raise CommandError(str(exc)) from exc
    cli._run_outside(lambda: open_in_editor(path))
    held = held_version(folder)
    if held is None:
        cli._say("dim", f'{path.name} changed; /save "what changed" keeps it as a version')


def save_cmd(cli, args: str) -> None:
    folder = _open_folder(cli)
    said = " ".join(_words(args))
    if folder == ROOT_FOLDER.resolve() and cli.run_dir is not None:
        held = recorded_run(cli.run_dir)
        if held is not None and not held["ended"]:
            question = turn_failure_text("root_changed") + " Save the root as a new version?"
            if cli._ask_choice(question, {"s": "save", "c": "cancel"}) == "c":
                cli._say("dim", "not saved; the folder keeps your edit")
                return
    try:
        saved = save_human_version(folder, cli.viewing, said)
    except ValueError as exc:
        raise CommandError(str(exc)) from exc
    cli.viewing = saved["version"]
    kind = "new version" if saved["new"] else "the same files as version"
    cli._say("version", f"{kind} {saved['version']} (from {saved['from']}): {saved['changed']}")


def versions_cmd(cli, args: str) -> None:
    folder = _open_folder(cli)
    for line in version_lines(folder):
        mark = "▸ " if cli.viewing is not None and line.startswith(f"v{cli.viewing} ") else "  "
        cli._say("version", mark + line)
    if held_version(folder) is None and cli.viewing is not None:
        cli._say("dim", f"the folder holds changes not saved since version {cli.viewing}")


def diff_cmd(cli, args: str) -> None:
    folder = _open_folder(cli)
    numbers = [_number(word) for word in _words(args)]
    if len(numbers) > 2:
        raise CommandError("/diff [a] [b]")
    a = numbers[0] if numbers else cli.viewing
    b = numbers[1] if len(numbers) == 2 else None
    try:
        lines = diff_versions(folder, a, b)
    except LookupError as exc:
        raise CommandError(str(exc)) from exc
    for line in lines:
        style = "added" if line.startswith("+") else "removed" if line.startswith("-") else "dim"
        cli._say(style, line)


def use_cmd(cli, args: str) -> None:
    folder = _open_folder(cli)
    words = _words(args)
    if len(words) != 1:
        raise CommandError("/use <n>")
    try:
        used = use_version(folder, _number(words[0]), cli.viewing)
    except LookupError as exc:
        raise CommandError(str(exc)) from exc
    if used["kept"] is not None:
        cli._say("version", f"unsaved changes kept first as version {used['kept']['version']}")
    cli.viewing = used["version"]
    cli._say("version", f"the folder now holds version {used['version']} ({len(used['written'])} files written, "
                        f"{len(used['removed'])} taken away)")


def test_cmd(cli, args: str) -> None:
    folder = _open_folder(cli)
    level = args.strip() or None
    test = gpal_entry("gpal.run", "test_version")
    if test is None:
        cli._say("error", turn_failure_text("no_test_entry"))
        found = load_problems(folder)
        cli._say("dim" if not found else "error", "the folder loads" if not found else "\n".join(found))
        return
    if held_version(folder) is None:
        raise CommandError('the folder holds changes not saved; /save "what changed" first, so the results attach to a version')
    for line in test(folder, held_version(folder), level):
        cli._say("dim", str(line))


# --- the Episodes at work --------------------------------------------------------------------------------------------


def design_cmd(cli, args: str) -> None:
    _open_folder(cli)
    if not args.strip():
        raise CommandError("/design <words>: the words are the designing Episode's message")
    cli._start_design(args.strip())


def run_cmd(cli, args: str) -> None:
    words = _words(args)
    if len(words) not in (1, 2):
        raise CommandError("/run <task-file> [dir]")
    task = _path(words[0])
    if not task.is_file():
        raise CommandError(f"{task} is not a file")
    out = _path(words[1]) if len(words) == 2 else None
    if out is not None and not out.is_relative_to(REPOSITORY):
        raise CommandError(f"a run directory must be inside the repository ({REPOSITORY}): run records are kept there")
    cli._start_task_run(task.read_text(encoding="utf-8"), out)


def continue_cmd(cli, args: str) -> None:
    words = _words(args)
    run_dir = _path(words[0]) if words else cli.run_dir
    if run_dir is None:
        raise CommandError("/continue <dir>")
    cli._continue_run(run_dir)


def watch_cmd(cli, args: str) -> None:
    words = _words(args)
    if len(words) != 1:
        raise CommandError("/watch <dir>")
    run_dir = _path(words[0])
    if not (run_dir / RECORD).is_file():
        raise CommandError(f"{run_dir} holds no {RECORD}")
    cli._follow(run_dir)


def record_cmd(cli, args: str) -> None:
    if cli.run_dir is None:
        raise CommandError("no run is followed: /watch <dir> or /resume")
    events, _ = read_events(cli.run_dir / RECORD)
    runs = runs_of(events)
    wanted = args.strip()
    chosen = [run for run in runs.values() if wanted in (run.path, run.name)] if wanted else [top_run(runs)]
    chosen = [run for run in chosen if run is not None]
    if not chosen:
        names = sorted({run.path for run in runs.values()})
        raise CommandError(f"the record holds no run of {wanted or 'a root'}; it holds {', '.join(names) or 'none'}")
    for run in chosen:
        for style, text in run.lines:
            cli._say(style, text)


# --- the library -----------------------------------------------------------------------------------------------------


def library_cmd(cli, args: str) -> None:
    shelf = args.strip()
    try:
        lines = library_entries(shelf) if shelf else [f"{name}/" for name in library_shelves()]
    except ValueError as exc:
        raise CommandError(str(exc)) from exc
    for line in lines:
        cli._say("dim", line)


def copy_cmd(cli, args: str) -> None:
    folder = _open_folder(cli)
    words = _words(args)
    if len(words) not in (1, 3) or (len(words) == 3 and words[1] != "as"):
        raise CommandError("/copy <shelf/entry> [as <path>]")
    try:
        written = copy_from_library(words[0], folder, words[2] if len(words) == 3 else None)
    except ValueError as exc:
        raise CommandError(str(exc)) from exc
    saved = save_human_version(folder, cli.viewing, f"copied {words[0]} from the library to {written.relative_to(folder)}")
    cli.viewing = saved["version"]
    cli._say("version", f"copied to {written}; saved as version {saved['version']}")


# --- sessions and set-up ---------------------------------------------------------------------------------------------


def _sessions(runs_dir: Path) -> list[tuple[Path, dict[str, Any] | None, str | None]]:
    """Each run directory under ``runs_dir``, newest first, with what its record holds or why it cannot be read."""

    if not runs_dir.is_dir():
        return []
    found = []
    for place in sorted((p for p in runs_dir.iterdir() if (p / RECORD).is_file()), reverse=True):
        try:
            found.append((place, recorded_run(place), None))
        except (gpal_config.ConfigError, EpisodeFolderError) as refused:
            found.append((place, None, str(refused)))
    return found


def resume_cmd(cli, args: str) -> None:
    sessions = _sessions(cli._runs_dir())
    word = args.strip()
    if not word:
        if not sessions:
            cli._say("dim", f"no runs under {cli._runs_dir()}; /open <folder> picks up a folder and its versions")
        for number, (place, held, refused) in enumerate(sessions, 1):
            if refused:
                cli._say("error", f"{number}. {place.name}: cannot be read: {refused}")
                continue
            state = "ended" if held and held["ended"] else "not ended"
            task = (held or {}).get("task") or ""
            cli._say("dim", f"{number}. {place.name} ({state}): {task.strip().splitlines()[0][:100] if task.strip() else ''}")
        return
    if word.isdigit() and 1 <= int(word) <= len(sessions):
        place = sessions[int(word) - 1][0]
    else:
        place = _path(word)
    if (place / RECORD).is_file():
        cli._follow(place)
        return
    if place.is_dir():
        open_cmd(cli, shlex.quote(str(place)))
        return
    raise CommandError(f"{word} is neither a listed session, a run directory nor a folder")


def _saved_settings(cli) -> dict[str, Any]:
    return dict(((cli.config.get("openchia") or {}).get("gpal") or {}))


def _set_setting(cli, name: str, value: str) -> None:
    cli.save_config_value(f"openchia.gpal.{name}", value)
    cli._say("dim", f"{name} = {value}")


def model_cmd(cli, args: str) -> None:
    words = _words(args)
    if not words:
        env = run_environment(cli.config)
        for name in ("GPAL_MODEL_URL", "GPAL_MODEL_NAME", "GPAL_MODEL_EFFORT"):
            cli._say("dim", f"{name} = {env.get(name, '(not set)')}")
        return
    if len(words) not in (2, 3):
        raise CommandError("/model <url> <name> [effort]")
    for name, value in zip(("GPAL_MODEL_URL", "GPAL_MODEL_NAME", "GPAL_MODEL_EFFORT"), words):
        _set_setting(cli, name, value)


def setup_cmd(cli, args: str) -> None:
    words = _words(args)
    if not words:
        saved, env = _saved_settings(cli), run_environment(cli.config)
        for word, name in SETTING_NAMES.items():
            where = "saved" if name in saved else "environment" if name in env else "not set"
            cli._say("dim", f"{word} ({name}) = {env.get(name, '')} [{where}]")
        cli._say("dim", "set one with /setup <name> <value>; /doctor checks them")
        return
    if len(words) != 2 or words[0] not in SETTING_NAMES:
        raise CommandError(f"/setup <name> <value>; the names are {', '.join(SETTING_NAMES)}")
    _set_setting(cli, SETTING_NAMES[words[0]], words[1])


def doctor_cmd(cli, args: str) -> None:
    env = run_environment(cli.config)
    checks: list[tuple[str, Callable[[dict], Any]]] = [
        ("model", gpal_config.transport_from),
        ("terminal and working folder", gpal_config.terminal_from),
        ("run settings", gpal_config.settings_from),
    ]
    for name, check in checks:
        try:
            check(env)
        except gpal_config.ConfigError as problem:
            cli._say("error", f"✗ {name}: {problem}")
        else:
            cli._say("dim", f"✓ {name}")
    cli._say("dim", f"runs are kept under {cli._runs_dir()}")


def help_cmd(cli, args: str) -> None:
    for line in help_lines():
        cli._say("dim", line)
    cli._say("dim", "")
    for tip in TIPS:
        cli._say("dim", f"· {tip}")


def quit_cmd(cli, args: str) -> None:
    cli.request_exit()


HANDLERS: dict[str, Callable[[Any, str], None]] = {
    "open": open_cmd,
    "edit": edit_cmd,
    "save": save_cmd,
    "versions": versions_cmd,
    "diff": diff_cmd,
    "use": use_cmd,
    "test": test_cmd,
    "design": design_cmd,
    "run": run_cmd,
    "continue": continue_cmd,
    "watch": watch_cmd,
    "record": record_cmd,
    "library": library_cmd,
    "copy": copy_cmd,
    "resume": resume_cmd,
    "model": model_cmd,
    "setup": setup_cmd,
    "doctor": doctor_cmd,
    "help": help_cmd,
    "quit": quit_cmd,
}
