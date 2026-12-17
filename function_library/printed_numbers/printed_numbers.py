"""Is a number in what a command of the run printed, or only in what was typed or written?

An Episode that credits a reported number needs to know the number came out
of a command that ran. Only the library's terminal tools run a command of the
run, so a go's commands are read from the tool calls the run recorded for it,
never from what the go's own outcome says it ran: an outcome is written by the
Episode's task, and a function written in the Episode's own folder runs
nothing through the run's terminal, whatever it is named, unless it is the
folder's own copy of run_command in its support, which a run records as
``support.terminal_command.run_command``. A call is known by its module's last
name and its own name (``terminal_command.run_command``), so such a copy, and
this module's own copy in a folder's support, count as the library's do.

A number shown on an output line was written in the command, not worked out
by it, when either of two things holds:

  the line is in the command's text   the line, with the space around it
                                      removed, stands whole in the command's
                                      own text, not inside a longer word or
                                      number: an echo, or a print of fixed
                                      words, as `echo "count: 2"`;
  a long number is in the text        the number as the line writes it has
                                      LONG (3) or more digits and the
                                      command's own text holds it written the
                                      same way, as a script that holds 0.142
                                      and prints 0.142.

Otherwise the command printed it. A one- or two-digit number turns up in the
text of nearly any real script (an index, a rounding, a parameter), so its
standing there shows nothing: a script that counts the values above 2.0 and
prints `count above 2.0: 2` worked that 2 out, wherever else a 2 stands in it.
(A run counted 2 results above a threshold with a long script, and the count
was refused as written there because a 2 stood somewhere in the script, so the
run held no credit for what it measured.) The writing matters too: a command
whose text holds 200.0 and that prints 200 printed it. A line that is nothing
but the number stands whole in any text holding that number on its own, so a
count is best printed with words beside it. Every line a command printed is
looked at, and a number counts when any one line shows it worked out.

``where_printed`` says of each line which of the two holds; ``printed_in``
gives the answer for one command, with the reason a number does not count in
one sentence that names which way it was written there and ends with what
would count; ``printed_by`` and the root's enter both answer through it, so
every caller holds the same rule and says it in the same words.

A number matches a written number when they are equal at the precision the
writing gave: 0.5 is shown by "0.5" and "0.50", not by "0.51" and not by
"0.5123" (that is a different number).

A report gives a number for a measure in row form: an object holding "measure",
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

from function_library.commands.terminal_command import run_command


def _library_name(function):
    return f"{function.__module__}.{function.__qualname__}"


_RUN_COMMAND = _library_name(run_command)

# The tools whose recorded returns are commands of the run, by the name a
# recorded call carries under "library".
TERMINAL_TOOLS = (_RUN_COMMAND,)


def _key(name):
    """The module's last name and the function's own name in a recorded name; None for what is no dotted name."""
    if not isinstance(name, str) or "." not in name:
        return None
    return ".".join(name.rsplit(".", 2)[-2:])


_TERMINAL_KEYS = frozenset(_key(name) for name in TERMINAL_TOOLS)

_NUMBER = re.compile(r"(?<![\w.])[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?(?![\w])")

# A number written with this many digits or more, and held written the same way in the command's own text, was
# written there: a shorter one turns up in the text of nearly any script.
LONG = 3

# How a line that shows a number tells that the number was written in the command, each named in what
# where_printed returns: the line stands whole in the command's text, or a number of LONG or more digits does.
LINE_IN_TEXT, LONG_NUMBER_IN_TEXT = "line_in_command_text", "long_number_in_command_text"
WRITTEN = "written_in_command"

# What counts, said at the end of every reason a number does not.
WHAT_COUNTS = "a command that works the number out and prints it counts"

# The longest a line is quoted in a reason.
_QUOTED = 120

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


def _written(text):
    """Every number written in ``text``: (its value, how it is written, without a leading plus)."""
    found = []
    for token in _NUMBER.findall(text):
        try:
            found.append((Decimal(token), token.lstrip("+")))
        except InvalidOperation:
            continue
    return found


def _written_numbers(text):
    return [value for value, _ in _written(text)]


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


def commands_of(go_entry):
    """The commands ``go_entry`` (one {"go", "outcome", "calls"} of the goes read_from_child is handed) ran through
    run_command, in order, each {"command", "exit_code", "output"}; a call of another tool gives none. For example,
    for a go whose one call was run_command("python3 count.py"), [{"command": "python3 count.py", "exit_code": 0,
    "output": "rows above 2.0: 7"}].
    """
    calls = go_entry.get("calls") if isinstance(go_entry, dict) else None
    if not isinstance(calls, list):
        return []
    found = []
    for call in calls:
        if not isinstance(call, dict) or "returned" not in call or _key(call.get("library")) not in _TERMINAL_KEYS:
            continue
        command = _command(call["returned"])
        if command is not None:
            found.append(command)
    return found


def _is_word(character):
    return character.isalnum() or character == "_"


def _digits(writing):
    return sum(character.isdigit() for character in writing)


def _stands_whole_in(line, text):
    """Whether `line`, the space around it removed, stands in `text` whole: not inside a longer word or number.

    So the line "3" does not stand in "python3", nor "2" in "2.0" or "20".
    """
    kept = line.strip()
    if not kept:
        return False
    before = r"(?<![\w.])" if kept[0].isdigit() else r"(?<!\w)" if _is_word(kept[0]) else ""
    after = r"(?!\w|\.\d)" if kept[-1].isdigit() else r"(?!\w)" if _is_word(kept[-1]) else ""
    return re.search(before + re.escape(kept) + after, text) is not None


def where_printed(value, commands):
    """The output lines that show the number ``value`` in ``commands``, a list of what run_command returned (each
    {"command", "exit_code", "output"}): a list, empty when none does, of {"command": its place in ``commands``, from
    1, "line", "line_in_command_text": the line stands whole in the command's text, "long_number_in_command_text":
    the number has three or more digits and that text holds it written the same way, "written_in_command": either,
    so it was written there, not worked out}. A ``value`` that is not a finite number raises TypeError. For example
    where_printed(7, [{"command": "python3 count.py", "exit_code": 0, "output": "rows: 7"}]) gives
    [{"command": 1, "line": "rows: 7", "line_in_command_text": False, "long_number_in_command_text": False,
    "written_in_command": False}].

    The keys are LINE_IN_TEXT, LONG_NUMBER_IN_TEXT and WRITTEN; three digits is
    LONG. The terminal's notice where it cut long output is not read. The
    commands of a recorded go, as ``commands_of`` gives them, are such a list.
    """
    wanted = _as_decimal(value)
    shown = []
    for place, entry in enumerate(commands if isinstance(commands, list) else [], start=1):
        command = _command(entry)
        if command is None:
            continue
        text = command["command"]
        in_text = {writing for number, writing in _written(text) if number == wanted}
        for line in _readable(command["output"])[0].splitlines():
            writings = {writing for number, writing in _written(line) if number == wanted}
            if not writings:
                continue
            line_in_text = _stands_whole_in(line, text)
            long_in_text = all(writing in in_text and _digits(writing) >= LONG for writing in writings)
            shown.append(
                {
                    "command": place,
                    "line": line,
                    LINE_IN_TEXT: line_in_text,
                    LONG_NUMBER_IN_TEXT: long_in_text,
                    WRITTEN: line_in_text or long_in_text,
                }
            )
    return shown


def _quoted(line):
    kept = line.strip()
    return kept if len(kept) <= _QUOTED else kept[: _QUOTED - 3] + "..."


def _how_written(found, value):
    """How a line that shows `value` shows it written in the command, as words that follow "printed it only"."""
    if found[LINE_IN_TEXT]:
        return f'on the line "{_quoted(found["line"])}", which stands whole in its own text'
    wanted = _as_decimal(value)
    writing = next(writing for number, writing in _written(found["line"]) if number == wanted)
    return f"as {writing}, a number of {LONG} or more digits that its own text holds written the same way"


def traced(value, goes):
    """The first output line in ``goes`` (one {"go", "outcome", "calls"} per go, in order) where a command printed
    ``value`` worked out, not written in its own text: {"traced": True, "go", "command", "line"}, go and command
    counted from 1, or {"traced": False, "why"}. For example, for the goes printed_by shows, traced(7, goes) gives {"traced": True, "go": 2, "command": 1, "line": "rows above 2.0: 7"}.
    """
    if not _is_number(value):
        return {"traced": False, "why": f"{_said(value)} is not a number"}
    written = None
    for go, entry in enumerate(goes if isinstance(goes, list) else [], start=1):
        for found in where_printed(value, commands_of(entry)):
            if found[WRITTEN]:
                written = written or (go, found)
                continue
            return {"traced": True, "go": go, "command": found["command"], "line": found["line"]}
    if written is not None:
        go, found = written
        return {
            "traced": False,
            "why": f"{_said(value)} was printed only where it was written in the command: command {found['command']} "
            f"of go {go} printed it only {_how_written(found, value)}; {WHAT_COUNTS}",
        }
    return {
        "traced": False,
        "why": f"{_said(value)} was never printed by a command the library's terminal tools ran; {WHAT_COUNTS}",
    }


_PRINT_LESS = "so print less, for example only the lines that hold the number"


def printed_in(value, command, called, then=WHAT_COUNTS):
    """Whether one command printed `value` worked out, not written in its own text, and if not, why in one sentence.

    `command` is {"command", "exit_code", "output"}; `called` names it in the
    reason ("command 2 of go 3"), and `then` says what would count, after the
    facts. Answers {"printed": True, "line": the first line that shows it
    worked out} or {"printed": False, "why"}: that the command did not print
    it, did not print it where its output can be read because the output was
    cut, or printed it only where it was written there, saying which of the
    two ways (the line stands whole in its text, or a number of LONG or more
    digits does).
    """
    if not _is_number(value):
        return {"printed": False, "why": f"{_said(value)} is not a number"}
    shown = where_printed(value, [command])
    worked_out = [found for found in shown if not found[WRITTEN]]
    if worked_out:
        return {"printed": True, "line": worked_out[0]["line"]}
    said = _said(value)
    if shown:
        return {
            "printed": False,
            "why": f"{called} printed {said} only {_how_written(shown[0], value)}, so it was written there, not "
            f"worked out; {then}",
        }
    entry = _command(command)
    if entry is not None and _readable(entry["output"])[1]:
        return {
            "printed": False,
            "why": f"{called} did not print {said} where its output can be read: its output was cut and the middle "
            f"left out, {_PRINT_LESS}",
        }
    return {"printed": False, "why": f"{called} did not print {said}; {then}"}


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
    """Whether command `command` of go `go`, whose commands are `ran`, printed `value` worked out."""
    if not _is_count(command):
        return {"printed": False, "why": f"command {_said(command)} is not a whole number; commands are counted from 1"}
    if not 1 <= command <= len(ran):
        return {
            "printed": False,
            "why": f"go {go} has no command {_said(command)}; it ran {len(ran)} commands through the library's "
            "terminal tools, counted from 1",
        }
    chosen = ran[command - 1]
    found = printed_in(value, chosen, f"command {command} of go {go}")
    if not found["printed"]:
        return found
    return _printed(found["line"], command, chosen)


# How the reason for a go names the commands that printed a number only where it was written, by the way it was.
_WRITTEN_AS = {
    LINE_IN_TEXT: "only on a line that stands whole in {its} own text",
    LONG_NUMBER_IN_TEXT: f"only as a number of {LONG} or more digits that {{its}} own text holds written the same way",
}


def _the_last_command(value, ran, go):
    """The last of go `go`'s commands `ran` that printed `value` worked out."""
    written = {LINE_IN_TEXT: [], LONG_NUMBER_IN_TEXT: []}
    cut = []
    for place in range(len(ran), 0, -1):
        chosen = ran[place - 1]
        shown = where_printed(value, [chosen])
        worked_out = [found for found in shown if not found[WRITTEN]]
        if worked_out:
            return _printed(worked_out[0]["line"], place, chosen)
        if shown:
            written[LINE_IN_TEXT if shown[0][LINE_IN_TEXT] else LONG_NUMBER_IN_TEXT].insert(0, place)
        elif _readable(chosen["output"])[1]:
            cut.insert(0, place)
    if not ran:
        return {
            "printed": False,
            "why": f"go {go} ran no command through the library's terminal tools, so nothing printed "
            f"{_said(value)}; {WHAT_COUNTS}",
        }
    commands = "1 command" if len(ran) == 1 else f"{len(ran)} commands"
    why = f"go {go} ran {commands} through the library's terminal tools, counted from 1, and none printed {_said(value)}"
    clauses = [
        f"{_named(places)} printed it " + _WRITTEN_AS[way].format(its="its" if len(places) == 1 else "their")
        for way, places in written.items()
        if places
    ]
    if clauses:
        why += " worked out: " + "; ".join(clauses) + ", so it was written there"
    if cut:
        output, was = ("output", "was") if len(cut) == 1 else ("outputs", "were")
        why += f"; the {output} of {_named(cut)} {was} cut and the middle left out, {_PRINT_LESS}"
    return {"printed": False, "why": f"{why}; {WHAT_COUNTS}"}


