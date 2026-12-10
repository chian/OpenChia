"""Graders that judge an Episode folder against the elements of a proper Episode, and the sheet that combines them.

Each element of a proper Episode (its goal, its task, its credit, its yield
estimator, its messages, what always holds for it, and how it fits what its
parent asked) is judged by basic questions (``episode_graders_questions``),
each asking one thing answered yes or no by pointing at lines of a file. A
question is a principle (yes is good) or a violation (yes is bad). Code
answers every question it can, and the rest go to the element's grader in one
ask of the model, which answers each yes or no and quotes, for a yes, one
unbroken run of lines. When the file a question is about is missing or does
not load, code answers it (a principle not followed, a violation found) and
no model is asked.

Code looks every quote of a grader's yes up (``quote_in``): in the file it
names, or the one file of the folder with that bare name; as written, runs of
space counted as one, or line by line, each of its lines standing in the file.
A yes whose quote is not there is unproven and counts for nothing, and the
sheet says why in words a designer can act on.

Each element's sheet tabulates its questions::

  {"element": "credit",
   "questions": [{"question", "kind": "principle" | "violation", "about": the file,
                  "by": "code" | "grader", "answer": "yes" | "no", "file", "quote",
                  "quote_found", "found_as": "as written" | "line by line" | None,
                  "not_found": why, or None, "why", "counts": bool}, ...],
   "principles": {"followed": 3, "of": 4}, "violations": {"found": 1, "of": 3},
   "unproven": 0, "met": 5, "of": 7, "share": 5 / 7,
   "failed": None, "kept": False, "read": {"files": {...}, "request": ..., "facts": ...}}

``met`` is the principles followed and the violations answered no; ``share``
is met / of. ``grade_all`` keeps an element's sheet from the time before,
and asks nothing, when every file it reads, the request and the facts it
reads are as they were (``read`` marks them). ``scoring_sheet`` combines the
shares, with the code checks as one more column, into the design's credit. A
grader whose answer could not be used gave no sheet: its column is left out,
never counted as nothing met.
"""

from __future__ import annotations

import asyncio
import ast
import hashlib
import json
import re
from pathlib import PurePosixPath
from typing import Any, Mapping

from gpal.episodic_workflow.episode_support.episode_graders_questions import (
    OWN_GRADER,
    PRINCIPLE,
    QUESTIONS,
    VIOLATION,
    own_graders,
)
from gpal.episodic_workflow.episode_support.model_asking import RefusedByFirewall, Rejection, ask_model
from gpal.episodic_workflow.episode_support.stop_rules import bound_rule
from method_loop.episode_folder import PARTS

__all__ = [
    "BOUND_FORMULA",
    "ELEMENTS",
    "MEASURED_COLUMNS",
    "SETTINGS",
    "grade",
    "grade_all",
    "offset_share",
    "questions_of",
    "quote_in",
    "scoring_sheet",
]

_MESSAGE_FILES = [file for file in PARTS if file.startswith("messages/")]
_ESTIMATOR_FILE = "yield_estimator.py"
# A yield_estimator.py that binds a stop rule of the library holds only the lines that bind it, so a grader shown it is
# shown the bound rule's FORMULA beside it, under this name, where what the rule does can be read and quoted.
BOUND_FORMULA = "yield_estimator.py, the FORMULA of the library rule it binds"


def _with_bound_rule(files: Mapping[str, str | None]) -> Mapping[str, str | None]:
    """``files`` with the FORMULA of the stop rule yield_estimator.py binds from the library, when it binds one."""
    bound = bound_rule(files.get(_ESTIMATOR_FILE))
    return files if bound is None else {**files, BOUND_FORMULA: bound[1].FORMULA}

