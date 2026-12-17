"""First-run provider setup: provider picker, custom-provider save/remove, API-key and reasoning prompts,
Anthropic OAuth.

What setup saves is the run's model: the config's ``model:`` section, which
``openchia_cli.runtime_provider_transport`` resolves into the ``ModelTransport``
every Episode's ``ask_model`` goes through. There is one model per run; no
per-task side models.
"""

import contextlib

from typing import Optional
from openchia_cli.model_setup_flows_common import _ask, _ensure_dict_section, _print_numbered, _radiolist, _say


def _is_profile_api_key_provider(provider_id: str) -> bool:
    """True when *provider_id* maps to a profile with ``auth_type='api_key'`` — the catch-all
    in select_provider_and_model() so plugin providers dispatch to the generic key flow."""
    try:
        from providers import get_provider_profile
        _p = get_provider_profile(provider_id)
        return _p is not None and _p.auth_type == "api_key"
    except Exception:
        return False


_GENERIC_API_KEY_PROVIDERS = frozenset({
    "openai-api", "gemini", "deepseek", "xai", "zai", "kimi-coding-cn",
    "minimax", "minimax-cn", "kilocode", "opencode-zen", "opencode-go",
    "alibaba", "huggingface", "xiaomi", "arcee", "gmi",
    "nvidia", "ollama-cloud", "tencent-tokenhub", "tencent-tokenplan", "lmstudio"})


def _short_url(url: str) -> str:
    """``https://host/path/`` -> ``host/path`` for menu labels."""
    return url.replace("https://", "").replace("http://", "").rstrip("/")


def _clear_stale_openai_base_url():
    """Remove OPENAI_BASE_URL from the .env unless the active provider is 'custom' — a leftover
    value routes a provider:auto resolution to the old custom endpoint."""
    from openchia_cli.config import get_env_value, save_env_value, load_config
    model_cfg = load_config().get("model", {})
    provider = (model_cfg.get("provider") or "").strip().lower() if isinstance(model_cfg, dict) else ""
    if provider == "custom" or not provider:
        return  # custom provider legitimately uses OPENAI_BASE_URL

    stale_url = get_env_value("OPENAI_BASE_URL")
    if stale_url:
        save_env_value("OPENAI_BASE_URL", "")
        shown = f"{stale_url[:40]}..." if len(stale_url) > 40 else stale_url
        print(f"Cleared stale OPENAI_BASE_URL from .env (was: {shown})")


_CANCELLED = object()


def _ask_index(prompt: str, count: int, *, echo_cancel: bool):
    """Numbered-menu input loop: 0-based index in ``range(count)``, ``None`` on blank,
    ``_CANCELLED`` on Ctrl-C/EOF (*echo_cancel* prints a blank line first)."""
    while True:
        try:
            val = input(prompt).strip()
            if not val:
                return None
            idx = int(val) - 1
            if 0 <= idx < count:
                return idx
            print(f"Please enter 1-{count}")
        except ValueError:
            print("Please enter a number")
        except (KeyboardInterrupt, EOFError):
            if echo_cancel:
                print()
            return _CANCELLED


def _prompt_provider_choice(choices, *, default=0, title="Select provider:"):
    """Provider menu with curses arrow keys; numbered-list fallback when curses is unavailable
    (piped stdin, non-TTY). Returns the selected index, or None if the user cancels."""
    with contextlib.suppress(Exception):
        from openchia_cli.setup import _curses_prompt_choice
        idx = _curses_prompt_choice(title, choices, default)
        if idx >= 0:
            print()
            return idx

    _print_numbered(title, choices, default)
    print()
    idx = _ask_index(f"Choice [1-{len(choices)}] ({default + 1}): ", len(choices), echo_cancel=True)
    if idx is None:
        return default
    return None if idx is _CANCELLED else idx


_DEFAULT_QWEN_PORTAL_MODELS = [
    "qwen3-coder-plus", "qwen3-coder"]

# (mode value, label, description, accepted answers); "" = auto-detect
_CUSTOM_API_MODES = (
    ("", "Auto-detect", "Use Hermes URL heuristics; best for standard OpenAI-compatible endpoints.",
     ("1", "auto", "detect", "auto-detect")),
    ("chat_completions", "Chat Completions", "Use /chat/completions for standard OpenAI-compatible servers.",
     ("2", "chat", "chat_completions", "completions")),
    ("codex_responses", "Responses / Codex", "Use /responses for Codex-compatible tool-calling backends.",
     ("3", "responses", "codex", "codex_responses")),
    ("anthropic_messages", "Anthropic Messages", "Use /v1/messages for Anthropic-compatible endpoints.",
     ("4", "anthropic", "anthropic_messages", "messages")))
