"""What the root has tried, one entry for each distinct thing, and what the latest try of each printed.

A history cut to the latest few goes lets a step be made again as soon as it drops out of view. In a recorded run
of 82 goes, shown its latest three commands whole and every older go as one line, the root repeated something it
had already done at 46 goes, 42 of them re-reading what had dropped out of view or been cut: its own saved outputs,
its own scripts (whose text stood only in the old command that wrote them), and the same question of the machine.
So what the root is shown of its own past work is a list of what it has tried and how many times, worked out again
by code from the outcomes on every go: one entry for each distinct thing, the latest tried last, a repeat raising a
count and never adding a line, each with what came of the latest try and what its goes added to the credit; and one
line for each kind of step with its goes and what they added, so that a kind of effort that has stopped adding is
seen at a glance. What the tries printed stays in view, whole, while those outputs together fit PRINTED_SHOWN: the
latest output of each distinct command, so that a file read in parts keeps every part read. An output that no longer
fits gives way whole, never cut shorter, and its entry says the file that keeps it; only the latest command's
output, always shown, is cut when it alone does not fit. A short output stands in its entry's own line, so what a
quick question of the machine found stays for the whole run. Replayed on that run's goes, the list alone left the
root re-reading its script at 15 of 16 asks: it kept the count of the reads and not the lines read, the script
having been shown cut and then only its latest part.

A carried-out command is keyed by what code can tell from the command itself, with the working folder as it stands
(the view reads the disk already, for the built Episodes): a command that only reads, by the files and folders it
names that exist, so the same file read with sed, then cat, then grep is one thing, and a kept output of an earlier
go by that go; a command that runs a script file, by that script; a command that only writes files, by those files;
any other command by its own text, spacing ignored. When code cannot tell (a quote it cannot read, a cd, a
subshell, a heredoc it cannot find the end of), the command is its own thing. A file a command wrote stays with the
list: its entry says its size on disk and the go that last wrote it, so the root knows one cat prints it.

The credit, the yield estimator and the stop read nothing of this: it is what the root is shown, and nothing more.
"""

from __future__ import annotations

import glob
import json
import os
import re
import shlex
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

from gpal.episodic_workflow.episode_support.report_reading import CONDITIONS, MEASURES, SITUATION, SUBJECT

from .messages.internal_summary import LEFT_OUT_GOES, PARTS_ADDED, READINGS_MADE, REFUSED
from .messages.msg_to_child import BUILT_AROUND, NEEDS
from .task_saved import SAVED
from .task_shorter import in_a_line, pieces_said
from .task_words import NOT_SHOWN

# How many characters what the tries printed may take together in the view, each output whole. One that does not fit
# beside the newer ones is no longer shown; the latest is always shown, cut when it alone does not fit. To be tuned.
PRINTED_SHOWN = 24_000
# With a longest piece set, the outputs together take at most this many of it, so a run set to show less shows less.
PRINTED_PIECES = 4
# An output this short stands in its entry's line, spacing as one space, for as long as the entry does: what a quick
# question of the machine found (which packages are installed, a file's shape) is then never out of view. In a
# recorded run the root asked which packages were installed six times; four of the answers were this short.
INLINE_PRINTED = 400
# How long the start of a command is in a line, and a reason a go's answer could not be used.
COMMAND_START, REASON_START = 120, 160
# The pieces code adds to every run's message, the same at each run of an Episode: they are no part of how the root
# sent it this time.
CODE_GIVES = (NEEDS, SITUATION, MEASURES, SUBJECT, CONDITIONS)


# -- leaving out what a refused request carried ---------------------------------

HAVE_IT_AGAIN = "carry out a command that prints it again; what you wrote yourself, say in other words"


def not_shown(go: int, again: str = HAVE_IT_AGAIN) -> str:
    """The line that stands in place of what ``go`` added."""

    return (
        f"what go {go} added is not shown here: the model service refused a request that carried it. What go {go} "
        f"did still happened and is whole in the record. To have what is needed of it again, {again}."
    )


def credit_added(summary: dict[str, Any], number: int) -> float:
    """What go ``number`` (the first is 1) added to the root's credit, by the record its stop rule reads; a go that
    gained nothing added 0."""

    entry = summary["record"][number - 1]
    return round(entry["credit_after"] - entry["credit_before"], 6) + 0.0


