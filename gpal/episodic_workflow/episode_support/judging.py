"""The stand-in judge: how much of a file a hidden judge would count, read before the judge reads it.

Some tasks are scored by a judge the run never meets: the statement says what to
hand in and in what form, and nothing of how its content is scored. An Episode
that scores such work by its own judgement counts its own drafts as right. This
module stands in for that judge with what code can check, and with the model only
for basic yes-or-no questions, each tabulated.

``judge_file`` reads one file's content, as the judge would, in four kinds of ask,
each made by code with its own role and instructions, none shown anything of the
asking Episode's reasoning:

  blind answers   once a run: one ask shown only the task statement and the judge
                  (who or what scores the work, and against what) for three
                  different complete answers in the form the file must have, made
                  without any of the run's evidence. The same model asked the same
                  question again is no second look, so one reply holds three
                  different answers. They are handed back to be kept for the run.
  pieces          one ask that lists the separate statements the file makes, each
                  short and checkable (for a table, one a cell); at most
                  SETTINGS["most_pieces"], the sheet saying when more were given.
  said blind      for each piece, yes or no: does at least one blind answer say
                  the same thing? Several pieces an ask.
  backed          for each piece, yes or no with the exact words of a passage: is
                  it supported by something a command of the run printed? Each
                  piece is shown the few printed passages that share most words
                  with it (``closest``); code admits a yes only where the quoted
                  words stand in that passage and in no text the run typed
                  (``typed_in``: its commands' own text and the task statement).

The sheet (``sheet_of``) holds how many pieces, how many backed (the low end, as a
share), how many backed or said by a blind answer (the high end), the value
between them, how each count was made, what it assumes, and the pieces that
failed each question. Its certainty is read by the rule the statistical tests use
for a range (``certainty_of_judging``): 1 less the range as a share of the scale,
never below what one measurement states. So agreement among answers written blind
raises only the high end, and only evidence the run did not write raises the low
end, and with it how certain the reading is.

What counts as printed is given by the caller: ``printed``, each output with where
it came from; ``typed``, the texts the run wrote itself; ``drafts``, every content
the file has had, since a passage that stands whole in one is the file read back,
not evidence for it. ``typed_in`` is the one reading of "words the Episode typed,
not words a command printed": the root's own check of what shows a requirement
met reads it too.

An ask that fails or answers what cannot be used leaves the judging unmade, with
why, and raises nothing: whoever judges goes on, and judges again when the file
next changes. ``read_whole`` reads a file through the library's ``read_text``, so
it works whatever the run's terminal is.
"""

from __future__ import annotations

import re
from typing import Any, Awaitable, Callable, Mapping, Sequence

from gpal.episodic_workflow.episode_support.model_asking import ModelUnavailable, Rejection, RequestRefused, ask_model
from gpal.episodic_workflow.episode_support.statistical_tests import _no_less_than_one_measurement, _range_share

SETTINGS: dict[str, Any] = {
    # The most separate statements of a file that are judged; a file that makes more is judged on the first of them.
    "most_pieces": 60,
    # The most characters of the file shown to the ask that lists its statements, and of each blind answer shown.
    "content_chars": 20000,
    "blind_chars": 8000,
    # How many pieces one yes-or-no ask takes.
    "pieces_an_ask": 20,
    # How many printed passages each piece is shown, and the longest a passage is.
    "passages_a_piece": 3,
    "passage_chars": 400,
    # How many lines one read of the file asks for, and the most lines read in all.
    # How many of the pieces neither backed nor said blind are named where the Episode is shown where it stands.
    "weakest_shown": 5,
}

# The name of this grader, as its sheet and every row made from it carry it.
TEST = "stand_in_judge"
BLIND_ROLE = "stand_in_judge.blind_answers"
PIECES_ROLE = "stand_in_judge.pieces"
SAID_ROLE = "stand_in_judge.said_blind"
BACKED_ROLE = "stand_in_judge.backed"
YES, NO = "yes", "no"
# The mark the file tool puts at the end of a line it cut for its length.

Ask = Callable[..., Awaitable[Any]]


def _spaced(text: str) -> str:
    return " ".join(text.split())


def typed_in(words: str, typed: Sequence[str]) -> int | None:
    """The place in ``typed`` of the first text the run typed itself that ``words`` stand in, case and runs of spaces
    ignored; None when they stand in none. Words that stand in a command's own text, or in the task statement, were
    put there by the run, so a command printing them shows nothing found."""

    looked = _spaced(words).casefold()
    return next((place for place, text in enumerate(typed) if looked in _spaced(text).casefold()), None)