_CUSTOM_API_MODE_ANSWERS = {answer: value for value, _, _, answers in _CUSTOM_API_MODES for answer in answers}


def _prompt_custom_api_mode_selection(base_url: str, current_api_mode: str = "") -> Optional[str]:
    """Prompt for a custom provider API mode: an explicit mode string, or None for auto-detect."""
    from openchia_cli.runtime_provider import _detect_api_mode_for_url
    detected_mode = _detect_api_mode_for_url(base_url)
    default_mode = str(current_api_mode or "").strip().lower() or detected_mode or ""

    _say("", "Select API compatibility mode:")
    for idx, (value, label, description, _answers) in enumerate(_CUSTOM_API_MODES, 1):
        markers = [m for m, hit in (("detected", value == detected_mode), ("current", value == default_mode)) if hit]
        suffix = f" [{' / '.join(markers)}]" if markers else ""
        _say(f"  {idx}. {label}{suffix}", f"     {description}")

    try:
        raw = input("Choice [1-4, Enter to keep current/detected]: ").strip().lower()
    except (KeyboardInterrupt, EOFError):
        print("\nCancelled.")
        raise

    if not raw:
        return default_mode or None
    if raw in _CUSTOM_API_MODE_ANSWERS:
        return _CUSTOM_API_MODE_ANSWERS[raw] or None
    print(f"Invalid API mode choice: {raw}. Falling back to auto-detect.")
    return None


def _auto_provider_name(base_url: str) -> str:
    """Display name from a custom endpoint URL, e.g. "Local (localhost:11434)" or
    "RunPod (xyz.runpod.io)" — the default offered during custom endpoint setup."""
    import re
    name = re.sub(r"/v1/?$", "", _short_url(base_url)).split("/")[0]
    if "localhost" in name or "127.0.0.1" in name:
        return f"Local ({name})"
    if "runpod" in name.lower():
        return f"RunPod ({name})"
    return name.capitalize()


def _custom_provider_api_key_config_value(provider_info, resolved_api_key=""):
    """Return the value that should be persisted for a custom provider key."""
    api_key_ref = str(provider_info.get("api_key_ref", "") or "").strip()
    if api_key_ref:
        return api_key_ref
    key_env = str(provider_info.get("key_env", "") or "").strip()
    if key_env and not str(provider_info.get("api_key", "") or "").strip():
        return f"${{{key_env}}}"
    return str(resolved_api_key or "").strip()


def _custom_provider_base_url_config_value(provider_info, resolved_base_url=""):
    """Return the value that should be persisted for a custom provider URL."""
    return str(provider_info.get("base_url_ref", "") or "").strip() or str(resolved_base_url or "").strip()


def _save_custom_provider(base_url, api_key="", model="", context_length=None, name=None, api_mode=None,
                          key_env=""):
    """Save a custom endpoint to ``custom_providers`` in config.yaml, deduplicated by base_url (an
    existing entry gets model / context_length / api_mode updated). *key_env* set means the caller
    already wrote the key to ``.env``; the entry references it instead of inlining the secret.

    See #69449.
    """
    from openchia_cli.config import load_config, save_config
    cfg = load_config()
    providers = cfg.get("custom_providers") or []
    if not isinstance(providers, list):
        providers = []
    for entry in providers:
        if not (isinstance(entry, dict) and entry.get("base_url", "").rstrip("/") == base_url.rstrip("/")):
            continue
        changed = False
        if model and entry.get("model") != model:
            entry["model"] = model
            changed = True
        if model and context_length:
            _ensure_dict_section(entry, "models")[model] = {"context_length": context_length}
            changed = True
        if api_mode:
            if entry.get("api_mode") != api_mode:
                entry["api_mode"] = api_mode
                changed = True
        elif "api_mode" in entry:
            entry.pop("api_mode", None)
            changed = True
        if key_env and (entry.get("key_env") != key_env or entry.get("api_key")):
            entry["key_env"] = key_env
            entry.pop("api_key", None)
            changed = True
        if changed:
            cfg["custom_providers"] = providers
            save_config(cfg)
        return  # already saved, updated if needed

    name = name or _auto_provider_name(base_url)
    entry = {"name": name, "base_url": base_url}
    if key_env:
        entry["key_env"] = key_env
    elif api_key:
        entry["api_key"] = api_key
    if model:
        entry["model"] = model
    if api_mode:
        entry["api_mode"] = api_mode
    if model and context_length:
        entry["models"] = {model: {"context_length": context_length}}

    providers.append(entry)
    cfg["custom_providers"] = providers
    save_config(cfg)
    print(f'  💾 Saved to custom providers as "{name}" (edit in config.yaml)')


