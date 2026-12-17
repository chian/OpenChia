"""What the interface holds while it is open: its settings, the folder open and the version viewed, and the run
being followed. Nothing else is kept between sessions: a session is a run directory, or a folder with its version
tree, both on disk. Mixin on ``OpenChiaCLI``."""

from __future__ import annotations

import queue
import subprocess
import threading
from pathlib import Path
from typing import Any

from openchia_cli.cli_config_load import load_cli_config, save_config_value
from openchia_cli.openchia_episode_editor import held_version, latest_version


class CLIInitMixin:
    def __init__(self, folder: str | Path | None = None, run_dir: str | Path | None = None,
                 config: dict[str, Any] | None = None) -> None:
        self.config: dict[str, Any] = config if config is not None else load_cli_config()
        self.folder: Path | None = Path(folder).resolve() if folder is not None else None
        self.viewing: int | None = (
            (held_version(self.folder) or latest_version(self.folder)) if self.folder is not None else None
        )
        self.run_dir: Path | None = Path(run_dir).resolve() if run_dir is not None else None
        self.process: subprocess.Popen | None = None
        self.app = None
        self._follower: threading.Thread | None = None
        self._stop_following = threading.Event()
        self._turn_episode: str | None = None
        self._pending_input: queue.Queue[str | None] = queue.Queue()
        self._init_stream()
        self._init_modal()

    def save_config_value(self, key_path: str, value: Any) -> None:
        self.config = save_config_value(key_path, value)
