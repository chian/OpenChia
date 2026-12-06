"""Where the design of one child Episode folder stands, as the next choice needs it."""

from __future__ import annotations

from pathlib import Path

from method_loop.episode_folder import PARTS, problems


def _folder_files(folder: Path) -> dict[str, bool]:
    """Each file of the folder that is there, or that a problem names, and whether it loads.

    ``problems`` begins each sentence about a file with the folder's name and
    that file, so a file loads when it is there and no sentence begins with it.
    A file that is not there and that nothing names is optional and left out.
    """

    sentences = problems(folder) if folder.is_dir() else []
    files = {}
    for file in PARTS:
        named = any(sentence.startswith(f"{folder.name}/{file}") for sentence in sentences)
        present = (folder / file).is_file()
        if present or named:
            files[file] = present and not named
    return files


def _text_of(folder: Path, file: str) -> str | None:
    path = folder / file
    return path.read_text(encoding="utf-8", errors="replace") if path.is_file() else None


def _last_sitting(outcome: dict) -> dict:
    return {part: outcome.get(part) for part in ("work_on", "account", "changed", "failure")}


def internal_summary(given: dict, outcomes: list[dict]) -> dict:
    """What it was given; each file of the folder as it stands, its text (read here, so no sitting has to read it
    back) and whether it loads; the last checks and whether a sitting changed the folder since; what the last
    sitting was asked to do, what it changed and what it said; and, when the last go's answer from the model could
    not be used, what the model gave and why it was refused, so the next choice can see it."""

    folder = Path(given["directory"]) / given["name"]
    checks = [index for index, outcome in enumerate(outcomes) if outcome.get("did") == "check"]
    sittings = [outcome for outcome in outcomes if outcome.get("did") == "sitting"]
    after_check = outcomes[checks[-1] + 1 :] if checks else outcomes
    last = outcomes[-1] if outcomes else {}
    return {
        "given": given,
        "files": {file: {"loads": loads, "text": _text_of(folder, file)} for file, loads in _folder_files(folder).items()},
        "checks": outcomes[checks[-1]]["checks"] if checks else {},
        "changed_since_check": any(
            outcome.get("did") == "sitting" and outcome.get("changed") for outcome in after_check
        ),
        "last_sitting": _last_sitting(sittings[-1]) if sittings else None,
        "rejected": last.get("rejected") if last.get("did") == "nothing" else None,
    }
