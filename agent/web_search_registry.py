"""Web Search Provider Registry.

Populated with the bundled providers under ``plugins/web/`` by :func:`load_bundled_providers`;
consumed by the ``web_search`` / ``web_extract`` wrappers in :mod:`tools.web_tools`.

Active selection, in precedence order (the ``supports_search`` /
``supports_extract`` capability filter applies at every step, so a search-only
provider configured as ``web.extract_backend`` falls through):

1. ``web.search_backend`` / ``web.extract_backend``, then ``web.backend``.
2. The single capability-eligible provider that is registered AND available.
3. Legacy preference walk (``_LEGACY_PREFERENCE``) filtered by availability —
   the historic ``tools.web_tools._get_backend()`` order, so installs that never
   set a config key keep landing on the same provider.
4. Keyless free-tier walk (``_KEYLESS_PREFERENCE``), last resort.
5. ``None`` — the tool points the user at ``hermes tools``.
"""

from __future__ import annotations

import importlib
import logging
from typing import Optional

from agent.provider_registry import ProviderRegistry, is_available_safe
from agent.web_search_provider import WebSearchProvider

logger = logging.getLogger(__name__)


_registry: ProviderRegistry[WebSearchProvider] = ProviderRegistry(
    label="Web", provider_cls=WebSearchProvider, logger=logger,
)
_registry.export(globals())

# Bundled web providers, loaded directly: (folder under plugins/web, provider class).
_BUNDLED_PROVIDERS = (
    ("brave_free", "BraveFreeWebSearchProvider"), ("ddgs", "DDGSWebSearchProvider"),
    ("exa", "ExaWebSearchProvider"), ("firecrawl", "FirecrawlWebSearchProvider"),
    ("keenable", "KeenableWebSearchProvider"), ("openai_native", "OpenAINativeWebSearchProvider"),
    ("parallel", "ParallelWebSearchProvider"), ("perplexity", "PerplexityWebSearchProvider"),
    ("searxng", "SearXNGWebSearchProvider"), ("tavily", "TavilyWebSearchProvider"),
    ("xai", "XAIWebSearchProvider"),
)
_bundled_loaded = False


def _bundled_names(vendor: str) -> set:
    """Names that switch a bundled provider off in ``plugins.disabled``: ``web/<vendor>`` or ``web-<vendor>``."""
    return {f"web/{vendor}", "web-" + vendor.replace("_", "-")}


def _disabled_names() -> set:
    """``plugins.disabled`` from config.yaml (empty on miss)."""
    try:
        from openchia_cli.config import load_config_readonly

        listed = (load_config_readonly().get("plugins") or {}).get("disabled") or []
    except Exception as exc:  # noqa: BLE001 — config layer optional
        logger.debug("plugins.disabled read failed: %s", exc)
        return set()
    return {str(name).strip() for name in listed} if isinstance(listed, list) else set()


def load_bundled_providers() -> None:
    """Register every bundled web provider not named in ``plugins.disabled``, once per process. A
    provider whose module fails to import is skipped with a warning; the rest still register."""
    global _bundled_loaded
    if _bundled_loaded:
        return
    _bundled_loaded = True
    disabled = _disabled_names()
    for vendor, class_name in _BUNDLED_PROVIDERS:
        if _bundled_names(vendor) & disabled:
            continue
        try:
            provider_cls = getattr(importlib.import_module(f"plugins.web.{vendor}.provider"), class_name)
            _registry.register(provider_cls())
        except Exception as exc:  # noqa: BLE001 — one broken provider must not hide the others
            logger.warning("Web provider '%s' failed to load (skipped): %s", vendor, exc)

def _read_config_key(*path: str) -> Optional[str]:
    """Resolve a dotted config key from ``config.yaml``. Returns None on miss."""
    try:
        from openchia_cli.config import load_config_readonly

        cur = load_config_readonly()
        for segment in path:
            if not isinstance(cur, dict):
                return None
            cur = cur.get(segment)
        if isinstance(cur, str) and cur.strip():
            return cur.strip()
    except Exception as exc:
        logger.debug("Could not read config %s: %s", ".".join(path), exc)
    return None


def _configured_backend(capability: str) -> Optional[str]:
    """``web.<capability>_backend`` (preferred) or ``web.backend`` (shared fallback)."""
    return _read_config_key("web", f"{capability}_backend") or _read_config_key("web", "backend")


# Paid providers first so existing paid setups don't get downgraded to a free
# tier on upgrade; filtered by ``is_available()`` at walk time.
_LEGACY_PREFERENCE = ("firecrawl", "parallel", "tavily", "perplexity", "exa", "searxng", "brave-free", "ddgs")

# Anonymous public free tiers (see plugins/web/keyless_mcp.py); strictly last
# resort, i.e. zero web credentials and no importable ddgs. Unpinned keyless
# traffic round-robins across the ring per request; an explicit `hermes tools`
# pick bypasses this walk. Disable with ``web.keyless_fallback: false``.
_KEYLESS_PREFERENCE = ("exa", "parallel", "firecrawl", "keenable")


