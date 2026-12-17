"""A provider's own wire format, reached through its adapter, as a ``ModelTransport``.

``ResponsesTransport`` speaks one wire format, the Responses API. A provider
that speaks another (Chat Completions, Anthropic Messages, Bedrock Converse,
Gemini's native API) is reached through the adapter the provider stack already
has for it, and ``AdapterTransport`` puts that adapter behind the same boundary:
one question in, the answer's text and a route receipt out, with the same
handling of a service that replies with no answer and of a request the service
refuses as wrong in itself.

An adapter here is one function, ``send(asked) -> str``, that sends one
question and returns the answer's text. Each is built by ``provider_transport``
from what the provider stack resolved; the SDK or adapter module it needs is
imported only when the first question is sent, so importing this module loads
no provider code.
"""

from __future__ import annotations

import asyncio
import time
from dataclasses import dataclass
from typing import Any, Callable, Mapping

from .responses_transport import _REQUEST_IS_WRONG, _SAID_SHOWN, _further_keys_said
from .transport import REFUSED_REQUEST, ModelCallFailed, ModelTransportRequest, ModelTransportResponse


@dataclass(frozen=True)
class Asked:
    """One question as an adapter sends it."""

    instructions: str
    text: str
    answer_schema: Mapping[str, Any] | None
    max_tokens: int | None
    temperature: float | None
    timeout: float | None

    def schema_said(self) -> dict[str, Any] | None:
        """The answer's schema with every object saying whether it may hold further keys."""

        return None if self.answer_schema is None else _further_keys_said(self.answer_schema)


Send = Callable[[Asked], str]


def _status(exc: BaseException) -> int | None:
    """The HTTP status a provider SDK's failure carries, wherever that SDK keeps it."""

    for name in ("status_code", "status", "code"):
        value = getattr(exc, name, None)
        if isinstance(value, int) and 100 <= value < 600:
            return value
    response = getattr(exc, "response", None)
    if isinstance(response, Mapping):  # botocore ClientError
        value = response.get("ResponseMetadata", {}).get("HTTPStatusCode")
        if isinstance(value, int):
            return value
    value = getattr(response, "status_code", None)
    return value if isinstance(value, int) else None


def _said(exc: BaseException) -> str:
    return " ".join(str(exc).split())[:_SAID_SHOWN]


class AdapterTransport:
    """Send each request through ``send`` and return its text, as ``ResponsesTransport`` does over HTTP.

    A reply with no answer text is the service not delivering, so the same
    question is sent again, up to ``answer_attempts`` times without a pause.
    A failure the service names 400, 413 or 422 is the request being wrong in
    itself: it is not repeated, and its route names it under
    ``REFUSED_REQUEST``. Other refusals below 500 (who asks, where) end the
    call at once; a 429, a 5xx or a failure to connect is tried again after
    a pause, up to ``attempts`` times.
    """

    def __init__(
        self,
        send: Send,
        *,
        provider: str,
        model: str,
        wire: str,
        attempts: int = 3,
        answer_attempts: int = 8,
        pause_seconds: float = 5.0,
    ) -> None:
        if attempts < 1 or answer_attempts < 1:
            raise ValueError("a model transport makes at least one attempt")
        self._send = send
        self._route = {"provider": provider, "model": model, "wire": wire}
        self._attempts, self._answer_attempts, self._pause = attempts, answer_attempts, pause_seconds

    def _ask(self, asked: Asked) -> str:
        failure, failed, unanswered, pause = "", 0, 0, False
        while failed < self._attempts and unanswered < self._answer_attempts:
            if pause:
                time.sleep(self._pause)
            try:
                answer = self._send(asked)
            except Exception as exc:  # noqa: BLE001 - every SDK raises its own kinds; the status sorts them
                status = _status(exc)
                failed, pause = failed + 1, True
                if status in _REQUEST_IS_WRONG:
                    raise ModelCallFailed(
                        f"the model service replied HTTP {status}: {_said(exc)}",
                        {**self._route, REFUSED_REQUEST: status},
                    ) from exc
                if status is None:
                    failure = f"the model service could not be reached: {type(exc).__name__}: {_said(exc)}"
                    continue
                failure = f"the model service replied HTTP {status}: {_said(exc)}"
                if status < 500 and status != 429:
                    break  # the request itself was refused; repeating it changes nothing
                continue
            if answer and answer.strip():
                return answer
            unanswered, pause = unanswered + 1, False
            failure = f"the model service replied {unanswered} times with no answer text"
        raise ModelCallFailed(failure, self._route)

    async def __call__(self, request: ModelTransportRequest) -> ModelTransportResponse:
        asked = Asked(
            instructions="\n".join(m["content"] for m in request.messages if m["role"] == "system"),
            text="\n".join(m["content"] for m in request.messages if m["role"] != "system"),
            answer_schema=request.answer_schema,
            max_tokens=request.max_tokens,
            temperature=request.temperature,
            timeout=request.timeout,
        )
        reply = await asyncio.to_thread(self._ask, asked)
        return ModelTransportResponse(text=reply, route={**self._route, "model_type": request.model_type})


__all__ = ["AdapterTransport", "Asked", "Send"]
