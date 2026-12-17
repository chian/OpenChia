"""The panes, full screen: the Episode tree on the left, the selected Episode's sections on the right.

The tree is the root, the designing Episode, the built Episodes and their
children, each with the version of its folder that ran, who made it, its latest
credit, and its last fit and stop reading. The sections of the selected one are
its record (goes, tool calls, credit, fits, stop and report), what it is shown
next (the message it began with and its parent's later messages), and its
folder's version tree; ``:diff a b`` shows two versions of it side by side as a
diff. The provider (``gpal_record.GpalRecordProvider``) reads the record again
every few seconds while its run is live. Nothing here writes anything.
"""

from __future__ import annotations

import asyncio
import shlex
from copy import copy

from prompt_toolkit.application import Application
from prompt_toolkit.data_structures import Point
from prompt_toolkit.filters import Condition, has_focus
from prompt_toolkit.key_binding import KeyBindings
from prompt_toolkit.layout import HSplit, Layout, VSplit, Window
from prompt_toolkit.layout.containers import ConditionalContainer
from prompt_toolkit.layout.controls import FormattedTextControl
from prompt_toolkit.layout.dimension import Dimension
from prompt_toolkit.styles import Style
from prompt_toolkit.widgets import Frame, TextArea

from openchia_cli.openchia_episode_editor import diff_versions

from .model import Detail, display_text
from .navigation import Navigation
from .render import detail_text, position_text

REFRESH_SECONDS = 2


