"""Model transports that post to a Responses endpoint. Each is a way to reach some model service; none is tied to one.

Everything about the service (its address, the model's name, how a request is
authorised) arrives as configuration from outside.
"""

from __future__ import annotations

import asyncio
import json
import subprocess
import time
from typing import Sequence
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from .transport import ModelCallFailed, ModelTransportRequest, ModelTransportResponse


def bearer_token(token_command: Sequence[str]) -> str:
    """The token ``token_command`` prints, run afresh so a token that has expired is never reused."""

    done = subprocess.run(list(token_command), capture_output=True, text=True, timeout=120, check=True)
    return done.stdout.strip()


class ResponsesTransport:
    """Post ``{model, instructions, input, reasoning: {effort}}`` to ``<url>/responses``.

    It sends no credentials, for use behind a gateway that holds them. The
    number of attempts and the socket wait are settings of this transport,
    not of any Episode.
    """

    def __init__(
        self,
        url: str,
        model: str,
        *,
        effort: str = "medium",
        attempts: int = 3,
        wait_seconds: float = 900.0,
        pause_seconds: float = 5.0,
    ) -> None:
        if not url.strip() or not model.strip():
            raise ValueError("a model transport needs a URL and a model name")
        if attempts < 1:
            raise ValueError("a model transport makes at least one attempt")
        self._url = url.rstrip("/") + "/responses"
        self._model, self._effort = model, effort
        self._attempts, self._wait, self._pause = attempts, wait_seconds, pause_seconds

    def _headers(self) -> dict[str, str]:
        return {"Content-Type": "application/json", "Accept": "application/json", "User-Agent": "openchia"}

    def _post_once(self, body: bytes) -> str:
        request = Request(self._url, data=body, method="POST", headers=self._headers())
        with urlopen(request, timeout=self._wait) as response:  # noqa: S310 - the URL is the caller's configuration
            reply = json.loads(response.read().decode("utf-8"))
        return "\n".join(
            block["text"]
            for item in reply.get("output", [])
            if item.get("type") == "message"
            for block in item.get("content", [])
            if block.get("type") == "output_text"
        )

    def _post(self, instructions: str, text: str) -> str:
        body = json.dumps(
            {"model": self._model, "instructions": instructions, "input": text, "reasoning": {"effort": self._effort}}
        ).encode("utf-8")
        failure = ""
        for attempt in range(1, self._attempts + 1):
            if attempt > 1:
                time.sleep(self._pause)
            try:
                return self._post_once(body)
            except HTTPError as exc:
                failure = f"the model service replied HTTP {exc.code}"
                if exc.code < 500 and exc.code != 429:
                    break  # the request itself was refused; repeating it changes nothing
            except (URLError, TimeoutError, ConnectionError, json.JSONDecodeError) as exc:
                failure = f"the model service could not be reached: {type(exc).__name__}: {exc}"
        raise ModelCallFailed(failure, {"model": self._model})

    async def __call__(self, request: ModelTransportRequest) -> ModelTransportResponse:
        instructions = "\n".join(m["content"] for m in request.messages if m["role"] == "system")
        text = "\n".join(m["content"] for m in request.messages if m["role"] != "system")
        reply = await asyncio.to_thread(self._post, instructions, text)
        return ModelTransportResponse(text=reply, route={"model": self._model, "model_type": request.model_type})


class TokenCommandTransport(ResponsesTransport):
    """The same request with a bearer token printed by a token command, run before each request."""

    def __init__(self, url: str, model: str, token_command: Sequence[str], **settings: object) -> None:
        super().__init__(url, model, **settings)
        if not token_command:
            raise ValueError("a token command is a non-empty argv")
        self._token_command = list(token_command)

    def _headers(self) -> dict[str, str]:
        return {**super()._headers(), "Authorization": "Bearer " + bearer_token(self._token_command)}


__all__ = ["ResponsesTransport", "TokenCommandTransport", "bearer_token"]
