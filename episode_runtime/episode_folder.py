"""Finding and loading an Episode folder.

An Episode is found by its folder; the files of the folder are its parts. This
module says which files a folder must hold and which names each must define
(``PARTS``, the only list of them), says in plain words what a folder
lacks or gets wrong (a function part that does not take the arguments the
contract calls it with included, and a module bound in ``TOOLS`` where the
function inside it was meant), and loads a folder's files as that Episode's
own private modules.

Files are loaded privately: every load of a folder becomes its own package with
a fresh name, so two Episodes whose files have the same names never share a
module, and a second load of the same folder never sees state the first left
behind. A folder's files may import each other relatively (``from .credit
import credit``); they may not reach into another Episode.

A load keeps its private modules until it is released: ``release(folder)`` lets
them go, ``loaded(path)`` releases the folder it yields when the block ends, and
``problems(path)`` releases what it loaded to judge. A long run loads many
folders, and without this every load would stay in ``sys.modules`` for good.
``content_hash(path)`` names a folder's own files as they are now, so a record
can tell whether an Episode has changed since it ran: a changed Episode is a
new Episode.

The task's ``go(summary, tools, children)`` returns one dict, the outcome of
that go. ``children`` is information only: the names of the child Episodes
there are, the directory new child Episode folders are written to, and
``children.goes(name)``, the goes of the last run of that child that has ended,
whether it reported or failed. That list, which ``read_from_child(child,
report, summary, goes)`` also receives as ``goes``, has one entry per go of the
run, in order, counted from 1 as the record counts them::

    {"go": 1, "outcome": {...},
     "calls": [{"call": 1, "tool": "run_command", "library": "module.qualname",
                "arguments": {...}, "returned": {...}}]}

where a call that raised holds ``"raised": "Type: words"`` in place of
``"returned"``, and ``"library"`` is None for a function written in the
Episode's own folder, save its own copy of a library function in its support,
``"support.<module>.<name>"``. Each entry also holds ``"seconds"`` (how long the go
took, the runs of the children it commissioned included), ``"credit_before"``,
``"credit_after"``, ``"fit"`` (what ``fit`` returned after the go) and
``"stop"`` (what ``should_stop`` answered; None when the fit was not fitted),
each None where the record of the go lacks it. ``children.last_run(name)``
gives that run whole: ``{"run", "folder", "message", "settings", "goes"}``,
or None when the child has not ended a run. A go that commissions children
says so in its outcome (``"commission"``); the run, not the task, carries the
children out.

A folder may hold ``yield_estimator_settings.json`` beside its
``yield_estimator.py``: tuned settings, a JSON object whose keys are keys of
``SETTINGS`` and whose values are each of the kind of the value they replace
(a nested object by the same rule, key by key). ``fit`` and ``should_stop``
are then given ``SETTINGS`` with those keys replaced (``folder.settings``);
without the file, ``SETTINGS`` as it is. A file that breaks the rule is one of
the folder's problems.
"""

from __future__ import annotations

import contextlib
import copy
import hashlib
import importlib
import importlib.abc
import importlib.util
import inspect
import itertools
import json
import os
import reprlib
import sys
from dataclasses import dataclass, field
from pathlib import Path
from types import ModuleType
from typing import Any, Callable, Iterator, Mapping

