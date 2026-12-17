"""An upstream account ban relayed as HTTP 200 + an SSE ``error`` event is permanent.

OpenRouter relays OpenAI's "this user has been blocked for a previous policy violation"
inside a 200 stream; the SDK raises a status-less ``APIError``. Classified ``unknown`` it
was retried ``api_max_retries`` times and the user was told the provider "looks temporarily
unavailable" — advice that can never work for a banned account.
"""
import httpx
import openai
import pytest

from agent.error_classifier import FailoverReason, classify_api_error

BAN = (
    "Policy Violation: this user has been blocked for a previous policy violation. "
    "Learn more: https://platform.openai.com/docs/guides/safety-best-practices"
)


@pytest.mark.parametrize("status", [None, 403])
def test_account_ban_is_a_permanent_policy_block_not_transient_or_auth(status):
    request = httpx.Request("POST", "https://openrouter.ai/api/v1/chat/completions")
    if status is None:  # what openai/_streaming.py raises for a 200 stream carrying {"error": ...}
        err = openai.APIError(BAN, request, body={"message": BAN, "code": 403})
    else:
        err = openai.PermissionDeniedError(
            BAN, response=httpx.Response(status, request=request), body={"error": {"message": BAN}}
        )
    result = classify_api_error(err, provider="openrouter", model="openai/gpt-4.1-nano")
    assert result.reason == FailoverReason.provider_policy_blocked
    assert result.retryable is False
    assert result.should_fallback is True
    # Every key on a banned account is banned: rotating the pool only burns credentials.
    assert result.should_rotate_credential is False
