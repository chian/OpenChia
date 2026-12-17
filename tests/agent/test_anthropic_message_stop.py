"""Regression coverage for incomplete native Anthropic Messages streams (#121320)."""

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest


def _stream_cm(final_message, events):
    stream = MagicMock()
    stream.__iter__ = MagicMock(return_value=iter(events))
    stream.get_final_message = MagicMock(return_value=final_message)
    cm = MagicMock()
    cm.__enter__ = MagicMock(return_value=stream)
    cm.__exit__ = MagicMock(return_value=False)
    return cm


def _event(event_type, **fields):
    return SimpleNamespace(type=event_type, **fields)


def _text_delta(text):
    return _event(
        "content_block_delta",
        delta=SimpleNamespace(type="text_delta", text=text),
    )


def test_auxiliary_anthropic_eof_before_message_stop_raises_empty_stream():
    from agent.anthropic_adapter import _stream_final_message
    from agent.errors import EmptyStreamError

    partial = SimpleNamespace(content=[SimpleNamespace(type="text", text="HALF")], stop_reason="end_turn")
    with pytest.raises(EmptyStreamError, match="message_stop"):
        _stream_final_message(
            lambda **kwargs: _stream_cm(partial, [_event("message_start"), _text_delta("HALF")]),
            {"model": "claude-test"}, "", None, None,
        )
