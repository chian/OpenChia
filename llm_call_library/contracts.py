"""Typed inputs and outcomes of a structured model call."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from types import MappingProxyType
from typing import Any, Generic, Mapping, Protocol, TypeVar, runtime_checkable


T = TypeVar("T")


class CallFailureKind(str, Enum):
    MODEL_CALL = "model-call"
    EMPTY_RESPONSE = "empty-response"
    INVALID_JSON = "invalid-json"
    ADMISSION_REJECTED = "admission-rejected"


@runtime_checkable
class ResponseAdmission(Protocol[T]):
    """The asker's own check of one parsed JSON answer."""

    def __call__(self, payload: object) -> T: ...


def _text(value: object, name: str) -> str:
    if not isinstance(value, str) or not value.strip() or "\x00" in value:
        raise ValueError(f"{name} must be non-empty text")
    return value


@dataclass(frozen=True)
class CallOptions:
    """Provider-neutral controls of one call; which model answers is the installed transport's."""

    model_type: str
    temperature: float | None = None
    max_tokens: int | None = None
    timeout: float | None = None
    # What one answer looks like, as a JSON schema, for a service that takes a
    # schema with the question. It travels on the transport request.
    answer_schema: Mapping[str, Any] | None = None

    def __post_init__(self) -> None:
        _text(self.model_type, "model_type")
        if self.max_tokens is not None and (
            isinstance(self.max_tokens, bool) or not isinstance(self.max_tokens, int) or self.max_tokens < 1
        ):
            raise ValueError("max_tokens must be a positive integer or None")
        if self.timeout is not None and self.timeout <= 0:
            raise ValueError("timeout must be positive or None")
        if self.answer_schema is not None:
            if not isinstance(self.answer_schema, Mapping):
                raise TypeError("answer_schema must be a mapping or None")
            object.__setattr__(self, "answer_schema", MappingProxyType(dict(self.answer_schema)))


@dataclass(frozen=True)
class StructuredJSONRequest(Generic[T]):
    system_prompt: str
    prompt: str
    admit: ResponseAdmission[T]
    options: CallOptions

    def __post_init__(self) -> None:
        _text(self.system_prompt, "system_prompt")
        _text(self.prompt, "prompt")
        if not callable(self.admit):
            raise TypeError("admit must be callable")
        if not isinstance(self.options, CallOptions):
            raise TypeError("options must be CallOptions")


@dataclass(frozen=True)
class CallTrace:
    """The route receipt the transport returned, or the one its failure carried."""

    route: tuple[tuple[str, str], ...] = ()


@dataclass(frozen=True)
class CallFailure:
    kind: CallFailureKind
    message: str


@dataclass(frozen=True)
class StructuredJSONResult(Generic[T]):
    value: T | None
    failure: CallFailure | None
    trace: CallTrace
    raw_response: str = ""

    @property
    def succeeded(self) -> bool:
        return self.failure is None


__all__ = [
    "CallFailure",
    "CallFailureKind",
    "CallOptions",
    "CallTrace",
    "ResponseAdmission",
    "StructuredJSONRequest",
    "StructuredJSONResult",
]
