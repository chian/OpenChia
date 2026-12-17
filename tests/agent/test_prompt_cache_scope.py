"""Tests for the rotation-stable prompt-cache scope (issue #79017).

Legacy ``compression.in_place: false`` compaction rotates the physical
session_id mid-conversation. The prompt_cache_key scope (#79161) was derived
from that physical id, so every rotation went cache-cold. The fix resolves
the compression-lineage ROOT once per turn and threads it to the key
derivation sites, while preserving #79161's isolation semantics for /new,
/branch, delegate subagents, tool children, and unrelated sessions.
"""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from agent.prompt_cache_scope import resolve_prompt_cache_scope
from agent.transports.codex import _cache_scope_from_session_id


def _agent(session_id, session_db=None):
    return SimpleNamespace(session_id=session_id, _session_db=session_db)


class TestResolvePromptCacheScope:
    def test_no_session_id_returns_empty(self):
        assert resolve_prompt_cache_scope(_agent(None)) == ""
        assert resolve_prompt_cache_scope(_agent("")) == ""

    def test_no_db_falls_back_to_physical_id(self):
        assert resolve_prompt_cache_scope(_agent("root-sess")) == "root-sess"


    def test_db_failure_falls_back_to_physical_id(self):
        class BoomDB:
            def get_compression_lineage(self, sid):
                raise RuntimeError("db exploded")

        assert resolve_prompt_cache_scope(_agent("sess-x", BoomDB())) == "sess-x"


    def test_bogus_lineage_shape_falls_back(self):
        class WeirdDB:
            def get_compression_lineage(self, sid):
                return "not-a-list"

        assert resolve_prompt_cache_scope(_agent("sess-y", WeirdDB())) == "sess-y"

    def test_safe_variant_never_raises(self):
        from agent.prompt_cache_scope import resolve_prompt_cache_scope_safe

        class ExplodingAgent:
            @property
            def session_id(self):
                raise RuntimeError("hostile property")

        assert resolve_prompt_cache_scope_safe(ExplodingAgent()) is None
        # Normal path still resolves through to the plain variant.
        assert resolve_prompt_cache_scope_safe(_agent("sess-ok")) == "sess-ok"
        assert resolve_prompt_cache_scope_safe(_agent("")) is None


