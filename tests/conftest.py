"""Shared fixtures for the hermes-agent test suite.

Hermetic-test invariants enforced here (see AGENTS.md for rationale):

1. **No credential env vars.** All provider/credential-shaped env vars
   (ending in _API_KEY, _TOKEN, _SECRET, _PASSWORD, _CREDENTIALS, etc.)
   are unset before every test. Local developer keys cannot leak in.
2. **Isolated Hermes homes.** HERMES_HOME and the platform-default root
   resolve inside a per-test tempdir. Profile/root resolution can inspect
   both without probing production state. HOME and Path.home() stay intact
   for subprocesses and non-Hermes paths. Explicit test overrides still win.
3. **Deterministic runtime.** TZ=UTC, LANG=C.UTF-8, PYTHONHASHSEED=0.
4. **No HERMES_SESSION_* inheritance** — a calling shell's session
   variables must not leak into tests.

These invariants make the local test run match CI closely. Gaps that
remain (CPU count, worker count) are addressed by the canonical
test runner at ``scripts/run_tests.sh``.
"""

import asyncio
import atexit
import importlib
import os
import shutil
import sys
import tempfile
from pathlib import Path

import pytest

# Ensure project root is importable
PROJECT_ROOT = Path(__file__).parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# ── Sandbox HERMES_HOME before ANY test module is imported ──────────────────
# A module that calls `setup_logging()` at MODULE level resolves
# `get_hermes_home()` and attaches rotating file handlers to the ROOT logger.
# So merely importing it - directly or transitively - points the whole pytest session's logging at the operator's
# real `~/.hermes/logs/agent.log` and `errors.log`.
#
# The `_isolate_env` fixture below also sandboxes HERMES_HOME, but fixtures run
# AFTER collection imports test modules, by which point the handler already
# holds an absolute path to the real log. Measured on a live install: 126
# warnings in the operator's agent.log came from test runs - enough noise to make genuine warnings hard to find.
#
# conftest is imported before any test module, so setting it here closes that
# window. The per-test fixture still applies for everything after import.
#
# ORDER MATTERS: the real-home tripwire (further down) must know the REAL
# Hermes root — capture it BEFORE the sandbox rewires HERMES_HOME, otherwise
# it would point at the throwaway tempdir and stop protecting the operator's
# actual ~/.hermes (#69385).
_PRE_SANDBOX_HERMES_HOME = os.environ.get("HERMES_HOME", "")

# Capture before any test fixture can override Path.home()/LOCALAPPDATA.
from hermes_constants import _get_platform_default_hermes_home

_NATIVE_HERMES_PARENT = _get_platform_default_hermes_home().parent


def _real_platform_state_root() -> Path | None:
    """The REAL platform-default Hermes root. Avoids ``Path.home()`` /
    ``hermes_constants`` (tests monkeypatch Path.home to a tempdir); ``expanduser``
    reads HOME/passwd, which the conftest never rewrites."""
    try:
        home = Path(os.path.expanduser("~"))
        if sys.platform == "win32":
            base = os.environ.get("LOCALAPPDATA", "").strip()
            root = Path(base) / "hermes" if base else home / "AppData" / "Local" / "hermes"
        else:
            root = home / ".hermes"
        return root.resolve()
    except Exception:
        return None


def _hermes_home_points_at_production(value: str) -> bool:
    """True when a pre-set HERMES_HOME resolves to the real production root.

    Gateway-launched shells (and developer shells that ``export
    HERMES_HOME=~/.hermes``) hand pytest the PRODUCTION home. Historically
    the session sandbox below honored any pre-set value, so collection-time
    imports (logging handlers) froze paths inside the real ``~/.hermes``.
    Only a genuinely custom (non-production) HERMES_HOME is honored now.
    """
    if not value:
        return True
    try:
        # The platform-default root, not a hardcoded ``~/.hermes``: Windows installs live under
        # ``%LOCALAPPDATA%\hermes``, and a dev shell exporting that path used to be honored as
        # "custom", pinning import-time paths to the live install (#112692).
        resolved = Path(value).expanduser().resolve()
        real_root = _real_platform_state_root() or (Path.home() / ".hermes").resolve()
    except Exception:
        return True
    if resolved == real_root:
        return True
    # Profile home directly under the production root: <root>/profiles/<name>
    return resolved.parent.name == "profiles" and resolved.parent.parent == real_root


