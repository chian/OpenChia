"""Is a number in what a command printed, or only in what was typed to make it?

An Episode that credits a reported number needs to know the number came out
of a command that ran. A number that also stands in that command's own text
was written there, so its being printed shows nothing.

A number matches a written number when they are equal at the precision the
writing gave: 0.5 is shown by "0.5" and "0.50", not by "0.51" and not by
"0.5123" (that is a different number).
"""

import re
from decimal import Decimal, InvalidOperation

_NUMBER = re.compile(r"(?<![\w.])[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?(?![\w])")


def _written_numbers(text):
    found = []
    for token in _NUMBER.findall(text):
        try:
            found.append(Decimal(token))
        except InvalidOperation:
            continue
    return found


def _as_decimal(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"a number is needed, got {value!r}")
    return Decimal(repr(value))


def where_printed(value, commands):
    """Every output line of every command that shows `value`.

    `commands` is [{"command": text, "exit_code", "output"}, ...]. Each line
    found is {"command": index in `commands`, "line": the output line,
    "also_in_command_text": whether the command's own text holds the number}.
    """
    wanted = _as_decimal(value)
    shown = []
    for index, command in enumerate(commands):
        in_text = wanted in _written_numbers(command.get("command", ""))
        for line in command.get("output", "").splitlines():
            if wanted in _written_numbers(line):
                shown.append({"command": index, "line": line, "also_in_command_text": in_text})
    return shown


def traced(value, goes):
    """The first output line in `goes` where a command printed `value` and its own text does not hold it.

    `goes` is [{"commands": [...]}, ...]. Answers {"traced": True, "go",
    "command", "line"} or {"traced": False, "why": plain words}.
    """
    only_in_text = False
    for go_index, go in enumerate(goes):
        for found in where_printed(value, go.get("commands", [])):
            if found["also_in_command_text"]:
                only_in_text = True
                continue
            return {"traced": True, "go": go_index, "command": found["command"], "line": found["line"]}
    if only_in_text:
        return {
            "traced": False,
            "why": f"{value} was printed only by commands whose own text already held it, so it was written there",
        }
    return {"traced": False, "why": f"{value} was never printed by a command that ran"}


def printed_by(value, goes, go, command):
    """Whether that one command of that go printed `value` and its own text does not hold it.

    `goes` is [{"commands": [...]}, ...]; `go` and `command` count from 0.
    Answers {"printed": True, "line"} or {"printed": False, "why": plain words}.
    The same number printed by another command of the run does not count.
    """
    if isinstance(go, bool) or not isinstance(go, int) or not 0 <= go < len(goes):
        return {"printed": False, "why": f"there is no go {go!r}; the run has {len(goes)} goes, counted from 0"}
    commands = goes[go].get("commands", [])
    if isinstance(command, bool) or not isinstance(command, int) or not 0 <= command < len(commands):
        return {
            "printed": False,
            "why": f"go {go} has no command {command!r}; it ran {len(commands)} commands, counted from 0",
        }
    shown = where_printed(value, [commands[command]])
    if not shown:
        return {"printed": False, "why": f"command {command} of go {go} did not print {value}"}
    if shown[0]["also_in_command_text"]:
        return {
            "printed": False,
            "why": f"command {command} of go {go} printed {value} but its own text already holds it, so it was written there",
        }
    return {"printed": True, "line": shown[0]["line"]}


def numbers_in(value, path=()):
    """Every number inside a JSON value, as (path, number).

    A path is the tuple of keys and list positions leading to it. Numbers
    inside strings are text, not numbers, and booleans are not numbers.
    """
    if isinstance(value, bool):
        return []
    if isinstance(value, (int, float)):
        return [(path, value)]
    if isinstance(value, dict):
        return [found for key, item in value.items() for found in numbers_in(item, path + (key,))]
    if isinstance(value, (list, tuple)):
        return [found for position, item in enumerate(value) for found in numbers_in(item, path + (position,))]
    return []
