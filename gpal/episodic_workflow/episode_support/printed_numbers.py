"""Is a number in what a command of the run printed, or only in what was typed or written?

An Episode that credits a reported number needs to know the number came out
of a command that ran. Only the library's terminal tools run a command of the
run, so a go's commands are read from the tool calls the run recorded for it,
never from what the go's own outcome says it ran: an outcome is written by the
Episode's task, and a function written in the Episode's own folder runs
nothing through the run's terminal, whatever it is named. A number that also
stands in a command's own text was written there, so its being printed shows
nothing.

A number matches a written number when they are equal at the precision the
writing gave: 0.5 is shown by "0.5" and "0.50", not by "0.51" and not by
"0.5123" (that is a different number).

A report gives a number for a claim in row form: an object holding "claim",
"value" and "go", the go whose commands to look in. It may also name the
command, but need not: a report is code written before any run, and working
out which command of a go printed a number is where such code goes wrong, so
``printed_by`` finds that command itself. ``row_forms`` finds every such
object in a report, wherever it stands, so the parent that counts rows and the
check that tells a designer whether a report holds any find the same ones.

A whole number of any size is a finite number here, and is written out in
full wherever it is named: a report may hold 10**400, and nothing here raises
on it, inside the goes or as the value asked about.

Goes and commands are counted from 1, as the record counts them.
"""

import math
import re
import reprlib
from collections.abc import Mapping
from decimal import Decimal, InvalidOperation

from gpal.episodic_workflow.episode_support.sitting import sitting
from gpal.episodic_workflow.episode_support.terminal_command import run_command


def _library_name(function):
    return f"{function.__module__}.{function.__qualname__}"


_RUN_COMMAND = _library_name(run_command)
_SITTING = _library_name(sitting)

# The tools whose recorded returns are commands of the run, by the name a
# recorded call carries under "library".
TERMINAL_TOOLS = (_RUN_COMMAND, _SITTING)

_NUMBER = re.compile(r"(?<![\w.])[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?(?![\w])")

# The notice the terminal puts where it cut long output
# (tools/tool_output_truncate.py); its counts are not printed numbers.
_CUT_NOTICE = re.compile(
    r"(?:\.\.\. )?\[[A-Z ]+ TRUNCATED - [\d,]+ \w+ omitted out of [\d,]+ total\](?: \.\.\.)?"
)


class _Said(reprlib.Repr):
    """How a value is named in plain words: briefly, and a whole number of any size exactly.

    ``repr`` refuses an int longer than ``sys.get_int_max_str_digits()``;
    Decimal writes every int out.
    """

    def repr_int(self, x, level):
        return str(Decimal(x))


_said = _Said().repr


def _written_numbers(text):
    found = []
    for token in _NUMBER.findall(text):
        try:
            found.append(Decimal(token))
        except InvalidOperation:
            continue
    return found


def _is_number(value):
    if isinstance(value, bool):
        return False
    # math.isfinite turns an int into a float and overflows past about 10**308.
    return isinstance(value, int) or (isinstance(value, float) and math.isfinite(value))


def _as_decimal(value):
    if not _is_number(value):
        raise TypeError(f"a finite number is needed, got {_said(value)}")
    return Decimal(value) if isinstance(value, int) else Decimal(repr(value))


def _is_count(value):
    return isinstance(value, int) and not isinstance(value, bool)


def _command(entry):
    """``entry`` as {"command", "exit_code", "output"} with text where text belongs; None when it is not a command."""
    if not isinstance(entry, dict):
        return None
    text = entry.get("command")
    output = entry.get("output")
    exit_code = entry.get("exit_code")
    return {
        "command": text if isinstance(text, str) else "",
        "exit_code": exit_code if _is_count(exit_code) else None,
        "output": output if isinstance(output, str) else "",
    }


def _readable(output):
    """The output without the terminal's cut notice, and whether it was cut.

    A line break stands where the notice stood, so digits cut off on its two
    sides are not read as one number.
    """
    kept, cuts = _CUT_NOTICE.subn("\n", output)
    return kept, cuts > 0


