"""Behaviour contracts for the Responses transport, against a service on the loopback interface.

A live service was seen to reply "completed" with the model's reasoning and no
answer for about a third of identical requests. The transport asks again; an
Episode never sees such a reply as an answer.

A live model asked only for "a JSON object" was seen to give a sentence about
what it would do next as that object. The transport sends the service the
schema of the answer that a request carries.

A live service was seen to take an object in a schema that does not say
whether it may hold further keys as one that may hold none, where JSON Schema
means that it may: replies ended after the keys named, without the rest of the
answer. The transport sends such an object saying that it may.
"""

from __future__ import annotations

import asyncio
import json
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from llm_call_library.responses_transport import ResponsesTransport
from llm_call_library.transport import REFUSED_REQUEST, ModelCallFailed, ModelTransportRequest

REASONING_ONLY = {"status": "completed", "output": [{"type": "reasoning", "content": [{"type": "reasoning_text", "text": "thinking"}]}]}


def _answer(text: str) -> dict:
    return {"status": "completed", "output": [*REASONING_ONLY["output"], {"type": "message", "content": [{"type": "output_text", "text": text}]}]}


@pytest.fixture
def service():
    """A Responses service that gives its scripted replies in order, then repeats the last one."""

    class Service:
        replies: list = []
        asked: list = []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            Service.asked.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
            reply = Service.replies[min(len(Service.asked), len(Service.replies)) - 1]
            status, body = reply if isinstance(reply, tuple) else (200, reply)
            # Bytes are sent as they are: a page from something in front of the service, not the service's JSON.
            payload = body if isinstance(body, bytes) else json.dumps(body).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "text/html" if isinstance(body, bytes) else "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    Service.url = f"http://127.0.0.1:{server.server_port}"
    yield Service
    server.shutdown()
    server.server_close()


def _ask(transport: ResponsesTransport, answer_schema: dict | None = None) -> str:
    request = ModelTransportRequest(
        task="test",
        model_type="reasoning",
        messages=({"role": "system", "content": "the instructions"}, {"role": "user", "content": "the question"}),
        temperature=None,
        max_tokens=None,
        timeout=None,
        reasoning_config=None,
        main_runtime=None,
        answer_schema=answer_schema,
    )
    return asyncio.run(transport(request)).text


def _objects(schema) -> list[dict]:
    """Every object schema in ``schema``: every dict in it that has "properties"."""

    if isinstance(schema, list):
        return [found for part in schema for found in _objects(part)]
    if not isinstance(schema, dict):
        return []
    return [*([schema] if "properties" in schema else []), *(found for part in schema.values() for found in _objects(part))]


def _without_further_keys_said(schema):
    """``schema`` with no object in it saying whether it may hold further keys."""

    if isinstance(schema, list):
        return [_without_further_keys_said(part) for part in schema]
    if not isinstance(schema, dict):
        return schema
    return {
        key: _without_further_keys_said(part)
        for key, part in schema.items()
        if not ("properties" in schema and key == "additionalProperties")
    }


def test_a_reply_with_reasoning_and_no_answer_is_asked_again_until_the_answer_comes(service):
    service.replies = [REASONING_ONLY, REASONING_ONLY, _answer("the answer")]

    text = _ask(ResponsesTransport(service.url, "a-model", pause_seconds=0))

    assert text == "the answer"
    assert len(service.asked) == len(service.replies)
    assert all(request == service.asked[0] for request in service.asked)


def test_a_service_that_never_gives_an_answer_is_a_failed_call_after_the_attempts_it_is_set(service):
    service.replies = [REASONING_ONLY]
    attempts = 4

    with pytest.raises(ModelCallFailed, match="no answer text"):
        _ask(ResponsesTransport(service.url, "a-model", answer_attempts=attempts, pause_seconds=0))

    assert len(service.asked) == attempts


def test_a_refused_request_is_not_repeated_and_a_failing_service_is_tried_again(service):
    service.replies = [(400, {"error": "bad request"})]
    with pytest.raises(ModelCallFailed, match="HTTP 400"):
        _ask(ResponsesTransport(service.url, "a-model", pause_seconds=0))
    refused = len(service.asked)

    service.asked.clear()
    service.replies = [(503, {"error": "busy"}), _answer("after the failure")]
    assert _ask(ResponsesTransport(service.url, "a-model", pause_seconds=0)) == "after the failure"

    assert refused == 1 and len(service.asked) == 2


