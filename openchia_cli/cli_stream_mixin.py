"""The conversation as it streams: every line the interface shows, kept and printed above the input line.

Lines come from the human's own words, from commands, and from a run's record
as its Episodes make their goes (``cli_episode_turn_mixin``), from whichever
thread produced them. Mixin on ``OpenChiaCLI``.
"""

from __future__ import annotations

from collections import deque

from openchia_cli.cli_render import _cprint, styled

KEPT_LINES = 2000


class CLIStreamMixin:
    def _init_stream(self) -> None:
        self.transcript: deque[tuple[str, str]] = deque(maxlen=KEPT_LINES)

    def _say(self, style: str, text: str) -> None:
        """Show one line (or several, split at line ends) in ``style``, and keep it in the transcript."""

        for line in str(text).split("\n"):
            self.transcript.append((style, line))
            _cprint(styled(style, line))
