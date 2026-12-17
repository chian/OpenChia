"""Reading a command as a shell and Python would, without running it: the part of the checks that reads commands.

``cannot_read`` says why a command handed to run_command cannot be read, in
plain words, or None when all that is read in it reads. The command is read as
a shell takes a line in, and every Python program its own text hands to
Python is compiled by this machine's Python and never run.
"""

from __future__ import annotations

import re
import shlex
import sys
import warnings
from typing import Any

__all__ = ["cannot_read", "given_as"]


def given_as(value: Any) -> str:
    """What a call gave, by its type, in words: "a str", "an int", "None"."""
    if value is None:
        return "None"
    name = type(value).__name__
    return f"{'an' if name[0] in 'aeiou' else 'a'} {name}"


# What ends a word of a shell line without being part of it.
_ENDS_A_WORD = " \t\n;&|()<>"


def _quote_closes(command: str, at: int) -> int:
    """Where the quote that opens at ``at`` closes, or -1 when it never does.

    Inside double quotes a backslash takes the next character with it, so ``\\"`` closes nothing.
    """
    quote = command[at]
    at += 1
    while at < len(command) and command[at] != quote:
        at += 2 if quote == '"' and command[at] == "\\" else 1
    return at if at < len(command) else -1


def _here_tag(command: str, at: int) -> tuple[str, bool, int] | None:
    """The tag written at ``at``, after ``<<`` or ``<<-``: the tag, whether any of it is quoted, and where it ends.

    None when no tag stands there, so that the ``<<`` starts no here-document.
    Quotes and backslashes in a tag are followed as ``_ShellLine`` follows
    them.
    """
    while command.startswith((" ", "\t"), at):
        at += 1
    tag, quoted = "", False
    while at < len(command) and command[at] not in _ENDS_A_WORD:
        char = command[at]
        if char in "'\"":
            close = _quote_closes(command, at)
            if close < 0:
                return None
            tag, quoted, at = tag + command[at + 1 : close], True, close + 1
        elif char == "\\":
            if at + 1 == len(command):
                break
            # A backslash that ends the line joins the next line to the tag and is no part of it.
            if command[at + 1] != "\n":
                tag, quoted = tag + command[at + 1], True
            at += 2
        else:
            tag, at = tag + char, at + 1
    return (tag, quoted, at) if tag else None


def _here_body(command: str, at: int, tag: str, quoted: bool, tabs: bool) -> tuple[str, int]:
    """The lines of a here-document that start at ``at``, and where the text after it starts.

    They end at a line that is only ``tag`` or, as a shell takes it, with the
    command. ``tabs`` is whether it was written ``<<-``, which takes the tabs
    off the front of every line. Under a tag that is not ``quoted`` a
    backslash that ends a line joins the next line to it, so that next line
    ends nothing.
    """
    lines: list[str] = []
    joined = False
    while at < len(command):
        end = command.find("\n", at)
        end = len(command) if end < 0 else end
        text, at = command[at:end], end + 1
        if tabs:
            text = text.lstrip("\t")
        if text == tag and not joined:
            break
        lines.append(text)
        joined = not quoted and (len(text) - len(text.rstrip("\\"))) % 2 == 1
    return "\n".join(lines), at


