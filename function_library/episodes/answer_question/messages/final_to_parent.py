import re

from ..credit import bearing, covered
from function_library.outcome_words.outcome_words import COULD_NOT_LOOK, NOT_LOOKED, NOTHING_THERE

OFFERS = {"report": 'the report: {"sections": [{"title", "text", "citations": [{"id", "snippets", "title"}]}]}'}

# A citation mark: one finding, [F1], or several in one bracket, [F1, F2] or [F1; F3].
MARK = re.compile(r"\[\s*(F\d+(?:\s*[,;]\s*F\d+)*)\s*\]")


def marked(text):
    """The ids of the findings ``text`` cites, in order, each mark read whole."""
    return [fid for group in MARK.findall(text) for fid in re.findall(r"F\d+", group)]


def report_of(summary, sections):
    """The report from ``sections``, each mark of findings turned into their papers' numbers: one citation for each paper,
    carrying the quoted words of every finding from that paper, so that each sentence is checked against all that
    paper gave. A section that cites nothing is kept as written; a mark of no finding is left as written."""
    by_id = {f["id"]: f for f in summary["findings"]}
    quotes = {}
    for f in summary["findings"]:
        quotes.setdefault(f["url"], {"title": f.get("title", ""), "snippets": []})
        if f["quote"] not in quotes[f["url"]]["snippets"]:
            quotes[f["url"]]["snippets"].append(f["quote"])
    numbers, out = {}, []
    for s in sections:
        papers = []
        for fid in marked(s["text"]):
            if fid in by_id:
                pid = by_id[fid]["url"]
                numbers.setdefault(pid, f"[{len(numbers) + 1}]")
                if pid not in papers:
                    papers.append(pid)
        text = MARK.sub(lambda m: "".join(numbers[by_id[fid]["url"]] if fid in by_id else f"[{fid}]"
                                          for fid in re.findall(r"F\d+", m.group(1))), s["text"])
        text = re.sub(r"(\[\d+\])(\1)+", r"\1", text)
        out.append({"title": s["title"], "text": text, "citations": [
            {"id": numbers[pid], "snippets": quotes[pid]["snippets"], "title": quotes[pid]["title"], "metadata": {"url": pid}}
            for pid in papers]})
    return {"sections": out} if out else None


def _held(summary):
    """What the run holds that the best report handed in does not, each as what is still to do and why: every point
    of the latest outline that a finding shows some of and that report does not write citing one, and the report as
    last written when it is not that report."""
    marks, handed = covered(summary, summary["sections"]), covered(summary, summary["handed_in"])
    held = []
    for p in summary["points"]:
        shown, written = marks[p["id"]]
        if shown and not handed[p["id"]][1]:
            why = ("the report as last written writes it citing one, and that report is not the best handed in" if written else
                   "no report thinking wrote cites one of its findings that shows some of it")
            most = max(bearing(f) for f in summary["findings"] if f["point"] == p["id"])
            held.append({"what": f"write up point {p['id']}: {p['point']}, which findings show (the most one shows of it {most:g}), in the report handed in",
                         "why": f"{NOT_LOOKED}: {why}"})
    text = summary["report_text"]
    if text is not None and text != summary["handed_text"]:
        reading = summary["judged_texts"].get(text)
        if reading is not None:
            why = f"it was handed in and judged {reading.get('value')}, and earns less than the best handed in, which is the answer"
        else:
            why = f"{NOT_LOOKED}: the run ended before the go that hands it in, or writing it failed (said above)"
        held.append({"what": f"the report as last written: {text}", "why": why})
    return held


def final_to_parent(summary, asked):
    """The best report handed in (by credit), which the answer file holds unless writing it back failed (then that
    failure is under needs). When none was, what the run holds (the points, the report as written, the findings) is
    still found and goes under found, and why it was not handed in goes under needs; with nothing held, the word for
    why. Every failure goes up under needs with what it said, and so does every goal never looked for, and every
    point held that the report handed in does not write."""
    needs = summary["needs"] + [
        {"what": f"evidence for {g['point']}: {g['need']}",
         "why": f"{NOT_LOOKED}: " + ("the runs of find for it came back: " + "; ".join(g["runs"]) if g["runs"] else "no run of find looked for it")}
        for g in summary["goals"] if g["outcome"] == NOT_LOOKED]
    if summary["handed"] is not None:
        return {"found": {"report": summary["handed"]}, "not_settled": {}, "needs": needs + _held(summary)}
    hand_failed = [n for n in summary["needs"] if n["what"].startswith("hand in the report")]
    goals = summary["goals"]
    held = {piece: value for piece, value in (
        ("points", summary["points"]),
        ("written, not handed in", report_of(summary, summary["sections"]) if summary["sections"] else None),
        ("findings", summary["findings"])) if value}
    if held:
        # A failed hand-in is under needs already, with what it said.
        if not hand_failed:
            needs.append({"what": f"hand in the report as {summary['answer_file'] or 'the answer file'}",
                          "why": f"{NOT_LOOKED}: " + ("the run ended before the go that hands in what was written, so the answer file holds none of it" if summary["sections"]
                                                      else "no section was written, so there was nothing to hand in")})
        return {"found": {"report": held}, "not_settled": {}, "needs": needs}
    if hand_failed:
        word = f"{COULD_NOT_LOOK}: {hand_failed[-1]['why']}"
    elif goals and all(g["outcome"] == NOTHING_THERE for g in goals):
        return {"found": {"report": NOTHING_THERE}, "not_settled": {}, "needs": needs}
    elif summary["needs"]:
        word = f"{COULD_NOT_LOOK}: {summary['needs'][-1]['what']}: {summary['needs'][-1]['why']}"
    else:
        word = f"{NOT_LOOKED}: nothing was thought or found"
    return {"found": {}, "not_settled": {"report": word}, "needs": needs}
