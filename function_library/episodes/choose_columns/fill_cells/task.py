import asyncio
import json

from function_library.model_asking.model_asking import RefusedByFirewall, Rejection, RequestRefused, form_and_check
from function_library.outcome_words.outcome_words import COULD_NOT_LOOK, NOT_LOOKED, NOTHING_THERE
from function_library.web_reading.web_reading import PAGE_AT_ONCE, RESULTS_AT_ONCE

from .credit import CHECKED, FILLED, credit
from .messages.internal_summary import category_key, norm, step_said

INSTRUCTIONS = (
    "You fill columns of a comparison table of some papers: for each paper and each column given, the paper's entry "
    "on that column, as a cell of a printed comparison table reads, and the distinct facts that entry states, each "
    "with the paper's own words that show it. What the table is for and the checks a table is scored by are shown "
    "when your parent passed them: they steer how an entry is written. How your parent scores a table it puts "
    "together from columns, so that you know what a cell is for: the score is how much each column establishes from "
    "the papers times how well it sorts them into groups by their cells' categories, and it has no most. A cell counts by the distinct facts its entry states that the paper's own words "
    "show: a first fact counts 1, and each further fact adds less than the one before, without end (log2 of 1 + the "
    "facts). The same words of a paper count once in a table, however many facts or columns rest on them. And a cell "
    "counts by the share of the column checks that are shown for its entry: an entry that meets half the checks "
    "counts half. A cell is filled when at least one of its facts rests on words found in its paper. A filled cell "
    "is kept as it is from then on, its entry and every fact given with it, whether your parent held it filled "
    "already or a fill of this run filled it: nothing filled is lost, and only the cells still to fill are filled; "
    "so give with an entry every fact it states. Each go you choose one step. "
    "The papers' text is reached through the web, by two steps. search: \"searches\", every search to make now, each "
    "{\"query\"}, sent to a web search service, which brings back the pages it found, best first, each with its title, "
    f"its address and a short description, and no page's text: \"results\" of them when you give it ({RESULTS_AT_ONCE} when you "
    "leave it out). read: \"pages\", every page to read now, each {\"url\"}, the address of a page on the public web, "
    f"which brings its text: \"characters\" characters of it when you give it ({PAGE_AT_ONCE} when you leave it out), "
    "from \"first_character\", counted from 0 (the start when you leave it out); a long page is read in parts, the next "
    "starting where the last ended. Every page read is shown with the text read of it. A cell rests only on pages of "
    "its one paper: code takes a page to be of a paper when the paper's title and words of its abstract stand in what "
    "was read of it, so read a page from its start first; a page that holds the text of none of the papers, or of more "
    f"than one, can carry no cell. A step that failed is marked {COULD_NOT_LOOK}: it shows nothing of what a paper says, "
    f"so a cell that waited on it is {COULD_NOT_LOOK}, never {NOTHING_THERE}. "
    "fill: one cell for every paper and column still to fill, which are listed: the entry, as \"value\", "
    "the paper's own entry with what is particular to it; as \"category\", a few words naming the category the paper "
    "falls into on that column, written in exactly the same words for every paper that falls into the same category "
    "and in different words for papers that differ on the column (the categories already in use on each column are "
    "shown, so use their words again for a paper that falls into one of them); and, as \"facts\", each distinct fact "
    "the entry states, with, as \"words\", the words of that paper that show "
    "it: one passage for a fact, copied exactly, nothing left out of it and nothing joined to it, from the paper's "
    "title or abstract, from a page read of that paper, or from the words your parent's aspects hold as found for it (and, for a column that is a part of a column "
    "your parent holds, from that column's found words for the paper, which are shown). Code looks for each fact's "
    "words in that paper's own text: a fact whose words are not found there, or stand in another paper's text too, "
    "is kept and shown and does not count. A cell gives both a category and an entry because the column should sort "
    "the papers into groups, while the entry keeps what is particular to each paper. Where the entry states no fact the paper's words show, give your best "
    "entry, no facts, a category or an empty one, and as \"no_facts\" one word for why: "
    f"{NOTHING_THERE} when that paper's text was searched for the column and says nothing on it, "
    f"{NOT_LOOKED} when it was not searched for it, {COULD_NOT_LOOK} when the search for it failed. An entry given "
    "for a cell that is filled already is set aside and shown, and the filled cell stays. "
    "check: every column check of the scoring shown is asked of each column as it stands, by an ask of its own, "
    "paper by paper: the ask is shown the column (its name, what it asks), the checks, and for each paper whose cell "
    "is filled its entry, the facts it states with the words each rests on, and the pages this run read of that paper; it answers each check for each paper yes or no, and a yes is shown, not said: it carries "
    "the paper's own words that show the check holds for that paper's entry, and it counts as shown only when code "
    "finds those words in what the ask showed of that paper. A yes whose words are not found, or that gives none, is "
    "kept and counts as not shown, and so does a paper whose cell is not filled. An ask that came to nothing is not "
    "a no: what was said is shown, and a later check asks again for what is still not answered. Answers given stand "
    "for the column as it stood then; a column whose entries have changed since is asked again by a later check. The "
    "table checks are not answered in this run: your parent has them answered when it puts a table together. When no "
    "column check is shown there is nothing to check. "
    f"What counts in this run, from 0 to 1: {FILLED} times the share that is filled of the cells that were to fill "
    f"when the run began, plus {CHECKED} times the share of the columns whose checks are answered of the column as "
    "it stands; when no column check is shown, the share filled alone. What the answers are does not change this: "
    "what counts is that each column's answers are in hand. A search or a read counts through the cells it lets you fill. What counts is the best so far and never falls. An answer is one JSON object: "
    '{"choice": "search", "searches": [{"query": "<words>"}, ...]}, or {"choice": "read", "pages": [{"url": "<address>"}, ...]}, or {"choice": "fill", "cells": '
    '[{"paper_id": "<id>", "column": "<column name as given>", "value": "<the paper\'s entry on the column>", '
    '"category": "<the category the paper falls into on the column, in the same words as for every paper in it>", "facts": '
    '[{"fact": "<one thing the entry states>", "words": "<the paper\'s own words that show it, copied exactly>"}, '
    '{"fact": "<another thing the entry states>", "words": "<the paper\'s own words that show it, copied exactly>"}]}, '
    '{"paper_id": "<id>", "column": "<column name as given>", "value": "<your best entry>", "category": "", "facts": [], "no_facts": '
    f'"<{NOTHING_THERE}, {NOT_LOOKED} or {COULD_NOT_LOOK}>"}}, ...]}} with one cell for each paper and column still '
    'to fill and as many facts in a cell as its entry states, or {"choice": "check"}.'
)

