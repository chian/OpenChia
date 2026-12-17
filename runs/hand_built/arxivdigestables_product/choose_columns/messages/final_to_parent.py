import json

from ..support.outcome_words import COULD_NOT_LOOK, NOT_LOOKED

from ..credit import same_file, worth
from .internal_summary import cell_text

OFFERS = {
    "table": 'the table in the form the task asks for, {"cell_values": [{"paper_id", "column_name", "cell_value": "<category>: <entry>", or the entry alone when the cell names no category}, ...]}: the best table assembled, the one of the highest score among those of the number of columns the task statement asks for',
    "columns_judged": (
        'the working columns and the tables put together from them. "columns": every column held, each {"number", '
        '"name", "asks", "parent": the held column it is a part of, "kind": starting, part or replacement, as code '
        'counted it, "lineage", "penalty", "evidence", "paid", "earned", "filled", "of", "cells": each paper\'s entry '
        'with the category the paper falls into on the column and the facts it states, each fact with its words, whether code found them and whether they were new to '
        'the held columns, "checks": its answers to the column checks, paper by paper, each yes with the words given '
        'for it and whether code found them, with the scoring they were made under}. "tables": every table '
        'assembled, each {"number", "columns", "score": filled x the sum over its columns of grouping x the sum over '
        'the column\'s cells of amount x shown, with no most, null for a table that is unscored, "filled", "sum", '
        '"under": the scoring it was made under, "counts": what it counts for the task, for each column its sum, its '
        'grouping (4 p (1 - p), p the share of the pairs of its papers that have the same category), its categories '
        'with how many papers each and their product, for each column and paper the facts counted, those not counted because '
        'counted already, those whose words were not found and the checks not shown, and "table_checks": the answers '
        'to the table checks, which are no part of the score}. And what a filling run gave in another form, as it came'
    ),
    "purpose": "what a table with this caption is for, as the model last said it: one text",
    "scoring": (
        'the scoring in use, by which tables are scored: {"number", "applied": the paid changes applied to the starting '
        'scoring, "column_checks", "table_checks"}; not settled, with why, while no purpose has its scoring'
    ),
    "aspects": 'what the explorations of the papers\' full text found: {"together": the aspects of all of them, each {"aspect", "papers": [{"paper_id", "quote", "has", "words_found"}]}, and, when an exploration gave something in another form, "in_another_form": each as it came}',
}

# The pieces the run holds whether or not they were asked: reported under found whenever held.
HELD = ("purpose", "scoring", "aspects")


def _refusal_said(refusal):
    if refusal["service"]:
        return ("refused by a firewall in front of the model service: " if refusal["firewall"] else "the model service refused the ask: ") + refusal["why"]
    return f"the answer could not be used: {refusal['why']}. It was: {refusal['gave']}"


def _service_said(refusal):
    return ("refused by a firewall in front of the model service: " if refusal["firewall"] else "the model service refused it: ") + refusal["why"]


def _column(column):
    """One held column, as the report carries it."""
    also = {piece: value for piece, value in column["given"].items() if piece not in ("name", "asks", "parent")}
    return {"number": column["number"], "name": column["name"], "asks": column["asks"], **({"also_given": also} if also else {}),
            "parent": column["parent"], "kind": column["kind"], "lineage": column["lineage"], "penalty": column["penalty"],
            "evidence": column["evidence"], "paid": column["paid"], "earned": column["progress"], "filled": column["filled"], "of": column["of"],
            "cells": [{"paper_id": paper, **cell} for paper, cell in column["cells"].items()],
            "checks": [{part: answers[part] for part in ("under", "by_check", "go")} for answers in column["answers"]]}


def _table(table):
    """One assembled table, as the report carries it."""
    return {"number": table["number"], "columns": table["columns"], "names": table["names"], "score": table["score"], "counts": worth(table),
            "filled": table["filled"], "sum": table["sum"], "under": table["under"],
            "by_column": table["by_column"], "table_checks": table["table_answers"],
            **({"not_answered": table["not_answered"]} if table["not_answered"] else {})}


