"""Finding, in a large library, the few things that bear on what is being designed.

The library holds thousands of things. Most are tools, kept so that its example Episodes are complete; a few carry a
design: how a credit, a scoring sheet, a stop rule or a message is made. A designer shown all of it sees nothing, and
a designer shown whatever shares a word with its request is shown the tools, because there are more of them. So the
library is shown as a map (its folders by type, each with what it says of itself and how much it holds), and a
request is answered by rank, from two measures read from the library as it stands:

- how rare a word is: a word of the request that few lessons hold says more than one that most hold, so it counts for
  more ("compromise" outweighs "credit");
- how directly the example Episodes use a thing: a function an Episode's own file imports is part of how that Episode
  is made, and one that only other library files import is a tool behind it.

Nothing here names an entry, and no library file is imported: everything is read from the files (their text, their
lessons, the example cards), so a thing added to the library, changed or taken out changes what is found and nothing
else, and a library file that needs a package this environment lacks is still found and described.
"""

from __future__ import annotations

import ast
import asyncio
import json
import math
import re
from functools import lru_cache
from pathlib import Path
from typing import Any

from gpal.episodic_workflow.episode_support import example_lookup, lesson_lookup
from gpal.episodic_workflow.episode_support.example_lookup import _SAY_NOTHING, _WORD
from gpal.episodic_workflow.episode_support.library_copies import EPISODES, LIBRARY
from gpal.episodic_workflow.episode_support.model_asking import Rejection, ask_model

# How much a word found in what a lesson is about counts, against one found only in when to use it. Tuned settings of
# the ranking: what a thing is named and what its lesson is about say more than the cases it lists.
ABOUT_WEIGHT = 1.0
USE_WHEN_WEIGHT = 0.7
# What a thing's rank is multiplied by, by how many imports stand between it and an example Episode's own file: one
# (the Episode's file imports it), two (it is imported by a file an Episode's file imports), or more. A lesson of an
# example Episode itself counts as one. Tuned settings: they decide how far a design stands above the tools behind it.
REACH_WEIGHT = {1: 0.8, 2: 0.5}
FAR_WEIGHT = 0.3
# What the rank of a thing made for Episodes built here, or of an example Episode, is multiplied by.
READY_WEIGHT = 1.0
# What the rank of a lesson that bears on the part being designed is multiplied by. A tuned setting.
PART_WEIGHT = 1.5
# The library's own record of which of its files are copies of another system's code (the file each is a copy of).
# Such a file runs on that system and is read as an example; a file that is not in it was made for Episodes built
# here and is ready to copy and bind, so it never counts as a tool behind something else.
BROUGHT = "brought_from.json"
# The endings a word is found without, so that "merging" finds "merge" and "ranked" finds "ranking".
# The reading of a request's leading lessons by the model. A lesson is read when its rank is at least READ_SHARE of
# the best rank found: below that it shares words with the request and little else. READ_AT_ONCE is how many one ask
# shows, a page of the reading, and READ_MOST how many are read for one request, in asks made side by side; lessons
# past it are counted and said, and a narrower request brings them. Practical sizes of the tool, tuned settings.
READ_SHARE = 0.35
READ_AT_ONCE = 30
READ_MOST = 90
CHOOSE = (
    "You help the designer of an Episode find, in a large library, what bears on a need. An Episode is a unit of work "
    "with a goal, a task that makes one go at a time, a credit for progress, a stop rule and messages. You are shown "
    "the need, then numbered candidates the library holds. Each candidate says what thing it is a lesson of, what the "
    "lesson is about, when to use it, and whether the thing is READY (made for Episodes built here: it can be copied "
    "and bound as it is) or an EXAMPLE (a copy of another system's working code, to read and adapt). Choose the "
    "candidates that would really help with this need. Most will not: a candidate that only shares words with the "
    "need does not help. For each one you choose, say in one sentence how it helps this need. Choose none if none fits."
)
CHOOSE_FORM = {
    "type": "object",
    "properties": {"fits": {"type": "array", "items": {"type": "object", "properties": {"n": {"type": "integer"}, "how": {"type": "string"}}, "required": ["n", "how"]}}},
    "required": ["fits"],
}
SUM_UP = (
    "You help the designer of an Episode. You are shown the designer's need and the lessons of a library that were "
    "judged to bear on it, each whole. Write what the designer should take from them for THIS need, in plain words: "
    "for each lesson that helps, the thing it teaches by its path, the circumstance that thing is for, and how to use "
    "it here; say plainly when a lesson turns out not to fit after all. Then say in one sentence what the need asks "
    "for that none of these lessons gives, or that nothing is missing. Do not invent anything the lessons do not say."
)
SUM_UP_FORM = {"type": "object", "properties": {"summary": {"type": "string"}, "not_found": {"type": "string"}}, "required": ["summary", "not_found"]}
_ENDINGS = ("ations", "ation", "ings", "ing", "ions", "ion", "ied", "ies", "ed", "es", "s")
_NAME = re.compile(r"[a-z0-9_]+")


