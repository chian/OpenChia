"""Copies of the library in an Episode folder, and how a bound tool is known whatever copy it is.

The library (``function_library/`` at the root of the repository) holds every shared function and example Episode
by type, for reference. It is not bound: an Episode a designing Episode builds holds its own copy of what it uses.
A shared function goes into that Episode's own support, the folder ``support/`` inside the Episode's folder, as
``support/<module>.py``, and episode.py binds the copy (``from .support.terminal_command import run_command``). A
file of an example Episode becomes that file of the folder (``episodes/<name>/credit.py`` becomes
``credit.py``), and a credit function kept by type becomes credit.py. A copy imports nothing from the library: each
import of the library in it is written as an import of the Episode's own support, and every library module it
imports is copied into that support too, so the folder loads on its own and each copy can be changed there without
touching anyone else's. A copy already in the folder is kept as it is, since it may have been changed on purpose.

GPAL's own Episodes (the root and the designing Episode) bind GPAL's private support,
``gpal.episodic_workflow.episode_support``, which is GPAL's and not the library; the example Episodes in the library
bind the library's functions themselves. The three hold the same functions under the same module names, so a tool is
known by its module's last name and its own name (``terminal_command.run_command``) wherever it was bound from:
``tool_key`` reads that key from a recorded name, ``key_of`` from a function. The scripted goes and the checks stand
in for a tool by its key, and the readings of a record compare keys.
"""

from __future__ import annotations

import ast
import asyncio
import functools
import inspect
from pathlib import Path, PurePosixPath
from typing import Any, Optional

# The library at the root of the repository.
LIBRARY = Path(__file__).resolve().parents[3] / "function_library"
# GPAL's own Episodes, which bind GPAL's private support.
GPAL_EPISODES = Path(__file__).resolve().parents[1]
# GPAL's private support, as a package.
GPAL_SUPPORT = __name__.rpartition(".")[0]
# The library's package name, as its modules import one another.
LIBRARY_PACKAGE = LIBRARY.name
# The folder inside an Episode's folder that holds its own copies of the library's shared functions.
SUPPORT = "support"
# The library's places that hold Episode files rather than shared functions: the example Episodes, each file of which
# becomes the same file of the folder, and the credit functions kept by type, each of which becomes credit.py.
EPISODES = "episodes"
EPISODE_FILE_OF_TYPE = {"credit_assignors": "credit.py"}


def tool_key(name: Any) -> Optional[str]:
    """The key a recorded tool name is known by: its module's last name and the function's own
    (``terminal_command.run_command`` from ``gpal.episodic_workflow.episode_support.terminal_command.run_command``,
    ``function_library.commands.terminal_command.run_command`` or ``support.terminal_command.run_command``); None for
    what is no dotted name. A library tool is a function at the top of its module, so its own name has no dot."""

    if not isinstance(name, str) or name.count(".") < 1:
        return None
    return ".".join(name.rsplit(".", 2)[-2:])


def key_of(function: Any) -> str:
    """The key ``function`` is known by: its module's last name and its own name."""

    return f"{function.__module__.rpartition('.')[2]}.{function.__qualname__}"


def kin_of(tool: Any, name: str, default: Any) -> Any:
    """What the module of the function bound as ``tool`` holds under ``name`` (the ``Rejection`` beside the
    ``ask_model`` a copy binds, so a stand-in raises the very class the task catches); ``default`` when it holds
    nothing there."""

    target = tool.func if isinstance(tool, functools.partial) else tool
    held = getattr(inspect.unwrap(target), "__globals__", {}).get(name) if callable(target) else None
    return default if held is None else held


def place_of(folder: Path | str) -> str:
    """Where an Episode folder's tools come from: "library" for an example Episode in the library, "gpal_support" for
    one of GPAL's own Episodes, and "own_support" for every other, an Episode a designing Episode builds."""

    where = Path(folder).resolve()
    if where.is_relative_to(LIBRARY.resolve()):
        return "library"
    if where.is_relative_to(GPAL_EPISODES.resolve()):
        return "gpal_support"
    return "own_support"


def _shared(directory: Path) -> bool:
    return directory.is_dir() and directory.name != EPISODES and directory.name not in EPISODE_FILE_OF_TYPE and not directory.name.startswith(("_", "."))


