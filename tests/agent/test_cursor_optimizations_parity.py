"""Byte-parity checks for the per-iteration cursor optimizations.

Drives the pure functions directly (no AIAgent):
  1. sanitize_tool_call_arguments (with/without cursor)
  2. estimate_messages_tokens_rough (memoized) vs a reference reimplementation
  3. _flush_messages_to_session_db bounded scan — simulated via a stub agent
"""
import copy
import json
import random

# Local RNG: never reseed the global one (it would leak into other tests in the worker).
_rng = random.Random(1234)

UNI = "日本語テキスト🎉 café Ω ≈ 中文字符串"


def build_history(n):
    """Synthetic conversation: user/assistant/tool cycles, malformed args, unicode."""
    msgs = []
    i = 0
    while len(msgs) < n:
        msgs.append({"role": "user", "content": f"question {i} {UNI} " + "x" * _rng.randint(10, 400)})
        if i % 3 == 0:
            args = json.dumps({"q": f"val {i}", "u": UNI, "n": i})
            if i % 9 == 0:
                args = '{"broken": tru'  # malformed
            elif i % 6 == 0:
                args = ""  # empty
            msgs.append({
                "role": "assistant", "content": "",
                "tool_calls": [{"id": f"call_{i}", "type": "function",
                                "function": {"name": "web_search", "arguments": args}}],
            })
            msgs.append({"role": "tool", "tool_call_id": f"call_{i}",
                         "name": "web_search", "content": f"result {i} {UNI}"})
        else:
            msgs.append({"role": "assistant", "content": f"answer {i} " + "y" * _rng.randint(10, 600),
                         "reasoning_content": f"thinking {i}"})
        if i % 7 == 0 and msgs:
            msgs[-1]["content"] = [{"type": "text", "text": f"part {i}"},
                                   {"type": "image_url", "image_url": {"url": "data:image/png;base64,AAAA"}}]
        i += 1
    return msgs[:n]


# ---------- reference (pre-optimization) implementations ----------

from agent.model_metadata import (
    estimate_messages_tokens_rough,
    _estimate_message_tokens_without_images,
    _count_image_tokens,
    _MSG_TOKENS_CACHE,
)


def estimate_messages_tokens_rough_OLD(messages):
    _IMAGE_TOKEN_COST = 1500
    text_tokens = 0
    image_tokens = 0
    for msg in messages:
        text_tokens += _estimate_message_tokens_without_images(msg)
        image_tokens += _count_image_tokens(msg, _IMAGE_TOKEN_COST)
    return text_tokens + image_tokens


def simulate_compression(msgs):
    """Rewrite the middle of the history with fresh dict copies + a summary."""
    head, mid, tail = msgs[:2], msgs[2:-6], msgs[-6:]
    summary = {"role": "user", "content": "SUMMARY OF DROPPED CONTEXT " + UNI}
    new = [dict(m) if isinstance(m, dict) else m for m in head]
    new.append(summary)
    new.extend(dict(m) if isinstance(m, dict) else m for m in tail)
    msgs[:] = new


def test_parity_token_memo():
    print("=== parity: estimate_messages_tokens_rough memo ===")
    for n in (50, 200, 500):
        msgs = build_history(n)
        _MSG_TOKENS_CACHE.clear()
        for iteration in range(3):
            # simulate api_messages copies each iteration (shallow copies)
            api = [m.copy() for m in msgs]
            old = estimate_messages_tokens_rough_OLD(api)
            new = estimate_messages_tokens_rough(api)
            assert old == new, (n, iteration, old, new)
            msgs.append({"role": "user", "content": f"followup {iteration} {UNI}"})
            if iteration == 1:
                simulate_compression(msgs)
        # mutate a string in place-ish: replace content of an existing dict
        msgs[0]["content"] = "EDITED " + UNI
        api = [m.copy() for m in msgs]
        assert estimate_messages_tokens_rough_OLD(api) == estimate_messages_tokens_rough(api)
        # odd types fall through the memo
        weird = [{"role": "user", "content": {"_multimodal": True, "text_summary": "s"}},
                 {"role": "user", "content": None}, "not-a-dict",
                 {"role": "tool", "content": [{"type": "text", "text": UNI}, "raw"], "meta": (1, 2)}]
        assert estimate_messages_tokens_rough_OLD(weird) == estimate_messages_tokens_rough(weird)
        print(f"  n={n}: OK (equal across 3 iterations + compression + in-place edit + odd types)")
