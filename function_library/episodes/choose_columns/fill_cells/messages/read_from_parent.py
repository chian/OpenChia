ACCEPTS = {
    "task": "the task statement the table is made for, as the parent holds it: what it asks, and how the table is handed in",
    "caption": "the caption of the table the columns are for",
    "columns": (
        'the columns to fill, each {"name", "asks"}, with whatever else the parent gave of a column kept as it came. '
        'With "cells", when the parent holds cells of the column already ([{"paper_id", "value", "category", "facts": [{"fact", '
        '"words", "found"}], "source_found"}]): a cell held as filled ("source_found" true: a fact of it rests on '
        'words found in its paper) is kept as it is, and only the others are filled. With "part_of", when the column '
        'is a part of a column the parent holds: that column\'s {"number", "name", "asks", "cells"}'
    ),
    "papers": 'the papers, each {"paper_id", "title", "abstract"}',
    "aspects": (
        'optional: what the parent\'s explorations found in the papers, each {"aspect", "papers": [{"paper_id", "quote", "has", '
        '"words_found"}]}; a quote held as found is that paper\'s own words, and a fact may rest on it'
    ),
    "purpose": "optional: what the table is for, as the parent's model said it, one text",
    "scoring": (
        'optional: the scoring the parent has in use: {"number": its number, "column_checks": [yes-or-no questions, '
        'each asked of every column, paper by paper], "table_checks": [yes-or-no questions asked of a whole table]}; '
        "the column checks are answered of each column given, and nothing is checked when none is given"
    ),
}
REQUIRED = ("task", "caption", "columns", "papers")


def _checks(scoring, kind):
    """Whether a scoring holds, under ``kind``, a list of checks, each a text; the list may hold none."""
    checks = scoring.get(kind) if isinstance(scoring, dict) else None
    return isinstance(checks, list) and all(isinstance(check, str) and check.strip() for check in checks)


def _cells(given, ids):
    """The cells of one column as the parent gave them, those in the form a cell has and of a paper given: each
    {"paper_id", "value", "category", "facts", "no_facts", "source_found"}, a fact being {"fact", "words", "found"}
    with whatever else came with it; a cell given with no category has an empty one."""
    return [{"paper_id": str(cell["paper_id"]), "value": cell["value"], "category": cell["category"].strip() if isinstance(cell.get("category"), str) else "", "facts": [{**fact, "found": fact.get("found") is True} for fact in cell["facts"]],
             "no_facts": cell.get("no_facts"), "source_found": cell.get("source_found") is True}
            for cell in given if isinstance(cell, dict) and isinstance(cell.get("value"), str) and str(cell.get("paper_id")) in ids
            and isinstance(cell.get("facts"), list) and all(isinstance(fact, dict) and isinstance(fact.get("fact"), str) and isinstance(fact.get("words"), str) for fact in cell["facts"])
            ] if isinstance(given, list) else []


def read_from_parent(message):
    # A piece ACCEPTS does not name is what the parent has learned, under a name of its own: kept as it came, under
    # "passed", and shown. A scoring that is not a list of checks of each kind cannot be answered: it is kept as it
    # came, under "scoring_not_read", and shown, and nothing is checked.
    given = message["given"]
    scoring = given.get("scoring")
    read = scoring is not None and _checks(scoring, "column_checks") and _checks(scoring, "table_checks")
    ids = [str(paper["paper_id"]) for paper in given["papers"]]
    columns = given["columns"]
    return {"settle": message["settle"], "for": message["for"], **{piece: given[piece] for piece in REQUIRED},
            # The cells the parent holds already, by column: a filled one is kept; the others are still to fill.
            "held": [{**cell, "column": column["name"]} for column in columns for cell in _cells(column.get("cells"), ids)],
            # A column that is a part of a held column: that column's cells, whose found words are the paper's own.
            "parents": {column["name"]: {**column["part_of"], "cells": _cells(column["part_of"].get("cells"), ids)}
                        for column in columns if isinstance(column.get("part_of"), dict)},
            "aspects": given.get("aspects") or [], "purpose": given.get("purpose"), "scoring": scoring if read else None,
            "scoring_not_read": None if read or scoring is None else scoring,
            "passed": {piece: value for piece, value in given.items() if piece not in ACCEPTS}}