# ``import hermes_bootstrap`` (transitively: any entry-point module) runs
# ``export_scratch_tmp_env()``, which points TMPDIR/TMP/TEMP at
# ``<HERMES_HOME>/cache/scratch`` unless a temp var is already set — and a
# Hermes-launched shell (agent terminal, ``hermes`` child) arrives with that
# redirect already applied, tagged by HERMES_SCRATCH_DIR. Either way the tmp
# root ends up INSIDE a guarded real home (the operator's, or a custom one
# honored below), so the session sandbox, pytest's basetemp and every
# ``tempfile`` default in the code under test trip the real-home guard. Strip
# Hermes' own export (the marker tells it apart from a user-set var), and
# relocate even user-set temp directories inside a guarded home. Pin the
# system default so the import-time hook stays a no-op. The parallel runner
# exports its own disk-backed TMPDIR anyway.
from hermes_constants import SCRATCH_DIR_MARKER_ENV, SCRATCH_TMP_ENV_VARS

_HERMES_EXPORTED_TMP = os.environ.get(SCRATCH_DIR_MARKER_ENV, "")
if _HERMES_EXPORTED_TMP:
    for _key in SCRATCH_TMP_ENV_VARS:
        if os.environ.get(_key, "").strip() == _HERMES_EXPORTED_TMP:
            del os.environ[_key]
    del os.environ[SCRATCH_DIR_MARKER_ENV]

_real_test_root = _real_platform_state_root() or (Path.home() / ".hermes").resolve()
_guarded_tmp_roots = [_real_test_root]
_custom_test_home = os.environ.get("HERMES_HOME")
if _custom_test_home:
    _guarded_tmp_roots.append(Path(_custom_test_home).expanduser().resolve())
for _key in SCRATCH_TMP_ENV_VARS:
    _value = os.environ.get(_key)
    if _value:
        _path = Path(_value).expanduser().resolve()
        if any(_path.is_relative_to(_root) for _root in _guarded_tmp_roots):
            del os.environ[_key]
tempfile.tempdir = None  # re-resolve after stripping guarded temp directories
os.environ.setdefault("TMPDIR", tempfile.gettempdir())

if _hermes_home_points_at_production(os.environ.get("HERMES_HOME", "")):
    _SESSION_HERMES_HOME = tempfile.mkdtemp(prefix="hermes-test-home-")
    os.environ["HERMES_HOME"] = _SESSION_HERMES_HOME
    # Marker for re-imported conftest module bodies (xdist workers exec this
    # file more than once): the second import sees the already-redirected
    # sandbox in the env and must not register it as a guarded "real" root.
    os.environ["HERMES_TEST_SANDBOX_HOME"] = _SESSION_HERMES_HOME
    atexit.register(shutil.rmtree, _SESSION_HERMES_HOME, True)

# PYTHONPYCACHEPREFIX is a bytecode-mirror escape hatch: when set (the
# bundled desktop app exports it as %LOCALAPPDATA%\hermes\pycache),
# importlib/pytest write .pyc files to <prefix>/<absolute source path>
# instead of next to the sources. Un-scrubbed, that mirror lands under
# the REAL hermes home and trips the real-home tripwire on any module
# imported after sandboxing (test_find_shell was the first to bite).
# Clear it so bytecode goes back beside the (already sandboxed) sources.
os.environ.pop("PYTHONPYCACHEPREFIX", None)
try:
    sys.pycache_prefix = None
except AttributeError:
    pass

# Lazy-install kill-switch, set before any test module is imported. The per-test
# fixture below sets it too, but collection runs first: agent/bedrock_adapter.py
# calls lazy_deps.ensure() at import time, so collecting a file that imports it
# ran a real `uv pip install boto3` into the shared venv while other files raced
# on whether botocore was importable yet.
os.environ["HERMES_DISABLE_LAZY_INSTALLS"] = "1"