def _returned_commands(call):
    returned = call["returned"]
    if call.get("library") == _RUN_COMMAND:
        return [returned]
    ran = returned.get("commands") if isinstance(returned, dict) else None
    return ran if isinstance(ran, list) else []


def commands_of(go_entry):
    """The commands a go ran through the library's terminal tools, in the order they ran.

    ``go_entry`` is one entry of a run's goes: {"go", "outcome", "calls"}. A
    recorded call that came back from run_command gives its return; one that
    came back from a sitting gives each command of its "commands". Every
    other call gives none, whatever the tool is named.
    """
    calls = go_entry.get("calls") if isinstance(go_entry, dict) else None
    if not isinstance(calls, list):
        return []
    found = []
    for call in calls:
        if not isinstance(call, dict) or "returned" not in call or call.get("library") not in TERMINAL_TOOLS:
            continue
        for entry in _returned_commands(call):
            command = _command(entry)
            if command is not None:
                found.append(command)
    return found


def where_printed(value, commands):
    """Every output line of every command that shows `value`.

    `commands` is [{"command": text, "exit_code", "output"}, ...]. Each line
    found is {"command": its place in `commands`, counted from 1, "line": the
    output line, "also_in_command_text": whether the command's own text holds
    the number}. The terminal's notice where it cut long output is not read.
    """
    wanted = _as_decimal(value)
    shown = []
    for place, entry in enumerate(commands if isinstance(commands, list) else [], start=1):
        command = _command(entry)
        if command is None:
            continue
        in_text = wanted in _written_numbers(command["command"])
        for line in _readable(command["output"])[0].splitlines():
            if wanted in _written_numbers(line):
                shown.append({"command": place, "line": line, "also_in_command_text": in_text})
    return shown


def traced(value, goes):
    """The first output line in `goes` where a command printed `value` and its own text does not hold it.

    `goes` is a run's goes, one {"go", "outcome", "calls"} per go in order.
    Answers {"traced": True, "go", "command", "line"}, both counted from 1,
    or {"traced": False, "why": plain words}.
    """
    if not _is_number(value):
        return {"traced": False, "why": f"{_said(value)} is not a number"}
    only_in_text = False
    for go, entry in enumerate(goes if isinstance(goes, list) else [], start=1):
        for found in where_printed(value, commands_of(entry)):
            if found["also_in_command_text"]:
                only_in_text = True
                continue
            return {"traced": True, "go": go, "command": found["command"], "line": found["line"]}
    if only_in_text:
        return {
            "traced": False,
            "why": f"{_said(value)} was printed only by commands whose own text already held it, so it was written there",
        }
    return {"traced": False, "why": f"{_said(value)} was never printed by a command the library's terminal tools ran"}


_PRINT_LESS = "so print less, for example only the lines that hold the number"


def _printed(line, command_number, chosen):
    return {
        "printed": True,
        "line": line,
        "command_number": command_number,
        "command": chosen["command"],
        "exit_code": chosen["exit_code"],
    }


def _named(places):
    """The commands at `places` in words: command 2, commands 2 and 3, commands 1, 2 and 4."""
    if len(places) == 1:
        return f"command {places[0]}"
    return "commands " + ", ".join(map(str, places[:-1])) + f" and {places[-1]}"


def _the_named_command(value, ran, go, command):
    """Whether command `command` of go `go`, whose commands are `ran`, printed `value` and its own text does not hold it."""
    if not _is_count(command):
        return {"printed": False, "why": f"command {_said(command)} is not a whole number; commands are counted from 1"}
    if not 1 <= command <= len(ran):
        return {
            "printed": False,
            "why": f"go {go} has no command {_said(command)}; it ran {len(ran)} commands through the library's "
            "terminal tools, counted from 1",
        }
    chosen = ran[command - 1]
    shown = where_printed(value, [chosen])
    if not shown:
        if _readable(chosen["output"])[1]:
            return {
                "printed": False,
                "why": f"command {command} of go {go} did not print {_said(value)} where its output can be read: its "
                f"output was cut and the middle left out, {_PRINT_LESS}",
            }
        return {"printed": False, "why": f"command {command} of go {go} did not print {_said(value)}"}
    if shown[0]["also_in_command_text"]:
        return {
            "printed": False,
            "why": f"command {command} of go {go} printed {_said(value)} but its own text already holds it, so it was "
            "written there",
        }
    return _printed(shown[0]["line"], command, chosen)


