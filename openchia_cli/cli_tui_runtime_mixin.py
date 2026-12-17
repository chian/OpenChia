"""Running the interface: the screen on the main thread, and one thread that carries out each entered line in
order, so a command that waits (the editor, a question) never freezes the screen. Mixin on ``OpenChiaCLI``."""

from __future__ import annotations

import threading

from prompt_toolkit.application import run_in_terminal
from prompt_toolkit.patch_stdout import patch_stdout

from gpal.run import ROOT_FOLDER
from openchia_cli.cli_shutdown import run_cleanup
from openchia_cli.inspector.gpal_record import GpalRecordProvider
from openchia_cli.inspector.terminal import InspectorTerminal


class CLITuiRuntimeMixin:
    def run(self) -> None:
        self.app = self._build_app()
        worker = threading.Thread(target=self._carry_out_lines, daemon=True)
        with patch_stdout(raw=True):
            self.show_banner()
            if self.run_dir is not None:
                self._follow(self.run_dir)
            worker.start()
            try:
                self.app.run()
            finally:
                self._pending_input.put(None)
                run_cleanup(self)

    def _carry_out_lines(self) -> None:
        while True:
            line = self._pending_input.get()
            if line is None:
                return
            self._handle_line(line)
            self._invalidate()

    def request_exit(self) -> None:
        if self._app_running():
            self.app.loop.call_soon_threadsafe(self.app.exit)

    def _panes_provider(self) -> GpalRecordProvider:
        """The panes read the run being followed, or, with none, the open folder and the folders inside it."""

        root = self.folder if self.run_dir is None and self.folder is not None else ROOT_FOLDER
        return GpalRecordProvider(self.run_dir, root, live=self._turn_open())

    async def _open_panes(self) -> None:
        if self.run_dir is None and self.folder is None:
            self._say("dim", "nothing to show yet: /open a folder, or start or /watch a run")
            return
        terminal = InspectorTerminal(self._panes_provider())
        await run_in_terminal(terminal.run, in_executor=True)
