"""Streamed ``reasoning_details`` survive to the assembled response (replay continuity).

The non-streaming path always kept OpenRouter's ``reasoning_details`` (signatures,
encrypted blocks a provider needs back on the next turn); the streaming chunk loop
dropped them. Consecutive text/summary fragments merge into one logical entry,
encrypted entries stay discrete.
"""

from types import SimpleNamespace

from agent.reasoning_summaries import append_streamed_reasoning_detail


def test_fragments_merge_per_block_and_backfill_signature():
    acc = []
    append_streamed_reasoning_detail(acc, {"type": "reasoning.text", "text": "The user "})
    append_streamed_reasoning_detail(acc, SimpleNamespace(type="reasoning.text", text="wants X.", signature="sig1"))
    append_streamed_reasoning_detail(acc, {"type": "reasoning.encrypted", "data": "AAAA"})
    append_streamed_reasoning_detail(acc, {"type": "reasoning.encrypted", "data": "BBBB"})
    append_streamed_reasoning_detail(acc, {"type": "reasoning.summary", "summary": "s1 "})
    append_streamed_reasoning_detail(acc, {"type": "reasoning.summary", "summary": "s2"})
    assert [d["type"] for d in acc] == [
        "reasoning.text", "reasoning.encrypted", "reasoning.encrypted", "reasoning.summary"]
    assert acc[0] == {"type": "reasoning.text", "text": "The user wants X.", "signature": "sig1"}
    assert acc[3]["summary"] == "s1 s2"