def _remove_custom_provider(config):
    """Let the user remove a saved custom provider from config.yaml."""
    from openchia_cli.config import load_config, save_config
    cfg = load_config()
    providers = cfg.get("custom_providers") or []
    if not isinstance(providers, list) or not providers:
        print("No custom providers configured.")
        return

    print("Remove a custom provider:\n")
    choices = [
        f"{entry.get('name', 'unnamed')} ({_short_url(entry.get('base_url', ''))})" if isinstance(entry, dict) else str(entry)
        for entry in providers]
    choices.append("Cancel")

    idx = _radiolist("Select provider to remove:", list(choices))
    if idx is not None:
        print()
        if idx < 0:
            idx = None
    else:
        for i, c in enumerate(choices, 1):
            print(f"  {i}. {c}")
        print()
        try:
            val = input(f"Choice [1-{len(choices)}]: ").strip()
            idx = int(val) - 1 if val else None
        except (ValueError, KeyboardInterrupt, EOFError):
            idx = None

    if idx is None or idx >= len(providers):
        print("No change.")
        return

    removed = providers.pop(idx)
    cfg["custom_providers"] = providers
    save_config(cfg)
    removed_name = removed.get("name", "unnamed") if isinstance(removed, dict) else str(removed)
    print(f'✅ Removed "{removed_name}" from custom providers.')


def _prompt_reasoning_effort_selection(efforts, current_effort="", *, default_label=""):
    """Prompt for a reasoning effort. Returns a level, 'none', "" (only with *default_label*: the
    "use the provider default" row), or None to keep current."""
    deduped = list(dict.fromkeys(str(effort).strip().lower() for effort in efforts if str(effort).strip()))
    canonical_order = ("minimal", "low", "medium", "high", "xhigh", "max", "ultra")
    ordered = [effort for effort in canonical_order if effort in deduped]
    ordered.extend(effort for effort in deduped if effort not in canonical_order)
    if not ordered:
        return None

    def _label(effort):
        return f"{effort}  ← currently in use" if effort == current_effort else effort

    disable_label = "Disable reasoning"
    skip_label = "Skip (keep current)"
    # (return value, label) for the rows after the ladder; "" = provider default.
    tail: list[tuple[Optional[str], str]] = [("none", disable_label)]
    if default_label:
        tail.append(("", default_label + ("  ← currently in use" if current_effort == "" else "")))
    tail.append((None, skip_label))
    tail_values = [v for v, _ in tail]
    if current_effort == "none":
        default_idx = len(ordered) + tail_values.index("none")
    elif current_effort in ordered:
        default_idx = ordered.index(current_effort)
    elif default_label and current_effort == "":
        default_idx = len(ordered) + tail_values.index("")
    elif "medium" in ordered:
        default_idx = ordered.index("medium")
    else:
        default_idx = 0

    n = len(ordered)
    rows = [_label(effort) for effort in ordered] + [label for _, label in tail]
    idx = _radiolist("Select reasoning effort:", rows, default_idx)
    if idx is not None:
        if idx < 0:
            return None
        print()
    else:
        print("Select reasoning effort:")
        for i, row in enumerate(rows, 1):
            print(f"  {i}. {row}")
        print()
        idx = _ask_index(f"Choice [1-{len(rows)}] (default: keep current): ", len(rows), echo_cancel=False)
        if idx is None or idx is _CANCELLED:
            return None
    if idx < n:
        return ordered[idx]
    return tail_values[idx - n]


def _offer_reasoning_after_pick(model_before: str) -> None:
    """Post-flow effort step for ``select_provider_and_model``: when a flow saved a different
    ``model.default`` (every flow persists through ``_save_model_choice``), offer the effort for
    the new model + provider. A flow that made no change (cancel, "No change.") never prompts."""
    from openchia_cli.config import load_config
    model_cfg = load_config().get("model")
    if not isinstance(model_cfg, dict):
        return
    model = str(model_cfg.get("default") or "").strip()
    if not model or model == model_before:
        return  # same model re-picked or nothing saved: the "Reasoning effort" row covers that
    _prompt_main_reasoning_effort(model, str(model_cfg.get("provider") or ""))