def _held(summary):
    """What the run holds beside its columns and tables: the purpose as last said, the scoring in use, and what the
    explorations found; or, for one it does not hold, why, in one word."""
    found, not_settled = {}, {}
    refused = summary["say_purpose_refused"]
    if summary["purpose"] is not None:
        found["purpose"] = summary["purpose"]
    elif refused:
        not_settled["purpose"] = f"{COULD_NOT_LOOK}: no purpose was kept; the last ask for it: {_refusal_said(refused[-1])}"
    else:
        not_settled["purpose"] = f"{NOT_LOOKED}: the run ended before its model said what the table is for"
    if summary["scoring"] is not None:
        found["scoring"] = {part: summary["scoring"][part] for part in ("number", "applied", "column_checks", "table_checks")}
    elif summary["unscored_purposes"]:
        not_settled["scoring"] = f"{COULD_NOT_LOOK}: no purpose has its scoring; of the last said: {_refusal_said(summary['unscored_purposes'][-1]['scoring_refused'])}"
    else:
        not_settled["scoring"] = not_settled["purpose"]
    if summary["aspects"] or summary["in_another_form"]:
        found["aspects"] = {"together": [{"aspect": a["aspect"], "papers": a["papers"]} for a in summary["aspects"]],
                            **({"in_another_form": summary["in_another_form"]} if summary["in_another_form"] else {})}
    elif any(e["failed"] or e["not_settled"] for e in summary["explorations"]):
        not_settled["aspects"] = f"{COULD_NOT_LOOK}: no exploration brought an aspect back; what each said is under needs"
    else:
        not_settled["aspects"] = f"{NOT_LOOKED}: " + ("the explorations made reported no aspect" if summary["explorations"] else "the run ended before the papers' full text was explored")
    return found, not_settled


def _unpaid(summary):
    """Every change to the scoring that is not paid, with what it lacks: a thing proposed and not carried."""
    return [{"what": f"change {change['id']} to the scoring ({change['change']} a {change['kind']} check), said on go {revision['go']}",
             "why": f"{NOT_LOOKED}: it is not paid, so it is not used for scoring: it rests on the held words of {len(change['papers'])} paper(s) and lacks {change['lacks']}"
                    + "".join(f"; its quote for Paper {given['paper_id']} is not held: {json.dumps(given['quote'], ensure_ascii=False)}" for given in change["rests_on"] if not given["held"])}
            for revision in summary["revisions"] for change in revision["changes"] if not change["paid"] and not change["restores"]]


def final_to_parent(summary, asked):
    found, not_settled = _held(summary)
    tables, runs = summary["tables"], summary["runs"]
    if summary["best"] is not None:
        found["table"] = {"cell_values": [{"paper_id": c["paper_id"], "column_name": c["column"], "cell_value": cell_text(c)} for c in tables[summary["best"]]["cells"]]}
    else:
        not_settled["table"] = _no_table(summary)
    other = [{"filling_on_go": run["go"], "gave": given} for run in runs for given in [*run["in_another_form"], *([run["printed_as_it_came"]] if run["printed_as_it_came"] is not None else [])]]
    if summary["columns"] or tables or other:
        found["columns_judged"] = {"columns": [_column(column) for column in summary["columns"]], "tables": [_table(table) for table in tables],
                                   **({"in_another_form": other} if other else {})}
    else:
        not_settled["columns_judged"] = _none_held(summary)
    needs = [{"what": f"the filling on go {run['go']} of columns {', '.join(map(str, run['columns']))}", "why": f"{COULD_NOT_LOOK}: {run['failed']}"} for run in runs if run["failed"]]
    needs += [{"what": f"the filling on go {run['go']} of columns {', '.join(map(str, run['columns']))}: {piece}", "why": str(why)} for run in runs for piece, why in run["not_settled"].items()]
    needs += [{"what": f"the filling on go {run['go']}: {need['what']}", "why": need["why"]} for run in runs for need in run["needs"]]
    needs += [{"what": f"table {table['number']}: {failed['what']}", "why": f"{COULD_NOT_LOOK}: {_refusal_said(failed)}"} for table in tables for failed in table["check_failed"]]
    needs += [{"what": f"the score of table {table['number']}", "why": (f"{NOT_LOOKED}: no scoring was in use when it was assembled, so it is unscored and counts 0" if table["under"] is None else
                                                                          f"{COULD_NOT_LOOK}: {'; '.join(table['not_answered'])}; a check not answered is not counted as a no, so the table is unscored and counts 0")}
              for table in tables if table["score"] is None]
    needs += [{"what": f"the starting scoring: the {kind} check {json.dumps(check['check'], ensure_ascii=False)}",
               "why": f"{NOT_LOOKED}: it is not paid and not used for scoring: the words it was said to follow from do not stand in the task statement ({json.dumps(check['from'], ensure_ascii=False)})"}
              for kind, piece in (("column", "column_checks"), ("table", "table_checks")) for check in (summary["start"] or {"written": {"column_checks": [], "table_checks": []}})["written"][piece]
              if not check["stands"]]
    needs += [{"what": f"the scoring written from the purpose said on go {p['go']}: {p['purpose']}", "why": f"{COULD_NOT_LOOK}: {_refusal_said(p['scoring_refused'])}"} for p in summary["unscored_purposes"]]
    needs += [{"what": f"{r['asked']}, asked on go {r['go']}", "why": f"{COULD_NOT_LOOK}: {_refusal_said(r)}"} for r in summary["say_purpose_refused"]]
    needs += _unpaid(summary)
    needs += [{"what": f"exploration {number} of the papers' full text", "why": f"{COULD_NOT_LOOK}: {entry['failed']}"} for number, entry in enumerate(summary["explorations"], start=1) if entry["failed"]]
    needs += [{"what": f"exploration {number}: {piece}", "why": str(why)} for number, entry in enumerate(summary["explorations"], start=1) for piece, why in entry["not_settled"].items()]
    needs += [{"what": f"exploration {number}: {need['what']}", "why": need["why"]} for number, entry in enumerate(summary["explorations"], start=1) for need in entry["needs"]]
    needs += [{"what": f"handing in table {hand['table']} as {hand['file']}", "why": f"{COULD_NOT_LOOK}: {hand['error']}"} for hand in summary["hand_ins"] if hand["written"] is None]
    needs += [{"what": "the task statement as code read it", "why": f"{COULD_NOT_LOOK}: {said}"} for said in summary["not_read"]]
    needs += [{"what": "an answer of this Episode's model, choosing its next step or reading a part of its view", "why": f"{COULD_NOT_LOOK}: it could not be used: {r['why']}. It was: {r['gave']}"} for r in summary["refused"]]
    needs += [{"what": f"an ask of this Episode's model ({r['what']}, {r['part']} characters of its view)", "why": f"{COULD_NOT_LOOK}: {_service_said(r)}"} for r in summary["service_refused"]]
    needs += _handed_in(summary)
    return {"found": {p: found[p] for p in found if p in asked or p in HELD},
            "not_settled": {p: not_settled[p] for p in asked if p in not_settled}, "needs": needs}


