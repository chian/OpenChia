"""The stand-in judge: how much of a file a hidden judge would count, read before the judge reads it.

Some tasks are scored by a judge the run never meets: the statement says what to
hand in, and nothing of how its content is scored. What that judge will check is
not something code can know, so code does not decide it: the stand-in judge, a
model asked by code, decides what to check, and code only asks it and tabulates
the answers, each a basic yes-or-no question.

``judge_file`` reads one file's content, as the judge would, in two kinds of ask,
each made by code with its own role and instructions, none shown anything of the
asking Episode's reasoning:

  questions   once a run: one ask, shown only the task statement and the judge
              the root named (who or what scores the work, against what, the
              file it reads, the words it was read from), acts as that judge and
              writes down what it would check in the handed-in file: as many
              different versions as judges of that kind differ in what they
              check, each as one judge of that kind would write it, each a list
              of yes-or-no questions answerable from the file alone and each
              worth the same. How many is the stand-in's judgment, not a number
              of code's: a task one judge would score alike gets one, a task
              judges score differently gets several; the certainty, read from
              how far the versions' scores differ, keeps that honest. The same
              model asked the same question again is no second look, so one
              reply holds the versions, made to differ. Every version given and
              every question in it is kept: nothing of the reply is cut. The versions are handed back to be kept for
              the whole run and never made again, so readings of different
              contents of the file are made by the same questions.
  answers     each time the file has content not judged yet: every question of
              every version answered yes or no by asks shown the file whole and
              the questions, and nothing else. The questions are read in
              windows, as a long source is: the first ask takes them all, and an
              ask whose reply cannot be used, or that the service refuses, is
              made again over each half of its window, so the window follows
              what an ask can take and every question is still asked. When even
              one question cannot be asked of the whole file, the file is read
              in windows, in order, as a long source is: each window's ask is
              shown what the earlier windows showed for each question and
              answers for the file so far, and a window still too long is split
              again, so every question is answered of the whole file.

A version's score is its share of yes. The sheet (``sheet_of``) gives the mean of
the versions' scores and the range that mean is expected to lie in, worked out
from how far those scores differ by the library's rule for several scores
(``statistical_tests.scores_over_splits``), how each number was made, what it
assumes, what is missing, every answer, and the questions answered no, those that
most versions ask first (``answered_no``). Its certainty is read by the rule the
statistical tests use for a range (``certainty_of_judging``).

``typed_in`` is the one reading of "words the Episode typed, not words a command
printed", which the root's own check of what shows a requirement met reads.

An ask that fails or answers what cannot be used leaves the judging unmade, with
why, and raises nothing: whoever judges goes on, and judges again when the file
next changes. ``read_whole`` reads a file whole through the library's ``read_text``, so
it works whatever the run's terminal is.
"""

from __future__ import annotations

from dataclasses import dataclass

import re
from typing import Any, Awaitable, Callable, Mapping, Sequence

from gpal.episodic_workflow.episode_support.model_asking import ModelUnavailable, Rejection, RequestRefused, ask_model
from gpal.episodic_workflow.episode_support.statistical_tests import _no_less_than_one_measurement, _range_share, scores_over_splits

# The name of this grader, as its sheet and every row made from it carry it.
TEST = "stand_in_judge"
QUESTIONS_ROLE = "stand_in_judge.questions"
ANSWERS_ROLE = "stand_in_judge.answers"
YES, NO = "yes", "no"

Ask = Callable[..., Awaitable[Any]]


def _spaced(text: str) -> str:
    return " ".join(text.split())


def typed_in(words: str, typed: Sequence[str]) -> int | None:
    """The place in ``typed`` of the first text the run typed itself that ``words`` stand in, case and runs of spaces
    ignored; None when they stand in none. Words that stand in a command's own text, or in the task statement, were
    put there by the run, so a command printing them shows nothing found."""

    looked = _spaced(words).casefold()
    return next((place for place, text in enumerate(typed) if looked in _spaced(text).casefold()), None)


