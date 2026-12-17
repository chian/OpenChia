"""What a parent takes from a child's report, and what code adds to the message of every run.

A parent that builds a child Episode says, as a list of needs, what it needs
back: each need {"name", "what", "for"}, and "measure" when the need is a task
score for one of the parent's measures. The built folder offers one piece per
need, under the need's name, and its report holds each asked piece in "found"
or says under "not_settled" why not; the runner's own ``report_problems``
judges that. The same code serves the parent that reads a real report and the
check that tries a folder before it is ever run, so the two cannot drift:
``need_problems`` admits a list of needs, ``code_given`` and ``asked_of`` are
what code adds to a run's message, ``needs_answered`` says which needs a report
answers, ``outcome_of`` reads how a piece says it came out, and ``read_report``
reads a report.

``read_report`` sorts every number in what was found, from what the report
itself holds: a parent reads no go of its child. A number is a task score for a
measure when it stands as the value of a row form inside a found piece
(``printed_numbers.row_forms``) that comes with what shows it, "shown_by":
{"command": the command, "line": the printed line that holds the number}, and
``printed_in`` finds that the line holds the number worked out, not written in
the command's own text; a sheet row is taken when the lines under its
"shown_by" hold its measurements so and the sheet is what the library's grader
gives for them, or, for a grader the built Episode's folder holds, when it has
every part of OWN_SHEET. Every other number was only written and is listed with
where it stood and why. One measurement is counted once: a single measurement
beside a sheet of a test of several measurements, for the same measure, from the
same go and command, whose value is the sheet's value to the digits the single
one was written with (within one unit of its last written digit), is the same
task score; the more certain of the two is taken and the other is listed as not
taken, with that reason.

Nothing a child's report holds makes this raise.
"""

from __future__ import annotations

import json
import math
import re
from typing import Any, Mapping, Sequence

from function_library.outcome_words.outcome_words import OUTCOME_WORDS
from function_library.printed_numbers.printed_numbers import numbers_in, printed_in, row_forms
from function_library.statistical_tests.statistical_tests import TESTS, single_measurement

# The parts a sheet of a built Episode's own grader holds; the same tuple as OWN_SHEET in GPAL's folder checks.
OWN_SHEET = ("test", "measured", "value", "certainty", "certainty_how", "assumptions")

CALCULATED, SIMULATED = "calculated", "simulated"

# -- needs ----------------------------------------------------------------------

NEED_PARTS = ("name", "what", "for")
NEED_NAME = re.compile(r"[A-Za-z][A-Za-z0-9_]*\Z")
# Where a message gives a built Episode its needs, the noted items it was built around, the measures it was built for,
# and the subject and conditions of the task's result.
NEEDS, SITUATION, MEASURES, SUBJECT, CONDITIONS = "needs", "situation", "measures", "subject", "conditions"
# Where a design request holds an example of what the parent would pass the Episode built under "given" when it runs
# it, real values under the names it would use; every real go and try of the folder is sent them.
PASS_IN = "pass_in"
# The parts every message carries as its own; a piece of "given" by one of these names is another thing.
MESSAGE_PARTS = ("settle", "for", "asked", "given")


def need_problems(needs: Any, measures: Sequence[str]) -> list[str]:
    """Why a list of needs cannot be used, one sentence each; [] when it can. ``measures`` are the measure names a
    need's "measure" may name. A part beyond NEED_PARTS and "measure" is no problem: it is not kept."""

    if not isinstance(needs, list) or not needs:
        return ['"needs" is a list of at least one need {"name", "what", "for"}']
    problems, names = [], []
    for index, need in enumerate(needs):
        where = f"needs[{index}]"
        if not isinstance(need, dict):
            problems.append(f'{where} is an object {{"name", "what", "for"}}')
            continue
        missing = [part for part in NEED_PARTS if not isinstance(need.get(part), str) or not need[part].strip()]
        if missing:
            problems.append(f"{where} gives no text for {', '.join(missing)}")
            continue
        if not NEED_NAME.match(need["name"]):
            problems.append(f'{where}.name "{need["name"]}" is a letter followed by letters, digits and _, so it can name a piece')
        elif need["name"] in MESSAGE_PARTS or need["name"] in names:
            problems.append(f'{where}.name "{need["name"]}" is taken: every need has a name of its own, and none of {list(MESSAGE_PARTS)}')
        names.append(need["name"])
        if need.get("measure") is not None and need["measure"] not in measures:
            problems.append(f'{where}.measure names one of the measures it is for: {list(measures)}')
    return problems


