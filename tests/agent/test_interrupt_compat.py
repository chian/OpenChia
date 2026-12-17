"""Compatibility contract for explicit hard-stop producers."""

from __future__ import annotations

from unittest.mock import MagicMock

from agent.interrupt_compat import request_hard_interrupt


class _ModernAgent:
    def __init__(self) -> None:
        self.calls: list[tuple[str, str | None, str | None]] = []

    def hard_interrupt(
        self,
        message: str | None = None,
        *,
        tool_reason: str | None = None,
    ) -> None:
        self.calls.append(("hard", message, tool_reason))

    def interrupt(self, message: str | None = None) -> None:
        self.calls.append(("soft", message, None))


class _LegacyAgent:
    def __init__(self) -> None:
        self.calls: list[tuple[str, str | None]] = []

    def interrupt(self, message: str | None = None) -> None:
        self.calls.append(("legacy", message))


def test_explicit_producer_prefers_feature_detected_hard_interrupt() -> None:
    agent = _ModernAgent()

    assert request_hard_interrupt(agent, "stop now") is True

    assert agent.calls == [("hard", "stop now", None)]


def test_safe_tool_reason_only_reaches_supporting_modern_agent() -> None:
    modern = _ModernAgent()
    legacy = _LegacyAgent()

    assert request_hard_interrupt(
        modern, "private diagnostic", tool_reason="fixed category"
    )
    assert request_hard_interrupt(
        legacy, "private diagnostic", tool_reason="fixed category"
    )

    assert modern.calls == [("hard", "private diagnostic", "fixed category")]
    assert legacy.calls == [("legacy", "private diagnostic")]


def test_explicit_producer_falls_back_to_old_interrupt_signature() -> None:
    agent = _LegacyAgent()

    assert request_hard_interrupt(agent, "stop now") is True

    assert agent.calls == [("legacy", "stop now")]


def test_explicit_producer_reports_unsupported_agent() -> None:
    assert request_hard_interrupt(object(), "stop now") is False


def test_dynamic_proxy_does_not_fabricate_hard_interrupt_support() -> None:
    agent = MagicMock()

    assert request_hard_interrupt(agent, "stop now") is True

    agent.interrupt.assert_called_once_with("stop now")
    agent.hard_interrupt.assert_not_called()
