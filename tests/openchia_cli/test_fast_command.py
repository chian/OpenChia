"""Tests for the /fast CLI command and service-tier config handling."""

import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

def _import_cli():
    import openchia_cli.config as config_mod

    if not hasattr(config_mod, "save_env_value_secure"):
        config_mod.save_env_value_secure = lambda key, value: {
            "success": True,
            "stored_as": key,
            "validated": False,
        }

    import cli as cli_mod

    return cli_mod



class TestPriorityProcessingModels(unittest.TestCase):
    """Verify the expanded Priority Processing model registry."""

    def test_all_documented_models_supported(self):
        from openchia_cli.models import model_supports_fast_mode

        # All OpenAI flagship models support Priority Processing — including
        # future releases (gpt-5.5, 5.6...) via pattern matching.
        supported = [
            "gpt-5.5", "gpt-5.5-mini",
            "gpt-5.4", "gpt-5.4-mini", "gpt-5.2",
            "gpt-5.1", "gpt-5", "gpt-5-mini",
            "gpt-4.1", "gpt-4.1-mini", "gpt-4.1-nano",
            "gpt-4o", "gpt-4o-mini",
            "o1", "o1-mini", "o3", "o3-mini", "o4-mini",
        ]
        for model in supported:
            assert model_supports_fast_mode(model), f"{model} should support fast mode"

    def test_codex_models_excluded(self):
        """Codex models route through Responses API and don't accept service_tier."""
        from openchia_cli.models import model_supports_fast_mode

        for model in ["gpt-5-codex", "gpt-5.2-codex", "gpt-5.3-codex", "gpt-5.1-codex-max"]:
            assert not model_supports_fast_mode(model), f"{model} is codex — should not expose /fast"

    def test_grok_46_supports_priority_processing(self):
        from openchia_cli.models import (
            model_supports_fast_mode,
            resolve_fast_mode_overrides,
        )

        assert model_supports_fast_mode("grok-4.6") is True
        assert model_supports_fast_mode("x-ai/grok-4.6-latest") is True
        assert model_supports_fast_mode("grok-4.5") is False
        assert resolve_fast_mode_overrides("grok-4.6") == {"service_tier": "priority"}


class TestAnthropicFastMode(unittest.TestCase):
    """Verify Anthropic Fast Mode model support and override resolution."""

    def test_anthropic_opus_supported(self):
        from openchia_cli.models import model_supports_fast_mode

        # Per the live fast-mode docs: Opus 4.8, Opus 5 and Opus 5.5, Claude API only.
        # Native Anthropic format (hyphens)
        assert model_supports_fast_mode("claude-opus-4-8") is True
        # OpenRouter format (dots)
        assert model_supports_fast_mode("claude-opus-4.8") is True
        # With vendor prefix
        assert model_supports_fast_mode("anthropic/claude-opus-4-8") is True
        assert model_supports_fast_mode("anthropic/claude-opus-4.8") is True
        assert model_supports_fast_mode("claude-opus-5") is True
        assert model_supports_fast_mode("anthropic/claude-opus-5") is True
        assert model_supports_fast_mode("claude-opus-5-5") is True
        assert model_supports_fast_mode("claude-opus-5.5") is True
        assert model_supports_fast_mode("anthropic/claude-opus-5.5") is True
        # Dated snapshot ids resolve to their family
        assert model_supports_fast_mode("claude-opus-4-8-20260601") is True

    def test_anthropic_unsupported_models_excluded(self):
        """The speed=fast parameter is gated to Opus 4.8 / Opus 5 / Opus 5.5.

        Per https://platform.claude.com/docs/en/build-with-claude/fast-mode:
        Opus 4.6 LOST fast mode 2026-06-29 (the param is silently ignored —
        standard speed at standard billing — so a toggle would do nothing);
        Opus 4.7 hard-400s; Sonnet/Haiku never had it; dedicated ``…-fast``
        ids select fast inference via the model field, not the parameter.
        The list is exact: an Opus the docs do not name is unsupported.
        """
        from openchia_cli.models import model_supports_fast_mode

        assert model_supports_fast_mode("claude-sonnet-4-6") is False
        assert model_supports_fast_mode("claude-sonnet-4.6") is False
        assert model_supports_fast_mode("claude-haiku-4-5") is False
        assert model_supports_fast_mode("claude-opus-4-6") is False
        assert model_supports_fast_mode("claude-opus-4.6") is False
        assert model_supports_fast_mode("claude-opus-4-7") is False
        assert model_supports_fast_mode("claude-opus-4-8-fast") is False
        assert model_supports_fast_mode("anthropic/claude-opus-4.8-fast") is False
        assert model_supports_fast_mode("anthropic/claude-opus-5-fast") is False
        assert model_supports_fast_mode("claude-opus-5-6") is False
        assert model_supports_fast_mode("claude-fable-5") is False
        assert model_supports_fast_mode("anthropic/claude-sonnet-4.6") is False
        assert model_supports_fast_mode("anthropic/claude-opus-4-7") is False