__all__ = [
    "PARTS",
    "PARTS_FOR_CHILDREN",
    "SETTINGS_FILE",
    "EpisodeFolder",
    "EpisodeFolderError",
    "children_in",
    "content_hash",
    "folder_paths_in",
    "load",
    "loaded",
    "problems",
    "release",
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

# Tuned settings of the yield estimator. A folder need not hold it, so it is not one of PARTS.
SETTINGS_FILE = "yield_estimator_settings.json"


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


def _what_it_is(value: Any) -> str:
    if value is None:
        return "None"
    return f"the {type(value).__name__} {reprlib.repr(value)}"


def _importable_as(module: ModuleType, package: str) -> str:
    """How ``episode.py`` names ``module`` in an import: relatively when it is one of the folder's own files."""
    if module.__name__ == package or module.__name__.startswith(f"{package}."):
        return "." + module.__name__[len(package) + 1 :]
    return module.__name__


def _module_entry_words(entry: str, module: ModuleType, package: str) -> str:
    """What is wrong with ``TOOLS[entry]`` being ``module``, and the import that gives a function instead.

    Worked out from the module object alone: a module that holds a function
    named like the entry gives that exact import; otherwise the functions it
    defines itself are named, so the one meant can be imported from it.
    """
    where = _importable_as(module, package)
    said = f'TOOLS["{entry}"] is the module {where}, not a function'
    if entry.isidentifier() and callable(getattr(module, entry, None)):
        return f"{said}; import the function from it: from {where} import {entry}."
    defined = [
        name
        for name, held in vars(module).items()
        if not name.startswith("_") and inspect.isfunction(held) and held.__module__ == module.__name__
    ]
    if not defined:
        return f"{said}, and it defines no function of its own; import the function meant from the module that defines it."
    return (
        f"{said}; it defines {', '.join(defined)}: import the one meant from it, "
        f"for example: from {where} import {defined[0]}."
    )


def _tools_words(value: Any, package: str) -> str:
    """Each thing about ``TOOLS`` that keeps it from being a dict of name to function, in plain sentences."""
    if not isinstance(value, dict):
        return f"TOOLS is {_what_it_is(value)}, not a dict."
    said = []
    for entry, tool in value.items():
        if not isinstance(entry, str):
            said.append(f"TOOLS has the name {entry!r}, which is not text.")
        elif isinstance(tool, ModuleType):
            said.append(_module_entry_words(entry, tool, package))
        elif not callable(tool):
            said.append(f'TOOLS["{entry}"] is {_what_it_is(tool)}, not a function.')
    return " ".join(said)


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


def _kind(value: Any) -> str:
    """The kind of a setting's value, in words; a tuned value must be of the kind of the value it replaces."""
    if isinstance(value, bool):
        return "true or false"
    if isinstance(value, (int, float)):
        return "a number"
    if isinstance(value, str):
        return "text"
    if isinstance(value, (list, tuple)):
        return "a list"
    if isinstance(value, dict):
        return "an object"
    if value is None:
        return "null"
    return f"the {type(value).__name__}"


def _tuned_problems(tuned: Mapping[str, Any], settings: Mapping[Any, Any], where: str) -> list[str]:
    """What keeps each key of ``tuned`` from replacing the same key of ``settings``, in plain sentences."""
    said = []
    for key, value in tuned.items():
        if key not in settings:
            held = ", ".join(repr(name) for name in settings) or "nothing"
            said.append(f"{where} names '{key}', which SETTINGS does not hold there; it holds: {held}.")
        elif _kind(value) != _kind(settings[key]):
            said.append(
                f"{where}: '{key}' is {_kind(value)}, and the value it replaces is {_kind(settings[key])}; "
                "a tuned value must be of the kind of the value it replaces."
            )
        elif isinstance(value, dict):
            said.extend(_tuned_problems(value, settings[key], f"{where} under '{key}'"))
    return said


def _refuse_constant(name: str) -> Any:
    raise ValueError(f"{name} is not a finite number")


def _read_tuned(folder: Path, estimator: ModuleType | None) -> tuple[dict[str, Any], list[str]]:
    """The tuned settings the folder's settings file holds, and what is wrong with it; ``{}`` when it has none."""
    file = folder / SETTINGS_FILE
    if not file.is_file():
        return {}, []
    where = f"{folder.name}/{SETTINGS_FILE}"
    try:
        tuned = json.loads(file.read_text(encoding="utf-8"), parse_constant=_refuse_constant)
    except ValueError as exc:  # bytes that are not text, text that is not JSON, and NaN or Infinity
        return {}, [f"{where} is not JSON: {exc}."]
    if not isinstance(tuned, dict):
        return {}, [f"{where} is {_what_it_is(tuned)}; it must be a JSON object of SETTINGS key to tuned value."]
    settings = getattr(estimator, "SETTINGS", None)
    if not isinstance(settings, dict):
        return tuned, []  # yield_estimator.py is named for that already; the file is judged once SETTINGS is a dict
    return tuned, _tuned_problems(tuned, settings, where)


def _replaced(settings: Mapping[Any, Any], tuned: Mapping[str, Any]) -> dict[Any, Any]:
    merged = copy.deepcopy(dict(settings))
    for key, value in tuned.items():
        merged[key] = _replaced(merged[key], value) if isinstance(value, dict) else copy.deepcopy(value)
    return merged


@dataclass(frozen=True)
class EpisodeFolder:
    """One loaded Episode folder: its name, where it is, its parts by name, and its tuned settings.

    ``tuned`` is what the folder's settings file holds, ``{}`` when it holds none.
    """

    name: str
    path: Path
    parts: Mapping[str, ModuleType]
    tuned: Mapping[str, Any] = field(default_factory=dict)

    @property
    def settings(self) -> dict[Any, Any]:
        """What ``fit`` and ``should_stop`` are given: ``SETTINGS`` with the tuned keys replaced, a fresh copy."""
        settings = self.parts["yield_estimator"].SETTINGS
        if not self.tuned:
            return copy.deepcopy(settings)
        return _replaced(settings, self.tuned)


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
                if defined == "TOOLS":
                    # Say which entry is wrong and what it is, so a module bound in place
                    # of the function inside it is put right by one import.
                    found[-1] += f" {_tools_words(value, package)}"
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
    tuned, wrong = _read_tuned(folder, parts.get("yield_estimator"))
    found.extend(wrong)
    if found:
        # Nobody receives a folder that did not load, so nobody else could release it.
        _release_package(package)
        return None, found
    return EpisodeFolder(name=name, path=folder, parts=parts, tuned=tuned), []


def _release_package(package: str) -> None:
    _package_roots.pop(package, None)
    inside = f"{package}."
    for module in [module for module in sys.modules if module == package or module.startswith(inside)]:
        del sys.modules[module]


def release(folder: EpisodeFolder) -> None:
    """Remove the private modules of this load of ``folder``; other loads are untouched.

    Functions already taken from its parts keep working; a relative import made
    after the release finds nothing, so release a folder once its run has ended.
    Releasing a folder twice does nothing the second time.
    """
    for package in {module.__name__.partition(".")[0] for module in folder.parts.values()}:
        _release_package(package)


@contextlib.contextmanager
def loaded(path: str | Path) -> Iterator[EpisodeFolder]:
    """Load the Episode folder at ``path`` for the block, and release it when the block ends.

    Raises EpisodeFolderError, as ``load`` does, when the folder has problems.
    """
    folder = load(path)
    try:
        yield folder
    finally:
        release(folder)


def problems(path: str | Path) -> list[str]:
    """Plain sentences naming each file of the folder and what is wrong with it.

    Nothing it loaded to judge the folder is kept.
    """
    folder, found = _load(path)
    if folder is not None:
        release(folder)
    return found


def load(path: str | Path) -> EpisodeFolder:
    """Load the Episode folder at ``path`` or raise EpisodeFolderError with its problems.

    The folder's modules are kept until ``release(folder)``; code that only
    looks at a folder uses ``loaded(path)`` or ``problems(path)`` instead.
    """
    folder, found = _load(path)
    if folder is None:
        raise EpisodeFolderError(found)
    return folder


def children_in(directory: str | Path) -> dict[str, EpisodeFolder]:
    """The Episode folders directly inside ``directory``, loaded, by name; each is released by its caller."""
    return {name: load(path) for name, path in folder_paths_in(directory).items()}


# Written by Python beside the files, not by whoever wrote the Episode.
_NOT_THE_EPISODES_OWN = "__pycache__"


def content_hash(path: str | Path) -> str:
    """A hash of the Episode folder's own files as they are now, hex.

    Every file under the folder counts, by its path inside the folder and its
    bytes (the settings file too, so a run under tuned settings is told apart
    from one under others), except those of the child Episode folders directly inside it (each
    of those is an Episode of its own) and Python's bytecode caches. Two folders
    holding the same files hash the same wherever they are; a change to any one
    file, its name included, changes the hash.
    """
    folder = Path(path).absolute()
    if not folder.is_dir():
        raise EpisodeFolderError([f"{folder} is not a folder."])
    children = set(folder_paths_in(folder).values())
    digest = hashlib.sha256()
    for directory, subdirectories, files in os.walk(folder):
        here = Path(directory)
        subdirectories[:] = sorted(
            name for name in subdirectories if name != _NOT_THE_EPISODES_OWN and here / name not in children
        )
        for name in sorted(files):
            file = here / name
            relative = file.relative_to(folder).as_posix().encode("utf-8")
            content = file.read_bytes()
            # Lengths first, so no two different sets of files run together into the same bytes.
            digest.update(f"{len(relative)}:{len(content)}:".encode("ascii"))
            digest.update(relative)
            digest.update(content)
    return digest.hexdigest()
