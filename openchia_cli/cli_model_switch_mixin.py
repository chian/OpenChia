"""``/model``: the human picks the provider and model the conversation's Episodes are asked through.

The pick becomes the run's ``ModelTransport`` (``openchia_cli.runtime_provider_transport``),
held on the interface as ``model_transport`` and passed to every run it starts: in its
own process through ``gpal.run``, or to a ``python -m gpal`` process through
``gpal_environment``. A pick never reaches a run that is already going; it is the model
of the runs started after it. ``--global`` also saves it as the config's ``model:``
section, which is what first-run setup writes and what the next session starts with.

The picker is the borrowed prompt_toolkit modal: provider, then model, then reasoning
effort. ``cli_tui_mixin`` draws it from ``_model_picker_state``; this mixin moves through
it and commits the pick.

Bound onto ``OpenChiaCLIBase`` via the MRO. The shell's helpers are imported lazily
inside each method, never at module load (import cycle).
"""

from __future__ import annotations

import threading
from dataclasses import dataclass


@dataclass(frozen=True)
class _PickerContext:
    """What the picker reads from config.yaml, with the interface's current pick laid over it."""

    current_provider: str
    current_model: str
    current_base_url: str
    user_providers: dict
    custom_providers: list
    excluded_providers: list


def _picker_context(cli) -> _PickerContext:
    """The config's ``model:``, ``providers:`` and custom providers; the interface's non-empty pick wins."""
    from openchia_cli.config import (
        coerce_provider_id, get_compatible_custom_providers, load_config, stringify_provider_map)

    cfg = load_config()
    model_cfg = cfg.get("model", {})
    if isinstance(model_cfg, dict):
        # YAML parses unquoted scalars as int (`provider: 2070`); keep strings.
        model = str(model_cfg.get("default", model_cfg.get("name", "")) or "")
        provider = coerce_provider_id(model_cfg.get("provider", ""))
        base_url = str(model_cfg.get("base_url", "") or "")
    else:  # config.model can be a bare string in older configs
        model, provider, base_url = (str(model_cfg) if model_cfg else ""), "", ""
    excluded = (cfg.get("model_catalog") or {}).get("excluded_providers") or []
    return _PickerContext(
        current_provider=cli.provider or provider, current_model=cli.model or model,
        current_base_url=cli.base_url or base_url,
        user_providers=stringify_provider_map(cfg.get("providers")),
        custom_providers=get_compatible_custom_providers(cfg),
        excluded_providers=excluded if isinstance(excluded, list) else [])


def _resolved_from_pick(result, effort: str):
    """The ``ResolvedModel`` a successful ``switch_model`` result names, with the credential it resolved."""
    from llm_call_library.provider_transport import ResolvedModel
    from openchia_cli.runtime_provider_transport import resolve_model

    if not (result.base_url and result.api_mode):
        resolved = resolve_model(result.target_provider or None, result.new_model)
    else:
        from providers import get_provider_profile

        profile = get_provider_profile(result.target_provider or "")
        resolved = ResolvedModel(
            provider=result.target_provider or "",
            model=result.new_model,
            wire=result.api_mode,
            base_url=result.base_url.rstrip("/"),
            api_key=result.api_key or "",
            headers=dict(getattr(profile, "default_headers", None) or {}),
            refused_answer_forms=tuple(getattr(profile, "unsupported_response_formats", ()) or ()),
        )
    if effort:
        from dataclasses import replace

        resolved = replace(resolved, effort=effort)
    return resolved


def _switch_model_from(cli, raw_input, *, is_global, explicit_provider, user_providers, custom_providers):
    """``switch_model`` seeded with the interface's current pick."""
    from openchia_cli.model_switch import switch_model

    return switch_model(
        raw_input=raw_input,
        current_provider=cli.provider or "",
        current_model=cli.model or "",
        current_base_url=cli.base_url or "",
        current_api_key=cli.api_key or "",
        is_global=is_global,
        explicit_provider=explicit_provider,
        user_providers=user_providers,
        custom_providers=custom_providers,
    )


