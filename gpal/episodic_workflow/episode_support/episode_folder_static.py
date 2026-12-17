"""A static reading of one Episode folder: where its files are broken, read without running any of them.

The designing Episode writes a folder one file a go and has no terminal, so it
cannot run or lint what it writes, and a folder that cannot load, or a name
wrong inside a function, shows only when a go runs. This reading names such
faults at once. Nothing of the folder is imported or run: every Python file is
compiled (which runs nothing), its names are resolved with ``symtable``, the
compiler's own scoping, and lines are found with ``ast``. Modules a file
imports are looked for first in the folder's own repository, by reading its
files (the folder can live in a repository the running Python knows nothing of,
whose packages may even share a name with this one's), and then through the
running Python's own finders, one package at a time, so that no package on the
way is imported either.

Code can pass this reading and still not work, so what it shows is worth
little as evidence that a folder works; its worth is that it is cheap, gives
the same answer every time, and says exactly where a folder is broken.

The contract read is the runner's own (``episode_runtime.episode_folder``): the
part files and the names each must define (``PARTS``), the parts needed only
by an Episode with children (``PARTS_FOR_CHILDREN``), and the arguments each
function part is called with (``_CALLS``, private there and held nowhere else).

Whether TOOLS in episode.py binds every tool task.py takes as ``tools["x"]``
is said by ``binds_library_tools`` of a folder that loads; it is said here only
when this reading finds the folder cannot load, so the same fact is never said
twice. ``tools.get("x")``, which that check does not read, is said here always.

The same reading is made of one Python file wherever it is, a script in a run's
working folder say (``static_reading_of_file``): the file tools give it back
with every Python file they write or patch, so an Episode that edits a file
learns in the same go whether it compiles, which names nothing defines and which
imports cannot be found. No contract is read of such a file; it is not asked to
be a part of anything. Such a file may run under another Python than this one,
so a module this Python does not find is said there as not known, not as a
problem.
"""

from __future__ import annotations

import ast
import builtins
import sys
import symtable
from dataclasses import dataclass, field
from importlib.machinery import PathFinder
from pathlib import Path
from typing import Any, Callable, Iterator

from episode_runtime.episode_folder import _CALLS, PARTS, PARTS_FOR_CHILDREN, folder_paths_in

__all__ = ["folder_reads_clean", "static_reading", "static_reading_of_file"]

# The package of GPAL's support library, which GPAL's own Episodes import; a built folder imports its own copies.
_LIBRARY = __name__.rpartition(".")[0]
# The shared library at the root of the repository, whose example Episodes import its modules.
_SHARED_LIBRARY = "function_library"

# Names a module has without binding them; ``builtins`` holds most module dunders (__name__, __doc__, __spec__) too.
_GIVEN_NAMES = frozenset(dir(builtins)) | {"__file__", "__builtins__", "__cached__", "__path__", "__annotations__"}

# Nodes whose inside is a scope of its own, and those of them whose inside does not run when the file is loaded.
_SCOPES = (
    ast.FunctionDef,
    ast.AsyncFunctionDef,
    ast.Lambda,
    ast.ClassDef,
    ast.ListComp,
    ast.SetComp,
    ast.DictComp,
    ast.GeneratorExp,
)
_DEFERRED = (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.GeneratorExp)

# An except clause naming one of these catches a failed import, so an import inside its try may be meant to fail.
_CATCH_IMPORT = {"ImportError", "ModuleNotFoundError", "Exception", "BaseException"}


@dataclass(frozen=True)
class _Parsed:
    """One Python file as read: its tree and scopes, or why it could not be read."""

    lines: list[str]
    tree: ast.Module | None = None
    table: symtable.SymbolTable | None = None
    syntax: SyntaxError | None = None
    unreadable: str | None = None
    star: str | None = None  # the module of the first ``from m import *``
    top: frozenset[str] = frozenset()  # every name bound at the top of the file

    def text(self, line: int | None) -> str | None:
        if line is None or not 1 <= line <= len(self.lines):
            return None
        return self.lines[line - 1].strip()


def _tables(table: symtable.SymbolTable) -> Iterator[symtable.SymbolTable]:
    yield table
    for child in table.get_children():
        yield from _tables(child)


def _bound_at_top(table: symtable.SymbolTable) -> frozenset[str]:
    """Every name the file binds as a global: at its top, or in a scope that declares it global and assigns it."""
    bound = {symbol.get_name() for symbol in table.get_symbols() if symbol.is_assigned() or symbol.is_imported()}
    for scope in _tables(table):
        bound |= {
            symbol.get_name()
            for symbol in scope.get_symbols()
            if symbol.is_declared_global() and (symbol.is_assigned() or symbol.is_imported())
        }
    return frozenset(bound)


