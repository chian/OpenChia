"""Ask the model once and return the admitted answer; the form of the answer and its check are made from one
description by form_and_check.

An answer that cannot be used raises ``Rejection`` carrying what the model gave
and why it was refused; nothing here asks again. Whether to ask again is the
asking Episode's choice, made by its own task from the next go's summary. A
model that cannot be reached is not an answer: it raises ``ModelUnavailable``.
A request the service refuses as wrong in itself raises ``RequestRefused``:
that is the asking Episode's own mistake, not the model being out of reach.
A request that something in front of the service (a firewall) refuses for
what its text holds raises ``RefusedByFirewall``, a kind of ``RequestRefused``.
"""


from __future__ import annotations

import html
import json
import math
import re
from typing import Any, Callable, Mapping, NamedTuple

from llm_call_library import (
    CallFailureKind,
    CallOptions,
    StructuredJSONRequest,
    model_transport_scope,
    structured_json_completion,
)
from llm_call_library.transport import REFUSED_REQUEST, model_call_scope
from episode_runtime.episode_folder_run import supplied

DEFAULT_MODEL_TYPE = "reasoning"

_CODES = {
    CallFailureKind.EMPTY_RESPONSE: "empty_answer",
    CallFailureKind.INVALID_JSON: "not_json",
    CallFailureKind.ADMISSION_REJECTED: "unusable_answer",
}


class Rejection(ValueError):
    """An answer that cannot be used as it stands: ``code``, ``where`` and ``detail`` say what was wrong and where,
    and ``rejected``, which ``ask_model`` fills in, is the text the model gave. A ``then=`` check given to
    ``form_and_check`` raises it, for example ``raise Rejection("outside", "path", "a path stays inside work/")``.

    A ``ValueError`` so the model call library reports it as a rejected answer.
    """

    def __init__(self, code: str, where: str, detail: str, rejected: str = "") -> None:
        super().__init__(f"{code} at {where}: {detail}")
        self.code, self.where, self.detail, self.rejected = code, where, detail, rejected


class ModelUnavailable(RuntimeError):
    """The model could not be reached."""


class RequestRefused(ValueError):
    """The model service refused the request itself: what this ask sent it is wrong.

    Most often the form is not a JSON schema the service takes, or the
    instructions and text are together longer than the model reads. A
    ``ValueError``, as any call made with wrong values raises, so a run counts
    it as the asking Episode's own doing: that Episode's run fails and its
    parent is told why, where a model that cannot be reached stops every run.
    """


class RefusedByFirewall(RequestRefused):
    """Something in front of the model service refused this request for what its text holds.

    A firewall in front of a service answers HTTP 403 with a page of its own
    when a request's text matches one of its patterns for attacks on web sites,
    and ordinary code can match one. The same text is refused however often it
    is sent, so the asking Episode stops sending it. Its words say what refused
    the request and never hold the request's text.
    """


# A 403, and what the service or what stands in front of it said with it, when a transport passes that on as it
# passes on what is said with a 400 ("... replied HTTP 403: <what was said>").
_STATUS_403 = re.compile(r"\bHTTP 403\b:?\s*(?P<said>.*)\Z", re.DOTALL)
_TITLE = re.compile(r"<title[^>]*>(?P<title>.*?)</title>", re.IGNORECASE | re.DOTALL)
_TAG = re.compile(r"<[^>]+>")
# A page's scripts and styles are markup, not words it says.
_CODE = re.compile(r"<(script|style)\b.*?</\1\s*>", re.IGNORECASE | re.DOTALL)


def _page_words(said: str) -> str:
    """A refusing page's words, whole, with its markup taken out: its title first when it has one, then the rest."""

    title = _TITLE.search(said)
    words = " ".join(html.unescape(_TAG.sub(" ", _CODE.sub(" ", _TITLE.sub(" ", said)))).split())
    heading = " ".join(html.unescape(title.group("title")).split()) if title else ""
    return f"{heading}: {words}" if heading and words else heading or words


def firewall_refusal(message: str) -> str | None:
    """The reason, in plain words, when ``message`` says the request was refused in front of the service; else None.

    It was when the reply is HTTP 403 and what came with it is not the service's
    own JSON error but a page: the service says a 403 of its own (a token that
    is not allowed, say) as a JSON object, and a firewall in front of it answers
    with its block page. A 403 that comes with nothing said cannot be told
    either way, and is not taken as one.
    """

    status = _STATUS_403.search(message)
    said = status.group("said").strip() if status else ""
    if not said:
        return None
    try:
        if isinstance(json.loads(said), dict):
            return None
    except ValueError:
        pass
    return (
        "something in front of the model service refused this request for what its text holds, before it reached "
        f'the model: it answered HTTP 403 with a page of its own ("{_page_words(said)}"), not with the service\'s '
        "own answer. The same text is refused however often it is sent."
    )