class _ShellLine:
    """A command as a shell takes it in, written so that shlex splits it into the same words.

    ``text`` is the text whose words are the command's. Comments and the
    lines of here-documents are not words, so an apostrophe in one opens no
    quote, and they are left out, as is a backslash that ends a line, with
    that line end. Inside double quotes, ``$( ... )`` holds words and quotes
    of its own, which shlex does not follow: the double quotes are written as
    closed before it and opened again after it, so ``"rows $(wc -l "$f")"``
    becomes ``"rows "$(wc -l "$f")""``. What stands between backquotes is a
    command a shell reads apart, later, with quotes of its own: it is left
    out, and the two backquotes kept. A sum, ``$(( ... ))``, and a
    ``${ ... }`` hold no words: they are left out too, and ``$(())`` and
    ``${}`` kept.

    Where shells do not agree on how far something reaches, or this reader
    does not follow it, the command is read only up to there, so that nothing
    is said of a command some shell takes: a sum or a ``${ ... }`` that holds
    a quote character or a backslash, ``$'...'`` that holds a backslash, a
    here-document whose tag holds ``$`` or a backquote, a ``#`` straight
    after a closing bracket, and a line joined to the next in the middle of
    ``$(``, ``$$`` or ``<<``.

    ``quoted_documents`` holds every here-document whose tag is written in
    quotes, which a shell hands on exactly as written, as (``text`` before
    its ``<<``, its tag, its lines): for ``python3 - <<'PY'`` and the lines
    after it down to a line that is only ``PY``, that is
    ``("python3 - ", "PY", those lines)``.

    ``unclosed`` is where in the command a quote opens that never closes;
    None when every quote closes. shlex takes ``text``, and any of it up to a
    ``<<``, whenever it is None.
    """

    def __init__(self, command: str) -> None:
        self._command = command
        self._kept: list[str] = []
        # What is open, innermost last, each with where it opened: a quote, "$(" for a command substitution
        # inside double quotes, "(" for a bracket inside one.
        self._open: list[tuple[str, int]] = []
        # The here-documents begun on the line being read: the text before each, its tag, whether the tag is
        # quoted, and whether it was written <<-.
        self._waiting: list[tuple[str, str, bool, bool]] = []
        self.quoted_documents: list[tuple[str, str, str]] = []
        # What a character does outside quotes, and inside double quotes; any other is kept as it stands.
        outside = {
            "'": self._quote_opens,
            '"': self._quote_opens,
            "(": self._bracket_opens,
            ")": self._bracket_closes,
            "#": self._comment,
            "`": self._backquoted,
            "$": self._dollar,
            "<": self._here_document,
            "\n": self._line_ends,
        }
        in_double_quotes = {'"': self._quote_closes, "$": self._dollar, "`": self._backquoted}
        at = 0
        while at < len(command):
            inside = self._inside()
            if inside == "'":
                at = self._quote_closes(at) if command[at] == "'" else self._keep(at)
            elif command[at] == "\\":
                at = self._backslash(at)
            else:
                at = (in_double_quotes if inside == '"' else outside).get(command[at], self._keep)(at)
        self.text = "".join(self._kept)
        self.unclosed = self._open[-1][1] if self._inside() in ("'", '"') else None

    def _inside(self) -> str:
        return self._open[-1][0] if self._open else ""

    def _keep(self, at: int, taken: int = 1) -> int:
        self._kept.append(self._command[at : at + taken])
        return at + taken

    def _backslash(self, at: int) -> int:
        # A backslash that ends the command escapes nothing: a shell runs such a command, and shlex would refuse
        # to split it.
        if at + 1 == len(self._command) and self._inside() != '"':
            return at + 1
        # A backslash that ends a line joins the next line to it; shlex would keep the line end as a character.
        if self._command.startswith("\n", at + 1):
            # Joined after a $ or a <, the next line may go on a $( or a << that this reader would not see.
            if self._kept and self._kept[-1][-1] in "$<":
                return self._read_no_further()
            return at + 2
        return self._keep(at, 2)

    def _quote_closes(self, at: int) -> int:
        self._open.pop()
        return self._keep(at)

    def _read_no_further(self) -> int:
        """Where the command ends, having closed for shlex the double quotes it stands in and left nothing open."""
        if self._inside() == '"':
            self._kept.append('"')
        self._open.clear()
        return len(self._command)

    def _dollar(self, at: int) -> int:
        command = self._command
        if command.startswith("$$", at):
            return self._keep(at, 2)  # the shell's own number: its second $ starts nothing
        if command.startswith("$((", at):
            return self._bracketed(at, "()", 2, "$(())")
        if command.startswith("${", at):
            return self._bracketed(at, "{}", 1, "${}")
        if command.startswith("$(", at) and self._inside() == '"':
            self._open.append(("$(", at))
            self._kept.append('"$(')
            return at + 2
        if command.startswith("$'", at) and self._inside() != '"':
            # Some shells take a backslash in $'...' together with the character after it, and some know no
            # $'...': where one that holds a backslash closes is not known.
            close = command.find("'", at + 2)
            if "\\" in command[at : len(command) if close < 0 else close]:
                return self._read_no_further()
        return self._keep(at)

    def _bracketed(self, at: int, brackets: str, depth: int, kept: str) -> int:
        """Leave out a sum, ``$(( ... ))``, or a ``${ ... }``, which opens ``depth`` of ``brackets`` at ``at``.

        It ends where those brackets close, and ``kept`` is kept for it.
        Shells do not agree on what a quote character or a backslash does in
        one, so the command is read no further than one that holds either.
        """
        close = at + 1 + depth
        while close < len(self._command) and depth:
            depth += {brackets[0]: 1, brackets[1]: -1}.get(self._command[close], 0)
            close += 1
        self._kept.append(kept)
        if set("'\"`\\") & set(self._command[at:close]):
            return self._read_no_further()
        return close

    def _backquoted(self, at: int) -> int:
        # What stands between backquotes a shell reads apart, later, so a quote in it opens nothing here.
        close = at + 1
        while close < len(self._command) and self._command[close] != "`":
            close += 2 if self._command[close] == "\\" else 1
        self._kept.append("``")
        return close + 1

    def _quote_opens(self, at: int) -> int:
        self._open.append((self._command[at], at))
        return self._keep(at)

    def _bracket_opens(self, at: int) -> int:
        # Brackets are followed only inside a substitution that double quotes hold, to find where it ends.
        if self._open:
            self._open.append(("(", at))
        return self._keep(at)

    def _bracket_closes(self, at: int) -> int:
        if self._open and self._open.pop()[0] == "$(":
            self._kept.append(')"')
            return at + 1
        return self._keep(at)

    def _comment(self, at: int) -> int:
        # A # starts a comment only at the start of a word; the comment runs to the end of its line. What was
        # kept last tells: a character that ends a word, unless a backslash made it part of one.
        last = self._kept[-1] if self._kept else "\n"
        if last[0] == "\\" or last[-1] not in _ENDS_A_WORD:
            return self._keep(at)
        # After a closing bracket a word goes on if the bracket closed a $( ... ), and does not if it closed ( ... ).
        if last[-1] == ")":
            return self._read_no_further()
        end = self._command.find("\n", at)
        return len(self._command) if end < 0 else end

    def _here_document(self, at: int) -> int:
        command = self._command
        if command.startswith("<<<", at):
            return self._keep(at, 3)  # a here-string: its text is a word of this line, and no lines follow for it
        tabs = command.startswith("<<-", at)
        found = _here_tag(command, at + 2 + tabs) if command.startswith("<<", at) else None
        if found is None:
            return self._keep(at)
        tag, quoted, end = found
        if set("$`") & set(tag):
            return self._read_no_further()
        self._waiting.append(("".join(self._kept), tag, quoted, tabs))
        return self._keep(at, end - at)

    def _line_ends(self, at: int) -> int:
        # The lines of the here-documents begun on this line follow it, one document after another.
        after = at + 1
        for before, tag, quoted, tabs in self._waiting:
            body, after = _here_body(self._command, after, tag, quoted, tabs)
            if quoted:
                self.quoted_documents.append((before, tag, body))
        self._waiting = []
        self._keep(at)
        return after


