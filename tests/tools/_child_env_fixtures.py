"""Isolated, real processes for the child-environment contract tests."""

import json
import os
import shlex
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

import pytest


@pytest.fixture
def child_env(monkeypatch, tmp_path):
    # Never dump the operator's environment or source their shell startup files.
    names = (
        "PATH", "SYSTEMROOT", "SYSTEMDRIVE", "WINDIR", "COMSPEC", "PATHEXT",
        "TEMP", "TMP", "OS", "PROCESSOR_ARCHITECTURE", "NUMBER_OF_PROCESSORS",
    )
    seed = {k: v for k, v in os.environ.items() if k.upper() in names}
    seed.update(HOME=str(tmp_path), USERPROFILE=str(tmp_path), USER="env-test",
                HERMES_HOME=str(tmp_path / "hermes"),
                HERMES_RUNTIME_DIR=str(tmp_path / "runtime"),
                TERMINAL_ENV="local", TERMINAL_CWD=str(tmp_path), LANG="C.UTF-8")
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    from tools import env_passthrough
    from tools.environments import local
    monkeypatch.setattr(local, "_read_terminal_shell_init_config", lambda: ([], False))
    monkeypatch.setattr(env_passthrough, "_config_passthrough", {})
    token = env_passthrough._allowed_env_vars_var.set(set())
    with patch.dict(os.environ, seed, clear=True):
        try:
            yield tmp_path
        finally:
            env_passthrough._allowed_env_vars_var.reset(token)


def observe_terminal(env, names):
    code = "import json,os; print(json.dumps({k:os.environ.get(k) for k in " + repr(list(names)) + "}))"
    command = shlex.join([Path(sys.executable).as_posix(), "-c", code])
    result = env.execute(command)
    assert result["returncode"] == 0, result
    return json.loads(result["output"])


def observe_child(env, names):
    code = "import json,os; print(json.dumps({k:os.environ.get(k) for k in " + repr(list(names)) + "}))"
    result = subprocess.run([sys.executable, "-c", code], env=env, stdin=subprocess.DEVNULL,
                            capture_output=True, text=True, check=True, timeout=30)
    return json.loads(result.stdout)
