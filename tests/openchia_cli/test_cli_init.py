"""Tests for OpenChiaCLIBase initialization -- catches configuration bugs
that only manifest at runtime (not in mocked unit tests)."""


class TestRootLevelProviderOverride:
    """Root-level provider/base_url in config.yaml must NOT override model.provider."""


    def test_normalize_root_model_keys_moves_to_model(self):
        """_normalize_root_model_keys migrates root keys into model section."""
        from openchia_cli.config import _normalize_root_model_keys

        config = {
            "provider": "opencode-go",
            "base_url": "https://example.com/v1",
            "model": {
                "default": "some-model",
            },
        }
        result = _normalize_root_model_keys(config)
        # Root keys removed
        assert "provider" not in result
        assert "base_url" not in result
        # Migrated into model section
        assert result["model"]["provider"] == "opencode-go"
        assert result["model"]["base_url"] == "https://example.com/v1"

    def test_normalize_root_model_keys_does_not_override_existing(self):
        """Existing model.provider is never overridden by root-level key."""
        from openchia_cli.config import _normalize_root_model_keys

        config = {
            "provider": "stale-provider",
            "model": {
                "default": "some-model",
                "provider": "correct-provider",
            },
        }
        result = _normalize_root_model_keys(config)
        assert result["model"]["provider"] == "correct-provider"
        assert "provider" not in result  # root key still cleaned up


    # --- model-id alias canonicalization (issue #34500) -------------------
    # ``model.name`` / ``model.model`` must canonicalize to ``model.default``
    # so the runtime resolver (and ~14 other readers) never sends an empty
    # ``model=`` to the backend. Precedence: default > model > name.


    def test_normalize_model_alias_to_default(self):
        """model.model becomes model.default."""
        from openchia_cli.config import _normalize_root_model_keys

        result = _normalize_root_model_keys({"model": {"model": "via-model-key"}})
        assert result["model"]["default"] == "via-model-key"
        assert "model" not in result["model"]


    def test_normalize_model_wins_over_name(self):
        """Precedence: model > name when both are aliases and default is empty."""
        from openchia_cli.config import _normalize_root_model_keys

        result = _normalize_root_model_keys({"model": {"model": "m-key", "name": "n-key"}})
        assert result["model"]["default"] == "m-key"
        assert "model" not in result["model"] and "name" not in result["model"]


    # --- dict-valued model.default flattening (PR #83902 follow-up) --------
    # ``model.default: {provider: ..., model: ...}`` must flatten into a string
    # ``model.default`` plus ``model.provider`` at the load chokepoint so every
    # reader (doctor, status, fallback picker, prompt-size, context-switch
    # guard) sees plain strings instead of a nested dict that crashes
    # ``.strip()``/``.lower()`` or routes the model through the wrong provider.

    def test_nested_dict_default_flattens_model_and_provider(self):
        """dict model.default -> string default + provider, no outer provider set."""
        from openchia_cli.config import _normalize_root_model_keys

        result = _normalize_root_model_keys({
            "model": {
                "default": {"provider": "nous", "model": "nested-default-model"},
            },
        })
        assert result["model"]["default"] == "nested-default-model"
        assert result["model"]["provider"] == "nous"

    def test_nested_dict_default_provider_wins_over_auto(self):
        """Nested provider replaces the merged default "auto"."""
        from openchia_cli.config import _normalize_root_model_keys

        result = _normalize_root_model_keys({
            "model": {
                "default": {"provider": "nous", "model": "nested-default-model"},
                "provider": "auto",
            },
        })
        assert result["model"]["default"] == "nested-default-model"
        assert result["model"]["provider"] == "nous"

    def test_nested_dict_default_never_overrides_explicit_provider(self):
        """An explicitly configured model.provider beats the nested provider."""
        from openchia_cli.config import _normalize_root_model_keys

        result = _normalize_root_model_keys({
            "model": {
                "default": {"provider": "nous", "model": "nested-default-model"},
                "provider": "anthropic",
            },
        })
        assert result["model"]["default"] == "nested-default-model"
        assert result["model"]["provider"] == "anthropic"

    def test_nested_dict_model_alias_flattens_to_default(self):
        """dict model.model alias also flattens (default > model > name)."""
        from openchia_cli.config import _normalize_root_model_keys

        result = _normalize_root_model_keys({
            "model": {
                "model": {"provider": "openai", "model": "nested-alias-model"},
            },
        })
        assert result["model"]["default"] == "nested-alias-model"
        assert result["model"]["provider"] == "openai"
        assert "model" not in result["model"]

    def test_flat_string_default_untouched(self):
        """Plain string defaults keep existing behavior exactly."""
        from openchia_cli.config import _normalize_root_model_keys

        result = _normalize_root_model_keys({
            "model": {"default": "flat-default-model", "provider": "auto"},
        })
        assert result["model"]["default"] == "flat-default-model"
        assert result["model"]["provider"] == "auto"
