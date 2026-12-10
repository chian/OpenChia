"""What the Episode that designs a child Episode folder is given by its parent, in the one message that commissions it.

The message's own "settle" and "for" are kept too, under "from_parent": what
the root needs settled by this design and what it will do with the report. The
root puts in "for" how it reads the report and that a step which uses up
something finite or cannot be undone is its own to take, and the task shows
both to its model at every go. What the Episode to design is to be
built around ("situation") and the time the task allows are kept too, and
shown at every go under headings of their own, and so are the needs: what
the root needs back from the Episode, each by name.

The tree of versions of the folder is read here too, once: the tree kept
beside the folder, or, for a revision under a new name whose folder has none
yet, the tree of the folder it revises, with every version and what was
learned of each; and which of its versions the folder holds as the design
begins.
"""

import json
from pathlib import Path

from gpal.episodic_workflow.episode_support.report_reading import PASS_IN
from gpal.episodic_workflow.episode_support.version_tree import files_of, identity, read_tree

from ..versions import VERSIONS_AT_START, WORKING_AT_START

ACCEPTS = {
    "settle": "What the Episode to design must settle: the question, in the parent's words.",
    "needs": (
        'What the parent needs back from that Episode, as a list of needs, each {"name", "what", "for"} and "measure" '
        'when it is a task score for one of the parent\'s measures: "what" is the thing wanted, "for" what the parent '
        "will do with it. The Episode offers one piece per need under the need's name, and the parent hands it the "
        'same list under "given", as "needs", in the message of every run.'
    ),
    "known": "What is already known that bears on the question: what exists, what has been tried and what came of it.",
    "directory": (
        "The absolute path of the directory where the folder is to be written. The parent's code fills it in; it is "
        "where Episode folders are kept, not the run's working folder the Episode acts in."
    ),
    "name": "The name of the folder to write inside that directory.",
    "revise": (
        "Optional: the folder of an existing Episode to start from instead of writing a new one: its absolute path, or its "
        "name inside the directory."
    ),
    "went_wrong": "Optional: what was wrong with the last run of the Episode being revised.",
    "measures": (
        'Optional: the measures the parent counts numbers for, as a list of {"name", "meaning"}. A number for one of '
        'them is counted only when the report gives it in row form, {"measure": its name, "value": the number, "go": '
        'the go that printed it}, for example {"measure": "error on held-out", "value": 0.142, "go": 1}; the parent\'s code '
        'finds the command of that go that printed it. A result measured several ways may come instead as the sheet a '
        'statistical test returned for what the commands of one go printed, {"measure": its name, "sheet": the sheet, '
        '"go": that go}. A plain number such as {"error_on_heldout": 0.142} is only written.'
    ),
    "subject": (
        "Optional: the subject, as a list of runs of words of the task statement that name the particular thing every "
        "result is about."
    ),
    "conditions": 'Optional: the conditions the task puts on what counts, as a list of {"name", "quoted_from_task"}.',
    "situation": (
        'Optional: what the Episode to design is to be built around, as a list of {"name", "kind": "tool", "data" or '
        '"other", "what", "how", "mark"}: what each is, how it is used, and its mark, a word or phrase every use of it '
        "holds in a command's text; and, when the root gave them, \"can_show\" (for each measure, whether it "
        'can give a result, only identify the subject, or neither), "covers" and "leaves_out". '
        "An item the root saw in what a command printed holds \"seen_in\": "
        '{"command", "file", "chars"} and, when short, "text": the command that printed its own account of how it is '
        "used, the file that keeps that whole output and its size, and the words copied from it. The root hands the "
        "same list to the Episode when it runs it."
    ),
    "time": 'Optional: {"allowed": the seconds the task allows in all, or null, "elapsed": the seconds that have passed}.',
    PASS_IN: (
        'Optional: what the parent would give the Episode under "given" when it runs it, piece by piece, with real '
        "values; the real go of each version, every try and the scripted goes are sent them."
    ),
}

REQUIRED = ("settle", "needs", "known", "directory", "name")