def _no_table(summary):
    """Why there is no best table, in one word and what was said: no table of the number of columns asked for was
    assembled (what each filling run and each table said is in columns_judged and needs)."""
    if not summary["tables"]:
        if not summary["columns"]:
            return _none_held(summary)
        could_not = any(run["failed"] for run in summary["runs"])
        return f"{COULD_NOT_LOOK if could_not else NOT_LOOKED}: {len(summary['columns'])} columns are held and no table was assembled from them"
    return f"{NOT_LOOKED}: {len(summary['tables'])} tables were assembled, none of the number of columns the task statement asks for"


def _none_held(summary):
    """Why no column is held, in one word, the same however many goes it took: answers or asks refused (each, with
    what was said, is under needs), or the run ended first."""
    if summary["refused"] or summary["service_refused"]:
        return f"{COULD_NOT_LOOK}: no column was added; the answers or asks of this Episode's model were refused, each with what was said under needs"
    return f"{NOT_LOOKED}: the run ended before a column was added"


def _handed_in(summary):
    """What the answer file holds at the end, when that counts less than the best table: no table handed in, or the
    last table written to it one that counts less than the best. When code could not read which file is the answer,
    each file a table was written to is said."""
    written = [h for h in summary["hand_ins"] if h["written"] is not None]
    answer = summary["answer_file"]
    files = [answer] if answer is not None else list(dict.fromkeys(h["file"] for h in written)) or [None]
    tables, best = summary["tables"], summary["best"]
    needs = []
    for file in files:
        last = next((h for h in reversed(written) if file is not None and same_file(h["file"], file)), None)
        named = file if file is not None else "the answer file"
        if last is None:
            others = [h["file"] for h in written if file is not None and not same_file(h["file"], file)]
            needs.append({"what": f"handing in a table as {named}", "why": f"{NOT_LOOKED}: no table was written to {named}" + (f"; tables were written to {', '.join(dict.fromkeys(others))}" if others else "")})
        elif best is not None and worth(tables[last["table"] - 1]) < worth(tables[best]):
            needs.append({"what": f"handing in the best table, table {best + 1}, as {named}",
                          "why": f"{NOT_LOOKED}: {named} holds table {last['table']}, the last written to it, which counts {worth(tables[last['table'] - 1]):.2f}; the best, table {best + 1}, counts {worth(tables[best]):.2f}"})
    return needs