class TestAnthropicFastModeAdapter(unittest.TestCase):
    """Verify build_anthropic_kwargs handles fast_mode parameter."""

    def test_fast_mode_adds_speed_and_beta(self):
        from agent.anthropic_adapter import build_anthropic_kwargs, _FAST_MODE_BETA

        kwargs = build_anthropic_kwargs(
            model="claude-opus-4-8",
            messages=[{"role": "user", "content": [{"type": "text", "text": "hi"}]}],
            tools=None,
            max_tokens=None,
            reasoning_config=None,
            fast_mode=True,
        )
        assert kwargs.get("extra_body", {}).get("speed") == "fast"
        assert "speed" not in kwargs
        assert "extra_headers" in kwargs
        assert _FAST_MODE_BETA in kwargs["extra_headers"].get("anthropic-beta", "")

    def test_fast_mode_on_opus_5_5_and_not_on_unlisted_opus(self):
        from agent.anthropic_adapter import build_anthropic_kwargs

        def _speed(model):
            return build_anthropic_kwargs(
                model=model, messages=[{"role": "user", "content": [{"type": "text", "text": "hi"}]}],
                tools=None, max_tokens=None, reasoning_config=None, fast_mode=True,
            ).get("extra_body", {}).get("speed")

        assert _speed("claude-opus-5-5") == "fast"
        assert _speed("claude-opus-5") == "fast"
        # An Opus the docs don't list answers ``speed`` with an error: never send it.
        assert _speed("claude-opus-5-6") is None

    def test_fast_mode_off_no_speed(self):
        from agent.anthropic_adapter import build_anthropic_kwargs

        kwargs = build_anthropic_kwargs(
            model="claude-opus-4-8",
            messages=[{"role": "user", "content": [{"type": "text", "text": "hi"}]}],
            tools=None,
            max_tokens=None,
            reasoning_config=None,
            fast_mode=False,
        )
        assert kwargs.get("extra_body", {}).get("speed") is None
        assert "speed" not in kwargs
        assert "extra_headers" not in kwargs

    def test_fast_mode_skipped_for_third_party_endpoint(self):
        from agent.anthropic_adapter import build_anthropic_kwargs

        kwargs = build_anthropic_kwargs(
            model="claude-opus-4-8",
            messages=[{"role": "user", "content": [{"type": "text", "text": "hi"}]}],
            tools=None,
            max_tokens=None,
            reasoning_config=None,
            fast_mode=True,
            base_url="https://api.minimax.io/anthropic/v1",
        )
        # Third-party endpoints should NOT get speed or fast-mode beta
        assert kwargs.get("extra_body", {}).get("speed") is None
        assert "speed" not in kwargs
        assert "extra_headers" not in kwargs