ANSWERS_COLUMN = "answers the column checks of one column"
YES, NO = "yes", "no"
NO_WORDS = (NOTHING_THERE, NOT_LOOKED, COULD_NOT_LOOK)

COLUMN_INSTRUCTIONS = (
    "You are shown one column of a comparison table of some papers: its name and what it asks of every paper; "
    "numbered, the column checks, each a yes-or-no question; and, for each paper, its entry in the column, the facts "
    "the entry states with the paper's own words each rests on, and the pages read of that paper for this column. Answer each check "
    "for each paper's entry, yes or no. A yes is shown, not said: give with it the paper's own words, copied exactly "
    "from what is shown of that paper, that show the check holds for that paper's entry. Code looks for those words "
    "in what is shown of that paper: a yes whose words are not found there, or that gives none, is kept and counts "
    "as not shown. No tool is called here: the answer is only one JSON object, "
    '{"answers": [{"check": 1, "paper_id": "<id>", "answer": "yes", "words": "<that paper\'s own words, copied '
    'exactly>"}, {"check": 1, "paper_id": "<id>", "answer": "no"}, ...]}, one entry for every check and every paper '
    "shown."
)

IN_TURN = (
    "The model service refused the view shown at once, so it is shown in parts, in turn, one part each go, none left out. "
    'While more of it follows, read the part shown and give only {"notes": "<what in this part bears on your next '
    'choice, in your words, with the words of a paper you may rest a cell on copied exactly>"}; your notes on the '
    "parts before are shown with each part. With its last part you choose, as above."
)

# What the parent gives of a column beside what its model gave: shown in lines of their own, not as "also given".
OWN_PIECES = ("name", "asks", "cells", "part_of", "parent")
# One cell of a fill, one fact of a cell, and one answer to a column check, each as its form gives it and its check
# holds it. Each is a plain object: no choice is put inside an item of a list.
CELL = {"requires": {"paper_id": "text", "column": "text", "value": "text", "category": "text", "facts": "list"}, "may": {"no_facts": list(NO_WORDS)}}
FACT = {"requires": {"fact": "text", "words": "text"}}
# One search and one page to read, each with the pieces the model gives for it, which are the arguments of the
# library function the step calls.
QUERY = {"requires": {"query": "text"}, "may": {"results": "whole number"}}
PAGE = {"requires": {"url": "text"}, "may": {"characters": "whole number", "first_character": "whole number"}}
CALLS = {"search": "search_web", "read": "read_page"}
# An answer to a column check is one plain object, its yes or no a piece like the others: asked live, the model
# service took the form that made yes and no the branches of a choice inside each item, and the model wrote the
# key of that choice wrong in every item ("answer yes"), so no answer could be used.
SHOWN = {"requires": {"check": "whole number", "paper_id": "text", "answer": [YES, NO]}, "may": {"words": "text"}}


def _papers(summary):
    return "\n".join(f"- Paper {p['paper_id']}: {p['title']}\n  {p['abstract']}" for p in summary["papers"])


