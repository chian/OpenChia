"""What the interface says of itself: the banner when it opens, and the commands on /help. Mixin on
``OpenChiaCLI``."""

from __future__ import annotations

from openchia_cli.cli_render import _cprint, rich_to_ansi, terminal_columns
from openchia_cli.openchia_banner import chia_art, welcome_text
from openchia_cli.tips import random_tip


class CLIInfoMixin:
    def show_banner(self) -> None:
        _cprint(rich_to_ansi(chia_art(terminal_columns())))
        self._say("episode", welcome_text(self.folder, self.run_dir))
        self._say("dim", f"· {random_tip()}")