def _prompt_main_reasoning_effort(model: str, provider: str) -> None:
    """The effort step every ``hermes model`` flow shares: after a main-model pick, offer the
    model's supported levels (Copilot publishes a per-model set; everything else gets the full
    ladder) and persist ``agent.reasoning_effort``. Skipped when the catalog says the route has
    no reasoning control; "Skip" leaves the current value alone."""
    from openchia_cli.config import load_config, save_config
    from openchia_cli.setup import _current_reasoning_effort, _set_reasoning_effort
    efforts = _main_model_reasoning_efforts(model, provider)
    if efforts is None:
        return
    selected = _prompt_reasoning_effort_selection(efforts, current_effort=_current_reasoning_effort(load_config()))
    if selected is None:
        return
    cfg = load_config()
    _set_reasoning_effort(cfg, selected)
    save_config(cfg)
    print("Reasoning disabled for this model." if selected == "none" else f"Reasoning effort set to: {selected}")


def _main_model_reasoning_efforts(model: str, provider: str) -> Optional[list[str]]:
    """Levels to offer for *model* on *provider*: None when the route has no reasoning control."""
    from hermes_constants import VALID_REASONING_EFFORTS
    slug = (provider or "").strip().lower()
    if slug == "copilot":
        from openchia_cli.models import github_model_reasoning_efforts
        return github_model_reasoning_efforts(model) or None
    try:
        from agent.models_dev import get_model_capabilities
        meta = get_model_capabilities(slug, model)
    except Exception:
        meta = None
    if meta is not None and meta.supports_reasoning is False:
        return None
    return list(VALID_REASONING_EFFORTS)


def _prompt_api_key(pconfig, existing_key: str, provider_id: str = "", existing_source: str = "") -> tuple:
    """API-key entry for ``hermes setup`` / ``hermes model``: first-time entry, or [K]eep / [R]eplace /
    [C]lear when a key exists (a malformed paste is recoverable without editing ``.env``).
    Returns ``(resolved_key, abort)``; ``abort=True`` means the caller must ``return`` at once."""
    from openchia_cli.auth import LMSTUDIO_NOAUTH_PLACEHOLDER
    from openchia_cli.config import save_env_value
    key_env = pconfig.api_key_env_vars[0] if pconfig.api_key_env_vars else ""

    def _prompt_new_key(*, allow_lmstudio_default: bool) -> str:
        lmstudio_default = provider_id == "lmstudio" and allow_lmstudio_default
        if lmstudio_default:
            prompt = f"{key_env} (Enter for no-auth default {LMSTUDIO_NOAUTH_PLACEHOLDER!r}): "
        else:
            prompt = f"{key_env} (or Enter to cancel): "
        entered = _ask(prompt, secret=True, cancel_msg="")
        if entered is None:
            return ""
        if not entered and lmstudio_default:
            return LMSTUDIO_NOAUTH_PLACEHOLDER
        return entered

    if not existing_key:
        print(f"No {pconfig.name} API key configured.")
        if not key_env:
            return "", True
        new_key = _prompt_new_key(allow_lmstudio_default=True)
        if not new_key:
            print("Cancelled.")
            return "", True
        save_env_value(key_env, new_key)
        _say("API key saved.", "")
        return new_key, False

    # Already configured — offer K / R / C
    from openchia_cli.env_loader import format_secret_source_suffix
    source_suffix = format_secret_source_suffix(key_env) if key_env else ""
    print(f"  {pconfig.name} API key: {existing_key[:8]}... ✓{source_suffix}")
    if not key_env:
        # Nothing we can rewrite; just acknowledge and move on.
        print()
        return existing_key, False
    pool_backed = existing_source.startswith("credential_pool:")
    menu = "  [K]eep / [R]eplace (default K): " if pool_backed else "  [K]eep / [R]eplace / [C]lear (default K): "
    choice = _ask(menu, raw=True, cancel_msg="", on_cancel="k").lower()

    if choice.startswith("r"):
        new_key = _prompt_new_key(allow_lmstudio_default=False)
        if not new_key:
            _say("  No change.", "")
            return existing_key, False
        save_env_value(key_env, new_key)
        _say("  API key updated.", "")
        return new_key, False
    if choice.startswith("c") and not pool_backed:
        save_env_value(key_env, "")
        print(f"  API key cleared.  Re-run `hermes setup` to configure {pconfig.name} again.")
        return "", True
    # Keep (default, or any other input)
    print()
    return existing_key, False


