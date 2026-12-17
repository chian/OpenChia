"""The screen: an input line with history and completion, a question over it when one is asked, and the status
bar under it. The conversation prints above, in the terminal's own scrollback. Mixin on ``OpenChiaCLI``.

Keys: Enter sends the line, Alt-Enter (or a trailing backslash) starts another
line, Ctrl-C clears the line or stops following a run (the run goes on in its
own process), Ctrl-D closes the interface, F2 opens the panes over the Episode
tree, its versions and the record.
"""

from __future__ import annotations

from pathlib import Path

from prompt_toolkit.application import Application
from prompt_toolkit.completion import Completer, Completion
from prompt_toolkit.filters import Condition
from prompt_toolkit.history import FileHistory, InMemoryHistory
from prompt_toolkit.key_binding import KeyBindings
from prompt_toolkit.layout import ConditionalContainer, Float, FloatContainer, HSplit, Layout, Window
from prompt_toolkit.layout.controls import FormattedTextControl
from prompt_toolkit.layout.menus import CompletionsMenu
from prompt_toolkit.styles import Style
from prompt_toolkit.widgets import TextArea

from hermes_constants import get_hermes_home
from openchia_cli.commands import COMMANDS, SUBCOMMANDS
from openchia_cli.cli_terminal_input import continues, typed_text, without_continuation

STYLE = Style.from_dict(
    {
        "prompt": "ansigreen bold",
        "status": "bg:#2b3a33 #c8d8cf",
        "status.folder": "bg:#2b3a33 #a4d879 bold",
        "status.run": "bg:#2b3a33 #e7af87",
        "status.keys": "bg:#2b3a33 #7a8a82",
        "modal.question": "#e7af87 bold",
        "modal.keys": "reverse",
    }
)


class SlashCompleter(Completer):
    """Command names after a leading slash, and the words a command takes after it."""

    def get_completions(self, document, complete_event):
        text = document.text_before_cursor
        if not text.startswith("/"):
            return
        head, space, rest = text.partition(" ")
        if not space:
            for name, description in COMMANDS.items():
                if name.startswith(head.lower()):
                    yield Completion(name, start_position=-len(head), display_meta=description)
            return
        for word in SUBCOMMANDS.get(head.lower(), ()):
            if word.startswith(rest) and " " not in rest:
                yield Completion(word, start_position=-len(rest))


class CLITuiMixin:
    def _history(self):
        path = Path(get_hermes_home()) / "openchia_history"
        return FileHistory(str(path)) if path.parent.is_dir() else InMemoryHistory()

    def _build_app(self) -> Application:
        self.input_area = TextArea(
            height=None,
            prompt=[("class:prompt", "› ")],
            multiline=True,
            wrap_lines=True,
            history=self._history(),
            completer=SlashCompleter(),
            complete_while_typing=True,
        )
        modal_shown = Condition(lambda: self.modal is not None)
        body = HSplit(
            [
                ConditionalContainer(Window(FormattedTextControl(self._modal_fragments), height=2), filter=modal_shown),
                ConditionalContainer(self.input_area, filter=~modal_shown),
                ConditionalContainer(
                    Window(FormattedTextControl(self._status_fragments), height=1, style="class:status"),
                    filter=Condition(self._status_visible),
                ),
            ]
        )
        root = FloatContainer(body, floats=[Float(xcursor=True, ycursor=True, content=CompletionsMenu(max_height=10))])
        return Application(
            layout=Layout(root, focused_element=self.input_area),
            key_bindings=self._key_bindings(modal_shown),
            style=STYLE,
            full_screen=False,
            mouse_support=False,
        )

    def _key_bindings(self, modal_shown) -> KeyBindings:
        keys = KeyBindings()

        @keys.add("<any>", filter=modal_shown)
        def answer(event):
            self._answer_modal(event.data.lower())

        @keys.add("enter", filter=~modal_shown)
        def send(event):
            buffer = self.input_area.buffer
            if continues(buffer.text):
                buffer.text = without_continuation(buffer.text) + "\n"
                buffer.cursor_position = len(buffer.text)
                return
            line = typed_text(buffer.text)
            if line.strip():
                buffer.append_to_history()
            buffer.reset()
            self._pending_input.put(line)

        @keys.add("escape", "enter", filter=~modal_shown)
        def newline(event):
            self.input_area.buffer.insert_text("\n")

        @keys.add("c-c")
        def clear_or_stop_following(event):
            buffer = self.input_area.buffer
            if buffer.text:
                buffer.reset()
            elif self._stop_follow():
                self._say("dim", "stopping following; the run goes on in its own process (/watch to follow again)")

        @keys.add("c-d", filter=~modal_shown)
        def close(event):
            if not self.input_area.buffer.text:
                self.request_exit()

        @keys.add("f2", filter=~modal_shown)
        def panes(event):
            event.app.create_background_task(self._open_panes())

        return keys
