"""What the human typed, made safe to hand on: terminal answers that leaked into the input taken out, and a
trailing backslash read as "the line goes on".

A message carries only what the human typed, so nothing is added here; only
bytes the terminal itself wrote into the input line (cursor-position reports,
colour answers, bracketed-paste markers) are taken away.
"""

from __future__ import annotations

import re

# Cursor-position reports, OSC answers (colour queries) and bracketed-paste markers a terminal can leave in input.
_TERMINAL_ANSWERS = re.compile(r"\x1b\[\d+;\d+R|\x1b\][\s\S]*?(?:\x07|\x1b\\)|\x1b\[20[01]~")


def strip_terminal_answers(text: str) -> str:
    return _TERMINAL_ANSWERS.sub("", text)


def continues(text: str) -> bool:
    """Whether the line ends with a single backslash, which asks for another line."""

    return text.endswith("\\") and not text.endswith("\\\\")


def without_continuation(text: str) -> str:
    return text[:-1] if continues(text) else text


def typed_text(text: str) -> str:
    """The line as the human meant it: terminal answers taken out, outer blank lines trimmed."""

    return strip_terminal_answers(text).strip("\n")