def _infer_stepfun_region(base_url: str) -> str:
    """Infer the current StepFun region from the configured endpoint."""
    return "china" if "api.stepfun.com" in (base_url or "").strip().lower() else "international"


def _stepfun_base_url_for_region(region: str) -> str:
    from openchia_cli.auth import STEPFUN_STEP_PLAN_CN_BASE_URL, STEPFUN_STEP_PLAN_INTL_BASE_URL
    return STEPFUN_STEP_PLAN_CN_BASE_URL if region == "china" else STEPFUN_STEP_PLAN_INTL_BASE_URL


def _run_anthropic_oauth_flow(save_env_value):
    """Run the Claude OAuth setup-token flow. Returns True if credentials were saved."""
    from agent.anthropic_credentials import run_oauth_setup_token, read_claude_code_credentials, is_claude_code_token_valid
    from openchia_cli.config import save_anthropic_oauth_token, use_anthropic_claude_code_credentials

    def _activate_claude_code_credentials_if_available() -> bool:
        try:
            creds = read_claude_code_credentials()
        except Exception:
            creds = None
        if creds and (is_claude_code_token_valid(creds) or bool(creds.get("refreshToken"))):
            use_anthropic_claude_code_credentials(save_fn=save_env_value)
            print("  ✓ Claude Code credentials linked.")
            from hermes_constants import display_hermes_home as _dhh_fn
            print(f"    Hermes will use Claude's credential store directly instead of copying a setup-token into {_dhh_fn()}/.env.")
            return True
        return False

    def _paste_token(prompt: str):
        """Manual setup-token entry: True saved, False empty, None cancelled."""
        token = _ask(prompt, secret=True, cancel_msg="")
        if not token:
            return token
        save_anthropic_oauth_token(token, save_fn=save_env_value)
        print("  ✓ Setup-token saved.")
        return True

    try:
        _say("", "  Running 'claude setup-token' — follow the prompts below.",
             "  A browser window will open for you to authorize access.", "")
        token = run_oauth_setup_token()
        if token:
            if _activate_claude_code_credentials_if_available():
                return True
            save_anthropic_oauth_token(token, save_fn=save_env_value)
            print("  ✓ OAuth credentials saved.")
            return True

        # Subprocess completed but no token auto-detected — ask user to paste
        _say("", "  If the setup-token was displayed above, paste it here:", "")
        saved = _paste_token("  Paste setup-token (or Enter to cancel): ")
        if saved is None:
            return False
        if saved:
            return True
        print("  ⚠ Could not detect saved credentials.")
        return False

    except FileNotFoundError:
        # Claude CLI not installed — guide user through manual setup
        _say("", "  The 'claude' CLI is required for OAuth login.", "", "  To install and authenticate:", "",
             "    1. Install Claude Code:  npm install -g @anthropic-ai/claude-code",
             "    2. Run:                  claude setup-token",
             "    3. Follow the browser prompts to authorize",
             "    4. Re-run:               hermes model", "",
             "  Or paste an existing setup-token now (sk-ant-oat-...):", "")
        saved = _paste_token("  Setup-token (or Enter to cancel): ")
        if saved is None:
            return False
        if saved:
            return True
        print("  Cancelled — install Claude Code and try again.")
        return False


