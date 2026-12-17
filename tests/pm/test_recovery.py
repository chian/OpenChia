"""PM repair replays the selected dependency graph without broken app imports."""
from __future__ import annotations

import importlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

from pm.lock import Facts
from pm.runtime import runtime_environment
from tests.pm._fixtures import _wheel


@pytest.mark.parametrize("failure", [None, "missing_distribution", "broken_module"])
def test_startup_validation_checks_real_ruamel_dependency(tmp_path, failure):
    from importlib.metadata import distribution
    import venv

    import ruamel.yaml

    from pm.environments import site_packages
    from pm.package import InstallError
    from pm.recovery import validate_environment

    candidate = tmp_path / "candidate"
    venv.EnvBuilder(with_pip=False).create(candidate)
    python = candidate / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    target = site_packages(candidate)
    package = target / "ruamel" / "yaml"
    # Copy the real parser and distribution metadata into an isolated candidate.
    # A fake YAML class would not detect a broken install or missing dependency.
    ignored = ["__pycache__"] + (["main.py"] if failure == "broken_module" else [])
    shutil.copytree(Path(ruamel.yaml.__file__).parent, package, ignore=shutil.ignore_patterns(*ignored))
    installed = distribution("ruamel.yaml")
    assert installed.files
    metadata = next(Path(installed.locate_file(path)).parent for path in installed.files if path.name == "METADATA")
    if failure != "missing_distribution":
        shutil.copytree(metadata, target / metadata.name)

    (tmp_path / "pyproject.toml").write_text(
        '[project]\nname="yaml-recovery"\ndependencies=["ruamel.yaml"]\n', encoding="utf-8",
    )

    if failure:
        with pytest.raises(InstallError, match="ruamel"):
            validate_environment(python, env=dict(os.environ), cwd=tmp_path)
    else:
        validate_environment(python, env=dict(os.environ), cwd=tmp_path)


@pytest.fixture
def recovery_graph(tmp_path):
    core = tmp_path / "core"
    core.mkdir()
    wheels = tmp_path / "wheels"
    wheels.mkdir()
    _wheel(wheels, "core_dep", "1.0")
    _wheel(wheels, "plugin_dep", "1.0")
    (core / "pyproject.toml").write_text(
        '[project]\nname="repair-core"\nversion="1"\nrequires-python=">=3.11"\n'
        'dependencies=["core-dep==1.0"]\n[project.optional-dependencies]\nall=[]\n'
        '[tool.uv]\npackage=false\nno-index=true\n'
        f'find-links=[{json.dumps(wheels.as_posix())}]\n', encoding="utf-8",
    )
    plugin = tmp_path / "plugin"
    plugin.mkdir()
    (plugin / "pyproject.toml").write_text(
        '[project]\nname="repair-plugin"\nversion="1"\nrequires-python=">=3.11"\n'
        'dependencies=["plugin-dep==1.0"]\n[tool.uv]\npackage=false\n', encoding="utf-8",
    )
    return core, plugin


@pytest.mark.parametrize("failure", [None, "missing_lock", "corrupt_facts", "empty_environment", "missing_extras", "validation", "publication"])
def test_repair_restores_recorded_plugin_dependencies_without_config(tmp_path, monkeypatch, recovery_graph, failure):
    import pm.paths as paths
    import pm.workspace as workspace
    from pm.environments import selected_venv, site_packages

    engine = importlib.import_module("pm.install")
    uv = shutil.which("uv")
    assert uv, "recovery integration requires real uv"
    core, plugin = recovery_graph
    monkeypatch.setattr(paths, "repo_root", lambda: core)
    monkeypatch.setenv("HERMES_HOME", str(tmp_path / "home"))
    monkeypatch.setattr("pm._uv._toolchain", lambda **kwargs: (Path(uv), Path(sys.executable)))
    monkeypatch.setattr(engine, "lazy_installs_allowed", lambda: True)
    monkeypatch.setattr(workspace, "enabled_member_dirs", lambda: [plugin])
    # The committed core lock is independent of the plugin union.
    env = {**runtime_environment(), "UV_PYTHON": sys.executable, "UV_OFFLINE": "1"}
    env.pop("UV_NO_CONFIG", None)
    subprocess.run([uv, "lock"], cwd=core, env=env, capture_output=True, check=True, timeout=60)
    engine.sync_venv([], explicit=True)
    old = selected_venv(core)
    old_fact = Facts(paths.runtime_facts_path()).get("venv")
    old_lock = Path(old_fact["resolved_lock"]).read_bytes()
    config = tmp_path / "home" / "config.yaml"
    config.write_bytes(b"plugins:\n  enabled: [repair-plugin]\n")
    config_before = config.read_bytes()
    shutil.rmtree(site_packages(old) / "core_dep")
    shutil.rmtree(site_packages(old) / "plugin_dep")

    def broken_config(*args, **kwargs):
        raise AssertionError("repair must use the recorded graph, not parse config")
    monkeypatch.setattr(engine, "lazy_installs_allowed", broken_config)
    monkeypatch.setattr(workspace, "enabled_member_dirs", broken_config)
    if failure:
        from pm import recovery
        from pm.package import InstallError

        if failure == "corrupt_facts":
            paths.runtime_facts_path().write_text("invalid recorded state", encoding="utf-8")
        elif failure in {"empty_environment", "missing_extras"}:
            data = json.loads(paths.runtime_facts_path().read_text(encoding="utf-8"))
            recorded = data["packages"]["venv"]
            if failure == "empty_environment":
                recorded["environment"] = ""
            else:
                recorded.pop("extras")
            paths.runtime_facts_path().write_text(json.dumps(data), encoding="utf-8")
        old_facts = paths.runtime_facts_path().read_bytes()
        def fail(*args, **kwargs):
            raise InstallError("venv", "injected validation or publication failure")
        if failure == "missing_lock":
            Path(old_fact["resolved_lock"]).unlink()
        elif failure == "validation":
            monkeypatch.setattr(recovery, "validate_environment", fail)
        elif failure == "publication":
            monkeypatch.setattr(Facts, "record_state", fail)
        with pytest.raises((InstallError, ValueError)):
            engine.sync_venv(repair=True)
        assert paths.runtime_facts_path().read_bytes() == old_facts
        if failure not in {"corrupt_facts", "empty_environment"}:
            assert selected_venv(core) == old
        assert config.read_bytes() == config_before
        assert old.is_dir()
        return

    engine.sync_venv(repair=True)
    restored = selected_venv(core)
    assert restored != old
    python = restored / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    result = subprocess.run(
        [str(python), "-I", "-c", "import core_dep, plugin_dep; print(core_dep.__version__, plugin_dep.__version__)"],
        cwd=tmp_path, capture_output=True, text=True, check=True, timeout=30,
    )
    assert result.stdout.strip() == "1.0 1.0"
    new_fact = Facts(paths.runtime_facts_path()).get("venv")
    assert new_fact["stamp"] == old_fact["stamp"]
    assert Path(new_fact["resolved_lock"]).read_bytes() == old_lock
    assert old.is_dir() and not (site_packages(old) / "plugin_dep").exists()
    assert config.read_bytes() == config_before
