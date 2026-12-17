"""Model transports that post to a Responses endpoint. Each is a way to reach some model service; none is tied to one.

Everything about the service (its address, the model's name, how a request is
authorised) arrives as configuration from outside.
"""

from __future__ import annotations

import asyncio
import json
import subprocess
import time
from typing import Any, Mapping, Sequence
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from .transport import REFUSED_REQUEST, ModelCallFailed, ModelTransportRequest, ModelTransportResponse


def bearer_token(token_command: Sequence[str]) -> str:
    """The token ``token_command`` prints, run afresh so a token that has expired is never reused."""

    done = subprocess.run(list(token_command), capture_output=True, text=True, timeout=120, check=True)
    return done.stdout.strip()


class _NoAnswerText(Exception):
    """The service replied in full, and the reply held no answer text."""


# The replies that say what was sent is itself wrong (too long, or with a schema the service cannot take), as
# against who is asking (401, 403) or where (404). Such a failure names itself in its route under REFUSED_REQUEST.
_REQUEST_IS_WRONG = (400, 413, 422)
# A 403 comes from two places: the service, saying who asks may not, and whatever stands in front of the service,
# refusing this request for what its text holds. Only what was said with it tells them apart, so it is kept.
_SAID_WITH_IT_TELLS_WHY = (403,)
# How much of what the service said of a refused request is kept in the failure's words.
_SAID_SHOWN = 400

# The keywords under which a schema holds other schemas: by name, a single one, or a list of them.
_SCHEMAS_BY_NAME = ("properties", "patternProperties", "$defs", "definitions")
_ONE_SCHEMA = ("items", "additionalProperties", "contains", "not", "if", "then", "else")
_LIST_OF_SCHEMAS = ("anyOf", "oneOf", "allOf", "prefixItems")


def _further_keys_said(schema: Any) -> Any:
    """``schema`` as plain dicts, with every object in it saying whether it may hold further keys.

    In JSON Schema an object that does not say allows them. A live service
    read that silence as "none": sent ``{choice, why}`` as the keys every
    reply has, two models ended each reply after ``why``, without the command
    or the claims the choice needed, eighteen times in eighteen. Sent the same
    schema with ``additionalProperties: true``, all eighteen replies were
    whole. So what a schema leaves unsaid is sent as what it means; what it
    says is sent as it says.
    """

    if not isinstance(schema, Mapping):
        return schema
    said = dict(schema)
    for keyword in _SCHEMAS_BY_NAME:
        if isinstance(said.get(keyword), Mapping):
            said[keyword] = {name: _further_keys_said(part) for name, part in said[keyword].items()}
    for keyword in _ONE_SCHEMA:
        if keyword in said:
            said[keyword] = _further_keys_said(said[keyword])
    for keyword in _LIST_OF_SCHEMAS:
        if isinstance(said.get(keyword), (list, tuple)):
            said[keyword] = [_further_keys_said(part) for part in said[keyword]]
    kinds = said.get("type")
    is_object = kinds == "object" or (isinstance(kinds, (list, tuple)) and "object" in kinds) or "properties" in said
    if is_object and "additionalProperties" not in said:
        said["additionalProperties"] = True
    return said


