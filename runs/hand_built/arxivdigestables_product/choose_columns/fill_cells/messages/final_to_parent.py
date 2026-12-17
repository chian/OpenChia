import json

from ..support.outcome_words import COULD_NOT_LOOK, NOT_LOOKED

OFFERS = {
    "columns": (
        'each column given, as it stands at the end: {"column": its name, "cells": one for each paper that has an '
        'entry, {"paper_id", "value", "category", "facts", "no_facts", "source_found"}, "filled": how many of its cells are '
        'filled, "of": how many papers there are}. "category" is the few words naming the category the paper falls '
        'into on the column, the same words for every paper in the same category, empty only in a cell that gave no '
        'fact. "facts" are the distinct facts the entry states, each {"fact", '
        '"words": the paper\'s own words given for it, "found": whether code found those words in that paper\'s own '
        'text and in no other paper\'s}; "no_facts", for a cell that gave none, is why: nothing_there, not_looked or '
        'could_not_look; "source_found" is whether a fact of the cell was found: a cell so filled is kept as it is, '
        "the parent's and this run's alike, so nothing filled is lost. "
        'With "checks", when the column checks were answered of the column as it stands: {"under": the number of the '
        'scoring, "by_check": for each column check, in order, {"check": its words, "papers": each paper\'s {"paper_id", '
        '"answer": yes or no, null for a paper whose cell is not filled, "words": the paper\'s own words given with a '
        'yes, "shown": whether code found those words in what the ask showed of that paper}, "shown": the share of '
        'papers shown}}; a yes whose words were not found, or that gave none, is kept and is not shown. Without it, '
        '"checks_not_answered" says why, and a check not answered is never counted as a no'
    ),
    "printed": "what the searches of this run printed of each paper, {paper_id: its passages, in the order printed}; not settled when no search printed anything code could take as one given paper's (each such search is under needs with all it printed)",
}


def _refusal_said(refusal):
    if refusal["service"]:
        return ("refused by a firewall in front of the model service: " if refusal["firewall"] else "the model service refused the ask: ") + refusal["why"]
    return f"the answer could not be used: {refusal['why']}. It was: {refusal['gave']}"


def _service_said(refusal):
    return ("refused by a firewall in front of the model service: " if refusal["firewall"] else "the model service refused it: ") + refusal["why"]


def _not_answered(summary, name):
    """Why a column's checks are not answered of it as it stands, in one word and what was said."""
    if summary["scoring"] is None:
        if summary["scoring_not_read"] is not None:
            return f"{COULD_NOT_LOOK}: the scoring the parent passed could not be read as a list of column checks and a list of table checks; it was: {json.dumps(summary['scoring_not_read'], ensure_ascii=False)}"
        return f"{NOT_LOOKED}: the parent passed no scoring, so there was nothing to check"
    if not summary["scoring"]["column_checks"]:
        return f"{NOT_LOOKED}: the scoring the parent passed holds no column check, so there was nothing to check"
    failed = [f for f in summary["check_failed"] if f["column"] == name and f["of_the_column_as_it_stands"] and f["still_not_answered"]]
    if failed:
        return f"{COULD_NOT_LOOK}: {_refusal_said(failed[-1])}"
    return f"{NOT_LOOKED}: the run ended before the column checks were answered of this column as it stands"