# What each element is, the files its grader is shown, and the code checks whose facts it reads; its questions
# are in episode_graders_questions.
ELEMENTS: dict[str, dict] = {
    "goal": {
        "what": "What the Episode is settling: a question, and what will show that it is settled.",
        "reads": ["goal.py"],
        "facts": ["folder_loads"],
    },
    "task": {
        "what": "How the Episode works on its goal: one go at a time, each looking at what came back and adjusting.",
        "reads": ["goal.py", "task.py", "episode.py", "messages/internal_summary.py"],
        "facts": ["folder_loads", "binds_library_tools", "a_go_can_adjust", "a_go_can_be_made", "work_of_a_command_counts"],
    },
    "credit": {
        "what": "The Episode's own measure of how much is now established that was not before.",
        "reads": ["goal.py", "task.py", "credit.py", "messages/internal_summary.py"],
        "facts": [
            "folder_loads",
            "credit_responds",
            "credit_rises_with_better",
            "runs_its_own_chain",
            "work_of_a_command_counts",
        ],
    },
    "yield_estimator": {
        "what": "When another go is not worth it: a formula fitted to how credit has come, and a stop rule that reads it.",
        "reads": ["task.py", "credit.py", "yield_estimator.py"],
        "facts": ["folder_loads", "estimator_behaviour", "stop_holds_while_improving"],
    },
    "messages": {
        "what": "What the Episode accepts from its parent, the one report it sends back, and what it keeps between goes.",
        "reads": ["goal.py", "task.py", *_MESSAGE_FILES],
        "facts": ["folder_loads", "runs_its_own_chain", "report_is_a_report", "asked_is_offered"],
    },
    "always_holds": {
        "what": "The rules that hold for every Episode, whatever its question.",
        "reads": "all",
        "facts": ["folder_loads", "binds_library_tools", "a_go_can_adjust"],
    },
    "fit": {
        "what": "How the Episode fits what its parent asked: the question, the pieces the parent will ask for, its measures, "
        "subject and conditions, and what it was asked to be built around.",
        "reads": [
            "goal.py",
            "task.py",
            "credit.py",
            "messages/read_from_parent.py",
            "messages/internal_summary.py",
            "messages/final_to_parent.py",
            OWN_GRADER,
        ],
        "facts": ["folder_loads", "asked_is_offered", "reports_rows", "built_around_used", "own_grader_behaves"],
    },
}

CODE_CHECKS = "code_checks"

# The column of the criteria share: how far the folder meets the criteria its request hands over and tells apart, in
# its report, what its parent must choose between (the criteria tests and the pairs, folder_tests' criteria share).
CRITERIA = "criteria"

# The measured columns a design's scoring sheet holds: what passes_on_what_matters measured
# (episode_folder_checks_messages.COLUMN), the share of each level of the prebuilt tests
# (folder_tests.LEVELS), and the criteria share. A test is worth what it tells about later success: what the files
# say is an easy gate, that the folder loads and its functions fit together tells more, and what it does in a real
# go tells most.
MEASURED_COLUMNS = ("passes_on_what_matters", "static", "scripted", "real", CRITERIA)

# epsilon: what a column at 0 still counts as, out of 1, so that it does not erase the others; smaller makes the
# columns weigh more on each other. weights: how strongly each column counts, as the power of its factor. The
# weights are settings to be tuned, not settled numbers: each element the graders read text for weighs 0.5, the
# code checks and passes_on_what_matters 1, and the tests by level 1 (static), 2 (scripted) and 4 (real).
# criteria_fraction: the fraction of the whole that the criteria column is, on the scale the columns multiply on:
# its weight is worked out from it (``column_weights``), so that with every column there it is that fraction of
# log(1 + most) whatever the other weights become. It starts at one third and is to be tuned from records.
SETTINGS: dict = {
    "epsilon": 0.5,
    "criteria_fraction": 1.0 / 3.0,
    "weights": {
        **dict.fromkeys(ELEMENTS, 0.5),
        CODE_CHECKS: 1.0,
        **dict(zip(MEASURED_COLUMNS, (1.0, 1.0, 2.0, 4.0))),
    },
}


def column_weights() -> dict[str, float]:
    """The weight of every column of a design's scoring sheet: SETTINGS["weights"], and for the criteria column
    ``fraction / (1 - fraction)`` times the weights of all the others together, so that the criteria column is
    SETTINGS["criteria_fraction"] of the whole when every column is there."""

    weights = dict(SETTINGS["weights"])
    fraction = SETTINGS["criteria_fraction"]
    if isinstance(fraction, bool) or not isinstance(fraction, (int, float)) or not 0.0 <= fraction < 1.0:
        raise ValueError(f"criteria_fraction is the fraction of the whole the criteria column is, from 0 to below 1, got {fraction!r}")
    others = sum(weights.get(name, 1.0) for name in (*ELEMENTS, CODE_CHECKS, *MEASURED_COLUMNS) if name != CRITERIA)
    weights[CRITERIA] = fraction / (1.0 - fraction) * others
    return weights