async def read_whole(read: Ask, path: str) -> dict[str, Any]:
    """The text of the file at ``path`` as the library's ``read_text`` (bound and handed as ``read``) gives it, whole
    and as written: {"text"}, or {"text": None, "why"} when it cannot be read."""

    answered = await read(path)
    if not answered.get("found"):
        return {"text": None, "why": answered.get("error") or f"{path} was not found"}
    return {"text": answered.get("text") or ""}


# -- the asks ---------------------------------------------------------------------------------------------------------

_TEXT = {"type": "string"}


def _judge_said(judge: Mapping[str, Any]) -> str:
    said = f"Who or what scores the work, and against what: {judge.get('who')}\nThe file it reads: {judge.get('file')}"
    quoted = judge.get("quoted_from_task")
    if quoted:
        how = "says how the work is scored" if judge.get("said") == "stated" else "this reading of the judge is inferred from"
        said += f'\nThe words of the task statement that {how}: "{quoted}"'
    return said


QUESTIONS_INSTRUCTIONS = """You stand in for the judge who will score a file handed in for a task. You are given the statement of the task and who or what scores the work, and against what. Write down what that judge would check in the handed-in file, as separate questions, each answered yes or no by reading the file alone, each worth the same, a yes meaning the file has what the judge counts. Say in each question what the judge looks for (the fact, the point, the item), so that someone with the file and nothing else can answer it.

Judges of this kind differ in what they check, so write as many different versions as such judges differ, each as a different judge of that kind would write it, the one you find most likely first: one version when any judge of that kind would check the same things, more when they would not.

The reply is one JSON object, {"versions": [{"questions": ["<a yes-or-no question>", ...]}, ...]}, one version for each different judge."""
# The form of the questions reply: at least one version, each of at least one question, and no ceiling on either; its
# check (``admit_versions``) admits the same, so whatever the reply holds is kept and nothing is cut from it.
QUESTIONS_FORM = {
    "type": "object",
    "properties": {
        "versions": {
            "type": "array",
            "minItems": 1,
            "items": {"type": "object", "properties": {"questions": {"type": "array", "minItems": 1, "items": _TEXT}}, "required": ["questions"]},
        }
    },
    "required": ["versions"],
}


def admit_versions(value: Any) -> list[dict[str, Any]]:
    """The questions reply as ``QUESTIONS_FORM`` allows it: every version given, each {"questions": every question it
    gives}; a reply without a version, or with a version of no question, is refused. A question of no words says
    nothing and is not one."""

    versions = value.get("versions") if isinstance(value, dict) else None
    if not isinstance(versions, list) or not versions:
        raise Rejection("missing_part", "versions", '"versions" is a list of at least one {"questions": [...]}')
    kept = []
    for version in versions:
        listed = version.get("questions") if isinstance(version, dict) else None
        questions = [_spaced(question) for question in listed if isinstance(question, str) and question.strip()] if isinstance(listed, list) else []
        if not questions:
            raise Rejection("malformed_part", "versions", 'each version is {"questions": [<at least one yes-or-no question>]}')
        kept.append({"questions": questions})
    return kept


ANSWERS_INSTRUCTIONS = """You are given the content of a file handed in for a task and a numbered list of questions about it. Answer each question with yes or no from the file alone: yes only when the file plainly has what the question asks for; no when it says something else, says nothing of it, or you cannot tell from the file.

The reply is one JSON object, {"answers": [{"question": <the question's number>, "answer": "yes" or "no"}, ...]}, one entry for each question."""
_ANSWER = {"question": {"type": "integer"}, "answer": {"type": "string", "enum": [YES, NO]}}
ANSWERS_FORM = {
    "type": "object",
    "properties": {"answers": {"type": "array", "items": {"type": "object", "properties": _ANSWER, "required": list(_ANSWER)}}},
    "required": ["answers"],
}


