"""The status bar under the input line: the open folder and the version it holds, the run being followed and
whether its Episode is at work, and the model the runs are given. Mixin on ``OpenChiaCLI``."""

from __future__ import annotations

from openchia_cli.cli_episode_turn_mixin import run_environment


class CLIStatusBarMixin:
    def _status_visible(self) -> bool:
        return bool((self.config.get("display") or {}).get("status_bar", True))

    def _status_fragments(self) -> list[tuple[str, str]]:
        if self.folder is not None:
            viewing = f" v{self.viewing}" if self.viewing is not None else " (no versions)"
            folder = f" {self.folder.name}{viewing} "
        else:
            folder = " no folder open "
        if self.run_dir is None:
            run = " no run "
        else:
            state = f"{self._turn_episode or 'an Episode'} at work" if self._turn_open() else "followed"
            run = f" {self.run_dir.name}: {state} "
        model = run_environment(self.config).get("GPAL_MODEL_NAME") or "no model set (/model)"
        return [
            ("class:status.folder", folder),
            ("class:status", "│"),
            ("class:status.run", run),
            ("class:status", "│"),
            ("class:status", f" {model} "),
            ("class:status.keys", "  F2 panes · Ctrl-C stop following · Ctrl-D quit "),
        ]
