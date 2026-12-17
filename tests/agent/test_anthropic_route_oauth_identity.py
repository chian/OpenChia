"""A ``key_cmd`` Claude Code OAuth token keeps its OAuth identity on native api.anthropic.com routes (#114967).

A named custom provider pointed at ``api.anthropic.com`` with ``api_mode: anthropic_messages`` and a
``key_cmd`` callable used to be built with ``is_oauth=False`` / string-only OAuth detection, so the
request carried a bare Bearer without the Claude Code identity and Anthropic answered
``429 rate_limit_error: Error``. Third-party Anthropic-protocol hosts must stay non-OAuth.
"""

from __future__ import annotations


from agent.anthropic_credentials import anthropic_route_is_oauth

OAUTH = "sk-ant-oat01-keycmd-token"
CONSOLE = "sk-ant-api03-console-key"


def test_route_identity_requires_native_host_and_oauth_shape():
    calls = []

    def key_cmd():
        calls.append(1)
        return OAUTH

    assert anthropic_route_is_oauth("https://api.anthropic.com", key_cmd) is True
    assert anthropic_route_is_oauth("https://api.anthropic.com/v1", OAUTH) is True
    assert anthropic_route_is_oauth("", OAUTH) is True  # empty = native default route
    # provider=anthropic behind a proxy keeps today's behaviour (identity travels with the provider).
    assert anthropic_route_is_oauth("https://proxy.example.com", OAUTH, provider="anthropic") is True
    # Third-party hosts and Console keys never qualify; a callable that cannot mint is non-OAuth.
    assert anthropic_route_is_oauth("https://api.minimax.io/anthropic", key_cmd) is False
    assert anthropic_route_is_oauth("https://api.anthropic.com", CONSOLE) is False
    assert anthropic_route_is_oauth("https://notapi.anthropic.com.evil.example", key_cmd) is False
    assert anthropic_route_is_oauth("https://api.anthropic.com", lambda: (_ for _ in ()).throw(RuntimeError("no token"))) is False
    assert len(calls) == 1  # the third-party route never materialised the callable