def _texts(summary):
    """Each paper's own text: its title, abstract, the pages this run read of it, the words your parent holds as found for it, and, for a column that is a part of a column the parent holds, the words of that column's facts that were found for the paper."""
    texts = {p["paper_id"]: [p["title"], p["abstract"]] for p in summary["papers"]}
    for pid, strings in summary["of_paper"].items():
        texts[pid] += strings
    for aspect in summary["aspects"]:
        for entry in aspect["papers"]:
            if entry["words_found"] and entry["paper_id"] in texts:
                texts[entry["paper_id"]].append(entry["quote"])
    for parent in summary["parents"].values():
        for cell in parent["cells"]:
            texts[cell["paper_id"]] += [fact["words"] for fact in cell["facts"] if fact["found"]]
    return {pid: norm(" ".join(strings)) for pid, strings in texts.items()}


def _cells_right(summary, answer, fact_right):
    """A fill as it is taken: one cell for every paper and column still to fill, each with its entry, the category
    its paper falls into on the column (which a cell that gives no fact may leave empty) and the facts the entry
    states, every fact held to the description its form is made from (``FACT``) and marked with whether
    its words are the paper's own: found in that paper's own text and in no other paper's (words every paper's text
    holds say nothing of this paper). A cell with at least one such fact is filled. A cell that gives no fact says
    why, in one of the outcome words. An entry given for a cell that is filled already is set aside, kept as it was
    given: the filled cell stays. Whatever else was given with a cell or a fact is kept with it."""
    known = {(p["paper_id"], c["name"]) for p in summary["papers"] for c in summary["columns"]}
    to_fill = {tuple(pair) for pair in summary["to_fill"]}
    texts = _texts(summary)
    cells, set_aside = {}, []
    for cell in answer["cells"]:
        key = (str(cell.get("paper_id", "")).replace("Paper ", "").strip(), str(cell.get("column", "")).strip()) if isinstance(cell, dict) else None
        if key not in known or key in cells:
            raise Rejection("malformed_part", "cells", f"each cell is one of the papers and columns given, once; this one is not: {json.dumps(cell, ensure_ascii=False)}")
        if key not in to_fill:
            set_aside.append(cell)
            continue
        value = _given(cell.get("value"))
        if not value:
            raise Rejection("missing_part", "cells", f'each cell gives "value", your best entry; this one gives none: {json.dumps(cell, ensure_ascii=False)}')
        if not isinstance(cell.get("facts"), list):
            raise Rejection("missing_part", "cells", f'each cell gives "facts", a list of the facts its entry states (an empty list when it states none the paper\'s words show); this one does not: {json.dumps(cell, ensure_ascii=False)}')
        facts = []
        for given in cell["facts"]:
            try:
                read = fact_right(given)
            except Rejection as refused:
                raise Rejection("malformed_part", "cells", 'each fact is {"fact": <one thing the entry states>, "words": <the paper\'s own words that show it, copied exactly>}; '
                                f"this one is not ({refused.detail}): {json.dumps(given, ensure_ascii=False)}")
            words = norm(read["words"])
            found = bool(words) and words in texts[key[0]] and not any(words in text for pid, text in texts.items() if pid != key[0])
            facts.append({**given, "fact": read["fact"], "words": read["words"], "found": found})
        if not facts and cell.get("no_facts") not in NO_WORDS:
            raise Rejection("missing_part", "cells", f'a cell that gives no fact says why under "no_facts": {NOTHING_THERE}, {NOT_LOOKED} or {COULD_NOT_LOOK}; this one does not: {json.dumps(cell, ensure_ascii=False)}')
        category = _given(cell.get("category"))
        if facts and not category:
            raise Rejection("missing_part", "cells", f'a cell that gives facts gives "category", a few words naming the category its paper falls into on the column; this one gives none: {json.dumps(cell, ensure_ascii=False)}')
        cells[key] = {**cell, "paper_id": key[0], "column": key[1], "value": value, "category": category, "facts": facts, "no_facts": None if facts else cell["no_facts"],
                      "source_found": any(fact["found"] for fact in facts)}
    missing = to_fill - set(cells)
    if missing:
        raise Rejection("missing_part", "cells", "one cell is wanted for each paper and column still to fill; missing: " + "; ".join(f"Paper {p} / {c}" for p, c in sorted(missing)))
    answer["cells"] = [cells[(p["paper_id"], c["name"])] for p in summary["papers"] for c in summary["columns"] if (p["paper_id"], c["name"]) in cells]
    answer["set_aside"] = set_aside
    return answer


def _given(piece):
    """A piece of a cell as text, or "" when it was left out or given as null: null is no value, never the word None."""
    return "" if piece is None else str(piece).strip()


def _each_right(answer, piece, right):
    """The searches, or the pages to read, as they are taken: at least one, each held to the description its form is
    made from (``QUERY``, ``PAGE``)."""
    if not answer[piece]:
        raise Rejection("malformed_part", piece, f'"{piece}" holds at least one')
    taken = []
    for given in answer[piece]:
        try:
            taken.append(right(given))
        except Rejection as refused:
            raise Rejection("malformed_part", piece, f'this one of "{piece}" cannot be made ({refused.detail}): {json.dumps(given, ensure_ascii=False)}')
    answer[piece] = taken
    return answer