# -- reading the file -----------------------------------------------------------------------------------------------



async def read_whole(read: Ask, path: str) -> dict[str, Any]:
    """The text of the file at ``path`` as the library's ``read_text`` (bound and handed as ``read``) gives it, whole
    and as written: {"text", "ended": False when the file is longer than that tool answers with}, or
    {"text": None, "why"} when it cannot be read."""

    answered = await read(path)
    if not answered.get("found"):
        return {"text": None, "why": answered.get("error") or f"{path} was not found"}
    return {"text": answered.get("text") or "", "ended": not answered.get("cut")}


# -- the passages a command printed ---------------------------------------------------------------------------------

_WORD = re.compile(r"[^\W_]{3,}")


def _words(text: str) -> set[str]:
    return {word.casefold() for word in _WORD.findall(text)}


def _chunks(line: str, longest: int) -> list[str]:
    """A printed line as passages of at most ``longest`` characters, broken between words."""

    if len(line) <= longest:
        return [line]
    chunks, current = [], ""
    for word in line.split(" "):
        if current and len(current) + 1 + len(word) > longest:
            chunks.append(current)
            current = word
        else:
            current = f"{current} {word}" if current else word
    return [*chunks, current] if current else chunks


def passages_from(printed: Sequence[Mapping[str, str]], typed: Sequence[str], drafts: Sequence[str]) -> list[dict[str, str]]:
    """Each passage of what was printed, in order: every line of each output (``printed``, each {"where", "text"}),
    a long one in parts, kept when it holds a word, does not stand whole in a text the run typed, and does not stand
    whole in a content the file has had (``drafts``: the file read back is no evidence for itself). Each
    {"where", "text"}."""

    kept_drafts = [_spaced(draft) for draft in drafts]
    seen: set[str] = set()
    passages = []
    for source in printed:
        for line in str(source.get("text") or "").splitlines():
            for chunk in _chunks(_spaced(line), SETTINGS["passage_chars"]):
                if not _words(chunk) or chunk in seen:
                    continue
                if typed_in(chunk, typed) is not None or any(chunk in draft for draft in kept_drafts):
                    continue
                seen.add(chunk)
                passages.append({"where": str(source.get("where") or ""), "text": chunk})
    return passages


def closest(piece: str, passages: Sequence[Mapping[str, str]], most: int) -> list[int]:
    """The places of the ``most`` passages that share most words (of three letters or more) with ``piece``, the
    earlier first on a tie; none that shares no word."""

    wanted = _words(piece)
    scored = [(len(wanted & _words(passage["text"])), place) for place, passage in enumerate(passages)]
    ranked = sorted((item for item in scored if item[0] > 0), key=lambda item: (-item[0], item[1]))
    return [place for _, place in ranked[:most]]


# -- the asks ---------------------------------------------------------------------------------------------------------

_TEXT = {"type": "string"}


def _judge_said(judge: Mapping[str, Any]) -> str:
    said = f"Who or what scores the work, and against what: {judge.get('who')}\nThe file it reads: {judge.get('file')}"
    quoted = judge.get("quoted_from_task")
    if quoted:
        how = "says how the work is scored" if judge.get("said") == "stated" else "this reading of the judge is inferred from"
        said += f'\nThe words of the task statement that {how}: "{quoted}"'
    return said


BLIND_INSTRUCTIONS = """You are given the statement of a task and who or what will score the work handed in for it. Write three different complete answers to the task, each in the exact form the file handed in must have, as the judge would read it. You have nothing but the statement: no file, tool or search result of the work. Write what you would hand in. The three answers differ from one another wherever you are unsure, so that where they agree you are sure and where they differ you are not.

The reply is one JSON object, {"answers": ["<the first answer, whole>", "<the second>", "<the third>"]}."""
BLIND_FORM = {"type": "object", "properties": {"answers": {"type": "array", "items": _TEXT}}, "required": ["answers"]}


def _admit_blind(value: Any) -> list[str]:
    answers = value.get("answers") if isinstance(value, dict) else None
    if not isinstance(answers, list) or not answers or not all(isinstance(answer, str) and answer.strip() for answer in answers):
        raise Rejection("malformed_part", "answers", '"answers" is a list of three answers, each a non-empty text')
    return answers[:3]


PIECES_INSTRUCTIONS = """You are given the content of a file that will be handed in and scored, and who or what scores it. List the separate statements the file makes: each one short, about one thing, and checkable on its own against a source (for a table, one statement for each filled cell, naming its row and its column, as "Row A, column B: value"). Copy the file's own words for each value. Leave out what states nothing (headings alone, empty cells, punctuation of the form). List at most {most}, in the order the file makes them.

The reply is one JSON object, {{"pieces": ["<one statement>", ...]}}."""
PIECES_FORM = {"type": "object", "properties": {"pieces": {"type": "array", "items": _TEXT}}, "required": ["pieces"]}


