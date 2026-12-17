"""The slash commands of the ``openchia`` interface: one table, read by help, completion and dispatch.

Every command acts on an Episode: its folder and parts, its versions, its runs
and their record, or the library a designer copies from. No command marks an
Episode done, stops one, or approves or forbids a choice; only each Episode's
own yield estimator and stop rule end it. ``handler`` names the function in
``openchia_cli.openchia_commands.HANDLERS`` that carries the command out.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CommandDef:
    name: str  # without the slash: "open"
    description: str
    category: str
    handler: str  # key in openchia_commands.HANDLERS
    args_hint: str = ""
    aliases: tuple[str, ...] = ()
    subcommands: tuple[str, ...] = ()


COMMAND_REGISTRY: list[CommandDef] = [
    # The folder and its parts
    CommandDef("open", "Open an Episode folder; plain words then go to its designing Episode", "Folder",
               "open", "<folder>"),
    CommandDef("edit", "Edit a part of the open folder in $EDITOR (goal, task, credit, yield_estimator, settings, "
               "messages/<file>, episode)", "Folder", "edit", "<part>",
               subcommands=("goal", "task", "credit", "yield_estimator", "settings", "messages", "episode")),
    CommandDef("save", "Save the folder as it stands as a version made by the human", "Folder", "save",
               '"<what changed>"'),
    CommandDef("versions", "Show the open folder's version tree", "Folder", "versions"),
    CommandDef("diff", "Compare two versions (default: the folder as it stands against the version it holds)",
               "Folder", "diff", "[a] [b]"),
    CommandDef("use", "Check out version n into the folder; earlier text is never lost", "Folder", "use", "<n>"),
    CommandDef("test", "Run the folder checks, prebuilt tests and graders on the current version and attach them",
               "Folder", "test", "[static|scripted|graders]", subcommands=("static", "scripted", "graders")),
    # The Episodes at work
    CommandDef("design", "Start or continue the designing Episode on the open folder; the words are its message",
               "Episodes", "design", "[words]"),
    CommandDef("run", "Start a GPAL run of a task file in its own process, and follow it", "Episodes", "run",
               "<task-file> [dir]"),
    CommandDef("continue", "Continue a run that was cut off, from its record", "Episodes", "continue", "[dir]"),
    CommandDef("watch", "Follow a run's record as its Episodes make their goes", "Episodes", "watch", "<dir>"),
    CommandDef("record", "An Episode's goes, credit, fits, stop and report, from the record", "Episodes",
               "record", "[episode]"),
    # The library
    CommandDef("library", "Browse the function_library shelves", "Library", "library", "[type]"),
    CommandDef("copy", "Copy a library entry into the open folder, saved as a version", "Library", "copy",
               "<shelf/entry> [as <path>]"),
    # Sessions and set-up
    CommandDef("resume", "Pick up an earlier session: a run directory, or a folder with its version tree",
               "Session", "resume", "[n|dir|folder]"),
    CommandDef("model", "Show or set the model the runs are given", "Setup", "model", "[url name [effort]]"),
    CommandDef("setup", "Show or set a run setting: the model, GPAL_TERMINAL, GPAL_WORKING_DIRECTORY", "Setup",
               "setup", "[name value]"),
    CommandDef("doctor", "Check that the run settings are complete and the working folder is there", "Setup",
               "doctor"),
    # The shell itself
    CommandDef("help", "Show the commands", "Shell", "help"),
    CommandDef("quit", "Close the interface; a run goes on in its own process", "Shell", "quit",
               aliases=("exit",)),
]


def _index() -> dict[str, CommandDef]:
    found: dict[str, CommandDef] = {}
    for command in COMMAND_REGISTRY:
        for name in (command.name, *command.aliases):
            found[name] = command
    return found


_BY_NAME = _index()

# "/name" -> description, for completion and help; aliases included.
COMMANDS: dict[str, str] = {f"/{name}": command.description for name, command in _BY_NAME.items()}
# "/name" -> the words that may follow it, for completion.
SUBCOMMANDS: dict[str, list[str]] = {
    f"/{name}": list(command.subcommands) for name, command in _BY_NAME.items() if command.subcommands
}


def resolve_command(name: str) -> CommandDef | None:
    """The command a typed name means, with or without its slash, in any case; None when there is none."""

    return _BY_NAME.get(name.lower().lstrip("/"))


def help_lines() -> list[str]:
    """One line per command, grouped by category, in the table's order."""

    lines: list[str] = []
    category = None
    for command in COMMAND_REGISTRY:
        if command.category != category:
            category = command.category
            lines.append(f"{category}:")
        hint = f" {command.args_hint}" if command.args_hint else ""
        alias = f" (also /{', /'.join(command.aliases)})" if command.aliases else ""
        lines.append(f"  /{command.name}{hint} — {command.description}{alias}")
    return lines