#: HERMES_HOME as it stood when conftest was imported - i.e. before any test
#: module could import code that configures logging. Recorded so the guard in
#: tests/test_log_isolation.py can assert the sandbox existed AT THAT MOMENT.
#: Reading os.environ from inside a test is useless here: the per-test
#: `_isolate_env` fixture has sandboxed it by then, so the check would pass
#: even with this block removed.
HERMES_HOME_AT_CONFTEST_IMPORT = os.environ.get("HERMES_HOME", "")

# ── File-level scheduling isolation ──────────────────────────────────────────
# Tests run via ``scripts/run_tests.sh``, which runs the per-file runner
# (``scripts/run_tests_parallel.py``) on every host: every file in its own
# freshly-spawned ``python -m pytest <file>`` subprocess — cross-file state
# leakage is impossible. Intra-file ordering is the test author's
# responsibility on every host — if test A in foo.py mutates state that
# test B in foo.py reads, that's a real bug to fix in the file (it would
# also bite anyone running ``pytest tests/foo.py`` directly).
#
# See ``scripts/run_tests.sh`` for the runner.


# Topic modules split out to keep this file under the size gate. They are
# imported rather than listed in ``pytest_plugins``: this is not the rootdir
# conftest (that is the repo root), and pytest fails a run that loads a
# non-root conftest carrying ``pytest_plugins`` after startup (e.g. ``pytest .``).
# Fixtures imported here register exactly as if they were defined here.
from tests._fixtures.env_filter import _HERMES_BEHAVIORAL_VARS, _looks_like_credential
from tests._fixtures.live_system_guard import (  # noqa: F401 — _live_system_guard registers here
    _LIVE_SYSTEM_GUARD_BYPASS_MARK,
    _live_system_guard,
)
from tests._fixtures.platform_gating import _platforms_gate_reason, _reject_contradictory_platform_marks