def _checks(summary):
    """The column checks this run has answered: those of the scoring the parent has in use; none when it passed no
    scoring, or one that holds no column check."""
    return summary["scoring"]["column_checks"] if summary["scoring"] is not None else []


def _choice_form(summary):
    """The form of a choice of step and its check, made together from one description; a cell and a fact each from
    a description of its own (``CELL``, ``FACT``), which the form gives as the items of their lists and the check
    holds every one to; a search and a page each from its own (``QUERY``, ``PAGE``)."""
    fact_form, fact_right = form_and_check(FACT)
    query_form, query_right = form_and_check(QUERY)
    page_form, page_right = form_and_check(PAGE)

    def check(answer):
        if answer["choice"] == "search":
            return _each_right(answer, "searches", query_right)
        if answer["choice"] == "read":
            return _each_right(answer, "pages", page_right)
        if answer["choice"] == "fill":
            return _cells_right(summary, answer, fact_right)
        if answer["choice"] == "check" and not _checks(summary):
            raise Rejection("malformed_part", "choice", "check is a step when a column check is shown; your parent passed none that code could read, so there is nothing to check")
        return answer

    form, admit = form_and_check({"choices": {"search": {"requires": {"searches": "list"}}, "read": {"requires": {"pages": "list"}}, "fill": {"requires": {"cells": "list"}}, "check": {}}}, then=check)
    cell_form, _ = form_and_check(CELL)
    cell_form["properties"]["facts"]["items"] = fact_form
    for branch in form["anyOf"]:
        if "searches" in branch["properties"]:
            branch["properties"]["searches"]["items"] = query_form
        if "pages" in branch["properties"]:
            branch["properties"]["pages"]["items"] = page_form
        if "cells" in branch["properties"]:
            branch["properties"]["cells"]["items"] = cell_form
    return form, admit


def _written(value):
    """A value as it is shown: text as it stands, anything else as JSON."""
    return value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)


def _also(column):
    """Whatever the parent's model gave of a column beside its name and what it asks, as it came."""
    also = {piece: value for piece, value in column.items() if piece not in OWN_PIECES}
    return f" (also given with it: {json.dumps(also, ensure_ascii=False)})" if also else ""


def _numbered(checks):
    return [f"{number}. {check}" for number, check in enumerate(checks, start=1)]


def _column_lines(summary):
    """Each column to fill: its name, what it asks, and, when it is a part of a column the parent holds, that column
    with its entries and the facts each states with the words it rests on."""
    said = []
    for column in summary["columns"]:
        said.append(f"- {column['name']}: {column['asks']}{_also(column)}")
        parent = summary["parents"].get(column["name"])
        if parent:
            said.append(f"  It is a part of column {_written(parent.get('number'))}, \"{_written(parent.get('name'))}\" ({_written(parent.get('asks'))}), which your parent holds. That column's entries:")
            for cell in parent["cells"]:
                said.append(f"    Paper {cell['paper_id']}: {cell['value']}")
                said += [f"      {json.dumps(fact['fact'], ensure_ascii=False)} rests on {json.dumps(fact['words'], ensure_ascii=False)}: "
                         + ("found in that paper's own text: a fact of this column may rest on these words, and it then counts nothing beside that column, which holds them already"
                            if fact["found"] else "these words were not found in that paper's own text") for fact in cell["facts"]]
    return said


def _fact_lines(cell, pad):
    """Each fact of a cell: the fact, the words given for it, quoted and alone, and whether code found them."""
    return [f"{pad}{json.dumps(fact['fact'], ensure_ascii=False)} rests on {json.dumps(fact['words'], ensure_ascii=False)}: "
            + ("found" if fact["found"] else "NOT FOUND in this paper's own text, or in another paper's too: it does not count") for fact in cell["facts"]]


def _cell_lines(summary):
    """Each cell as it stands: its entry; whether it is filled (it holds a fact whose words were found in that
    paper's own text) and what follows from that; and each fact with its words, quoted, and whether they were found.
    A cell with no entry yet is said so."""
    held = {(cell["paper_id"], cell["column"]): cell for cell in summary["cells"]}
    said = []
    for paper in summary["papers"]:
        for column in summary["columns"]:
            cell = held.get((paper["paper_id"], column["name"]))
            if cell is None:
                said.append(f"- Paper {paper['paper_id']} / {column['name']}: no entry yet; still to fill")
                continue
            said.append(f"- Paper {cell['paper_id']} / {cell['column']}: {cell['value']}"
                        + (f" (category: {json.dumps(cell['category'], ensure_ascii=False)})" if cell["source_found"] and cell.get("category") else "") + "\n  "
                        + ("filled: it is kept as it is, with these facts:" if cell["source_found"] else
                           "still to fill: no fact of it rests on words found in this paper's own text (its title, its abstract or a page read of it) and in no other paper's"
                           + (f"; it gave no fact: {cell['no_facts']}" if not cell["facts"] else "; its facts:")))
            said += _fact_lines(cell, "    ")
    return said