def _stamp() -> tuple[str, str, float]:
    """Which library, as it stands now: what is read of it is read once and again when anything in it has changed."""

    return (str(LIBRARY), str(example_lookup.EXAMPLES), lesson_lookup.library_stamp())


def _first_paragraph(tree: ast.Module) -> str:
    return " ".join((ast.get_docstring(tree) or "").split("\n\n")[0].split())


def _public(tree: ast.Module) -> list[str]:
    return [
        node.name
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and not node.name.startswith("_")
    ]


def _type_folders() -> list[Path]:
    return [
        directory
        for directory in sorted(LIBRARY.iterdir())
        if directory.is_dir() and directory.name != EPISODES and not directory.name.startswith(("_", "."))
    ]


@lru_cache(maxsize=2)
def _folders(stamp: tuple) -> tuple[dict[str, Any], ...]:
    brought = _brought(stamp)
    rows = []
    for directory in _type_folders():
        files = [file for file in sorted(directory.glob("*.py")) if file.name != "__init__.py"]
        package = directory / "__init__.py"
        ready = []
        for file in files:
            path = file.relative_to(LIBRARY).as_posix()
            if path not in brought:
                tree = ast.parse(file.read_text(encoding="utf-8"))
                functions = tuple(
                    node.name for node in tree.body
                    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and not node.name.startswith("_") and ast.get_docstring(node)
                )
                ready.append({"file": path, "says": _first_paragraph(tree), "offers": tuple(_public(tree)), "functions": functions})
        rows.append({
            "type": directory.name,
            "says": _first_paragraph(ast.parse(package.read_text(encoding="utf-8"))) if package.is_file() else "",
            "ready": tuple(ready),
            "copied": len(files) - len(ready),
            "lessons": sum(1 for _ in (directory / "lessons").rglob("*.py")) if (directory / "lessons").is_dir() else 0,
        })
    return tuple(rows)


def folders() -> list[dict[str, Any]]:
    """The library's folders of shared functions, one row each: ``{"type", "says", "ready", "copied", "lessons"}``.
    "says" is what the folder says of itself (its package file's first paragraph, empty when it says nothing);
    "ready" is its files made for Episodes built here, which a copy step brings ready to bind, each ``{"file",
    "says", "offers"}`` (its path in the library, what it says of itself, the functions and classes it defines);
    "copied" is how many of its files are copies of another system's code, which are not read here (a lookup finds
    what is in them); "lessons" is how many lessons are kept in the folder. The library is read once as it stands
    and again when anything in it has changed: the words a designer is shown are built at every go."""

    return [{**row, "ready": [{key: (list(value) if key == "offers" else value) for key, value in file.items() if key != "functions"} for file in row["ready"]]} for row in _folders(_stamp())]


def copied_examples() -> set[str]:
    """The example folders, directly in the examples place, that are copies of another system's Episodes."""

    return _brought_folders(_brought(_stamp()))


@lru_cache(maxsize=8)
def _offering(name: str, stamp: tuple) -> tuple[str, ...]:
    found = []
    for directory in _type_folders():
        for file in sorted(directory.glob("*.py")):
            text = file.read_text(encoding="utf-8")
            # Most of the library offers nothing by this name: only a file whose text holds it is read as code.
            if name in text and name in _public(ast.parse(text)):
                found.append(file.relative_to(LIBRARY).as_posix())
    return tuple(found)


def offering(name: str) -> list[str]:
    """The library files that define a function or class of this public name, each by its path in the library."""

    return list(_offering(name, _stamp()))


