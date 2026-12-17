"""Handing the terminal to something else for a while (the human's editor, the inspector) and asking the screen to
repaint. Mixin on ``OpenChiaCLI``."""

from __future__ import annotations

import asyncio
from typing import Any, Callable

from prompt_toolkit.application import run_in_terminal


class CLITerminalMixin:
    def _app_running(self) -> bool:
        return self.app is not None and self.app.is_running

    def _invalidate(self) -> None:
        if self._app_running():
            self.app.invalidate()

    def _run_outside(self, fn: Callable[[], Any]) -> Any:
        """Run ``fn`` with the terminal handed to it, the input line set aside until it returns; its result.

        Called from the thread that carries out commands, so the screen keeps
        painting while it waits. With no application running (a test, a pipe),
        ``fn`` runs as it is."""

        if not self._app_running():
            return fn()

        async def outside() -> Any:
            return await run_in_terminal(fn, in_executor=True)

        return asyncio.run_coroutine_threadsafe(outside(), self.app.loop).result()
