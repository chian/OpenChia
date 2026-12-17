"""One lookup of the example Episodes like the one being designed: their cards, and the files of the most alike.

The idea came from OpenChia's earlier library search, a search then a read: a designer browses compact cards
narrowly, then reads in full only what it chose, so what it reads is chosen and not everything at once. A card is
what an example declares about itself, and the lookup ranks the cards by the words of the request found in them,
words in the card's name, title or subject counting before words in what it is for, as a match in a source's name
is a stronger sign than one in its text. ``use_when`` and ``do_not_use_when``
are hints the designer weighs, not proof that an example applies, so a card whose ``do_not_use_when`` holds words
of the request is still shown, with those words named. Nothing here judges how good an example is: an example is
admitted by being registered, and OpenChia admits one only once a real run has shown it works, which its card says
under ``shown_by``.

What differs from that earlier search, and why: an example here is a whole Episode folder, read with the designing Episode's
own read and search in the examples place, not a Markdown body; the cards live in one ``index.json`` beside the
folders and not in subject indexes, since a handful of folders need no second level; the match is code over the
cards' words with no model, so a lookup is one recorded call that asks nothing, needs no network and works behind
the sandbox, where only the packages can be read. It hands back the text of one example's files: those of the
example it ranks first, its own and not those of an Episode folder nested in it, each line with its number as a read
gives it. In every designing run of a benchmark round and in six live runs, a lookup was followed by one read a go of
the files of the example most alike, six to nine goes that earned nothing before the first write, and one run was
ended by its stop rule with nothing written; the others' files a read still takes.

The examples are the library's, not GPAL's: the lookup is GPAL's own tool, and it reads the example Episodes of the
shared library at the root of the repository (``function_library/episodes/``). An example is registered by putting
its folder at ``function_library/episodes/<name>/`` and its card in ``function_library/episodes/index.json`` under
"examples". A child Episode is a folder inside its parent's, so the card of an example that is another example's
child says so under "inside", the parent's name, and its folder is ``function_library/episodes/<inside>/<name>/``;
a child of a child names every folder above it from the top, with "/" between them (``"inside": "<parent>/<child>"``),
since an Episode's children are folders at whatever depth.
The place holds no ``__init__.py``, so nothing in it is imported with the library (and it is not named
``examples``, which the repository's .gitignore leaves out).
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from episode_runtime.episode_folder import PARTS

# The examples place, the library's example Episodes: the registered folders and their cards. Read when a lookup is made, so a test can point it
# elsewhere.
EXAMPLES = Path(__file__).resolve().parents[3] / "function_library" / "episodes"
INDEX = "index.json"
# What a card declares, each a non-empty text.
CARD = ("name", "title", "subject", "description", "use_when", "do_not_use_when", "shown_by")
# What the card of an example that is another example's child declares besides: the name of that parent.
INSIDE = "inside"
# The parts of a card that name the example, and those that say what it is for: a word found in the first counts
# before any number of words found only in the second.
NAMING = ("name", "title", "subject")
FOR = ("description", "use_when")
# Where the example ranked first holds the text of each of its own files, by path.
TEXTS = "texts"
_NAME = re.compile(r"^[a-z][a-z0-9_]*$")
_WORD = re.compile(r"[a-z0-9]+")
# Words that say nothing of what an Episode is about; a request's other words of three letters or more are matched.
_SAY_NOTHING = frozenset(
    "the and for with that this from what which how does each into are was were has have its their there then than "
    "when where who whom whose not but all any can will one".split()
)


def folder_of(card: dict[str, str], place: Path) -> Path:
    """The folder of the example a card is for: in the examples place, or inside its parent's folder there."""

    return place / card.get(INSIDE, "") / card["name"]


def _cards(place: Path) -> list[dict[str, str]]:
    """The registered cards, each checked: every part of CARD as text, a name that is its folder's, held once."""

    held = json.loads((place / INDEX).read_text(encoding="utf-8"))
    cards = held["examples"]
    seen: set[str] = set()
    for number, card in enumerate(cards, start=1):
        missing = [part for part in CARD if not isinstance(card.get(part), str) or not card[part].strip()]
        if missing:
            raise ValueError(f"{INDEX}: example {number} declares no {', '.join(missing)}")
        name = card["name"]
        inside = card.get(INSIDE, "")
        if not _NAME.match(name) or name in seen or not all(_NAME.match(above) for above in inside.split("/") if inside) or not folder_of(card, place).is_dir():
            raise ValueError(f"{INDEX}: example {number}, {name!r}, is not one name held once whose folder is {folder_of(card, place)}")
        seen.add(name)
    return cards


def _words(text: str) -> list[str]:
    """The words of ``text`` that can say what an Episode is about, in order, each once."""

    found = [word for word in _WORD.findall(text.casefold()) if len(word) >= 3 and word not in _SAY_NOTHING]
    return list(dict.fromkeys(found))


def _held(words: list[str], card: dict[str, str], parts: tuple[str, ...]) -> list[str]:
    """The words found in those parts of the card; a word is found when it stands there, whole or as part of a
    longer one ("token" in "tokenizers")."""

    text = " ".join(card[part] for part in parts).casefold()
    return [word for word in words if word in text]


def _files(folder: Path, place: Path) -> list[str]:
    """The files of an example folder, by their paths inside the examples place."""

    return [
        path.relative_to(place).as_posix()
        for path in sorted(folder.rglob("*"))
        if path.is_file() and "__pycache__" not in path.parts
    ]