def _named_custom_provider_map(cfg) -> dict[str, dict[str, str]]:
    """Saved custom providers keyed by slug, with raw ``${ENV}`` refs preserved."""
    from openchia_cli.config import get_compatible_custom_providers, read_raw_config
    from openchia_cli.providers import custom_provider_slug

    # Raw (un-expanded) templates keyed by identity. ``get_compatible_custom_providers(
    # read_raw_config())`` is deliberately bypassed: its normalize step ``urlparse()``s
    # ``base_url`` and drops entries whose base_url is itself an env-ref template.
    raw_api_key_refs: dict[tuple, str] = {}
    raw_base_url_refs: dict[tuple, str] = {}
    raw_cfg = read_raw_config()

    raw_entries: list[tuple[str, str, dict]] = []
    raw_list = raw_cfg.get("custom_providers")
    if isinstance(raw_list, list):
        raw_entries.extend((e.get("name", ""), "", e) for e in raw_list if isinstance(e, dict))
    raw_providers = raw_cfg.get("providers")
    if isinstance(raw_providers, dict):
        raw_entries.extend((e.get("name", "") or k, k, e) for k, e in raw_providers.items() if isinstance(e, dict))
    for name, provider_key, raw_entry in raw_entries:
        template = str(raw_entry.get("api_key", "") or "").strip()
        base_template = str(raw_entry.get("base_url", "") or raw_entry.get("url", "") or raw_entry.get("api", "") or "").strip()
        name = str(name or "").strip()
        provider_key = str(provider_key or "").strip()
        model = str(raw_entry.get("model", "") or raw_entry.get("default_model", "") or "").strip()
        # Index by every identity the loaded (expanded) config might present: (name),
        # (name, model), (provider_key), (provider_key, model); case-insensitive names.
        keys = [k.lower() for k in (name, provider_key) if k]
        identities = [(k,) for k in keys] + [(k, model) for k in keys]
        for refs, tmpl in ((raw_api_key_refs, template), (raw_base_url_refs, base_template)):
            if "${" in tmpl:
                for identity in identities:
                    refs.setdefault(identity, tmpl)

    def _lookup_ref(refs: dict[tuple, str], name: str, provider_key: str, model: str) -> str:
        name_lc = str(name or "").strip().lower()
        pkey_lc = str(provider_key or "").strip().lower()
        model = str(model or "").strip()
        return next((refs[i] for i in ((pkey_lc, model), (pkey_lc,), (name_lc, model), (name_lc,)) if i[0] and i in refs), "")

    custom_provider_map = {}
    for entry in get_compatible_custom_providers(cfg):
        if not isinstance(entry, dict):
            continue
        name = (entry.get("name") or "").strip()
        base_url = (entry.get("base_url") or "").strip()
        if not name or not base_url:
            continue
        provider_key = (entry.get("provider_key") or "").strip()
        model = entry.get("model", "")
        custom_provider_map[custom_provider_slug(name, provider_key)] = {
            "name": name,
            "base_url": base_url,
            "api_key": entry.get("api_key", ""),
            "key_env": entry.get("key_env") or entry.get("api_key_env", ""),
            "key_cmd": entry.get("key_cmd", ""),
            "model": model,
            "models": entry.get("models", {}),
            "models_discovered": entry.get("models_discovered", False),
            "extra_headers": entry.get("extra_headers", {}),
            "discover_models": entry.get("discover_models", True),
            "api_mode": entry.get("api_mode", ""),
            "provider_key": provider_key,
            "api_key_ref": _lookup_ref(raw_api_key_refs, name, provider_key, model),
            "base_url_ref": _lookup_ref(raw_base_url_refs, name, provider_key, model)}
    return custom_provider_map


def _build_provider_picker_rows(config: dict, active: str, provider_labels: dict[str, str],
                                custom_provider_map: dict[str, dict[str, str]]) -> tuple[list[tuple[str, str, list[str]]], int]:
    """Rows for the ``hermes model`` provider picker plus the pre-selected index. Canonical providers
    fold into display groups (PROVIDER_GROUPS): a group row's ``members`` drive a sub-picker, leaf
    rows have ``members == []``; saved custom providers and trailing actions stay flat. Honors
    ``model_catalog.excluded_providers`` (slug or alias, case-insensitive) like the gateway/TUI."""
    from openchia_cli.models import CANONICAL_PROVIDERS, _PROVIDER_ALIASES
    from openchia_cli.models_catalog_static import group_providers, provider_group_for_slug
    canonical_descs = {p.slug: p.tui_desc for p in CANONICAL_PROVIDERS}
    _cli_excluded = {
        str(p).strip().lower()
        for p in (config.get("model_catalog", {}) or {}).get("excluded_providers") or []
        if p}
    if _cli_excluded:
        # A canonical provider is hidden if its slug OR any alias is excluded.
        _names_for: dict[str, set[str]] = {_p.slug: {_p.slug.lower()} for _p in CANONICAL_PROVIDERS}
        for _alias, _canon in _PROVIDER_ALIASES.items():
            _names_for.setdefault(_canon, {_canon.lower()}).add(_alias.lower())
        _visible_slugs = [p.slug for p in CANONICAL_PROVIDERS if not _names_for.get(p.slug, {p.slug.lower()}) & _cli_excluded]
    else:
        _visible_slugs = [p.slug for p in CANONICAL_PROVIDERS]

    # The active provider's group when grouped, otherwise the active slug itself.
    active_group = provider_group_for_slug(active) if active else ""

    # (key, label, members): members == [] → leaf row (provider slug / action);
    # members != [] → group row, key is "group:<gid>"
    ordered: list[tuple[str, str, list[str]]] = []
    default_idx = 0

    def _add(key, label, members, is_active):
        nonlocal default_idx
        if is_active:
            label = f"{label}  ← currently active"
            default_idx = len(ordered)
        ordered.append((key, label, members))

    for row in group_providers(_visible_slugs):
        if row["kind"] == "group":
            gid = row["group_id"]
            group_desc = row.get("description", "")
            label = f"{row['label']} ▸ ({group_desc})" if group_desc else f"{row['label']} ▸"
            _add(f"group:{gid}", label, row["members"], bool(active_group) and gid == active_group)
        else:
            slug = row["slug"]
            label = canonical_descs.get(slug, provider_labels.get(slug, slug))
            _add(slug, label, [], bool(active) and slug == active)

    for key, provider_info in custom_provider_map.items():
        saved_model = provider_info.get("model", "")
        model_hint = f" — {saved_model}" if saved_model else ""
        _add(key, f"{provider_info['name']} ({_short_url(provider_info['base_url'])}){model_hint}", [],
             bool(active) and key == active)

    ordered.append(("custom", "Custom endpoint (enter URL manually)", []))
    if isinstance(config.get("custom_providers"), list) and config.get("custom_providers"):
        ordered.append(("remove-custom", "Remove a saved custom provider", []))
    ordered.append(("reasoning", "Reasoning effort for the current model...", []))
    ordered.append(("cancel", "Leave unchanged", []))
    return ordered, default_idx