def _run_off_ui_thread(cli, target, *args) -> None:
    """Run ``target`` off the prompt_toolkit thread when the full-screen app is live, so the screen keeps drawing."""
    if getattr(cli, "_app", None):
        threading.Thread(target=target, args=args, daemon=True).start()
    else:
        target(*args)


def _picker_reasoning_rows() -> list[tuple[str, str]]:
    """``(value, label)`` rows for the picker's effort step: the canonical ladder, then keep-current."""
    from hermes_constants import VALID_REASONING_EFFORTS

    return [(level, level) for level in VALID_REASONING_EFFORTS] + [("", "Keep current effort")]


def _picker_offers_reasoning(provider_data: dict, model: str) -> bool:
    """False only when the provider row says the picked model has no reasoning control."""
    caps = (provider_data or {}).get("capabilities")
    entry = caps.get(model) if isinstance(caps, dict) else None
    return not (isinstance(entry, dict) and entry.get("reasoning") is False)


def _commit_model_switch(cli, result, *, persist_global: bool, reasoning_effort: str = "") -> None:
    """Make the pick the interface's model transport, print what it is, and save it with ``--global``."""
    from openchia_cli.cli_render import _cprint
    from llm_call_library.provider_transport import transport_for

    effort = reasoning_effort or getattr(getattr(cli, "run_model", None), "effort", "") or ""
    try:
        resolved = _resolved_from_pick(result, effort)
        transport = transport_for(resolved)
    except Exception as exc:
        _cprint(f"  ✗ {result.new_model} at {result.target_provider} cannot be reached: {exc}")
        return
    cli.model, cli.provider = resolved.model, resolved.provider
    cli.requested_provider = resolved.provider
    cli.base_url, cli.api_mode = resolved.base_url, resolved.wire
    cli.api_key = resolved.api_key
    cli.run_model, cli.model_transport = resolved, transport
    _cprint(f"  ✓ Model: {resolved.model}")
    _cprint(f"    Provider: {result.provider_label or resolved.provider}  ({resolved.wire})")
    _cprint(f"    Reasoning effort: {resolved.effort}")
    if result.warning_message:
        _cprint(f"    ⚠ {result.warning_message}")
    if persist_global:
        from openchia_cli.cli_config_load import save_config_value
        from openchia_cli.model_switch import persist_model_selection

        persist_model_selection(result)
        if reasoning_effort:
            save_config_value("agent.reasoning_effort", reasoning_effort)
        _cprint("    Saved to config.yaml: runs started from here and the next session use it")
    else:
        _cprint("    Runs started from this conversation use it (add --global to save it)")


def _show_model_picker(cli, ctx, force_refresh: bool) -> None:
    """``/model`` with no arguments: open the picker, or say how to name a model when no provider is signed in."""
    from openchia_cli.cli_render import _cprint
    from openchia_cli.model_switch_providers import list_authenticated_providers
    from openchia_cli.models_validate import drop_unofferable_model_ids
    from openchia_cli.providers import get_label

    try:
        if ctx is None:
            raise RuntimeError("picker context unavailable")
        providers = list_authenticated_providers(
            current_provider=ctx.current_provider, current_base_url=ctx.current_base_url,
            current_model=ctx.current_model, user_providers=ctx.user_providers,
            custom_providers=ctx.custom_providers, probe_custom_providers=force_refresh,
            probe_current_custom_provider=not force_refresh, excluded_providers=ctx.excluded_providers)
        drop_unofferable_model_ids(providers)
    except Exception:
        providers = []
    if not providers:
        _cprint("  No authenticated providers found.")
        _cprint("")
        _cprint("  /model <name>                        choose the model of the runs started here")
        _cprint("  /model <name> --global               choose it and save it to config.yaml")
        _cprint("  /model <name> --provider <slug>      choose provider and model")
        _cprint("  /model <name> --reasoning <level>    choose it with a reasoning effort")
        _cprint("  /model --refresh                     re-fetch live model lists")
        return
    cli._open_model_picker(
        providers,
        cli.model or "unknown",
        get_label(cli.provider) if cli.provider else "unknown",
        user_provs=ctx.user_providers if ctx is not None else None,
        custom_provs=ctx.custom_providers if ctx is not None else None,
    )


