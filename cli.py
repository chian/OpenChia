"""The ``openchia`` interface: a conversation in the terminal in which everything the human and the model do acts
on Episodes.

The human types; plain words are a message to an Episode, in the seat of its
parent (``cli_episode_turn_mixin``), and slash commands act on an Episode
folder, its versions, its runs and their record, or the library
(``openchia_cli.commands``). The model the human talks with is always an
Episode at its goes, run by GPAL in a process of its own; a turn ends only when
that Episode's own yield estimator and stop rule end it.

The shell is built from mixins, each one part of the screen or of the turn.
"""

from __future__ import annotations

from pathlib import Path

from openchia_cli.cli_commands_mixin import CLICommandsMixin
from openchia_cli.cli_episode_turn_mixin import CLIEpisodeTurnMixin
from openchia_cli.cli_info_mixin import CLIInfoMixin
from openchia_cli.cli_init_mixin import CLIInitMixin
from openchia_cli.cli_modal_mixin import CLIModalMixin
from openchia_cli.cli_status_bar_mixin import CLIStatusBarMixin
from openchia_cli.cli_stream_mixin import CLIStreamMixin
from openchia_cli.cli_terminal_mixin import CLITerminalMixin
from openchia_cli.cli_tui_mixin import CLITuiMixin
from openchia_cli.cli_tui_runtime_mixin import CLITuiRuntimeMixin


class OpenChiaCLI(
    CLIInitMixin,
    CLIEpisodeTurnMixin,
    CLICommandsMixin,
    CLIStreamMixin,
    CLIModalMixin,
    CLIStatusBarMixin,
    CLIInfoMixin,
    CLITuiMixin,
    CLITuiRuntimeMixin,
    CLITerminalMixin,
):
    """The conversation over one Episode tree: the folder open, and the run followed."""


def main(folder: str | Path | None = None, run_dir: str | Path | None = None) -> None:
    OpenChiaCLI(folder=folder, run_dir=run_dir).run()