def _admitter(numbers: Sequence[int]) -> Callable[[Any], dict[int, bool]]:
    """What admits one yes-or-no reply: every question numbered in ``numbers`` answered once, yes or no; each number
    with whether it was yes."""

    def admit(value: Any) -> dict[int, bool]:
        answers = value.get("answers") if isinstance(value, dict) else None
        if not isinstance(answers, list):
            raise Rejection("malformed_part", "answers", '"answers" is a list with one entry for each question')
        taken: dict[int, bool] = {}
        for index, answer in enumerate(answers):
            number = answer.get("question") if isinstance(answer, dict) else None
            if isinstance(number, float) and number.is_integer():
                number = int(number)
            if number not in numbers or number in taken or answer.get("answer") not in (YES, NO):
                raise Rejection(
                    "malformed_part", f"answers[{index}]", f'each entry is {{"question": <one of {list(numbers)}, once>, "answer": "yes" or "no"}}'
                )
            taken[number] = answer["answer"] == YES
        missing = [number for number in numbers if number not in taken]
        if missing:
            raise Rejection("missing_part", "answers", f"questions {missing} have no answer; answer each question once")
        return taken

    return admit


async def versions_of(statement: str, judge: Mapping[str, Any], ask: Ask = ask_model) -> list[dict[str, Any]]:
    """What the judge would check, as the stand-in judge writes it from the statement and the judge alone: each
    version {"questions"}, every question it gave."""

    text = f"THE STATEMENT OF THE TASK\n\n{statement}\n\nWHO JUDGES THE WORK\n\n{_judge_said(judge)}"
    return await ask(QUESTIONS_ROLE, QUESTIONS_INSTRUCTIONS, text, admit_versions, QUESTIONS_FORM)


# -- reading a long file in windows ------------------------------------------------------------------------------
#
# A file too long for one ask is read as a long source is: in windows, in order, nothing cut. Three things go wrong at
# the seams, and each is met here. A seam can cut what a question is about in half (a row, a cell, a sentence), so a
# window ends only at a natural boundary, the coarsest that keeps it near the middle, and the unit before the seam is
# given again at the start of the next window, so anything the seam touches stands whole in one of them. That repeated
# part could be counted twice, so the next window's ask is shown it apart, as read already. And questions combine
# differently (one mention settles "does it name X", one break settles "is every cell short", a count needs everything),
# so each window's ask says for each question whether its answer is settled whatever follows or holds only so far: a
# settled answer rests on words of the window, which code finds there or does not take as settled, and it is final;
# an answer only so far is carried to the next window with its note, and the last such answer is the file's.

# The boundaries a window may end at, the coarsest first.
_SEAMS = ("\n\n", "\n", ". ", "; ", ", ", " ")


def _seam(text: str) -> tuple[int, int]:
    """Where ``text`` is cut in two and where the second window starts: the cut at the natural boundary, of the
    coarsest kind with one in the text's middle half, nearest its middle; the second window starting at the beginning of
    the unit before the cut, so that unit is in both, when that unit is shorter than what is new in the second window
    (a longer one would leave the second window nearly as long as the text, and the splitting would not shrink it). A
    text with no such boundary is cut at its middle, with nothing repeated."""

    middle, quarter = len(text) // 2, len(text) // 4
    for seam in _SEAMS:
        cuts = [found.end() for found in re.finditer(re.escape(seam), text) if quarter <= found.end() <= len(text) - quarter]
        if not cuts:
            continue
        cut = min(cuts, key=lambda end: abs(end - middle))
        before = text.rfind(seam, 0, cut - len(seam))
        start = before + len(seam) if before >= 0 else cut
        return (cut, start) if cut - start < len(text) - cut else (cut, cut)
    return middle, middle


@dataclass
class _Window:
    text: str  # the whole window, the repeated part first
    repeated: int  # how many of its first characters repeat the end of the window before it


