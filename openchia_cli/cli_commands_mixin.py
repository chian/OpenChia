"""Where each line the human enters goes: a slash command to its handler, plain words to an Episode.
Mixin on ``OpenChiaCLI``."""

from __future__ import annotations

from openchia_cli.commands import resolve_command
from openchia_cli.slash_exec import run_slash


def looks_like_command(line: str) -> bool:
    """A line is a command when its first word is ``/`` and a command's name; a path such as ``/home/x`` typed as
    the start of a task is plain words."""

    head = line.strip().split(maxsplit=1)[0] if line.strip() else ""
    return head.startswith("/") and resolve_command(head) is not None


class CLICommandsMixin:
    def process_command(self, line: str) -> bool:
        """Carry out one slash command; False when there is no command of that name."""

        return run_slash(self, line)

    def _handle_line(self, line: str) -> None:
        if looks_like_command(line):
            self.process_command(line)
        elif line.strip().startswith("/") and " " not in line.strip() and "/" not in line.strip()[1:]:
            self.process_command(line)  # a mistyped command is answered, not sent to an Episode as words
        elif line.strip():
            self._say("human", f"› {line}")
            self._episode_turn(line)