def _model_type() -> str:
    return supplied("settings").get("model_type", DEFAULT_MODEL_TYPE)


async def ask_model(role: str, instructions: str, text: str, admit: Callable[[Any], Any], form: Mapping[str, Any]) -> Any:
    """Ask the model once and return what ``admit`` returns for its answer: ``role`` names the ask in the record, the
    model reads ``instructions`` and ``text``, and ``form``, the JSON schema of one answer, goes with them; make
    ``form`` and ``admit`` together with ``form_and_check``. Raises ``Rejection`` (``rejected``, the text the model
    gave) when the answer is not JSON or ``admit`` refuses it, never asking again; ``ModelUnavailable`` when the
    model cannot be reached; ``RequestRefused`` when the service refuses the request itself, ``RefusedByFirewall``
    when something in front of it does; ``TypeError`` when ``form`` is not a dict. For example, with ``FORM, admit = form_and_check({"choices":
    {"measure": {"requires": {"command": "text"}}, "end": {}}})``,
    ``await tools["ask_model"]("chooses the next step", INSTRUCTIONS, shown, admit, FORM)`` gives
    ``{"choice": "measure", "command": "wc -l data.csv"}``.

    The model is asked through the supplied ``model_transport``. Told only to
    answer in JSON, a model that opens its replies with a sentence about what
    it will do next gave that sentence as the JSON and no answer; asked the
    same questions with the form of the answer, every answer it gave could be
    used. A form written apart from its check drifted from it, and the check
    refused answers the form allowed; ``form_and_check`` makes both from one
    description, in the shape the service takes: an object at its top, and a
    piece one choice needs required by that choice's ``anyOf`` branch.

    A form the service cannot take, such as one whose "enum" is not a list,
    makes it refuse the request: that raises ``RequestRefused`` with what the
    service said, and the run of the Episode that asked fails by its own doing.
    A request refused in front of the service for what its text holds (an HTTP
    403 answered with a page, not the service's own JSON error) raises
    ``RefusedByFirewall``, a ``RequestRefused`` whose words never hold the
    request's text; an Episode that catches it can stop sending what was refused.
    """

    if not isinstance(form, Mapping):
        raise TypeError(
            "ask_model needs form: a JSON schema, as a dict, that says what one answer looks like, for example "
            '{"type": "object", "properties": {"choice": {"type": "string", "enum": ["look", "write"]}, '
            '"path": {"type": "string"}}, "required": ["choice"]}. It was given '
            f"{type(form).__name__}."
        )
    caught: list[Rejection] = []

    def admit_once(value: Any) -> Any:
        try:
            return admit(value)
        except Rejection as rejection:
            caught.append(rejection)
            raise

    with model_transport_scope(supplied("model_transport")), model_call_scope(role, role):
        result = await structured_json_completion(
            StructuredJSONRequest(instructions, text, admit_once, CallOptions(model_type=_model_type(), answer_schema=form))
        )
    failure = result.failure
    if failure is None:
        return result.value
    if failure.kind is CallFailureKind.MODEL_CALL:
        refused = firewall_refusal(failure.message)
        if refused is not None:
            raise RefusedByFirewall(refused)
        if REFUSED_REQUEST in dict(result.trace.route):
            raise RequestRefused(
                f"{failure.message}. The service refused the request itself, so the same ask is refused every time: "
                "what it was sent is wrong, most often a form that is not a JSON schema the service takes, or "
                "instructions and text together longer than the model reads."
            )
        raise ModelUnavailable(failure.message)
    rejection = caught[0] if caught else Rejection(_CODES[failure.kind], "answer", failure.message)
    rejection.rejected = result.raw_response
    raise rejection


# -- the form and the check, from one description ------------------------------------------------------------------


def _number(value: Any) -> Any:
    return value if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value) else _WRONG


def _whole(value: Any) -> Any:
    # JSON Schema's "integer" holds 2.0 as well as 2, so a service may send either for a whole number.
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value if isinstance(value, int) and not isinstance(value, bool) else _WRONG


def _of_type(kind: type) -> Callable[[Any], Any]:
    return lambda value: value if isinstance(value, kind) else _WRONG