@pytest.fixture(autouse=True)
def _hermetic_environment(tmp_path, monkeypatch):
    """Blank out all credential/behavioral env vars so local and CI match.

    Also redirects HOME and HERMES_HOME to per-test tempdirs so code that
    reads ``~/.hermes/*`` can't touch the real one, and pins TZ/LANG so
    datetime/locale-sensitive tests are deterministic.
    """
    # 1. Blank every credential-shaped env var that's currently set.
    for name in list(os.environ.keys()):
        if _looks_like_credential(name):
            monkeypatch.delenv(name, raising=False)

    # 2. Blank behavioral HERMES_* vars that could change test semantics.
    for name in _HERMES_BEHAVIORAL_VARS:
        monkeypatch.delenv(name, raising=False)

    # 3. Isolate both inputs to profile/root resolution. HERMES_HOME alone
    #    is insufficient: get_default_hermes_root() resolves the native root
    #    too, to distinguish standard profiles from custom deployments.
    #    Patch only the Hermes default, not HOME/Path.home(). Subprocesses need
    #    a stable HOME. Hardcoded real-home I/O must still trip the guard.
    import hermes_constants

    platform_default = hermes_constants._get_platform_default_hermes_home

    def isolated_platform_default() -> Path:
        root = platform_default()
        # Explicit Path.home()/LOCALAPPDATA overrides in individual tests
        # still select their own layout. Suffix changes retain their name.
        return tmp_path / root.name if root.parent == _NATIVE_HERMES_PARENT else root

    monkeypatch.setattr(
        hermes_constants, "_get_platform_default_hermes_home", isolated_platform_default
    )
    fake_hermes_home = tmp_path / "hermes_test"
    fake_hermes_home.mkdir()
    monkeypatch.setenv("HERMES_HOME", str(fake_hermes_home))
    # A test that pins the process home (hermes_constants.pin_process_hermes_home) must not
    # leak that module-global into the next test's routed-profile decisions.
    try:
        import hermes_constants as _hc
        monkeypatch.setattr(_hc, "_PINNED_PROCESS_HERMES_HOME", None, raising=False)
    except Exception:
        pass
    # 3b. Multi-profile hosting is a process-global latch (``set_multiplex_active`` and the
    #     launch-env snapshot flip once and stay). A test that routes one RPC/request to a named
    #     profile would otherwise leave every later test in the file fail-closed (unscoped
    #     ``get_env_value`` in a test body raises). Reset the latch per test.
    secret_scope_mod = sys.modules.get("agent.secret_scope")
    if secret_scope_mod is not None and hasattr(secret_scope_mod, "_MULTIPLEX_ACTIVE"):
        monkeypatch.setattr(secret_scope_mod, "_MULTIPLEX_ACTIVE", False)
    if secret_scope_mod is not None and hasattr(secret_scope_mod, "_AUTO_PINNED_HOME"):
        monkeypatch.setattr(secret_scope_mod, "_AUTO_PINNED_HOME", None)

    # 4. Deterministic locale / timezone / hashseed. CI runs in UTC with
    #    C.UTF-8 locale; local dev often doesn't. Pin everything.
    monkeypatch.setenv("TZ", "UTC")
    monkeypatch.setenv("LANG", "C.UTF-8")
    monkeypatch.setenv("LC_ALL", "C.UTF-8")
    monkeypatch.setenv("PYTHONHASHSEED", "0")

    # 4b. Disable AWS IMDS lookups. Without this, any test that ends up
    #     calling has_aws_credentials() / resolve_aws_auth_env_var()
    #     (e.g. provider auto-detect, status command, cron run_job) burns
    #     ~2s waiting for the metadata service at 169.254.169.254 to time
    #     out. Tests don't run on EC2 — IMDS is always unreachable here.
    monkeypatch.setenv("AWS_EC2_METADATA_DISABLED", "true")
    monkeypatch.setenv("AWS_METADATA_SERVICE_TIMEOUT", "1")
    monkeypatch.setenv("AWS_METADATA_SERVICE_NUM_ATTEMPTS", "1")
    # Tirith auto-installs from GitHub when enabled and missing. Unit tests
    # should never perform that implicit network/bootstrap path; Tirith-specific
    # tests opt back in by patching the security config directly.
    monkeypatch.setenv("TIRITH_ENABLED", "false")
    # On-demand extras (pm.sync_venv) install mid-test-run by design —
    # _allow_lazy_installs() fails open for users. Unit tests must never reach
    # pip/the network: with the SDK absent, any agent init whose tool checks
    # touch a lazy feature (e.g. check_tts_requirements →
    # ensure("tts.elevenlabs")) spawns a real pip install — which hangs to the
    # suite timeout under tests that set fake proxy env vars. The kill-switch
    # makes ensure() raise FeatureUnavailable immediately instead.
    # extras tests override this var in both directions.
    monkeypatch.setenv("HERMES_DISABLE_LAZY_INSTALLS", "1")

    # 5. Reset plugin singleton so tests don't leak plugins from
    #    ~/.hermes/plugins/ (which, per step 3, is now empty — but the
    #    singleton might still be cached from a previous test). A
    #    sys.modules probe, not an import: a test that never loaded the
    #    plugin manager has nothing to reset.
    _plugins_mod = sys.modules.get("openchia_cli.plugins")
    if _plugins_mod is not None and hasattr(_plugins_mod, "_reset_plugin_managers_for_tests"):
        monkeypatch.setattr(_plugins_mod, "_plugin_manager", None)
        _plugins_mod._reset_plugin_managers_for_tests()

    # Explicitly clear provider-specific base URL overrides that don't match
    # the generic credential-shaped env-var filter above.
    monkeypatch.delenv("GMI_API_KEY", raising=False)
    monkeypatch.delenv("GMI_BASE_URL", raising=False)


# Backward-compat alias — old tests reference this fixture name. Keep it
# as a no-op wrapper so imports don't break.
@pytest.fixture(autouse=True)
def _isolate_hermes_home(_hermetic_environment):
    """Alias preserved for any test that yields this name explicitly."""
    return None


@pytest.fixture(autouse=True)
def _reset_foreground_exit_fence():
    """A test that drives a hard-exit path raises the one-way foreground-spawn fence; lower it after."""
    yield
    if (base := sys.modules.get("tools.environments.base")) is not None:
        base._exit_fenced = False