class TestTransportWiring:
    """cache_scope_id reaches the key derivation on both transports."""

    def test_codex_build_kwargs_prefers_cache_scope_id(self):
        from agent.transports.codex import ResponsesApiTransport

        transport = ResponsesApiTransport()
        base = dict(
            model="gpt-5.5",
            messages=[
                {"role": "system", "content": "sys"},
                {"role": "user", "content": "hi"},
            ],
            tools=[],
        )
        # Rotation: different physical ids, same logical scope -> same key.
        k1 = transport.build_kwargs(
            **base, session_id="root-sess", cache_scope_id="root-sess"
        )
        k2 = transport.build_kwargs(
            **base, session_id="rotated-1", cache_scope_id="root-sess"
        )
        assert k1["prompt_cache_key"] == k2["prompt_cache_key"]
        # Without the logical scope, rotation used to change the key.
        k3 = transport.build_kwargs(**base, session_id="rotated-1")
        assert k3["prompt_cache_key"] != k1["prompt_cache_key"]

    def test_codex_session_header_keeps_physical_id(self):
        """Transcript identity (#57012 contract) must NOT be rewritten."""
        from agent.transports.codex import ResponsesApiTransport

        transport = ResponsesApiTransport()
        kwargs = transport.build_kwargs(
            model="gpt-5.5",
            messages=[
                {"role": "system", "content": "sys"},
                {"role": "user", "content": "hi"},
            ],
            tools=[],
            session_id="rotated-1",
            cache_scope_id="root-sess",
            is_codex_backend=True,
        )
        assert kwargs["extra_headers"]["session_id"] == "rotated-1"
        # Routing header mirrors the body's scoped cache key.
        assert kwargs["extra_headers"]["x-client-request-id"] == kwargs[
            "prompt_cache_key"
        ]

    def test_xai_conv_id_uses_logical_scope(self):
        from agent.transports.codex import ResponsesApiTransport

        transport = ResponsesApiTransport()
        kwargs = transport.build_kwargs(
            model="grok-4",
            messages=[
                {"role": "system", "content": "sys"},
                {"role": "user", "content": "hi"},
            ],
            tools=[],
            session_id="rotated-1",
            cache_scope_id="root-sess",
            is_xai_responses=True,
        )
        assert kwargs["extra_headers"]["x-grok-conv-id"] == "root-sess"

    def test_chat_completions_prefers_cache_scope_id(self):
        from agent.transports.chat_completions import _add_prompt_cache_key

        messages = [{"role": "system", "content": "sys"}]

        def key(session_id, cache_scope_id=None):
            kwargs = {}
            _add_prompt_cache_key(
                kwargs,
                messages=messages,
                tools=None,
                supports_prompt_cache_key=True,
                session_id=session_id,
                cache_scope_id=cache_scope_id,
            )
            return kwargs.get("prompt_cache_key")

        assert key("root-sess", "root-sess") == key("rotated-1", "root-sess")
        assert key("rotated-1") != key("rotated-1", "root-sess")

    def test_cron_normalization_still_applies_to_scope(self):
        """cron_<job>_<ts> scopes still normalize per-fire timestamps away."""
        from agent.transports.codex import ResponsesApiTransport

        transport = ResponsesApiTransport()
        base = dict(
            model="gpt-5.5",
            messages=[
                {"role": "system", "content": "sys"},
                {"role": "user", "content": "hi"},
            ],
            tools=[],
        )
        k1 = transport.build_kwargs(
            **base,
            session_id="cron_backup_20260814_120000",
            cache_scope_id="cron_backup_20260814_120000",
        )
        k2 = transport.build_kwargs(
            **base,
            session_id="cron_backup_20260815_120000",
            cache_scope_id="cron_backup_20260815_120000",
        )
        assert k1["prompt_cache_key"] == k2["prompt_cache_key"]