class ResponsesTransport:
    """Post ``{model, instructions, input, reasoning: {effort}}`` to ``<url>/responses``.

    It sends no credentials of its own, for use behind a gateway that holds
    them; ``headers`` carries what a provider resolved for it (its
    authorisation and its own headers), as ``provider_transport`` passes them.
    The number of attempts and the socket wait are settings of this transport,
    not of any Episode.

    A service can reply "completed" with the model's reasoning and no answer
    (seen on a live service for about a third of identical requests). That
    reply is the service not delivering, not the model answering with nothing,
    so the same request is sent again, up to ``answer_attempts`` times and
    without a pause, before the call is given up as failed.

    A request that carries an ``answer_schema`` is posted with ``text:
    {format: {type: json_schema, name: answer, schema: <that schema>}}``, and
    one without it is posted with no ``text``. The schema is sent because
    asking only for "a JSON object" (``type: json_object``) does not say which
    object. A live model that opens its replies with a sentence about what it
    will do next, asked that way, turned that sentence into the object, such as
    ``{"name": "status", "text": "<the sentence>"}``, and the reply ended
    there, with no answer in it. Asked the same recorded questions with the
    schema of the answer, every reply of two models opened with the keys the
    schema names. An object in the schema that does not say whether it may
    hold further keys is sent saying that it may (``_further_keys_said``).

    A service that replies 400, 413 or 422 is saying that what it was sent is
    wrong, as it does to a schema it cannot take. That is not repeated, and
    the failure carries what the service said and names itself in its route
    under ``REFUSED_REQUEST``.
    """

    def __init__(
        self,
        url: str,
        model: str,
        *,
        effort: str = "medium",
        attempts: int = 3,
        answer_attempts: int = 8,
        wait_seconds: float = 900.0,
        pause_seconds: float = 5.0,
        headers: Mapping[str, str] | None = None,
    ) -> None:
        if not url.strip() or not model.strip():
            raise ValueError("a model transport needs a URL and a model name")
        if attempts < 1 or answer_attempts < 1:
            raise ValueError("a model transport makes at least one attempt")
        self._url = url.rstrip("/") + "/responses"
        self._model, self._effort = model, effort
        self._attempts, self._answer_attempts = attempts, answer_attempts
        self._wait, self._pause = wait_seconds, pause_seconds
        self._further_headers = dict(headers or {})

    def _headers(self) -> dict[str, str]:
        return {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "openchia",
            **self._further_headers,
        }

    def _post_once(self, body: bytes) -> str:
        request = Request(self._url, data=body, method="POST", headers=self._headers())
        with urlopen(request, timeout=self._wait) as response:  # noqa: S310 - the URL is the caller's configuration
            reply = json.loads(response.read().decode("utf-8"))
        answer = "\n".join(
            block["text"]
            for item in reply.get("output", [])
            if item.get("type") == "message"
            for block in item.get("content", [])
            if block.get("type") == "output_text"
        )
        if not answer.strip():
            raise _NoAnswerText
        return answer

    def _post(self, instructions: str, text: str, answer_schema: Mapping[str, Any] | None) -> str:
        asked: dict[str, Any] = {
            "model": self._model,
            "instructions": instructions,
            "input": text,
            "reasoning": {"effort": self._effort},
        }
        if answer_schema is not None:
            asked["text"] = {
                "format": {"type": "json_schema", "name": "answer", "schema": _further_keys_said(answer_schema)}
            }
        body = json.dumps(asked).encode("utf-8")
        failure, failed, unanswered, pause = "", 0, 0, False
        while failed < self._attempts and unanswered < self._answer_attempts:
            if pause:
                time.sleep(self._pause)
            try:
                return self._post_once(body)
            except _NoAnswerText:
                unanswered, pause = unanswered + 1, False
                failure = f"the model service replied {unanswered} times with no answer text"
            except HTTPError as exc:
                failed, pause = failed + 1, True
                failure = f"the model service replied HTTP {exc.code}"
                if exc.code in _REQUEST_IS_WRONG:
                    said = " ".join(exc.read().decode("utf-8", "replace").split())
                    raise ModelCallFailed(
                        f"{failure}: {said[:_SAID_SHOWN]}", {"model": self._model, REFUSED_REQUEST: exc.code}
                    ) from exc
                if exc.code in _SAID_WITH_IT_TELLS_WHY:
                    said = " ".join(exc.read().decode("utf-8", "replace").split())
                    if said:
                        failure = f"{failure}: {said[:_SAID_SHOWN]}"
                if exc.code < 500 and exc.code != 429:
                    break  # the request itself was refused; repeating it changes nothing
            except (URLError, TimeoutError, ConnectionError, json.JSONDecodeError) as exc:
                failed, pause = failed + 1, True
                failure = f"the model service could not be reached: {type(exc).__name__}: {exc}"
        raise ModelCallFailed(failure, {"model": self._model})

    async def __call__(self, request: ModelTransportRequest) -> ModelTransportResponse:
        instructions = "\n".join(m["content"] for m in request.messages if m["role"] == "system")
        text = "\n".join(m["content"] for m in request.messages if m["role"] != "system")
        reply = await asyncio.to_thread(self._post, instructions, text, request.answer_schema)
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