@pytest.fixture(autouse=True)
def _neutralize_git_safe_directory_read(request, monkeypatch):
    """Skip the ``git config --get-all safe.directory`` pre-read in ``noninteractive_git_env()``.

    Many tests fake ``subprocess.run``/``Popen`` with a fixed sequence of expected git calls;
    the pre-read is an extra spawn that would trip them. Tests of the carve-out itself opt in
    with ``@pytest.mark.real_safe_directory``.
    """
    if request.node.get_closest_marker("real_safe_directory"):
        return
    try:
        from openchia_cli import _subprocess_compat
    except Exception:
        return
    monkeypatch.setattr(_subprocess_compat, "_user_safe_directories", lambda base_env: [], raising=False)


@pytest.fixture(autouse=True)
def _neutralize_webbrowser(monkeypatch):
    """Record browser-open attempts instead of opening real browser windows."""
    import webbrowser as _webbrowser

    opened: list[object] = []

    def _record(url=None, *_args, **_kwargs):
        opened.append(url)
        return True

    class _RecordingBrowser:
        def open(self, url, *_args, **_kwargs):
            return _record(url)

        def open_new(self, url, *_args, **_kwargs):
            return _record(url)

        def open_new_tab(self, url, *_args, **_kwargs):
            return _record(url)

    browser = _RecordingBrowser()

    for name in ("open", "open_new", "open_new_tab"):
        monkeypatch.setattr(_webbrowser, name, _record, raising=False)
    monkeypatch.setattr(_webbrowser, "get", lambda *_args, **_kwargs: browser)

    return opened


@pytest.fixture(autouse=True)
def _neutralize_macos_keychain_creds(request, monkeypatch):
    """Default Anthropic credential resolution away from the real macOS Keychain."""
    if request.node.get_closest_marker(_ALLOW_MACOS_KEYCHAIN_MARK):
        return None

    try:
        _mod = importlib.import_module("agent.anthropic_credentials")
    except Exception:
        return None
    monkeypatch.setattr(
        _mod,
        "_read_claude_code_credentials_from_keychain",
        lambda *_args, **_kwargs: None,
        raising=False,
    )
    # The #98334 refresh write also mirrors into the Keychain; keep that out of
    # the real store in any test that hasn't explicitly opted in.
    monkeypatch.setattr(
        _mod,
        "_mirror_claude_code_credentials_to_keychain",
        lambda *_args, **_kwargs: None,
        raising=False,
    )
    return None


# ── Module-level state reset — replaced by per-file process isolation ───────
#
# ``scripts/run_tests_parallel.py`` runs each test FILE in its own freshly
# spawned pytest subprocess, so heavy co-scheduling pollution (module-level
# dicts / sets / ContextVars shared by many files) cannot cross file
# boundaries at all. Within a single file, ordering is the author's
# responsibility. If your tests in the same file share mutable state, either
# reset it explicitly in a fixture or split them across files.
#
# The skill ``test-suite-cascade-diagnosis`` documents the cascade patterns
# this replaces; the running example was ``test_command_guards`` failing
# 12/15 CI runs because ``tools.approval._session_approved`` carried
# approvals from one test's session into another's.


@pytest.fixture()
def tmp_dir(tmp_path):
    """Provide a temporary directory that is cleaned up automatically."""
    return tmp_path


@pytest.fixture()
def mock_config():
    """Return a minimal hermes config dict suitable for unit tests."""
    return {
        "model": "test/mock-model",
        "toolsets": ["terminal", "file"],
        "max_turns": 10,
        "terminal": {
            "backend": "local",
            "cwd": "/tmp",
            "timeout": 30,
        },
        "compression": {"enabled": False},
        "memory": {"memory_enabled": False, "user_profile_enabled": False},
        "command_allowlist": [],
    }


# ── Per-test timeout — handled by the isolation plugin ─────────────────────
#
# The subprocess-per-test plugin enforces the configured ``isolate_timeout``
# ini key by terminating the child if it overruns. The old SIGALRM-based
# fixture (POSIX-only, didn't work on Windows) is gone.


