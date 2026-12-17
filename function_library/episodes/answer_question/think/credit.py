import re

from function_library.outcome_words.outcome_words import NOT_LOOKED

MEANING = (
    "How fully the best answer so far accounts for the points, from 0 to 1: each point left unaccounted halves it, "
    "and a later answer that accounts for less adds nothing and takes nothing away. A point that has a finding that "
    "shows some of it (its bears above 0, as find's model judged it) is accounted for when the answer writes it in a "
    "section that cites one of those findings; a point that has none, when evidence is asked for it, by a goal of "
    "the answer not asked before or by one asked before that has not been looked for yet. A point given before the "
    "answer (by the parent or an earlier answer) that the answer neither keeps nor drops saying why is unaccounted "
    "too, so a point is never lost without a word. A goal asked again word for word, or a point given twice, "
    "accounts for nothing more. 0 before any answer."
)

# A citation mark: one finding, [F1], or several in one bracket, [F1, F2] or [F1; F3].
MARK = re.compile(r"\[\s*(F\d+(?:\s*[,;]\s*F\d+)*)\s*\]")


def cited(text):
    """The ids of the findings ``text`` cites, in order, each mark read whole."""
    return [fid for group in MARK.findall(text) for fid in re.findall(r"F\d+", group)]


def bearing(finding):
    """How much of its point a finding shows, from 0 to 1, as find's model judged it; 0 when it was not judged."""
    bears = finding.get("bears")
    return float(bears) if isinstance(bears, (int, float)) and not isinstance(bears, bool) and 0 <= bears <= 1 else 0.0


def unaccounted(summary):
    """The ids of the points the best answer leaves unaccounted for: one of its points with a finding that shows some
    of it not written citing such a finding, one with none with no new or pending goal asking evidence for it, and a
    point given before it that it neither keeps nor drops saying why."""
    answer = summary["answer"]
    shown_by = {}
    for f in summary["findings"]:
        if bearing(f) > 0:
            shown_by.setdefault(str(f["point"]), set()).add(f["id"])
    written = {s["point"] for s in answer["sections"] if set(cited(s["text"])) & shown_by.get(s["point"], set())}
    before = {(str(g["point"]), g["need"]) for g in summary["goals"]}
    asked = {g["point"] for g in answer["goals"] if (g["point"], g["need"]) not in before}
    asked |= {str(g["point"]) for g in summary["goals"] if g["outcome"] == NOT_LOOKED}
    own = [p["id"] for p in answer["points"] if p["id"] not in (written if p["id"] in shown_by else asked)]
    kept = {p["id"] for p in answer["points"]} | {d["id"] for d in answer["dropped"]}
    return own + [pid for pid in summary["before"] if pid not in kept]


def credit(summary):
    if not summary["answer"]:
        return 0.0
    return 0.5 ** len(unaccounted(summary))
