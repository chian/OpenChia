"""Carrying out one typed slash command: find its row in the table, and call its handler with the rest of the line.

Shared by the shell and by tests; it knows nothing of the screen. A command that
cannot be carried out as typed is answered with its words; it never ends a run.
"""

from __future__ import annotations

from dataclasses import dataclass

from gpal.config import ConfigError
from episode_runtime.episode_folder import EpisodeFolderError

from openchia_cli.commands import CommandDef, resolve_command
from openchia_cli.openchia_commands import HANDLERS, CommandError


@dataclass(frozen=True)
class Parsed:
    command: CommandDef | None
    typed: str  # the name as typed, without its slash
    args: str


def parse_slash(line: str) -> Parsed:
    """The command a line starting with ``/`` names, and the words after it."""

    head, _, rest = line.strip().lstrip("/").partition(" ")
    return Parsed(resolve_command(head), head, rest.strip())


def run_slash(cli, line: str) -> bool:
    """Carry out the slash command in ``line`` on the shell ``cli``; False when no command of that name exists."""

    parsed = parse_slash(line)
    if parsed.command is None:
        cli._say("error", f"/{parsed.typed} is not a command here; /help lists them")
        return False
    try:
        HANDLERS[parsed.command.handler](cli, parsed.args)
    except (CommandError, ConfigError, EpisodeFolderError, OSError) as exc:
        cli._say("error", str(exc))
    return True
