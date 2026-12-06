"""Behaviour contracts for the reusable model calls, with a transport of the test's own in scope."""

from __future__ import annotations

import asyncio

import pytest

from llm_call_library import (
    CallOptions,
    ModelTransportResponse,
    StructuredJSONRequest,
    model_transport_scope,
    structured_json_completion,
)

SCHEMA = {
    "type": "object",
    "properties": {"choice": {"type": "string", "enum": ["look", "end"]}, "why": {"type": "string"}},
    "required": ["choice", "why"],
}


class Kept:
    """A transport that answers with one JSON object and keeps every request it was handed."""

    def __init__(self):
        self.requests = []

    async def __call__(self, request):
        self.requests.append(request)
        return ModelTransportResponse(text='{"choice": "end", "why": "nothing is left"}', route={})


def _complete(options: CallOptions) -> Kept:
    transport = Kept()
    with model_transport_scope(transport):
        result = asyncio.run(structured_json_completion(StructuredJSONRequest("Answer in JSON.", "Look or end?", dict, options)))
    assert result.succeeded
    return transport


@pytest.mark.parametrize("schema", [SCHEMA, None])
def test_the_schema_of_the_answer_in_the_options_is_the_one_the_transport_in_scope_is_handed(schema):
    transport = _complete(CallOptions(model_type="reasoning", answer_schema=schema))

    assert [request.answer_schema for request in transport.requests] == [schema]


def test_a_schema_of_the_answer_that_is_not_a_mapping_is_refused_when_the_options_are_made():
    with pytest.raises(TypeError, match="answer_schema"):
        CallOptions(model_type="reasoning", answer_schema='{"type": "object"}')
