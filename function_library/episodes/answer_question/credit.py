MEANING = (
    "How much of the answer is handed in, from 0 to 1. Whenever the report as written changes, the next go hands it "
    "in by code (writes it into the answer file) and has the stand-in judge read it, with no choice of the model, so "
    "credit follows the report from the first one written. Only the best report handed in counts, by this credit (a "
    "later one that earns less adds nothing and takes nothing away, and the best is written back to the file). Half is "
    "the points that report writes citing a finding of "
    "the point (what a paper shows, with words quoted from it): each point counts by the most any finding its section "
    "cites shows of it, from 0 to 1, as find's model judged it, and with n the sum over points that half is "
    "1 - 0.5^n, so a point fully shown earns half of what is left of 1; a finding counts for one point only and not "
    "when its quoted words are those of a finding already counted, so the size of the outline and findings found "
    "again move nothing. Half is the stand-in judge's score of that report, the "
    "share of what a judge of this task would check (as a model decides it) that the handed-in file has. The same "
    "report is not handed in or judged twice. 0 before the first report is handed in."
)

# The share of credit that is the stand-in judge's score: the most judging can add to a report handed in.
JUDGE_HALF = 0.5


def bearing(finding):
    """How much of its point a finding shows, from 0 to 1, as find's model judged it; 0 when it was not judged."""
    bears = finding.get("bears")
    return float(bears) if isinstance(bears, (int, float)) and not isinstance(bears, bool) and 0 <= bears <= 1 else 0.0


def covered(summary, sections):
    """For each point of the latest outline: whether it has a finding that shows some of it, and whether it is
    written in ``sections`` citing such a finding of that point."""
    out = {}
    for point in summary["points"]:
        pid = point["id"]
        own = {f["id"] for f in summary["findings"] if f["point"] == pid and bearing(f) > 0}
        written = any(s["point"] == pid and own & set(s["cites"]) for s in sections)
        out[pid] = (bool(own), written)
    return out


def _same(a, b):
    """Two findings are the same evidence when the quoted words of one hold those of the other."""
    return bool(a["quote"] and b["quote"]) and (a["quote"] in b["quote"] or b["quote"] in a["quote"])


def established(summary, sections):
    """For each point ``sections`` write citing a counted finding of that point: the most such a finding shows of it."""
    counted = []
    for f in summary["findings"]:
        if not any(_same(f, c) for c in counted):
            counted.append(f)
    by_id = {f["id"]: f for f in counted}
    best = {}
    for s in sections:
        for fid in s["cites"]:
            f = by_id.get(fid)
            if f is not None and f["point"] == s["point"]:
                best[s["point"]] = max(best.get(s["point"], 0.0), bearing(f))
    return best


def credit(summary):
    handed = 1.0 - 0.5 ** sum(established(summary, summary["handed_in"]).values())
    judged = (summary["judged"] or {}).get("value")
    return (1 - JUDGE_HALF) * handed + JUDGE_HALF * (judged if isinstance(judged, (int, float)) else 0.0)

