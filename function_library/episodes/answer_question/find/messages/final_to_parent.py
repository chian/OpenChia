from function_library.outcome_words.outcome_words import COULD_NOT_LOOK, NOT_LOOKED, NOTHING_THERE

from .internal_summary import not_read

OFFERS = {"findings": 'the findings, [{"shows", "quote", "url", "title", "bears"}], "bears" how much of the need the quoted words show, from 0 to 1, as the model judged it; or nothing_there'}


def final_to_parent(summary, asked):
    # Every step that could not be made or read, in whole or in part, and every refused answer, goes up with what it
    # said; and so does every read whose text was not read through, unread or read in part, and every page read of
    # which some was never brought.
    failed = [{"what": t["step"], "why": t["said"]} for t in summary["tried"] if t.get("said")]
    failed += [{"what": "an answer of the model reading a part of a page or choosing a step", "why": r["why"]} for r in summary["refused"]]
    # A request the model service refused whole, which was then read in parts, goes up with what the service said.
    failed += [{"what": f"{t['step']}: the text it brought shown to the model whole", "why": f"refused, so it was read in parts, in turn: {why}"}
               for t in summary["tried"] for why in t["refused_whole"]]
    failed += [{"what": "what is known so far (the searches and reads made, the findings kept) shown to the model whole",
                "why": f"refused, so it was shown in parts, in turn: {why}"} for why in summary["cuts"]]
    last = summary["tried"][-1] if summary["tried"] else None
    unread = [{"what": t["step"], "why": f"{NOT_LOOKED}: " + (
        "a next step was chosen before the rest of the text it brought was read" if t.get("unread") else
        "the run ended before the rest of the text it brought was read" if t.get("read_in_part") else
        "the run ended before the text it brought was read")}
        for t in summary["tried"] if t.get("unread") or (t is last and summary["to_read"])]
    unread += [{"what": f"the rest of the page at {url}", "why": f"{NOT_LOOKED}: of its {page['characters']} characters, no read brought "
                + ", ".join(f"{start} to {end}" for start, end in not_read(page))}
               for url, page in summary["pages"].items() if not_read(page)]
    needs = failed + unread
    if summary["new"]:
        # Only what the parent does not hold already goes up as found.
        return {"found": {"findings": summary["new"]}, "not_settled": {}, "needs": needs}
    if summary["findings"] or any(t["outcome"] == NOTHING_THERE for t in summary["tried"]):
        # A search found no page, or the pages read show nothing, or nothing the parent does not hold already.
        return {"found": {"findings": NOTHING_THERE}, "not_settled": {}, "needs": needs}
    if failed:
        return {"found": {}, "not_settled": {"findings": f"{COULD_NOT_LOOK}: {failed[-1]['what']}: {failed[-1]['why']}"}, "needs": needs}
    return {"found": {}, "not_settled": {"findings": f"{NOT_LOOKED}: the run ended before any page was read through"}, "needs": needs}