def first_ready_function() -> tuple[str, str] | None:
    """A function of the library that was made for Episodes built here, to show how a copy is imported: the file by
    its path in the library and the function's name; none when the library holds no such function."""

    for row in _folders(_stamp()):
        for file in row["ready"]:
            if file["functions"]:
                return file["file"], file["functions"][0]
    return None


def _imports(file: Path) -> set[str]:
    """The library files a file imports, each by its path in the library."""

    found: set[str] = set()
    try:
        tree = ast.parse(file.read_text(encoding="utf-8"))
    except SyntaxError:  # an example's file is text first: one that is not Python yet imports nothing
        return found
    for node in ast.walk(tree):
        names: list[str] = []
        if isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            names = [node.module] + [f"{node.module}.{alias.name}" for alias in node.names]
        elif isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
        for name in names:
            parts = name.split(".")
            if parts[0] == LIBRARY.name and len(parts) >= 3 and parts[1] != EPISODES:
                path = LIBRARY / parts[1] / f"{parts[2]}.py"
                if path.is_file():
                    found.add(path.relative_to(LIBRARY).as_posix())
    return found


@lru_cache(maxsize=2)
def _reach(stamp: tuple) -> dict[str, int]:
    near: dict[str, int] = {}
    front: set[str] = set()
    for card in example_lookup.registered():
        folder = example_lookup.folder_of(card, example_lookup.EXAMPLES)
        for file in example_lookup.own_files(folder, example_lookup.EXAMPLES):
            if file.endswith(".py"):
                front |= _imports(example_lookup.EXAMPLES / file)
    # Only as far as the ranking tells apart: one import from an example's file, two, or more.
    for steps in sorted(REACH_WEIGHT):
        for path in front:
            near.setdefault(path, steps)
        if steps == max(REACH_WEIGHT):
            break
        front = {other for path in front for other in _imports(LIBRARY / path)} - set(near)
    return near


def reach() -> dict[str, int]:
    """How many imports stand between a library file and an example Episode's own file: 1 for a file an Episode's
    file imports, 2 for one such a file imports. A file further off, or that no example reaches, is not in it."""

    return dict(_reach(_stamp()))


def _stem(word: str) -> str:
    for ending in _ENDINGS:
        if word.endswith(ending) and len(word) - len(ending) >= 3:
            word = word[: -len(ending)]
            break
    return word.rstrip("e") if len(word) > 3 else word


def _words(text: str) -> list[str]:
    return list(dict.fromkeys(_stem(word) for word in _WORD.findall(text.casefold()) if len(word) >= 3 and word not in _SAY_NOTHING))


@lru_cache(maxsize=2)
def _brought(stamp: tuple) -> frozenset[str]:
    record = LIBRARY / BROUGHT
    return frozenset(json.loads(record.read_text(encoding="utf-8"))) if record.is_file() else frozenset()


def _field(lesson: dict[str, Any], parts: tuple[str, ...]) -> str:
    return " ".join(" ".join(value) if isinstance(value, (list, tuple)) else str(value) for value in (lesson.get(part, "") for part in parts)).casefold()


@lru_cache(maxsize=2)
def _lesson_words(stamp: tuple) -> dict[str, tuple[frozenset[str], frozenset[str]]]:
    """The words of what each lesson of the library is about, and of when to use it, by the lesson's path."""

    return {
        lesson["path"]: (frozenset(_words(_field(lesson, ("about", "topic", "with")))), frozenset(_words(_field(lesson, ("use_when",)))))
        for lesson in lesson_lookup.lessons()
    }