def _split(window: _Window) -> list[_Window]:
    """``window`` in two at its seam, the unit before the seam in both. The first keeps what ``window`` repeated."""

    cut, start = _seam(window.text)
    if start < window.repeated:  # the seam fell in the repeated part: nothing new would be in the first window
        start = cut
    return [_Window(window.text[:cut], min(window.repeated, cut)), _Window(window.text[start:], cut - start)]


SETTLED_YES, SETTLED_NO, SO_FAR_YES, SO_FAR_NO = "settled yes", "settled no", "so far yes", "so far no"
ACROSS_INSTRUCTIONS = f"""You are given one part of a file handed in for a task, the parts read in order, and a numbered list of questions about the whole file. When this part begins with words repeated from the end of the part before, they are shown apart: they were read already, so do not count what they hold again. For each question you are also given what the earlier parts showed for it, when there were earlier parts.

Answer each question for the whole file, with one of four answers:
- "{SETTLED_YES}": the file has what the question asks for, whatever the parts still to come hold;
- "{SETTLED_NO}": the file does not, whatever the parts still to come hold (as when a question about every item meets one that fails it);
- "{SO_FAR_YES}" or "{SO_FAR_NO}": the answer for the file as read so far, which a later part could change.
A settled answer rests on words of this part: give them, copied exactly, as "quote". With every answer give "note": in a few words, what the file so far shows for the question, so the next part can be read with it.

The reply is one JSON object, {{"answers": [{{"question": <the question's number>, "answer": "<one of the four>", "note": "...", "quote": "<words of this part, for a settled answer>"}}, ...]}}, one entry for each question."""
_ANSWER_ACROSS = {
    "question": {"type": "integer"},
    "answer": {"type": "string", "enum": [SETTLED_YES, SETTLED_NO, SO_FAR_YES, SO_FAR_NO]},
    "note": _TEXT,
    "quote": _TEXT,
}
ACROSS_FORM = {
    "type": "object",
    "properties": {"answers": {"type": "array", "items": {"type": "object", "properties": _ANSWER_ACROSS, "required": ["question", "answer", "note"]}}},
    "required": ["answers"],
}


def _across_admitter(numbers: Sequence[int], window: _Window) -> Callable[[Any], dict[int, dict[str, Any]]]:
    """What admits one reply about one window: every question in ``numbers`` answered once with one of the four
    answers; each number with {"answer", "note", "quote"}. A settled answer whose quote code does not find in the
    window is taken as an answer so far, with "quote_not_found" saying so: settled rests on words the window holds."""

    held = _spaced(window.text).casefold()

    def admit(value: Any) -> dict[int, dict[str, Any]]:
        answers = value.get("answers") if isinstance(value, dict) else None
        if not isinstance(answers, list):
            raise Rejection("malformed_part", "answers", '"answers" is a list with one entry for each question')
        taken: dict[int, dict[str, Any]] = {}
        for index, answer in enumerate(answers):
            number = answer.get("question") if isinstance(answer, dict) else None
            if isinstance(number, float) and number.is_integer():
                number = int(number)
            if number not in numbers or number in taken or answer.get("answer") not in _ANSWER_ACROSS["answer"]["enum"]:
                raise Rejection(
                    "malformed_part", f"answers[{index}]", f'each entry is {{"question": <one of {list(numbers)}, once>, "answer": <one of the four>, "note"}}'
                )
            entry = {"answer": answer["answer"], "note": str(answer.get("note") or "").strip(), "quote": str(answer.get("quote") or "").strip()}
            if entry["answer"] in (SETTLED_YES, SETTLED_NO) and not (entry["quote"] and _spaced(entry["quote"]).casefold() in held):
                entry["quote_not_found"] = entry["answer"]
                entry["answer"] = SO_FAR_YES if entry["answer"] == SETTLED_YES else SO_FAR_NO
            taken[number] = entry
        missing = [number for number in numbers if number not in taken]
        if missing:
            raise Rejection("missing_part", "answers", f"questions {missing} have no answer; answer each question once")
        return taken

    return admit