def _admit_pieces(value: Any) -> list[str]:
    pieces = value.get("pieces") if isinstance(value, dict) else None
    if not isinstance(pieces, list) or not pieces or not all(isinstance(piece, str) and piece.strip() for piece in pieces):
        raise Rejection("malformed_part", "pieces", '"pieces" is a list of at least one statement, each a non-empty text')
    return [piece.strip() for piece in pieces]


SAID_INSTRUCTIONS = """You are given some answers to a task, written without any evidence, and a numbered list of statements. For each statement, answer one question with yes or no: does at least one of the answers say the same thing (the same value for the same thing, in any words)? An answer that says something else, or says nothing about it, is no.

The reply is one JSON object, {"answers": [{"piece": <the statement's number>, "answer": "yes" or "no"}, ...]}, one entry for each statement."""
BACKED_INSTRUCTIONS = """You are given a numbered list of statements, each with a few numbered passages that commands of a piece of work printed. For each statement, answer one question with yes or no: does one of its passages support it (it says the same thing, about the same thing)? When yes, name the passage by its number and copy, exactly, the words of it that support the statement. A passage that only shares words with the statement, or says something else, does not support it.

The reply is one JSON object, {"answers": [{"piece": <the statement's number>, "answer": "yes" or "no", "passage": <the passage's number, when yes>, "words": "<the words copied exactly from it, when yes>"}, ...]}, one entry for each statement."""
_ANSWER = {"piece": {"type": "integer"}, "answer": {"type": "string", "enum": [YES, NO]}}
SAID_FORM = {
    "type": "object",
    "properties": {"answers": {"type": "array", "items": {"type": "object", "properties": _ANSWER, "required": list(_ANSWER)}}},
    "required": ["answers"],
}
BACKED_FORM = {
    "type": "object",
    "properties": {
        "answers": {
            "type": "array",
            "items": {"type": "object", "properties": {**_ANSWER, "passage": {"type": "integer"}, "words": _TEXT}, "required": list(_ANSWER)},
        }
    },
    "required": ["answers"],
}


def _admitter(numbers: Sequence[int]) -> Callable[[Any], dict[int, dict[str, Any]]]:
    """What admits one yes-or-no reply: every statement numbered in ``numbers`` answered once, yes or no."""

    def admit(value: Any) -> dict[int, dict[str, Any]]:
        answers = value.get("answers") if isinstance(value, dict) else None
        if not isinstance(answers, list):
            raise Rejection("malformed_part", "answers", '"answers" is a list with one entry for each statement')
        taken: dict[int, dict[str, Any]] = {}
        for index, answer in enumerate(answers):
            number = answer.get("piece") if isinstance(answer, dict) else None
            if isinstance(number, float) and number.is_integer():
                number = int(number)
            if number not in numbers or number in taken or answer.get("answer") not in (YES, NO):
                raise Rejection(
                    "malformed_part", f"answers[{index}]", f'each entry is {{"piece": <one of {list(numbers)}, once>, "answer": "yes" or "no"}}'
                )
            taken[number] = answer
        missing = [number for number in numbers if number not in taken]
        if missing:
            raise Rejection("missing_part", "answers", f"statements {missing} have no answer; answer each statement once")
        return taken

    return admit


def _batches(count: int) -> list[range]:
    size = SETTINGS["pieces_an_ask"]
    return [range(start, min(start + size, count)) for start in range(0, count, size)]


def _numbered(pieces: Sequence[str], places: range) -> str:
    return "\n".join(f"{place + 1}. {pieces[place]}" for place in places)


def _cut(text: str, longest: int) -> str:
    return text if len(text) <= longest else f"{text[:longest]}\n[... {len(text) - longest} characters not shown]"


async def blind_answers(statement: str, judge: Mapping[str, Any], ask: Ask = ask_model) -> list[str]:
    """Three different complete answers to the task, made from the statement and the judge alone."""

    text = f"THE STATEMENT OF THE TASK\n\n{statement}\n\nWHO JUDGES THE WORK\n\n{_judge_said(judge)}"
    return await ask(BLIND_ROLE, BLIND_INSTRUCTIONS, text, _admit_blind, BLIND_FORM)


