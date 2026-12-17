"""Regression tests for packaging metadata in pyproject.toml."""

from pathlib import Path
import tomllib


def _load_optional_dependencies():
    pyproject_path = Path(__file__).resolve().parents[1] / "pyproject.toml"
    with pyproject_path.open("rb") as handle:
        project = tomllib.load(handle)["project"]
    return project["optional-dependencies"]


def test_direct_overrides_preserve_the_declared_exact_version():
    from packaging.requirements import Requirement

    root = Path(__file__).resolve().parents[1]
    metadata = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8-sig"))
    locked = tomllib.loads((root / "uv.lock").read_text(encoding="utf-8-sig"))
    direct = {req.name: req for spec in metadata["project"]["dependencies"]
              if (req := Requirement(spec)).specifier}
    for spec in metadata["tool"]["uv"].get("override-dependencies", []):
        override = Requirement(spec)
        requirement = direct.get(override.name)
        if requirement is None or not any(s.operator == "==" for s in requirement.specifier):
            continue
        assert override.specifier == requirement.specifier, (
            f"{override.name}: override {override.specifier} contradicts exact requirement {requirement.specifier}"
        )
        versions = {row["version"] for row in locked["package"] if row["name"] == override.name}
        assert versions and all(version in requirement.specifier for version in versions)


def test_backends_prepared_at_first_use_stay_out_of_all():
    """Policy (2026-05-12): opt-in backends stay out of [all].

    PM prepares a backend extra when the user picks it (pm.ensure_import), so
    one quarantined PyPI release cannot break every fresh install. Every extra
    PM knows how to prove at first use is therefore absent from [all], which
    activation and the test environment sync by default.
    """
    from pm.extras import ANCHORS

    optional_dependencies = _load_optional_dependencies()
    name = tomllib.loads(
        (Path(__file__).resolve().parents[1] / "pyproject.toml").read_text(encoding="utf-8")
    )["project"]["name"]
    all_extra_specs = optional_dependencies["all"]
    for extra in set(ANCHORS) & set(optional_dependencies):
        offending = [spec for spec in all_extra_specs if f"{name}[{extra}]" in spec]
        assert not offending, (
            f"[{extra}] is prepared at first use but also in [all]: {offending}"
        )


def _exact_pins(specs):
    pins = {}
    for spec in specs:
        requirement = spec.split(";", 1)[0].strip()
        if "==" not in requirement:
            continue
        package, version = requirement.split("==", 1)
        package = package.split("[", 1)[0].lower().replace("_", "-")
        pins[package] = version
    return pins


def test_extras_pin_each_package_at_one_version():
    """One package, one version, across every extra.

    pyproject.toml is the single authority for optional-dependency pins (pm
    syncs the venv from uv.lock, which resolves from here). Two extras pinning
    the same package differently would let uv silently downgrade one.
    """
    optional_dependencies = _load_optional_dependencies()

    pins: dict[str, dict[str, set[str]]] = {}
    for extra, specs in optional_dependencies.items():
        for package, version in _exact_pins(specs).items():
            pins.setdefault(package, {}).setdefault(version, set()).add(extra)

    drift = {
        package: {v: sorted(extras) for v, extras in versions.items()}
        for package, versions in pins.items()
        if len(versions) > 1
    }
    assert not drift, (
        "extras pin the same package at different versions — uv sync would "
        f"resolve whichever wins and silently downgrade the other: {drift}"
    )