def _words(line: str) -> list[str]:
    """The words of the text of a ``_ShellLine``, with what joins commands (; & | ( ) < >) kept apart.

    Kept apart, so that in ``(cd data && python3 -c "...")`` the program is
    the quoted text and not that text with a bracket after it.
    """
    lexer = shlex.shlex(line, posix=True, punctuation_chars=True)
    lexer.whitespace_split = True
    lexer.commenters = ""  # a shell takes # for a comment only at the start of a word; those are already out
    return list(lexer)


def _is_python(word: str) -> bool:
    """Whether ``word`` names a Python as a command does: python, python3 or python3.12, with or without a path."""
    return re.fullmatch(r"python(3(\.\d+)?)?", word.rsplit("/", 1)[-1]) is not None


# The statements Python takes only at the start of a line, so that none can follow a semicolon.
_START_A_LINE = ("async", "class", "def", "for", "if", "try", "while", "with")


def _python_said(program: str) -> str | None:
    """What this machine's Python says when it cannot read ``program``, with the line it stopped at; None when it can.

    The program is compiled and never run.
    """
    try:
        with warnings.catch_warnings():
            # A warning, as for "\d" in a string, is no refusal to read, and must not reach the run's own output.
            warnings.simplefilter("ignore")
            # dont_inherit: read as a program of its own, not under this module's __future__ import.
            compile(program, "<the program>", "exec", dont_inherit=True)
    except ValueError as error:  # what no program text can hold: before Python 3.12, a null byte
        return f"{type(error).__name__}: {error}"
    except SyntaxError as error:
        said = f"{type(error).__name__}: {error.msg}"
        if error.lineno is None or error.text is None:
            return said
        text = error.text.rstrip("\n")
        at = max((error.offset or 1) - 1, 0)
        before, reached = text[:at], text[at:]
        said += f", at line {error.lineno} of the program"
        if reached:
            said += f", where it reached {reached!r}"
        if before.strip():
            said += f"{' after' if reached else ', at the end of'} {before!r}"
        word = re.match(r"\w+", reached)
        if word is not None and word[0] in _START_A_LINE and before.rstrip().endswith(";"):
            said += f". Python takes {word[0]} only at the start of a line, never after a semicolon"
        return said
    return None