async def pieces_of(judge: Mapping[str, Any], content: str, ask: Ask = ask_model) -> list[str]:
    """The separate statements ``content`` makes, as one ask lists them."""

    text = f"WHO JUDGES THE FILE\n\n{_judge_said(judge)}\n\nTHE FILE'S CONTENT\n\n{_cut(content, SETTINGS['content_chars'])}"
    return await ask(PIECES_ROLE, PIECES_INSTRUCTIONS.format(most=SETTINGS["most_pieces"]), text, _admit_pieces, PIECES_FORM)


async def said_blind(pieces: Sequence[str], blind: Sequence[str], ask: Ask = ask_model) -> list[bool]:
    """For each piece, whether at least one blind answer says the same thing, as the model answers it."""

    answers = "\n\n".join(f"ANSWER {number}\n{_cut(answer, SETTINGS['blind_chars'])}" for number, answer in enumerate(blind, start=1))
    said = [False] * len(pieces)
    for places in _batches(len(pieces)):
        text = f"THE ANSWERS\n\n{answers}\n\nTHE STATEMENTS\n\n{_numbered(pieces, places)}"
        taken = await ask(SAID_ROLE, SAID_INSTRUCTIONS, text, _admitter([place + 1 for place in places]), SAID_FORM)
        for place in places:
            said[place] = taken[place + 1]["answer"] == YES
    return said


def _backing(answer: Mapping[str, Any], shown: Sequence[Mapping[str, str]], typed: Sequence[str]) -> dict[str, Any]:
    """What code reads of one answer of the backing question: {"backed_by": {"where", "words"}} for a yes whose words
    stand in the passage it names and in no text the run typed; else {"why"}."""

    if answer["answer"] != YES:
        return {"why": "the model answered no: none of the passages shown supports it"}
    number, words = answer.get("passage"), answer.get("words")
    if not isinstance(number, int) or not 1 <= number <= len(shown):
        return {"why": f"the model answered yes and named no passage shown to it (it named {number!r})"}
    if not isinstance(words, str) or not words.strip():
        return {"why": "the model answered yes and copied no words of the passage"}
    passage = shown[number - 1]
    if _spaced(words) not in passage["text"]:
        return {"why": f'the model answered yes, and the words it copied do not stand in that passage ({passage["where"]})'}
    if typed_in(words, typed) is not None:
        return {"why": "the model answered yes, and the words it copied stand in a text the run typed itself (a command or the task statement)"}
    return {"backed_by": {"where": passage["where"], "words": words}}


async def backed(pieces: Sequence[str], passages: Sequence[Mapping[str, str]], typed: Sequence[str], ask: Ask = ask_model) -> list[dict[str, Any]]:
    """For each piece, {"backed_by": {"where", "words"}} when it is backed by a passage a command printed, else
    {"why"}: a piece that shares no word with any passage is not asked about."""

    shown = [[passages[place] for place in closest(piece, passages, SETTINGS["passages_a_piece"])] for piece in pieces]
    found: list[dict[str, Any]] = [{"why": "no passage a command of the run printed shares a word with it"} for _ in pieces]
    asked = [place for place in range(len(pieces)) if shown[place]]
    for start in range(0, len(asked), SETTINGS["pieces_an_ask"]):
        batch = asked[start : start + SETTINGS["pieces_an_ask"]]
        text = "\n\n".join(
            f"{place + 1}. {pieces[place]}\n" + "\n".join(f"  passage {number} ({passage['where']}): {passage['text']}" for number, passage in enumerate(shown[place], start=1))
            for place in batch
        )
        taken = await ask(BACKED_ROLE, BACKED_INSTRUCTIONS, f"THE STATEMENTS AND THEIR PASSAGES\n\n{text}", _admitter([place + 1 for place in batch]), BACKED_FORM)
        for place in batch:
            found[place] = _backing(taken[place + 1], shown[place], typed)
    return found


# -- the sheet --------------------------------------------------------------------------------------------------------

MEASURED_BY = (
    "pieces: one ask, shown the file's content and the judge, listed the separate statements the file makes; backed: "
    "for each piece, an ask shown the few passages commands of the run printed that share most words with it answered "
    "yes with the exact words of one, and code found those words in that passage and in no text the run typed (its "
    "commands' own text, the task statement); said blind: for each piece, an ask shown the answers written blind "
    "(from the statement and the judge alone) answered yes, that at least one says the same thing. The low end is the "
    "share of pieces backed, the high end the share backed or said blind, and the value the mean of the two"
)
ASSUMPTIONS = (
    "the answers written blind come from the same model as the work, asked once without its evidence, so a piece they "
    "also say is what that model would write anyway: the high end is a ceiling, not an estimate",
    "a backed piece is true of what a command printed, but need not be one the judge counts, nor stated as the judge "
    "states it",
    "code checks that the quoted words were printed and not typed, not that they say what the piece says: that "
    "judgement is the model's",
    "a piece no printed passage backs may still be right",
    "every piece counts the same; the judge may weigh them otherwise",
)