def _the_last_command(value, ran, go):
    """The last of go `go`'s commands `ran` that printed `value` and whose own text does not hold it."""
    only_in_text = []
    cut = []
    for place in range(len(ran), 0, -1):
        chosen = ran[place - 1]
        shown = where_printed(value, [chosen])
        if shown and not shown[0]["also_in_command_text"]:
            return _printed(shown[0]["line"], place, chosen)
        if shown:
            only_in_text.insert(0, place)
        elif _readable(chosen["output"])[1]:
            cut.insert(0, place)
    if not ran:
        return {
            "printed": False,
            "why": f"go {go} ran no command through the library's terminal tools, so nothing printed {_said(value)}",
        }
    commands = "1 command" if len(ran) == 1 else f"{len(ran)} commands"
    why = f"go {go} ran {commands} through the library's terminal tools, counted from 1, and none printed {_said(value)}"
    if only_in_text:
        its = "its" if len(only_in_text) == 1 else "their"
        why += (
            f" other than in its own text: {_named(only_in_text)} printed it but {its} own text already holds it, "
            "so it was written there"
        )
    if cut:
        output, was = ("output", "was") if len(cut) == 1 else ("outputs", "were")
        why += f"; the {output} of {_named(cut)} {was} cut and the middle left out, {_PRINT_LESS}"
    return {"printed": False, "why": why}


def printed_by(value, goes, go, command=None):
    """Whether a command of that go printed `value` and its own text does not hold it.

    `goes` is a run's goes, one {"go", "outcome", "calls"} per go in order;
    `go` counts from 1. With `command`, also counted from 1, the answer is
    for that one command, the k-th of commands_of that go. With none, it is
    for the last command of that go that printed `value` and whose own text
    does not hold it. Answers {"printed": True, "line", "command_number":
    which command of the go, from 1, "command": its text, "exit_code"} or
    {"printed": False, "why": plain words}. The same number printed in
    another go does not count.
    """
    if not _is_number(value):
        return {"printed": False, "why": f"{_said(value)} is not a number"}
    entries = goes if isinstance(goes, list) else []
    if not _is_count(go):
        return {"printed": False, "why": f"go {_said(go)} is not a whole number; goes are counted from 1"}
    if not 1 <= go <= len(entries):
        return {"printed": False, "why": f"there is no go {_said(go)}; the run made {len(entries)} goes, counted from 1"}
    ran = commands_of(entries[go - 1])
    if command is None:
        return _the_last_command(value, ran, go)
    return _the_named_command(value, ran, go, command)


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


# The keys an object written in row form holds; it may also hold "command".
ROW_KEYS = ("claim", "value", "go")

# Marks, on the walk's stack, the point where a container's own items are done.
_LEFT = object()


def row_forms(value):
    """Every object inside `value` written in row form, in the order found.

    An object is in row form when it holds the keys "claim", "value" and
    "go"; "command" may stand beside them and need not, other keys do not
    matter, and nothing here judges what any of them hold. Each is returned
    as {"claim", "value", "go", "command": as given, or None, "at": the tuple
    of keys and list positions leading to it}, ``()`` when `value` itself is
    one. A row form inside another is found too, after it.

    The walk keeps its own stack rather than recursing, and does not enter a
    container it is already inside, so no depth or shape of `value` makes it
    raise.
    """
    found = []
    inside = set()
    stack = [(value, ())]
    while stack:
        item, at = stack.pop()
        if item is _LEFT:
            inside.discard(at)
            continue
        if not isinstance(item, (Mapping, list, tuple)) or id(item) in inside:
            continue
        if isinstance(item, Mapping):
            items = list(item.items())
            if all(key in item for key in ROW_KEYS):
                found.append({**{key: item[key] for key in ROW_KEYS}, "command": item.get("command"), "at": at})
        else:
            items = list(enumerate(item))
        inside.add(id(item))
        stack.append((_LEFT, id(item)))
        stack.extend((child, at + (key,)) for key, child in reversed(items))
    return found
