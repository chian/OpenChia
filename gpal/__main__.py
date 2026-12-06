"""``python -m gpal --task-file PATH --out DIR``; run again with the same arguments to continue an interrupted run."""

from __future__ import annotations

import argparse
import asyncio
import os
import sys
from pathlib import Path
from typing import Mapping, Sequence

# config reaches no code of the agent loop, so it can be imported before the process home is set.
from . import config

REPOSITORY = Path(__file__).resolve().parents[1]
# The agent loop a sitting runs on keeps process-wide files under HERMES_HOME, which is the user's home
# directory when it is unset. A run keeps everything inside its own folder.
PROCESS_HOME = ("state", "process_home")


def _parser() -> argparse.ArgumentParser:
    # No abbreviations: the run's folder is the one value of --out the parser gives, however it is spelt.
    parser = argparse.ArgumentParser(
        prog="python -m gpal",
        description=config.__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )
    parser.add_argument("--task-file", required=True, help="a text file holding the task statement")
    parser.add_argument(
        "--out",
        required=True,
        help=(
            f"a directory inside the repository ({REPOSITORY}) for record.jsonl, log.txt, work/, state/ and "
            "result.json; when it already holds the record of a run of the same task, that run is continued"
        ),
    )
    return parser


def main(argv: Sequence[str] | None = None, env: Mapping[str, str] | None = None) -> int:
    arguments = _parser().parse_args(argv)
    out = Path(arguments.out).resolve()
    if not out.is_relative_to(REPOSITORY):
        print(f"gpal: --out must be inside the repository ({REPOSITORY}): run records are kept there, untracked", file=sys.stderr)
        return 2
    home = out.joinpath(*PROCESS_HOME)
    os.environ["HERMES_HOME"] = str(home)
    # Imported only now: the run reaches the agent loop, which reads its home as it loads.
    from method_loop.episode_folder import EpisodeFolderError

    from .run import RESULT, run_task, run_to_continue

    env = os.environ if env is None else env
    try:
        task = Path(arguments.task_file).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"gpal: the task file could not be read: {exc}", file=sys.stderr)
        return 2
    try:
        held = run_to_continue(task, out)
        transport = config.transport_from(env)
        model = config.sitting_model_from(env)
        terminal = config.terminal_from(env)
        settings = config.settings_from(env)
        # Made only now that everything a start can be refused for has been looked at: a refused start
        # leaves nothing behind.
        home.mkdir(parents=True, exist_ok=True)
        result = asyncio.run(run_task(task, transport=transport, model=model, terminal=terminal, out_dir=out, settings=settings))
    except (config.ConfigError, EpisodeFolderError) as exc:
        print(f"gpal: {exc}", file=sys.stderr)
        return 2
    where = f"the result is in {out / RESULT}, the log in {out / 'log.txt'}"
    if held is None:
        print(f"ended by {result['ended_by']}; {where}")
    elif held["ended"]:
        print(f"the run in {out} had already ended by {result['ended_by']}; nothing was run; {where}")
    else:
        print(f"continued the run in {out}; ended by {result['ended_by']}; {where}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