def ranked(about: str, among: list[dict[str, Any]], bearing_on: tuple[str, ...] = ()) -> list[dict[str, Any]]:
    """The lessons of ``among`` that hold a word of ``about``, the most pertinent first, each with ``"rank"`` (its
    measure, the highest being most pertinent), ``"why"`` (the words found, rarest first, and how the thing stands in
    the library) and ``"ready"`` (whether its thing was made for Episodes built here, so that a copy step brings it
    ready to bind, or is a copy of another system's code, to be read as an example). A word counts by how few of
    ``among`` hold it, and is found whatever its ending; a thing the request names outright counts as much as
    every word together; a lesson counts for more the more directly an example Episode uses its thing, and when it
    bears on one of the Episode files ``bearing_on`` (``"credit.py"``, ``"messages/final_to_parent.py"``). Every
    lesson that holds a word comes back: what a caller shows of them is its own business, and the ranks let it show
    how the rest fall away."""

    words = _words(about)
    if not words or not among:
        return []
    named = set(_NAME.findall(about.casefold()))
    stamp = _stamp()
    known = _lesson_words(stamp)
    about_of = [known[lesson["path"]][0] if lesson.get("path") in known else set(_words(_field(lesson, ("about", "topic", "with")))) for lesson in among]
    use_of = [known[lesson["path"]][1] if lesson.get("path") in known else set(_words(_field(lesson, ("use_when",)))) for lesson in among]
    held = {word: sum(1 for a, u in zip(about_of, use_of) if word in a or word in u) for word in words}
    rarity = {word: math.log((len(among) + 1) / (count + 1)) for word, count in held.items() if count}
    near, brought = _reach(stamp), _brought(stamp)
    rows = []
    for lesson, a, u in zip(among, about_of, use_of):
        in_about = [word for word in words if word in rarity and word in a]
        in_use = [word for word in words if word in rarity and word in u and word not in in_about]
        # A thing is named outright only by a name no one would write as a word: one with an underscore in it.
        is_named = any("_" in name and name.casefold() in named for name in (lesson["about"], Path(lesson["of"]).stem))
        if not in_about and not in_use and not is_named:
            continue
        episode = lesson["kind"] == "episode"
        ready = (lesson["of"].split("/")[1] if episode else lesson["of"]) not in _brought_folders(brought) if episode else lesson["of"] not in brought
        steps = None if episode or ready else near.get(lesson["of"])
        weight = READY_WEIGHT if episode or ready else REACH_WEIGHT.get(steps, FAR_WEIGHT)
        bears = any(file in bearing_on for file in lesson["files"])
        found_words = ABOUT_WEIGHT * sum(rarity[word] for word in in_about) + USE_WHEN_WEIGHT * sum(rarity[word] for word in in_use)
        rank = (found_words + (sum(rarity.values()) if is_named else 0.0)) * weight * (PART_WEIGHT if bears else 1.0)
        found = sorted(in_about + in_use, key=lambda word: -rarity[word])
        stands = (
            ("an example Episode built here" if ready else "an example Episode of another system, to read") if episode
            else "made for Episodes built here: a copy step brings it ready to bind" if ready
            else "a copy of another system's code, imported by its example Episode's own file" if steps == 1
            else f"a copy of another system's code, {steps} imports from its example Episode's file" if steps
            else "a copy of another system's code that no example Episode uses"
        )
        why = "; ".join(filter(None, [is_named and "the request names it", found and f"it holds {', '.join(found)}", stands]))
        rows.append((-rank, lesson["path"], {**lesson, "rank": round(rank, 3), "why": why, "ready": ready}))
    return [lesson for *_, lesson in sorted(rows, key=lambda row: row[:2])]


def _brought_folders(brought: frozenset[str]) -> set[str]:
    """The example folders, directly in the examples place, that hold a copy of another system's code."""

    return {key.split("/")[1] for key in brought if key.startswith(f"{EPISODES}/") and key.count("/") >= 2}


def _admit_fits(count: int):
    def admit(answer: Any) -> list[dict[str, Any]]:
        fits = answer.get("fits") if isinstance(answer, dict) else None
        if not isinstance(fits, list):
            raise Rejection("malformed_part", "fits", '"fits" is a list, empty when no candidate fits')
        for fit in fits:
            if not isinstance(fit, dict) or type(fit.get("n")) is not int or not 1 <= fit["n"] <= count or not str(fit.get("how", "")).strip():
                raise Rejection("malformed_part", "fits", f"each fit names a candidate by its number, 1 to {count}, and says how it helps")
        return fits

    return admit


def _admit_summary(answer: Any) -> dict[str, str]:
    if not isinstance(answer, dict) or not all(isinstance(answer.get(part), str) and answer[part].strip() for part in ("summary", "not_found")):
        raise Rejection("malformed_part", "summary", '"summary" and "not_found" are each text')
    return {"summary": answer["summary"], "not_found": answer["not_found"]}


