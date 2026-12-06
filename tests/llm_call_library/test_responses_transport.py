"""Behaviour contracts for the Responses transport, against a service on the loopback interface.

A live service was seen to reply "completed" with the model's reasoning and no
answer for about a third of identical requests. The transport asks again; an
Episode never sees such a reply as an answer.
"""

from __future__ import annotations

import asyncio
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from llm_call_library.responses_transport import ResponsesTransport
from llm_call_library.transport import ModelCallFailed, ModelTransportRequest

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
            payload = json.dumps(body).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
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


def _ask(transport: ResponsesTransport) -> str:
    request = ModelTransportRequest(
        task="test",
        model_type="reasoning",
        messages=({"role": "system", "content": "the instructions"}, {"role": "user", "content": "the question"}),
        temperature=None,
        max_tokens=None,
        timeout=None,
        reasoning_config=None,
        main_runtime=None,
    )
    return asyncio.run(transport(request)).text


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


def test_a_transport_made_to_ask_for_json_asks_the_service_for_a_json_object_and_another_does_not(service):
    service.replies = [_answer('{"choice": "end"}')]

    _ask(ResponsesTransport(service.url, "a-model", pause_seconds=0, ask_for_json=True))
    _ask(ResponsesTransport(service.url, "a-model", pause_seconds=0))

    asked_for_json, plain = service.asked
    assert asked_for_json["text"]["format"]["type"] == "json_object"
    assert "text" not in plain
    # Apart from that, the two requests are the same request.
    assert {key: value for key, value in asked_for_json.items() if key != "text"} == plain