@pytest.fixture(autouse=True)
def _ensure_current_event_loop(request):
    """Provide a default event loop for sync tests that call get_event_loop().

    Python 3.11+ no longer guarantees a current loop for plain synchronous tests.
    Some tests still use asyncio.get_event_loop().run_until_complete(...).
    Ensure they always have a usable loop without interfering with pytest-asyncio's
    own loop management for @pytest.mark.asyncio tests.

    On Python 3.12+, ``asyncio.get_event_loop_policy().get_event_loop()`` with no
    *running* loop emits DeprecationWarning; skip that path and install a fresh
    loop via ``new_event_loop()`` instead.
    """
    if request.node.get_closest_marker("asyncio") is not None:
        yield
        return

    loop = None
    try:
        loop = asyncio.get_running_loop()
    except RuntimeError:
        pass

    if loop is None and sys.version_info < (3, 12):
        try:
            loop = asyncio.get_event_loop_policy().get_event_loop()
        except RuntimeError:
            loop = None

    created = loop is None or loop.is_closed()
    if created:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

    try:
        yield
    finally:
        if created and loop is not None:
            try:
                loop.close()
            finally:
                asyncio.set_event_loop(None)


_ALLOW_MACOS_KEYCHAIN_MARK = "allow_macos_keychain"


def _relocate_basetemp_outside_operator_home(config) -> None:
    """Move pytest's basetemp out of the operator's platform-native Hermes home.

    Every per-test sandbox is ``<basetemp>/.../hermes_test``. ``get_default_hermes_root()``
    prefers the platform-native home whenever ``HERMES_HOME`` sits *under* it, so a basetemp
    inside ``~/.hermes`` (or ``%LOCALAPPDATA%\\hermes``, where ``TEMP`` commonly lives on
    Windows) turns the sandbox back into the live install and ``get_profile_dir("default")``
    writes fixtures over the operator's config.yaml / .env / MEMORY.md (#111101).
    """
    from hermes_constants import _get_platform_default_hermes_home

    native = _get_platform_default_hermes_home().resolve()
    factory = config._tmp_path_factory
    given = factory._given_basetemp
    candidate = given if given is not None else Path(
        os.environ.get("PYTEST_DEBUG_TEMPROOT") or tempfile.gettempdir()
    )
    if not candidate.resolve().is_relative_to(native):
        return
    # The system temp dir may itself be inside the home (Windows TEMP under the
    # Hermes home). The repo is no escape either: the default install checks it
    # out *inside* the home (~/.hermes/hermes-agent). The relocated basetemp goes
    # into ONE prunable root outside the home, never loose into the operator's
    # $HOME (123 ``hermes-pytest-basetemp-*`` dirs piled up there in a day, one per
    # test file the per-file runner spawned). It is removed when this pytest exits
    # and, for runs that were killed before that, swept once it is 24h idle.
    safe = Path(tempfile.mkdtemp(prefix="b-", dir=_pytest_disk_temp_root(native)))
    assert not safe.resolve().is_relative_to(native), (
        f"pytest basetemp {safe} still resolves inside the operator's Hermes home {native}; "
        "refusing to run the suite against the live install (pass --basetemp outside it)"
    )
    factory._given_basetemp = safe
    config.option.basetemp = str(safe)
    config._hermes_relocated_basetemp = safe


def _pytest_disk_temp_root(native: Path) -> Path:
    """The root for relocated basetemps: the disk-backed runner root when the host has
    one (``scripts/run_tests_parallel.py::_runner_scratch_root``), else a plain (not
    dot-prefixed — hidden-dir search tests would see every fixture as hidden) sibling of
    the native home. Entries idle for a day are swept on the way in."""
    from hermes_constants_scratch import prune_idle_entries

    if os.name != "nt" and os.path.isdir("/var/tmp"):  # no-tmp: ok — disk-backed FHS root
        root = Path("/var/tmp/hermes-pytest")  # no-tmp: ok — /var/tmp is disk-backed by FHS, never tmpfs
    else:
        root = native.parent / "hermes-pytest"
    root.mkdir(parents=True, exist_ok=True)
    prune_idle_entries(root, 24, frozenset())
    return root


def _remove_relocated_basetemp(config) -> None:
    safe = getattr(config, "_hermes_relocated_basetemp", None)
    if safe is not None:
        shutil.rmtree(safe, ignore_errors=True)


