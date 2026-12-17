"""The one boundary every model call crosses: a request goes in, text and a route receipt come out.

What stands behind the boundary is a ``ModelTransport``: a Responses endpoint
(``responses_transport``), a provider's own wire format reached through its
adapter (``adapter_transport``), or whatever a run or a test installs. The
model is a swappable transport, never a design decision, so nothing here names
a provider, and there is no default: a call made with no transport installed is
a caller's mistake and says so.
"""

from __future__ import annotations

from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass, replace
from types import MappingProxyType
from typing import Any, Iterator, Mapping, Protocol, Sequence, runtime_checkable


# The key a transport sets in a failure's route when the service refused the request as wrong in itself (too long,
# or with a schema it cannot take), so that a caller can tell its own mistake from a service out of reach.
REFUSED_REQUEST = "refused_request"


class ModelCallFailed(RuntimeError):
    """The model could not be reached or refused the request; not a rejected answer.

    Only sanitized diagnostics belong in the message and route: never a
    credential, never the request's text.
    """

    def __init__(self, message: str, route: Mapping, *, run_id: str | None = None):
        super().__init__(message)
        self.route = dict(route)
        self.run_id = run_id


class NoModelTransport(RuntimeError):
    """A model call was made with no transport installed for it."""


def _messages(value: object) -> tuple[Mapping[str, str], ...]:
    if not isinstance(value, Sequence) or isinstance(value, (str, bytes)):
        raise TypeError("messages must be a sequence")
    result: list[Mapping[str, str]] = []
    for item in value:
        if not isinstance(item, Mapping) or set(item) != {"role", "content"}:
            raise ValueError("each model message must contain role and content")
        role = item["role"]
        content = item["content"]
        if not isinstance(role, str) or not role:
            raise ValueError("model message role must be non-empty text")
        if not isinstance(content, str) or not content:
            raise ValueError("model message content must be non-empty text")
        result.append(MappingProxyType({"role": role, "content": content}))
    if not result:
        raise ValueError("model request requires at least one message")
    return tuple(result)


@dataclass(frozen=True)
class ModelTransportRequest:
    """Provider-neutral request crossing the one model transport boundary."""

    model_type: str
    messages: tuple[Mapping[str, str], ...]
    temperature: float | None = None
    max_tokens: int | None = None
    timeout: float | None = None
    # Who asks: set by ``model_call_scope`` around an Episode's ask, never by the asker's own payload.
    episode_local_id: str | None = None
    call_role: str | None = None
    episode_path: tuple[tuple[str, str], ...] = ()
    # What one answer looks like, as a JSON schema; a transport sends it to a service that takes one.
    answer_schema: Mapping[str, Any] | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.model_type, str) or not self.model_type.strip() or "\x00" in self.model_type:
            raise ValueError("model_type must name a model slot")
        object.__setattr__(self, "messages", _messages(self.messages))
        if self.answer_schema is not None:
            if not isinstance(self.answer_schema, Mapping):
                raise TypeError("answer_schema must be a mapping or None")
            object.__setattr__(self, "answer_schema", MappingProxyType(dict(self.answer_schema)))


@dataclass(frozen=True)
class ModelTransportResponse:
    """Text plus the concrete route receipt returned by a transport."""

    text: str
    route: Mapping[str, str]

    def __post_init__(self) -> None:
        if not isinstance(self.text, str):
            raise TypeError("model transport response text must be text")
        if not isinstance(self.route, Mapping):
            raise TypeError("model transport route must be a mapping")
        object.__setattr__(
            self,
            "route",
            MappingProxyType({str(name): str(value) for name, value in self.route.items() if value is not None}),
        )


@runtime_checkable
class ModelTransport(Protocol):
    async def __call__(self, request: ModelTransportRequest) -> ModelTransportResponse: ...


_SCOPED_TRANSPORT: ContextVar[ModelTransport | None] = ContextVar("openchia_model_transport", default=None)

_CALL_IDENTITY: ContextVar[tuple[str, str] | None] = ContextVar("episode_model_call_identity", default=None)


@contextmanager
def model_call_scope(episode_local_id: str, role: str) -> Iterator[None]:
    """Stamp who asks on every request made inside, whatever transport carries it."""
    token = _CALL_IDENTITY.set((episode_local_id, role))
    try:
        yield
    finally:
        _CALL_IDENTITY.reset(token)


@contextmanager
def model_transport_scope(transport: ModelTransport) -> Iterator[None]:
    """Install one transport for the current async context and its children."""

    if not isinstance(transport, ModelTransport):
        raise TypeError("transport must implement ModelTransport")
    token = _SCOPED_TRANSPORT.set(transport)
    try:
        yield
    finally:
        _SCOPED_TRANSPORT.reset(token)


async def call_model_transport(request: ModelTransportRequest) -> ModelTransportResponse:
    """Send ``request`` through the transport installed by ``model_transport_scope``."""

    if not isinstance(request, ModelTransportRequest):
        raise TypeError("request must be a ModelTransportRequest")
    transport = _SCOPED_TRANSPORT.get()
    if transport is None:
        raise NoModelTransport("no model transport is installed; wrap the call in model_transport_scope(<transport>)")
    identity = _CALL_IDENTITY.get()
    if identity is not None:
        request = replace(request, episode_local_id=identity[0], call_role=identity[1])
    return await transport(request)


__all__ = [
    "REFUSED_REQUEST",
    "ModelCallFailed",
    "ModelTransport",
    "ModelTransportRequest",
    "ModelTransportResponse",
    "NoModelTransport",
    "call_model_transport",
    "model_call_scope",
    "model_transport_scope",
]