class _Kind(NamedTuple):
    type: str  # the JSON schema type the form gives a piece of this kind
    words: str  # what a refusal says such a piece is
    take: Callable[[Any], Any]  # the piece as admitted, or _WRONG
    one_of: tuple[str, ...] = ()  # the words the form lists, for a piece that is one of given words


_WRONG = object()

# The kinds of piece a description names.
KINDS = {
    "text": _Kind("string", "text", _of_type(str)),
    "number": _Kind("number", "a number", _number),
    "whole number": _Kind("integer", "a whole number", _whole),
    "yes or no": _Kind("boolean", "true or false", _of_type(bool)),
    "list": _Kind("array", "a list", _of_type(list)),
    "object": _Kind("object", "a JSON object", _of_type(dict)),
}


def _kind(said: Any) -> _Kind | None:
    """The kind a description says for a piece: one of KINDS, said by its name, or the kind of a piece that is one of
    given words, said as the list of them; None when ``said`` is neither. The words are texts, none twice and none
    empty, since empty text counts as a piece left out.

    The form lists the very words the check admits, and a refusal says such a piece as it says the choice of step
    ("one of: ...").
    """

    if isinstance(said, str):
        return KINDS.get(said)
    words = tuple(said) if isinstance(said, (list, tuple)) else ()
    if not words or not all(isinstance(word, str) and word.strip() for word in words) or len(set(words)) != len(words):
        return None
    return _Kind("string", f"one of: {', '.join(words)}", lambda value: value if value in words else _WRONG, words)


def _pieces(said: Any, where: str) -> dict[str, _Kind]:
    """``said``, a dict of piece names to kinds, each name with its kind; or a ``ValueError`` saying what in the
    description is wrong."""

    kinds = {name: _kind(kind) for name, kind in said.items()} if isinstance(said, Mapping) else None
    if kinds is None or not all(isinstance(name, str) and kind is not None for name, kind in kinds.items()):
        raise ValueError(
            f"{where} is a dict of piece names to kinds, each kind one of: {', '.join(KINDS)}, or a list of the words "
            f"the piece is one of; it was {said!r}"
        )
    return kinds


def _parts(said: Any, keys: tuple[str, ...], where: str) -> tuple[dict[str, _Kind], dict[str, _Kind]]:
    """What ``said`` requires and what it may hold; a ``ValueError`` when it holds a key other than ``keys``, so a
    misspelt key is told and not passed over."""

    if not isinstance(said, Mapping) or set(said) - set(keys):
        raise ValueError(f"{where} is a dict with no keys but {', '.join(keys)}; it was {said!r}")
    requires, may = (_pieces(said.get(key, {}), f'{where}["{key}"]') for key in ("requires", "may"))
    if set(requires) & set(may):
        raise ValueError(f"{where} names {sorted(set(requires) & set(may))} both as required and as one it may hold")
    return requires, may


def _properties(pieces: dict[str, _Kind]) -> dict[str, Any]:
    return {name: {"type": kind.type, **({"enum": list(kind.one_of)} if kind.one_of else {})} for name, kind in pieces.items()}