def _parse(path: Path) -> _Parsed:
    try:
        source = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        return _Parsed(lines=[], unreadable=f"it is not UTF-8 text ({exc.reason} at byte {exc.start})")
    lines = source.splitlines()
    try:
        tree = compile(source, str(path), "exec", ast.PyCF_ONLY_AST, dont_inherit=True)
        # The whole compile, run on the tree, finds what parsing alone does not (a misplaced nonlocal, await or return).
        compile(tree, str(path), "exec", dont_inherit=True)
    except SyntaxError as exc:
        return _Parsed(lines=lines, syntax=exc)
    table = symtable.symtable(source, str(path), "exec")
    star = next(
        (
            "." * node.level + (node.module or "")
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom) and node.names[0].name == "*"
        ),
        None,
    )
    return _Parsed(lines=lines, tree=tree, table=table, star=star, top=_bound_at_top(table))


def _own_files(folder: Path) -> list[Path]:
    """The folder's own Python files: not those of the child Episode folders inside it, not bytecode caches, and
    not those under a ``tests`` folder: an Episode's own test files try it and are no part of it."""
    children = list(folder_paths_in(folder).values())
    return sorted(
        file
        for file in folder.rglob("*.py")
        if not {"__pycache__", "tests"} & set(file.relative_to(folder).parts[:-1])
        and not any(file.is_relative_to(child) for child in children)
    )


# What marks the top of a repository.
_REPOSITORY_MARKS = (".git", "pyproject.toml", "setup.py")


def _roots(folder: Path) -> tuple[str, ...]:
    """Where the folder's own repository keeps the modules it imports by their absolute names: the directory above
    the topmost package the folder is in, and the nearest directory above it that marks the top of a repository."""
    roots: list[str] = []
    top = folder
    while (top / "__init__.py").is_file():
        top = top.parent
    if top != folder:
        roots.append(str(top))
    marked = next(
        (here for here in folder.parents if any((here / mark).exists() for mark in _REPOSITORY_MARKS)),
        None,
    )
    if marked is not None and str(marked) not in roots:
        roots.append(str(marked))
    return tuple(roots)


# --- Names used that nothing defines -------------------------------------------------------------------------------


def _outside(node: ast.AST) -> list[ast.AST]:
    """The parts of a scope's node that the scope around it evaluates."""
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
        evaluated = [*node.args.defaults, *(default for default in node.args.kw_defaults if default is not None)]
        return evaluated if isinstance(node, ast.Lambda) else [*node.decorator_list, *evaluated]
    if isinstance(node, ast.ClassDef):
        return [*node.decorator_list, *node.bases, *node.keywords]
    return [node.generators[0].iter]


def _inside(node: ast.AST) -> list[ast.AST]:
    """The parts of a scope's node that are the scope's own; annotations are left out, as nothing needs them."""
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
        arguments = node.args
        own = [*arguments.posonlyargs, *arguments.args, *arguments.kwonlyargs]
        own += [argument for argument in (arguments.vararg, arguments.kwarg) if argument is not None]
        body = [node.body] if isinstance(node, ast.Lambda) else node.body
        return [*own, *getattr(node, "type_params", []), *body]
    if isinstance(node, ast.ClassDef):
        return [*getattr(node, "type_params", []), *node.body]
    elements = [node.key, node.value] if isinstance(node, ast.DictComp) else [node.elt]
    for number, generator in enumerate(node.generators):
        elements += [generator.target, *generator.ifs]
        if number:
            elements.append(generator.iter)
    return elements


def _is_annotation(parent: ast.AST, child: ast.AST) -> bool:
    """Whether ``child`` is a type written for a reader: an annotation, a type alias's value, a type parameter's
    bound or default."""
    if isinstance(parent, (ast.arg, ast.AnnAssign)):
        return child is parent.annotation
    if isinstance(parent, ast.TypeAlias):
        return child is not parent.name
    return isinstance(parent, (ast.TypeVar, ast.ParamSpec, ast.TypeVarTuple))


def _own(nodes: list[ast.AST]) -> Iterator[ast.AST]:
    """Every node a scope evaluates itself: of a scope inside it, only what the scope around it evaluates."""
    stack = list(reversed(nodes))
    while stack:
        node = stack.pop()
        yield node
        if isinstance(node, _SCOPES):
            stack.extend(reversed(_outside(node)))
        else:
            stack.extend(reversed([child for child in ast.iter_child_nodes(node) if not _is_annotation(node, child)]))


