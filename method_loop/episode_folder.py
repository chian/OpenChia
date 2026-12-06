"""Finding and loading an Episode folder.

An Episode is found by its folder; the files of the folder are its parts. This
module says which files a folder must hold and which names each must define
(``PARTS``, the only list of them), says in plain words what a folder
lacks or gets wrong (a function part that does not take the arguments the
contract calls it with included), and loads a folder's files as that Episode's
own private modules.

Files are loaded privately: every load of a folder becomes its own package with
a fresh name, so two Episodes whose files have the same names never share a
module, and a second load of the same folder never sees state the first left
behind. A folder's files may import each other relatively (``from .credit
import credit``); they may not reach into another Episode.

The task's ``go(summary, tools, children)`` returns one dict, the outcome of
that go. ``children`` is information only: the names of the child Episodes
there are, the directory new child Episode folders are written to, and the
outcomes of a child's last run. A go that commissions children says so in its
outcome (``"commission"``); the run, not the task, carries the children out.
"""

from __future__ import annotations

import importlib
import importlib.abc
import importlib.util
import inspect
import itertools
import sys
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType
from typing import Any, Callable, Mapping

__all__ = [
    "PARTS",
    "PARTS_FOR_CHILDREN",
    "EpisodeFolder",
    "EpisodeFolderError",
    "children_in",
    "folder_paths_in",
    "load",
    "problems",
]

PARTS: dict[str, tuple[str, ...]] = {
    "goal.py": ("GOAL", "RESULT"),
    "task.py": ("go",),
    "credit.py": ("MEANING", "credit"),
    "yield_estimator.py": ("FORMULA", "SETTINGS", "fit", "should_stop"),
    "messages/read_from_parent.py": ("ACCEPTS", "REQUIRED", "read_from_parent"),
    "messages/internal_summary.py": ("internal_summary",),
    "messages/final_to_parent.py": ("OFFERS", "final_to_parent"),
    "messages/msg_to_child.py": ("msg_to_child",),
    "messages/read_from_child.py": ("read_from_child",),
    "episode.py": ("TOOLS",),
}

# An Episode needs these only when it has or builds children, so a folder
# without them still loads; a go that commissions a child without them fails
# as that Episode's own doing.
PARTS_FOR_CHILDREN = ("messages/msg_to_child.py", "messages/read_from_child.py")


def _part_name(file: str) -> str:
    return Path(file).stem


def _text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _names(value: Any) -> bool:
    return isinstance(value, tuple) and all(_text(name) for name in value)


def _tools(value: Any) -> bool:
    return isinstance(value, dict) and all(
        isinstance(name, str) and callable(tool) for name, tool in value.items()
    )


# The arguments each function part is called with, in order.
_CALLS: dict[str, tuple[str, ...]] = {
    "go": ("summary", "tools", "children"),
    "credit": ("summary",),
    "fit": ("record", "settings"),
    "should_stop": ("fit_result", "settings"),
    "read_from_parent": ("message",),
    "internal_summary": ("given", "outcomes"),
    "final_to_parent": ("summary", "asked"),
    "msg_to_child": ("child", "summary", "request"),
    "read_from_child": ("child", "report", "summary", "goes"),
}


def _call(name: str) -> str:
    return f"{name}({', '.join(_CALLS[name])})"


# What each defined name must be, and the words said when it is not.
_SHAPES: dict[str, tuple[Callable[[Any], bool], str]] = {
    "GOAL": (_text, "must be non-empty text"),
    "RESULT": (_text, "must be non-empty text"),
    "go": (
        inspect.iscoroutinefunction,
        f"must be an async function {_call('go')} that returns a dict, the outcome of the go",
    ),
    "MEANING": (_text, "must be non-empty text"),
    "credit": (callable, f"must be a function {_call('credit')}"),
    "FORMULA": (_text, "must be non-empty text"),
    "SETTINGS": (lambda value: isinstance(value, dict), "must be a dict"),
    "fit": (callable, f"must be a function {_call('fit')}"),
    "should_stop": (callable, f"must be a function {_call('should_stop')}"),
    "ACCEPTS": (lambda value: isinstance(value, dict), "must be a dict of piece to meaning"),
    "REQUIRED": (_names, "must be a tuple of piece names"),
    "read_from_parent": (callable, f"must be a function {_call('read_from_parent')}"),
    "internal_summary": (callable, f"must be a function {_call('internal_summary')}"),
    "OFFERS": (lambda value: isinstance(value, dict), "must be a dict of piece to meaning"),
    "final_to_parent": (callable, f"must be a function {_call('final_to_parent')}"),
    "msg_to_child": (callable, f"must be a function {_call('msg_to_child')}"),
    "read_from_child": (callable, f"must be a function {_call('read_from_child')}"),
    "TOOLS": (_tools, "must be a dict of name to function"),
}


def _argument_problem(name: str, function: Callable[..., Any]) -> str | None:
    """Why ``function`` cannot be called as the contract calls the part ``name``, if it cannot.

    The contract passes exactly its arguments, by position. A function that
    needs more, or names further positional parameters the contract never
    passes, is written for a different call.
    """
    arguments = _CALLS[name]
    try:
        signature = inspect.signature(function)
    except (TypeError, ValueError):  # some callables carry no signature to judge
        return None
    positional = [
        parameter
        for parameter in signature.parameters.values()
        if parameter.kind in (parameter.POSITIONAL_ONLY, parameter.POSITIONAL_OR_KEYWORD)
    ]
    if _binds(signature, arguments) and len(positional) <= len(arguments):
        return None
    return f"{name} takes {signature}; it must take exactly ({', '.join(arguments)})."


