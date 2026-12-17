import re

from ..credit import counts


def step_said(step):
    """A step as it is said wherever it is named: a search by its query, a read by its address and the character it
    starts at, each with the number it was asked with when one was given."""
    asked = step["asked"]
    if step["step"] == "search":
        return f'search "{asked["query"]}"' + (f" ({asked['results']} results asked)" if "results" in asked else "")
    return (f"read {asked['url']} from character {asked.get('first_character', 0)}"
            + (f" ({asked['characters']} characters asked)" if "characters" in asked else ""))


def with_part(read, first, end, text):
    """The stretches of one page's text read so far, each {"first", "end", "text"}, in order, with one more part of
    the page: parts that touch or overlap are one stretch, so words that run past the end of one part into the next
    stand whole in it."""
    stretches = []
    for part in sorted([*read, {"first": first, "end": end, "text": text}], key=lambda p: p["first"]):
        last = stretches[-1] if stretches else None
        if last is not None and part["first"] <= last["end"]:
            last["text"] += part["text"][max(0, last["end"] - part["first"]):]
            last["end"] = max(last["end"], part["end"])
        else:
            stretches.append(dict(part))
    return stretches


# How many words of a paper's abstract must stand together in a page for the page to hold that abstract: enough that
# another paper that only cites this one does not hold them.
ABSTRACT_RUN = 8


def _bare_words(text):
    """The words of a text, case and every mark between them set aside, so a title reads the same however a page sets it."""
    return re.findall(r"\w+", text.casefold())


def papers_of_page(page, papers):
    """The given papers a page holds the text of, as far as it was read: those whose title stands in it and, when
    their abstract is given, so does a run of its words; a paper that only cites one holds its title and not its
    abstract. A page of one given paper is that paper's; one of none or of several cannot be told."""
    read = " ".join([page["title"], *(part["text"] for part in page["read"])])
    held = f" {' '.join(_bare_words(read))} "
    of = []
    for paper in papers:
        title, abstract = _bare_words(paper["title"]), _bare_words(paper["abstract"])
        runs = [abstract[at:at + ABSTRACT_RUN] for at in range(max(1, len(abstract) - ABSTRACT_RUN + 1))] if abstract else []
        if title and f" {' '.join(title)} " in held and (not runs or any(f" {' '.join(run)} " in held for run in runs)):
            of.append(paper["paper_id"])
    return of


def pages_read(steps, papers):
    """Every page read, by its address, with its title, how many characters it has, the stretches of its text read so
    far, and the given papers it holds the text of (``papers_of_page``)."""
    pages = {}
    for step in steps:
        came = step["returned"]
        if step["step"] == "read" and not came.get("error") and came["text"]:
            page = pages.setdefault(step["asked"]["url"], {"title": came["title"], "read": []})
            page["characters"] = came["characters_in_page"]
            page["read"] = with_part(page["read"], came["first_character"], came["end_character"], came["text"])
    return {url: {**page, "of_papers": papers_of_page(page, papers)} for url, page in pages.items()}


def text_of_papers(pages, papers):
    """What was read of each paper: the stretches of the pages that hold its text and no other given paper's."""
    texts = {paper["paper_id"]: [] for paper in papers}
    for page in pages.values():
        if len(page["of_papers"]) == 1:
            texts[page["of_papers"][0]] += [part["text"] for part in page["read"]]
    return texts


def norm(text):
    """Words as they are compared: their letters and digits, in order. Pages set one text in many ways (marks of
    emphasis, a line's hyphen, spacing, capitals), and none of that makes a paper's own words another text."""
    return "".join(c for c in text.casefold() if c.isalnum())


def category_key(text):
    """A cell's category as categories are compared: case and runs of spacing set aside."""
    return " ".join(text.casefold().split())


def _entries(cells, name, papers):
    """One column as a column check reads it, beside its name and what it asks: every paper's entry with the words
    of its facts that were found, in the papers' order. Two columns of these equal are the same column to a check."""
    return tuple((paper["paper_id"], cells[(paper["paper_id"], name)]["value"], tuple(fact["words"] for fact in cells[(paper["paper_id"], name)]["facts"] if fact["found"]))
                 for paper in papers if (paper["paper_id"], name) in cells)


def _stands(given, cells, answers):
    """Where the run stands: of the cells that were to fill when it began, the share filled now; and, when a scoring
    was given, the share of the columns whose checks are answered of the column as it stands (None when none was)."""
    papers, columns = given["papers"], given["columns"]
    began = {(cell["paper_id"], cell["column"]) for cell in given["held"] if cell["source_found"]}
    wanted = [(paper["paper_id"], column["name"]) for paper in papers for column in columns if (paper["paper_id"], column["name"]) not in began]
    filled = sum(1 for pair in wanted if cells.get(pair, {}).get("source_found")) / len(wanted) if wanted else 0.0
    if given["scoring"] is None or not given["scoring"]["column_checks"]:
        return filled, None
    answered = sum(1 for column in columns if (column["name"], _entries(cells, column["name"], papers)) in answers)
    return filled, answered / len(columns) if columns else 0.0