def _bound_names(node: ast.AST) -> list[str]:
    """The names ``node`` binds in the scope that evaluates it."""
    if isinstance(node, ast.Name):
        return [node.id] if isinstance(node.ctx, (ast.Store, ast.Del)) else []
    if isinstance(node, ast.arg):
        return [node.arg]
    if isinstance(node, (ast.Import, ast.ImportFrom)):
        return [alias.asname or alias.name.partition(".")[0] for alias in node.names]
    if isinstance(node, ast.Nonlocal):
        return list(node.names)
    if isinstance(node, ast.MatchMapping):
        return [node.rest] if node.rest else []
    if isinstance(node, ast.alias):
        return []  # its import binds it, above
    name = getattr(node, "name", None)  # def, class, except, match capture and type parameter names
    return [name] if isinstance(name, str) else []


@dataclass
class _Scope:
    bound: set[str] = field(default_factory=set)
    declared_global: set[str] = field(default_factory=set)
    is_class: bool = False


def _scope_of(own: list[ast.AST], is_class: bool) -> _Scope:
    scope = _Scope(is_class=is_class)
    for node in own:
        if isinstance(node, ast.Global):
            scope.declared_global.update(node.names)
        else:
            scope.bound.update(_bound_names(node))
    scope.bound -= scope.declared_global
    return scope


def _reaches_globals(name: str, chain: list[_Scope]) -> bool:
    """Whether a use of ``name`` in the innermost scope of ``chain`` is looked up among the module's globals."""
    for depth, scope in enumerate(reversed(chain)):
        if scope.is_class and depth:
            continue  # a class body's names are not seen by the scopes inside it
        if name in scope.declared_global:
            return True
        if name in scope.bound:
            return False
    return True




def _global_uses(tree: ast.Module) -> dict[str, tuple[int, bool]]:
    """Each name used where it is looked up among the module's globals: the line of its first such use, and whether
    any such use runs when the file is loaded. Uses inside annotations are left out."""
    found: dict[str, tuple[int, bool]] = {}

    def visit(nodes: list[ast.AST], chain: list[_Scope], at_load: bool) -> None:
        for node in _own(nodes):
            if isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Load, ast.Del)):
                if _reaches_globals(node.id, chain):
                    line, loads = found.get(node.id, (node.lineno, False))
                    found[node.id] = (min(line, node.lineno), loads or at_load)
            elif isinstance(node, _SCOPES):
                inside = _inside(node)
                scope = _scope_of(list(_own(inside)), is_class=isinstance(node, ast.ClassDef))
                visit(inside, [*chain, scope], at_load and not isinstance(node, _DEFERRED))

    visit(tree.body, [], True)
    return found


def _undefined(parsed: _Parsed) -> dict[str, tuple[int, bool]]:
    """The names the file uses that nothing defines, as ``_global_uses`` gives them.

    The compiler's scoping (symtable) says which names some scope looks up among
    the globals; ast says where. A name counts only when both find it used so,
    so an annotation, which ast leaves out, is never one.
    """
    looked_up = {
        symbol.get_name()
        for scope in _tables(parsed.table)
        for symbol in scope.get_symbols()
        if symbol.is_global() and symbol.is_referenced()
    }
    unbound = looked_up - parsed.top - _GIVEN_NAMES
    return {name: use for name, use in _global_uses(parsed.tree).items() if name in unbound}


# --- Imports ---------------------------------------------------------------------------------------------------------


def _catches_import_error(node: ast.Try | ast.TryStar) -> bool:
    for handler in node.handlers:
        if handler.type is None:
            return True
        caught = handler.type.elts if isinstance(handler.type, ast.Tuple) else [handler.type]
        if any(isinstance(kind, ast.Name) and kind.id in _CATCH_IMPORT for kind in caught):
            return True
    return False


def _imports(node: ast.AST, at_load: bool = True, guarded: bool = False) -> Iterator[tuple[Any, bool, bool]]:
    """Each import under ``node``, whether it runs when the file is loaded, and whether a try around it expects it
    may fail."""
    for child in ast.iter_child_nodes(node):
        tried = (
            isinstance(node, (ast.Try, ast.TryStar))
            and any(child is statement for statement in node.body)
            and _catches_import_error(node)
        )
        if isinstance(child, (ast.Import, ast.ImportFrom)):
            yield child, at_load, guarded or tried
        else:
            yield from _imports(child, at_load and not isinstance(child, _DEFERRED), guarded or tried)


@dataclass(frozen=True)
class _Found:
    origin: str | None  # None for a directory that is a package only by its name, and for a module built in
    locations: Any  # where its submodules are looked for; None when it is not a package
    own: bool = False  # found by reading the folders the reading was told to look in, not in the running Python


