"""Make one training problem of an MLE-bench competition: draw.py COMPETITION N GIVEN OUT

GIVEN is the competition's public folder as the benchmark prepares it (its training set, the test set without
answers, description.md). Part of that training set is held out as a new test set, and the competition's own
prepare.py does it: the training set is laid out the way that program expects its raw download, and the program is run
with N in place of its fixed random state 0. So the new problem has the competition's own files, format, proportions
and checks, its answers are rows of the public training set, and the benchmark's own test answers are never read.

OUT/COMPETITION/prepared gets public/ (with description.md) and private/, laid out as the benchmark's registry expects,
so the benchmark's checker and grader work on it unchanged. Files that are only copied are hard links to GIVEN's when
both are on one filesystem, so GIVEN must not be changed afterwards; it may be deleted.

How a competition's training set is laid out as its program's raw download is particular to it, and is said in its
own folder beside this file (COMPETITION/layout.py, whose lay(given, raw, n) lays it out); where its program does not
split with a random state, that file says what N does instead.
"""

from __future__ import annotations

import importlib.util
import os
import shutil
import sys
import types
from pathlib import Path



def link(src, dst, **_):
    """shutil.copy and copyfile, as a hard link where one can be made."""
    dst = Path(dst)
    if dst.is_dir():
        dst = dst / Path(src).name
    src = os.path.realpath(src)
    try:
        os.link(src, dst)
    except OSError:
        shutil.copyfile(src, dst)
    return str(dst)


def linked_tree(src, dst, dirs_exist_ok=False, **_):
    return shutil.copytree(os.path.realpath(src), dst, dirs_exist_ok=dirs_exist_ok, copy_function=link)


SHUTIL = types.SimpleNamespace(**{n: getattr(shutil, n) for n in shutil.__all__ if hasattr(shutil, n)})
SHUTIL.copy = SHUTIL.copyfile = SHUTIL.copy2 = link
SHUTIL.copytree = linked_tree

SEED = [("random_state=0", "random_state={n}")]


def shown(*names, **renamed):
    """The raw folder holds these of GIVEN's entries, under the same or another name."""

    def lay(given: Path, raw: Path, n: int) -> dict:
        for new, old in [(x, x) for x in names] + [(k, v) for k, v in renamed.items()]:
            (raw / new).parent.mkdir(parents=True, exist_ok=True)
            (raw / new).symlink_to(given / old)
        return {}

    return lay


def unpacked(*names, archives):
    """As shown(), and the program's extract() of an archive gives the named part of GIVEN instead: ARCHIVES maps the
    archive's name to (that part, its name under the destination), or to None when the raw folder already holds it."""

    def lay(given: Path, raw: Path, n: int) -> dict:
        shown(*names)(given, raw, n)

        def extract(archive, dst, *_, **__):
            part = archives[Path(archive).name]
            if part is None:
                return
            source, name = given / part[0], Path(dst) / part[1]
            if source.suffix == ".zip":
                shutil.unpack_archive(source, name)
            elif source.exists():
                shutil.copytree(source, name)  # a true copy: the program may move or delete what it extracted
            else:
                name.mkdir(parents=True)

        return {"extract": extract}

    return lay


def layout(competition: str):
    """The lay() of the competition's own folder, which builds on the helpers above (from draw import shown)."""
    path = Path(__file__).resolve().parent / competition / "layout.py"
    if not path.is_file():
        raise SystemExit(f"draw.py: {competition} has no layout.py in its folder, so no training problem is drawn from it")
    sys.modules.setdefault("draw", sys.modules[__name__])
    spec = importlib.util.spec_from_file_location(f"layout of {competition}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.lay


def draw(competition: str, n: int, given: Path, out: Path) -> Path:
    import mlebench.competitions

    if n < 1:
        raise SystemExit("draw.py: draws are numbered from 1: 0 is the benchmark's own random state")
    given = given.resolve()
    home = out / competition
    raw, public, private = home / "raw", home / "prepared" / "public", home / "prepared" / "private"
    for folder in (raw, public, private):
        folder.mkdir(parents=True)
    laid = layout(competition)(given, raw, n)

    program = Path(mlebench.competitions.__file__ or list(mlebench.competitions.__path__)[0])
    program = (program if program.is_dir() else program.parent) / competition / "prepare.py"
    words = program.read_text(encoding="utf-8")
    for old, new in laid.get("words", SEED):
        if words.count(old) < 1:
            raise SystemExit(f"draw.py: {program} no longer holds {old!r}")
        words = words.replace(old, new.format(n=n))
    # Its neighbours in the competition's folder (a list of classes) are imported relative to it.
    package = types.ModuleType("drawn")
    package.__path__ = [str(program.parent)]
    sys.modules["drawn"] = package
    module = types.ModuleType("drawn.prepare")
    module.__package__, module.__file__ = "drawn", str(program)
    exec(compile(words, str(program), "exec"), module.__dict__)
    if "extract" in laid:
        module.extract = laid["extract"]
    if hasattr(module, "shutil"):
        module.shutil = SHUTIL
    module.prepare(raw, public, private)
    shutil.copyfile(given / "description.md", public / "description.md")
    shutil.rmtree(raw)  # links into GIVEN, and what the program unpacked
    return home


def check(competition: str, data: Path) -> str:
    """The benchmark's own grader on the new problem's sample submission: what it scores, when it can be graded."""
    from mlebench.grade import grade_csv
    from mlebench.registry import registry

    it = registry.set_data_dir(data).get_competition(competition)
    report = grade_csv(it.sample_submission, it)
    return f"the sample submission is {'valid' if report.valid_submission else 'NOT VALID'} and scores {report.score}"


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    made = draw(sys.argv[1], int(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]).resolve())
    print(sys.argv[1], sys.argv[2], "|", check(sys.argv[1], Path(sys.argv[4]).resolve()), flush=True)