def printed_by(value, goes, go, command=None):
    """Whether a command of go ``go`` of ``goes`` (one {"go", "outcome", "calls"} per go, in order) printed ``value``
    worked out, not written in its own text: {"printed": True, "line", "command_number", "command": its text,
    "exit_code"} for the last such command of that go (or command number ``command``, given), or {"printed": False,
    "why"}; goes and commands count from 1. For example, when go 2 ran run_command("python3 count.py"), which
    printed "rows above 2.0: 7", printed_by(7, goes, 2) gives {"printed": True, "line": "rows above 2.0: 7",
    "command_number": 1, "command": "python3 count.py", "exit_code": 0}.

    The reason a number does not count names which way it was written there,
    and ends with what would count.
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
    """Every number inside a JSON value, as a list of (path, number), the path the tuple of keys and list positions
    leading to it; numbers inside strings are text, and booleans are not numbers. For example
    numbers_in({"a": [1, "2", True], "b": 0.5}) gives [(("a", 0), 1), (("b",), 0.5)].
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
ROW_KEYS = ("measure", "value", "go")

# Marks, on the walk's stack, the point where a container's own items are done.
_LEFT = object()


def row_forms(value):
    """Every object inside `value` written in row form, in the order found.

    An object is in row form when it holds the keys "measure", "value" and
    "go"; "command" may stand beside them and need not, other keys do not
    matter, and nothing here judges what any of them hold. Each is returned
    as {"measure", "value", "go", "command": as given, or None, "at": the tuple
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
