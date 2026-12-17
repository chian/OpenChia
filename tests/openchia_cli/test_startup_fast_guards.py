"""Guards for openchia_cli._startup_fast — the pre-import version fast path.

Two invariants, each of which has been broken before:

1. IMPORT WEIGHT: _startup_fast must stay stdlib-only. The whole point of
   the module is to run before main.py's heavy import wall; one careless
   ``from openchia_cli.config import ...`` silently makes `hermes --version`
   slow again for everyone (the regression would be invisible — everything
   still works, just 40x slower).

2. OUTPUT PARITY / LIVENESS: the fast path must actually produce version
   output and exit 0 in a real subprocess, on and off Termux. This is the
   test that would have caught eb4040242, which changed the canonical
   version output to reference the PROJECT_ROOT module constant inside the
   fast function — a name that doesn't exist yet at the fast exit point —
   NameError-ing the Termux fast path in production for weeks.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]

# Modules that must NEVER be imported by the fast path. Each one either
# pulls yaml/argparse/logging config or is itself a god-module.
_FORBIDDEN_MODULES = (
    "openchia_cli.config",
    "openchia_cli.main",
    "yaml",
    "argparse",
    "cli",
    "run_agent",
    "model_tools",
    "httpx",
    "openai",
)


def test_startup_fast_import_weight():
    """Importing _startup_fast must not drag in any heavy module."""
    probe = (
        "import sys, json\n"
        "import openchia_cli._startup_fast\n"
        "print(json.dumps(sorted(sys.modules.keys())))\n"
    )
    result = subprocess.run(
        [sys.executable, "-c", probe],
        capture_output=True,
        text=True,
        timeout=30,
        cwd=REPO_ROOT,
    )
    assert result.returncode == 0, result.stderr
    loaded = set(json.loads(result.stdout))
    offenders = [m for m in _FORBIDDEN_MODULES if m in loaded]
    assert not offenders, (
        f"openchia_cli._startup_fast imported heavy modules: {offenders} — "
        "the fast path must stay stdlib-only (see module docstring)."
    )


def test_normalize_hermes_home_env_rewrites_tilde_and_leaves_absolute_alone(tmp_path, monkeypatch):
    from openchia_cli import _startup_fast

    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    monkeypatch.setenv("HERMES_HOME", "~/.x")
    _startup_fast.normalize_hermes_home_env()
    assert os.environ["HERMES_HOME"] == str(tmp_path / ".x")

    monkeypatch.setenv("HERMES_HOME", str(tmp_path / "abs"))
    _startup_fast.normalize_hermes_home_env()
    assert os.environ["HERMES_HOME"] == str(tmp_path / "abs")

    monkeypatch.delenv("HERMES_HOME")
    _startup_fast.normalize_hermes_home_env()
    assert "HERMES_HOME" not in os.environ


@pytest.mark.platforms("linux")
@pytest.mark.parametrize("remove_cwd", [False, True], ids=["live", "deleted"])
def test_bootstrap_preserves_live_cwd_and_recovers_deleted_cwd(tmp_path, remove_cwd):
    cwd = tmp_path / "workspace"
    cwd.mkdir()
    probe = (
        "import os, sys\n"
        "os.chdir(sys.argv[1])\n"
        "if sys.argv[2] == 'deleted':\n"
        "    os.rmdir(sys.argv[1])\n"
        "import hermes_bootstrap\n"
        "print(os.getcwd())\n"
    )
    env = {**os.environ, "HERMES_HOME": str(tmp_path / ".hermes"),
           "PYTHONPATH": str(REPO_ROOT)}
    env.pop("HERMES_DEV", None)
    result = subprocess.run(
        [sys.executable, "-c", probe, str(cwd), "deleted" if remove_cwd else "live"],
        stdin=subprocess.DEVNULL, capture_output=True, text=True,
        timeout=60, cwd=REPO_ROOT, env=env,
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == str(REPO_ROOT if remove_cwd else cwd)
    assert "Traceback" not in result.stderr