# -- what a command is, as code can tell from it ----------------------------------------------------------------------

# The kinds of carried-out command, each a kind of step of its own in the lines of what each kind added.
READING, RUNNING, WRITING, COMMANDS, HELD = (
    "carry_out, reading",
    "carry_out, running a script",
    "carry_out, writing files",
    "carry_out, other commands",
    "carry_out, held back",
)
# Programs that only read, and for those that can also write, the words with which they do.
READS = frozenset(
    {
        "cat", "head", "tail", "less", "more", "sed", "grep", "egrep", "fgrep", "rg", "zcat", "zgrep", "wc", "ls",
        "file", "stat", "du", "nl", "sort", "uniq", "cut", "column", "tree", "find", "diff", "cmp", "md5sum",
        "sha256sum", "xxd", "od", "strings", "jq", "awk", "tac", "readlink", "realpath",
    }
)  # fmt: skip
WRITES_WITH: dict[str, Callable[[str], bool]] = {
    "sed": lambda word: word.startswith("-i") or word.startswith("--in-place"),
    "sort": lambda word: word.startswith("-o") or word.startswith("--output"),
    "find": lambda word: word in ("-delete", "-exec", "-execdir", "-ok", "-okdir", "-fprint", "-fprintf", "-fls"),
    "awk": lambda word: any(mark in word for mark in (">", "|", "system(")),
}
# Programs that run a script file named after their options, the options of python that take a value, the options
# with which they run no file, and what may stand before a command without changing what it runs.
INTERPRETER = re.compile(r"python[\d.]*|bash|sh|zsh|Rscript|node|perl|ruby|julia")
TAKES_A_VALUE = frozenset({"-W", "-X"})
RUNS_NO_FILE = frozenset({"-c", "-m", "-e"})
WRAPPERS = frozenset({"nohup", "time", "nice", "timeout", "env"})
# Programs that only write what they are given into the files their redirects or arguments name.
WRITERS = frozenset({"cat", "echo", "printf", "tee"})

SEPARATORS = frozenset({"|", "||", "&&", ";", "&"})
REDIRECTS = {">": "writes", ">>": "writes", ">|": "writes", "<": "inputs", "<<": "heredoc"}
_HEREDOC = re.compile(r"<<-?\s*(['\"]?)([A-Za-z_]\w*)\1")
# Redirects of one stream into another or into nothing, which name no file.
_STREAMS = re.compile(r"(?:(?<=\s)|^)(?:\d*>&\d+|&?\d*>>?\s*/dev/null)")
_ASSIGNMENT = re.compile(r"[A-Za-z_]\w*=")
_PUNCTUATION = frozenset("();<>|&")
SAVED_NAME = re.compile(r"go_(\d+)_output\.txt")


@dataclass(frozen=True)
class _Segment:
    """One simple command of a command line: the separator before it (None for the first), its words, and the files
    its redirects write and read."""

    joined: str | None
    words: tuple[str, ...]
    writes: tuple[str, ...]
    inputs: tuple[str, ...]

    @property
    def program(self) -> str:
        return os.path.basename(self.words[0]) if self.words else ""


@dataclass(frozen=True)
class _Place:
    """What a word of a command names that code can tell: a file or folder that exists, by its name as the root
    would write it, or the kept output of a go."""

    name: str
    folder: bool = False
    go: int | None = None


def _skeleton(command: str) -> str | None:
    """The command without the text of its heredocs; None when a heredoc has no end code can find."""

    kept: list[str] = []
    waiting: list[str] = []
    for line in command.split("\n"):
        if waiting:
            if line.strip() == waiting[0]:
                waiting.pop(0)
            continue
        kept.append(line)
        waiting = [match[2] for match in _HEREDOC.finditer(line)]
    return None if waiting else "\n".join(kept)