@dataclass(frozen=True)
class _LookIn:
    """Folders a top-level module is looked for in, read from the file system: ``first`` before the running Python's
    own modules, ``last`` only when the running Python does not have it."""

    first: tuple[str, ...] = ()
    last: tuple[str, ...] = ()


def _on_disk(name: str, locations: Any) -> _Found | None:
    """``name`` as the files in ``locations`` hold it: a module file or a package directory; nothing is imported."""
    spec = PathFinder.find_spec(name, list(locations)) if locations else None
    return None if spec is None else _Found(spec.origin, spec.submodule_search_locations, own=True)


def _running(name: str, parent: _Found | None) -> _Found | None:
    """``name`` as the running Python has it, held or found by its own finders inside ``parent``."""
    held = sys.modules.get(name)  # os.path is held under its name, though os is no package
    if held is not None:
        return _Found(getattr(held, "__file__", None), getattr(held, "__path__", None))
    if parent is not None and parent.locations is None:
        return None  # a module that is not a package holds no submodules
    locations = parent.locations if parent is not None else None
    spec = next(
        (spec for finder in sys.meta_path if (spec := finder.find_spec(name, locations)) is not None),
        None,
    )
    return None if spec is None else _Found(spec.origin, spec.submodule_search_locations)


def _find(module: str, look: _LookIn = _LookIn()) -> _Found | None:
    """Where ``module`` is, found one package at a time, so that no package on the way is imported; None when it is
    not there. Its top-level module is looked for in ``look.first``, then in the running Python, then in
    ``look.last``; a directory in ``look.first`` that is a package only by its name is taken last of all, as Python
    takes such a package only when no other is found. What is below it is looked for where it was found."""
    names = module.split(".")
    first = _on_disk(names[0], look.first)
    found = first if first is not None and first.origin is not None else None
    found = found or _running(names[0], None) or first or _on_disk(names[0], look.last)
    for depth in range(2, len(names) + 1):
        if found is None:
            return None
        name = ".".join(names[:depth])
        found = _on_disk(name, found.locations) if found.own else _running(name, found)
    return found


def _looked_for(module: str, look: _LookIn = _LookIn()) -> tuple[_Found | None, str]:
    """Where ``module`` is, or None with why this import fails."""
    try:
        found = _find(module, look)
    except Exception as exc:  # a finder of another package may raise on a name it was not made for
        return None, f"Looking for the module {module} raised {type(exc).__name__}: {exc}."
    return found, f"The module {module} cannot be found, so this import fails."


def _library_misses(
    module: str, found: _Found, names: list[str], parse: Callable[[Path], _Parsed], look: _LookIn = _LookIn()
) -> list[str]:
    """The names a ``from <module> import`` asks for that the module's source does not bind at its top, of a module
    of the library or one found in the folders the reading looks in: modules whose source is the one imported."""
    if found.origin is None or not found.origin.endswith(".py"):
        return []
    in_library = any(module == each or module.startswith(f"{each}.") for each in (_LIBRARY, _SHARED_LIBRARY))
    if not in_library and not found.own:
        return []
    parsed = parse(Path(found.origin))
    if parsed.tree is None or parsed.star:
        return []
    return [
        name
        for name in names
        if name not in parsed.top and (found.locations is None or _looked_for(f"{module}.{name}", look)[0] is None)
    ]


def _inits(folder: Path, directory: Path) -> list[Path]:
    """The ``__init__.py`` files the runner's loader runs on the way from the folder down to ``directory``."""
    run = []
    for here in [directory, *directory.parents]:
        if (here / "__init__.py").is_file():
            run.append(here / "__init__.py")
        if here == folder:
            return run
    return run


def _relative(
    folder: Path, file: Path, node: ast.ImportFrom, parse: Callable[[Path], _Parsed], above: str
) -> tuple[list[Path], list[str]]:
    """The folder's files a relative import runs, and what keeps it from working, in sentences; ``above`` says in
    words what the folder is to an import that reaches above it."""
    written = f"from {'.' * node.level}{node.module or ''} import {', '.join(alias.name for alias in node.names)}"
    base = file.parent
    for _ in range(node.level - 1):
        base = base.parent
    if not base.is_relative_to(folder):
        return [], [f"{written} reaches above {above}."]
    package: Path | None = base
    module_file = base / "__init__.py"
    if node.module:
        target = base.joinpath(*node.module.split("."))
        if target.with_suffix(".py").is_file():
            package, module_file = None, target.with_suffix(".py")
        elif target.is_dir():
            package, module_file = target, target / "__init__.py"
        else:
            where = target.relative_to(folder).as_posix()
            return [], [f"{written} names {where}.py, which the folder does not hold."]
    runs = _inits(folder, module_file.parent) + ([module_file] if module_file.is_file() else [])
    said: list[str] = []
    for alias in node.names:
        if alias.name == "*":
            continue
        if package is not None and (package / f"{alias.name}.py").is_file():
            runs.append(package / f"{alias.name}.py")
            continue
        if package is not None and (package / alias.name).is_dir():
            runs += _inits(folder, package / alias.name)
            continue
        there = parse(module_file) if module_file.is_file() else None
        if there is not None and (there.tree is None or there.star):
            continue  # what it binds cannot be told; a file that does not compile is said where it is read
        if there is not None and alias.name in there.top:
            continue
        defines = f"{module_file.relative_to(folder).as_posix()} does not define it" if there else ""
        if package is None:
            said.append(f"{written} asks for {alias.name}, and {defines}.")
            continue
        holds = f"the folder holds no {(package / alias.name).relative_to(folder).as_posix()}.py"
        said.append(f"{written} asks for {alias.name}, and {holds}" + (f" and {defines}." if there else "."))
    return runs, said


