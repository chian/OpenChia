"""Invariants: Anthropic stream failures fall back or stub in a shape the loop accepts."""

from types import SimpleNamespace

import pytest

from agent.anthropic_adapter import create_anthropic_message


class _BrokenStream:
    def __init__(self, exc):
        self._exc = exc

    def __enter__(self):
        raise self._exc

    def __exit__(self, *a):
        return False


def _client(exc):
    created = []
    messages = SimpleNamespace(
        stream=lambda **kw: _BrokenStream(exc),
        create=lambda **kw: created.append(kw) or SimpleNamespace(content=[], stop_reason="end_turn"),
    )
    return SimpleNamespace(messages=messages), created


def test_known_stream_breakage_falls_back_to_create():
    # #72833: custom provider SSE emits deltas before message_start.
    client, created = _client(RuntimeError('Unexpected event order, got content_block_delta before "message_start"'))
    create_anthropic_message(client, {"model": "m", "messages": [], "max_tokens": 8, "stream": True})
    assert len(created) == 1 and "stream" not in created[0]


def test_unrelated_stream_error_still_raises():
    client, created = _client(AttributeError("'Foo' object has no attribute 'bar'"))
    with pytest.raises(AttributeError):
        create_anthropic_message(client, {"model": "m", "messages": [], "max_tokens": 8})
    assert created == []


def _minimax_sdk_stream():
    """Real SDK MessageStream over MiniMax-style usage:null message_start/message_delta events."""
    from anthropic import NOT_GIVEN
    from anthropic._models import construct_type_unchecked
    from anthropic.lib.streaming import MessageStream
    from anthropic.types import RawMessageStreamEvent

    raw = [construct_type_unchecked(type_=RawMessageStreamEvent, value=v) for v in (
        {"type": "message_start", "message": {"id": "m", "type": "message", "role": "assistant",
                                              "model": "MiniMax-M2", "content": [], "usage": None}},
        {"type": "content_block_start", "index": 0, "content_block": {"type": "text", "text": ""}},
        {"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": "hi"}},
        {"type": "content_block_stop", "index": 0},
        {"type": "message_delta", "delta": {"stop_reason": "end_turn"}, "usage": None},
        {"type": "message_stop"},
    )]
    return MessageStream(iter(raw), output_format=NOT_GIVEN)


class _Ctx:
    def __init__(self, inner):
        self._inner = inner

    def __enter__(self):
        return self._inner

    def __exit__(self, *a):
        return False


def test_null_usage_aux_stream_is_normalized_without_create_retry():
    # #60683 aux path: usage:null must be normalized in-stream, not crash and re-bill via create().
    created = []
    messages = SimpleNamespace(stream=lambda **kw: _Ctx(_minimax_sdk_stream()),
                               create=lambda **kw: created.append(kw))
    final = create_anthropic_message(SimpleNamespace(messages=messages),
                                     {"model": "m", "messages": [], "max_tokens": 8})
    assert final.content[0].text == "hi" and final.stop_reason == "end_turn"
    assert created == []
