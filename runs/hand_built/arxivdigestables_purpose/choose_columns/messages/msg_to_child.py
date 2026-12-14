NO_CAPTION = "code found no caption line ('following caption:') in the task statement"


def _learned(summary):
    """What the root has learned that every child is given: what a table with this caption is for, as its model last
    said it, and the aspects the explorations found, together, each paper's words with whether they were found."""
    learned = {}
    if summary["purpose"] is not None:
        learned["purpose"] = summary["purpose"]
    if summary["aspects"]:
        learned["aspects"] = [{"aspect": a["aspect"], "papers": a["papers"]} for a in summary["aspects"]]
    return learned


def _cells(column):
    """A held column's cells as a filling is given them: one for each paper it has an entry for."""
    return [{"paper_id": paper, **cell} for paper, cell in column["cells"].items()]


def _part_of(summary, number):
    """The held column a column is a part of, as a filling is given it: its number, name, what it asks, its cells."""
    if not isinstance(number, int) or isinstance(number, bool) or not 1 <= number <= len(summary["columns"]):
        return {}
    parent = summary["columns"][number - 1]
    return {"part_of": {"number": parent["number"], "name": parent["name"], "asks": parent["asks"], "cells": _cells(parent)}}


def _to_fill(summary, request):
    """The columns of a filling. New columns: each as the model gave it, with the column it is a part of when it
    names one. Held columns filled again: each as it was given, with the cells held of it, the filled ones to keep."""
    if "numbers" in request:
        held = [summary["columns"][number - 1] for number in request["numbers"]]
        return [{**column["given"], "cells": _cells(column), **_part_of(summary, column["parent"])} for column in held]
    return [{**column, **_part_of(summary, column.get("parent"))} for column in request["columns"]]


def msg_to_child(child, summary, request):
    """To fill_cells: the columns to fill (new ones, or held ones whose cells are not all filled, with the cells
    held), the task statement, the caption, the papers, what the table is for and the scoring in use when there is
    one, and the aspects held; never the tables assembled. To find_aspects: the task statement, the caption, the
    papers, what the root wants explored when it said, what a table with this caption is for when it was said, and
    the aspects held already, as "known"."""
    caption = summary["caption"] if summary["caption"] is not None else NO_CAPTION
    learned = _learned(summary)
    if child == "find_aspects":
        return {
            "settle": "the aspects on which these papers can be set side by side, found in their full text, each with each paper's own words on it",
            "for": "choosing the columns of a comparison table of these papers, for the table's caption, with what the papers themselves say in view",
            "asked": ["aspects"],
            "given": {"task": summary["request"], "caption": caption, "papers": summary["papers"],
                      **({"purpose": learned["purpose"]} if "purpose" in learned else {}),
                      **({"explore": request["what"]} if request.get("what") else {}),
                      **({"known": learned["aspects"]} if "aspects" in learned else {})},
        }
    scoring = summary["scoring"]
    again = "numbers" in request
    return {
        "settle": ("the cells of these held columns that are not filled yet, searched for again, every cell already filled kept as it is; and how each column then does on the column checks"
                   if again else "what each paper says on each of these new columns, every cell filled once from the paper's own text; and how each column does on the column checks"),
        "for": "holding these columns among the working columns, each with its cells and its answers to the column checks, to put tables together from",
        "asked": ["columns", "printed"],
        "given": {"task": summary["request"], "caption": caption, "columns": _to_fill(summary, request), "papers": summary["papers"],
                  **({"scoring": {"number": scoring["number"], "column_checks": scoring["column_checks"], "table_checks": scoring["table_checks"]}} if scoring is not None else {}),
                  **learned},
    }