def admitted_needs(needs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Each need with its parts as text, and its "measure" when it names one."""

    return [
        {part: need[part].strip() for part in NEED_PARTS} | ({"measure": need["measure"]} if need.get("measure") is not None else {})
        for need in needs
    ]


def code_given(
    needs: Sequence[Mapping[str, Any]],
    situation: Sequence[Mapping[str, Any]],
    measures: Sequence[Mapping[str, Any]] = (),
    subject: Sequence[str] = (),
    conditions: Sequence[Mapping[str, Any]] = (),
) -> dict[str, Any]:
    """What code puts under "given" in the message of every run of a built Episode: its needs, when it was built
    around noted items those items, when it was built for measures those measures, and the subject and the conditions
    on what counts whenever the parent holds them."""

    given: dict[str, Any] = {}
    if needs:
        given[NEEDS] = [dict(need) for need in needs]
    if situation:
        given[SITUATION] = [dict(item) for item in situation]
    if measures:
        given[MEASURES] = [dict(measure) for measure in measures]
    if subject:
        given[SUBJECT] = list(subject)
    if conditions:
        given[CONDITIONS] = [dict(condition) for condition in conditions]
    return given


def asked_of(needs: Sequence[Mapping[str, Any]], asked: Any = None) -> Any:
    """What a run's message asks: as the parent's request names it, or, when it names nothing, every need by name."""

    return [need["name"] for need in needs] if asked is None else asked


def needs_words(needs: Sequence[Mapping[str, Any]]) -> str:
    """The needs in words, one line each: name (and measure), what, and what the parent will do with it."""

    return "\n".join(
        f'- {need["name"]}{" (for " + need["measure"] + ")" if need.get("measure") else ""}: {need["what"]} For: {need["for"]}'
        for need in needs
    )


def needs_answered(needs: Sequence[Mapping[str, Any]], found: Any) -> list[str]:
    """The names of the needs a report's "found" answers: each whose name is in it, and for a need of a measure, whose
    piece holds a row form or a sheet row for that measure that stands shown by the command that printed it, as
    ``read_report`` takes a row (``shown_problem``): a parent counts no other, so no other answers such a need."""

    if not isinstance(found, Mapping):
        return []
    answered = []
    for need in needs:
        if need["name"] not in found:
            continue
        if need.get("measure") is not None:
            value = found[need["name"]]
            rows = [form for form in row_forms(value) if form["measure"] == need["measure"] and shown_problem(value_at(value, form["at"]), [form["value"]]) is None]
            rows += [row for row in _sheet_forms(value) if row.get("measure") == need["measure"] and shown_problem(row, sheet_numbers(row)) is None]
            if not rows:
                continue
        answered.append(need["name"])
    return answered


def outcome_of(value: Any) -> tuple[str | None, Any]:
    """How a piece of a report says it came out: the library's word for that (``outcome_words``) and what stands with
    it, such as what a failure said; (None, the value) for a piece that holds no such word, which in "found" is the
    found thing itself. The word is read wherever the piece stands, as the piece's whole value, as the start of its
    text, or as the "outcome" of an entry {"what", "outcome", "holds"}."""

    if isinstance(value, Mapping):
        word = value.get("outcome")
        return (word, value.get("holds")) if isinstance(word, str) and word in OUTCOME_WORDS else (None, value)
    if isinstance(value, str):
        text = value.strip()
        for word in OUTCOME_WORDS:
            rest = text[len(word) :]
            if text.startswith(word) and (not rest or not (rest[0].isalnum() or rest[0] == "_")):
                return word, rest.lstrip(" :,;.-(").rstrip(") ") or None
    return None, value


def _sheet_forms(value: Any) -> list[Mapping[str, Any]]:
    found, waiting = [], [value]
    while waiting:
        item = waiting.pop()
        if _is_sheet_row(item):
            found.append(item)
        if isinstance(item, Mapping):
            waiting.extend(item.values())
        elif isinstance(item, (list, tuple)):
            waiting.extend(item)
    return found


# -- rows and what was only written ----------------------------------------------------

# The parts of an object that reports a number for a measure that say where to look: the go, and the command if named.
WHERE_TO_LOOK = ("go", "command")
# Where a row holds what shows its number: the command that printed it and the printed line that holds it (for a
# sheet, the line or the lines that hold its measurements).
SHOWN_BY = "shown_by"
# The parts of a sheet row that are read as its own.
SHEET_ROW = ("measure", "sheet", "way", SHOWN_BY, *WHERE_TO_LOOK)
# The parts of a sheet that say how certain it is, which a library grader's sheet does not hold until it is read.
CERTAINTY_PARTS = ("certainty", "certainty_how")
# What would count, at the end of the reason a sheet row is not taken.
SHEET_AGAIN = (
    'a sheet counts when it is what a library test\'s grader returned for measurements the lines under its "shown_by" '
    "hold, printed by the command named there, or a sheet of the Episode's own grader with every part of its form "
    "whose measurements those lines hold"
)
# Why a row that comes without what shows it is no task score, and what a number's line and command are called.
NOT_SHOWN = (
    'it comes without "shown_by", {"command": the command that printed it, "line": the printed line that holds it}, so '
    "nothing shows that a command worked it out"
)
SHOWN_MALFORMED = '"shown_by" holds "command", the command as text, and "line", the printed line that holds the number (for a sheet, the line or a list of the lines)'
SHOWN_CALLED = 'the command under "shown_by", by the line given there,'
SHOWN_COUNTS = 'a number counts when the line under "shown_by" holds it and the command there worked it out and printed it'
NOT_REPORTED = 'it does not stand as "value" in an object {"measure", "value", "go"}, so nothing names the go that printed it'
ONCE = "the same task score as the {test} sheet of that measure from the same go and command, which is more certain, so it is counted once, there"
ONCE_SHEET = "the same task score as a single measurement of that measure from the same go and command, which is more certain, so it is counted once, there"


def scale_of(measure: Mapping[str, Any]) -> float:
    """The scale a test's sheet is read for on ``measure``: the way from its without_work to its target; 1 for a
    measure that names neither, as a designing Episode's measures name only a name and a meaning."""

    if "target" in measure and "without_work" in measure:
        return float(measure["target"]) - float(measure["without_work"])
    return 1.0


def certainty_for(measure: Mapping[str, Any], sheet: Mapping[str, Any]) -> dict[str, Any]:
    """How certain a sheet of a library test is as a task score on ``measure``, as that sheet's own test reads it."""

    return TESTS[sheet["test"]].certainty(dict(sheet), scale_of(measure))


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _shown(reported: Mapping[str, Any]) -> tuple[dict[str, Any] | None, str]:
    """What a row says shows its number, as a command the library's printed-number functions read ({"command",
    "exit_code", "output"}, the output the line or lines given); or None with why it cannot be read."""

    shown = reported.get(SHOWN_BY)
    if shown is None:
        return None, NOT_SHOWN
    if not isinstance(shown, Mapping):
        return None, SHOWN_MALFORMED
    command, line = shown.get("command"), shown.get("line")
    lines = [line] if isinstance(line, str) else line
    if not isinstance(command, str) or not command.strip() or not isinstance(lines, list) or not lines or not all(isinstance(each, str) for each in lines):
        return None, SHOWN_MALFORMED
    return {"command": command, "exit_code": None, "output": "\n".join(lines)}, ""


def shown_problem(reported: Any, numbers: Sequence[Any]) -> str | None:
    """Why a reported row, or a sheet row, does not stand shown by the command that printed it, as ``read_report``
    reads one; None when it does: its "shown_by" can be read and its lines hold each of ``numbers`` worked out by that
    command, not written in the command's own text. The same functions ``read_report`` uses decide it, so a check of a
    folder and the parent reading its report cannot differ on it."""

    if not isinstance(reported, Mapping):
        return NOT_SHOWN
    shown, why = _shown(reported)
    if shown is None:
        return why
    for number in numbers:
        printed = printed_in(number, shown, SHOWN_CALLED, SHOWN_COUNTS)
        if not printed["printed"]:
            return printed["why"]
    return None


def value_at(value: Any, at: Sequence[Any]) -> Any:
    """What stands in ``value`` at the keys and list positions ``at`` (as ``row_forms`` gives them); None when nothing
    does."""

    for step in at:
        try:
            value = value[step]
        except (KeyError, IndexError, TypeError):
            return None
    return value


def sheet_numbers(row: Mapping[str, Any]) -> list[Any]:
    """The measurements a sheet row's sheet was filled from: a library test's by its measurement names, an Episode's
    own grader's every number under "measured"."""

    sheet = row.get("sheet")
    if not isinstance(sheet, Mapping):
        return []
    if isinstance(sheet.get("test"), str) and sheet["test"] in TESTS:
        measured = _library_measurements(sheet)
        if measured is not None:
            return [number for _, number in measured]
    return [number for _, number in numbers_in(sheet.get("measured") or {})]


def _is_count(value: Any) -> bool:
    """A go or command number: a whole number from 1."""

    return isinstance(value, int) and not isinstance(value, bool) and value >= 1


def _where(path: Sequence[Any]) -> str:
    """A path into what was found, as text: ``scores.held_out[0].value``."""

    text = str(path[0])
    for step in path[1:]:
        text += f"[{step}]" if isinstance(step, int) else f".{step}"
    return text


def _is_reported(value: Any) -> bool:
    """An object that reports a value for a measure, in row form or missing a part of it."""

    return isinstance(value, Mapping) and isinstance(value.get("measure"), str) and "value" in value


def _is_sheet_row(value: Any) -> bool:
    """An object that reports a filled sheet for a measure: its measure, the sheet and the go."""

    return isinstance(value, Mapping) and isinstance(value.get("measure"), str) and isinstance(value.get("sheet"), Mapping) and "go" in value


def _library_measurements(sheet: Mapping[str, Any]) -> list[tuple[str, Any]] | None:
    measured = sheet.get("measured")
    names = TESTS[sheet["test"]].measures
    if not isinstance(measured, Mapping) or any(name not in measured for name in names):
        return None
    return [(name, number) for name in names for number in (measured[name] if isinstance(measured[name], list) else [measured[name]])]


def _is_certainty(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value) and 0.0 <= value <= 1.0


def _decimals(value: Any) -> int:
    """How many digits after the point ``value`` was written with, as JSON writes it."""

    written = repr(float(value)) if isinstance(value, float) else str(value)
    if "e" in written or "E" in written:
        return 0
    return len(written.split(".", 1)[1]) if "." in written else 0


class _Sorting:
    """The rows and the written numbers of one report, sorted as its found pieces are walked."""

    def __init__(self, child: str, run: int, measures: Sequence[Mapping[str, Any]], found: Mapping[str, Any]) -> None:
        self.child = child
        self.run = run
        self.measures = {measure["name"]: measure for measure in measures}
        self.row_forms = {form["at"]: form for form in row_forms(found)}
        self.rows: list[dict[str, Any]] = []
        self.written: list[dict[str, Any]] = []
        # The found piece each row stood in, in the same order, which says where a row counted once stood.
        self.row_pieces: list[str] = []

    def _write(self, path: Sequence[Any], number: Any, why: str) -> None:
        self.written.append({"where": _where(path), "value": number, "why": why})

    def _keep(self, row: dict[str, Any], path: Sequence[Any]) -> None:
        self.rows.append(row)
        self.row_pieces.append(str(path[0]))

    def walk(self, value: Any, path: tuple[Any, ...]) -> None:
        if _is_number(value):
            self._write(path, value, NOT_REPORTED)
        elif _is_sheet_row(value):
            self._sheet_row(value, path)
        elif _is_reported(value):
            self._reported(value, path)
        elif isinstance(value, Mapping):
            for key, item in value.items():
                self.walk(item, path + (key,))
        elif isinstance(value, (list, tuple)):
            for position, item in enumerate(value):
                self.walk(item, path + (position,))

    def _row_or_why(self, reported: Mapping[str, Any], path: tuple[Any, ...]) -> tuple[dict[str, Any] | None, str]:
        measure = reported["measure"]
        if measure not in self.measures:
            return None, f'the parent has named no measure "{measure}"'
        form = self.row_forms.get(path)
        if form is None:
            return None, f'it is reported for "{measure}" without "go", so nothing names the go that printed it'
        value, go = form["value"], form["go"]
        if not _is_count(go):
            return None, f'it stands for "{measure}" with a "go" that is not a go number (a whole number from 1)'
        shown, why = _shown(reported)
        if shown is None:
            return None, why
        printed = printed_in(value, shown, SHOWN_CALLED, SHOWN_COUNTS)
        if not printed["printed"]:
            return None, printed["why"]
        row = {
            "measure": measure,
            "value": value,
            "test": "single_measurement",
            **self._one_measurement(measure, value),
            "way": SIMULATED if reported.get("way") == SIMULATED else CALCULATED,
            "truth": None,
            "episode": self.child,
            "run": self.run,
            "go": go,
            "printed_by": shown["command"],
            "line": printed["line"],
        }
        if row in self.rows:
            return None, "this report already gave the same row"
        return row, ""

    def _printed(self, measurements: list[tuple[str, Any]], shown: Mapping[str, Any]) -> tuple[bool, str]:
        """Whether the lines a sheet row gives hold every measurement worked out, and if not, why."""

        whys = []
        for name, number in measurements:
            printed = printed_in(number, shown, SHOWN_CALLED, SHOWN_COUNTS)
            if not printed["printed"]:
                whys.append(f"{name} {number}: {printed['why']}")
        if whys or not measurements:
            return False, "; ".join(whys) or "the sheet names no measurement it was filled from"
        return True, ""

    def _library_sheet(self, sheet: Mapping[str, Any], measure: Mapping[str, Any], shown: Mapping[str, Any]) -> tuple[dict[str, Any] | None, str]:
        test = TESTS[sheet["test"]]
        measurements = _library_measurements(sheet)
        if measurements is None:
            return None, f'its sheet does not hold under "measured" every measurement "{sheet["test"]}" takes: {list(test.measures)}'
        printed, why = self._printed(measurements, shown)
        if not printed:
            return None, why
        given = {key: value for key, value in sheet.items() if key not in CERTAINTY_PARTS}
        try:
            parameters = dict(sheet.get("parameters") or {})
            library = json.loads(json.dumps(test.grader(*(sheet["measured"][name] for name in test.measures), **parameters)))
        except (ValueError, TypeError) as error:
            return None, f'the library\'s grader of "{sheet["test"]}" takes no such measurements: {error}'
        if library != given:
            return None, f'its sheet is not what the library\'s grader of "{sheet["test"]}" gives for its measurements, so it is not taken for the library\'s'
        if library["value"] is None:
            return None, f'the sheet of "{sheet["test"]}" has no value: ' + "; ".join(library["missing"])
        return {"sheet": dict(sheet), **certainty_for(measure, library)}, ""

    def _own_sheet(self, sheet: Mapping[str, Any], shown: Mapping[str, Any]) -> tuple[dict[str, Any] | None, str]:
        missing = [part for part in OWN_SHEET if part not in sheet]
        if missing:
            return None, f"its sheet is of no library test, and a sheet of the Episode's own grader holds every part of {list(OWN_SHEET)}; it lacks {missing}"
        if not _is_certainty(sheet["certainty"]) or not isinstance(sheet["value"], (int, float)) or isinstance(sheet["value"], bool):
            return None, "its sheet's value is a number and its certainty a number from 0 to 1"
        if not isinstance(sheet["measured"], Mapping):
            return None, 'its sheet\'s "measured" holds what it was filled from'
        printed, why = self._printed([(str(path), number) for path, number in numbers_in(sheet["measured"])], shown)
        if not printed:
            return None, why
        return {"sheet": dict(sheet), "certainty": float(sheet["certainty"]), "certainty_how": sheet["certainty_how"], "graded_by": f"the own grader of {self.child}"}, ""

    def _sheet_row_or_why(self, reported: Mapping[str, Any]) -> tuple[dict[str, Any] | None, str]:
        measure, sheet, go = reported["measure"], reported["sheet"], reported["go"]
        if measure not in self.measures:
            return None, f'the parent has named no measure "{measure}"'
        named = self.measures[measure]
        if not isinstance(sheet.get("test"), str):
            return None, 'its sheet names no "test"'
        if not _is_count(go):
            return None, f'it stands for "{measure}" with a "go" that is not a go number (a whole number from 1)'
        shown, why = _shown(reported)
        if shown is None:
            return None, why
        if sheet["test"] in TESTS:
            piece, why = self._library_sheet(sheet, named, shown)
        else:
            piece, why = self._own_sheet(sheet, shown)
        if piece is None:
            return None, why
        value = piece["sheet"]["value"]
        lower, upper = piece["sheet"].get("lower"), piece["sheet"].get("upper")
        row = {
            "measure": measure,
            "value": value,
            **({"lower": lower, "upper": upper} if lower is not None and upper is not None else {}),
            "test": piece["sheet"]["test"],
            **piece,
            "way": SIMULATED if reported.get("way") == SIMULATED else CALCULATED,
            "truth": None,
            "episode": self.child,
            "run": self.run,
            "go": go,
            "printed_by": shown["command"],
        }
        if row in self.rows:
            return None, "this report already gave the same row"
        return row, ""

    def _sheet_row(self, reported: Mapping[str, Any], path: tuple[Any, ...]) -> None:
        row, why = self._sheet_row_or_why(reported)
        if row is not None:
            self._keep(row, path)
        else:
            self.written.append({"where": _where(path), "value": reported["sheet"].get("value"), "sheet": reported["sheet"], "why": f"{why}; {SHEET_AGAIN}"})
        for key, item in reported.items():
            if key not in SHEET_ROW:
                self.walk(item, path + (key,))

    def _one_measurement(self, measure: str, value: Any) -> dict[str, Any]:
        try:
            return certainty_for(self.measures[measure], single_measurement(float(value)))
        except (OverflowError, ValueError):
            return {}

    def _reported(self, reported: Mapping[str, Any], path: tuple[Any, ...]) -> None:
        measure, value = reported["measure"], reported["value"]
        if _is_number(value):
            row, why = self._row_or_why(reported, path)
            if row is not None:
                self._keep(row, path)
            else:
                self._write(path + ("value",), value, why)
        else:
            self.walk(value, path + ("value",))
        for key, item in reported.items():
            if key in ("measure", "value"):
                continue
            if key in WHERE_TO_LOOK and _is_number(item):
                if not _is_number(value):
                    self._write(path + (key,), item, f'it stands under "{key}" beside a "value" for "{measure}" that is not a number')
                elif not _is_count(item):
                    self._write(path + (key,), item, f'it stands under "{key}" for "{measure}" and is not a {key} number (a whole number from 1)')
                continue
            self.walk(item, path + (key,))

    def counted_once(self) -> None:
        """A single measurement beside a sheet of several measurements, for the same measure, run, go and command, whose
        value is the sheet's to the digits it was written with, is the same task score: the more certain is kept."""

        dropped: set[int] = set()
        for single_at, single in enumerate(self.rows):
            if single["test"] != "single_measurement" or not _is_number(single["value"]) or single_at in dropped:
                continue
            for sheet_at, sheet in enumerate(self.rows):
                several = sheet["test"] != "single_measurement" and sheet.get("sheet") is not None
                same = several and sheet_at not in dropped and all(sheet.get(part) == single.get(part) for part in ("measure", "run", "go", "printed_by"))
                if not same or not _is_number(sheet["value"]):
                    continue
                if abs(float(sheet["value"]) - float(single["value"])) > 10.0 ** -_decimals(single["value"]) * (1 + 1e-9):
                    continue
                keep_sheet = float(sheet.get("certainty") or 0.0) >= float(single.get("certainty") or 0.0)
                gone, kept = (single_at, sheet) if keep_sheet else (sheet_at, single)
                dropped.add(gone)
                row = self.rows[gone]
                why = ONCE.format(test=kept["test"]) if keep_sheet else ONCE_SHEET
                self.written.append({"where": f"{self.row_pieces[gone]} ({row['test']})", "value": row["value"], "why": why, "counted_once": True})
                break
        self.rows = [row for at, row in enumerate(self.rows) if at not in dropped]
        self.row_pieces = [piece for at, piece in enumerate(self.row_pieces) if at not in dropped]


# -- the report ---------------------------------------------------------------------------


def read_report(child: str, report: Mapping[str, Any], measures: Sequence[Mapping[str, Any]], run: int) -> dict[str, Any]:
    """What a parent takes from the report of a run of a built Episode: its task scores and the numbers only written,
    read from what the report itself holds.

    ``measures`` are the parent's measures (each with "name", and "without_work" and "target" when the parent has
    them) and ``run`` the run's count among the runs of ``child``. Returns {"rows", "written"}.
    """

    found = report.get("found") if isinstance(report.get("found"), Mapping) else {}
    sorting = _Sorting(child, run, measures, found)
    for piece, value in found.items():
        sorting.walk(value, (piece,))
    sorting.counted_once()
    return {"rows": sorting.rows, "written": sorting.written}
