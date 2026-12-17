"""How the conversation is painted: one style per kind of line, and printing above the input line.

Lines come from the human, from the interface, and from the record of a run
(``openchia_cli.inspector.gpal_record.event_lines``); each carries a style name,
and this module turns it into terminal colour. While the prompt_toolkit
application runs, standard output is patched so a line printed from the thread
that follows a record lands above the input line, not through it.
"""

from __future__ import annotations

import io
import shutil
import sys
import threading

from rich.console import Console
from rich.text import Text

from openchia_cli.inspector.model import display_text

RESET = "\x1b[0m"
# Style name -> SGR code. Styles not named here print plain.
STYLES = {
    "episode": "1;38;5;108",
    "go": "38;5;150",
    "tool": "38;5;110",
    "added": "32",
    "removed": "31",
    "version": "38;5;179",
    "credit": "38;5;145",
    "stop": "1;38;5;173",
    "report": "1;38;5;108",
    "failed": "1;31",
    "error": "31",
    "human": "1;37",
    "dim": "2",
}

_PRINT_LOCK = threading.Lock()


def styled(style: str, text: str) -> str:
    """``text`` in the colour of ``style``; untrusted control characters are shown, never sent to the terminal."""

    safe = display_text(text)
    code = STYLES.get(style)
    return f"\x1b[{code}m{safe}{RESET}" if code else safe


def _cprint(text: str) -> None:
    """Print one already-styled line above the input line, from any thread."""

    with _PRINT_LOCK:
        sys.stdout.write(text + "\n")
        sys.stdout.flush()


def _cli_visible_print(text: str = "") -> None:
    _cprint(text)


def terminal_columns() -> int:
    return shutil.get_terminal_size((100, 24)).columns


def rich_to_ansi(renderable: Text, width: int | None = None) -> str:
    """A rich renderable as the ANSI text it would print, for printing through ``_cprint``."""

    buffer = io.StringIO()
    Console(file=buffer, force_terminal=True, width=width or terminal_columns(), color_system="256").print(renderable)
    return buffer.getvalue().rstrip("\n")