class TestPerResponseRunNonceIsolation:
    """Issue #96570 — hosts that mint one physical session per RESPONSE.

    Hermes Studio group chat builds ``gc_run_<room>_<profile>_<name>_<uuid4hex>``
    for every reply and destroys it when the reply completes
    (``groupRuntimeSessionId``), so every conversation-affinity hint Hermes
    derives from that id is re-keyed on every reply. What is demonstrated here
    is the routing/affinity mechanism moving per response; no provider cache
    telemetry or billing outcome is measured or claimed.

    The normalizer cannot repair that from the id alone: a physical session id
    is an identity, and Hermes' public session API lets a client choose one
    freely (``POST /v1/sessions`` honors ``body["id"]``/``body["session_id"]``).
    These tests pin the isolation invariant that any future scope rule has to
    keep — collapsing a trailing token because it *looks* like per-run noise
    merges independent conversations, which is the failure class already
    recorded on #79017.
    """

    RUN = "gc_run_room42_default_Worker"
    RESPONSE_1 = f"{RUN}_5f2c1ab9d4e34f7a8b0c6d1e2f3a4b5c"
    RESPONSE_2 = f"{RUN}_9a7e3b1c05d24e6fb83a1c7d9e0f2a4b"

    SYS = [
        {"role": "system", "content": "sys"},
        {"role": "user", "content": "hi"},
    ]

    @staticmethod
    def _prompt_cache_key(session_id: str) -> str:
        from agent.transports.codex import ResponsesApiTransport

        return ResponsesApiTransport().build_kwargs(
            model="gpt-5.5",
            messages=[{"role": "system", "content": "same"}],
            tools=[],
            session_id=session_id,
        )["prompt_cache_key"]

    def test_external_uuid_identity_remains_isolated(self):
        """Two independent API-supplied ids may differ only in a trailing hex.

        ``POST /v1/sessions`` preserves a client-provided id verbatim, so a
        whole trailing 32-hex token is not per-run noise by construction.
        """
        first = "customer_chat_11111111111141118111111111111111"
        second = "customer_chat_22222222222242228222222222222222"

        assert _cache_scope_from_session_id(first) != _cache_scope_from_session_id(
            second
        )
        assert self._prompt_cache_key(first) != self._prompt_cache_key(second)

    def test_studio_truncation_does_not_merge_members(self):
        """Studio truncates the semantic prefix BEFORE appending the nonce.

        ``groupRuntimeSessionId`` slices its ``gc_run_<room>_<profile>_<name>``
        prefix to 96 characters and only then appends the per-response token,
        so two members of one room whose names diverge past that boundary are
        distinguished *only* by that token. Any rule that drops it merges two
        distinct agents onto one affinity key.
        """
        room = "mabc1234qwerty"
        profile = "default"
        common_name = "A" * 70

        first = (
            f"gc_run_{room}_{profile}_{common_name}Worker"[:96]
            + "_11111111111141118111111111111111"
        )
        second = (
            f"gc_run_{room}_{profile}_{common_name}Reviewer"[:96]
            + "_22222222222242228222222222222222"
        )

        assert first != second
        assert _cache_scope_from_session_id(first) != _cache_scope_from_session_id(
            second
        )

    def test_cron_normalization_stays_the_only_carve_out(self):
        """The one accepted exception: cron's per-fire timestamp (#51395)."""
        assert (
            _cache_scope_from_session_id("cron_backup_20260814_120000")
            == "cron_backup"
        )
        assert (
            _cache_scope_from_session_id(self.RESPONSE_1) == self.RESPONSE_1
        )


    def test_distinct_ids_keep_distinct_affinity_keys(self):
        """Every affinity surface isolates two distinct physical ids.

        This is the isolation invariant restated at the wire layer, and it is
        also the reported symptom: Studio hands these two ids to the same
        logical conversation, so the routing/affinity key moves per response.

        It stays true after #96811. The logical identity is supplied one layer
        up — ``cache_scope_id`` here, the ambient conversation context for the
        provider profiles — and these call sites pass neither, exactly as an
        undeclared conversation would.
        """
        from agent.transports.chat_completions import _add_prompt_cache_key
        from agent.transports.codex import ResponsesApiTransport

        transport = ResponsesApiTransport()
        base = dict(model="gpt-5.5", messages=self.SYS, tools=[])
        assert (
            transport.build_kwargs(**base, session_id=self.RESPONSE_1)[
                "prompt_cache_key"
            ]
            != transport.build_kwargs(**base, session_id=self.RESPONSE_2)[
                "prompt_cache_key"
            ]
        )

        xai = dict(model="grok-4", messages=self.SYS, tools=[], is_xai_responses=True)
        assert (
            transport.build_kwargs(**xai, session_id=self.RESPONSE_1)["extra_headers"][
                "x-grok-conv-id"
            ]
            != transport.build_kwargs(**xai, session_id=self.RESPONSE_2)[
                "extra_headers"
            ]["x-grok-conv-id"]
        )

        def chat_key(session_id):
            kwargs: dict = {}
            _add_prompt_cache_key(
                kwargs,
                messages=[{"role": "system", "content": "sys"}],
                tools=None,
                supports_prompt_cache_key=True,
                session_id=session_id,
            )
            return kwargs.get("prompt_cache_key")

        assert chat_key(self.RESPONSE_1) != chat_key(self.RESPONSE_2)

    @pytest.mark.parametrize("profile_name", ["openrouter", "nous"])
    def test_distinct_ids_keep_distinct_provider_sticky_keys(self, profile_name):
        """OpenRouter/Nous route by this key, and it isolates distinct ids.

        Same invariant as above on the sticky-routing surface: two ids of one
        Studio conversation re-key it on every reply, and a declared logical
        identity would arrive through the conversation contextvar, not from
        re-reading this id.
        """
        from agent.portal_tags import (
            reset_conversation_context,
            set_conversation_context,
        )
        from providers import get_provider_profile

        profile = get_provider_profile(profile_name)
        keys = []
        for session_id in (self.RESPONSE_1, self.RESPONSE_2):
            token = set_conversation_context(session_id)
            try:
                keys.append(
                    profile.build_extra_body(session_id=session_id)["session_id"]
                )
            finally:
                reset_conversation_context(token)

        assert keys[0] != keys[1]