ANSWERS = ("yes", "no")

FORM = {
    "type": "object",
    "properties": {
        "answers": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "question": {"type": "integer"},
                    "answer": {"type": "string", "enum": list(ANSWERS)},
                    "file": {"type": ["string", "null"]},
                    "quote": {"type": ["string", "null"]},
                    "why": {"type": "string"},
                },
                "required": ["question", "answer", "file", "quote", "why"],
            },
        }
    },
    "required": ["answers"],
}

EPISODE = (
    "An Episode is a bounded attempt to settle one question when nobody knows in advance how to settle it: it tries "
    "something, looks at what came back, and adjusts. Its folder's files are its parts: its goal (goal.py), its task "
    "(task.py, one go at the work), its credit (credit.py), its yield estimator and stop rule (yield_estimator.py), "
    "its messages (messages/), and the library tools it binds (episode.py). It reports once, at its end."
)

EXAMPLE = {
    "answers": [
        {"question": 1, "answer": "yes", "file": "plan.py", "quote": 'DEADLINE = "the end of March"', "why": "plan.py names its deadline."},
        {"question": 2, "answer": "no", "file": None, "quote": None, "why": "plan.py names nobody who signs off."},
    ]
}


def questions_of(element: str, files: Mapping[str, str | None], request: Mapping[str, Any]) -> list[dict[str, Any]]:
    """The questions asked of the folder about ``element``: each of its questions whose "when" applies (the request
    names measures, what it needs back, what the Episode is built around, the particular thing a result is about
    or conditions on what counts, or the folder holds a grader of its own),
    with the file it is about resolved."""
    graders = own_graders(files)
    applies = {
        None: True,
        "measures": bool(request.get("measures")),
        "needs": bool(request.get("needs")),
        "situation": bool(request.get("situation")),
        "own_grader": bool(graders),
        "subject": bool(request.get("subject")),
        "conditions": bool(request.get("conditions")),
    }
    return [
        {**question, "file": graders[0] if question["file"] == OWN_GRADER else question["file"]}
        for question in QUESTIONS[element]
        if applies[question["when"]]
    ]


def _instructions(element: str) -> str:
    example = json.dumps(EXAMPLE, indent=2)
    return f"""\
WHAT AN EPISODE IS

{EPISODE}

THE ELEMENT YOUR QUESTIONS ARE ABOUT: {element}

{ELEMENTS[element]["what"]}

Answer each question under QUESTIONS "yes" or "no" from the files shown under FILES. REQUEST is what the Episode's parent asked for; FACTS are what code saw when it tried the folder, and are true. For each question give its number; the answer; for a yes, file, the name standing above that file's text, and quote, one unbroken run of lines of that file copied exactly as they stand (a line, or a few lines next to each other; no "..." and nothing joined from elsewhere), since code looks the quote up and a yes whose quote is not there counts for nothing; for a no, file and quote null; and why, one sentence.

Answer with one JSON object holding "answers", one for every question, for example:
{example}
"""


def _shown(element: str, files: Mapping[str, str | None]) -> list[str]:
    reads = ELEMENTS[element]["reads"]
    if reads == "all":
        return [*(file for file in PARTS if file in files), *sorted(file for file in files if file not in PARTS)]
    graders = own_graders(files)
    shown = [file for name in reads for file in (graders if name == OWN_GRADER else [name])]
    if _ESTIMATOR_FILE in shown and files.get(BOUND_FORMULA) is not None:
        shown.insert(shown.index(_ESTIMATOR_FILE) + 1, BOUND_FORMULA)
    return shown


def _facts(element: str, facts: Mapping[str, Any]) -> dict[str, Any]:
    """The code checks this element reads, each as whether it passed and why."""
    return {
        name: {"passed": facts[name].get("passed"), "reason": facts[name].get("reason")}
        for name in ELEMENTS[element]["facts"]
        if isinstance(facts.get(name), Mapping)
    }


def _text(element: str, files: Mapping[str, str | None], request: Mapping[str, Any], facts: dict, asked: list[dict]) -> str:
    shown = [
        f"=== {file} ===\n" + (files.get(file) if files.get(file) is not None else f"(this folder has no {file})")
        for file in _shown(element, files)
    ]
    numbered = "\n".join(f"{number}. {question['ask']}" for number, question in enumerate(asked, start=1))
    return (
        f"REQUEST\n{json.dumps(dict(request), indent=2, ensure_ascii=False, default=str)}\n\n"
        f"FACTS\n{json.dumps(facts, indent=2, ensure_ascii=False, default=str) if facts else '(none)'}\n\n"
        "FILES\n" + "\n\n".join(shown) + f"\n\nQUESTIONS\n{numbered}\n"
    )


