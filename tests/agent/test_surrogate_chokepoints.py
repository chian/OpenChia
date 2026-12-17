"""Lone-surrogate chokepoint regression tests.

One class of bug, many crash sites: a lone UTF-16 surrogate (U+D800–U+DFFF)
in model output or a request payload crashes whichever consumer encodes it
first — oneshot stdout (#80366), Telegram's utf16_len check (#55309), Signal
formatting (#55143), provider request bodies / tool descriptions (#50959),
and NIM responses that bypass the Ollama-era sanitize pass (#19819).

The fix is owned at chokepoints, not leaf sites:

* ``finalize_turn`` scrubs ``final_response`` once, where model text leaves
  the conversation loop (covers oneshot, gateway, API server, subagents).
* ``_sanitize_gateway_final_response`` scrubs at the gateway delivery
  boundary for chat surfaces (defense in depth for legacy/plugin paths).
* ``run_conversation`` walks the fully-built ``api_kwargs`` with
  ``_sanitize_structure_surrogates`` so tool descriptions and every other
  request-body leaf are json-encodable before any provider sees them.
"""


import json


from agent.message_sanitization import (
    _sanitize_structure_surrogates,
    _sanitize_surrogates,
)

LONE_HIGH = "\ud83d"  # unpaired high surrogate (half of an emoji pair)
LONE_LOW = "\udce7"  # the exact code point reported in #19819


# ---------------------------------------------------------------------------
# Chokepoint 3: outbound API request assembly (#50959)
# ---------------------------------------------------------------------------


def test_api_kwargs_walk_makes_tool_descriptions_json_safe():
    """A surrogate anywhere in the request body (tool descriptions included)
    must be scrubbed by one structure walk so json.dumps cannot fail."""
    api_kwargs = {
        "model": "test",
        "messages": [{"role": "user", "content": "hi"}],
        "tools": [
            {
                "type": "function",
                "function": {
                    "name": "session_search",
                    "description": f"±5 message window {LONE_HIGH} around the match",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "query": {"description": f"nested {LONE_LOW} leaf"},
                        },
                    },
                },
            }
        ],
        "extra_body": {"note": f"deep {LONE_HIGH}"},
    }

    assert _sanitize_structure_surrogates(api_kwargs) is True
    encoded = json.dumps(api_kwargs)  # would raise UnicodeEncodeError-class failure before
    assert "\\ud83d" not in encoded.lower()
    desc = api_kwargs["tools"][0]["function"]["description"]
    assert desc.startswith("±5 message window")
    assert "\ufffd" in desc
    # Second walk is a no-op on the now-clean payload.
    assert _sanitize_structure_surrogates(api_kwargs) is False


# ---------------------------------------------------------------------------
# Helper semantics shared by every chokepoint
# ---------------------------------------------------------------------------


def test_sanitize_surrogates_preserves_valid_astral_pairs():
    """Valid non-BMP text (proper emoji, CJK extension chars) is untouched."""
    text = "ok 😀 你好 𝕏"
    assert _sanitize_surrogates(text) == text
