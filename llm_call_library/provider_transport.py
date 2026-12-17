"""What the provider stack resolved (endpoint, credential, model, wire format), made into a ``ModelTransport``.

The provider stack (``openchia_cli.runtime_provider``, its credential pool and
its provider profiles) answers one question: for this provider and model, where
do requests go, with what credential, in which wire format. ``ResolvedModel``
holds that answer and ``transport_for`` turns it into the transport every
``ask_model`` goes through. Which model answers is the human's choice in
``/model`` or setup, never an Episode's; the transport is swapped, nothing
else changes.

The Responses wire is ``ResponsesTransport`` itself. Every other wire is its
adapter wrapped as an ``AdapterTransport``, one builder per wire in ``_WIRES``.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Mapping

from .adapter_transport import AdapterTransport, Asked, Send
from .responses_transport import ResponsesTransport
from .transport import ModelTransport

# The wire formats a resolved provider may speak, as the provider stack names them (its ``api_mode``).
RESPONSES = "codex_responses"
CHAT_COMPLETIONS = "chat_completions"
ANTHROPIC_MESSAGES = "anthropic_messages"
BEDROCK_CONVERSE = "bedrock_converse"


@dataclass(frozen=True)
class ResolvedModel:
    """One model at one provider, as the provider stack resolved it. The credential is never shown."""

    provider: str
    model: str
    wire: str
    base_url: str
    api_key: str = field(default="", repr=False)
    headers: Mapping[str, str] = field(default_factory=dict, repr=False)
    effort: str = "medium"
    # Answer forms the provider refuses outright (its profile's ``unsupported_response_formats``).
    refused_answer_forms: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.model.strip():
            raise ValueError("a resolved model names its model")
        if self.wire not in _WIRES:
            raise ValueError(f"no transport speaks the wire format {self.wire!r}; known: {sorted(_WIRES)}")

    def shown(self) -> dict[str, str]:
        """What may be shown or recorded of it: everything but the credential and the headers."""

        return {"provider": self.provider, "model": self.model, "wire": self.wire, "base_url": self.base_url}


def _bearer(resolved: ResolvedModel) -> dict[str, str]:
    authorisation = {"Authorization": f"Bearer {resolved.api_key}"} if resolved.api_key else {}
    return {**resolved.headers, **authorisation}


def _responses(resolved: ResolvedModel) -> ModelTransport:
    return ResponsesTransport(resolved.base_url, resolved.model, effort=resolved.effort, headers=_bearer(resolved))


def _adapted(resolved: ResolvedModel, send: Send) -> ModelTransport:
    return AdapterTransport(send, provider=resolved.provider, model=resolved.model, wire=resolved.wire)


def _chat_client(resolved: ResolvedModel) -> Any:
    """An OpenAI-SDK-shaped client: Gemini's native API through its facade, any other endpoint through the SDK."""

    from agent.gemini_native_adapter import GeminiNativeClient, is_native_gemini_base_url

    if is_native_gemini_base_url(resolved.base_url):
        return GeminiNativeClient(api_key=resolved.api_key, base_url=resolved.base_url, default_headers=dict(resolved.headers))
    from openai import OpenAI

    # A local server takes no key, and the SDK refuses to be built without one.
    return OpenAI(api_key=resolved.api_key or "no-key", base_url=resolved.base_url, default_headers=dict(resolved.headers))


def _chat_completions(resolved: ResolvedModel) -> ModelTransport:
    clients: list[Any] = []

    def send(asked: Asked) -> str:
        if not clients:
            clients.append(_chat_client(resolved))
        kwargs: dict[str, Any] = {
            "model": resolved.model,
            "messages": [
                {"role": "system", "content": asked.instructions},
                {"role": "user", "content": asked.text},
            ],
        }
        schema = asked.schema_said()
        if schema is not None and "json_schema" not in resolved.refused_answer_forms:
            kwargs["response_format"] = {"type": "json_schema", "json_schema": {"name": "answer", "schema": schema}}
        if asked.max_tokens is not None:
            kwargs["max_tokens"] = asked.max_tokens
        if asked.temperature is not None:
            kwargs["temperature"] = asked.temperature
        if asked.timeout is not None:
            kwargs["timeout"] = asked.timeout
        reply = clients[0].chat.completions.create(**kwargs)
        choices = getattr(reply, "choices", None) or []
        return (getattr(choices[0].message, "content", None) or "") if choices else ""

    return _adapted(resolved, send)


def _anthropic_messages(resolved: ResolvedModel) -> ModelTransport:
    clients: list[Any] = []

    def send(asked: Asked) -> str:
        from agent.anthropic_adapter import build_anthropic_client, build_anthropic_kwargs, create_anthropic_message
        from agent.anthropic_credentials import _is_oauth_token

        if not clients:
            clients.append(build_anthropic_client(resolved.api_key, resolved.base_url or None, asked.timeout))
        kwargs = build_anthropic_kwargs(
            resolved.model,
            [{"role": "system", "content": asked.instructions}, {"role": "user", "content": asked.text}],
            None,
            asked.max_tokens,
            None,
            is_oauth=_is_oauth_token(resolved.api_key),
            base_url=resolved.base_url or None,
        )
        schema = asked.schema_said()
        if schema is not None and "json_schema" not in resolved.refused_answer_forms:
            kwargs.setdefault("output_config", {})["format"] = {"type": "json_schema", "schema": schema}
        if asked.temperature is not None:
            kwargs["temperature"] = asked.temperature
        message = create_anthropic_message(clients[0], kwargs)
        return "".join(
            getattr(block, "text", "") for block in getattr(message, "content", None) or [] if getattr(block, "type", "") == "text"
        )

    return _adapted(resolved, send)


def _bedrock_converse(resolved: ResolvedModel) -> ModelTransport:
    def send(asked: Asked) -> str:
        from agent.bedrock_adapter import bedrock_region_from_runtime_url, call_converse, resolve_bedrock_region

        region = bedrock_region_from_runtime_url(resolved.base_url) if resolved.base_url else ""
        reply = call_converse(
            region or resolve_bedrock_region(),
            resolved.model,
            [{"role": "system", "content": asked.instructions}, {"role": "user", "content": asked.text}],
            max_tokens=asked.max_tokens or 4096,
            temperature=asked.temperature,
        )
        choices = getattr(reply, "choices", None) or []
        return (getattr(choices[0].message, "content", None) or "") if choices else ""

    return _adapted(resolved, send)


# Wire format -> the builder of its transport. A new wire format is one row here and one builder above.
_WIRES: dict[str, Callable[[ResolvedModel], ModelTransport]] = {
    RESPONSES: _responses,
    CHAT_COMPLETIONS: _chat_completions,
    ANTHROPIC_MESSAGES: _anthropic_messages,
    BEDROCK_CONVERSE: _bedrock_converse,
}


def transport_for(resolved: ResolvedModel) -> ModelTransport:
    """The transport that asks ``resolved``'s model, in its provider's own wire format."""

    return _WIRES[resolved.wire](resolved)


def wires() -> frozenset[str]:
    """The wire formats a transport can be made for."""

    return frozenset(_WIRES)


__all__ = [
    "ANTHROPIC_MESSAGES",
    "BEDROCK_CONVERSE",
    "CHAT_COMPLETIONS",
    "RESPONSES",
    "ResolvedModel",
    "transport_for",
    "wires",
]