class CLIModelSwitchMixin:
    """``/model`` and its picker: choose the model transport of the runs the conversation starts."""

    def _open_model_picker(self, providers: list, current_model: str, current_provider: str, user_provs=None, custom_provs=None) -> None:
        """Open the prompt_toolkit /model picker modal."""
        self._capture_modal_input_snapshot()
        self._model_picker_state = {
            "stage": "provider",
            "providers": providers,
            "selected": next((i for i, p in enumerate(providers) if p.get("is_current")), 0),
            "current_model": current_model,
            "current_provider": current_provider,
            "user_provs": user_provs,
            "custom_provs": custom_provs,
            "filter": "",
        }
        self._invalidate(min_interval=0.0)

    def _close_model_picker(self) -> None:
        self._model_picker_state = None
        self._restore_modal_input_snapshot()
        self._invalidate(min_interval=0.0)

    @staticmethod
    def _filter_model_picker_entries(entries: list, query: str) -> list:
        """``(original_index, label)`` pairs matching ``query`` as a case-insensitive subsequence (empty matches all).

        The original index keeps a filtered selection naming exactly one model: filtering never guesses.
        """
        pairs = list(enumerate(entries))
        q = (query or "").strip().lower()
        if not q:
            return pairs

        def _subseq(needle: str, hay: str) -> bool:
            it = iter(hay)
            return all(ch in it for ch in needle)

        return [(i, e) for (i, e) in pairs if _subseq(q, str(e).lower())]

    @staticmethod
    def _compute_model_picker_viewport(
        selected: int, scroll_offset: int, n: int, term_rows: int, reserved_below: int = 6,
        panel_chrome: int = 6, min_visible: int = 3) -> tuple[int, int]:
        """``(scroll_offset, visible)`` for the picker's list, sliding to keep ``selected`` on screen."""
        max_visible = max(min_visible, term_rows - reserved_below - panel_chrome)
        if n <= max_visible:
            return 0, n
        visible = max_visible
        if selected < scroll_offset:
            scroll_offset = selected
        elif selected >= scroll_offset + visible:
            scroll_offset = selected - visible + 1
        return max(0, min(scroll_offset, n - visible)), visible

    def _apply_model_switch_result(self, result, persist_global: bool, reasoning_effort: str = "") -> None:
        from openchia_cli.cli_render import _cprint

        if not result.success:
            _cprint(f"  ✗ {result.error_message}")
            return
        _commit_model_switch(self, result, persist_global=persist_global, reasoning_effort=reasoning_effort)

    def _handle_model_picker_selection(self, persist_global: bool = False) -> None:
        state = self._model_picker_state
        if not state:
            return
        selected = state.get("selected", 0)
        stage = state.get("stage")
        if stage == "provider":
            providers = state.get("providers") or []
            if selected >= len(providers):
                self._close_model_picker()
                return
            provider_data = providers[selected]
            model_list = provider_data.get("models", [])
            if not model_list:
                try:
                    from openchia_cli.models import cached_provider_model_ids

                    model_list = cached_provider_model_ids(provider_data["slug"]) or model_list
                except Exception:
                    pass
            from openchia_cli.models_validate import offered_model_ids

            model_list = offered_model_ids(model_list, provider_data.get("slug"), provider_data.get("api_url"))
            state.update(stage="model", provider_data=provider_data, model_list=model_list, selected=0, filter="", _filtered_pairs=None)
            self._invalidate(min_interval=0.0)
            return
        if stage == "model":
            provider_data = state.get("provider_data") or {}
            model_list = state.get("model_list") or []
            filtered_pairs = state.get("_filtered_pairs")
            if filtered_pairs is None:
                filtered_pairs = list(enumerate(model_list))
            visible_labels = [e for (_i, e) in filtered_pairs]
            back_idx = len(visible_labels)
            if selected == back_idx:
                state.update(
                    stage="provider", filter="", _filtered_pairs=None,
                    selected=next((i for i, p in enumerate(state.get("providers") or [])
                                   if p.get("slug") == provider_data.get("slug")), 0))
                self._invalidate(min_interval=0.0)
                return
            if selected > back_idx:
                self._close_model_picker()
                return
            result = _switch_model_from(
                self, visible_labels[selected], is_global=persist_global,
                explicit_provider=provider_data.get("slug"),
                user_providers=state.get("user_provs"),
                custom_providers=state.get("custom_provs"))
            if result.success and _picker_offers_reasoning(provider_data, result.new_model):
                state.update(stage="reasoning", switch_result=result, selected=0, _scroll_offset=0)
                self._invalidate(min_interval=0.0)
                return
            self._commit_picker_result(result, persist_global)
            return
        if stage == "reasoning":
            rows = _picker_reasoning_rows()
            result = state.get("switch_result")
            if selected == len(rows):  # ← Back to the model list
                state.update(stage="model", selected=0, _scroll_offset=0, switch_result=None)
                self._invalidate(min_interval=0.0)
                return
            if selected > len(rows) or result is None:
                self._close_model_picker()
                return
            self._commit_picker_result(result, persist_global, reasoning_effort=rows[selected][0])

    def _commit_picker_result(self, result, persist_global: bool, reasoning_effort: str = "") -> None:
        """Close the picker and commit ``result``."""
        self._close_model_picker()
        _run_off_ui_thread(self, self._apply_model_switch_result, result, persist_global, reasoning_effort)

    def _handle_model_switch(self, cmd_original: str):
        """``/model [<name>] [--provider <slug>] [--reasoning <level>] [--global] [--refresh]``.

        With no name, opens the picker. The pick is the model of the runs this conversation starts.
        """
        from openchia_cli.cli_render import _cprint
        from openchia_cli.model_switch import parse_model_switch_args

        parts = cmd_original.split(None, 1)
        request = parse_model_switch_args(parts[1].strip() if len(parts) > 1 else "")
        if request.errors:
            _cprint(f"  ✗ {request.error_messages()[0]}")
            return
        persist_global = bool(request.is_global)
        if request.force_refresh:
            try:
                from openchia_cli.models import clear_provider_models_cache

                clear_provider_models_cache()
                _cprint("  Cleared model picker cache. Refreshing...")
            except Exception:
                pass
        try:
            ctx = _picker_context(self)
        except Exception:
            ctx = None
        user_provs = ctx.user_providers if ctx is not None else None
        custom_provs = ctx.custom_providers if ctx is not None else None
        if not request.target and not request.explicit_provider:
            return _show_model_picker(self, ctx, request.force_refresh)
        result = _switch_model_from(
            self, request.target, is_global=persist_global,
            explicit_provider=request.explicit_provider,
            user_providers=user_provs, custom_providers=custom_provs)
        _run_off_ui_thread(
            self, self._apply_model_switch_result, result, persist_global, request.reasoning_effort or "")

    def _should_handle_model_command_inline(self, text: str, has_images: bool = False) -> bool:
        """True when the line is ``/model``, which is handled at once on the UI thread."""
        from openchia_cli.cli_commands_mixin import looks_like_command

        if not text or has_images or not looks_like_command(text):
            return False
        try:
            from openchia_cli.commands import resolve_command

            cmd = resolve_command(text.split(None, 1)[0].lower().lstrip("/"))
            return bool(cmd and cmd.name == "model")
        except Exception:
            return False
