"""The run's model: what ``/model`` or setup chose, resolved by the provider stack, as a ``ModelTransport``.

The human chooses a provider and model with ``/model`` or in first-run setup,
and that choice is saved as the ``model:`` section of the config
(``model.provider``, ``model.default``, ``model.base_url``, ``model.api_mode``).
Everything an Episode asks then goes through one transport made from that
choice: ``resolve_runtime_provider`` finds the endpoint, the credential and the
wire format, and ``llm_call_library.provider_transport`` makes the transport.
Swapping the model swaps the transport and nothing else; no Episode knows which
model answers it.

The interface holds the transport while it runs GPAL in its own process (the
designing Episode on a folder the human opened, through ``gpal.run``). A run
started as ``python -m gpal`` reads its model from its environment instead, so
``gpal_environment`` writes the same choice there, without the credential: the
run's process resolves its own credential from the same config.
"""

from __future__ import annotations

from typing import Any, Mapping

from llm_call_library import ModelTransport
from llm_call_library.provider_transport import (
    BEDROCK_CONVERSE,
    CHAT_COMPLETIONS,
    RESPONSES,
    ResolvedModel,
    transport_for,
)

DEFAULT_EFFORT = "medium"


def _profile(provider: str) -> Any:
    from providers import get_provider_profile

    return get_provider_profile(provider) if provider else None


def _effort(config: Mapping[str, Any]) -> str:
    agent = config.get("agent")
    effort = str((agent or {}).get("reasoning_effort") or "").strip() if isinstance(agent, Mapping) else ""
    return effort or DEFAULT_EFFORT


def resolve_model(provider: str | None = None, model: str | None = None) -> ResolvedModel:
    """The chosen model at its provider: ``provider`` and ``model`` when given, else the config's ``model:`` section.

    Raises ``openchia_cli.auth.AuthError`` (or ``ValueError``) when the provider
    cannot be reached with what is configured; the words say what to set.
    """
    from openchia_cli.runtime_provider import _get_model_config, load_config, resolve_runtime_provider

    model_cfg = _get_model_config()
    chosen = (model or str(model_cfg.get("default") or "")).strip()
    if not chosen:
        raise ValueError("no model is chosen: pick one with /model, or set model.default in the config")
    runtime = resolve_runtime_provider(requested=provider, target_model=chosen)
    profile = _profile(str(runtime.get("provider") or ""))
    headers = {
        **(dict(getattr(profile, "default_headers", None) or {})),
        **dict(runtime.get("extra_headers") or {}),
    }
    wire = str(runtime.get("api_mode") or CHAT_COMPLETIONS)
    if runtime.get("bedrock_anthropic"):
        # Claude on Bedrock is reached through Bedrock's own API, which serves it as any other Bedrock model.
        wire = BEDROCK_CONVERSE
    return ResolvedModel(
        provider=str(runtime.get("provider") or provider or ""),
        model=chosen,
        wire=wire,
        base_url=str(runtime.get("base_url") or "").rstrip("/"),
        api_key=str(runtime.get("api_key") or ""),
        headers=headers,
        effort=_effort(load_config()),
        refused_answer_forms=tuple(getattr(profile, "unsupported_response_formats", ()) or ()),
    )


def model_transport(provider: str | None = None, model: str | None = None) -> ModelTransport:
    """The transport every ``ask_model`` of a run goes through, for the chosen model."""

    return transport_for(resolve_model(provider, model))


def gpal_environment(resolved: ResolvedModel) -> dict[str, str]:
    """The variables that give a ``python -m gpal`` process this model, never holding its credential.

    A Responses endpoint that needs no credential is named the way ``gpal/config.py``
    reads it today. Any other provider is named by provider and model, and the run's
    process resolves the rest itself through ``model_transport``; ``gpal/config.py``
    does not yet read ``GPAL_MODEL_PROVIDER``, and is to, in ``transport_from``.
    """

    if resolved.wire == RESPONSES and not resolved.api_key:
        return {"GPAL_MODEL_URL": resolved.base_url, "GPAL_MODEL_NAME": resolved.model, "GPAL_MODEL_EFFORT": resolved.effort}
    return {"GPAL_MODEL_PROVIDER": resolved.provider, "GPAL_MODEL_NAME": resolved.model, "GPAL_MODEL_EFFORT": resolved.effort}


__all__ = ["DEFAULT_EFFORT", "gpal_environment", "model_transport", "resolve_model"]