class InspectorTerminal:
    def __init__(self, provider, *, input=None, output=None):
        self.provider = provider
        self.navigation = Navigation()
        self.view = None
        self.detail = None
        self.page = 0
        self.link_index = 0
        self.back_stack = []
        self.detail_visible = True
        self.scroll_positions = {}
        self.status = "Reading the record…"
        self.loading = False
        self.refresh_pending = False
        self.generation = 0
        self.detail_request = 0
        self.detail_task = None
        self.tree = FormattedTextControl(self.tree_fragments, focusable=True, get_cursor_position=self.tree_cursor)
        self.tree_window = Window(self.tree, wrap_lines=False, width=Dimension(min=25, preferred=60, weight=1))
        self.details = TextArea(read_only=True, scrollbar=True, wrap_lines=True)
        self.links = FormattedTextControl(
            self.link_fragments, focusable=True, get_cursor_position=lambda: Point(0, self.link_index)
        )
        self.links_window = Window(self.links, height=Dimension(min=1, max=6), wrap_lines=False)
        self.command = TextArea(height=1, prompt=": ", multiline=False, accept_handler=self.accept_command)
        root = HSplit(
            [
                Window(FormattedTextControl(self.header), height=1),
                VSplit(
                    [
                        Frame(self.tree_window, title="Episodes"),
                        ConditionalContainer(
                            Frame(
                                HSplit(
                                    [
                                        Window(FormattedTextControl(self.detail_header), height=2),
                                        self.details,
                                        Frame(self.links_window, title="Children · Enter to select"),
                                    ]
                                ),
                                title="Selected",
                                width=Dimension(min=25, preferred=80, weight=2),
                            ),
                            filter=Condition(lambda: self.detail_visible),
                        ),
                    ]
                ),
                Window(FormattedTextControl(lambda: display_text(self.status)), height=1),
                Window(
                    FormattedTextControl(
                        "↑↓ select  ←→ fold  Enter sections  Tab pane  n/p section  z focus  u parent  "
                        "f follow  a active only  : commands  q close"
                    ),
                    height=1,
                ),
                self.command,
            ]
        )
        self.application = Application(
            layout=Layout(root, focused_element=self.tree_window),
            key_bindings=self.bindings(),
            full_screen=True,
            input=input,
            output=output,
            style=Style.from_dict(
                {"selected": "reverse", "active": "ansigreen bold", "failed": "ansired", "cut_off": "ansiyellow"}
            ),
        )

    # --- painting ---------------------------------------------------------------------------------------------------

    def header(self):
        if not self.view:
            return self.status
        follow = "on" if self.navigation.follow else "off"
        return position_text(self.view.snapshot) + f" · follow {follow}"

    def tree_fragments(self):
        fragments = []
        for node, depth in self.navigation.visible():
            mark = "−" if node.identity in self.navigation.expanded else "+"
            style = "class:selected" if node.identity == self.navigation.selected else f"class:{node.status}"
            goes = f" · {node.counters['goes']} goes" if "goes" in node.counters else ""
            line = f'{"  " * depth}{mark} {node.label} [{node.status}]{goes}'
            summary = f'{"  " * depth}  {" ".join(node.summary.split())}'
            fragments.append((style, display_text(line) + "\n" + display_text(summary) + "\n"))
        return fragments

    def tree_cursor(self):
        rows = [n.identity for n, _ in self.navigation.visible()]
        return Point(0, rows.index(self.navigation.selected) * 2 if self.navigation.selected in rows else 0)

    def detail_header(self):
        if not self.detail:
            return "Select an Episode"
        pages = list(self.detail.sections)
        page = pages[self.page] if pages else "nothing recorded"
        return display_text(f"{self.detail.title[:100]}\n{page} · n/p section · Space show/hide")

    def link_fragments(self):
        return [
            ("class:selected" if i == self.link_index else "", display_text(link.label) + "\n")
            for i, link in enumerate(self.detail.links if self.detail else [])
        ]

    def remember_scroll(self):
        if self.detail and self.detail.sections:
            key = (self.detail.domain, self.detail.identity, list(self.detail.sections)[self.page])
            self.scroll_positions[key] = (self.details.buffer.cursor_position, self.details.window.vertical_scroll)

    def install_detail(self, detail, *, remember=True):
        if remember:
            self.remember_scroll()
        same = self.detail and (self.detail.domain, self.detail.identity) == (detail.domain, detail.identity)
        self.detail = detail
        self.page = min(self.page, max(0, len(detail.sections) - 1)) if same else 0
        self.link_index = min(self.link_index, max(0, len(detail.links) - 1)) if same else 0
        self.draw_detail()

    def draw_detail(self):
        if not self.detail:
            return
        page = list(self.detail.sections)[self.page] if self.detail.sections else None
        self.details.text = detail_text(self.detail, page) if page else ""
        cursor, scroll = self.scroll_positions.get((self.detail.domain, self.detail.identity, page), (0, 0))
        self.details.buffer.cursor_position = min(cursor, len(self.details.text))
        self.details.window.vertical_scroll = scroll
        if self.detail.gaps:
            self.status = " | ".join(self.detail.gaps)
        self.application.invalidate()

    def clear_detail(self):
        self.remember_scroll()
        self.detail = None
        self.details.text = ""
        self.page = self.link_index = 0

    # --- reading ----------------------------------------------------------------------------------------------------

    async def refresh(self):
        if self.back_stack:
            return
        if self.loading:
            self.refresh_pending = True
            return
        self.loading = True
        self.generation += 1
        try:
            view = await asyncio.to_thread(self.provider.capture)
            navigation = copy(self.navigation)
            navigation.expanded = self.navigation.expanded.copy()
            navigation.update(view.snapshot)
            identity = navigation.selected
            detail = await asyncio.to_thread(view.detail, identity) if identity else None
            if self.back_stack or self.refresh_pending:
                return
            self.view = view
            self.navigation.update(view.snapshot)
            self.status = " | ".join(view.snapshot.gaps) or "Read from the record; nothing here changes it."
            if detail and self.navigation.selected == identity:
                self.install_detail(detail)
            else:
                self.clear_detail()
                if self.navigation.selected:
                    self.request_detail()
        except (ValueError, OSError) as exc:
            self.status = f"The record could not be read; the last reading stays shown: {exc}"
        finally:
            self.loading = False
            self.application.invalidate()
            if self.refresh_pending:
                self.refresh_pending = False
                self.task(self.refresh())

    async def watch(self):
        await self.refresh()
        while True:
            await asyncio.sleep(REFRESH_SECONDS)
            if self.provider.live and not self.back_stack:
                await self.refresh()

    def request_detail(self):
        """Keep only the latest selection, with at most one read under way."""
        self.back_stack.clear()
        self.detail_request += 1
        if self.detail_task is None or self.detail_task.done():
            self.detail_task = self.task(self.load_selection())
        return self.detail_task

    async def load_selection(self):
        while True:
            # Key repeat is much faster than reading a record again.
            await asyncio.sleep(0.075)
            request = self.detail_request
            view, identity, generation = self.view, self.navigation.selected, self.generation
            if not view or not identity or self.back_stack:
                return
            try:
                detail = await asyncio.to_thread(view.detail, identity)
                error = None
            except (ValueError, OSError) as exc:
                detail, error = None, str(exc)
            if (
                request == self.detail_request
                and generation == self.generation
                and view is self.view
                and identity == self.navigation.selected
                and not self.back_stack
            ):
                if detail is not None:
                    self.install_detail(detail)
                else:
                    self.status = error
                    self.application.invalidate()
            if request == self.detail_request:
                return

    def select(self, identity):
        if self.view is None or identity not in self.navigation.by_id:
            raise ValueError(f"{identity} is not in the tree")
        self.navigation.selected = identity
        self.navigation.follow = False
        self.navigation.active_only = False
        self.navigation.focus = None
        self.navigation.update(self.view.snapshot)
        return self.request_detail()

    def task(self, coro):
        return self.application.create_background_task(coro)

    # --- commands ---------------------------------------------------------------------------------------------------

    def accept_command(self, buffer):
        command = buffer.text
        buffer.text = ""
        self.task(self.execute(command))
        return True

    async def execute(self, command):
        try:
            parts = shlex.split(command)
            if not parts:
                return
            action, args = parts[0], parts[1:]
            handlers = {"diff": self.show_diff, "help": self.show_help, "node": self.select_node, "quit": self.quit}
            if action not in handlers:
                raise ValueError(f"no command {action}; :help lists them")
            await handlers[action](args)
        except (ValueError, OSError, LookupError) as exc:
            self.status = str(exc)
        self.application.layout.focus(self.tree_window)
        self.application.invalidate()

    async def quit(self, args):
        self.application.exit()

    async def select_node(self, args):
        if len(args) != 1:
            raise ValueError("Use :node ID")
        await self.select(args[0])

    async def show_diff(self, args):
        if self.view is None or self.navigation.selected is None:
            raise ValueError("select an Episode first")
        folder = self.view.folders.get(self.navigation.selected)
        if folder is None:
            raise ValueError("the selected Episode's folder is not on disk")
        numbers = [int(word.lstrip("v")) for word in args]
        if len(numbers) not in (1, 2):
            raise ValueError("Use :diff A [B]; without B, against the folder as it stands")
        lines = await asyncio.to_thread(diff_versions, folder, numbers[0], numbers[1] if len(numbers) == 2 else None)
        self.open_panel(Detail(f"diff {args}", "diff", f"{folder.name}: diff {' '.join(args)}", {"diff": lines}))

    async def show_help(self, args):
        self.open_panel(
            Detail(
                "help",
                "help",
                "Pane commands",
                {
                    "commands": [
                        ":node ID — select an Episode's run (or folder)",
                        ":diff A [B] — the selected folder's version A against B, or against the folder as it stands",
                        "n / p — next or previous section: record, shown next, versions",
                        "z — focus the selected subtree; u — the enclosing one; Space — show or hide the sections",
                        "f — follow the Episode at work; a — show only Episodes at work",
                        "Enter on a child — select it; Backspace — back from a diff or help",
                        "q / :quit / Ctrl-C — close the panes",
                    ]
                },
            )
        )

    def open_panel(self, detail):
        if self.detail:
            self.back_stack.append(self.detail)
        self.install_detail(detail)

    # --- keys -------------------------------------------------------------------------------------------------------

    def bindings(self):
        keys = KeyBindings()
        browsing = ~has_focus(self.command)

        @keys.add("c-c")
        @keys.add("q", filter=browsing)
        def close(event):
            event.app.exit()

        @keys.add("escape")
        def escape(event):
            if event.app.layout.has_focus(self.tree_window):
                event.app.exit()
            else:
                event.app.layout.focus(self.tree_window)

        @keys.add("tab")
        def tab(event):
            panes = [self.tree_window]
            if self.detail_visible:
                panes.extend([self.details, self.links_window])
            panes.append(self.command)
            index = next((i for i, p in enumerate(panes) if event.app.layout.has_focus(p)), 0)
            event.app.layout.focus(panes[(index + 1) % len(panes)])

        @keys.add(":", filter=browsing)
        def prompt(event):
            event.app.layout.focus(self.command)

        @keys.add("up", filter=has_focus(self.tree_window))
        @keys.add("down", filter=has_focus(self.tree_window))
        def move(event):
            self.navigation.move(-1 if event.key_sequence[0].key == "up" else 1)
            self.request_detail()

        @keys.add("left", filter=has_focus(self.tree_window))
        @keys.add("right", filter=has_focus(self.tree_window))
        def fold(event):
            (self.navigation.collapse if event.key_sequence[0].key == "left" else self.navigation.expand)()
            self.request_detail()

        @keys.add("enter", filter=has_focus(self.tree_window))
        def sections(event):
            self.detail_visible = True
            event.app.layout.focus(self.details)

        @keys.add("up", filter=has_focus(self.links_window))
        @keys.add("down", filter=has_focus(self.links_window))
        def link_move(event):
            delta = -1 if event.key_sequence[0].key == "up" else 1
            self.link_index = max(0, min(len(self.detail.links) - 1, self.link_index + delta)) if self.detail else 0

        @keys.add("enter", filter=has_focus(self.links_window))
        def link_open(event):
            if self.detail and self.detail.links:
                self.task(self.execute("node " + shlex.quote(self.detail.links[self.link_index].identity)))

        @keys.add("backspace", filter=browsing)
        def back(event):
            if self.back_stack:
                self.install_detail(self.back_stack.pop())

        @keys.add("n", filter=browsing)
        @keys.add("p", filter=browsing)
        def page(event):
            if self.detail and self.detail.sections:
                self.remember_scroll()
                self.page = (self.page + (1 if event.data == "n" else -1)) % len(self.detail.sections)
                self.draw_detail()

        @keys.add(" ", filter=browsing)
        def toggle_detail(event):
            self.detail_visible = not self.detail_visible
            event.app.layout.focus(self.tree_window)

        @keys.add("z", filter=browsing)
        def focus(event):
            self.navigation.focus_selected()

        @keys.add("u", filter=browsing)
        def parent(event):
            self.navigation.up()

        @keys.add("f", filter=browsing)
        def follow(event):
            self.navigation.follow = not self.navigation.follow
            self.task(self.refresh())

        @keys.add("a", filter=browsing)
        def active_only(event):
            self.navigation.active_only = not self.navigation.active_only
            self.navigation.focus = None
            visible = [node.identity for node, _ in self.navigation.visible()]
            if self.navigation.selected not in visible and visible:
                self.navigation.selected = visible[0]
            self.request_detail()

        return keys

    def run(self):
        return self.application.run(pre_run=lambda: self.task(self.watch()))