def _admitter(count: int):
    def admit(value: Any) -> list[dict]:
        if not isinstance(value, dict) or not isinstance(value.get("answers"), list):
            raise Rejection("no_answers", "answer", 'the answer must be an object holding "answers", a list')
        numbers = []
        for index, each in enumerate(value["answers"]):
            where = f"answers[{index}]"
            if not isinstance(each, dict):
                raise Rejection("not_an_object", where, "each answer must be an object")
            number = each.get("question")
            if isinstance(number, bool) or not isinstance(number, int) or not 1 <= number <= count:
                raise Rejection("no_such_question", where, f"question must be a number from 1 to {count}, got {number!r}")
            if each.get("answer") not in ANSWERS:
                raise Rejection("not_yes_or_no", where, 'answer must be "yes" or "no"')
            for key in ("file", "quote"):
                if each.get(key) is not None and not isinstance(each.get(key), str):
                    raise Rejection("not_text", f"{where}.{key}", f"{key} must be text or null")
            if not isinstance(each.get("why"), str) or not each["why"].strip():
                raise Rejection("no_why", f"{where}.why", "why must be one sentence")
            numbers.append(number)
        unanswered = sorted(set(range(1, count + 1)) - set(numbers))
        twice = sorted({number for number in numbers if numbers.count(number) > 1})
        if unanswered or twice:
            said = [f"questions not answered: {unanswered}"] if unanswered else []
            said += [f"questions answered more than once: {twice}"] if twice else []
            raise Rejection("not_one_each", "answers", "; ".join(said))
        return sorted(value["answers"], key=lambda each: each["question"])

    return admit


# -- finding a quote --------------------------------------------------------------------------------------------


def _collapsed(text: str) -> str:
    return " ".join(text.split())


def _named_file(file: str | None, files: Mapping[str, str | None]) -> tuple[str | None, str | None]:
    """The file of the folder a quote names, and None; or None and why no file of it is named so."""
    if not file:
        return None, "it names no file"
    if files.get(file) is not None:
        return file, None
    bare = PurePosixPath(file).name
    same = sorted(each for each, text in files.items() if text is not None and PurePosixPath(each).name == bare)
    if len(same) == 1:
        return same[0], None
    if same:
        return None, f"{file} names more than one file of the folder: {', '.join(same)}"
    held = ", ".join(sorted(each for each, text in files.items() if text is not None)) or "none"
    return None, f"the file {file} is not in the folder; its files are {held}"


def quote_in(file: str | None, quote: str | None, files: Mapping[str, str | None]) -> dict[str, Any]:
    """Where code finds a quote: ``{"file": the file found, "found_as": "as written" | "line by line" | None,
    "not_found": why, in words, or None}``.

    The file named, or the one file of the folder with that bare name. The
    quote is found as written when it stands in the file with runs of space
    and line breaks counted as one space; line by line when each of its lines,
    and each part of a line joined to another with "...", stands in the file
    so, though they are not next to each other there.
    """
    found, why = _named_file(file, files)
    if found is None:
        return {"file": file, "found_as": None, "not_found": why}
    if not quote or not quote.strip():
        return {"file": found, "found_as": None, "not_found": "it quotes nothing"}
    held = _collapsed(files[found] or "")
    if _collapsed(quote) in held:
        return {"file": found, "found_as": "as written", "not_found": None}
    pieces = [_collapsed(piece) for piece in re.split(r"\n|\.\.\.|…", quote) if re.search(r"\w", piece)]
    missing = next((piece for piece in pieces if piece not in held), None)
    if pieces and missing is None:
        return {"file": found, "found_as": "line by line", "not_found": None}
    return {"file": found, "found_as": None, "not_found": f"this line of the quote is not in {found}: {missing or quote.strip()!r}"}


# -- answering --------------------------------------------------------------------------------------------------


def _bad(question: dict) -> str:
    return "no" if question["kind"] == PRINCIPLE else "yes"


