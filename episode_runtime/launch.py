"""Run one Episode folder on one problem, where it stands:

    python -m episode_runtime --episodes FOLDER --problem FILE --work DIR --out DIR --model-url URL --model NAME

This is the one way a tree of Episodes is launched, whatever the Episodes and whatever the problem. It knows nothing
of where the problem came from: whoever prepares a place to work in (a sandbox, a benchmark's files, a limit on time)
does that first and starts this command in it, and whoever grades reads what is left afterwards. So a new problem
changes only the arguments, a new sandbox changes nothing here, and a change here changes no sandbox.

The Episode folder is read where it is and never copied. The root is sent the problem's statement in one message,
{"settle", "for", "asked": every piece its final_to_parent OFFERS, "given": {"task": the statement}}, and the tree runs
until the root's own stop rule ends it. The same command given again takes up a run that was cut off, from its record,
and makes no finished go again; one whose root has reported is answered from its record.

Under --out: record.jsonl and log.txt (the runner's), episode.json (what was launched), result.json (written when the
root has reported, so it is there only once the run has ended) and state/ and work/ (files the run keeps for itself).
The exit code is 0 when the root has reported; otherwise it is not, and standard error says what was wrong.
"""

from __future__ import annotations

import argparse
import asyncio
import contextlib
import json
import os
import shlex
import sys
from pathlib import Path
from typing import Any, Iterator, Sequence

try:
    import fcntl
except ImportError:  # Windows has none
    fcntl = None  # type: ignore[assignment]

# What the run keeps under --out, beside the runner's record.jsonl, log.txt and work/.
STATE, RESULT, STARTED = "state", "result.json", "episode.json"
# Under STATE: where the wrapped terminal and file tools keep their own files, never in the user's home.
PROCESS_HOME = "process_home"
SETTLE = "the task the statement gives"
FOR = "This is the whole run. Your report is the run's result."


class NotLaunched(Exception):
    """Why a run was refused, in plain words."""


def parser() -> argparse.ArgumentParser:
    made = argparse.ArgumentParser(prog="python -m episode_runtime", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, allow_abbrev=False)
    need = made.add_argument_group("what is run, on what").add_argument
    need("--episodes", required=True, type=_path, metavar="FOLDER", help="the root Episode's folder; its children are folders inside it")
    need("--problem", required=True, type=_path, metavar="FILE", help="a text file holding the problem's statement")
    need("--work", required=True, metavar="DIR", help="the working folder, where every command and file tool of every Episode acts")
    need("--out", required=True, type=_path, metavar="DIR", help="where the record, the log and the result go; two runs never share one")
    model = made.add_argument_group("the model").add_argument
    model("--model-url", required=True, metavar="URL", help="base address of a Responses service; requests go to URL/responses")
    model("--model", required=True, metavar="NAME", help="the model's name at that address")
    model("--effort", default="medium", help="reasoning effort sent with each request (default: medium)")
    model("--token-command", default="", metavar="COMMAND", help="a command that prints a bearer token, run before each request; left out behind a gateway that holds the credentials")
    model("--shown-text-chars", type=int, default=6000, metavar="N", help="the longest single text the model is shown in one piece (default: 6000)")
    model("--whole-view-chars", type=int, default=200_000, metavar="N", help="the longest whole view an Episode's model is shown in one ask (default: 200000)")
    # A day: long enough that it ends only a command that is stuck, never one that is working.
    made.add_argument("--terminal", type=_settings, default={}, metavar="JSON", help='where commands run, when not on this machine, e.g. {"backend": "docker", "docker_image": "python:3.12"}; --work is then the folder there')
    made.add_argument("--command-seconds", type=int, default=86_400, metavar="N", help="the longest one command of the run may take (default: 86400, a day)")
    return made


def _path(given: str) -> Path:
    return Path(given).resolve()


def _settings(given: str) -> dict[str, Any]:
    said = json.loads(given)
    if not isinstance(said, dict) or "cwd" in said:
        raise ValueError("a JSON object of terminal settings, without cwd: the working folder is --work")
    return said


def _terminal(given: argparse.Namespace) -> dict[str, Any]:
    terminal = {"backend": "local", "timeout": given.command_seconds, **given.terminal}
    # A folder of this machine is found from wherever the command was given; one inside a container is as it is said.
    return {**terminal, "cwd": str(_path(given.work)) if terminal["backend"] == "local" else given.work}