# --- The reading -----------------------------------------------------------------------------------------------------


# What an Episode folder is to a relative import that reaches above it.
_EPISODE_TOP = "the folder, which is the top of the Episode's own package"


class _Reading:
    """What the reading of one folder has found so far, file by file.

    ``look`` are the folders a top-level import is looked for in besides the
    running Python's own modules, and ``above`` what the folder is to a relative import
    that reaches above it. ``elsewhere`` is whether the files may run under
    another Python than the one reading them: a module this Python does not
    find may be installed there, so its import is then said not to be known,
    not to fail. An Episode folder is loaded by this Python, and there it fails."""

    def __init__(
        self, folder: Path, look: _LookIn = _LookIn(), above: str = _EPISODE_TOP, elsewhere: bool = False
    ) -> None:
        self.folder = folder
        self.look = look
        self.above = above
        self.elsewhere = elsewhere
        self.parsed: dict[str, _Parsed] = {}  # the folder's own files, by their path in it
        self.other: dict[Path, _Parsed] = {}  # files read for what they define: of the library, or of the folder
        self.problems: dict[str, list[dict[str, Any]]] = {}
        self.cannot: dict[str, list[str]] = {}
        # Files with a problem the runner's load meets if it runs that file, and the folder's files each file runs.
        self.breaks_load: set[str] = set()
        self.runs: dict[str, set[str]] = {}
        self.contract_broken = False

    def parse(self, path: Path) -> _Parsed:
        """``path`` as read, once in a reading: a library module is read for every import of it."""
        if path not in self.other:
            self.other[path] = _parse(path)
        return self.other[path]

    def add(self, file: str, line: int | None, what: str, at_load: bool = False, text: str | None = None) -> None:
        parsed = self.parsed.get(file)
        text = text or (parsed.text(line) if parsed is not None else None)
        self.problems.setdefault(file, []).append({"line": line, "what": what, "text": text})
        if at_load:
            self.breaks_load.add(file)

    def name(self, path: Path) -> str:
        return path.relative_to(self.folder).as_posix()

    def read_file(self, path: Path) -> None:
        file = self.name(path)
        parsed = self.parsed[file] = self.parse(path)
        if parsed.unreadable is not None:
            self.add(file, None, f"{file} cannot be read: {parsed.unreadable}.", at_load=True)
            self.cannot.setdefault(file, []).append("nothing in it is read, because it cannot be read as text")
            return
        if parsed.syntax is not None:
            error = parsed.syntax
            self.add(
                file,
                error.lineno,
                f"{file} does not compile: {error.msg} (line {error.lineno}, column {error.offset}).",
                at_load=True,
                text=(error.text or "").strip() or None,
            )
            self.cannot.setdefault(file, []).append(
                "its names, imports and arguments are not read, because it does not compile"
            )
            return
        if parsed.star is not None:
            self.cannot.setdefault(file, []).append(
                f"the names it uses are not checked, because it imports * from {parsed.star}, "
                "so what it defines cannot be told without importing it"
            )
        else:
            for name, (line, at_load) in sorted(_undefined(parsed).items(), key=lambda item: item[1][0]):
                self.add(
                    file,
                    line,
                    f"{name} is used here, and nothing defines it: {file} neither binds nor imports it at its top, "
                    "and it is not a builtin.",
                    at_load=at_load,
                )
        self.read_imports(path, file, parsed.tree)

    def read_imports(self, path: Path, file: str, tree: ast.Module) -> None:
        runs = self.runs.setdefault(file, set())
        for node, at_load, guarded in _imports(tree):
            if isinstance(node, ast.ImportFrom) and node.level:
                ran, said = _relative(self.folder, path, node, self.parse, self.above)
                if at_load:
                    runs.update(self.name(each) for each in ran)
            elif isinstance(node, ast.ImportFrom):
                found, why = _looked_for(node.module, self.look)
                asked = [alias.name for alias in node.names]
                said = self.not_found(file, node.module, why, guarded) if found is None else [
                    f"{node.module} does not define {name}, so this import fails."
                    for name in _library_misses(node.module, found, asked, self.parse, self.look)
                ]
            else:
                said = []
                for alias in node.names:
                    found, why = _looked_for(alias.name, self.look)
                    if found is None:
                        said += self.not_found(file, alias.name, why, guarded)
            if not guarded:
                for what in said:
                    self.add(file, node.lineno, what, at_load=at_load)

    def not_found(self, file: str, module: str, why: str, guarded: bool) -> list[str]:
        """What an import of a module this Python does not find says as a problem: ``why`` it fails, or nothing
        when the file may run under another Python, where it is noted instead as not known."""
        if not self.elsewhere:
            return [why]
        note = (
            f"whether {module} can be imported where this file runs is not known here: the Python that read the "
            "file does not find it"
        )
        if not guarded and note not in self.cannot.get(file, []):
            self.cannot.setdefault(file, []).append(note)
        return []

    def read_contract(self) -> None:
        """The runner's contract, part by part, read from each part's text."""
        children = folder_paths_in(self.folder)
        for file, names in PARTS.items():
            parsed = self.parsed.get(file)
            if parsed is None:
                if file not in PARTS_FOR_CHILDREN:
                    self.contract_broken = True
                    self.add(file, None, f"{file} is missing; the runner needs it to define {', '.join(names)}.")
                elif children:
                    self.contract_broken = True
                    self.add(
                        file,
                        None,
                        f"{file} is missing; the runner needs it to define {', '.join(names)}, because the folder "
                        f"holds child Episodes ({', '.join(children)}).",
                    )
                continue
            if parsed.tree is None:
                continue  # said where it is read
            for name in names:
                if name not in parsed.top:
                    if parsed.star is not None:
                        self.cannot.setdefault(file, []).append(
                            f"whether it defines {name} cannot be told, because it imports * from {parsed.star}"
                        )
                    else:
                        self.contract_broken = True
                        self.add(file, None, f"{file} does not define {name}, which the runner needs of it.")
                elif name in _CALLS:
                    self.read_arguments(file, parsed, name)

    def read_arguments(self, file: str, parsed: _Parsed, name: str) -> None:
        defs = [
            node
            for node in _top_statements(parsed.tree.body)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == name
        ]
        if not defs:
            self.cannot.setdefault(file, []).append(
                f"the arguments of {name} are not read, because it is not bound by a def in this file"
            )
            return
        node = defs[-1]
        for what in _argument_words(name, node):
            self.contract_broken = True
            self.add(file, node.lineno, what)

    def read_tools(self) -> None:
        """Each tool task.py takes by a constant name, against the constant names TOOLS in episode.py binds."""
        task, episode = self.parsed.get("task.py"), self.parsed.get("episode.py")
        if task is None or task.tree is None or episode is None or episode.tree is None:
            return
        bound = _tools_bound(episode.tree)
        if bound is None:
            if "TOOLS" in episode.top:
                self.cannot.setdefault("episode.py", []).append(
                    "TOOLS is not written as a dict with constant names, so the tools task.py takes are not "
                    "checked against it"
                )
            return
        cannot_load = self.cannot_load()
        for tool, (line, by_get) in _tools_taken(task.tree).items():
            if tool in bound:
                continue
            if by_get:
                self.add(
                    "task.py",
                    line,
                    f'task.py takes tools.get("{tool}"), and TOOLS in episode.py does not bind "{tool}", '
                    "so it gets None.",
                )
            elif cannot_load:
                self.add(
                    "task.py",
                    line,
                    f'task.py takes tools["{tool}"], and TOOLS in episode.py does not bind "{tool}", '
                    "so a go that reaches this line fails.",
                )

    def cannot_load(self) -> bool:
        """Whether something found already keeps the runner from loading the folder: a part missing or not as the
        runner calls it, or a problem met while loading a file the load runs."""
        if self.contract_broken:
            return True
        start = [self.name(each) for each in _inits(self.folder, self.folder)]
        start += [file for file in PARTS if file in self.parsed]
        start += [self.name(each) for file in start for each in _inits(self.folder, (self.folder / file).parent)]
        ran: set[str] = set()
        while start:
            file = start.pop()
            if file not in ran:
                ran.add(file)
                start.extend(self.runs.get(file, ()))
        return bool(ran & self.breaks_load)

    def found(self, file: str) -> list[dict[str, Any]]:
        """The problems of ``file``, by line, those of the whole file first."""
        return sorted(self.problems.get(file, []), key=lambda problem: problem["line"] or 0)

    def result(self) -> dict[str, Any]:
        problems = {file: self.found(file) for file in sorted(self.problems)}
        clean = sorted(file for file in self.parsed if file not in problems)
        read = len(self.parsed)
        # A part that is missing was not read and is not clean: it counts against the share as a file with a problem
        # does, or a folder with half its files written would read as wholly clean.
        counted = len(set(self.parsed) | set(problems))
        return {
            "problems": problems,
            "clean": clean,
            "cannot_read": dict(sorted(self.cannot.items())),
            "files_read": read,
            "share_clean": len(clean) / counted if counted else None,
            "loads": bool(self.parsed) and not self.cannot_load(),
        }