def _unreadable(file: str, files: Mapping[str, str | None], facts: Mapping[str, Any]) -> str | None:
    """Why ``file`` cannot be read for an answer: missing, not parsing, or named by folder_loads; None when it can."""
    text = files.get(file)
    if text is None:
        return f"{file} is missing"
    try:
        ast.parse(text)
    except SyntaxError as error:
        return f"{file} does not load: {error.msg} at line {error.lineno}"
    loads = facts.get("folder_loads") or {}
    reason = str(loads.get("reason") or "")
    if loads.get("passed") is False and re.search(rf"/{re.escape(file)}( could not| does not|:| is missing)", reason):
        return f"{file} does not load, as folder_loads says"
    return None


def _entry(question: dict, by: str, answer: str, file: str | None, quote: str | None, why: str, found: dict | None) -> dict:
    proven = by == "code" or answer == "no" or (found is not None and found["found_as"] is not None)
    good = (answer == "yes") == (question["kind"] == PRINCIPLE)
    return {
        "question": question["ask"],
        "kind": question["kind"],
        "about": question["file"],
        "by": by,
        "answer": answer,
        "file": found["file"] if found else file,
        "quote": quote,
        "quote_found": None if found is None else found["found_as"] is not None,
        "found_as": found["found_as"] if found else None,
        "not_found": found["not_found"] if found else None,
        "why": why,
        "counts": good and proven,
    }


def _by_code(question: dict, files: Mapping[str, str | None], request: Mapping[str, Any], facts: Mapping[str, Any]) -> dict | None:
    """The entry code makes for ``question``, or None when the grader is to be asked."""
    unreadable = _unreadable(question["file"], files, facts)
    if unreadable is not None:
        return _entry(question, "code", _bad(question), question["file"], None, f"{unreadable}, so code answered.", None)
    if question["code"] is None:
        return None
    answered = question["code"](files, request)
    if answered is None:
        return None
    file = answered.get("file", question["file"])
    return _entry(question, "code", answered["answer"], file, answered["quote"], answered["why"], None)


def _tabulated(element: str, entries: list[dict], failed: str | None, read: dict) -> dict:
    principles = [each for each in entries if each["kind"] == PRINCIPLE]
    violations = [each for each in entries if each["kind"] == VIOLATION]
    found = sum(1 for each in violations if each["answer"] == "yes" and each["quote_found"] is not False)
    unproven = sum(1 for each in entries if each["answer"] == "yes" and each["quote_found"] is False)
    met = sum(1 for each in entries if each["counts"])
    of = len(entries)
    return {
        "element": element,
        "questions": entries,
        "principles": {"followed": sum(1 for each in principles if each["counts"]), "of": len(principles)},
        "violations": {"found": found, "of": len(violations)},
        "unproven": unproven,
        "met": met,
        "of": of,
        "share": None if failed is not None or not of else met / of,
        "failed": failed,
        "kept": False,
        "read": read,
    }