def final_to_parent(summary, asked):
    found, not_settled = {}, {}
    fills_refused = [r for r in summary["refused"] if r.get("where") == "cells"]
    if summary["cells"]:
        found["columns"] = [
            {"column": line["column"], "cells": [{part: cell[part] for part in ("paper_id", "value", "category", "facts", "no_facts", "source_found")} for cell in summary["cells"] if cell["column"] == line["column"]],
             "filled": line["filled"], "of": line["of"],
             **({"checks": {"under": summary["scoring"].get("number"), "by_check": line["by_check"]}} if line["by_check"] is not None
                else {"checks_not_answered": _not_answered(summary, line["column"])})}
            for line in summary["by_column"]]
    elif fills_refused:
        not_settled["columns"] = f"{COULD_NOT_LOOK}: every fill given was refused; the last because {fills_refused[-1]['why']}"
    elif summary["service_refused"]:
        not_settled["columns"] = f"{COULD_NOT_LOOK}: no fill was made; {_service_said(summary['service_refused'][-1])}"
    else:
        not_settled["columns"] = f"{NOT_LOOKED}: the run ended before a cell was given an entry"
    searches = summary["found"] or []
    if any(summary["printed"].values()):
        found["printed"] = {pid: "\n".join(strings) for pid, strings in summary["printed"].items() if strings}
    elif searches:
        # Code cannot tell a search that found nothing from one whose output it could not read as one paper's: it
        # says what it could not do, never that nothing is there.
        not_settled["printed"] = (f"{COULD_NOT_LOOK}: no search printed anything code could take as one given paper's: every one failed, or printed what names none of the papers given or more "
                                  "than one; each is under needs with all it printed")
    else:
        not_settled["printed"] = f"{NOT_LOOKED}: no search was made"
    needs = [{"what": f"the search asta-tool snippet_search {json.dumps(search['arguments'], ensure_ascii=False)}", "why": f"{COULD_NOT_LOOK}: exit code {search['exit_code']}; all it printed: {search['output']}"}
             for search in searches if search["failed"]]
    needs += [{"what": f"the search asta-tool snippet_search {json.dumps(search['arguments'], ensure_ascii=False)}",
               "why": f"{COULD_NOT_LOOK}: code could not tell which one paper what it printed is of (it names none of the papers given, or more than one), so no cell could rest on it; all it printed: {search['output']}"}
              for search in searches if not search["failed"] and not search["of_papers"]]
    needs += [{"what": "the list of the benchmark's tools, asta-tool list", "why": f"{COULD_NOT_LOOK}: exit code {listing['exit_code']}; all it printed: {listing['output']}"} for listing in summary["listings"] if listing["failed"]]
    if summary["cells"] and summary["found"] is None:
        needs.append({"what": "a search of the papers' full text", "why": f"{NOT_LOOKED}: no search was made in this run; its cells rest on the titles and abstracts and on what the parent gave"})
    needs += [{"what": f"a search of the full text of Paper {c['paper_id']} on the column {c['column']}", "why": f"{c['no_facts']}: its cell, {c['value']}, gives no fact the paper's words show"}
              for c in summary["cells"] if c["no_facts"] in (NOT_LOOKED, COULD_NOT_LOOK)]
    needs += [{"what": f"the cell of Paper {c['paper_id']} on the column {c['column']}", "why": f"{COULD_NOT_LOOK}: it is not filled: code found the words of none of its facts in that paper's own text; it gave: "
               + "; ".join(f"{json.dumps(fact['fact'], ensure_ascii=False)} on {json.dumps(fact['words'], ensure_ascii=False)}" for fact in c["facts"])}
              for c in summary["cells"] if c["facts"] and not c["source_found"]]
    held = {(cell["paper_id"], cell["column"]) for cell in summary["cells"]}
    needs += [{"what": f"the entry of Paper {p['paper_id']} on the column {c['name']}", "why": f"{NOT_LOOKED}: the run ended before this cell was given an entry"}
              for p in summary["papers"] for c in summary["columns"] if summary["cells"] and (p["paper_id"], c["name"]) not in held]
    needs += [{"what": f"the checks: {failed['what']}", "why": f"{COULD_NOT_LOOK}: {_refusal_said(failed)}"} for failed in summary["check_failed"]]
    needs += [{"what": f"the column checks of the column {line['column']}", "why": _not_answered(summary, line["column"])}
              for line in summary["by_column"] if summary["scoring"] is not None and summary["scoring"]["column_checks"] and line["by_check"] is None]
    needs += [{"what": "an answer of this Episode's model, choosing a step or reading a part of its view", "why": f"{COULD_NOT_LOOK}: it could not be used: {r['why']}. It was: {r['gave']}"} for r in summary["refused"]]
    needs += [{"what": f"an ask of this Episode's model ({r['what']}, {r['part']} characters of its view)", "why": f"{COULD_NOT_LOOK}: {_service_said(r)}"} for r in summary["service_refused"]]
    return {"found": {p: found[p] for p in asked if p in found}, "not_settled": {p: not_settled[p] for p in asked if p in not_settled}, "needs": needs}
