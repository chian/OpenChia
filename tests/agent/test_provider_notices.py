"""A refusal of service returned as an ordinary reply is recognized as a notice.

2026-10-09: with the Argo monthly quota exhausted, every refiner call through the
shared pinned transport "succeeded" in about one second with Argo's
"ACCESS REVOKED … Monthly limit exceeded" notice as its text, and that text
became refiner input.
"""

from __future__ import annotations

import pytest

from agent.provider_notices import provider_notice

ARGO_NOTICE = (
    "\n\n⚠️ **IMPORTANT USAGE NOTICE FROM ARGO** ⚠️\n\n🚫 **ACCESS REVOKED** 🚫\n\nYour Argo usage limit has "
    "been exceeded. Reason: Monthly limit exceeded. Please contact your Directorate Operations Officer for "
    "assistance.\n\n ** END NOTICE FROM ARGO **"
)


def test_argo_notice_is_recognized() -> None:
    notice = provider_notice(ARGO_NOTICE)
    assert notice and "ACCESS REVOKED" in notice and "\n" not in notice


@pytest.mark.parametrize("text", [
    "The collection endpoint enforces a quota exceeded error when called too often.",  # one marker only
    "OK",
    "",
    None,
    ("Access revoked and monthly limit exceeded are discussed in this long design note. " * 100),  # too long
])
def test_ordinary_answers_are_not_notices(text) -> None:
    assert provider_notice(text) is None