def _mark(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()[:16]


def _read(element: str, files: Mapping[str, str | None], request: Mapping[str, Any], facts: dict) -> dict:
    """A mark of each file the element reads, of the request and of the facts it reads: what keeps a sheet."""
    shown = _shown(element, files)
    return {
        "files": {file: (None if files.get(file) is None else _mark(files[file])) for file in shown},
        "request": _mark(request),
        "facts": _mark(facts),
        "questions": _mark([question["ask"] for question in questions_of(element, files, request)]),
    }


async def grade(element: str, files: Mapping[str, str | None], request: Mapping[str, Any], facts: Mapping[str, Any]) -> dict:
    """Answer the element's questions, by code where code can and by one ask of the model for the rest, and return
    the element's sheet.

    ``files`` maps each file of the folder, by its path inside it, to its text,
    or None when the folder lacks it. ``request`` is what the parent asked
    for: settle, needs, known and, when given, measures, subject, conditions and situation.
    ``facts`` maps a code check's name to what it returned; the grader is
    shown, of the checks its element reads, whether each passed and why. An
    answer that cannot be used gives a sheet with ``failed`` saying why and
    ``share`` None, and so does a request refused for its text before it
    reached the model; a model that cannot be reached still raises.
    """
    if element not in ELEMENTS:
        raise ValueError(f"no grader for {element!r}; the elements are {', '.join(ELEMENTS)}")
    files = _with_bound_rule(files)
    shown_facts = _facts(element, facts)
    read = _read(element, files, request, shown_facts)
    questions = questions_of(element, files, request)
    entries: list[dict | None] = [_by_code(question, files, request, shown_facts) for question in questions]
    asked = [question for question, entry in zip(questions, entries) if entry is None]
    if asked:
        try:
            answers = await ask_model(
                f"episode_graders.{element}",
                _instructions(element),
                _text(element, files, request, shown_facts, asked),
                _admitter(len(asked)),
                FORM,
            )
        except Rejection as rejection:
            gave = rejection.rejected if len(rejection.rejected) <= 300 else rejection.rejected[:300] + "..."
            failed = f"the model's answer could not be used ({rejection.detail}); it gave: {gave or 'nothing'}"
            return _tabulated(element, [], failed, read)
        except RefusedByFirewall as refused:
            # The folder's own text was refused on its way to the model, so this element goes unjudged: its column is
            # left out of the scoring sheet, as for an answer that cannot be used, and the other graders still judge.
            return _tabulated(element, [], f"the grader's request was refused before it reached the model: {refused}", read)
        by_grader = iter(answers)
        for index, entry in enumerate(entries):
            if entry is None:
                answer = next(by_grader)
                question = questions[index]
                found = quote_in(answer.get("file"), answer.get("quote"), files) if answer["answer"] == "yes" else None
                entries[index] = _entry(question, "grader", answer["answer"], answer.get("file"), answer.get("quote"), answer["why"], found)
    return _tabulated(element, [entry for entry in entries if entry is not None], None, read)


async def grade_all(
    files: Mapping[str, str | None],
    request: Mapping[str, Any],
    facts: Mapping[str, Any],
    before: Mapping[str, dict] | None = None,
) -> dict[str, dict]:
    """Every element's sheet, by element name in the order of ELEMENTS, the graders asked at the same time.

    ``before`` holds the sheets of the time before. An element whose sheet
    there did not fail, and whose files, request, facts and questions read
    the same now (its ``read``), keeps that sheet, marked ``"kept": True``,
    and its grader is not asked: a file that has not changed is not judged
    again.
    """
    before = before or {}

    async def sheet_of(element: str) -> dict:
        kept = before.get(element)
        if (
            isinstance(kept, Mapping)
            and kept.get("failed") is None
            and kept.get("read") == _read(element, _with_bound_rule(files), request, _facts(element, facts))
        ):
            return {**kept, "kept": True}
        return await grade(element, files, request, facts)

    sheets = await asyncio.gather(*(sheet_of(element) for element in ELEMENTS))
    return dict(zip(ELEMENTS, sheets))


def _offset_product(columns: Mapping[str, float], weights: Mapping[str, float] | None = None) -> tuple[float, float]:
    """What the columns earn and the most they could, by the offset product of ``scoring_sheet``, under ``weights``
    (SETTINGS["weights"] when none are given). A column the weights do not name weighs 1."""

    epsilon, weights = SETTINGS["epsilon"], SETTINGS["weights"] if weights is None else weights
    if not 0.0 < epsilon < 1.0:
        raise ValueError(f"epsilon is what a column at 0 still counts as, between 0 and 1, got {epsilon!r}")
    k = (1.0 - epsilon) / epsilon
    earned = most = 1.0
    for name, share in columns.items():
        weight = weights.get(name, 1.0)
        earned *= (1.0 + k * share) ** weight
        most *= (1.0 + k) ** weight
    return earned - 1.0, most - 1.0


def offset_share(shares: Mapping[str, float | None]) -> float | None:
    """Several shares from 0 to 1 as one, by the offset product of ``scoring_sheet``: what they earn out of the most
    they could. A share that is None is left out, not counted as 0; None when none is left.

    It is how a check that measures several shares gives the scoring sheet one column. With the settings as they
    stand (K = 1), shares 1 and 0 give (2 * 1 - 1) / (2 * 2 - 1) = 1/3 and so do 0 and 1, while 0.5 and 0.5 give
    (1.5 * 1.5 - 1) / 3 = 0.42 and 1 and 1 give 1: two measures that pull against each other pay for the middle.
    """

    held = {name: _a_share(name, share) for name, share in shares.items() if share is not None}
    if not held:
        return None
    earned, most = _offset_product(held)
    return earned / most


def _a_share(name: str, share: Any) -> float:
    if isinstance(share, bool) or not isinstance(share, (int, float)) or not 0.0 <= share <= 1.0:
        raise ValueError(f"the share of {name} is a number from 0 to 1, got {share!r}")
    return float(share)


def scoring_sheet(
    sheets: Mapping[str, dict], checks_passed: int, checks_made: int, measured: Mapping[str, float | None] | None = None
) -> dict:
    """Combine the element sheets, the code checks and what was measured into the design's credit.

    Each column is a share from 0 to 1: an element sheet's share, the code checks passed out of those made, and
    each share in ``measured``, a named share that a check worked out by measuring (how much of what a go's tools
    return the folder passes on, say), where the others count answers. A sheet that failed, an element with no
    sheet, code checks when none were made and a measured share that is None have no share and are left out, not
    counted as 0. The columns are combined as an offset product:

        credit = (1 + K * share_1) ** weight_1 * (1 + K * share_2) ** weight_2 * ... - 1,  K = (1 - epsilon) / epsilon

    Each factor is (epsilon + (1 - epsilon) * share) / epsilon: a column is taken as epsilon plus what it has
    earned, so a column at 0 keeps epsilon and multiplies the others by 1 rather than erasing them, and dividing by
    epsilon makes a design with nothing met score 0. K is how much a full column multiplies the credit by, less 1:
    with epsilon 0.5, K is 1 and a full column doubles it; with epsilon 0.2, K is 4 and a full column multiplies it
    by 5, so the columns weigh more on each other. Because the factors multiply, the same total share spread over
    several columns earns more than when it is all on one: with K = 1, shares 0.5 and 0.5 give 1.5 * 1.5 - 1 = 1.25,
    shares 1 and 0 give 2 * 1 - 1 = 1. A measured column weighs 1 unless SETTINGS["weights"] names it.

    The criteria column (``CRITERIA``, a measured column) is a fixed fraction of the whole: its weight is not a
    setting of its own but follows from SETTINGS["criteria_fraction"] (``column_weights``), so that with every
    column there, log(1 + credit) owes that fraction to it and no other column can make up for it. With the
    fraction one third and the other weights adding to 12.5, it weighs 6.25: a folder that meets none of it stops
    at 2 ** 12.5 - 1 of the most 2 ** 18.75 - 1, two thirds of the way on the scale the columns multiply on.

    A worked example with epsilon 0.5, so K = 1, and every weight 1: goal 1.0, task 0.5,
    credit 0.0, and code checks 6 passed of 8, 0.75, with the other elements left out. The credit is
    2 * 1.5 * 1 * 1.75 - 1 = 4.25; "most", the credit when every column present is 1, is 2 ** 4 - 1 = 15. With one
    measured column beside them, {"passes_on_what_matters": 0.6}, the credit is 5.25 * 1.6 - 1 = 7.4 and the most
    2 ** 5 - 1 = 31. Called with no ``measured`` it gives what it gave before there were measured columns.

    Returns {"columns": name -> share, "left_out": [names with no share], "credit", "most", "settings"}.
    """

    weights = column_weights()
    unknown = [name for name in sheets if name not in ELEMENTS]
    if unknown:
        raise ValueError(f"no element named {', '.join(unknown)}; the elements are {', '.join(ELEMENTS)}")
    if not 0 <= checks_passed <= checks_made:
        raise ValueError(f"{checks_passed} code checks passed of {checks_made} made")
    measured = dict(measured or {})
    taken = [name for name in measured if name in ELEMENTS or name == CODE_CHECKS]
    if taken:
        raise ValueError(f"{', '.join(taken)} is already a column of the scoring sheet; a measured column has a name of its own")
    columns: dict[str, float] = {}
    for name in ELEMENTS:
        sheet = sheets.get(name)
        if sheet is not None and sheet.get("failed") is None and sheet.get("share") is not None:
            columns[name] = float(sheet["share"])
    if checks_made > 0:
        columns[CODE_CHECKS] = checks_passed / checks_made
    for name, share in measured.items():
        if share is not None:
            columns[name] = _a_share(name, share)
    left_out = [name for name in [*ELEMENTS, CODE_CHECKS, *measured] if name not in columns]
    earned, most = _offset_product(columns, weights)
    return {
        "columns": columns,
        "left_out": left_out,
        "credit": earned,
        "most": most,
        "settings": {**SETTINGS, "weights": dict(SETTINGS["weights"])},
    }