def _category_lines(summary):
    """For each column, the categories in use so far, from its filled cells, each in the words first given for it
    with the papers in it, so a later fill names the same category in the same words."""
    said = []
    for column in summary["columns"]:
        groups = {}
        for cell in summary["cells"]:
            if cell["column"] == column["name"] and cell["source_found"] and cell.get("category"):
                groups.setdefault(category_key(cell["category"]), [cell["category"], []])[1].append(cell["paper_id"])
        said.append(f"- Column {column['name']}: " + ("; ".join(f"{json.dumps(words, ensure_ascii=False)} (Paper{'s' if len(papers) > 1 else ''} {', '.join(papers)})"
                                                                for words, papers in groups.values()) if groups else "no category in use yet"))
    return said


def _shown_lines(by_check, pad):
    """How far each column check is shown for one column: for each check, the papers it is shown for, the papers a
    yes was said for and not shown (its words not found in what was shown of the paper, or none given), the papers
    answered no, and the papers whose cell is not filled."""
    said = []
    for number, check in enumerate(by_check, start=1):
        papers = check["papers"]
        parts = [f"shown for {sum(1 for p in papers if p['shown'])} of {len(papers)} papers"]
        shown = [p["paper_id"] for p in papers if p["shown"]]
        not_found = [f"{p['paper_id']} ({json.dumps(p['words'], ensure_ascii=False)})" for p in papers if p["answer"] == YES and not p["shown"] and p["words"]]
        no_words = [p["paper_id"] for p in papers if p["answer"] == YES and not p["shown"] and not p["words"]]
        parts += [f"shown by the paper's own words: Papers {', '.join(shown)}"] if shown else []
        parts += [f"yes said and NOT SHOWN, its words not being in what was shown of the paper: Papers {', '.join(not_found)}"] if not_found else []
        parts += [f"yes said with no words, so NOT SHOWN: Papers {', '.join(no_words)}"] if no_words else []
        parts += [f"no: Papers {', '.join(p['paper_id'] for p in papers if p['answer'] == NO)}"] if any(p["answer"] == NO for p in papers) else []
        parts += [f"cell not filled, so nothing to show: Papers {', '.join(p['paper_id'] for p in papers if p['answer'] is None)}"] if any(p["answer"] is None for p in papers) else []
        said.append(f"{pad}{number}. {check['check']}: " + "; ".join(parts) + ".")
    return said


def _counted_lines(summary):
    """What code counts of each column as it stands: the cells filled, and how far each column check is shown for
    it, when the checks are answered of it."""
    said = []
    for line in summary["by_column"]:
        said.append(f"- Column {line['column']}: {line['filled']} of {line['of']} cells are filled"
                    + ("; its column checks:" if line["by_check"] is not None else "; its column checks are not answered of it as it stands" if _checks(summary) else ""))
        said += _shown_lines(line["by_check"] or [], "  ")
    return said


def _web_lines(summary):
    """Every search with the pages it found; every read that failed or brought no text; and every page read, with the
    paper it is of and the text read of it."""
    if not summary["steps"]:
        return ["No search or read was made yet."]
    said = ["The searches and reads made:"]
    for step in summary["steps"]:
        came = step["returned"]
        if came.get("error"):
            said.append(f"- {step_said(step)}: {COULD_NOT_LOOK}: {came['error']}")
        elif step["step"] == "search":
            said.append(f"- {step_said(step)}: " + ("the pages it found, each as title | address | description:" if came["found"] else f"{NOTHING_THERE}: it found no page"))
            said += [f"  - {page['title']} | {page['url']} | {page['description']}" for page in came["found"]]
        else:
            said.append(f"- {step_said(step)}: " + (f"characters {came['first_character']} to {came['end_character']} of the page's {came['characters_in_page']}" if came["text"] else f"{NOTHING_THERE}: the page has no text there"))
    for url, page in summary["pages"].items():
        of = page["of_papers"]
        said.append(f"The page at {url}, titled \"{page['title']}\", {page['characters']} characters long, "
                    + (f"is taken as Paper {of[0]}'s" if len(of) == 1 else f"holds the text of Papers {', '.join(of)}, so no cell can rest on it" if of else
                       "holds, as far as it was read, the title and abstract of none of the papers given, so no cell can rest on it") + ". The text read of it:")
        for part in page["read"]:
            said += [f"[characters {part['first']} to {part['end']}]", part["text"]]
    return said