def _top_statements(nodes: list[ast.AST]) -> Iterator[ast.AST]:
    """The statements run at the top of a file, those inside an if, try, with or loop there included."""
    for node in nodes:
        yield node
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            yield from _top_statements(
                [child for child in ast.iter_child_nodes(node) if isinstance(child, (ast.stmt, ast.excepthandler))]
            )


def _argument_words(name: str, node: ast.FunctionDef | ast.AsyncFunctionDef) -> list[str]:
    """What keeps the def of the function part ``name`` from being called as the runner calls it, in sentences.

    The runner passes exactly its arguments, by position; the parameters must be
    those, by name and in order (a ``*args`` may stand for the last of them).
    """
    called = _CALLS[name]
    arguments = node.args
    positional = [argument.arg for argument in (*arguments.posonlyargs, *arguments.args)]
    if arguments.vararg is not None:
        fits = positional == list(called[: len(positional)])
    else:
        fits = positional == list(called)
    needed_keywords = [
        argument.arg for argument, default in zip(arguments.kwonlyargs, arguments.kw_defaults) if default is None
    ]
    said = []
    if not fits or needed_keywords:
        said.append(
            f"{name} takes ({ast.unparse(arguments)}); the runner calls it as {name}({', '.join(called)}), "
            "by position, so it must take exactly those."
        )
    if name == "go" and not isinstance(node, ast.AsyncFunctionDef):
        said.append(f"go is a plain def; the runner awaits it, so it must be async def go({', '.join(called)}).")
    return said