def supplies_for(given: argparse.Namespace) -> dict[str, Any]:
    """What every Episode of the run is supplied, from the command's arguments.

    The wrapped terminal and file tools read HERMES_HOME and the two times from the environment as they are imported,
    and loading an Episode folder imports them, so this comes before any folder is loaded."""
    from llm_call_library.responses_transport import ResponsesTransport, TokenCommandTransport

    state, seconds = given.out / STATE, str(given.command_seconds)
    os.environ.update(HERMES_HOME=str(state / PROCESS_HOME), TERMINAL_TIMEOUT=seconds, TERMINAL_MAX_FOREGROUND_TIMEOUT=seconds)
    token = shlex.split(given.token_command)
    return {
        "model_transport": TokenCommandTransport(given.model_url, given.model, token, effort=given.effort) if token else ResponsesTransport(given.model_url, given.model, effort=given.effort),
        "terminal": _terminal(given),
        "state_dir": str(state),
        "settings": {"model_type": "reasoning", "shown_text_chars": given.shown_text_chars, "whole_view_chars": given.whole_view_chars},
    }


def _statement(given: argparse.Namespace) -> str:
    try:
        statement = given.problem.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise NotLaunched(f"the problem's statement could not be read: {exc}") from exc
    if not statement.strip():
        raise NotLaunched(f"{given.problem} is empty")
    terminal = _terminal(given)
    if terminal["backend"] == "local" and not Path(terminal["cwd"]).is_dir():
        raise NotLaunched(f"--work {given.work} is not a folder")
    return statement


@contextlib.contextmanager
def _alone_in(out: Path) -> Iterator[None]:
    """Hold ``out`` for this process: taking a run up is the command that started it, so it is easily given while that
    run is still going, and two processes would each make the same goes and mix their events in one record. The hold is
    on the folder itself, writes nothing, and ends with the process however that ends."""
    out.mkdir(parents=True, exist_ok=True)
    if fcntl is None:
        yield
        return
    held = os.open(out, os.O_RDONLY)
    try:
        try:
            fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise NotLaunched(f"a run is going on in {out}; it is taken up again only once that process has ended") from exc
        yield
    finally:
        os.close(held)


async def launch(given: argparse.Namespace) -> dict[str, Any]:
    """The tree in ``given.episodes`` run on the problem, or taken up again from the record ``given.out`` holds of it;
    what ``run_tree`` returns. What is refused is refused before anything is written."""
    statement, supplies = _statement(given), supplies_for(given)
    from .episode_folder import content_hash, loaded
    from .episode_folder_messages import message_problems
    from .folder_runner import RECORD, continue_tree, recorded_runs, run_tree

    record = given.out / RECORD
    if record.is_file() and record.stat().st_size:
        root = next((run for run in recorded_runs(record) if run.parent_run is None), None)
        if root is None:
            raise NotLaunched(f"{record} holds no run of a root Episode; name another --out")
        if root.message.get("given", {}).get("task") != statement:
            raise NotLaunched(f"{record} holds a run on another problem; name another --out")
        return await continue_tree(given.episodes, record_dir=given.out, supplies=supplies)
    with loaded(given.episodes) as folder:
        message = {"settle": SETTLE, "for": FOR, "asked": list(folder.parts["final_to_parent"].OFFERS), "given": {"task": statement}}
        refused = message_problems(folder, message)
        if refused:
            raise NotLaunched(f"{given.episodes} cannot be given a problem's statement: {' '.join(refused)}")
        (given.out / STATE / PROCESS_HOME).mkdir(parents=True, exist_ok=True)
        launched = {
            "episodes": str(given.episodes), "content_hash": content_hash(given.episodes), "problem": str(given.problem), "working_folder": supplies["terminal"]["cwd"],
            "model": given.model, "effort": given.effort, "model_url": given.model_url,
        }
        (given.out / STARTED).write_text(json.dumps(launched, indent=1) + "\n", encoding="utf-8")
        return await run_tree(folder, message, record_dir=given.out, supplies=supplies)


def main(argv: Sequence[str] | None = None) -> int:
    given = parser().parse_args(argv)
    from .episode_folder import EpisodeFolderError

    try:
        with _alone_in(given.out):
            result = asyncio.run(launch(given))
            (given.out / RESULT).write_text(json.dumps(result, indent=1, ensure_ascii=False, default=repr) + "\n", encoding="utf-8")
    except (NotLaunched, EpisodeFolderError) as exc:
        print(exc, file=sys.stderr)
        return 2
    print(f"ended by {result['ended_by']}; the result is in {given.out / RESULT}, the log in {given.out / 'log.txt'}")
    return 0