def shared_modules() -> dict[str, str]:
    """Each module of the library's shared functions by its name, with its file inside the library
    (``{"terminal_command": "commands/terminal_command.py", ...}``)."""

    found: dict[str, str] = {}
    for directory in sorted(LIBRARY.iterdir()):
        if _shared(directory):
            for file in sorted(directory.glob("*.py")):
                if file.name != "__init__.py":
                    found.setdefault(file.stem, file.relative_to(LIBRARY).as_posix())
    return found


def library_holds(key: Any) -> bool:
    """Whether a module of the library's shared functions named as ``key`` says defines that name at its top."""

    if not isinstance(key, str) or "." not in key:
        return False
    stem, name = key.split(".", 1)
    file = shared_modules().get(stem)
    if file is None:
        return False
    try:
        tree = ast.parse((LIBRARY / file).read_text(encoding="utf-8"))
    except (OSError, SyntaxError):
        return False
    return name in _top_names(tree)


def _top_names(tree: ast.Module) -> set[str]:
    names: set[str] = set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
        elif isinstance(node, ast.Assign):
            names |= {target.id for target in node.targets if isinstance(target, ast.Name)}
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            names.add(node.target.id)
    return names


def support_copy(file: str) -> Optional[str]:
    """The module name of a file of an Episode folder that is a copy in its own support (``terminal_command`` for
    ``support/terminal_command.py``); None for any other file."""

    path = PurePosixPath(file)
    return path.stem if len(path.parts) == 2 and path.parts[0] == SUPPORT and path.suffix == ".py" else None


# -- copying ----------------------------------------------------------------------------------------------------------


def target_of(source: str, to: Optional[str] = None) -> str:
    """Where a library file is copied to inside the folder: ``to`` when given; a shared function's module into
    support; an example Episode's file to its path inside its own Episode folder (a file of a child example inside
    the child's folder, as the folder nearest it that holds episode.py or goal.py); a credit function kept by type to
    credit.py."""

    if to:
        return PurePosixPath(to).as_posix()
    path = PurePosixPath(source)
    kind = path.parts[0]
    if kind in EPISODE_FILE_OF_TYPE:
        return EPISODE_FILE_OF_TYPE[kind]
    if kind != EPISODES:
        return f"{SUPPORT}/{path.name}"
    inside = LIBRARY / path
    for folder in inside.parents:
        if folder == LIBRARY / EPISODES or not folder.is_relative_to(LIBRARY / EPISODES):
            break
        if (folder / "episode.py").is_file() or (folder / "goal.py").is_file():
            return inside.relative_to(folder).as_posix()
    return path.name


def _imports_of_library(tree: ast.Module) -> list[ast.ImportFrom]:
    return [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom) and node.level == 0 and (node.module or "").split(".")[0] == LIBRARY_PACKAGE
    ]


def _module_named(node: ast.ImportFrom) -> list[str]:
    """The library modules of shared functions an import of the library takes: the module it imports from, or each
    module it imports from a package of the library."""

    parts = (node.module or "").split(".")
    if len(parts) >= 3:
        return [parts[-1]]
    return [alias.name for alias in node.names]


def copied_text(source: str, target: str) -> tuple[str, list[str]]:
    """The text a library file has as a copy at ``target`` inside the folder, and the library modules it imports.

    Each import of the library is written as one of the folder's own support, relative to where the copy stands:
    ``from function_library.commands.terminal_command import run_command`` is ``from .terminal_command import
    run_command`` in a copy in support, ``from .support.terminal_command import run_command`` in episode.py and
    ``from ..support.terminal_command import run_command`` in messages/final_to_parent.py; ``from
    function_library.statistical_tests import statistical_tests`` takes the module, ``from . import
    statistical_tests`` in support. The rest of the file stands as the library holds it."""

    text = (LIBRARY / source).read_text(encoding="utf-8")
    tree = ast.parse(text)
    lines = text.splitlines(keepends=True)
    depth = len(PurePosixPath(target).parts) - 1
    in_support = support_copy(target) is not None
    needed: list[str] = []
    for node in sorted(_imports_of_library(tree), key=lambda each: each.lineno, reverse=True):
        parts = (node.module or "").split(".")
        # A copy in support imports its neighbours there; any other file climbs to the folder, then into support.
        dots = "." if in_support else "." * (depth + 1)
        base = "" if in_support else SUPPORT
        if len(parts) >= 3:
            module = f"{dots}{base + '.' if base else ''}{parts[-1]}"
        else:
            module = f"{dots}{base}"
        names = ", ".join(alias.name + (f" as {alias.asname}" if alias.asname else "") for alias in node.names)
        indent = lines[node.lineno - 1][: node.col_offset]
        written = f"{indent}from {module} import {names}\n"
        lines[node.lineno - 1 : node.end_lineno] = [written]
        needed += _module_named(node)
    return "".join(lines), list(dict.fromkeys(needed))