def shown(summary):
    said = [f"What is to be settled: {summary['settle']}", f"What it is for: {summary['for']}",
            "The task statement the table is made for:", summary["task"],
            f"The caption of the table: {summary['caption']}"]
    if summary["purpose"] is not None:
        said.append(f"What the table is for, as your parent says: {_written(summary['purpose'])}")
    scoring = summary["scoring"]
    if scoring is not None:
        said += [f"The scoring your parent has in use, scoring {_written(scoring.get('number'))}, written from what the table is for.",
                 "Its column checks, each asked of every column, paper by paper; the check step of this run has them answered of each column given:",
                 *(_numbered(scoring["column_checks"]) or ["(none is in use: there is nothing to check in this run)"]),
                 "Its table checks, asked of a whole table when your parent puts one together; they are not answered in this run:", *(_numbered(scoring["table_checks"]) or ["(none)"])]
    elif summary["scoring_not_read"] is not None:
        said.append("Your parent passed a scoring that code could not read as a list of column checks and a list of table checks, so there is nothing to check. "
                    f"It was: {_written(summary['scoring_not_read'])}")
    else:
        said.append("Your parent passed no scoring: there is nothing to check in this run.")
    if summary["aspects"]:
        said.append("What your parent's explorations found in the papers, each paper's words with whether code found them in it: " + _written(summary["aspects"]))
    said += ["The columns to fill:", *_column_lines(summary)]
    said += ["The papers:", _papers(summary)]
    said += [f"Your parent also passed {piece}: {_written(value)}" for piece, value in summary["passed"].items()]
    said += _web_lines(summary)
    said += ["The cells as they stand:", *_cell_lines(summary),
             "The categories in use so far on each column, from its filled cells, each with the papers in it:", *_category_lines(summary),
             "What code counts of each column:", *_counted_lines(summary)]
    said.append("Still to fill: " + "; ".join(f"Paper {p} / {c}" for p, c in summary["to_fill"]) + "." if summary["to_fill"] else "Every cell is filled.")
    if summary["set_aside"]:
        said.append("Your last fill gave entries for cells that are filled already; the filled cells stay, and these were set aside: " + json.dumps(summary["set_aside"], ensure_ascii=False))
    said += [f"An ask of the checks came to nothing, so what it was to answer is still not answered: {failed['what']}: {_refusal_said(failed)}"
             for failed in summary["check_failed"] if failed["of_the_column_as_it_stands"] and failed["still_not_answered"]]
    said.append(f"What counts so far, the best the run has stood at: {credit(summary):.3f}.")
    return "\n".join(said)


def _end_of_part(view, at, limit):
    """Where the part of ``view`` from ``at`` shown this go ends: at its end when the rest is within ``limit`` (or no
    view was refused as too long); else after the last line end within ``limit``, or at ``limit`` when there is none."""
    if limit is None or len(view) - at <= limit:
        return len(view)
    line_end = view.rfind("\n", at + 1, at + limit)
    return line_end + 1 if line_end > at else at + max(limit, 1)


def in_turn(summary, view):
    """The part of ``view`` shown this go, whether more of it follows, and what the model is shown: the view whole,
    or, when it is too long to be shown at once, one part of it with the notes made on the parts before it."""
    at = summary["reading"]["at"]
    end = _end_of_part(view, at, summary["limit"])
    part, more = view[at:end], end < len(view)
    if at == 0 and not more:
        return part, False, part
    said = [IN_TURN]
    said += ["Your notes on the parts before:", *summary["reading"]["notes"]] if summary["reading"]["notes"] else []
    said += [f"Characters {at} to {end} of the {len(view)} of the view" + (", more of it follows:" if more else ", its last part:"), part]
    return part, more, "\n".join(said)


def _refusal(what, column, refused):
    """An ask of the checks that came to nothing, kept whole: what it was to answer, the service's words, or why the
    answer could not be used and the answer as the model gave it."""
    if isinstance(refused, RequestRefused):
        return {"what": what, "column": column, "service": True, "firewall": isinstance(refused, RefusedByFirewall), "why": str(refused), "gave": ""}
    return {"what": what, "column": column, "service": False, "firewall": False, "why": refused.detail, "gave": refused.rejected}


def _refusal_said(refusal):
    if refusal["service"]:
        return ("refused by a firewall in front of the model service: " if refusal["firewall"] else "the model service refused the ask: ") + refusal["why"]
    return f"the answer could not be used: {refusal['why']}. It was: {refusal['gave']}"


def _papers_shown(summary, column):
    """What a column-check ask is shown of each paper whose cell of the column is filled: its entry, the facts it
    states whose words were found, with those words, and the pages this run read of that paper. A
    paper whose cell is not filled has nothing to show."""
    return [{"paper_id": cell["paper_id"], "entry": cell["value"], "facts": [fact for fact in cell["facts"] if fact["found"]],
             "pages": "\n".join(summary["of_paper"].get(cell["paper_id"], []))}
            for cell in summary["cells"] if cell["column"] == column["name"] and cell["source_found"]]


def _paper_as_text(given):
    """An answer as its check reads it: a paper named by a number read as that number's text."""
    if isinstance(given, dict) and isinstance(given.get("paper_id"), int) and not isinstance(given["paper_id"], bool):
        return {**given, "paper_id": str(given["paper_id"])}
    return given