def segments(command: str) -> list[_Segment] | None:
    """The simple commands of a command line, as a shell would split it; None when code cannot tell."""

    skeleton = _skeleton(command)
    if skeleton is None:
        return None
    lexer = shlex.shlex(_STREAMS.sub(" ", skeleton.replace("\\\n", " ")).replace("\n", " ; "), posix=True, punctuation_chars=True)
    lexer.whitespace_split = True
    try:
        tokens = list(lexer)
    except ValueError:
        return None
    found: list[_Segment] = []
    joined: str | None = None
    parts: dict[str, list[str]] = {"words": [], "writes": [], "inputs": [], "heredoc": []}
    after: str | None = None
    for token in [*tokens, ";"]:
        if after is not None:
            parts[after].append(token)
            after = None
        elif token in REDIRECTS:
            after = REDIRECTS[token]
        elif token in SEPARATORS:
            if parts["words"]:
                found.append(_Segment(joined, _without_assignments(parts["words"]), tuple(parts["writes"]), tuple(parts["inputs"])))
            elif parts["writes"] or parts["inputs"]:
                return None
            joined, parts = token, {"words": [], "writes": [], "inputs": [], "heredoc": []}
        elif set(token) <= _PUNCTUATION:
            return None
        else:
            parts["words"].append(token)
    return found or None


def _without_assignments(words: list[str]) -> tuple[str, ...]:
    """The words of a simple command without the variables it sets before its program."""

    start = 0
    while start < len(words) - 1 and _ASSIGNMENT.match(words[start]):
        start += 1
    return tuple(words[start:])


def _looker(working: Path | None, saved_in: Path, carried: set[int]) -> Callable[[str], _Place | None]:
    """What a word of a command names: a kept output of a carried-out go, by its file in ``saved_in``; else a file or
    folder that exists in the working folder (or, for a whole path, on this machine), or a pattern that matches
    one; else None. With no working folder, only the kept outputs."""

    saved = os.path.normpath(str(saved_in))

    def full(word: str) -> str:
        return os.path.normpath(word if os.path.isabs(word) or working is None else os.path.join(working, word))

    def named(word: str) -> str:
        path = os.path.normpath(word)
        if working is not None and os.path.isabs(path) and Path(path).is_relative_to(working):
            return os.path.relpath(path, working)
        return path

    def look(word: str) -> _Place | None:
        if not word or word.startswith("-"):
            return None
        kept = SAVED_NAME.fullmatch(os.path.basename(word))
        if kept and int(kept[1]) in carried and os.path.dirname(full(word)) == saved:
            return _Place(f"the output of go {kept[1]}", go=int(kept[1]))
        if working is None:
            return None
        try:
            if any(mark in word for mark in "*?["):
                return _Place(named(word)) if glob.glob(full(word)) else None
            if os.path.exists(full(word)):
                return _Place(named(word), folder=os.path.isdir(full(word)))
        except (OSError, ValueError):
            # A word no path can be (too long, a byte the system refuses) names nothing.
            return None
        return None

    return look


def _places(words: Any, look: Callable[[str], _Place | None]) -> list[_Place]:
    return [place for place in map(look, words) if place is not None]


def _only_reads(segment: _Segment) -> bool:
    writes = WRITES_WITH.get(segment.program)
    return segment.program in READS and not segment.writes and not (writes and any(map(writes, segment.words[1:])))


def _reading(found: list[_Segment], look: Callable[[str], _Place | None]) -> list[_Place]:
    """What a command that only reads names that exists: every simple command a program that only reads, no redirect
    writing a file; [] for any other command."""

    if not all(map(_only_reads, found)):
        return []
    return _places((word for segment in found for word in (*segment.words[1:], *segment.inputs)), look)


def _unwrapped(words: tuple[str, ...]) -> tuple[str, ...]:
    """The words of a command without what may stand before its program and changes nothing it runs: nohup, time,
    nice, env with its settings, timeout with its options and its time."""

    while words and words[0] in WRAPPERS:
        wrapper, words = words[0], words[1:]
        while words and (words[0].startswith("-") or (wrapper == "env" and _ASSIGNMENT.match(words[0]))):
            words = words[2:] if wrapper == "timeout" and words[0] in ("-s", "-k") else words[1:]
        if wrapper == "timeout" and words:
            words = words[1:]
    return words


