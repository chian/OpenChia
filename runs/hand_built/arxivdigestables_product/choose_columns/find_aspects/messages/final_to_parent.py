from ..support.outcome_words import COULD_NOT_LOOK, FOUND, NOT_LOOKED, NOTHING_THERE

OFFERS = {
    "aspects": (
        'the aspects the papers\' full text showed, each {"aspect", "papers": [{"paper_id", "quote", "has", '
        '"words_found"}]}: for each paper it came up in, that paper\'s words on it, what that paper has on it in a few '
        'words ("has" opens with nothing_there where the reading said that paper has nothing on it), and '
        '"words_found", whether code found those words in what a search printed of that paper while no search made by '
        "then had printed them of another paper; nothing_there when the searches read showed none"
    ),
}


def _refusal(not_read):
    if not_read["service"]:
        said = ("refused by a firewall in front of the model service: " if not_read.get("firewall") else "the model service refused the ask: ") + not_read["why"]
    else:
        said = f"the answer could not be used: {not_read['why']}. It was: {not_read['gave']}"
    return f"{said} (characters {not_read['part'][0]} to {not_read['part'][1]} of what it printed)"


def _service_said(refusal):
    return ("refused by a firewall in front of the model service: " if refusal["firewall"] else "the model service refused it: ") + refusal["why"]


def _readings(command):
    return "; ".join(f"its reading said ({r['came_out']}): {r['said']}" for r in command["readings"])


def _no_aspect(summary, searches):
    """Why no aspect came of the run, in one word and what was said: no search made; every search failed or was not
    read; or searches read that showed none."""
    if not searches:
        if summary["refused"] or summary["service_refused"]:
            return None, f"{COULD_NOT_LOOK}: no search was made; the answers or asks of this Episode's model were refused, each with what was said under needs"
        return None, f"{NOT_LOOKED}: the run ended before a search was made"
    read = [c for c in searches if c["came_out"] in (FOUND, NOTHING_THERE)]
    if not read:
        last = searches[-1]
        said = last["output"] if last["came_out"] == COULD_NOT_LOOK else _refusal(last["not_read"]) if last["not_read"] else ""
        return None, f"{COULD_NOT_LOOK}: no search came back read; every one failed or its reading could not be had, each under needs; the last, {last['command']}: {said}"
    return NOTHING_THERE, None


def final_to_parent(summary, asked):
    found, not_settled = {}, {}
    searches = [c for c in summary["commands"] if c["arguments"] is not None]
    if summary["aspects"]:
        found["aspects"] = [{"aspect": a["aspect"], "papers": [{k: e[k] for k in ("paper_id", "quote", "has", "words_found")} for e in a["papers"]]}
                            for a in summary["aspects"]]
    else:
        word, why = _no_aspect(summary, searches)
        if word is not None:
            found["aspects"] = word
        else:
            not_settled["aspects"] = why
    needs = [{"what": command["command"], "why": f"{COULD_NOT_LOOK}: exit code {command['exit_code']}" + ("; code read the tool's own error in what it printed" if command["tool_error"] is not None else "")
              + f"; it printed: {command['output']}" + (f"; {_readings(command)}" if command["readings"] else "")}
             for command in summary["commands"] if command["came_out"] == COULD_NOT_LOOK]
    # Every reading that could not be had, with what it gave and why, one made again after it or not; and every part
    # of what a command printed that its reading not in hand now did not go on to.
    for command in summary["commands"]:
        refused, not_read = command["readings_refused"], command["not_read"]
        needs += [{"what": f"a reading of what {command['command']} printed",
                   "why": f"{COULD_NOT_LOOK}: {_refusal(refusal)}" + ("; it was read again after that" if number < len(refused) or not not_read else "")}
                  for number, refusal in enumerate(refused, start=1)]
        if not_read:
            needs += [{"what": f"a reading of characters {at} to {end} of what {command['command']} printed",
                       "why": f"{NOT_LOOKED}: the reading stopped at characters {not_read['part'][0]} to {not_read['part'][1]}, which could not be read, and did not go on to these"}
                      for at, end in not_read["after"]]
    needs += [{"what": f"aspects of what {command['command']} printed", "why": f"{NOT_LOOKED}: its reading said it {FOUND}, and gave no aspect; {_readings(command)}"}
              for command in searches if command["came_out"] == FOUND and not any(r["aspects"] for r in command["readings"])]
    if not searches:
        needs.append({"what": "a search of the papers' full text", "why": f"{NOT_LOOKED}: no search was made"})
    needs += [{"what": "an answer of this Episode's model, choosing a step or reading a part of its view", "why": f"{COULD_NOT_LOOK}: it could not be used: {r['why']}. It was: {r['gave']}"} for r in summary["refused"]]
    needs += [{"what": f"an ask of this Episode's model ({r['what']}, {r['part']} characters of its view)", "why": f"{COULD_NOT_LOOK}: {_service_said(r)}"} for r in summary["service_refused"]]
    return {"found": {p: found[p] for p in asked if p in found}, "not_settled": {p: not_settled[p] for p in asked if p in not_settled}, "needs": needs}