OPTIONAL = ("revise", "went_wrong")


def _text(value):
    return (value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)).strip()


def read_from_parent(message):
    """The message's own "settle" and "for" under "from_parent", and the pieces it gave, as text (a piece given as
    JSON stays JSON); an optional piece that was not given or is empty is left out. The needs stay a list of
    needs, each part as text, since code reads them by name. The measures stay
    a list of {"name", "meaning"}, since code checks the report against their names and hands them on in a run's
    message, and so do the subject, a list of runs of words, and the conditions, a list of {"name",
    "quoted_from_task"}, since code hands them on in a run's message too; the situation stays a list of items, each
    part as text, since code looks for each mark, with the "seen_in" an item holds; the time stays {"allowed",
    "elapsed"} in seconds, None where not a number; and what the parent would pass in stays as it was given, since
    every real run of the folder is sent it."""
    given = message["given"]
    read = {"from_parent": {"settle": _text(message["settle"]), "for": _text(message["for"])}}
    read |= {piece: _text(given[piece]) for piece in REQUIRED if piece != "needs"}
    read["needs"] = [_need(need) for need in given["needs"] if isinstance(need, dict)]
    for piece in OPTIONAL:
        if piece in given and _text(given[piece]):
            read[piece] = _text(given[piece])
    if given.get("measures"):
        read["measures"] = [_measure(measure) for measure in given["measures"]]
    if isinstance(given.get("subject"), list) and given["subject"]:
        read["subject"] = list(given["subject"])
    if isinstance(given.get("conditions"), list) and given["conditions"]:
        read["conditions"] = [dict(condition) for condition in given["conditions"] if isinstance(condition, dict)]
    situation = [item for item in given.get("situation") or [] if isinstance(item, dict)]
    if situation:
        read["situation"] = [_item(item) for item in situation]
    if isinstance(given.get("time"), dict):
        read["time"] = {part: _seconds(given["time"].get(part)) for part in ("allowed", "elapsed")}
    if isinstance(given.get(PASS_IN), dict) and given[PASS_IN]:
        read[PASS_IN] = dict(given[PASS_IN])
    read |= _tree(read)
    return read


def _tree(read):
    """The tree the design begins with and the version the folder (or the folder revised) holds then, None when no
    version holds it."""

    folder = (Path(read["directory"]) / read["name"]).resolve()
    source = None
    if "revise" in read:
        as_path = Path(read["revise"])
        source = (as_path if as_path.is_dir() else Path(read["directory"]) / read["revise"]).resolve()
    nodes = read_tree(folder) or (read_tree(source) if source is not None else [])
    start = folder if folder.is_dir() else source
    held = identity(files_of(start)) if start is not None and start.is_dir() else None
    working = next((node["number"] for node in nodes if node["id"] == held), None)
    return {VERSIONS_AT_START: nodes, WORKING_AT_START: working}


# The parts of each item of the situation, kept as text; and those that are lists, kept as lists.
SITUATION_PARTS = ("name", "kind", "what", "how", "mark")
SHOWN_PARTS = ("can_show", "covers", "leaves_out")
# The parts of an item's "seen_in" kept, each as text but "chars", a count.
SEEN_PARTS = ("command", "file", "chars", "text")


def _item(item):
    """An item with its SITUATION_PARTS as text and, when it holds one, its "seen_in" kept to SEEN_PARTS."""
    kept = {part: str(item.get(part) or "") for part in SITUATION_PARTS}
    kept |= {part: list(item[part]) for part in SHOWN_PARTS if isinstance(item.get(part), list) and item[part]}
    seen = item.get("seen_in")
    if isinstance(seen, dict):
        kept["seen_in"] = {part: seen[part] if part == "chars" else str(seen[part]) for part in SEEN_PARTS if part in seen}
    return kept


def _need(need):
    """A need with each part as text."""
    return {part: str(value) for part, value in need.items()}


def _measure(measure):
    """A measure by name and meaning."""
    return {"name": str(measure["name"]), "meaning": str(measure["meaning"])}


def _seconds(value):
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else None