def _script(words: tuple[str, ...], look: Callable[[str], _Place | None]) -> _Place | None:
    """The script file a simple command runs: the first word after an interpreter's options, or the program itself
    when it is a path; None when it runs none, or none that exists."""

    words = _unwrapped(words)
    if not words:
        return None
    if INTERPRETER.fullmatch(os.path.basename(words[0])):
        rest = list(words[1:])
        while rest and rest[0].startswith("-"):
            if rest[0] in RUNS_NO_FILE:
                return None
            rest = rest[2:] if rest[0] in TAKES_A_VALUE else rest[1:]
        candidate = rest[0] if rest else None
    else:
        candidate = words[0] if "/" in words[0] else None
    place = look(candidate) if candidate else None
    return place if place is not None and not place.folder and place.go is None else None


def _running(found: list[_Segment], look: Callable[[str], _Place | None]) -> list[_Place]:
    """The script a command runs: its first simple command runs a script file, and whatever follows only reads what
    it printed or keeps it (a pipe into tail, grep or tee); [] for any other command."""

    first, *rest = found
    if any(segment.joined != "|" or not (segment.program == "tee" or _only_reads(segment)) for segment in rest):
        return []
    script = _script(first.words, look)
    return [script] if script is not None else []


def _written_by(found: list[_Segment]) -> list[str]:
    """Every file the redirects and the tees of a command write."""

    return [
        word
        for segment in found
        for word in (*segment.writes, *(word for word in segment.words[1:] if segment.program == "tee" and not word.startswith("-")))
    ]


def _writing(found: list[_Segment], look: Callable[[str], _Place | None]) -> list[_Place]:
    """The files a command that only writes what it is given wrote: every program one that only writes (cat, echo,
    printf, tee), into files that exist after it; [] for any other command."""

    if not all(segment.program in WRITERS for segment in found):
        return []
    return _places(_written_by(found), look)


def _said(verb: str) -> Callable[[list[_Place]], str]:
    return lambda places: f"{verb} " + ", ".join(place.name + ("/" if place.folder and not place.name.endswith("/") else "") for place in places)


# The ways a carried-out command is recognised, in the order they are tried: what each finds the command to be about,
# and how that is said. A command none of them recognises is its own thing, by its own text.
RECOGNISERS: tuple[tuple[str, Callable[[list[_Segment], Callable[[str], _Place | None]], list[_Place]], Callable[[list[_Place]], str]], ...] = (
    (READING, _reading, _said("read")),
    (RUNNING, _running, _said("ran")),
    (WRITING, _writing, _said("wrote")),
)


def command_start(command: str) -> str:
    said = " ".join(command.split())
    return repr(said if len(said) <= COMMAND_START else f"{said[:COMMAND_START]}...")


def recognised(command: str, found: list[_Segment] | None, look: Callable[[str], _Place | None]) -> tuple[tuple, str, str, list[_Place]]:
    """A carried-out command, split into ``found`` (None when code cannot tell), as a thing tried: its key, its kind,
    the thing in words, and the places it is about."""

    if found:
        for kind, recognise, said in RECOGNISERS:
            places = list(dict.fromkeys(recognise(found, look)))
            if places:
                return (kind, tuple(sorted(place.name for place in places))), kind, said(places), places
    return (COMMANDS, " ".join(command.split())), COMMANDS, command_start(command), []


# -- what a go of each other choice was, and what came of it ----------------------------------------------------------


def _design(outcome: dict[str, Any]) -> tuple[tuple, str, str]:
    entries = outcome.get("commissioned", ())
    request = entries[0]["request"] if entries else {}
    came = [f"revising {request['revise']}"] if request.get("revise") else []
    came += [f"built around {', '.join(request[BUILT_AROUND])}"] if request.get(BUILT_AROUND) else []
    came += ["its design failed"] if any("failed" in entry for entry in entries) else []
    return ("design", outcome.get("episode")), f"design {outcome.get('episode')}", ", ".join(came) or 'shown under "episodes"'


def _sent_said(request: Any) -> str:
    """With what a built Episode was sent, in a few words: each piece the root gave it, as it stands when it fits one
    line (a text with spaces in quotes), by its name when it does not."""

    given = request.get("given") if isinstance(request, dict) else None
    if not isinstance(given, dict) or not given:
        return ""
    said = []
    for name, value in given.items():
        if name in CODE_GIVES:
            continue
        line = in_a_line(value)
        said.append(name if line is None else json.dumps(line) if isinstance(value, str) and " " in line else line)
    return f" ({', '.join(said)})" if said else ""


