"""Provider profiles, loaded directly from their plugin folders.

A provider profile says everything the provider stack needs about one
inference provider: its endpoint, its credentials, its wire format and its
quirks. Profiles live in two places, each a folder per provider holding an
``__init__.py`` that calls ``register_provider(profile)`` when imported:

1. Bundled: ``plugins/model-providers/<name>/``, shipped in this repository.
2. The user's own: ``<home>/plugins/model-providers/<name>/``, where ``<home>``
   is the OpenChia config home. A user profile of the same name replaces the
   bundled one, so a provider can be changed without editing the repository.

Both are imported here, file by file, the first time a profile is asked for.
Nothing else loads them: there is no plugin manager, no entry-point scan and
no per-profile layer. What the provider stack resolves from a profile becomes
the run's ``ModelTransport`` (``llm_call_library.provider_transport``).

Usage::

    from providers import get_provider_profile
    profile = get_provider_profile("nvidia")   # ProviderProfile or None
    profile = get_provider_profile("kimi")     # checks name + aliases
"""

from __future__ import annotations

import importlib.util
import logging
import sys
from pathlib import Path

from providers.base import ProviderProfile

logger = logging.getLogger(__name__)

_REGISTRY: dict[str, ProviderProfile] = {}
_ALIASES: dict[str, str] = {}
# Where the current registration of each name came from: "bundled", "user" or "runtime" (a direct call).
_SOURCES: dict[str, str] = {}
_current_source: str | None = None
_discovered = False
_discovering = False

_BUNDLED_PLUGINS_DIR = Path(__file__).resolve().parent.parent / "plugins" / "model-providers"


def _sync_auth_registry() -> None:
    """Mirror profiles into the ``openchia_cli`` snapshots (auth registry, picker catalogue) that are loaded.

    ``openchia_cli.auth`` takes its own snapshot of ``list_providers()`` when it
    is imported; a plugin that pulls it in mid-discovery leaves that snapshot
    partial, so it is handed the whole list once discovery ends. Looked up
    through ``sys.modules`` so this layer never imports ``openchia_cli``.
    """
    for module, attr in (
        ("openchia_cli.auth", "sync_plugin_provider_registry"),
        ("openchia_cli.models_catalog_static", "sync_plugin_provider_catalog"),
    ):
        sync = getattr(sys.modules.get(module), attr, None)
        if sync is None:
            continue
        try:
            sync()
        except Exception as exc:  # a mirror that fails must not fail registration
            logger.debug("%s sync skipped: %s", module, exc)


def register_provider(profile: ProviderProfile) -> None:
    """Register a profile by name and aliases; a later registration of the same name replaces the earlier."""
    _REGISTRY[profile.name] = profile
    _SOURCES[profile.name] = _current_source or "runtime"
    for alias in profile.aliases:
        _ALIASES[alias] = profile.name
    if _discovered and not _discovering:
        _sync_auth_registry()


def provider_source(name: str) -> str | None:
    """Where the profile now registered under ``name`` came from: "bundled", "user", "runtime", or None."""
    return _SOURCES.get(_ALIASES.get(name, name))


def get_provider_profile(name: str) -> ProviderProfile | None:
    """The profile registered under ``name`` or one of its aliases; None when the provider has none.

    A named custom route (``custom:<route>``) that no plugin registered takes the generic ``custom`` profile.
    """
    _discover_providers()
    profile = _REGISTRY.get(_ALIASES.get(name, name))
    if profile is None and isinstance(name, str) and name.lower().startswith("custom:"):
        profile = _REGISTRY.get(_ALIASES.get("custom", "custom"))
    return profile


def list_providers() -> list[ProviderProfile]:
    """Every registered profile, once each."""
    _discover_providers()
    return list({id(profile): profile for profile in _REGISTRY.values()}.values())


def _user_plugins_dir() -> Path | None:
    """``<home>/plugins/model-providers/`` when it exists."""
    try:
        from hermes_constants import get_hermes_home

        folder = get_hermes_home() / "plugins" / "model-providers"
    except Exception:
        return None
    return folder if folder.is_dir() else None


def _module_name(plugin_dir: Path, source: str) -> str:
    stem = plugin_dir.name.replace("-", "_")
    # Bundled plugins keep the import path they have always had, so a relative import inside one resolves.
    return f"plugins.model_providers.{stem}" if source == "bundled" else f"_openchia_user_provider_{stem}"


def _import_plugin_dir(plugin_dir: Path, source: str) -> None:
    """Import one plugin folder from its file, so it registers itself; a folder that fails is logged and skipped."""
    global _current_source
    init_file = plugin_dir / "__init__.py"
    module_name = _module_name(plugin_dir, source)
    if not init_file.exists() or module_name in sys.modules:
        return
    _current_source = source
    try:
        spec = importlib.util.spec_from_file_location(module_name, init_file, submodule_search_locations=[str(plugin_dir)])
        if spec is None or spec.loader is None:
            return
        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        spec.loader.exec_module(module)
    except Exception as exc:
        logger.warning("Failed to load %s provider plugin %s: %s", source, plugin_dir.name, exc)
        sys.modules.pop(module_name, None)
    finally:
        _current_source = None


def _plugin_dirs(folder: Path) -> list[Path]:
    return [child for child in sorted(folder.iterdir()) if child.is_dir() and not child.name.startswith(("_", "."))]


def _discover_providers() -> None:
    """Import the bundled plugins, then the user's own, once per process; the user's win on a shared name."""
    global _discovered, _discovering
    if _discovered:
        return
    _discovered = _discovering = True
    try:
        if _BUNDLED_PLUGINS_DIR.is_dir():
            for child in _plugin_dirs(_BUNDLED_PLUGINS_DIR):
                _import_plugin_dir(child, "bundled")
        user_dir = _user_plugins_dir()
        if user_dir is not None:
            for child in _plugin_dirs(user_dir):
                _import_plugin_dir(child, "user")
    finally:
        _discovering = False
        _sync_auth_registry()
