"""Ask the model once and return the admitted answer.

An answer that cannot be used raises ``Rejection`` carrying what the model gave
and why it was refused; nothing here asks again. Whether to ask again is the
asking Episode's choice, made by its own task from the next go's summary. A
model that cannot be reached is not an answer: it raises ``ModelUnavailable``.
"""


from __future__ import annotations

from typing import Any, Callable

from llm_call_library import (
    CallFailureKind,
    CallOptions,
    StructuredJSONRequest,
    model_transport_scope,
    structured_json_completion,
)
from llm_call_library.transport import model_call_scope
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


def _model_type() -> str:
    settings = supplied("settings")
    if isinstance(settings, dict):
        return settings.get("model_type", DEFAULT_MODEL_TYPE)
    return getattr(settings, "model_type", DEFAULT_MODEL_TYPE)


async def ask_model(role: str, instructions: str, text: str, admit: Callable[[Any], Any]) -> Any:
    """Ask once for JSON and return what ``admit`` accepts, or raise ``Rejection``.

    ``admit(value)`` returns the admitted value or raises ``Rejection``. The
    model is asked through the supplied ``model_transport``; ``role`` names
    the ask in whatever the transport records.
    """

    caught: list[Rejection] = []

    def admit_once(value: Any) -> Any:
        try:
            return admit(value)
        except Rejection as rejection:
            caught.append(rejection)
            raise

    with model_transport_scope(supplied("model_transport")), model_call_scope(role, role):
        result = await structured_json_completion(
            StructuredJSONRequest(instructions, text, admit_once, CallOptions(model_type=_model_type()))
        )
    failure = result.failure
    if failure is None:
        return result.value
    if failure.kind is CallFailureKind.MODEL_CALL:
        raise ModelUnavailable(failure.message)
    rejection = caught[0] if caught else Rejection(_CODES[failure.kind], "answer", failure.message)
    rejection.rejected = result.raw_response
    raise rejection
