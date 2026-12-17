"""A 400 for the model's own malformed tool-call JSON must not walk the fallback chain (#12770)."""

import pytest

from agent.error_classifier import FailoverReason, classify_api_error


class _Err(Exception):
    status_code = 400
    response = None

    def __init__(self, message, body=None):
        super().__init__(message)
        self.body = body or {"error": {"message": message, "type": "invalid_request_error"}}


@pytest.mark.parametrize("wording", ["invalid tool call arguments", "Invalid function_call arguments"])
def test_malformed_tool_args_400_is_terminal_without_fallback(wording):
    """Large session included: the bare-ish message must not read as context overflow either."""
    verdict = classify_api_error(_Err(f"Error code: 400 - {wording}"), provider="ollama",
                                 approx_tokens=90_000, context_length=128_000, num_messages=120)
    assert verdict.reason is FailoverReason.format_error
    assert (verdict.retryable, verdict.should_compress, verdict.should_fallback) == (False, False, False)

    # Unrelated request-shape 400s keep their fallback (another provider may accept the request).
    assert classify_api_error(_Err("Unsupported parameter: 'max_tokens'")).should_fallback is True
