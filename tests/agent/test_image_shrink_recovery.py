"""The error classifier's image-too-large signal.

A 400 such as Anthropic's "image exceeds 5 MB maximum" (and the other providers' byte
and patch-budget rejections below) gets FailoverReason.image_too_large, not
context_overflow, so the request can be retried with smaller images.
"""

from __future__ import annotations

from agent.error_classifier import FailoverReason, classify_api_error


class _FakeApiError(Exception):
    """Stand-in for an openai.BadRequestError with status_code + body."""

    def __init__(self, status_code: int, message: str, body: dict | None = None):
        super().__init__(message)
        self.status_code = status_code
        self.body = body or {"error": {"message": message}}
        self.response = None  # required by some code paths


# ─── Classifier ──────────────────────────────────────────────────────────────


class TestImageTooLargeClassification:
    def test_anthropic_400_image_exceeds_message(self):
        """Anthropic's exact wording must classify as image_too_large, not context."""
        err = _FakeApiError(
            status_code=400,
            message=(
                "messages.0.content.1.image.source.base64: image exceeds 5 MB "
                "maximum: 12966600 bytes > 5242880 bytes"
            ),
        )
        result = classify_api_error(err, provider="anthropic", model="claude-sonnet-4-6")
        assert result.reason == FailoverReason.image_too_large
        assert result.retryable is True

    def test_minimax_400_media_exceeds_message(self):
        """A vendor that rejects an oversized image without the word "image".

        MiniMax's Anthropic-compatible endpoint returns this for a native
        image part over its 10 MB ceiling.  It used to fall through to
        _REQUEST_VALIDATION_PATTERNS and classify as format_error /
        non-retryable, which skipped shrink recovery and left the oversized
        part baked into replayed history — every later turn re-sent the same
        bytes and failed identically (#76039).
        """
        err = _FakeApiError(
            status_code=400,
            message="media exceeds size limit: max 10485760 bytes (2013)",
            body={
                "type": "error",
                "error": {
                    "type": "invalid_request_error",
                    "message": "media exceeds size limit: max 10485760 bytes (2013)",
                },
            },
        )
        result = classify_api_error(err, provider="minimax", model="MiniMax-M3")
        assert result.reason == FailoverReason.image_too_large
        assert result.retryable is True

    def test_codex_400_patch_budget_message(self):
        """OpenAI Codex Responses rejects a high-resolution image on its
        30000-tile-patch ceiling with wording that contains none of the
        image-size vocabulary ("requires N patches after processing,
        exceeding the limit").  It used to fall through to format_error /
        non-retryable, so the shrink recovery was bypassed and the session
        kept failing (or failover re-sent the same invalid image) (#106337).
        """
        err = _FakeApiError(
            status_code=400,
            message=(
                "The image you provided requires 33174 patches after processing, "
                "exceeding the limit of 30000. Please resize the image and try again."
            ),
        )
        result = classify_api_error(err, provider="openai-codex", model="gpt-5.6-sol")
        assert result.reason == FailoverReason.image_too_large
        assert result.retryable is True

    def test_unrelated_400_still_not_image_too_large(self):
        """The new "media" patterns must not widen into ordinary 400s."""
        err = _FakeApiError(
            status_code=400,
            message="messages: unexpected role \"tool\" at index 3",
        )
        result = classify_api_error(err, provider="minimax", model="MiniMax-M3")
        assert result.reason != FailoverReason.image_too_large

    _NIM_400 = "Please make sure your payload is below 26214400 bytes in size. For larger payloads, please use the Assets API."
    _DASHSCOPE_400 = (
        "String value length (28049408) exceeds the maximum allowed (28000000, from "
        "`StreamReadConstraints.getMaxStringLength()`)"
    )

    @staticmethod
    def _pydantic_400(loc, url):
        """Real ``openai.BadRequestError`` shape: ``str(err)`` is ``Error code: 400 - <body JSON>``."""
        import json

        body = {"detail": [{"type": "string_type", "loc": loc, "msg": "Input should be a valid string",
                            "input": [{"type": "text", "text": "what is this"},
                                      {"type": "image_url", "image_url": {"url": url}}]}]}
        return _FakeApiError(400, "Error code: 400 - " + json.dumps(body), body)

    def test_oversize_rejections_reported_as_400_shrink(self):
        """Byte caps enforced with a 400 instead of a 413 must reach the shrink recovery (#112473):
        NVIDIA NIM (whole payload), Alibaba DashScope (Jackson string cap) and Nebius Token Factory,
        which names no size at all and reports the per-image cap through the pydantic ``string_type``
        detail on ``messages.N.content`` whose rejected input carries the large inline image. Controls:
        the same pydantic shape on a tool-scoped loc or with a small image keeps the multimodal
        tool-content verdict, and an ordinary validation 400 stays format_error."""
        big = "data:image/png;base64," + "A" * (11 * 1024 * 1024)
        small = "data:image/png;base64," + "A" * (64 * 1024)
        oversize = [
            _FakeApiError(400, self._NIM_400, {"error": {"message": self._NIM_400, "code": "invalid_image_format"}}),
            _FakeApiError(400, self._DASHSCOPE_400),
            self._pydantic_400(["body", "messages", 0, "content", "str"], big),
        ]
        for err in oversize:
            result = classify_api_error(err, provider="custom", model="x")
            assert result.reason == FailoverReason.image_too_large, str(err)[:120]
            assert result.retryable is True

        controls = {
            FailoverReason.multimodal_tool_content_unsupported: [
                self._pydantic_400(["body", "messages", 3, "tool", "content", "str"], big),
                self._pydantic_400(["body", "messages", 0, "content", "str"], small),
            ],
            FailoverReason.format_error: [_FakeApiError(400, "Unsupported parameter: 'max_tokens' is not supported with this model.")],
        }
        for expected, errs in controls.items():
            for err in errs:
                assert classify_api_error(err, provider="custom", model="x").reason == expected, str(err)[:120]