# ── The setup entry: pick a provider, then a model, and save it as the run's model ─────────

# Provider id -> flow(config, current_model, args). Each flow prompts for what its provider
# needs (key, sign-in, endpoint), picks a model and saves the config's ``model:`` section.
# Resolved from ``model_setup_flows`` at call time. ``custom:*``, remove-custom and the
# generic API-key set are the fallthrough branches in ``select_provider_and_model``.
_PROVIDER_MODEL_FLOWS = {
    "openrouter": lambda f, c, m, a: f._model_flow_openrouter(c, m),
    "ai-gateway": lambda f, c, m, a: f._model_flow_ai_gateway(c, m),
    "nous": lambda f, c, m, a: f._model_flow_nous(c, m, args=a),
    "openai-codex": lambda f, c, m, a: f._model_flow_openai_codex(c, m),
    "xai-oauth": lambda f, c, m, a: f._model_flow_xai_oauth(c, m, args=a),
    "qwen-oauth": lambda f, c, m, a: f._model_flow_qwen_oauth(c, m),
    "minimax-oauth": lambda f, c, m, a: f._model_flow_minimax_oauth(c, m, args=a),
    "copilot": lambda f, c, m, a: f._model_flow_copilot(c, m),
    "custom": lambda f, c, m, a: f._model_flow_custom(c),
    "anthropic": lambda f, c, m, a: f._model_flow_anthropic(c, m),
    "kimi-coding": lambda f, c, m, a: f._model_flow_kimi(c, m),
    "stepfun": lambda f, c, m, a: f._model_flow_stepfun(c, m),
    "bedrock": lambda f, c, m, a: f._model_flow_bedrock(c, m),
    "vertex": lambda f, c, m, a: f._model_flow_vertex(c, m),
    "azure-foundry": lambda f, c, m, a: f._model_flow_azure_foundry(c, m),
}


def _norm_base_url(url: str) -> str:
    return str(url or "").strip().rstrip("/").lower()


def _resolve_active_provider(config, model_cfg, effective_provider, custom_provider_map):
    """The provider now in effect (the picker's default row), or None.

    Order: a saved custom provider whose base_url matches ``model.base_url``, then the
    configured provider, then auto-detection.
    """
    from openchia_cli.auth import AuthError, format_auth_error, resolve_provider
    from openchia_cli.config import get_compatible_custom_providers, get_env_value
    from openchia_cli.providers import custom_provider_aliases, resolve_provider_full

    active = ""
    if effective_provider == "custom" and isinstance(model_cfg, dict):
        current_base = _norm_base_url(model_cfg.get("base_url", ""))
        if current_base:
            active = next(
                (k for k, info in custom_provider_map.items() if _norm_base_url(info.get("base_url", "")) == current_base),
                "",
            )
    if not active and effective_provider != "auto":
        active_def = resolve_provider_full(effective_provider, config.get("providers"), get_compatible_custom_providers(config))
        if active_def is not None:
            active = active_def.id
            if active_def.source == "user-config":
                requested = str(active or "").strip().lower()
                active = next(
                    (k for k, info in custom_provider_map.items()
                     if requested in custom_provider_aliases(info.get("name", ""), info.get("provider_key", ""))),
                    active,
                )
        else:
            print(f"Warning: Unknown provider '{effective_provider}'. Falling back to auto provider detection.")
    if not active:
        try:
            active = resolve_provider("auto")
        except AuthError as exc:
            if exc.code == "no_provider_configured":
                print("No provider is set up yet — pick one below.")
            elif effective_provider == "auto":
                print(f"Warning: {format_auth_error(exc)} Falling back to auto provider detection.")
            active = None
    if active == "openrouter" and get_env_value("OPENAI_BASE_URL"):
        active = "custom"
    return active


