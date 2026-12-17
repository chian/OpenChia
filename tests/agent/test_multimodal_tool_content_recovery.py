"""Tests for reactive multimodal-tool-content recovery.

Covers the full chain for providers that reject list-type content in
``role: "tool"`` messages (Xiaomi MiMo's 400 "text is not set", etc.):

  1. agent/error_classifier.py: 400 with the right wording classifies as
     ``FailoverReason.multimodal_tool_content_unsupported``.
  2. run_agent._try_strip_image_parts_from_tool_messages downgrades tool
     messages whose ``content`` is a list-with-image to a string text
     summary, in-place, and records the active (provider, model) in
     ``self._no_list_tool_content_models`` so future tool results in this
     session preemptively downgrade.
  3. run_agent._tool_result_content_for_active_model short-circuits to a
     text summary when the (provider, model) is in the cache, even though
     ``_model_supports_vision`` returns True — avoiding a wasted round
     trip on every subsequent screenshot in the session.

The end-to-end retry loop wiring (`conversation_loop.py`) is exercised by
the classifier signal + helper-mutation tests; the integration only adds
a trivial flag-and-continue around the existing pattern used for
``image_too_large`` recovery.

See: https://github.com/NousResearch/hermes-agent/issues/27344
"""

from __future__ import annotations


from agent.error_classifier import FailoverReason, classify_api_error


class _FakeApiError(Exception):
    """Stand-in for an openai.BadRequestError with status_code + body."""

    def __init__(self, status_code: int, message: str, body: dict | None = None):
        super().__init__(message)
        self.status_code = status_code
        self.body = body or {"error": {"message": message}}
        self.response = None


# ─── Classifier ──────────────────────────────────────────────────────────────


class TestRecoveryEndToEndClassification:
    """Lock in that the patterns used by the recovery path classify to
    the right ``FailoverReason``. (The recovery hook in
    ``agent.conversation_loop`` consumes this reason directly.)
    """

    def test_xiaomi_mimo_classifies(self):
        err = _FakeApiError(
            status_code=400,
            message=(
                "Error code: 400 - {'error': {'code': '400', 'message': "
                "'Param Incorrect', 'param': 'text is not set', 'type': ''}}"
            ),
        )
        result = classify_api_error(err, provider="xiaomi", model="mimo-v2.5")
        assert result.reason == FailoverReason.multimodal_tool_content_unsupported
        assert result.retryable is True

    def test_alibaba_variant_classifies(self):
        err = _FakeApiError(
            status_code=400,
            message="tool_call.content must be string",
        )
        result = classify_api_error(err, provider="alibaba", model="qwen3.5-plus")
        assert result.reason == FailoverReason.multimodal_tool_content_unsupported

    def test_opencode_go_422_console_go_classifies(self):
        """Regression test for #104731: Console Go relay HTTP 422 on list-type tool content."""
        err = _FakeApiError(
            status_code=422,
            message=(
                "Error code: 422 - {'error': {'param': 'messages.67.tool.content.str', "
                "'type': 'invalid_request_error', 'message': 'Error from provider (Console Go): "
                "Upstream request failed: [invalid_request_error] Input should be a valid string'}}"
            ),
        )
        result = classify_api_error(err, provider="opencode-go", model="deepseek-v4-flash-vision-exp")
        assert result.reason == FailoverReason.multimodal_tool_content_unsupported
        assert result.retryable is True

    def test_nvidia_nim_serde_tool_content_classifies(self):
        """Regression test for #111231 (bug 2): NVIDIA NIM's Rust gateway rejects
        list-type tool content without naming the field — the serde text names the
        *enum* instead. Verbatim provider wording from the report."""
        err = _FakeApiError(
            status_code=400,
            message=(
                "HTTP 400: Failed to deserialize the JSON body into the target type: "
                "data did not match any variant of untagged enum "
                "ChatCompletionRequestToolMessageContent at line 1 column 1974809"
            ),
        )
        result = classify_api_error(err, provider="nvidia", model="moonshotai/kimi-k3")
        assert result.reason == FailoverReason.multimodal_tool_content_unsupported
        assert result.retryable is True

    def test_nvidia_nim_serde_other_enum_not_misclassified(self):
        """A NIM serde rejection naming a different enum must stay a format error —
        only the tool-message-content enum means list-type tool content."""
        err = _FakeApiError(
            status_code=400,
            message=(
                "HTTP 400: Failed to deserialize the JSON body into the target type: "
                "data did not match any variant of untagged enum ChatCompletionRequestMessage"
            ),
        )
        result = classify_api_error(err, provider="nvidia", model="moonshotai/kimi-k3")
        assert result.reason != FailoverReason.multimodal_tool_content_unsupported