def _binds(signature: inspect.Signature, arguments: tuple[str, ...]) -> bool:
    try:
        signature.bind(*arguments)
    except TypeError:
        return False
    return True


class EpisodeFolderError(Exception):
    """A folder, or what one of its files did, is not what an Episode needs."""

    def __init__(self, problems: list[str]) -> None:
        self.problems = list(problems)
        super().__init__("\n".join(self.problems))


@dataclass(frozen=True)
class EpisodeFolder:
    """One loaded Episode folder: its name, where it is, and its parts by name."""

    name: str
    path: Path
    parts: Mapping[str, ModuleType]


_PACKAGE_PREFIX = "_episode_folder_"
_package_numbers = itertools.count()
_package_roots: dict[str, Path] = {}


class _SourceLoader(importlib.abc.Loader):
    """Compile from the file every time.

    No bytecode cache is read or written: a folder rewritten during a run must
    be seen as it is now, and a cached file with the same size and second could
    otherwise be served stale. Nothing is written into the Episode's folder.
    """

    def __init__(self, file: Path | None) -> None:
        self._file = file

    def create_module(self, spec):
        return None

    def exec_module(self, module: ModuleType) -> None:
        if self._file is None:
            return
        source = self._file.read_text(encoding="utf-8")
        exec(compile(source, str(self._file), "exec"), module.__dict__)


class _FolderFinder(importlib.abc.MetaPathFinder):
    """Resolve the private package names of loaded folders to their files."""

    def find_spec(self, fullname, path=None, target=None):
        head, _, rest = fullname.partition(".")
        root = _package_roots.get(head)
        if root is None:
            return None
        location = root.joinpath(*rest.split(".")) if rest else root
        if location.is_dir():
            init = location / "__init__.py"
            spec = importlib.util.spec_from_loader(
                fullname,
                _SourceLoader(init if init.is_file() else None),
                is_package=True,
            )
            spec.submodule_search_locations = [str(location)]
            return spec
        file = location.parent / f"{location.name}.py"
        if file.is_file():
            return importlib.util.spec_from_file_location(fullname, file, loader=_SourceLoader(file))
        return None


# Ahead of the path finder, which would otherwise load these files with bytecode
# caching through the package's search location.
if not any(isinstance(finder, _FolderFinder) for finder in sys.meta_path):
    sys.meta_path.insert(0, _FolderFinder())


def folder_paths_in(directory: str | Path) -> dict[str, Path]:
    """Name to path of the Episode folders directly inside ``directory``.

    A subfolder is an Episode folder when it holds any of the top-level part
    files, so a half-written folder is found and its gaps can be named.
    """
    directory = Path(directory)
    if not directory.is_dir():
        return {}
    top_level = [file for file in PARTS if "/" not in file]
    found: dict[str, Path] = {}
    for entry in sorted(directory.iterdir()):
        if not entry.is_dir() or entry.name.startswith((".", "__")):
            continue
        if any((entry / file).is_file() for file in top_level):
            found[entry.name] = entry.absolute()
    return found


def _load(path: str | Path) -> tuple[EpisodeFolder | None, list[str]]:
    folder = Path(path).absolute()
    name = folder.name
    if not folder.is_dir():
        return None, [f"{folder} is not a folder."]
    package = f"{_PACKAGE_PREFIX}{next(_package_numbers)}"
    _package_roots[package] = folder
    children = folder_paths_in(folder)
    found: list[str] = []
    parts: dict[str, ModuleType] = {}
    for file, names in PARTS.items():
        if not (folder / file).is_file():
            if file not in PARTS_FOR_CHILDREN:
                found.append(f"{name}/{file} is missing; it must define {', '.join(names)}.")
            elif children:
                found.append(
                    f"{name}/{file} is missing; it must define {', '.join(names)} "
                    f"because the folder holds child Episodes ({', '.join(children)})."
                )
            continue
        try:
            module = importlib.import_module(f"{package}.{file[:-3].replace('/', '.')}")
        except Exception as exc:  # the Episode's own code: report it, do not crash the reader
            found.append(f"{name}/{file} could not be loaded: {type(exc).__name__}: {exc}")
            continue
        for defined in names:
            if not hasattr(module, defined):
                found.append(f"{name}/{file} does not define {defined}.")
                continue
            value = getattr(module, defined)
            shape, words = _SHAPES[defined]
            if not shape(value):
                found.append(f"{name}/{file}: {defined} {words}.")
            elif defined in _CALLS:
                wrong = _argument_problem(defined, value)
                if wrong is not None:
                    found.append(f"{name}/{file}: {wrong}")
        parts[_part_name(file)] = module
    reader = parts.get("read_from_parent")
    accepts = getattr(reader, "ACCEPTS", None)
    required = getattr(reader, "REQUIRED", None)
    if isinstance(accepts, dict) and _names(required):
        for piece in required:
            if piece not in accepts:
                found.append(
                    f"{name}/messages/read_from_parent.py: REQUIRED names '{piece}', which ACCEPTS does not list."
                )
    if found:
        return None, found
    return EpisodeFolder(name=name, path=folder, parts=parts), []


def problems(path: str | Path) -> list[str]:
    """Plain sentences naming each file of the folder and what is wrong with it."""
    return _load(path)[1]


def load(path: str | Path) -> EpisodeFolder:
    """Load the Episode folder at ``path`` or raise EpisodeFolderError with its problems."""
    folder, found = _load(path)
    if folder is None:
        raise EpisodeFolderError(found)
    return folder


def children_in(directory: str | Path) -> dict[str, EpisodeFolder]:
    """The Episode folders directly inside ``directory``, loaded, by name."""
    return {name: load(path) for name, path in folder_paths_in(directory).items()}
