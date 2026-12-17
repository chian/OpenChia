"""A question put to the human over the input line, answered with one key. Mixin on ``OpenChiaCLI``.

The thread carrying out a command asks and waits; the screen shows the question
and its choices in place of the input line until a choice key is pressed. It
is how the interface asks before an act the human may not want (saving GPAL's
root while a run of it is not ended), and where a permission prompt raised by a
command an Episode runs on the human's own machine is shown. A refusal is an
answer like any other: it never ends or forbids anything an Episode does.
"""

from __future__ import annotations

import threading
from dataclasses import dataclass, field


@dataclass
class Modal:
    question: str
    choices: dict[str, str]  # key -> what it does
    answered: threading.Event = field(default_factory=threading.Event)
    answer: str | None = None


class CLIModalMixin:
    def _init_modal(self) -> None:
        self.modal: Modal | None = None

    def _ask_choice(self, question: str, choices: dict[str, str]) -> str:
        """The key of the choice the human picked. Without a running screen the question is asked on the plain
        terminal."""

        if not self._app_running():
            keys = "/".join(f"[{key}] {label}" for key, label in choices.items())
            while True:
                answer = input(f"{question} {keys} ").strip().lower()
                if answer in choices:
                    return answer
        modal = Modal(question, dict(choices))
        self.modal = modal
        self._invalidate()
        modal.answered.wait()
        self.modal = None
        self._invalidate()
        return modal.answer

    def _answer_modal(self, key: str) -> bool:
        """Take a key pressed while a question is shown; whether it was one of its choices."""

        modal = self.modal
        if modal is None or key not in modal.choices:
            return False
        modal.answer = key
        modal.answered.set()
        return True

    def _modal_fragments(self) -> list[tuple[str, str]]:
        modal = self.modal
        if modal is None:
            return []
        keys = "  ".join(f"[{key}] {label}" for key, label in modal.choices.items())
        return [("class:modal.question", f" {modal.question}\n"), ("class:modal.keys", f" {keys} ")]