def _constant_keys(value: ast.AST) -> set[str] | None:
    """The names a dict written in the source holds, or None when any is not a constant written there."""
    if isinstance(value, ast.Dict):
        keys = [key.value if isinstance(key, ast.Constant) else None for key in value.keys]
        return set(keys) if all(isinstance(key, str) for key in keys) else None
    if isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id == "dict" and not value.args:
        keys = [keyword.arg for keyword in value.keywords]
        return set(keys) if all(keys) else None
    return None


def _tools_bound(tree: ast.Module) -> set[str] | None:
    """The constant names TOOLS binds at the top of episode.py, or None when they cannot be read from the source:
    TOOLS made by code, or changed by a call such as ``TOOLS.update``."""
    bound: set[str] | None = None
    for node in _top_statements(tree.body):
        if isinstance(node, ast.Assign):
            targets = node.targets
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            targets = [node.target]
        else:
            targets = []
        for target in targets:
            if isinstance(target, ast.Name) and target.id == "TOOLS":
                bound = _constant_keys(node.value)
            elif isinstance(target, ast.Subscript) and getattr(target.value, "id", None) == "TOOLS":
                key = target.slice
                named = isinstance(key, ast.Constant) and isinstance(key.value, str)
                bound = bound | {key.value} if named and bound is not None else None
        if (
            isinstance(node, ast.Expr)
            and isinstance(node.value, ast.Call)
            and isinstance(node.value.func, ast.Attribute)
            and isinstance(node.value.func.value, ast.Name)
            and node.value.func.value.id == "TOOLS"
        ):
            bound = None
    return bound


def _tools_taken(tree: ast.Module) -> dict[str, tuple[int, bool]]:
    """Each tool the file takes from ``tools`` by a constant name: the line it is first taken on, and whether it is
    taken only with ``tools.get``."""
    taken: dict[str, tuple[int, bool]] = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name) and node.value.id == "tools":
            key, by_get = node.slice, False
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "get"
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "tools"
            and node.args
        ):
            key, by_get = node.args[0], True
        else:
            continue
        if isinstance(key, ast.Constant) and isinstance(key.value, str):
            line, only_get = taken.get(key.value, (node.lineno, True))
            taken[key.value] = (min(line, node.lineno), only_get and by_get)
    return taken