def ran_said(entry: dict[str, Any]) -> str:
    """One run of a built Episode: the Episode as it was sent and, for each asked piece, the found thing or the word
    for how it came out, each piece by its name when it brought more than one; or that it failed."""

    sent = f"{entry['child']}{_sent_said(entry.get('request'))}"
    if "failed" in entry:
        return f"{sent} failed"
    return f"{sent}: {pieces_said(entry['taken'].get('found'), entry['taken'].get('not_settled'))}"


def _run(outcome: dict[str, Any]) -> tuple[tuple, str, str]:
    entries = outcome.get("commissioned", ())
    names = tuple(entry["child"] for entry in entries)
    return ("run", names), f"run {', '.join(names)}", " | ".join(map(ran_said, entries))


def _note(outcome: dict[str, Any]) -> tuple[tuple, str, str]:
    noted = [item["name"] for item in outcome.get("noted", ())]
    added = [each["name"] for each in outcome.get(PARTS_ADDED, ())]
    refused = [each["name"] for each in outcome.get("not_noted", ())]
    names = tuple(dict.fromkeys((*noted, *added, *refused)))
    came = [f"sussed out {', '.join(noted)}"] * bool(noted) + [f"parts added to {', '.join(added)}"] * bool(added)
    came += [f"not taken {', '.join(refused)}"] * bool(refused)
    return ("note", names), f"note {', '.join(names)}", "; ".join(came)


def _read_requirements(outcome: dict[str, Any]) -> tuple[tuple, str, str]:
    if READINGS_MADE not in outcome:
        return ("read_requirements",), "read_requirements", "nothing taken"
    count = len(outcome[READINGS_MADE])
    return ("read_requirements",), "read_requirements", f"the task read again, {count} reading{'' if count == 1 else 's'}; nothing you hold changed"


def _take_reading(outcome: dict[str, Any]) -> tuple[tuple, str, str]:
    taken = f"reading {outcome['reading']}" if outcome["reading"] else "what you named at your first go"
    counts = ", ".join(f"{len(outcome[part])} {said}" for part, said in (("left_out", "left out"), ("added", "added")))
    return ("take_reading", outcome["reading"]), f"take_reading {outcome['reading']}", f"{taken} held; {counts}"


def _value(value: Any) -> str:
    return f"{value:.6g}" if isinstance(value, float) else str(value)


def _first_clause(text: Any) -> str:
    said = " ".join(str(text).split())
    clause = re.split(r"(?<=[.;])\s", said, maxsplit=1)[0].rstrip(".;")
    return clause if len(clause) <= REASON_START else f"{clause[:REASON_START]}..."


def _enter(outcome: dict[str, Any]) -> tuple[tuple, str, str]:
    rows, written = outcome.get("rows", ()), outcome.get("written", ())
    measures = tuple(dict.fromkeys(entry["measure"] for entry in (*rows, *written)))
    came = [
        f"{row['measure']} {_value(row['value'])} taken ({row.get('test')}, {row.get('way')}"
        + (f", certainty {row['certainty']:.3g}" if isinstance(row.get("certainty"), (int, float)) else "")
        + ")"
        for row in rows
    ]
    came += [f"{entry['measure']} not taken: {_first_clause(entry.get('why'))}" for entry in written]
    key = ("enter", outcome.get("from_go"), measures)
    return key, f"enter {', '.join(measures) or 'nothing'} from go {outcome.get('from_go')}", "; ".join(came) or "nothing entered"


def _connect(outcome: dict[str, Any]) -> tuple[tuple, str, str]:
    measures = tuple(outcome["measures"])
    now = len(outcome.get("registered_now", ()))
    came = f"its task scores for these count from then on; {now} it brought earlier counted at once"
    return ("connect", outcome["episode"], measures), f"connect {outcome['episode']} for {', '.join(measures)}", came


# What a go that did nothing is, by what its outcome holds, in the order looked for.
NOTHING_SAID = (
    ("rejected", "answers that could not be used"),
    ("too_long", "views refused as too long"),
    (REFUSED, "asks refused in front of the model service"),
)


def _choice_given(gave: Any) -> str | None:
    """The choice an answer that could not be used named, read from the text the model gave; None when it names none."""

    try:
        answer = json.loads(gave) if isinstance(gave, str) else gave
    except ValueError:
        return None
    return answer["choice"] if isinstance(answer, dict) and isinstance(answer.get("choice"), str) else None