def form_and_check(
    description: Mapping[str, Any], then: Callable[[dict[str, Any]], dict[str, Any]] | None = None
) -> tuple[dict[str, Any], Callable[[Any], dict[str, Any]]]:
    """The pair ``(form, admit)`` for ``ask_model``, both made from one description of an answer, so the check
    admits what the form allows. In the description, "requires" and "may" name the pieces every answer gives and
    may give; "choices", when the answer is a choice of step, names each step with its own "requires" and "may";
    "choice" names the piece that holds the step ("choice" when left out); each piece is a name and its kind: "text",
    "number", "whole number", "yes or no", "list", "object", or a list of the words it is one of (["found",
    "nothing_there", "not_looked", "could_not_look"]). ``admit(value)`` returns the choice and the pieces
    named for it (others left out), or raises ``Rejection``; ``then``, when given, is called with that and returns it
    or raises ``Rejection``. A description that cannot be read raises ``ValueError``. For example
    ``FORM, admit = form_and_check({"choices": {"measure": {"requires": {"command": "text"}}, "end": {}}})``:
    ``admit({"choice": "measure", "command": "wc -l data.csv"})`` gives that answer back, and
    ``admit({"choice": "measure"})`` raises ``Rejection``.

    Written apart, a form and its check drifted: in every Episode folder built
    and tried ahead of time, the task's check refused an answer its form
    allowed (the form asked for the step and why, the check also needed the
    command), so every such answer was refused. Made from one description, an
    answer that holds what the form requires for its choice, each piece of its
    kind, is admitted; the one exception is text that is empty or only spaces,
    which counts as missing.

    The form is the shape GPAL's forms have, which the model service takes:
    at its top the choice (with its ``enum``) and the pieces every answer
    gives, in the order a reply opens with them; then an ``anyOf`` with one
    branch per step, naming it, with that step's pieces and its ``required``
    (a step that requires nothing more has no ``required``).

    A piece whose kind is a list of words is text that is one of them: the
    form gives it those words as its ``enum``, so the model is sent the
    literal values it picks from, and the check refuses any other, naming the
    piece and the words it may be. Without this kind an Episode added the
    words to its form by hand and checked them apart in ``then``, which is a
    form and a check written apart again. "choices" is for the one piece that
    says which step the answer takes, since what else the answer holds turns
    on it; a list of words is for any other piece.

    ``admit(value)`` returns the answer as admitted: the choice, the pieces
    every answer requires, those of its step, and any of the step's optional
    pieces that were given; a piece the description does not name for that
    step is left out. A whole number sent as 2.0 is admitted as 2. Otherwise it
    raises ``Rejection`` with the first thing wrong: not an object, a step not
    named, a required piece missing or empty, a piece of the wrong kind or not
    one of its words.
    ``then``, when given, is the Episode's own further check, for a rule a kind
    cannot say (a path must stay inside a folder): it is called with the
    admitted answer and returns it, changed or not, or raises ``Rejection``.
    A description that cannot be read raises when the pair is made, before
    anything is asked.
    """

    every = _parts(description, ("requires", "may", "choices", "choice"), "the description")
    choice, steps = description.get("choice", "choice"), description.get("choices", {})
    if not isinstance(steps, Mapping) or not isinstance(choice, str) or ("choices" in description and not steps):
        raise ValueError(f'"choices" is a dict of each step\'s name to what it requires and may hold, and "choice" a name; they were {steps!r} and {choice!r}')
    by_step = {step: _parts(said, ("requires", "may"), f'the step "{step}"') for step, said in steps.items()}
    for step, pieces in by_step.items():
        named_twice = ({choice} | set(every[0]) | set(every[1])) & (set(pieces[0]) | set(pieces[1]))
        if named_twice:
            raise ValueError(f'the step "{step}" names {sorted(named_twice)}, which every answer already holds')

    top = {choice: {"type": "string", "enum": list(by_step)}} if by_step else {}
    required = [choice, *every[0]] if by_step else list(every[0])
    form: dict[str, Any] = {"type": "object", "properties": {**top, **_properties(every[0]), **_properties(every[1])}}
    if required:
        form["required"] = required
    if by_step:
        form["anyOf"] = [
            {
                "properties": {choice: {"enum": [step]}, **_properties(requires), **_properties(may)},
                **({"required": list(requires)} if requires else {}),
            }
            for step, (requires, may) in by_step.items()
        ]

    def admit(value: Any) -> dict[str, Any]:
        if not isinstance(value, dict):
            raise Rejection("not_an_object", "answer", "an answer is one JSON object")
        admitted: dict[str, Any] = {}
        # Each piece the answer is read for: its name, its kind, and who gives it, or None when it may be left out.
        pieces = [(name, kind, "every answer") for name, kind in every[0].items()]
        pieces += [(name, kind, None) for name, kind in every[1].items()]
        if by_step:
            step = value.get(choice)
            if not isinstance(step, str) or step not in by_step:
                raise Rejection("unknown_choice", choice, f'"{choice}" is one of: {", ".join(by_step)}')
            admitted[choice] = step
            requires, may = by_step[step]
            pieces += [(name, kind, f'an answer whose "{choice}" is "{step}"') for name, kind in requires.items()]
            pieces += [(name, kind, None) for name, kind in may.items()]
        for name, kind, needed_by in pieces:
            given = value.get(name)
            if given is None or (isinstance(given, str) and not given.strip()):
                if needed_by is not None:
                    raise Rejection("missing_part", name, f'"{name}" is {kind.words}, and {needed_by} gives it')
                continue
            taken = kind.take(given)
            if taken is _WRONG:
                raise Rejection("malformed_part", name, f'"{name}" is {kind.words}')
            admitted[name] = taken
        return then(admitted) if then is not None else admitted

    return form, admit