def static_reading(path: str | Path) -> dict[str, Any]:
    """Where the Episode folder at ``path`` is broken, read from its files' text without importing or running them.

    Every Python file of the folder is read (not those of its child Episode
    folders, nor its own test files under ``tests``, which are no parts of it):
    whether it compiles, the names it uses that nothing defines, the imports that
    cannot be found, and, for its parts, the runner's contract. An absolute import
    is looked for first in the folder's own repository (see ``_roots``), and a
    name asked of a module found there is checked against that module's file.
    Returns ``{"problems", "clean", "cannot_read", "files_read", "share_clean", "loads"}``
    ("loads" is whether nothing found keeps the runner from loading the folder):
    the problems by file, each ``{"line", "what", "text"}`` (line and text None
    when the problem is of the whole file, a part missing included); the files
    read with no problem; what could not be read in a file, and why; how many
    files were read; and the share read clean, of the files read and the parts
    that are missing, so that a part not yet written counts against it as a file
    with a problem does (a path that is not a folder reads 0.0).
    """
    folder = Path(path).absolute()
    reading = _Reading(folder, _LookIn(first=_roots(folder)))
    if not folder.is_dir():
        reading.add(str(path), None, f"{path} is not a folder.")
        return reading.result()
    for file in _own_files(folder):
        reading.read_file(file)
    reading.read_contract()
    reading.read_tools()
    return reading.result()


def _package_top(directory: Path) -> Path:
    """The top of the package a file in ``directory`` is in: the highest folder reached from it through folders that
    hold an ``__init__.py``; ``directory`` itself when it holds none."""
    top = directory
    while (top / "__init__.py").is_file() and (top.parent / "__init__.py").is_file():
        top = top.parent
    return top


def static_reading_of_file(path: str | Path) -> dict[str, Any]:
    """Where the one Python file at ``path`` is broken, read from its text without importing or running it.

    The file can be anything anywhere: no contract is read of it. Whether it
    compiles, the names it uses that nothing defines, and the imports that cannot
    be found, as Python would look for them running the file where it is: a
    relative import against the file's own folder (up to the top of the package
    it is in), a top-level one in the file's folder and the folder holding its
    package besides where this process's Python looks. Which Python will run the
    file cannot be known here, so a module this Python does not find is said
    under ``cannot_read``, not as a problem: a correct import of a module
    installed only for the file's own Python must not read as wrong. What fails
    whichever Python runs it is a problem: a relative import of a file that is
    not there or that reaches above the top, and a name asked of a module of the
    library or one beside the file whose source does not bind it. Returns
    ``{"problems", "cannot_read", "clean"}``: the problems by line, each
    ``{"line", "what", "text"}`` (line and text None when the problem is of the
    whole file); what could not be read in it, and why; and whether it has no
    problem.
    """
    file = Path(path).absolute()
    if not file.is_file():
        return {"problems": [{"line": None, "what": f"{path} is not a file.", "text": None}], "cannot_read": [], "clean": False}
    top = _package_top(file.parent)
    if (top / "__init__.py").is_file():
        beside, above = (str(file.parent), str(top.parent)), f"{top.name}, the top of the package the file is in"
    else:
        beside, above = (str(file.parent),), "the file's own folder"
    reading = _Reading(top, _LookIn(last=beside), above, elsewhere=True)
    reading.read_file(file)
    name = reading.name(file)
    problems = reading.found(name)
    return {"problems": problems, "cannot_read": reading.cannot.get(name, []), "clean": not problems}


def folder_reads_clean(path: str | Path) -> dict[str, Any]:
    """``static_reading`` of the folder in a check's form: passed when no file has a problem.

    The reason names every problem with its file and line, so that
    whoever reads it knows what to put right.
    """
    tried = {
        "how": "every Python file of the folder at "
        f"{path} read from its text, nothing of it imported or run: whether it compiles, the names it uses that "
        "nothing defines, the imports that cannot be found, and each part against the runner's contract"
    }
    seen = static_reading(path)
    found = [
        f"{file}" + (f" line {problem['line']}" if problem["line"] is not None else "") + f": {problem['what']}"
        for file, problems in seen["problems"].items()
        for problem in problems
    ]
    read = f"{len(seen['clean'])} of {seen['files_read']} Python files read clean."
    if not found:
        reason = f"{read} Every file compiles, every name used is defined, every import is found, and every part is "
        reason += "written as the runner calls it."
    else:
        reason = f"{read} " + " ".join(found)
    if seen["cannot_read"]:
        reason += " Not read: " + "; ".join(
            f"{file}: {', and '.join(why)}" for file, why in seen["cannot_read"].items()
        ) + "."
    return {"passed": not found, "tried": tried, "seen": seen, "reason": reason}