def _nothing(outcome: dict[str, Any]) -> tuple[tuple, str, str]:
    why, words = next(((part, said) for part, said in NOTHING_SAID if part in outcome), (None, "goes that did nothing"))
    came = ""
    if why == "rejected":
        rejected = outcome["rejected"]
        choice = f"(a {_choice_given(rejected.get('gave'))}) " if _choice_given(rejected.get("gave")) else ""
        reason = " ".join(str(rejected.get("why")).split())
        came = choice + (reason if len(reason) <= REASON_START else f"{reason[:REASON_START]}...")
    return ("nothing", why), words, came


# How a go of each choice that is not a command is a thing tried: its key, the thing in words, and what came of it.
THING_OF: dict[str, Callable[[dict[str, Any]], tuple[tuple, str, str]]] = {
    "name_measures": lambda outcome: (("name_measures",), "name_measures", "already fixed" if outcome.get("already_fixed") else "measures named"),
    "note": _note,
    "read_task": lambda outcome: (("read_task",), "read_task", "the statement read for what it judges, limits and returns"),
    "read_requirements": _read_requirements,
    "take_reading": _take_reading,
    "design": _design,
    "run": _run,
    "enter": _enter,
    "connect": _connect,
}


# -- the list -----------------------------------------------------------------------------------------------------------


@dataclass
class _Entry:
    """One distinct thing tried: its words, its kind, the goes it was tried at, what they added in all, and of the
    latest try what came of it (a step of a carried-out command, and the places the command is about)."""

    words: str
    kind: str
    choice: str | None
    goes: list[int]
    added: float = 0.0
    came: str = ""
    step: dict[str, Any] | None = None
    places: tuple[_Place, ...] = ()
    failed: int = 0
    wrote: tuple[str, ...] = ()
    # The latest step of each distinct command the thing was tried with, by the command's text, spacing ignored.
    steps: dict[str, dict[str, Any]] = field(default_factory=dict)


def _things(summary: dict[str, Any], look: Callable[[str], _Place | None]) -> tuple[list[_Entry], dict[str, _Entry], dict[str, int]]:
    """Every distinct thing tried, the latest tried last; every kind of step, with its goes and what they added; and
    each file a command wrote, with the latest go that wrote it."""

    carried = {step["go"]: step for step in summary["carried_out"]}
    things: dict[tuple, _Entry] = {}
    kinds: dict[str, _Entry] = {}
    written: dict[str, int] = {}
    for number, outcome in enumerate(summary["outcomes"], start=1):
        choice = outcome.get("choice")
        step, places, wrote = carried.get(number), [], ()
        if step is not None:
            found = segments(step["command"])
            key, kind, words, places = recognised(step["command"], found, look)
            came = ""
            wrote = tuple(place.name for place in _places(_written_by(found or []), look) if place.go is None and not place.folder)
            written.update(dict.fromkeys(wrote, number))
        elif choice == "carry_out":
            key, kind, words = (HELD, " ".join(outcome["command"].split())), HELD, f"held back {command_start(outcome['command'])}"
            came = "not carried out: it may already have run in a go that was cut off"
        elif choice in THING_OF and "rejected" not in outcome:
            key, words, came = THING_OF[choice](outcome)
            kind = choice
        else:
            # A go that did nothing, whatever it chose: its answer could not be used, or its ask was refused.
            key, words, came = _nothing(outcome)
            kind = "nothing done"
        entry = things.pop(key, None) or _Entry(words, kind, choice, [])
        entry.goes.append(number)
        entry.added += credit_added(summary, number)
        entry.came, entry.step, entry.places, entry.wrote = came, step, tuple(places), wrote
        entry.failed += step is not None and step["exit_code"] != 0
        if step is not None:
            said = " ".join(step["command"].split())
            entry.steps.pop(said, None)
            entry.steps[said] = step
        things[key] = entry
        line = kinds.setdefault(kind, _Entry(kind, kind, choice, []))
        line.goes.append(number)
        line.added += credit_added(summary, number)
    return list(things.values()), kinds, written


