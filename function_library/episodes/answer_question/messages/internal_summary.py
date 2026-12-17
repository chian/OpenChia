import json

from ..credit import credit
from function_library.outcome_words.outcome_words import FOUND, NOT_LOOKED

from .final_to_parent import marked, report_of


def internal_summary(given, outcomes):
    """The latest outline and report from thinking, every goal asked with how finding it came out, every finding,
    the best report handed in (by credit) with the stand-in judge's reading of it, what the answer file holds, every
    report text judged with its reading, every report text handed in (judged, not judged or not written), every way
    tried that could not be done with what it said, and how the view is cut in parts, which part is shown next and
    what was noted from the parts before."""
    points, sections, goals, findings, history, handed_in, needs = [], [], [], [], [], [], []
    handed, handed_text, judged, versions, holds = None, None, None, None, None
    judged_texts, tried, depth, at, notes = {}, [], 0, 0, []
    for outcome in outcomes:
        if outcome.get("rejected"):
            needs.append({"what": "an answer of the model choosing think or find", "why": outcome["rejected"]["why"]})
        if outcome.get("request_refused"):
            needs.append({"what": "a request to the model choosing think or find", "why": outcome["request_refused"]})
        if outcome.get("cut"):
            # The view could not be shown at once: it is cut in two again and read in turn from the same place.
            needs.append({"what": "the view of the run shown to the model whole", "why": f"refused, so it was shown in parts, in turn: {outcome['cut']}"})
            depth += 1
        if "read_on" in outcome:
            at = outcome["read_on"]["at"]
            notes += [outcome["read_on"]["notes"]] if outcome["read_on"].get("notes") else []
        if outcome.get("handed_in") or outcome.get("commissioned"):
            at, notes = 0, []
        if outcome.get("handed_in"):
            hand = outcome["handed_in"]
            # Every report text handed in is kept, however it came out: the same text is not handed in again.
            if hand.get("text") is not None:
                tried.append(hand["text"])
            if hand.get("report") is not None and hand["error"] is None:
                read = hand.get("judged") or {}
                versions = hand.get("versions") or versions
                holds = {"report": hand["report"], "text": hand["text"]}
                if "value" in read:
                    judged_texts[hand["text"]] = read
                # The best report handed in is kept: one that earns less leaves it, and the task wrote it back to the file.
                earns = credit({"findings": findings, "handed_in": hand["sections"], "judged": read})
                best = credit({"findings": findings, "handed_in": handed_in, "judged": judged})
                if handed is None or earns >= best:
                    handed_in, handed, handed_text, judged = hand["sections"], hand["report"], hand["text"], read
                    holds, kept = None, ""
                elif hand.get("set_back"):
                    needs.append({"what": f"set {hand['path']} back to the best report handed in; it holds one that earns {earns:.4g}, less than the best ({best:.4g})",
                                  "why": hand["set_back"]})
                    kept = f"; it earns {earns:.4g}, less than the best handed in ({best:.4g}), and the file could not be set back to that one, so it holds this one: {hand['set_back']}"
                else:
                    holds = None
                    kept = f"; it earns {earns:.4g}, less than the best handed in ({best:.4g}), which the answer file holds again"
                if "failed" in read:
                    needs.append({"what": f"the stand-in judge's reading of {hand['path']}", "why": read["failed"]})
                    history.append(f"handed in by code: the report as it stood written to {hand['path']}; it could not be judged: {read['failed']}{kept}")
                else:
                    history.append(f"handed in by code: the report as it stood written to {hand['path']}; the stand-in judge's score: {read.get('value')}{kept}")
            else:
                history.append(f"handed in by code: {hand['path']} not written: {hand['error']}")
                if hand.get("failed"):
                    needs.append({"what": f"hand in the report as {hand['path'] or 'the answer file'}", "why": str(hand["error"])})
        for entry in outcome.get("commissioned", []):
            taken = entry.get("taken", {"outcome": "could_not_look", "holds": entry.get("failed")})
            failed = [{"what": f"the run of {entry['child']} for {entry['request']}", "why": entry["failed"]}] if "failed" in entry else []
            failed += taken.get("needs", [])
            needs += failed
            said = "; could not be done: " + "; ".join(f"{n['what']}: {n['why']}" for n in failed) if failed else ""
            if entry["child"] == "think":
                points = taken.get("points", points)
                sections = taken.get("sections", sections)
                known = {(g["point"], g["need"]) for g in goals}
                for g in taken.get("goals", []):
                    if (g["point"], g["need"]) not in known:
                        goals.append({"id": f"G{len(goals) + 1}", "point": g["point"], "need": g["need"], "outcome": NOT_LOOKED, "runs": []})
                if any(piece in taken for piece in ("points", "sections", "goals")):
                    history.append(f"think: {len(points)} points, {len(sections)} sections written, {len(taken.get('goals', []))} goals asked{said}")
                else:
                    unsettled = "; ".join(f"{piece}: {word}" for piece, word in taken.get("not_settled", {}).items())
                    history.append(f"think: nothing came back ({unsettled or 'the run failed'}){said}")
            else:
                goal = next((g for g in goals if g["id"] == entry["request"]["goal"]), None)
                if goal is None:
                    continue
                new = [dict(f, point=goal["point"], goal=goal["id"]) for f in taken.get("findings", [])]
                for f in new:
                    f["id"] = f"F{len(findings) + 1}"
                    findings.append(f)
                came = FOUND if new else taken.get("outcome", NOT_LOOKED)
                # What the run said with its word, when its run did not fail (a failed run's words are under said).
                holds_said = f" ({taken['holds']})" if taken.get("holds") and "failed" not in entry else ""
                # Findings kept for a goal stand: a later run that found nothing does not take them away.
                goal["outcome"] = FOUND if new or goal["outcome"] == FOUND else came
                goal["runs"].append(f"{came}{holds_said}, {len(new)} findings{said}")
                history.append(f"find {goal['id']} ({goal['need']}): {came}{holds_said}, {len(new)} findings{said}")
    for s in sections:
        s["cites"] = sorted(set(marked(s.get("text", ""))) & {f["id"] for f in findings})
    report = report_of({"findings": findings}, sections)
    return {"settle": given["settle"], "for": given["for"], "statement": given["statement"], "question": given["question"],
            "answer_file": given["answer_file"], "file_said": given["file_said"], "passed": given["passed"],
            "points": points, "sections": sections, "goals": goals, "findings": findings, "history": history,
            "handed_in": handed_in, "handed": handed, "handed_text": handed_text, "judged": judged, "versions": versions,
            "holds": holds, "judged_texts": judged_texts, "tried": tried,
            "report_text": json.dumps(report, ensure_ascii=False) if report is not None else None,
            "needs": needs, "depth": depth, "at": at, "notes": notes,
            "rejected": outcomes[-1].get("rejected") if outcomes else None,
            "request_refused": outcomes[-1].get("request_refused") if outcomes else None,
            "cut": outcomes[-1].get("cut") if outcomes else None}