def _is_episode_folder(folder: Path) -> bool:
    """Whether a folder is an Episode's: it holds one of the files at the top of the folder contract, as the runner
    finds a child (``episode_runtime.episode_folder.folder_paths_in``)."""

    return any((folder / file).is_file() for file in PARTS if "/" not in file)


def registered() -> list[dict[str, str]]:
    """The card of every example registered in the examples place as it stands now, each checked; none when it
    holds no index."""

    return _cards(EXAMPLES) if (EXAMPLES / INDEX).is_file() else []


def own_files(folder: Path, place: Path) -> list[str]:
    """The files of an example folder that are its own, by their paths inside the examples place: not those inside an
    Episode folder nested in it (a child's), at whatever depth."""

    return [
        file
        for file in _files(folder, place)
        if not any(_is_episode_folder(above) for above in (place / file).parents if above != folder and folder in above.parents)
    ]


def numbered(text: str) -> str:
    """A file's text with each line's number before it, ``<number>|<line>``, as ``file_tools.read_file`` gives it: one
    ending line break ends the last line and starts none."""

    return "\n".join(f"{number}|{line}" for number, line in enumerate(text.removesuffix("\n").split("\n"), start=1))


def _why(naming: list[str], purpose: list[str], against: list[str]) -> str:
    said = []
    if naming:
        said.append("its name, title or subject holds " + ", ".join(naming))
    if purpose:
        said.append("what it is for holds " + ", ".join(purpose))
    if against:
        said.append("but its do_not_use_when holds " + ", ".join(against))
    return "; ".join(said)


async def look_up_examples(about: str) -> dict[str, Any]:
    """``{"about", "registered", "examples", "lessons", "said"}``: the registered example Episodes whose cards hold words of
    ``about`` (what the Episode being designed settles and how), every one of them, most alike first. Each is
    its card, "why" it came back (the words found and where), "ready" (whether it was built here, a folder of this
    system, or is a copy of another system's Episode, to read and adapt), and "files", the paths of its folder's
    files in the examples place, to read whole (of a copy, its own files only, with "nested_files", how many more
    the Episodes inside it hold); the first, when it was built here, holds besides "texts", each of its own files
    (``own_files``) by path with its text, each line numbered as a read gives it. "lessons" is the lessons of the library that fit ``about``, each
    whole with why it fits, with "summary" (what to take from them for this need) and "not_found" (what the need asks
    for that none gives): found by rank among the lessons that hold its words, then read for fit by the model
    (``library_search.find``), whether or not an example came back. "registered" is how many examples there are; "said" says in a sentence
    what came back, plainly when none is registered or none is alike. For example ``await
    tools["look_up_examples"]("count the lines that hold a word")`` gives ``{"about": ..., "registered": 3,
    "examples": [{"name": "lines_with_word", ..., "why": "its name, title or subject holds lines, word", "files":
    ["lines_with_word/task.py", ...], "texts": {"lines_with_word/task.py": "1|...", ...}}], "said": "1 of the 3
    registered example Episodes hold words of it."}``."""

    place = EXAMPLES
    cards = _cards(place)
    words = _words(about)
    ranked = []
    for card in cards:
        naming = _held(words, card, NAMING)
        purpose = [word for word in _held(words, card, FOR) if word not in naming]
        if naming or purpose:
            ranked.append((-len(naming), -len(purpose), card["name"], naming, purpose, card))
    ranked.sort(key=lambda row: row[:3])
    examples = [
        {
            **{part: card[part] for part in (*CARD, INSIDE) if part in card},
            "why": _why(naming, purpose, _held(words, card, ("do_not_use_when",))),
            "files": _files(folder_of(card, place), place),
        }
        for _, _, _, naming, purpose, card in ranked
    ]
    from gpal.episodic_workflow.episode_support import lesson_lookup, library_search

    # An example built here is a folder of this system, whose files a designer copies from: the first comes with its
    # own files whole. A copy of another system's Episode is there to read and adapt, and runs to thousands of lines
    # with the Episodes inside it: it comes with its own files named, to read the one that is needed.
    copied = library_search.copied_examples()
    for example, row in zip(examples, ranked):
        card = row[-1]
        example["ready"] = (card.get(INSIDE) or card["name"]).split("/")[0] not in copied
        if not example["ready"]:
            own = own_files(folder_of(card, place), place)
            example["nested_files"] = len(example["files"]) - len(own)
            example["files"] = own
    if examples and examples[0]["ready"]:
        first = folder_of(ranked[0][-1], place)
        examples[0][TEXTS] = {file: numbered((place / file).read_text(encoding="utf-8")) for file in own_files(first, place)}
    if not cards:
        said = "No example Episode is registered yet, so there is none to draw on."
    elif not ranked:
        said = f"None of the {len(cards)} registered example Episodes holds a word of it."
    else:
        said = f"{len(ranked)} of the {len(cards)} registered example Episodes hold words of it."
    # The lessons the library holds that bear on the same request come back with the examples: found by rank, read
    # for fit and summed up (``library_search.find``).
    taught = await library_search.find(about, lesson_lookup.lessons())
    return {
        "about": about, "registered": len(cards), "examples": examples, "lessons": taught["lessons"],
        "summary": taught["summary"], "not_found": taught["not_found"], "said": f"{said} {taught['said']}",
    }
