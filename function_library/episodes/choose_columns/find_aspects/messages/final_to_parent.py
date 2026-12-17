from function_library.outcome_words.outcome_words import COULD_NOT_LOOK, FOUND, NOT_LOOKED, NOTHING_THERE

from .internal_summary import step_said

OFFERS = {
    "aspects": (
        'the aspects the papers\' full text showed, each {"aspect", "papers": [{"paper_id", "quote", "has", '
        '"words_found"}]}: for each paper it came up in, that paper\'s words on it, what that paper has on it in a few '
        'words ("has" opens with nothing_there where the reading said that paper has nothing on it), and '
        '"words_found", whether code found those words in the pages read of that paper while no page read by then held them for another paper; nothing_there when the pages read showed none'
    ),
}


def _refusal(not_read):
    if not_read["service"]:
        said = ("refused by a firewall in front of the model service: " if not_read.get("firewall") else "the model service refused the ask: ") + not_read["why"]
    else:
        said = f"the answer could not be used: {not_read['why']}. It was: {not_read['gave']}"
    return f"{said} (characters {not_read['part'][0]} to {not_read['part'][1]} of its text)"


def _service_said(refusal):
    return ("refused by a firewall in front of the model service: " if refusal["firewall"] else "the model service refused it: ") + refusal["why"]


def _readings(step):
    return "; ".join(f"its reading said ({r['came_out']}): {r['said']}" for r in step["readings"])


def _no_aspect(summary):
    """Why no aspect came of the run, in one word and what was said: no page read; every step failed or was not
    read; or pages read that showed none."""
    if not summary["steps"]:
        if summary["refused"] or summary["service_refused"]:
            return None, f"{COULD_NOT_LOOK}: no search was made; the answers or asks of this Episode's model were refused, each with what was said under needs"
        return None, f"{NOT_LOOKED}: the run ended before a search was made"
    reads = [step for step in summary["steps"] if step["step"] == "read"]
    if any(step["came_out"] in (FOUND, NOTHING_THERE) for step in reads):
        return NOTHING_THERE, None
    if not reads:
        return None, f"{NOT_LOOKED}: searches were made and no page was read"
    last = reads[-1]
    said = last["returned"].get("error") or (_refusal(last["not_read"]) if last["not_read"] else _readings(last))
    return None, f"{COULD_NOT_LOOK}: no page came back read; every read failed or its reading could not be had, each under needs; the last, {step_said(last)}: {said}"


def final_to_parent(summary, asked):
    found, not_settled = {}, {}
    if summary["aspects"]:
        found["aspects"] = [{"aspect": a["aspect"], "papers": [{k: e[k] for k in ("paper_id", "quote", "has", "words_found")} for e in a["papers"]]}
                            for a in summary["aspects"]]
    else:
        word, why = _no_aspect(summary)
        if word is not None:
            found["aspects"] = word
        else:
            not_settled["aspects"] = why
    needs = [{"what": step_said(step), "why": f"{COULD_NOT_LOOK}: {step['returned'].get('error') or _readings(step)}"} for step in summary["steps"] if step["came_out"] == COULD_NOT_LOOK]
    # Every reading that could not be had, with what it gave and why, one made again after it or not; and every part
    # of a text that its reading not in hand now did not go on to.
    for step in summary["steps"]:
        refused, not_read = step["readings_refused"], step["not_read"]
        needs += [{"what": f"a reading of what {step_said(step)} brought",
                   "why": f"{COULD_NOT_LOOK}: {_refusal(refusal)}" + ("; it was read again after that" if number < len(refused) or not not_read else "")}
                  for number, refusal in enumerate(refused, start=1)]
        if not_read:
            needs += [{"what": f"a reading of characters {at} to {end} of what {step_said(step)} brought",
                       "why": f"{NOT_LOOKED}: the reading stopped at characters {not_read['part'][0]} to {not_read['part'][1]}, which could not be read, and did not go on to these"}
                      for at, end in not_read["after"]]
    needs += [{"what": f"aspects of what {step_said(step)} brought", "why": f"{NOT_LOOKED}: its reading said it {FOUND}, and gave no aspect; {_readings(step)}"}
              for step in summary["steps"] if step["step"] == "read" and step["came_out"] == FOUND and not any(r["aspects"] for r in step["readings"])]
    needs += [{"what": f"the page at {url}, titled \"{page['title']}\"", "why": f"{COULD_NOT_LOOK}: code could not take it as one given paper's (as far as it was read it holds the title and abstract of "
               + (f"Papers {', '.join(page['of_papers'])}" if page["of_papers"] else "none of them") + "), so no words on it counted"} for url, page in summary["pages"].items() if len(page["of_papers"]) != 1]
    if not summary["pages"]:
        needs.append({"what": "the papers' full text", "why": f"{NOT_LOOKED}: no page was read"})
    needs += [{"what": "an answer of this Episode's model, choosing a step or reading a part of its view", "why": f"{COULD_NOT_LOOK}: it could not be used: {r['why']}. It was: {r['gave']}"} for r in summary["refused"]]
    needs += [{"what": f"an ask of this Episode's model ({r['what']}, {r['part']} characters of its view)", "why": f"{COULD_NOT_LOOK}: {_service_said(r)}"} for r in summary["service_refused"]]
    return {"found": {p: found[p] for p in asked if p in found}, "not_settled": {p: not_settled[p] for p in asked if p in not_settled}, "needs": needs}
