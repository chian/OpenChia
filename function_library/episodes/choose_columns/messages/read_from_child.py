TAKEN = {"fill_cells": ("columns", "pages"), "find_aspects": ("aspects",)}


def read_from_child(child, report, summary, goes):
    """What the child found, as it found it (each column with its cells and its answers to the column checks, and
    the text of the pages it read of each paper; or the aspects); what it could not settle and what it could not do, in
    its words."""
    found = report["found"]
    taken = {piece: found[piece] for piece in TAKEN[child] if piece in found}
    if report["not_settled"]:
        taken["not_settled"] = report["not_settled"]
    if report["needs"]:
        taken["needs"] = report["needs"]
    return taken