def internal_summary(given, outcomes):
    """Every search and read made, each with how it came out; every page read, with the stretches of its text read so far and the given papers it holds the text of; what was read of each paper; the cells as
    they stand, by paper and column, each with its entry and the facts the entry states, every fact with the words
    given for it and whether code found them: a cell the parent held filled, or that a fill of this run filled (a
    fact of it rests on words found), is kept as it is from then on, and any other holds the entry last given for it;
    the pairs of paper and column still to fill;
    each column with how many of its cells are filled and, when its column checks are answered of it as it stands,
    the answers, check by check and paper by paper (the first answers given of a column as it stood stand; a column
    whose entries changed is not answered); the entries the last fill gave for cells filled already, set aside; every ask
    of the checks that came to nothing, with what was said; where the run stands and the most it has stood at,
    which the credit reads; every answer of the model that was refused and every ask the model service refused, with
    what it said; and, when a view could not be shown at once, the size a part of that view is brought under and how
    far it has been read in turn, with the notes made on it."""
    steps, set_aside = [], []
    refused, service_refused, failures = [], [], []
    papers, columns, scoring = given["papers"], given["columns"], given["scoring"]
    cells = {(cell["paper_id"], cell["column"]): cell for cell in given["held"]}
    answers = {}  # the answers to the column checks, by the column they were given of (its name and entries)
    established = 0.0
    limit, reading = None, {"at": 0, "notes": []}
    for outcome in outcomes:
        if outcome.get("rejected"):
            refused.append(outcome["rejected"])
        if outcome.get("service_refused"):
            service_refused.append(outcome["service_refused"])
        if "part_refused" in outcome:
            # The part the service refused: the next part of this view is brought under half of it.
            limit = outcome["part_refused"] // 2
        if "read" in outcome:
            reading = {"at": outcome["read"]["to"], "notes": [*reading["notes"], outcome["read"]["notes"]]}
        if "choice" in outcome:
            # A choice changes the view: the new view is read from its start, and whole again unless it is itself
            # refused.
            limit, reading = None, {"at": 0, "notes": []}
            set_aside = outcome.get("set_aside") or []
        steps += outcome.get("made") or []
        for cell in outcome.get("table") or []:
            # A filled cell is kept as it is: nothing filled is ever lost. Any other takes the entry last given.
            if not cells.get((cell["paper_id"], cell["column"]), {}).get("source_found"):
                cells[(cell["paper_id"], cell["column"])] = cell
        # What a check step brought is of each column as it stood then; the first answers of a column so stand.
        for name, given_answers in (outcome.get("column_answers") or {}).items():
            answers.setdefault((name, _entries(cells, name, papers)), given_answers)
        failures += [{**failure, "read": (failure["column"], _entries(cells, failure["column"], papers))} for failure in outcome.get("check_failed") or []]
        established = max(established, counts(*_stands(given, cells, answers)))
    by_column = []
    for column in columns:
        own = [cells[(paper["paper_id"], column["name"])] for paper in papers if (paper["paper_id"], column["name"]) in cells]
        by_column.append({"column": column["name"], "filled": sum(1 for cell in own if cell["source_found"]), "of": len(papers), "complete": len(own) == len(papers),
                          # The answers to the column checks of the column as it stands, check by check and paper by
                          # paper, each yes with the words given for it and whether code found them; None when not answered.
                          "by_check": answers.get((column["name"], _entries(cells, column["name"], papers)))})
    filled_share, answered_share = _stands(given, cells, answers)
    pages = pages_read(steps, papers)
    return {
        "settle": given["settle"], "for": given["for"], "task": given["task"], "caption": given["caption"], "columns": columns,
        "papers": papers, "parents": given["parents"], "aspects": given["aspects"], "purpose": given["purpose"], "scoring": scoring, "scoring_not_read": given["scoring_not_read"],
        "passed": given["passed"], "steps": steps, "pages": pages, "of_paper": text_of_papers(pages, papers),
        "cells": [cells[(paper["paper_id"], column["name"])] for paper in papers for column in columns if (paper["paper_id"], column["name"]) in cells],
        "to_fill": [[paper["paper_id"], column["name"]] for paper in papers for column in columns
                    if not cells.get((paper["paper_id"], column["name"]), {}).get("source_found")],
        "by_column": by_column, "set_aside": set_aside,
        "check_failed": [{key: value for key, value in failure.items() if key != "read"}
                         | {"still_not_answered": failure["read"] not in answers,
                            "of_the_column_as_it_stands": failure["read"] == (failure["column"], _entries(cells, failure["column"], papers))}
                         for failure in failures],
        "filled_share": filled_share, "answered_share": answered_share, "established": established,
        "refused": refused, "service_refused": service_refused, "limit": limit, "reading": reading,
        "rejected": outcomes[-1].get("rejected") if outcomes else None,
        "last_service_refusal": outcomes[-1].get("service_refused") if outcomes else None,
    }