def _library_path(file: Any) -> Optional[str]:
    """``file`` as a path inside the library that names a file of it; None when it names none or reaches outside."""

    if not isinstance(file, str) or not file.strip():
        return None
    path = PurePosixPath(file.strip())
    if path.parts and path.parts[0] == LIBRARY_PACKAGE:
        path = PurePosixPath(*path.parts[1:]) if len(path.parts) > 1 else PurePosixPath(".")
    if path.is_absolute() or ".." in path.parts or path.suffix != ".py" or not (LIBRARY / path).is_file():
        return None
    return path.as_posix()


def copy_into(file: str, folder: str, to: Optional[str] = None) -> dict:
    """``{"copied", "kept", "error"}``: the library's ``file`` (a path inside the library, such as
    "yield_estimators/stop_rules.py" or "episodes/<name>/credit.py") copied into the Episode
    folder at ``folder``, where ``target_of`` puts it, unless ``to`` names the path inside the folder; with it, each
    library module it imports, copied into the folder's support, and theirs in turn. "copied" lists each file written,
    ``{"from": its path in the library, "to": its path in the folder}``; "kept", each one the folder already held,
    which is kept as it is; "error", why nothing was copied, or None."""

    source = _library_path(file)
    if source is None:
        modules = ", ".join(sorted(shared_modules().values()))
        return {
            "copied": [],
            "kept": [],
            "error": f"{file!r} is no file of the library; a shared function's module is one of {modules}, and an "
            "example Episode's file is under episodes/, as a lookup names it, for example episodes/<its name>/credit.py",
        }
    target = target_of(source, to)
    target_path = PurePosixPath(target)
    if target_path.is_absolute() or ".." in target_path.parts or target_path.suffix != ".py":
        return {"copied": [], "kept": [], "error": f"{to!r} is no path of a Python file inside the folder"}
    root = Path(folder)
    modules = shared_modules()
    copied: list[dict] = []
    kept: list[dict] = []
    waiting = [(source, target)]
    seen: set[str] = set()
    while waiting:
        each, at = waiting.pop(0)
        if at in seen:
            continue
        seen.add(at)
        text, needed = copied_text(each, at)
        place = root / at
        if place.exists():
            kept.append({"from": each, "to": at})
        else:
            place.parent.mkdir(parents=True, exist_ok=True)
            place.write_text(text, encoding="utf-8")
            copied.append({"from": each, "to": at})
        waiting += [(modules[name], f"{SUPPORT}/{name}.py") for name in needed if name in modules]
    return {"copied": copied, "kept": kept, "error": None}


async def copy_from_library(file: str, folder: str, to: Optional[str] = None) -> dict:
    """``{"copied", "kept", "error"}``: one file of the library copied into an Episode folder, with every library
    module it imports copied into the folder's own support, each import of the library in them written as one of that
    support (``copy_into``). For example ``await tools["copy_from_library"]("yield_estimators/stop_rules.py", folder)``
    gives ``{"copied": [{"from": "yield_estimators/stop_rules.py", "to": "support/stop_rules.py"}, {"from":
    "yield_estimators/accumulation.py", "to": "support/accumulation.py"}, ...], "kept": [], "error": None}``."""

    return await asyncio.to_thread(copy_into, file, folder, to)


def unchanged_copy(file: str, text: Any) -> Optional[str]:
    """The library file a file of the folder in its support is a copy of, when its text is that copy's as copied and
    unchanged since; None otherwise."""

    stem = support_copy(file)
    source = shared_modules().get(stem) if stem else None
    if source is None or not isinstance(text, str):
        return None
    try:
        return source if copied_text(source, file)[0] == text else None
    except (OSError, SyntaxError):
        return None
