"""Packaging invariants: what an installed openchia ships, and the reviewed dependency policies."""
import json
import subprocess
import sys
import tomllib
from pathlib import Path

from packaging.requirements import Requirement

REPO_ROOT = Path(__file__).resolve().parents[1]


def _manifest():
    return tomllib.loads((REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8"))


def test_openchia_method_loop_is_in_the_installed_package_set():
    manifest = _manifest()
    included = manifest["tool"]["setuptools"]["packages"]["find"]["include"]
    assert "method_loop" in included
    assert "method_loop.*" in included
    assert "LICENSE" in manifest["tool"]["setuptools"]["package-data"][
        "method_loop"
    ]
    assert "THIRD_PARTY_NOTICES.md" in manifest["project"]["license-files"]
    assert "method_loop/LICENSE" in manifest["project"]["license-files"]
    assert manifest["project"]["scripts"]["openchia"] == (
        "openchia_cli.openchia_main:main"
    )


def test_every_package_a_gpal_run_loads_is_in_the_installed_package_set():
    # An installed openchia runs GPAL: every repository package that a run's
    # entry actually loads must be in the package set, or a wheel install fails
    # on import. The run's entry is imported for real, in its own interpreter.
    probe = (
        "import json, sys; import gpal.run, episode_runtime.folder_runner, "
        "episode_runtime.version_tree; "
        "print(json.dumps(sorted({m.split('.')[0] for m in sys.modules})))"
    )
    loaded = json.loads(subprocess.run(
        [sys.executable, "-c", probe], cwd=REPO_ROOT, capture_output=True,
        text=True, check=True,
    ).stdout)
    repository_packages = {
        name for name in loaded if (REPO_ROOT / name / "__init__.py").is_file()
    }
    included = set(_manifest()["tool"]["setuptools"]["packages"]["find"]["include"])
    missing = {
        root
        for root in repository_packages
        if root not in included or f"{root}.*" not in included
    }
    assert "gpal" in repository_packages
    assert not missing


def test_test_dependencies_are_group_only_in_manifest_and_lock():
    manifest = _manifest()
    lock = tomllib.loads((REPO_ROOT / "uv.lock").read_text(encoding="utf-8"))
    project = next(package for package in lock["package"] if package["name"] == manifest["project"]["name"])
    assert manifest["tool"]["uv"]["default-groups"] == []
    assert "dev" in manifest["dependency-groups"]
    assert "dev" not in manifest["project"]["optional-dependencies"]
    assert "dev" in project["dev-dependencies"]
    assert "dev" not in project.get("optional-dependencies", {})


def test_packaging_is_a_direct_core_dependency():
    project = _manifest()["project"]
    core = {Requirement(dep).name for dep in project["dependencies"]}
    assert "packaging" in core  # Runtime code imports it directly, not transitively.