def _pick_provider(config, active, provider_labels, custom_provider_map):
    """Provider picker (and a group's member sub-picker) -> one provider slug, or None on cancel."""
    ordered, default_idx = _build_provider_picker_rows(config, active, provider_labels, custom_provider_map)
    provider_idx = _prompt_provider_choice([label for _, label, _ in ordered], default=default_idx)
    if provider_idx is None or ordered[provider_idx][0] == "cancel":
        return None
    selected_key, group_label, selected_members = ordered[provider_idx]
    if not selected_members:
        return selected_key
    member_idx = _prompt_provider_choice(
        [provider_labels.get(m, m) for m in selected_members],
        default=selected_members.index(active) if active in selected_members else 0,
        title=f"Select {group_label.split(' ▸', 1)[0]} provider:",
    )
    return None if member_idx is None else selected_members[member_idx]


def select_provider_and_model(args=None):
    """First-run setup and ``/setup``: pick a provider, sign in or give its key, pick a model, and save it.

    What is saved is the config's ``model:`` section, the run's model, which
    ``openchia_cli.runtime_provider_transport.model_transport`` makes into the transport
    every Episode is asked through.
    """
    import os

    from openchia_cli import model_setup_flows as flows
    from openchia_cli.config import load_config
    from openchia_cli.models import _PROVIDER_LABELS

    config = load_config()
    model_cfg = config.get("model")
    current_model = (model_cfg.get("default", "") if isinstance(model_cfg, dict) else model_cfg) or "(not set)"
    config_provider = model_cfg.get("provider") if isinstance(model_cfg, dict) else None
    effective_provider = config_provider or os.getenv("HERMES_INFERENCE_PROVIDER") or "auto"
    custom_provider_map = _named_custom_provider_map(config)
    active = _resolve_active_provider(config, model_cfg, effective_provider, custom_provider_map)

    provider_labels = dict(_PROVIDER_LABELS)
    if active and active in custom_provider_map:
        active_label = custom_provider_map[active]["name"]
    else:
        active_label = provider_labels.get(active, active) if active else "none"
    print()
    print(f"  Current model:    {current_model}")
    print(f"  Active provider:  {active_label}")
    print()

    selected_provider = _pick_provider(config, active, provider_labels, custom_provider_map)
    if selected_provider is None:
        print("No change.")
        return
    if selected_provider == "reasoning":
        _prompt_main_reasoning_effort(current_model, active or "")
        return

    flow = _PROVIDER_MODEL_FLOWS.get(selected_provider)
    if flow is None and flows._is_profile_plugin_flow_provider(selected_provider):
        flow = lambda f, c, m, a: f._model_flow_plugin_provider(c, selected_provider, m)  # noqa: E731
    if flow is not None:
        flow(flows, config, current_model, args)
    elif selected_provider.startswith("custom:") or selected_provider in custom_provider_map:
        provider_info = _named_custom_provider_map(load_config()).get(selected_provider)
        if provider_info is None:
            print("Warning: the selected saved custom provider is no longer in config.yaml. No change.")
            return
        flows._model_flow_named_custom(config, provider_info)
    elif selected_provider == "remove-custom":
        _remove_custom_provider(config)
    elif selected_provider in _GENERIC_API_KEY_PROVIDERS or _is_profile_api_key_provider(selected_provider):
        flows._model_flow_api_key_provider(config, selected_provider, current_model)

    _offer_reasoning_after_pick(current_model)
    if selected_provider not in {"custom", "cancel", "remove-custom"} and not selected_provider.startswith("custom:"):
        _clear_stale_openai_base_url()
