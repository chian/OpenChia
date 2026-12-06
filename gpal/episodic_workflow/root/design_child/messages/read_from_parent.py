"""What the Episode that designs a child Episode folder is given by its parent, in the one message that commissions it."""

import json

ACCEPTS = {
    "settle": "What the Episode to design must settle: the question, in the parent's words.",
    "parent_needs": "What the parent needs back from that Episode and what it will do with it.",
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
    "claims": (
        'Optional: the claims the parent counts numbers for, as a list of {"name", "meaning"}. A number for one of '
        'them is counted only when the report gives it in row form, {"claim": its name, "value": the number, "go": '
        'the go that printed it}, for example {"claim": "undamaged rows", "value": 240, "go": 1}; the parent\'s code '
        'finds the command of that go that printed it. A plain number such as {"undamaged_rows": 240} is only written.'
    ),
}

REQUIRED = ("settle", "parent_needs", "known", "directory", "name")

OPTIONAL = ("revise", "went_wrong")


def _text(value):
    return (value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)).strip()


def read_from_parent(message):
    """The pieces it was given, as text (a piece given as JSON stays JSON); an optional piece that was not given or
    is empty is left out. The claims stay a list of {"name", "meaning"}, since code checks the report against their
    names."""
    given = message["given"]
    read = {piece: _text(given[piece]) for piece in REQUIRED}
    for piece in OPTIONAL:
        if piece in given and _text(given[piece]):
            read[piece] = _text(given[piece])
    if given.get("claims"):
        read["claims"] = [{"name": str(claim["name"]), "meaning": str(claim["meaning"])} for claim in given["claims"]]
    return read