class _FileTooLong(Exception):
    """One question with the file as shown could still not be asked: the file, not the questions, is too long."""


def _shown_window(window: _Window) -> str:
    if not window.repeated:
        return f"THE PART OF THE FILE\n\n{window.text}"
    return (
        f"REPEATED FROM THE END OF THE PART BEFORE (read already; do not count it again)\n\n{window.text[: window.repeated]}"
        f"\n\nNEW IN THIS PART\n\n{window.text[window.repeated :]}"
    )


async def _over_questions(ask: Ask, numbers: list[int], listed_as: Callable[[int], str], asks: list[int], content: str | None = None,
                          window: _Window | None = None, notes: Mapping[int, str] | None = None) -> dict[int, Any]:
    """Every question in ``numbers`` answered, of the file whole (``content``) or of one window of it (``window``, with
    the ``notes`` the earlier windows left), the questions read in windows: the first ask takes them all, and an ask
    whose reply cannot be used, or that the service refuses, is made again over each half of its window. A question
    asked alone that the service still refuses raises ``_FileTooLong``; one whose reply still cannot be used raises
    what its ask raised."""

    taken: dict[int, Any] = {}
    pending = [list(numbers)]
    while pending:
        part = pending.pop(0)
        if window is None:
            listed = "\n".join(f"{number}. {listed_as(number)}" for number in part)
            text, instructions, form, admit = f"THE FILE'S CONTENT\n\n{content}\n\nTHE QUESTIONS\n\n{listed}", ANSWERS_INSTRUCTIONS, ANSWERS_FORM, _admitter(part)
        else:
            listed = "\n".join(f"{number}. {listed_as(number)}" + (f"\n   The earlier parts showed: {notes[number]}" if notes and notes.get(number) else "") for number in part)
            text, instructions, form, admit = f"{_shown_window(window)}\n\nTHE QUESTIONS\n\n{listed}", ACROSS_INSTRUCTIONS, ACROSS_FORM, _across_admitter(part, window)
        asks[0] += 1
        try:
            taken.update(await ask(ANSWERS_ROLE, instructions, text, admit, form))
        except (RequestRefused, Rejection) as refused:
            if len(part) > 1:
                pending[:0] = [part[: len(part) // 2], part[len(part) // 2 :]]
            elif isinstance(refused, RequestRefused):
                raise _FileTooLong() from None
            else:
                raise
    return taken


async def answers_to(content: str, versions: Sequence[Mapping[str, Any]], ask: Ask = ask_model) -> tuple[list[list[bool]], dict[str, Any]]:
    """For each version, whether each of its questions is answered yes of ``content``, as the model answers it, and how
    the reading went: {"answer_asks", "file_windows", and, when the file was read in windows, "how": for each question
    asked, the window that settled it and the words it rests on, or that it was answered so far to the last window}.

    The file is read whole when one ask can take it with at least one question. Otherwise it is read in windows, in
    order: each window ends at a natural boundary and the next begins with the unit before it, shown as read already;
    a window still too long is split again. A question settled in a window is final and not asked again; one answered
    only so far is carried, with its note, and its last answer is the file's."""

    asked = [(place, question) for place, version in enumerate(versions) for question in version["questions"]]
    numbers = list(range(1, len(asked) + 1))
    asks = [0]

    def listed_as(number: int) -> str:
        return asked[number - 1][1]

    how: dict[int, dict[str, Any]] = {}
    try:
        taken = await _over_questions(ask, numbers, listed_as, asks, content=content)
        windows_read = 1
    except _FileTooLong:
        state: dict[int, dict[str, Any]] = {}
        windows, windows_read = _split(_Window(content, 0)), 0
        while windows:
            window = windows.pop(0)
            open_numbers = [number for number in numbers if number not in how]
            if not open_numbers:
                break
            try:
                read = await _over_questions(ask, open_numbers, listed_as, asks, window=window, notes={n: state[n]["note"] for n in state})
            except _FileTooLong:
                if len(window.text) - window.repeated < 2:
                    raise RequestRefused("one character of the file and one question are still too long for one ask") from None
                windows[:0] = _split(window)
                continue
            windows_read += 1
            for number, entry in read.items():
                state[number] = entry
                if entry["answer"] in (SETTLED_YES, SETTLED_NO):
                    how[number] = {"settled_in_window": windows_read, "quote": entry["quote"]}
        for number in numbers:
            if number not in how:
                how[number] = {"so_far_to_window": windows_read, **({"quote_not_found": state[number]["quote_not_found"]} if "quote_not_found" in state.get(number, {}) else {})}
        taken = {number: state[number]["answer"] in (SETTLED_YES, SO_FAR_YES) for number in numbers}
    by_version: list[list[bool]] = [[] for _ in versions]
    for number, (place, _) in enumerate(asked, start=1):
        by_version[place].append(taken[number])
    reading = {"answer_asks": asks[0], "file_windows": windows_read}
    if how:
        reading["how"] = [{"question": listed_as(number), **how[number]} for number in numbers]
    return by_version, reading


# -- the sheet --------------------------------------------------------------------------------------------------------

_WORD = re.compile(r"[^\W_]+")


def _same(question: str) -> str:
    """A question as its words alone, case aside: two versions ask the same question when these are equal."""

    return " ".join(word.casefold() for word in _WORD.findall(question))


def answered_no(versions: Sequence[Mapping[str, Any]], answers: Sequence[Sequence[bool]]) -> list[dict[str, Any]]:
    """The questions answered no, each once, those asked by the most versions first, then in the order the versions
    give them: each {"question", "versions": how many versions ask it in the same words, case and punctuation aside,
    and had it answered no}."""

    asked: dict[str, dict[str, Any]] = {}
    for place, version in enumerate(versions):
        for question, yes in zip(version["questions"], answers[place]):
            if not yes:
                entry = asked.setdefault(_same(question), {"question": question, "places": set()})
                entry["places"].add(place)
    listed = [{"question": entry["question"], "versions": len(entry["places"])} for entry in asked.values()]
    return sorted(listed, key=lambda entry: -entry["versions"])


MEASURED_BY = (
    "versions: one ask, shown only the task statement and the judge named, wrote what that judge would check in the "
    "file as several versions of yes-or-no questions, each version as a different judge of that kind would, once for "
    "the run; answers: each question answered yes or no by an ask shown the file whole and the questions; a "
    "version's score is its share of yes, and the value is the mean of the versions' scores, its range the one the "
    "mean is expected to lie in, from how far those scores differ (the standard error of their mean times Student's "
    "t quantile, as for scores over splits)"
)
ASSUMPTIONS = (
    "the versions come from one model, asked once, so they agree with each other more than with the real judge: the "
    "value runs high and is less certain than its range says",
    "a question the stand-in judge wrote may not be one the real judge asks, and the real judge may ask what no "
    "version asks",
    "every question counts the same; the real judge may weigh them otherwise",
    "a yes is the model's reading of the file; it is not checked against any source",
    "the versions' scores are taken as drawn independently from one normal distribution; with few versions the range "
    "holds the mean less often than its level says",
)
SAME_SCORES = (
    "every version gave the same score, so the range has no size; versions from one model often agree, and then the "
    "true uncertainty is larger than this range says"
)


def sheet_of(versions: Sequence[Mapping[str, Any]], answers: Sequence[Sequence[bool]], read: Mapping[str, Any], reading: Mapping[str, Any] | None = None) -> dict[str, Any]:
    """The stand-in judge's sheet for one content: each version's questions, yes and share, the mean of the shares
    with the range it is expected to lie in, how each number was made, what it assumes and what is missing, every
    answer, and the questions answered no (``answered_no``). ``read`` is what ``read_whole`` said of the file."""

    shares = [sum(given) / len(given) for given in answers]
    splits = scores_over_splits(shares)
    missing = []
    if splits["lower"] is None:
        missing.append("one version: there is no spread of scores to measure the uncertainty from")
    measured = {
        "versions": [
            {"questions": len(version["questions"]), "yes": sum(given), "share": share}
            for version, given, share in zip(versions, answers, shares)
        ],
        **{part: value for part, value in splits["measured"].items() if part != "scores"},
        "scores": shares,
        # How answering went: the asks it took, the windows of the file read (1 is the file whole) and, for a file read
        # in windows, which window settled each question and on what words, or that it was answered so far to the end.
        **dict(reading or {}),
    }
    return {
        "test": TEST,
        "measured": measured,
        "value": splits["value"],
        "lower": splits["lower"],
        "upper": splits["upper"],
        "level": splits["level"],
        "measured_by": MEASURED_BY,
        "missing": missing,
        "parameters": splits["parameters"],
        "assumptions": [*ASSUMPTIONS, *([SAME_SCORES] if len(shares) > 1 and len(set(shares)) == 1 else [])],
        "answered": [
            [{"question": question, "answer": YES if yes else NO} for question, yes in zip(version["questions"], given)]
            for version, given in zip(versions, answers)
        ],
        "answered_no": answered_no(versions, answers),
    }


def certainty_of_judging(sheet: Mapping[str, Any], scale: float) -> dict[str, Any]:
    """How certain the stand-in judge's value is, by the rule the statistical tests read a range by: 1 less the range
    its mean is expected to lie in as a share of ``scale``, never below what one measurement states."""

    share = _range_share(dict(sheet), scale)
    return {
        "certainty": _no_less_than_one_measurement(share),
        "certainty_how": (
            "1 less the range the mean of the versions' scores is expected to lie in, from how far those scores differ, "
            "as a share of the scale, never below what one measurement gives"
            if share is not None
            else "one version gave no range, so as certain as one measurement"
        ),
    }


# -- the whole judging ------------------------------------------------------------------------------------------------


def _failed(where: str, error: Exception) -> str:
    detail = error.detail if isinstance(error, Rejection) else str(error)
    return f"the ask for {where} could not be used ({detail}), so this content is not judged; it is judged when the file next changes"


async def judge_file(
    statement: str,
    judge: Mapping[str, Any],
    content: str,
    versions: Sequence[Mapping[str, Any]] | None = None,
    read: Mapping[str, Any] | None = None,
    ask: Ask = ask_model,
) -> dict[str, Any]:
    """The stand-in judge's reading of ``content``, the file named by ``judge`` ({"who", "file", "said",
    "quoted_from_task"}) as it stands: {"versions": what the judge would check (made here when ``versions`` is None,
    and then handed back to be kept for the run), "sheet": ``sheet_of``}, or, when an ask fails or answers what cannot
    be used, {"versions" when made, "failed": why}. ``read`` is what ``read_whole`` said of the file; ``ask``, the
    library's ``ask_model`` or a binding of it that records each ask. Nothing raised by an ask ends the caller's go: a
    model that cannot be reached is said as a failure here too."""

    made: dict[str, Any] = {}
    if versions is None:
        try:
            versions = await versions_of(statement, judge, ask)
        except (Rejection, RequestRefused, ModelUnavailable) as error:
            return {"failed": _failed("what the judge would check", error)}
        made["versions"] = list(versions)
    try:
        answers, reading = await answers_to(content, versions, ask)
    except (Rejection, RequestRefused, ModelUnavailable) as error:
        return {**made, "failed": _failed("the answers to what the judge would check", error)}
    return {**made, "sheet": sheet_of(versions, answers, read or {}, reading)}
