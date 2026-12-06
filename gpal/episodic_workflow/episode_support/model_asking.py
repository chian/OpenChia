"""Ask the model once and return the admitted answer.

An answer that cannot be used raises ``Rejection`` carrying what the model gave
and why it was refused; nothing here asks again. Whether to ask again is the
asking Episode's choice, made by its own task from the next go's summary. A
model that cannot be reached is not an answer: it raises ``ModelUnavailable``.
A request the service refuses as wrong in itself raises ``RequestRefused``:
that is the asking Episode's own mistake, not the model being out of reach.
"""


from __future__ import annotations

from typing import Any, Callable, Mapping

from llm_call_library import (
    CallFailureKind,
    CallOptions,
    StructuredJSONRequest,
    model_transport_scope,
    structured_json_completion,
)
from llm_call_library.transport import REFUSED_REQUEST, model_call_scope
from method_loop.episode_folder_run import supplied

DEFAULT_MODEL_TYPE = "reasoning"

_CODES = {
    CallFailureKind.EMPTY_RESPONSE: "empty_answer",
    CallFailureKind.INVALID_JSON: "not_json",
    CallFailureKind.ADMISSION_REJECTED: "unusable_answer",
}


class Rejection(ValueError):
    """An answer that cannot be used as it stands.

    ``rejected`` is the text the model gave. ``admit`` functions raise it with
    three parts; ``ask_model`` fills in ``rejected``. A ``ValueError`` so the
    model call library reports it as a rejected answer.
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


def _model_type() -> str:
    return supplied("settings").get("model_type", DEFAULT_MODEL_TYPE)


async def ask_model(role: str, instructions: str, text: str, admit: Callable[[Any], Any], form: Mapping[str, Any]) -> Any:
    """Ask once for JSON and return what ``admit`` accepts, or raise ``Rejection``.

    ``admit(value)`` returns the admitted value or raises ``Rejection``. The
    model is asked through the supplied ``model_transport``; ``role`` names
    the ask in whatever the transport records.

    ``form`` is a JSON schema, as a dict, that says what one answer looks
    like. It goes to the model service with the question. Told only to answer
    in JSON, a model that opens its replies with a sentence about what it will
    do next gave that sentence as the JSON and no answer; asked the same
    questions with the form of the answer, every answer it gave could be used.
    A form holds the keys every reply has, in the order a reply opens with
    them. For a choice among "look", "write" and "end"::

        {"type": "object",
         "properties": {"choice": {"type": "string", "enum": ["look", "write", "end"]},
                        "why": {"type": "string"}},
         "required": ["choice", "why"]}

    It need not spell out the further pieces of each choice or forbid further
    keys: ``admit`` still decides what is admitted. Write it as an object at
    its top, which every Responses service takes, where some refuse a list
    there: an answer that is a list goes under one key, as in
    ``{"found": [...]}``. A form the
    service cannot take, such as one whose "enum" is not a list, makes it
    refuse the request: that raises ``RequestRefused`` with what the service
    said, and the run of the Episode that asked fails by its own doing.
    """

    if not isinstance(form, Mapping):
        raise TypeError(
            "ask_model needs form: a JSON schema, as a dict, that says what one answer looks like, for example "
            '{"type": "object", "properties": {"choice": {"type": "string", "enum": ["look", "end"]}, '
            '"why": {"type": "string"}}, "required": ["choice", "why"]}. It was given '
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
