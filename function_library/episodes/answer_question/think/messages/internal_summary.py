from ..credit import credit


def internal_summary(given, outcomes):
    """What the parent gave; the three outlines made blind to the evidence; the best answer so far by credit, with the
    points given before it (a later answer that accounts for fewer leaves it, one as good takes its place) and the
    points standing now; every answer refused and every request the model service refused, with what was said; and
    how the view is cut in parts, which part is shown next and what was noted from the parts before."""
    texts = {str(p["id"]): p["point"] for p in given["points"]}
    standing = list(texts)
    answer, before, last_worse, outlines = None, [], False, None
    refused, cuts, depth, at, notes = [], [], 0, 0, []
    for outcome in outcomes:
        if outcome.get("outlines"):
            outlines = outcome["outlines"]
        if outcome.get("rejected"):
            refused.append(outcome["rejected"])
        if outcome.get("request_refused"):
            refused.append({"why": outcome["request_refused"]})
        if outcome.get("cut"):
            # The view could not be shown at once: it is cut in two again and read in turn from the same place.
            cuts.append(outcome["cut"])
            depth += 1
        if "read_on" in outcome:
            at = outcome["read_on"]["at"]
            notes += [outcome["read_on"]["notes"]] if outcome["read_on"].get("notes") else []
        a = outcome.get("answer")
        if a:
            here = list(standing)
            texts.update({p["id"]: p["point"] for p in a["points"]})
            dropped = {d["id"] for d in a["dropped"]}
            standing = [pid for pid in standing if pid not in dropped] + [p["id"] for p in a["points"] if p["id"] not in standing]
            earns = credit({**given, "answer": a, "before": here})
            last_worse = answer is not None and earns < credit({**given, "answer": answer, "before": before})
            if not last_worse:
                answer, before = a, here
            at, notes = 0, []
        elif outcome.get("rejected") or outcome.get("request_refused"):
            # The last go gave no answer: what was said of the one before it no longer stands for the last.
            last_worse = False
    last = outcomes[-1] if outcomes else {}
    return {**given, "outlines": outlines, "answer": answer, "before": before, "standing": standing, "texts": texts,
            "last_worse": last_worse, "refused": refused, "cuts": cuts, "depth": depth, "at": at, "notes": notes,
            "rejected": last.get("rejected"), "request_refused": last.get("request_refused"), "cut": last.get("cut")}