def test_a_request_that_carries_the_schema_of_its_answer_sends_the_service_that_schema_and_another_sends_none(service):
    service.replies = [_answer('{"choice": "end", "why": "nothing is left"}')]
    schema = {
        "type": "object",
        "properties": {"choice": {"type": "string", "enum": ["look", "end"]}, "why": {"type": "string"}},
        "required": ["choice", "why"],
    }
    transport = ResponsesTransport(service.url, "a-model", pause_seconds=0)

    _ask(transport, answer_schema=schema)
    _ask(transport)

    with_schema, plain = service.asked
    answer_format = with_schema["text"]["format"]
    assert answer_format["type"] == "json_schema"
    assert _without_further_keys_said(answer_format["schema"]) == schema
    # A Responses service refuses a schema that comes without a name of letters, digits, _ and -.
    assert re.fullmatch(r"[A-Za-z0-9_-]{1,64}", answer_format["name"])
    assert "text" not in plain
    # Apart from that, the two requests are the same request.
    assert {key: value for key, value in with_schema.items() if key != "text"} == plain


def test_an_object_that_does_not_say_whether_it_may_hold_further_keys_is_sent_saying_it_may_and_one_that_says_is_sent_as_it_says(
    service,
):
    service.replies = [_answer('{"judged_on": []}')]
    entry = {"type": "object", "properties": {"quantity": {"type": "string"}}, "required": ["quantity"]}
    silent = {
        "type": "object",
        "properties": {"judged_on": {"type": "array", "items": entry}, "either": {"anyOf": [entry, {"type": "null"}]}},
        "required": ["judged_on"],
    }
    closed = {**silent, "additionalProperties": False}
    transport = ResponsesTransport(service.url, "a-model", pause_seconds=0)

    _ask(transport, answer_schema=silent)
    _ask(transport, answer_schema=closed)

    sent_silent, sent_closed = (asked["text"]["format"]["schema"] for asked in service.asked)
    # Every object the schema holds, at its top, in a list's items and in a choice of forms, now says it may.
    assert len(_objects(sent_silent)) == len(_objects(silent)) > 1
    assert all(found["additionalProperties"] is True for found in _objects(sent_silent))
    # Nothing else of the schema is changed.
    assert _without_further_keys_said(sent_silent) == silent
    # What a schema says of its own top it is sent saying, while what it leaves unsaid lower down is still said.
    assert sent_closed["additionalProperties"] is False
    assert all(found["additionalProperties"] is True for found in _objects(sent_closed) if found is not sent_closed)


def test_a_request_refused_as_wrong_in_itself_says_so_with_the_service_s_words_and_one_refused_for_who_asks_does_not(service):
    transport = ResponsesTransport(service.url, "a-model", pause_seconds=0)
    said = "the schema of the answer is not one this service takes"

    service.replies = [(400, {"error": said})]
    with pytest.raises(ModelCallFailed, match=said) as wrong_request:
        _ask(transport)
    service.replies = [(401, {"error": "no token"})]
    with pytest.raises(ModelCallFailed) as wrong_asker:
        _ask(transport)

    assert REFUSED_REQUEST in wrong_request.value.route
    assert REFUSED_REQUEST not in wrong_asker.value.route
    # Neither is asked twice: the same request would be refused the same way.
    assert len(service.asked) == 2


def test_what_is_said_with_a_403_is_kept_since_only_that_tells_a_page_in_front_of_the_service_from_the_service(service):
    transport = ResponsesTransport(service.url, "a-model", pause_seconds=0)
    page = b"<!DOCTYPE html>\n<html><head><title>Block Page | A Laboratory</title></head><body>Sorry, you have been blocked</body></html>"

    service.replies = [(403, page)]
    with pytest.raises(ModelCallFailed, match="Block Page") as by_a_page:
        _ask(transport)
    service.replies = [(403, {"error": "this token may not ask"})]
    with pytest.raises(ModelCallFailed, match="this token may not ask") as by_the_service:
        _ask(transport)

    # Neither is asked twice, and neither claims the service called the request itself wrong.
    assert len(service.asked) == 2
    assert REFUSED_REQUEST not in by_a_page.value.route and REFUSED_REQUEST not in by_the_service.value.route