def _shown_form(checks, units):
    """The form of the answers to the column checks and its check, made together from one description; each answer
    from a description of its own (``SHOWN``), which the form gives as the list's items and the check holds every
    one to. Every check is answered for every paper shown, once: an answer that skips one is refused, with what it
    gave. Each answer comes back with its check and paper and whether it is shown: a yes whose words code finds,
    case and spacing set aside, in what the ask showed of that paper."""
    item_form, item_right = form_and_check(SHOWN)
    content = {unit["paper_id"]: norm(" ".join([unit["entry"], *(fact["words"] for fact in unit["facts"]), unit["pages"]])) for unit in units}

    def check(answer):
        taken = {}
        for given in answer["answers"]:
            try:
                one = item_right(_paper_as_text(given))
            except Rejection as refused:
                raise Rejection("malformed_part", "answers", 'each answer is {"check": <the check\'s number>, "paper_id": <the paper>, "answer": "yes", "words": <that paper\'s own words, copied exactly>} or '
                                f'{{"check", "paper_id", "answer": "no"}}; this one is not ({refused.detail}): ' + json.dumps(given, ensure_ascii=False))
            paper = one["paper_id"].replace("Paper ", "").strip()
            if not 1 <= one["check"] <= len(checks) or paper not in content or (one["check"], paper) in taken:
                raise Rejection("malformed_part", "answers", f"each answer is of one check, from 1 to {len(checks)}, and one paper shown, once; this one is not: " + json.dumps(given, ensure_ascii=False))
            # Whatever was given with an answer is kept with it; words given with a no are kept and show nothing.
            words = given.get("words") if isinstance(given.get("words"), str) and given["words"].strip() else None
            taken[(one["check"], paper)] = {**given, "check": one["check"], "paper_id": paper, "answer": one["answer"], "words": words,
                                            "shown": one["answer"] == YES and bool(words) and bool(norm(words)) and norm(words) in content[paper]}
        missing = [(number, unit["paper_id"]) for number in range(1, len(checks) + 1) for unit in units if (number, unit["paper_id"]) not in taken]
        if missing:
            raise Rejection("missing_part", "answers", "every check is answered for every paper shown; missing: " + "; ".join(f"check {number} for Paper {paper}" for number, paper in missing))
        return {"answers": list(taken.values())}

    form, admit = form_and_check({"requires": {"answers": "list"}}, then=check)
    form["properties"]["answers"]["items"] = item_form
    return form, admit


def _units_text(head, checks, units, earlier):
    said = [head, "The column checks:", *_numbered(checks), "The papers, each with its entry, the facts the entry states with the paper's own words each rests on, and the pages read of it for this column:"]
    for unit in units:
        said += [f"Paper {unit['paper_id']}", f"  Its entry: {unit['entry']}", "  The facts its entry states, each with the paper's own words it rests on:",
                 *(f"  - {json.dumps(fact['fact'], ensure_ascii=False)} rests on {json.dumps(fact['words'], ensure_ascii=False)}" for fact in unit["facts"]),
                 "  The pages read of this paper for this column:" + ("" if unit["pages"] else " (nothing held)"), unit["pages"]]
    return "\n".join([*said, *earlier, "Answer every check for every paper shown: " + "; ".join(f"check {number}" for number in range(1, len(checks) + 1))
                      + "; Papers " + ", ".join(unit["paper_id"] for unit in units) + "."])


