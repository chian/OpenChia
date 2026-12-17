"""Uppercase wire finish reasons (STOP / MAX_TOKENS from Gemini-fronting
OpenAI-compatible gateways) must fold to the lowercase OpenAI contract at both
wire-intake choke points — the chat_completions transport and the streaming
chunk loop — so stop handling and length recovery see the values they compare
against.
"""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from agent.message_sanitization import normalize_finish_reason
from agent.transports.chat_completions import ChatCompletionsTransport


@pytest.mark.parametrize(
    "raw,expected",
    [
        ("STOP", "stop"),
        ("MAX_TOKENS", "length"),
        ("Tool_Calls", "tool_calls"),
        ("end", "stop"),
        ("function_call", "tool_calls"),
        ("content_filter", "content_filter"),  # contract values pass through byte-identical
    ],
)
def test_normalize_finish_reason_folds_to_contract(raw, expected):
    assert normalize_finish_reason(raw) == expected


@pytest.mark.parametrize("raw", [None, "", 24])
def test_normalize_finish_reason_passes_falsy_and_non_string_unchanged(raw):
    # Callers keep their ``or "stop"`` defaults; Poolside int reasons are untouched.
    assert normalize_finish_reason(raw) is raw


def _fake_response(finish_reason):
    msg = SimpleNamespace(content="hello", tool_calls=None, refusal=None)
    choice = SimpleNamespace(finish_reason=finish_reason, message=msg)
    return SimpleNamespace(choices=[choice], usage=None, model="gemini-3-pro")


@pytest.mark.parametrize("raw,expected", [("STOP", "stop"), ("MAX_TOKENS", "length"), (24, "24"), (None, "stop")])
def test_transport_normalize_response_folds_finish_reason(raw, expected):
    assert ChatCompletionsTransport().normalize_response(_fake_response(raw)).finish_reason == expected
