"""One structured model call: ask, parse one JSON value, and let the asker admit it."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Callable, Mapping, TypeVar

from .contracts import (
    CallFailure,
    CallFailureKind,
    CallOptions,
    CallTrace,
    StructuredJSONRequest,
    StructuredJSONResult,
)
from .transport import ModelTransportRequest, call_model_transport


T = TypeVar("T")


@dataclass(frozen=True)
class _AttemptOutcome:
    value: Any = None
    failure: CallFailure | None = None
    raw_response: str = ""
    route: tuple[tuple[str, str], ...] = ()


def _parse_json(text: str) -> object:
    """Parse one JSON value, tolerating fences or surrounding model prose."""

    stripped = text.strip()
    try:
        return json.loads(stripped)
    except json.JSONDecodeError as first_error:
        decoder = json.JSONDecoder()
        for index, character in enumerate(stripped):
            if character not in "[{\"-0123456789tfn":
                continue
            try:
                value, _ = decoder.raw_decode(stripped[index:])
            except json.JSONDecodeError:
                # A malformed container must not turn into its first valid key
                # or nested value. Preserve the parse error for repair feedback.
                if character in "[{":
                    raise
                continue
            return value
        raise first_error


def parse_json_object(text: str) -> dict:
    """Admit one complete object, optionally wrapped in a JSON code fence.

    Incidental numbers or quoted words from commentary are never taken as the
    answer, and of several conflicting objects none is chosen silently.
    """
    stripped = text.strip()
    if stripped.startswith("```"):
        lines = stripped.splitlines()
        if len(lines) < 3 or lines[0].lower() not in {"```", "```json"} or lines[-1] != "```":
            raise ValueError("Return one complete JSON object, optionally in one JSON code fence.")
        stripped = "\n".join(lines[1:-1])
    try:
        value = json.loads(stripped)
    except json.JSONDecodeError as exc:
        raise ValueError(
            "Return one complete JSON object with no surrounding commentary or additional objects. " + str(exc)
        ) from exc
    if not isinstance(value, dict):
        raise ValueError("The proposal must be a JSON object, not a scalar or array.")
    return value


def _route_record(route: Mapping[str, Any]) -> tuple[tuple[str, str], ...]:
    return tuple(sorted((str(name), str(value)) for name, value in route.items() if value is not None))


async def _call_and_admit(
    *, system_prompt: str, prompt: str, admit: Callable[[object], T], options: CallOptions
) -> _AttemptOutcome:
    try:
        response = await call_model_transport(
            ModelTransportRequest(
                model_type=options.model_type,
                messages=(
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt},
                ),
                temperature=options.temperature,
                max_tokens=options.max_tokens,
                timeout=options.timeout,
                answer_schema=options.answer_schema,
            )
        )
    except Exception as exc:
        return _AttemptOutcome(
            failure=CallFailure(CallFailureKind.MODEL_CALL, f"{type(exc).__name__}: {exc}"),
            route=_route_record(getattr(exc, "route", {})),
        )

    route_record = _route_record(response.route)
    raw_response = response.text
    if not raw_response:
        return _AttemptOutcome(
            failure=CallFailure(CallFailureKind.EMPTY_RESPONSE, "model response contained no text"),
            route=route_record,
        )
    try:
        payload = _parse_json(raw_response)
    except (json.JSONDecodeError, TypeError, ValueError) as exc:
        return _AttemptOutcome(
            failure=CallFailure(CallFailureKind.INVALID_JSON, f"{type(exc).__name__}: {exc}"),
            raw_response=raw_response,
            route=route_record,
        )
    try:
        value = admit(payload)
    except (TypeError, ValueError, KeyError) as exc:
        return _AttemptOutcome(
            failure=CallFailure(CallFailureKind.ADMISSION_REJECTED, f"{type(exc).__name__}: {exc}"),
            raw_response=raw_response,
            route=route_record,
        )
    return _AttemptOutcome(value=value, raw_response=raw_response, route=route_record)


async def structured_json_completion(request: StructuredJSONRequest[T]) -> StructuredJSONResult[T]:
    """Make one call through the installed transport and admit one asker-defined JSON shape."""

    if not isinstance(request, StructuredJSONRequest):
        raise TypeError("request must be StructuredJSONRequest")
    outcome = await _call_and_admit(
        system_prompt=request.system_prompt,
        prompt=request.prompt,
        admit=request.admit,
        options=request.options,
    )
    return StructuredJSONResult(
        value=outcome.value,
        failure=outcome.failure,
        trace=CallTrace(route=outcome.route),
        raw_response=outcome.raw_response,
    )


__all__ = ["parse_json_object", "structured_json_completion"]