def sheet_of(pieces: Sequence[str], said: Sequence[bool], backing: Sequence[Mapping[str, Any]], given: int, read: Mapping[str, Any]) -> dict[str, Any]:
    """The stand-in judge's sheet for one content: the counts, the low and high ends, the value between them, how each
    count was made, what it assumes and what is missing, and the pieces that failed each question. ``given`` is how
    many pieces the ask listed before the cap, ``read`` what ``read_whole`` said of the file."""

    count = len(pieces)
    is_backed = ["backed_by" in each for each in backing]
    backed_count = sum(is_backed)
    either = sum(1 for one, other in zip(is_backed, said) if one or other)
    low, high = backed_count / count, either / count
    assumptions = list(ASSUMPTIONS)
    missing = []
    if given > count:
        missing.append(f"the file was listed as {given} pieces and only the first {count} were judged")
    if not read.get("ended", True):
        missing.append("the file is longer than the file tool reads at once, and only its first part was judged")
    return {
        "test": TEST,
        "measured": {"pieces": count, "backed": backed_count, "backed_or_said_blind": either, "pieces_listed": given},
        "value": (low + high) / 2.0,
        "lower": low,
        "upper": high,
        "level": None,
        "measured_by": MEASURED_BY,
        "missing": missing,
        "parameters": {key: SETTINGS[key] for key in ("most_pieces", "pieces_an_ask", "passages_a_piece", "passage_chars")},
        "assumptions": assumptions,
        "pieces": [
            {"piece": piece, "said_blind": said_it, **dict(backing_of)} for piece, said_it, backing_of in zip(pieces, said, backing)
        ],
        "failed": {
            "not_backed": [piece for piece, one in zip(pieces, is_backed) if not one],
            "not_said_blind": [piece for piece, said_it in zip(pieces, said) if not said_it],
            "neither": [piece for piece, one, said_it in zip(pieces, is_backed, said) if not one and not said_it],
        },
    }


def certainty_of_judging(sheet: Mapping[str, Any], scale: float) -> dict[str, Any]:
    """How certain the stand-in judge's value is, by the rule the statistical tests read a range by: 1 less the range
    from its low end to its high end as a share of ``scale``, never below what one measurement states."""

    return {
        "certainty": _no_less_than_one_measurement(_range_share(dict(sheet), scale)),
        "certainty_how": (
            "1 less the range from the share of pieces backed by what a command printed to the share backed or said "
            "by an answer written blind, as a share of the scale, never below what one measurement gives"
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
    printed: Sequence[Mapping[str, str]],
    typed: Sequence[str] = (),
    drafts: Sequence[str] = (),
    blind: Sequence[str] | None = None,
    read: Mapping[str, Any] | None = None,
    ask: Ask = ask_model,
) -> dict[str, Any]:
    """The stand-in judge's reading of ``content``, the file named by ``judge`` ({"who", "file", "said",
    "quoted_from_task"}) as it stands: {"blind": the answers written blind (made here when ``blind`` is None, else as
    given), "sheet": ``sheet_of``}, or, when an ask fails or answers what cannot be used, {"blind" when made,
    "failed": why}. ``printed`` are the outputs commands of the run printed, each {"where", "text"}; ``typed`` the
    texts the run typed itself; ``drafts`` every content the file has had, this one among them; ``read`` what
    ``read_whole`` said of the file; ``ask``, the library's ``ask_model`` or a binding of it that records each ask.
    Nothing raised by an ask ends the caller's go: a model that cannot be reached is said as a failure here too."""

    made: dict[str, Any] = {}
    try:
        if blind is None:
            blind = await blind_answers(statement, judge, ask)
            made["blind"] = list(blind)
    except (Rejection, RequestRefused, ModelUnavailable) as error:
        return {"failed": _failed("the answers written blind", error)}
    try:
        listed = await pieces_of(judge, content, ask)
        pieces = listed[: SETTINGS["most_pieces"]]
        said = await said_blind(pieces, blind, ask)
        backing = await backed(pieces, passages_from(printed, typed, drafts), typed, ask)
    except (Rejection, RequestRefused, ModelUnavailable) as error:
        return {**made, "failed": _failed("the pieces of the file and their two questions", error)}
    return {**made, "sheet": sheet_of(pieces, said, backing, len(listed), read or {})}
