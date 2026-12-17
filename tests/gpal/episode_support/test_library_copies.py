"""An Episode built from copies of the library, as a designing Episode's copy step makes it (``library_copies``).

The example Episode a folder is built of is the test's own, in a library of the test's own (``example_place``), so
nothing here turns on which examples the library holds.

The contracts: a folder made only of copies of library files imports nothing of the library or of GPAL, loads as a
run loads it, and passes binds_library_tools with every tool bound from its own support; a copy already in the
folder is kept as it is; and binds_library_tools refuses a built Episode that binds GPAL's private support or the
library itself, naming the library file to copy.
"""

from __future__ import annotations

import ast
from pathlib import Path

from gpal.episodic_workflow.episode_support.episode_folder_checks import binds_library_tools
from gpal.episodic_workflow.episode_support.library_copies import EPISODES, copy_into, unchanged_copy
from episode_runtime.episode_folder import problems
from tests.gpal.example_place import CHILD_PATH, library_place  # noqa: F401


def _built_of_the_example(library: Path, at: Path) -> Path:
    """The example child Episode of ``library`` built again at ``at``, every file of it copied from the library as a
    copy step does."""

    for file in sorted((library / EPISODES / CHILD_PATH).rglob("*.py")):
        made = copy_into(file.relative_to(library).as_posix(), str(at))
        assert made["error"] is None, made
    return at


def _imported(folder: Path) -> set[str]:
    """Every module a file of the folder imports absolutely."""

    found = set()
    for file in folder.rglob("*.py"):
        for node in ast.walk(ast.parse(file.read_text(encoding="utf-8"))):
            if isinstance(node, ast.ImportFrom) and node.level == 0:
                found.add(node.module or "")
            elif isinstance(node, ast.Import):
                found.update(alias.name for alias in node.names)
    return found


def test_a_folder_built_of_copies_imports_nothing_of_the_library_loads_and_binds_its_own_support(tmp_path, library_place):
    built = _built_of_the_example(library_place, tmp_path / "built")
    imported = _imported(built)

    assert not any(module.split(".")[0] in ("function_library", "gpal") for module in imported), imported
    assert (built / "support" / "model_asking.py").is_file() and (built / "support" / "stop_rules.py").is_file()
    assert problems(built) == []
    bound = binds_library_tools(built)
    assert bound["passed"], bound["reason"]
    assert all(name.startswith("support.") for name in bound["seen"]["tools"].values())


def test_a_copy_the_folder_already_holds_is_kept_as_it_is(tmp_path):
    folder = tmp_path / "built"
    first = copy_into("yield_estimators/stop_rules.py", str(folder))
    copy = folder / "support" / "stop_rules.py"
    changed = copy.read_text(encoding="utf-8") + "\n# changed here\n"
    copy.write_text(changed, encoding="utf-8")
    again = copy_into("yield_estimators/stop_rules.py", str(folder))

    assert {"from": "yield_estimators/stop_rules.py", "to": "support/stop_rules.py"} in first["copied"]
    assert {"from": "yield_estimators/stop_rules.py", "to": "support/stop_rules.py"} in again["kept"]
    assert copy.read_text(encoding="utf-8") == changed
    assert unchanged_copy("support/stop_rules.py", changed) is None
    assert unchanged_copy("support/accumulation.py", (folder / "support" / "accumulation.py").read_text(encoding="utf-8"))


def _bound_from(library: Path, at: Path, module: str) -> Path:
    """The example child built of copies inside ``at``, its episode.py then binding ask_model from ``module`` instead."""

    built = _built_of_the_example(library, at / "built")
    episode = built / "episode.py"
    episode.write_text(
        episode.read_text(encoding="utf-8").replace("from .support.model_asking import ask_model", f"from {module} import ask_model"),
        encoding="utf-8",
    )
    return built


def test_a_built_episode_that_binds_gpals_support_or_the_library_is_told_to_copy_from_the_library(tmp_path, library_place):
    for module in ("gpal.episodic_workflow.episode_support.model_asking", "function_library.model_asking.model_asking"):
        bound = binds_library_tools(_bound_from(library_place, tmp_path / module.split(".")[0], module))

        assert not bound["passed"], module
        assert "function_library/model_asking/model_asking.py" in bound["reason"] and "support/model_asking.py" in bound["reason"]