def _candidate(number: int, lesson: dict[str, Any]) -> str:
    stands = "READY" if lesson["ready"] else "EXAMPLE"
    return f"{number}. [{stands}] {lesson['about']} of {lesson['of']}. About: {lesson['topic']}. Use when: {lesson['use_when']}"


async def _chosen(about: str, page: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The lessons of one page the model says fit the need, each with how it helps."""

    shown = f"THE NEED: {about}\n\nCANDIDATES\n" + "\n".join(_candidate(number, lesson) for number, lesson in enumerate(page, 1))
    fits = await ask_model("chooses what bears on a need", CHOOSE, shown, _admit_fits(len(page)), CHOOSE_FORM)
    return [{**page[fit["n"] - 1], "how": " ".join(fit["how"].split())} for fit in fits]


async def find(about: str, among: list[dict[str, Any]], bearing_on: tuple[str, ...] = ()) -> dict[str, Any]:
    """What ``among`` (lessons of the library) holds for a need, found in fixed steps: code ranks every lesson that
    holds a word of ``about`` (``ranked``); the model reads the leading ones, a page an ask, and says which fit and
    how; and one more ask sums up, from the fitting lessons whole, what the designer should take from them and what
    the need asks for that none of them gives. Returns ``{"matched", "read", "lessons", "summary", "not_found",
    "unread", "said"}``: how many lessons hold a word, how many the model read, the fitting lessons whole (each with
    "why" it fits, in the model's sentence), the summing up, how many lessons that hold a word were not read, and a
    sentence of what came back. A need that names a folder of the library ("grading/") is answered from that folder
    alone. When an ask fails, nothing is lost: the leading lessons by rank come back unread,
    and "said" gives the failure in its own words."""

    # A need that names a folder of the library as the library shows it ("grading/") is answered from that folder.
    named = sorted(kind for kind in {directory.name for directory in _type_folders()} | {EPISODES} if f"{kind}/" in about)
    if named:
        among = [lesson for lesson in among if lesson["of"].split("/")[0] in named]
    within = f" in {', '.join(f'{kind}/' for kind in named)}" if named else ""
    found = ranked(about, among, bearing_on)
    if not found:
        return {"matched": 0, "read": 0, "lessons": [], "summary": None, "not_found": None, "unread": 0, "said": f"None of the library's {len(among)} lessons{within} holds a word of it."}
    leading = [lesson for lesson in found if lesson["rank"] >= READ_SHARE * found[0]["rank"]][:READ_MOST]
    pages = [leading[start: start + READ_AT_ONCE] for start in range(0, len(leading), READ_AT_ONCE)]
    counted = f"{len(found)} of the library's {len(among)} lessons{within} hold words of it"
    try:
        fits = [lesson for page in await asyncio.gather(*(_chosen(about, page) for page in pages)) for lesson in page]
        summed = None
        if fits:
            text = f"THE NEED: {about}\n\n" + "\n\n".join(
                f"LESSON {lesson['path']} (on {lesson['about']} of {lesson['of']}; {'ready to copy and bind' if lesson['ready'] else 'an example from another system'})\n{lesson['topic']}\n{lesson['says']}"
                for lesson in fits
            )
            summed = await ask_model("sums up what the library teaches for a need", SUM_UP, text, _admit_summary, SUM_UP_FORM)
    except Exception as error:  # the reading is a help, not a gate: what code found is still returned, with why it was not read
        kept = leading[:READ_AT_ONCE]
        return {
            "matched": len(found), "read": 0, "lessons": kept, "summary": None, "not_found": None, "unread": len(found) - len(kept),
            "said": f"{counted}. They could not be read for fit ({type(error).__name__}: {error}), so the {len(kept)} that rank highest by their words are here unread.",
        }
    lessons = [{**lesson, "why": lesson["how"]} for lesson in fits]
    rest = len(found) - len(leading)
    said = f"{counted}; the {len(leading)} that rank highest were read for fit and {len(lessons)} fit."
    if rest:
        said += f" {rest} others rank lower and were not read: a narrower request brings them."
    return {
        "matched": len(found), "read": len(leading), "lessons": lessons,
        "summary": summed["summary"] if summed else None,
        "not_found": summed["not_found"] if summed else "None of the lessons read fits the need.",
        "unread": rest, "said": said,
    }
