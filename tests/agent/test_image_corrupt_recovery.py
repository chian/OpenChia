"""Tests for reactive recovery when a provider rejects an image as corrupt.

Covers issue #69078: xAI returns a 400 with "...Invalid PNG image." when a
re-serialized image part in replayed history becomes undecodable. None of
the existing image-error pattern lists matched that wording, so the turn
aborted as non-retryable and the session was permanently bricked (no
further image-bearing turn could ever succeed).

The fix is deliberately narrow (see review history below): only a
recognized corruption wording routes to strip-and-retry.

  1. agent/error_classifier.py: xAI's "Invalid PNG image." wording
     classifies as FailoverReason.image_corrupt — a new reason distinct
     from image_too_large, because shrinking corrupt bytes can't fix them.
     It must NOT be routed to the shrink path, and it takes precedence
     over image_too_large when a message trips both pattern lists.
  2. agent/conversation_loop.py: the image_corrupt branch strips image
     parts via the existing _strip_images_from_messages helper and
     retries once.

An earlier revision of this fix also shipped a generic fallback — "any
non-retryable 400 with image parts present strips and retries" — without
requiring a recognized wording. Review (Sol xhigh) correctly flagged this
as too destructive: unrelated non-retryable 400s (bad tool schema,
unsupported parameter, billing, content policy) that merely happen to
carry image parts would also get their vision history silently erased and
retried, degrading sessions that were never bricked in the first place.
That branch was reverted; only the classifier-routed image_corrupt path
remains. Future provider wordings get added to _IMAGE_CORRUPT_PATTERNS
(a known-string addition) rather than reintroducing a blanket net.

No TurnRetryState guard is needed for the surviving branch: retrying only
happens when _strip_images_from_messages actually removed something, and
it removes every image_url/image/input_image part from the request in one
pass. A second image_corrupt hit on the retried (now text-only) request
finds nothing left to strip, so the branch reports no progress and falls
through to the normal error path — no separate one-shot flag required.
"""

from __future__ import annotations

import copy

from agent.error_classifier import FailoverReason, classify_api_error
from agent.message_sanitization import _strip_images_from_messages

class _FakeApiError(Exception):
    """Stand-in for an openai.BadRequestError with status_code + body."""

    def __init__(self, status_code: int, message: str, body: dict | None = None):
        super().__init__(message)
        self.status_code = status_code
        self.body = body or {"error": {"message": message}}
        self.response = None

# ─── Classifier: xAI corrupt-image wording ───────────────────────────────────

class TestImageCorruptClassification:
    def test_xai_invalid_png_image_classifies_as_image_corrupt(self):
        err = _FakeApiError(
            status_code=400,
            message='{"code":"invalid-argument","error":"Request contains an '
                     'invalid argument: Invalid PNG image."}',
        )
        result = classify_api_error(err, provider="xai", model="grok-5")
        assert result.reason == FailoverReason.image_corrupt
        assert result.retryable is True

    def test_xai_invalid_jpeg_image_classifies_as_image_corrupt(self):
        err = _FakeApiError(status_code=400, message="Invalid JPEG image.")
        result = classify_api_error(err, provider="xai", model="grok-5")
        assert result.reason == FailoverReason.image_corrupt

    def test_xai_unaligned_truncation_wording_classifies_as_image_corrupt(self):
        """xAI's second wire wording for the same corruption class — fires
        on unaligned base64 truncation instead of aligned (which returns
        "Invalid PNG image." instead). Same root cause, same recovery."""
        err = _FakeApiError(
            status_code=400,
            message='{"code":"invalid-argument","error":"The base64 string '
                     'of provided image cannot be decoded."}',
        )
        result = classify_api_error(err, provider="xai", model="grok-5")
        assert result.reason == FailoverReason.image_corrupt
        assert result.retryable is True

    def test_xai_downloaded_response_wording_classifies_as_image_corrupt(self):
        """xAI's third wire wording for the same corruption class — fires on
        the URL-image path, where the provider downloads the image itself
        and rejects the fetched bytes. Exercises the 400-status route
        (_classify_400)."""
        err = _FakeApiError(
            status_code=400,
            message='{"code":"invalid-argument","error":"code: \'Client '
                    'specified an invalid argument\', message: \\"Downloaded '
                    'response does not contain a valid JPG, PNG, WebP, or '
                    'ICO image.\\""}',
        )
        result = classify_api_error(err, provider="xai", model="grok-5")
        assert result.reason == FailoverReason.image_corrupt
        assert result.retryable is True

    def test_downloaded_response_wording_message_only_path(self):
        """Same downloaded-response wording with no status_code must still
        classify via the message-pattern route (_classify_by_message)."""
        err = Exception(
            "Downloaded response does not contain a valid JPG, PNG, WebP, "
            "or ICO image."
        )
        result = classify_api_error(err, provider="xai", model="grok-5")
        assert result.reason == FailoverReason.image_corrupt
        assert result.retryable is True

    def test_downloaded_response_non_image_wording_is_not_image_corrupt(self):
        """Negative guard on the downloaded-response pattern: a 400 whose
        message shares the "Downloaded response does not contain a valid"
        head but names a NON-image payload must not be swept into
        image_corrupt — it stays on the existing unrelated-400 route
        (format_error). This is why the pattern is the full reported
        wording rather than a broader fragment of it."""
        err = _FakeApiError(
            status_code=400,
            message="Downloaded response does not contain a valid "
                    "certificate chain.",
        )
        result = classify_api_error(err, provider="xai", model="grok-5")
        assert result.reason != FailoverReason.image_corrupt
        assert result.reason == FailoverReason.format_error
        assert result.retryable is False

    def test_does_not_route_to_shrink_path(self):
        """image_corrupt must be a distinct reason from image_too_large —
        the retry loop only enters the shrink branch on an exact match, so
        this alone proves corrupt images skip the (useless) shrink attempt."""
        err = _FakeApiError(status_code=400, message="Invalid PNG image.")
        result = classify_api_error(err, provider="xai", model="grok-5")
        assert result.reason != FailoverReason.image_too_large

    def test_no_status_code_message_only_path(self):
        err = Exception("Invalid PNG image.")
        result = classify_api_error(err, provider="xai", model="grok-5")
        assert result.reason == FailoverReason.image_corrupt

    def test_unrelated_400_still_falls_through_to_format_error(self):
        """A non-retryable 400 with NO image-shaped wording at all must
        remain format_error — this is exactly the class of error the
        (reverted) generic fallback would have wrongly treated as
        image-related as long as the request happened to carry an image."""
        err = _FakeApiError(status_code=400, message="unsupported parameter: foo")
        result = classify_api_error(err, provider="xai", model="grok-5")
        assert result.reason == FailoverReason.format_error
        assert result.retryable is False

    def test_compound_message_prefers_corrupt_over_too_large(self):
        """P3 (Sol xhigh): a body matching BOTH corruption and too-large
        wording must classify as image_corrupt, not image_too_large — the
        classifier checks _IMAGE_CORRUPT_PATTERNS first specifically so a
        provider that mentions size alongside corruption still routes to
        strip (shrink cannot repair corrupt bytes) rather than shrink."""
        err = _FakeApiError(
            status_code=400,
            message="Invalid PNG image. Note: image exceeds 8000 pixels.",
        )
        result = classify_api_error(err, provider="xai", model="grok-5")
        assert result.reason == FailoverReason.image_corrupt
        assert result.reason != FailoverReason.image_too_large

# ─── Strip helper (reused, not reimplemented) ────────────────────────────────


# ─── History isolation: strip only the per-call payload copy (#69104) ────────