def _cut(text):
    """Where a text of two characters or more is cut in two, each part shorter than it: after the last line end
    before its middle, or at its middle."""
    line_end = text.rfind("\n", 0, len(text) // 2)
    return line_end + 1 if line_end >= 0 else len(text) // 2


async def _units_asked(tools, head, checks, units, earlier):
    """The column checks answered for the papers of ``units`` by one ask; when the service refuses it, the papers
    are shown in two halves, each by an ask of its own, and one paper's pages, still refused, in two halves,
    until each is taken: nothing shown is left out, and a check is shown for a paper when any of the asks that
    showed that paper shows it."""
    form, admit = _shown_form(checks, units)
    try:
        answered = await tools["ask_model"](ANSWERS_COLUMN, COLUMN_INSTRUCTIONS, _units_text(head, checks, units, earlier), admit, form)
        return {(one["check"], one["paper_id"]): {part: value for part, value in one.items() if part not in ("check", "paper_id")} for one in answered["answers"]}
    except RequestRefused:
        if len(units) > 1:
            halves = [units[: len(units) // 2], units[len(units) // 2:]]
        elif len(units[0]["pages"]) >= 2:
            cut = _cut(units[0]["pages"])
            halves = [[{**units[0], "pages": units[0]["pages"][:cut]}], [{**units[0], "pages": units[0]["pages"][cut:]}]]
        else:
            raise
    merged = {}
    for half in halves:
        for pair, got in (await _units_asked(tools, head, checks, half, earlier)).items():
            held = merged.get(pair)
            if held is None or (got["shown"] and not held["shown"]) or (got["answer"] == YES and held["answer"] == NO):
                merged[pair] = got
    return merged


async def _column_checked(summary, column, tools):
    """One column's answers to the column checks, paper by paper: for each check, each paper's answer with the words
    given and whether the check is shown for it, and the share of papers shown. A paper whose cell is not filled is
    not asked of: it has nothing to show and counts as not shown."""
    checks = _checks(summary)
    head = f"The column \"{column['name']}\": {column['asks']}{_also(column)}"
    earlier = [f for f in summary["check_failed"] if f["column"] == column["name"] and f["of_the_column_as_it_stands"] and f["still_not_answered"]]
    units = _papers_shown(summary, column)
    taken = await _units_asked(tools, head, checks, units, [f"An earlier ask of this came to nothing: {_refusal_said(earlier[-1])}"] if earlier else []) if units else {}
    by_check = []
    for number, check in enumerate(checks, start=1):
        papers = [{"paper_id": paper["paper_id"], **taken.get((number, paper["paper_id"]), {"answer": None, "words": None, "shown": False})} for paper in summary["papers"]]
        by_check.append({"check": check, "papers": papers, "shown": sum(1 for paper in papers if paper["shown"]) / len(papers) if papers else 0.0})
    return by_check


async def _checked(summary, tools):
    """The check step: the column checks are asked of every column that has no answers of it as it stands, each
    column by asks of its own, all at once. What each column's asks gave, and each that came to nothing with what
    was said: one column's refusal loses nothing of the others, and a refused ask is no answer. A model out of reach
    stops the run, as it stops every run."""
    waiting = {line["column"] for line in summary["by_column"] if line["by_check"] is None}
    columns = [column for column in summary["columns"] if column["name"] in waiting]
    done = await asyncio.gather(*[_column_checked(summary, column, tools) for column in columns], return_exceptions=True)
    made = {"asked": len(columns), "column_answers": {}}
    for column, got in zip(columns, done):
        if isinstance(got, (Rejection, RequestRefused)):
            made.setdefault("check_failed", []).append(_refusal(f"the column checks of the column {column['name']}", column["name"], got))
        elif isinstance(got, BaseException):
            raise got
        else:
            made["column_answers"][column["name"]] = got
    return made


async def _made(tools, step, arguments):
    """One step made: one call of its web function with the pieces the model gave as its arguments, and all it
    returned. A call the function refuses before anything leaves the run (an address that is not a plain http or
    https one, a number below what it takes) raises ValueError; what that says is kept as the step's error."""
    try:
        returned = await tools[CALLS[step]](**arguments)
    except ValueError as refused:
        returned = {"error": f"the call was refused before anything was sent: {refused}"}
    return {"step": step, "asked": arguments, "returned": returned}


async def go(summary, tools, children):
    started = await tools["now"]()
    part, more, text = in_turn(summary, shown(summary))
    if summary["rejected"]:
        text += f"\nYour last answer could not be used: {summary['rejected']['why']}. It was: {summary['rejected']['gave']}"
    if summary["last_service_refusal"]:
        text += f"\nThe model service refused the last ask ({summary['last_service_refusal']['what']}, {summary['last_service_refusal']['part']} characters of the view): {summary['last_service_refusal']['why']}"
    if more:
        role = "reads a part of its view"
        form, admit = form_and_check({"requires": {"notes": "text"}})
    else:
        role = "chooses the next step"
        form, admit = _choice_form(summary)
    try:
        answer = await tools["ask_model"](role, INSTRUCTIONS, text, admit, form)
    except RequestRefused as refused:
        # Refused by the service, or by a firewall in front of it for what the text holds: what it said goes up whole.
        said = {"what": role, "part": len(part), "why": str(refused), "firewall": isinstance(refused, RefusedByFirewall)}
        if len(part) < 2:
            # No smaller part can be shown: a go the run spent, so a run whose every ask is refused ends by its own
            # stop rule, its report saying what the service said.
            return {"started": started, "ended": await tools["now"](), "service_refused": said}
        # From here this view is shown in parts under half of this one, read in turn: a part too long, or one holding
        # what a firewall refuses, is split until it is taken.
        return {"started": started, "ended": await tools["now"](), "nothing_done": True, "part_refused": len(part), "service_refused": said}
    except Rejection as rejection:
        # A refused answer is a go the run spent: it counts, so a run whose every answer is refused still ends by its
        # own stop rule.
        return {"started": started, "ended": await tools["now"](), "rejected": {"gave": rejection.rejected, "why": rejection.detail, "where": rejection.where}}
    if more:
        # A part read on the way to a choice: no choice is made, so it is no observation of what choices bring.
        return {"started": started, "ended": await tools["now"](), "nothing_done": True, "read": {"to": summary["reading"]["at"] + len(part), "notes": answer["notes"]}}
    made = {"choice": answer["choice"]}
    if answer["choice"] in CALLS:
        made["made"] = list(await asyncio.gather(*[_made(tools, answer["choice"], arguments) for arguments in answer["searches" if answer["choice"] == "search" else "pages"]]))
    elif answer["choice"] == "fill":
        made["table"] = answer["cells"]
        if answer["set_aside"]:
            made["set_aside"] = answer["set_aside"]
    else:
        made.update(await _checked(summary, tools))
    return {"started": started, **made, "ended": await tools["now"]()}
