"""When code makes a real go of the folder being designed, by itself, as it makes the scripted tests.

The scripted tests play the folder through goes with made-up tool output; only a
real go shows what its model really answers and what its command really prints.
Every version of the folder gets a real go of its own once it is whole and at
least one scripted go of it could be made (not necessarily one of every choice:
a real go is wanted early, and a folder whose scripted goes stop at a tool with
no stand-in needs one most). A version that already has a real go of its own is
never due another, so going back to an earlier version costs nothing. Each
version keeps its own real reading, so every version is given one, whichever of
its files changed. It is a test code makes, as it makes the others: it takes no
choice from the designing Episode, whose ``try`` stays its own choice of a
run of the version it works from. The real go has no bound and ends only by
the folder's own stop rule; a try is the same run with a failsafe bound the
designing Episode sets.

Everything here is read from the designing Episode's summary (its ``"files"``,
which say of each file its text and whether each part loads, and its
``"tests"``, the prebuilt tests after the latest change) and from the files of
the versions that have a real go of their own, which the version store holds;
where those are kept is the caller's. Nothing is run, loaded or written.
"""

from __future__ import annotations

from typing import Any, Iterable, Mapping

from episode_runtime.episode_folder import PARTS, PARTS_FOR_CHILDREN

__all__ = ["FLOW_TEST", "GOES_MADE", "SCRIPTED_TEST", "due", "not_whole", "ran_already", "scripted_not_through"]

# The prebuilt test whose numbers say how many scripted goes were made ("goes_made"): a real go is due once at least
# one could be made, whether or not a go was made of every choice the folder's form offers.
SCRIPTED_TEST = "a_go_can_be_made_of_each_choice"
GOES_MADE = "goes_made"
# The prebuilt test whose numbers hold the size of the summary after the last scripted go, None when no go was made.
FLOW_TEST = "information_flow_in_scripted_goes"
# How the tests begin saying that no scripted go was made, and the longest that reason is said.
NO_GO = "no scripted go was made"
WHY_SHOWN = 200


def not_whole(summary: Mapping[str, Any]) -> list[str]:
    """The parts that keep the folder from being whole, each in a few words: a part that is missing, or one that does
    not load; the parts only a parent of children needs count only when they are there. Empty when it is whole."""

    files = summary.get("files") or {}
    wrong = []
    for part in PARTS:
        held = files.get(part)
        if held is None or held.get("text") is None:
            if part not in PARTS_FOR_CHILDREN:
                wrong.append(f"{part} is missing")
        elif held.get("loads") is not True:
            wrong.append(f"{part} does not load")
    return wrong


def _numbers(results: Mapping[str, Any], name: str) -> Mapping[str, Any]:
    """The numbers of the test ``name`` when it was made, or kept from the time before; empty otherwise."""

    entry = results.get(name)
    if not isinstance(entry, Mapping) or not (entry.get("made") or entry.get("kept")):
        return {}
    return entry.get("numbers") or {}


def scripted_not_through(summary: Mapping[str, Any]) -> str | None:
    """Why no scripted go could be made, in a few words; None when at least one could. The library's tests keep no
    plain count of the scripted goes made, so it is read from the two that show one: SCRIPTED_TEST's GOES_MADE, which
    is made only for a form that names choices of step, and the size of the last summary FLOW_TEST read, which there
    is only once a scripted go was made and its summary with it."""

    tests = summary.get("tests")
    if not tests or not isinstance(tests.get("results"), Mapping):
        return "no scripted test has been made yet"
    results = tests["results"]
    made = _numbers(results, SCRIPTED_TEST).get(GOES_MADE)
    if isinstance(made, int) and made >= 1:
        return None
    if (_numbers(results, FLOW_TEST).get("sizes") or {}).get("last_summary") is not None:
        return None
    why = next((entry["why"] for entry in results.values() if isinstance(entry, Mapping) and str(entry.get("why") or "").startswith(NO_GO)), None)
    return _cut(why) if why else "no scripted go could be made"


def _cut(text: str) -> str:
    return text if len(text) <= WHY_SHOWN else text[: WHY_SHOWN - 3] + "..."


def _text(value: Any) -> str | None:
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    return value if isinstance(value, str) else None


def _as_text(files: Mapping[str, Any]) -> dict[str, str]:
    """Each file by path with its text, from the summary's ``{"text"}`` entries, from text, or from bytes as the
    version store holds them; a file with no text is left out."""

    read = {path: _text(held.get("text") if isinstance(held, Mapping) else held) for path, held in files.items()}
    return {path: text for path, text in read.items() if text is not None}


def ran_already(files: Mapping[str, Any], ran_versions: Iterable[Mapping[str, Any]]) -> bool:
    """Whether the folder as ``files`` holds it is a version that already has a real go of its own: its files are
    exactly those of one of ``ran_versions``, the files of each version with a real go (text or bytes by path)."""

    now = _as_text(files)
    return any(_as_text(version) == now for version in ran_versions)


def due(summary: Mapping[str, Any], ran_versions: Iterable[Mapping[str, Any]] = ()) -> dict[str, Any]:
    """Whether code makes a real go of the folder now: ``{"due": bool, "why": [words]}``. Due when the folder is whole,
    at least one scripted go of it could be made, and it is no version with a real go of its own (``ran_versions``,
    the files of each version that has one). ``why`` says what holds it back."""

    wrong = not_whole(summary)
    if wrong:
        return {"due": False, "why": ["the folder is not whole: " + "; ".join(wrong)]}
    held_back = scripted_not_through(summary)
    if held_back is not None:
        return {"due": False, "why": ["no scripted go of it could be made: " + held_back]}
    if ran_already(summary.get("files") or {}, ran_versions):
        return {"due": False, "why": ["this version already has a real go of its own"]}
    return {"due": True, "why": ["this version has no real go of its own yet"]}