def pytest_unconfigure(config):  # noqa: D401 — pytest hook
    _remove_relocated_basetemp(config)


@pytest.hookimpl(trylast=True)  # after _pytest.tmpdir has built config._tmp_path_factory
def pytest_configure(config):  # noqa: D401 — pytest hook
    """Register markers used by hermetic conftest."""
    _relocate_basetemp_outside_operator_home(config)
    config.addinivalue_line(
        "markers",
        f"{_LIVE_SYSTEM_GUARD_BYPASS_MARK}: bypass the live-system guard "
        "(only for tests that genuinely need real os.kill / subprocess "
        "behaviour — e.g. PTY tests that signal their own child).",
    )
    config.addinivalue_line(
        "markers", "allow_real_home_io: explicitly bypass the test-only home I/O guard."
    )
    config.addinivalue_line(
        "markers", "real_release_channels: keep the real R2 channel reader (no local source-branch stub)."
    )
    config.addinivalue_line(
        "markers",
        "real_safe_directory: run the real `git config --get-all safe.directory` pre-read in "
        "noninteractive_git_env() (autouse fixture otherwise stubs it to no entries).",
    )
    config.addinivalue_line(
        "markers",
        "platforms(*specs, arch=None, arch_negate=False): run only on hosts "
        "matching at least one spec — linux/macos/windows/posix/any, "
        "'not X' negation, optional arch filter (e.g. arch='arm64')",
    )
    config.addinivalue_line(
        "markers",
        "platforms(*specs, arch=None, arch_negate=False): run only on hosts "
        "matching at least one spec — linux/macos/windows/posix/any, "
        "'not X' negation, optional arch filter (e.g. arch='arm64')",
    )
    config.addinivalue_line(
        "markers",
        f"{_ALLOW_MACOS_KEYCHAIN_MARK}: allow a test to exercise the macOS "
        "Keychain credential reader with its own subprocess/platform mocks.",
    )
    config.addinivalue_line(
        "markers",
        "require_symlinks: skip the test if symbolic links cannot be "
        "created in the current environment (needs admin/developer mode "
        "on Windows).",
    )
    # NOTE: platforms("linux") / platforms("macos") / platforms("windows") are declared in
    # pyproject.toml's ``markers`` list, not here — they are part of the
    # project's public marker vocabulary (``pytest --markers``, and the CI
    # lanes select on them), whereas the marks above are conftest-internal
    # guards. Declaring them in both places just meant two descriptions that
    # could drift apart.

    # The pyproject addopts pin ``--timeout-method=signal`` relies on
    # ``signal.SIGALRM``, which does not exist on Windows — pytest-timeout
    # raises AttributeError at timer setup and the whole run aborts before any
    # test executes. Fall back to the thread-based timer on Windows so the
    # suite runs natively there (POSIX keeps the more reliable signal method).
    if sys.platform == "win32" and getattr(config.option, "timeout_method", None) == "signal":
        config.option.timeout_method = "thread"


_symlink_supported_cache = None


def _check_symlink_support() -> bool:
    global _symlink_supported_cache
    if _symlink_supported_cache is not None:
        return _symlink_supported_cache

    try:
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "src"
            src.touch()
            lnk = Path(d) / "lnk"
            lnk.symlink_to(src)
            _symlink_supported_cache = True
            return True
    except OSError:
        _symlink_supported_cache = False
        return False


def pytest_runtest_setup(item):
    if item.get_closest_marker("require_symlinks"):
        if not _check_symlink_support():
            pytest.skip(
                "Environment does not support symbolic links "
                "(requires admin/developer mode on Windows)"
            )


def pytest_collection_modifyitems(config, items):  # noqa: D401 — pytest hook
    """Apply host-OS gating.

    A test marked ``platforms(...)`` runs only on hosts its specs match. See
    the block comment in ``tests/_fixtures/platform_gating.py`` for why these
    tests are skipped rather than run against a patched ``sys.platform``.
    """
    _reject_contradictory_platform_marks(items)

    # platforms() gating: skip items whose specs exclude this host. The skip
    # markers (not -m expressions) are the authoritative host filter on
    # every lane, so a lane selects with plain ``-m platforms`` and lets the
    # specs decide per-test.
    for item in items:
        reason = _platforms_gate_reason(item)
        if reason is not None:
            item.add_marker(pytest.mark.skip(reason=reason))