def cannot_read(command: Any) -> str | None:
    """Why ``command`` cannot be read, in plain words; None when all that is read in it reads. Nothing is run.

    Read: the command as a shell line, which a quote that never closes keeps
    a shell from splitting into words; and every Python program the command's
    own text hands to Python, which this machine's Python compiles and never
    runs. Those programs are the word after ``-c`` where the word before
    ``-c`` is a Python (``python3 -c "..."``), and the lines of a
    here-document with a quoted tag where the words before its ``<<`` are a
    Python that reads its program from standard input (``python3 - <<'PY'``,
    ``python3 <<'PY'``). A word after ``-c`` that holds ``$`` or a backquote
    is not read: a shell may put something else there before Python sees it,
    so its text is not the program. Nothing else in a command is read, and a
    command is read only as far as ``_ShellLine`` follows it, so that a
    command reads does not say that it works.
    """
    if not isinstance(command, str):
        return f"run_command takes its command as text, one shell line; this call gave {given_as(command)}"
    line = _ShellLine(command)
    if line.unclosed is not None:
        # The whole line the quote stands in: what stood before it on that line, and what follows it there.
        start = command.rfind("\n", 0, line.unclosed) + 1
        end = command.find("\n", line.unclosed)
        after = command[line.unclosed + 1 : len(command) if end < 0 else end]
        before = command[start : line.unclosed]
        where = f"after {before!r}" if before else "it begins with"
        said = f"a shell cannot split it into words: the {command[line.unclosed]} {where} opens a quote that never closes"
        return said + (f", and the rest of that line is {after!r}" if after else "")
    words = _words(line.text)
    programs = [
        (f"the program after {words[index - 1]} -c", words[index + 1])
        for index in range(1, len(words) - 1)
        if words[index] == "-c" and _is_python(words[index - 1]) and not set("$`") & set(words[index + 1])
    ]
    for before, tag, body in line.quoted_documents:
        fed = _words(before)[-2:]
        if fed and _is_python(fed[-1]):
            programs.append((f"the program in the here-document {tag} fed to {fed[-1]}", body))
        elif len(fed) == 2 and fed[1] == "-" and _is_python(fed[0]):
            programs.append((f"the program in the here-document {tag} fed to {fed[0]} -", body))
    version = ".".join(map(str, sys.version_info[:3]))
    refused = [(what, said) for what, said in ((what, _python_said(program)) for what, program in programs) if said]
    if refused:
        return "; and ".join(f"this machine's Python {version} cannot read {what}. It said {said}" for what, said in refused)
    return None