def _keyless_preference() -> tuple:
    """Keyless walk order, starting at the ring cursor in
    :mod:`plugins.web.keyless_mcp` so resolution and dispatch agree on which
    vendor a fresh install starts at; the rest follow in ring order."""
    try:
        from plugins.web.keyless_mcp import _KEYLESS_RING, _ring_cursor

        start = _ring_cursor % len(_KEYLESS_RING)
        return tuple(_KEYLESS_RING[start:] + _KEYLESS_RING[:start])
    except Exception as exc:  # noqa: BLE001 — ring optional in stripped envs
        logger.debug("keyless ring order unavailable: %s", exc)
    return _KEYLESS_PREFERENCE


def _resolve(configured: Optional[str], *, capability: str) -> Optional[WebSearchProvider]:
    """Resolve the active provider for a capability ("search" | "extract").

    Rules, in order (see module docstring): explicit config wins even when
    ``is_available()`` is False (the dispatcher surfaces a precise
    "X_API_KEY is not set" error instead of a silent switch); then the single
    available capable provider; then the availability-filtered legacy walk;
    then the keyless free-tier walk; else None.
    """
    snapshot = _registry.merged()

    def _capable(p: WebSearchProvider) -> bool:
        return bool(
            p.supports_search() if capability == "search"
            else p.supports_extract() if capability == "extract" else False
        )

    def _available(p: WebSearchProvider) -> bool:
        return is_available_safe(p, logger, "provider %s.is_available() raised %s")

    if configured:
        provider = snapshot.get(configured)
        if provider is not None and _capable(provider):
            return provider
        if provider is None:
            logger.debug("web backend '%s' configured but not registered; falling back", configured)
        else:
            logger.debug(
                "web backend '%s' configured but does not support '%s'; falling back", configured, capability
            )

    # Fallbacks are availability-filtered so a registered-but-keyless provider
    # never becomes "active" on a fresh install.
    eligible = [p for p in snapshot.values() if _capable(p) and _available(p)]
    if len(eligible) == 1:
        return eligible[0]

    for legacy in _LEGACY_PREFERENCE:
        provider = snapshot.get(legacy)
        if provider is not None and provider in eligible:
            return provider

    # Keyless free tier (anonymous public MCP tiers) is last-resort only: it is
    # reachable solely when the legacy walk found nothing, never pre-empting a
    # keyed setup. Disabled via ``web.keyless_fallback: false``.
    if _keyless_tier_enabled():
        for name in _keyless_preference():
            provider = snapshot.get(name)
            if provider is None or not _capable(provider):
                continue
            try:
                if provider.is_keyless_available():
                    return provider
            except Exception as exc:  # noqa: BLE001 — buggy provider skipped
                logger.debug("provider %s.is_keyless_available() raised %s", name, exc)

    return None


def _keyless_tier_enabled() -> bool:
    """Read ``web.keyless_fallback`` from config.yaml (default: enabled)."""
    try:
        from openchia_cli.config import load_config

        web_cfg = load_config().get("web") or {}
        return bool(web_cfg.get("keyless_fallback", True))
    except Exception as exc:  # noqa: BLE001 — config layer optional
        logger.debug("keyless_fallback config read failed: %s", exc)
        return True


def _disabled_web_plugin_for(configured: Optional[str] = None, *, capability: Optional[str] = None) -> Optional[str]:
    """Key (``web/<vendor>``) of a bundled web provider switched off in ``plugins.disabled`` that would
    have served the configured backend (``web.<capability>_backend`` → ``web.backend``), or None.

    Lets the dispatcher say "re-enable web/firecrawl" instead of a misleading "No web extract
    provider configured" when the backend IS configured but its provider was never registered.
    Resolved from config.yaml rather than the resolved backend because a disabled provider never
    registers and the walk silently drops to the default. Provider names differ from folder names
    only by hyphen/underscore, so both are normalized.
    """
    def _norm(s: str) -> str:
        return s.strip().lower().replace("-", "_")

    if not configured and capability in ("search", "extract"):
        configured = _configured_backend(capability)
    if not configured:
        return None

    want = _norm(configured)
    disabled = _disabled_names()
    for vendor, _ in _BUNDLED_PROVIDERS:
        if vendor == want and _bundled_names(vendor) & disabled:
            return f"web/{vendor}"
    return None


def get_active_search_provider() -> Optional[WebSearchProvider]:
    """Resolve the currently-active web search provider."""
    return _resolve(_configured_backend("search"), capability="search")


def get_active_extract_provider() -> Optional[WebSearchProvider]:
    """Resolve the currently-active web extract provider."""
    return _resolve(_configured_backend("extract"), capability="extract")