def output_cut_said(left: int, chars: int, path: str) -> str:
    return (
        f"[... {left} characters left out here; the whole output, {chars} characters, is in {path}: a command over that "
        "file, such as grep -n 'word' or sed -n '120,180p', prints any part of it ...]"
    )


def output_cut(step: dict[str, Any], longest: int | None) -> dict[str, Any]:
    """A carried-out step with its output cut to ``longest``, its first and last parts kept, the cut saying how many
    characters it leaves out, which file keeps the whole and how a command prints any part of it. A step recorded
    before outputs were kept is left as it is: the view cuts it as it cuts every text, saying how much it left out."""

    output, saved = step.get("output"), step.get(SAVED)
    if longest is None or not isinstance(output, str) or len(output) <= longest or not isinstance(saved, dict):
        return step
    first, last = longest // 2, longest - longest // 2
    said = output_cut_said(len(output) - first - last, saved["chars"], saved["path"])
    return {**step, "output": output[:first] + said + output[len(output) - last :]}


def step_left_out(step: dict[str, Any]) -> dict[str, Any]:
    """A carried-out step without its command and output: what it asked, spent and exited with stay."""

    kept = {part: step[part] for part in ("go", "exit_code", "truth", "spends", "spent") if part in step}
    return {**kept, NOT_SHOWN: not_shown(step["go"])}


def printed_room(longest: int | None) -> int:
    """How many characters what the tries printed may take together, with ``longest`` the longest piece shown."""

    return PRINTED_SHOWN if longest is None else min(PRINTED_SHOWN, PRINTED_PIECES * longest)


def _printed(things: list[_Entry], longest: int | None) -> list[dict[str, Any]]:
    """The steps whose output is shown, oldest first: the latest step of each distinct command of each thing, taken
    from the latest back, each whole when it fits beside the newer ones within the room; one that does not fit is not
    shown, and an older, smaller one still may be. The latest of all is always shown, cut to ``longest`` (or to the
    room) when it alone does not fit, the cut saying how much it leaves out and which file keeps it whole."""

    room = printed_room(longest)
    shown: list[dict[str, Any]] = []
    used = 0
    for step in sorted((step for entry in things for step in entry.steps.values()), key=lambda step: -step["go"]):
        size = len(json.dumps(step))
        if used + size > room:
            if shown:
                continue
            step = output_cut(step, room if longest is None else min(room, longest))
            size = len(json.dumps(step))
        shown.append(step)
        used += size
    return shown[::-1]


def _times(goes: list[int]) -> str:
    if len(goes) == 1:
        return f"once (go {goes[0]})"
    if len(goes) <= 5:
        return f"{len(goes)} times (goes {', '.join(map(str, goes))})"
    return f"{len(goes)} times (first at go {goes[0]}, latest at go {goes[-1]})"


def _added(value: float) -> str:
    return f"added {value:.4g}" if round(value, 6) else "added nothing"


def _spans(goes: list[int]) -> str:
    """The goes as runs of consecutive goes; past eight runs, the first and the latest."""

    runs: list[list[int]] = []
    for go in goes:
        if runs and go == runs[-1][1] + 1:
            runs[-1][1] = go
        else:
            runs.append([go, go])
    said = [str(first) if first == last else f"{first}-{last}" for first, last in runs]
    return ", ".join(said) if len(said) <= 8 else f"first {goes[0]}, latest {goes[-1]}"


def _file_notes(entry: _Entry, written: dict[str, int], working: Path | None) -> list[str]:
    """For each file the entry is about or its latest command wrote that a command of the root wrote: that it is on
    disk, its size and the go that last wrote it, and that cat prints it."""

    names = dict.fromkeys((*(place.name for place in entry.places if place.go is None and not place.folder), *entry.wrote))
    notes = []
    for name in names:
        path = Path(name) if os.path.isabs(name) or working is None else working / name
        if name in written and path.is_file():
            notes.append(f"{name} is on disk, {path.stat().st_size} bytes, last written at go {written[name]}; cat {name} prints it")
    return notes


