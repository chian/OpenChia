import json

from function_library.outcome_words.outcome_words import COULD_NOT_LOOK, NOT_LOOKED, NOTHING_THERE

# The keys each entry of a child's pieces holds; an entry of another shape is kept, its text under the last key.
_KEYS = {"points": ("id", "point"), "sections": ("point", "title", "text"), "goals": ("point", "need"),
         "findings": ("shows", "quote", "url", "title")}


def _entries(piece, came):
    """A piece a child sent: nothing_there as no entries; each entry with its keys, text for any it left out."""
    if came == NOTHING_THERE:
        return []
    keys, out = _KEYS[piece], []
    for n, entry in enumerate(came if isinstance(came, list) else [came], start=1):
        if isinstance(entry, dict):
            out.append({**entry, **{k: str(entry.get(k, "")) for k in keys}})
        else:
            text = entry if isinstance(entry, str) else json.dumps(entry, ensure_ascii=False)
            out.append({k: "" for k in keys} | ({"id": f"P{n}"} if piece == "points" else {}) | {keys[-1]: text})
    return out


def read_from_child(child, report, summary, goes):
    found = report["found"]
    if child == "think":
        taken = {piece: _entries(piece, found[piece]) for piece in ("points", "sections", "goals") if piece in found}
        return {**taken, "not_settled": report["not_settled"], "needs": report["needs"]}
    came = found.get("findings")
    if isinstance(came, list) and came:
        return {"outcome": "found", "findings": _entries("findings", came), "needs": report["needs"]}
    if came == "nothing_there":
        return {"outcome": "nothing_there", "findings": [], "needs": report["needs"]}
    word, _, said = str(report["not_settled"].get("findings", NOT_LOOKED)).partition(": ")
    return {"outcome": COULD_NOT_LOOK if word == COULD_NOT_LOOK else NOT_LOOKED, "holds": said or word, "findings": [], "needs": report["needs"]}
