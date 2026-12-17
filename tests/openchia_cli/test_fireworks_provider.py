"""Focused tests for Fireworks AI first-class provider wiring.

These tests pin the wiring that makes Fireworks a real provider — alias
resolution through both CLI resolvers, config/doctor/overlay registration,
and credential/base-URL resolution — without
any live network calls.
"""

from __future__ import annotations

import sys
import types

import pytest

if "dotenv" not in sys.modules:
    fake_dotenv = types.ModuleType("dotenv")
    fake_dotenv.load_dotenv = lambda *args, **kwargs: None
    sys.modules["dotenv"] = fake_dotenv

from openchia_cli.auth import resolve_api_key_provider_credentials
from openchia_cli.models import normalize_provider


@pytest.fixture(autouse=True)
def _clear_provider_env(monkeypatch):
    for key in ("FIREWORKS_API_KEY", "FIREWORKS_BASE_URL"):
        monkeypatch.delenv(key, raising=False)


class TestFireworksAliases:
    """Both CLI resolvers must map the aliases — the plugin's aliases= tuple is
    NOT consulted by these static maps, so they need explicit coverage."""

    @pytest.mark.parametrize("alias", ["fireworks", "fireworks-ai", "fw", "FW", " Fireworks-AI "])
    def test_models_normalize_provider(self, alias):
        assert normalize_provider(alias) == "fireworks"

    @pytest.mark.parametrize("alias", ["fireworks", "fireworks-ai", "fw"])
    def test_providers_normalize_provider(self, alias):
        from openchia_cli.providers import normalize_provider as normalize_in_providers

        assert normalize_in_providers(alias) == "fireworks"


class TestFireworksConfigRegistry:
    def test_optional_env_vars_include_fireworks(self):
        from openchia_cli.config import OPTIONAL_ENV_VARS

        assert "FIREWORKS_API_KEY" in OPTIONAL_ENV_VARS
        assert OPTIONAL_ENV_VARS["FIREWORKS_API_KEY"]["category"] == "provider"
        assert OPTIONAL_ENV_VARS["FIREWORKS_API_KEY"]["password"] is True

        assert "FIREWORKS_BASE_URL" not in OPTIONAL_ENV_VARS


class TestFireworksCredentials:
    def test_resolves_default_base_url(self, monkeypatch):
        monkeypatch.setenv("FIREWORKS_API_KEY", "fw_test_key")
        creds = resolve_api_key_provider_credentials("fireworks")
        assert creds["api_key"] == "fw_test_key"
        assert creds["base_url"] == "https://api.fireworks.ai/inference/v1"


class TestFireworksModelMetadata:
    def test_url_infers_fireworks(self):
        from agent.model_metadata import _infer_provider_from_url

        assert _infer_provider_from_url("https://api.fireworks.ai/inference/v1") == "fireworks"