# ── Real-home tripwire (universal read/write guard) ──────────────────────────
# The hermetic sandbox redirects get_hermes_home(), but TWO escape classes
# remain: (a) code hardcoding Path.home()/".hermes" (the exact restatement
# class AGENTS.md bans — the Path.home()/.hermes/profiles bug the 2026-09-03
# deployment review caught in pm/plugins_state.py), and (b) imports freezing
# real-home paths before fixtures run. This covers EVERY file operation: any open()/mkdir/stat-family
# call resolving under the REAL hermes root fails the test immediately
# with a message naming the path — reads AND writes (a read of production
# state is as much a leak as a write: it drags fixture rows and real config
# into test assertions).
#
# The real root is captured at conftest import (pre-sandbox), honoring a
# genuinely-custom pre-set HERMES_HOME (_hermes_home_points_at_production
# governs which values count).
_REAL_HERMES_ROOT_CANDIDATES: list[Path] = []


def _capture_real_hermes_root() -> list[Path]:
    """The real root(s) to refuse: the default ~/.hermes plus a pre-sandbox
    custom HERMES_HOME when one was set. Both are guarded — the default
    because hardcoded restatements hit it; the custom one because
    deployment-shaped tests (Docker /opt/data) must not touch the operator's
    real custom root either."""
    import platform

    roots: list[Path] = []
    try:
        default_root = (Path.home() / ".hermes").resolve()
        roots.append(default_root)
    except Exception:
        pass
    # native-Windows default: %LOCALAPPDATA%\hermes (get_hermes_home's
    # platform-native path) — guard it too
    localappdata = os.environ.get("LOCALAPPDATA", "")
    if localappdata:
        try:
            win_root = (Path(localappdata) / "hermes").resolve()
            if win_root not in roots:
                roots.append(win_root)
        except Exception:
            pass
    if _PRE_SANDBOX_HERMES_HOME and not _hermes_home_points_at_production(
        _PRE_SANDBOX_HERMES_HOME
    ):
        try:
            custom = Path(_PRE_SANDBOX_HERMES_HOME).expanduser().resolve()
            # The live session sandbox is test-owned, never a guarded root
            # (a re-imported conftest body sees it as _PRE_SANDBOX_HERMES_HOME).
            sandbox = os.environ.get("HERMES_TEST_SANDBOX_HOME", "")
            if sandbox and custom == Path(sandbox).expanduser().resolve():
                return roots
            if custom not in roots:
                roots.append(custom)
        except Exception:
            pass
    return roots


_REAL_HERMES_ROOT_CANDIDATES = _capture_real_hermes_root()


@pytest.fixture(autouse=True)
def _forbid_real_hermes_home_io(monkeypatch, request):
    """Guard Python file/metadata/deletion calls and SQLite against real state.

    Native libraries and subprocesses still need their own temporary-home
    contracts. The opt-out is for explicit guard tests, never implicit repair.
    """
    if request.node.get_closest_marker("allow_real_home_io"):
        return
    from tests.home_io_guard import HomeIOGuard

    HomeIOGuard(lambda: _REAL_HERMES_ROOT_CANDIDATES).install(monkeypatch)


@pytest.fixture
def real_bash() -> str:
    """A bash that runs shell scripts: on the Windows runners PATH resolves ``bash`` to
    System32's WSL launcher, which prints a UTF-16 "no installed distributions" notice and
    exits 1. Prefer Git for Windows' bash there; elsewhere the PATH one is real."""
    found = shutil.which("bash")
    if sys.platform == "win32" and (
            not found or any(marker in found.lower() for marker in ("system32", "windowsapps"))):
        for rel in (("Git", "bin", "bash.exe"), ("Git", "usr", "bin", "bash.exe")):
            candidate = Path(os.environ.get("ProgramFiles", r"C:\Program Files")).joinpath(*rel)
            if candidate.exists():
                return str(candidate)
    return found or "bash"