def _carried_came(
    entry: _Entry, entered: dict[int, list[dict[str, Any]]], shown: set[int], notes: list[str], outcome: dict[str, Any]
) -> str:
    """What came of a carried-out command's latest try: the command when the thing is not its text, its exit code when
    it failed, the truth it asked and what it spent, how much it printed and the file that keeps it, whether that is
    still shown, the task scores entered from its goes, what the latest registered for the measures its carry_out named
    (``outcome``, its go's outcome) and for which it registered nothing, and the files it wrote."""

    step = entry.step
    said = [f"latest {command_start(step['command'])} at go {step['go']}"] * (entry.kind in (READING, RUNNING))
    if step["exit_code"] != 0:
        said.append(f"the latest exited {step['exit_code']}")
    if entry.failed and (entry.failed > 1 or step["exit_code"] == 0):
        said.append(f"{entry.failed} of the {len(entry.goes)} tries failed")
    if step.get("truth"):
        said.append(f"asked {step['truth']}" + (f", spent {step['spent']} of {step['spends']['limit']}" if step.get("spent") else ""))
    saved = step.get(SAVED)
    count = len(step["output"]) if step.get("output") else 0
    in_a_few_words = " ".join(step["output"].split()) if count else ""
    if count and len(in_a_few_words) <= INLINE_PRINTED:
        printed = f"printed: {in_a_few_words}"
    else:
        printed = f"printed {count} characters" if count else "printed nothing"
        if isinstance(saved, dict) and count:
            printed += f", kept whole in {Path(saved['path']).name}"
        if count and step["go"] not in shown:
            printed += ", no longer shown"
    said.append(printed)
    rows = [(go, row) for go in entry.goes for row in entered.get(go, ())]
    if rows:
        said.append("entered from it: " + ", ".join(f"{row['measure']} {_value(row['value'])} (go {go})" for go, row in rows[-3:]))
    if outcome.get("rows"):
        said.append("registered: " + ", ".join(f"{row['measure']} {_value(row['value'])}" for row in outcome["rows"]))
    if outcome.get("not_registered"):
        said.append("registered nothing for " + ", ".join(dict.fromkeys(each["measure"] for each in outcome["not_registered"])))
    return "; ".join([*said, *notes])


@dataclass(frozen=True)
class Tried:
    """What the root is shown of its own past work: the list of what it has tried, one line for each distinct thing;
    one line for each kind of step; and what the latest try of each thing printed, as many as fit."""

    lines: list[str]
    kinds: list[str]
    printed: list[dict[str, Any]]


def tried(summary: dict[str, Any], saved_in: Path, working: Path | None, longest: int | None) -> Tried:
    """What the root has tried, worked out from its outcomes with the working folder ``working`` as it stands (None
    when it is not on this machine: then no file can be told and every command is its own thing), its outputs kept in
    ``saved_in``, with ``longest`` the longest piece shown (it sets the room the outputs have, ``printed_room``). What a go left out added is not shown: an entry whose latest go is
    left out says so in place of its words, and that go's output gives way to a line saying so."""

    look = _looker(working, saved_in, {step["go"] for step in summary["carried_out"]})
    things, kinds, written = _things(summary, look)
    entered: dict[int, list[dict[str, Any]]] = {}
    for outcome in summary["outcomes"]:
        if outcome.get("choice") == "enter":
            entered.setdefault(outcome.get("from_go"), []).extend(outcome.get("rows", ()))
    left = set(summary[LEFT_OUT_GOES])
    printed = _printed(things, longest)
    shown = [step["go"] for step in printed]
    lines = []
    for entry in things:
        latest = entry.goes[-1]
        if latest in left:
            lines.append(f"- the {entry.choice or 'go'} of go {latest}: {_times(entry.goes)}; {_added(entry.added)}; {not_shown(latest)}")
            continue
        came = entry.came
        if entry.step is not None:
            outcome = summary["outcomes"][entry.step["go"] - 1]
            came = _carried_came(entry, entered, set(shown), _file_notes(entry, written, working), outcome)
        latest_said = "latest: " if len(entry.goes) > 1 and entry.step is None and came else ""
        lines.append(f"- {entry.words}: {_times(entry.goes)}" + (f"; {latest_said}{came}" if came else "") + f"; {_added(entry.added)}")
    kind_lines = [f"- {kind}: {len(line.goes)} go{'es' * (len(line.goes) != 1)}: {_spans(line.goes)}; {_added(line.added)}" for kind, line in kinds.items()]
    return Tried(lines, kind_lines, [step_left_out(step) if step["go"] in left else step for step in printed])
