"""Where the design of one child Episode folder stands, as the next choice needs it.

The folder is shown as the last go left it, read from the record and not from
the disk: a sitting's outcome keeps what it wrote, changed or removed, and
which of the folder's parts load as it left them. A go that is made
again after its run was cut off then shows the model exactly what the cut-off
attempt showed, even when that attempt's sitting had already written files, so
the answer the model gave is taken from the record and never asked for twice.
Before the first go the folder is what the run starts from: the folder being
revised, or nothing.

Every sitting is checked by code as soon as it ends, so the checks most recently
made are always of the folder as the last go left it. The made-up inputs of the
most recent check go are kept, because code checks every later sitting again
with them.
"""

from __future__ import annotations

from pathlib import Path

from method_loop.episode_folder import PARTS, problems


def source_folder(given: dict) -> Path | None:
    """The folder a revision starts from: "revise" as a path, or else as a name inside the directory; None when
    this is no revision."""

    if "revise" not in given:
        return None
    as_path = Path(given["revise"])
    return (as_path if as_path.is_dir() else Path(given["directory"]) / given["revise"]).resolve()


def contents(folder: Path) -> dict[str, str]:
    """Each file under the folder by its path inside it, with its text; Python's bytecode caches are not the folder's."""

    if not folder.is_dir():
        return {}
    return {
        path.relative_to(folder).as_posix(): path.read_text(encoding="utf-8", errors="replace")
        for path in sorted(folder.rglob("*"))
        if path.is_file() and "__pycache__" not in path.parts
    }


def part_loads(folder: Path, held: dict[str, str]) -> dict[str, bool]:
    """Each part of the folder that is there, or that a problem names, and whether it loads.

    ``held`` is what the folder holds, as ``contents`` reads it. ``problems``
    begins each sentence about a file with the folder's name and that file, so
    a part loads when it is there and no sentence begins with it; a part that is
    not there and that nothing names is optional and left out. ``problems``
    releases what it loaded.
    """

    sentences = problems(folder) if folder.is_dir() else []
    loads = {}
    for file in PARTS:
        named = any(sentence.startswith(f"{folder.name}/{file}") for sentence in sentences)
        if file in held or named:
            loads[file] = file in held and not named
    return loads


def _start(given: dict) -> tuple[dict[str, str], dict[str, bool]]:
    """The folder before the first go, and which of its parts load: the folder being revised, or nothing.

    The folder being revised belongs to an Episode that has run, and this one
    does not change it.
    """

    source = source_folder(given)
    if source is None or not source.is_dir():
        return {}, {}
    held = contents(source)
    return held, part_loads(source, held)


def _last_sitting(outcome: dict) -> dict:
    return {
        "work_on": outcome["work_on"],
        "account": outcome["account"],
        "changed": sorted(outcome["wrote"]),
        "failure": outcome["failure"],
    }


def internal_summary(given: dict, outcomes: list[dict]) -> dict:
    """What it was given; every file of the folder as the last go left it, by its path inside the folder, with its
    text (None for a part that is missing) and, for each of the folder's parts, whether it loads (None for any other
    file); the checks most recently made, by a check go or right after a sitting; the made-up inputs of the most
    recent check go, or None before any; what the last sitting was asked to do, what it changed and what it said;
    and, when the last go's answer from the model could not be used, what the model gave and why it was refused, so
    the next choice can see it."""

    held, loads = _start(given)
    for outcome in outcomes:
        if "wrote" in outcome:
            for path, text in outcome["wrote"].items():
                if text is None:
                    del held[path]
                else:
                    held[path] = text
            loads = outcome["loads"]
    files = {path: {"loads": loads.get(path), "text": text} for path, text in sorted(held.items())}
    files |= {file: {"loads": False, "text": None} for file in loads if file not in held}
    checked = [outcome for outcome in outcomes if "checks" in outcome]
    check_goes = [outcome for outcome in outcomes if outcome.get("did") == "check"]
    sittings = [outcome for outcome in outcomes if outcome.get("did") == "sitting"]
    last = outcomes[-1] if outcomes else {}
    return {
        "given": given,
        "files": files,
        "checks": checked[-1]["checks"] if checked else {},
        "made_up": check_goes[-1]["made_up"] if check_goes else None,
        "last_sitting": _last_sitting(sittings[-1]) if sittings else None,
        "rejected": last.get("rejected") if last.get("did") == "nothing" else None,
    }
