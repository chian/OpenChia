import functools
import json
import re

from ..support.outcome_words import COULD_NOT_LOOK, NOT_LOOKED, NOTHING_THERE

from ..credit import CHANGE_PENALTY, PART_LINEAGE, amount, best_table, evidence, papers_to_pay, penalty_of

FILL, EXPLORE = "fill_cells", "find_aspects"
NO_WORDS = (NOTHING_THERE, NOT_LOOKED, COULD_NOT_LOOK)
# The two kinds of check, each with the piece of a scoring that holds its checks.
KINDS = {"column": "column_checks", "table": "table_checks"}


# The pairs of marks words are given wrapped in: words given as "..." or '...' are the words inside.
_WRAPS = (('"', '"'), ("'", "'"), ("“", "”"), ("‘", "’"))


@functools.lru_cache(maxsize=128)
def norm(text):
    """Words as they are compared: escapes a tool's printing puts in them (\\n, \\', \\", \\u2019, a character
    printed as two \\u halves) read as what they stand for, backslashes printed over again read once, case and
    spacing set aside; done the same to the words given and to what they are looked for in, so words copied from an
    output as it was printed and words copied as they read both stand. What it gives for a text is kept, since what
    a search printed of a paper is long and is compared at every go."""
    text = re.sub(r"\\+u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), text)
    text = re.sub(r"[\ud800-\udbff][\udc00-\udfff]", lambda m: m.group().encode("utf-16", "surrogatepass").decode("utf-16"), text)
    text = re.sub(r"\\+[nrt]", " ", text)
    text = re.sub(r"\\+(['\"/])", r"\1", text)
    text = re.sub(r"\\+", r"\\", text)
    text = " ".join(text.lower().split())
    # Words given wrapped in quote marks are the words inside them.
    return text[1:-1].strip() if len(text) > 1 and (text[0], text[-1]) in _WRAPS else text


# -- the explorations ---------------------------------------------------------------------------------------------


def explorations(outcomes):
    """Each exploration of the papers' full text, in order: what was asked of it, and what came back as its run
    reported it (the aspects, what it could not settle, what it could not do), or how its run failed."""
    made = []
    for outcome in outcomes:
        for entry in outcome.get("commissioned", []):
            if entry["child"] == EXPLORE:
                taken = entry.get("taken", {})
                made.append({"what": entry["request"].get("what"), "aspects": taken.get("aspects"), "not_settled": taken.get("not_settled", {}),
                             "needs": taken.get("needs", []), "failed": entry.get("failed")})
    return made


def _named(aspect):
    """An aspect in the form an exploration's report offers: an object with a name that is text and a list of papers."""
    return isinstance(aspect, dict) and isinstance(aspect.get("aspect"), str) and bool(aspect["aspect"].strip()) and isinstance(aspect.get("papers"), list)


def aspects_of(made):
    """The aspects every exploration reported, together: the same aspect (by its name, case and spacing set aside) as
    one; each paper's words on it once for each thing said of them, so a later exploration that says something else
    of the same words of the same paper is kept beside the first, and so is an entry that says the paper has nothing
    on the aspect (its "has" opens with nothing_there, as an exploration's report gives it). Each aspect with the
    papers it counts: those with an entry that says the paper has something on the aspect and whose words an
    exploration found in what a search printed of that paper. What an exploration gave in another form than its
    report offers is not taken in here: ``in_another_form`` keeps it, as it came."""
    merged = {}
    for exploration in made:
        aspects = exploration["aspects"]
        for aspect in aspects if isinstance(aspects, list) else []:
            if not _named(aspect):
                continue
            name = aspect["aspect"].strip()
            held = merged.setdefault(" ".join(name.lower().split()), {"aspect": name, "papers": []})
            for entry in aspect["papers"]:
                if not isinstance(entry, dict):
                    continue
                kept = {"paper_id": str(entry.get("paper_id", "")), "quote": str(entry.get("quote", "")), "has": str(entry.get("has", "")), "words_found": entry.get("words_found") is True}
                same = [e for e in held["papers"] if (e["paper_id"], e["quote"]) == (kept["paper_id"], kept["quote"])]
                # Whether a paper's words were found is one thing however often they are given.
                kept["words_found"] = kept["words_found"] or any(e["words_found"] for e in same)
                for e in same:
                    e["words_found"] = kept["words_found"]
                if not any(e["has"] == kept["has"] for e in same):
                    held["papers"].append(kept)
    return [{**a, "papers_with_words": sorted({e["paper_id"] for e in a["papers"] if e["words_found"] and not e["has"].startswith(NOTHING_THERE)})}
            for a in merged.values()]


def in_another_form(made):
    """What the explorations gave that ``aspects_of`` does not take in, each as it came, with the exploration (from 1)
    it came from and what it is: aspects that are no list, an aspect that is no object with a name and a list of
    papers, and an entry of an aspect's papers that is no object. Nothing an exploration gave is dropped."""
    kept = []
    for number, exploration in enumerate(made, start=1):
        aspects = exploration["aspects"]
        if aspects is None:
            continue
        if not isinstance(aspects, list):
            kept.append({"exploration": number, "what": "this in place of a list of aspects", "gave": aspects})
            continue
        for aspect in aspects:
            if not _named(aspect):
                kept.append({"exploration": number, "what": "an aspect in another form than a name with a list of papers", "gave": aspect})
                continue
            kept += [{"exploration": number, "what": f"an entry of the papers of the aspect {aspect['aspect'].strip()} that is no object", "gave": entry}
                     for entry in aspect["papers"] if not isinstance(entry, dict)]
    return kept


# -- the columns held ---------------------------------------------------------------------------------------------


def same_evidence(words, other):
    """Whether two facts rest on the same evidence: their words, as ``norm`` gives them, are the same, or the one
    lies inside the other."""
    return bool(words) and bool(other) and (words in other or other in words)


def _cell(cell):
    """A cell in the form a filling's report offers: a paper, an entry, and its facts, each with its words."""
    return (isinstance(cell, dict) and "paper_id" in cell and isinstance(cell.get("value"), str) and isinstance(cell.get("facts"), list)
            and all(isinstance(fact, dict) and isinstance(fact.get("fact"), str) and isinstance(fact.get("words"), str) for fact in cell["facts"]))


def _reported(taken):
    """The columns a filling run reported, by name (case and spacing set aside), those in the form its report offers;
    and what it gave under "columns" in another form, as it came."""
    reported = taken.get("columns")
    if reported is None:
        return {}, []
    if not isinstance(reported, list):
        return {}, [reported]
    held, other = {}, []
    for column in reported:
        if isinstance(column, dict) and isinstance(column.get("column"), str) and isinstance(column.get("cells"), list) and all(_cell(cell) for cell in column["cells"]):
            held[norm(column["column"])] = column
        else:
            other.append(column)
    return held, other


def entries(column):
    """A held column as a check reads it, beside its name and what it asks: every paper's entry with the words of
    its facts that were found, [paper, entry, words]."""
    return [[paper, cell["value"], [fact["words"] for fact in cell["facts"] if fact["found"]]] for paper, cell in column["cells"].items()]


def _lineage(column, parent, runs):
    """Of the papers the column has a cell for, the share for which the words a found fact of its entry rests on
    stand in what the searches for the parent printed of that paper (every filling of the parent) or in the parent's
    own entry for that paper (the entry and its facts' words); None while the column has no cell."""
    if not column["cells"]:
        return None
    printed = {}
    for run in runs:
        if parent["number"] in run["columns"]:
            for paper, text in run["printed"].items():
                printed.setdefault(str(paper), []).append(text if isinstance(text, str) else json.dumps(text, ensure_ascii=False))
    holds = 0
    for paper, cell in column["cells"].items():
        own = parent["cells"].get(paper)
        entry = norm(" ".join([own["value"], *(fact["words"] for fact in own["facts"])])) if own is not None else ""
        holds += any(norm(fact["words"]) and (norm(fact["words"]) in entry or any(norm(fact["words"]) in norm(text) for text in printed.get(paper, [])))
                     for fact in cell["facts"] if fact["found"])
    return holds / len(column["cells"])


def parent_of(column, columns):
    """The held column a column names as its parent; None when it names none, or names no column held before it."""
    number = column.get("parent")
    return columns[number - 1] if isinstance(number, int) and not isinstance(number, bool) and 1 <= number < column["number"] else None


def columns_held(outcomes):
    """Every column added, in order, numbered from 1, nothing thrown away: what the model gave of it (its name, what
    it asks, the parent it names, whatever else), whether it is a starting column (one of the first add_columns go),
    its cells by paper (a cell once filled is kept as it is, with its entry, its category and its facts; any other holds the entry
    last reported), each found fact of a cell marked, when the cell is filled, with whether its words were new to the
    held columns: not the same evidence (``same_evidence``) as a fact another held column already held for that
    paper (and, when they were not, the number of the column that held it); every answer to the column checks it was given (with the scoring they were made under and the entries they
    were made of), its lineage as it now counts and whether it has ever been over the share that makes a part. And
    every filling run,
    in order: the go, the columns it was for, what its searches printed of each paper, and what it reported it could
    not settle or do, or how it failed."""
    columns, runs = [], []
    held = {}  # by paper: the words of every found fact held, each with the number of the column that holds it
    for go, outcome in enumerate(outcomes, start=1):
        for entry in outcome.get("commissioned", []):
            if entry["child"] != FILL:
                continue
            request = entry["request"]
            if "columns" in request:
                starting = not columns
                numbers = list(range(len(columns) + 1, len(columns) + 1 + len(request["columns"])))
                # What the model gave of a column is kept whole, as it came, under "given".
                columns += [{"given": given, "name": given["name"], "asks": given["asks"], "parent": given.get("parent"), "number": number, "go": go,
                             "starting": starting, "cells": {}, "answers": [], "lineage": None, "part": False, "checks_not_answered": None}
                            for number, given in zip(numbers, request["columns"])]
            else:
                numbers = list(request["numbers"])
            taken = entry.get("taken", {})
            reported, other = _reported(taken)
            printed = taken.get("printed")
            runs.append({"go": go, "columns": numbers, "again": "numbers" in request, "under": outcome.get("under"),
                         "printed": printed if isinstance(printed, dict) else {}, "printed_as_it_came": None if printed is None or isinstance(printed, dict) else printed,
                         "in_another_form": other, "not_settled": taken.get("not_settled", {}), "needs": taken.get("needs", []), "failed": entry.get("failed")})
            for number in numbers:
                column = columns[number - 1]
                given = reported.pop(norm(column["name"]), None)
                if given is None:
                    continue
                for cell in given["cells"]:
                    # A filled cell is kept as it is: nothing filled is ever lost. Any other takes what was reported.
                    paper = str(cell["paper_id"])
                    if column["cells"].get(paper, {}).get("source_found"):
                        continue
                    facts = [{**fact, "found": fact.get("found") is True} for fact in cell["facts"]]
                    for fact in facts:
                        if fact["found"]:
                            # Evidence counts once across the held columns: a fact is new when no other column
                            # already holds the same evidence for the paper. What it is when its cell is filled, it stays.
                            first = next((other for words, other in held.get(paper, []) if other != number and same_evidence(norm(fact["words"]), words)), None)
                            fact["new"] = first is None
                            if first is not None:
                                fact["held_in"] = first
                    held.setdefault(paper, []).extend((norm(fact["words"]), number) for fact in facts if fact["found"])
                    column["cells"][paper] = {"value": cell["value"], "category": cell["category"].strip() if isinstance(cell.get("category"), str) else "",
                                              "facts": facts, "no_facts": cell.get("no_facts"), "source_found": any(fact["found"] for fact in facts)}
                checks = given.get("checks")
                if isinstance(checks, dict) and isinstance(checks.get("by_check"), list):
                    column["answers"].append({"under": checks.get("under"), "of": entries(column), "by_check": checks["by_check"], "go": go})
                column["checks_not_answered"] = given.get("checks_not_answered")
            # A column reported that is none of the run's own is kept as it came.
            runs[-1]["in_another_form"] += list(reported.values())
            # A filling changes cells and what the searches printed, and so the lineage of a column that names a
            # parent. A column once counted as a part stays one: what adding it earned is not taken back.
            for column in columns:
                parent = parent_of(column, columns)
                if parent is not None and not column["starting"]:
                    column["lineage"] = _lineage(column, parent, runs)
                    column["part"] = column["part"] or (column["lineage"] is not None and column["lineage"] > PART_LINEAGE)
        for number, given in (outcome.get("asked_again") or {}).items():
            # The column checks a go that assembled a table had answered again, of the column as it stood then.
            column = columns[int(number) - 1]
            column["answers"].append({"under": outcome.get("under"), "of": entries(column), "by_check": given["by_check"], "go": go})
    return columns, runs


def _weighed(column, columns, papers, in_use):
    """A held column as the summary holds it: what it is charged as (a starting column, a part, a replacement) and
    its penalty; its evidence, from the papers for which it holds a found fact that was new to the held columns; what
    adding it earned; how many of its cells are filled; and the answers to the column checks that are of the scoring
    in use and of the column as it stands, when it has them."""
    kind = "starting" if column["starting"] else "part" if column["part"] else "replacement"
    found = sum(1 for cell in column["cells"].values() if cell["source_found"])
    papers_new = sorted(paper for paper, cell in column["cells"].items() if any(fact.get("new") for fact in cell["facts"]))
    current = entries(column)
    usable = [a for a in column["answers"] if in_use is not None and a["under"] == in_use["number"] and a["of"] == current]
    parent = parent_of(column, columns)
    return {**column, "parent": parent["number"] if parent is not None else None, "parent_named": column.get("parent"), "kind": kind, "penalty": penalty_of(kind),
            "filled": found, "of": len(papers), "complete": all(paper["paper_id"] in column["cells"] for paper in papers) and bool(papers),
            "papers_new": papers_new, "evidence": evidence(len(papers_new)), "progress": max(0.0, evidence(len(papers_new)) - penalty_of(kind)),
            "paid": evidence(len(papers_new)) > penalty_of(kind),
            "papers_to_pay": papers_to_pay(penalty_of(kind)), "answers_in_use": usable[-1] if usable else None}


# -- the scoring: its starting point and the revisions of it -------------------------------------------------------


def _hold(held, paper, quote, source):
    """Adds to ``held`` words code holds as found for a paper, with where they stand."""
    if norm(quote):
        sources = held.setdefault(paper, {}).setdefault(norm(quote), {"quote": quote, "from": []})["from"]
        if source not in sources:
            sources.append(source)


def _held_in(held, outcome):
    """Adds to ``held`` the words one go brought that code holds as found: each paper's words on an aspect that an
    exploration found in what a search printed of that paper, and the words of each found fact of a cell."""
    for entry in outcome.get("commissioned", []):
        taken = entry.get("taken", {})
        if entry["child"] == EXPLORE:
            for aspect in taken["aspects"] if isinstance(taken.get("aspects"), list) else []:
                for given in aspect["papers"] if _named(aspect) else []:
                    if isinstance(given, dict) and given.get("words_found") is True:
                        _hold(held, str(given.get("paper_id", "")), str(given.get("quote", "")), f"the aspect {aspect['aspect'].strip()}")
        elif entry["child"] == FILL:
            for column in _reported(taken)[0].values():
                for cell in column["cells"]:
                    for fact in cell["facts"]:
                        if fact.get("found") is True:
                            _hold(held, str(cell["paper_id"]), fact["words"], f"a fact of the column {column['column']}")


def _target(change):
    """The difference from the starting scoring a change makes, as differences are told apart: a starting check
    changed, by its kind and number; a check added, by its kind and words."""
    if change["change"] == "add":
        return f"add {change['kind']}: {norm(change['check'])}"
    return f"{change['kind']} {change['number']}"


def _counted(start, revisions, held):
    """Every revision with each of its changes counted against what is held now: each quote of its evidence with
    whether code holds it as found for that paper; the papers so counted; its evidence; whether it is paid (its
    evidence is above the penalty); how far beyond; and, when it is not, what it lacks. A change that puts a check
    back to its starting words is a return to the starting point: no penalty, nothing to pay, nothing earned."""
    counted = []
    for revision in revisions:
        changes = []
        for change in revision["changes"]:
            rests_on = [{**given, "held": norm(given["quote"]) in held.get(given["paper_id"], {})} for given in change["rests_on"]]
            papers = sorted({given["paper_id"] for given in rests_on if given["held"]})
            restores = change["change"] == "reword" and norm(change["check"]) == norm(start["scoring"][KINDS[change["kind"]]][change["number"] - 1])
            paid = not restores and evidence(len(papers)) > CHANGE_PENALTY
            needed = papers_to_pay(CHANGE_PENALTY) - len(papers)
            changes.append({**change, "target": _target(change), "rests_on": rests_on, "papers": papers, "evidence": evidence(len(papers)), "restores": restores,
                            "paid": paid, "beyond": evidence(len(papers)) - CHANGE_PENALTY if paid else 0.0,
                            "lacks": None if paid or restores else f"the held words of {needed} more paper{'s' if needed != 1 else ''}"})
        counted.append({**revision, "changes": changes})
    return counted


def _applied(start, revisions, paid_only):
    """The starting scoring with the changes applied, in the order said: with ``paid_only``, the paid ones (the
    scoring tables are scored by); without, every one (what the model proposes). A return to a check's starting
    words is applied either way. Returns the scoring and the changes applied, by their ids."""
    stands = {kind: [[check, True] for check in start["scoring"][piece]] for kind, piece in KINDS.items()}
    added = {kind: [] for kind in KINDS}
    applied = []
    for revision in revisions:
        for change in revision["changes"]:
            kind = change["kind"]
            if not (change["restores"] or change["paid"] or not paid_only):
                continue
            if change["change"] == "add":
                if norm(change["check"]) not in [norm(check) for check in added[kind]]:
                    added[kind].append(change["check"])
            elif change["change"] == "reword":
                stands[kind][change["number"] - 1] = [change["check"], True]
            else:
                stands[kind][change["number"] - 1][1] = False
            applied.append(change["id"])
    scoring = {piece: [check for check, there in stands[kind] if there] + added[kind] for kind, piece in KINDS.items()}
    return scoring, applied


def scoring_course(outcomes):
    """How the scoring stands, from the outcomes alone. The starting point: the first purpose said whose scoring was
    written, with every check as it was written (its words, the words of the task statement it follows from, and
    whether code found those words in the statement) and the starting scoring, which is the checks whose words stand
    there. Every purpose said before it, whose scoring could not be written. Every revision
    said after it, whole, each change counted against the words held now. Every scoring that has been in use, in
    the order each first was, numbered from 1 (scoring 1 is the starting scoring), with the changes applied in it:
    the scoring in use at a go is the starting scoring with the changes paid by then applied, so a table's score is
    marked with the number of the scoring it was made under. The scoring in use now, and what the model proposes
    (every change applied, paid or not), which is never used for a score. And the words code holds as found, by
    paper, which a change's evidence is checked against."""
    held, start, unscored, said, versions = {}, None, [], [], []
    for go, outcome in enumerate(outcomes, start=1):
        _held_in(held, outcome)
        if outcome.get("choice") == "say_purpose":
            if "revision" in outcome and start is not None:
                number = len(said) + 1
                # A change as it was said, its evidence (each paper's words it rests on) under "rests_on".
                said.append({"number": number, "go": go, "purpose": outcome["revision"]["purpose"],
                             "changes": [{**{piece: value for piece, value in change.items() if piece != "evidence"}, "rests_on": change["evidence"], "id": f"{number}.{place}"}
                                         for place, change in enumerate(outcome["revision"]["changes"], start=1)]})
            elif "scoring" in outcome and start is None:
                written = outcome["scoring"]
                start = {"go": go, "purpose": outcome["purpose"], "written": written,
                         "scoring": {piece: [check["check"] for check in written[piece] if check["stands"]] for piece in KINDS.values()}}
            elif "purpose" in outcome:
                unscored.append({"go": go, "purpose": outcome["purpose"], "scoring_refused": outcome.get("scoring_refused")})
        if start is not None:
            scoring, applied = _applied(start, _counted(start, said, held), paid_only=True)
            if not any(version["column_checks"] == scoring["column_checks"] and version["table_checks"] == scoring["table_checks"] for version in versions):
                versions.append({"number": len(versions) + 1, "applied": applied, "first_in_use_after_go": go, **scoring})
    if start is None:
        return {"start": None, "unscored": unscored, "revisions": [], "scorings": [], "scoring": None, "proposed": None, "held": held}
    revisions = _counted(start, said, held)
    scoring, applied = _applied(start, revisions, paid_only=True)
    proposed, _ = _applied(start, revisions, paid_only=False)
    for revision in revisions:
        for change in revision["changes"]:
            change["applied"] = change["id"] in applied
    in_use = next(version for version in versions if version["column_checks"] == scoring["column_checks"] and version["table_checks"] == scoring["table_checks"])
    return {"start": start, "unscored": unscored, "revisions": revisions, "scorings": versions, "scoring": in_use,
            "proposed": proposed if proposed != scoring else None, "held": held}


# -- the tables assembled -----------------------------------------------------------------------------------------


def table_entries(cells):
    """A table's cells as they are compared: each paper's entry in each column, in the table's order, with the words
    of its facts that were found. The order of the columns is part of it: evidence is counted in that order."""
    return [[cell["paper_id"], cell["column"], cell["value"], [fact["words"] for fact in cell["facts"] if fact["found"]]] for cell in cells]


def _same_table(table, outcome):
    return sorted(table["columns"]) == sorted(outcome["columns"]) and table["under"] == outcome.get("under") and table_entries(table["cells"]) == table_entries(outcome["cells"])


def category_key(text):
    """A cell's category as categories are compared: case and runs of spacing set aside."""
    return " ".join(text.casefold().split())


def cell_text(cell):
    """A cell as the answer file holds it: "<category>: <entry>", or the entry alone when the category is empty."""
    category = cell.get("category") or ""
    return f"{category}: {cell['value']}" if category.strip() else cell["value"]


def _scored(table):
    """What code counts of one assembled table, and code only counts: score = filled x the sum over its columns of
    the column's grouping x the sum over that column's cells of amount x shown, with no most. Each piece of evidence
    counts once across the table: going through its columns in their order and each cell's facts in the order given,
    a found fact is counted unless its words are the same evidence (``same_evidence``) as a fact already counted for
    that paper, in whichever column. amount is credit.amount of the cell's counted facts. shown is the share of the
    column checks in use that are shown for that paper's entry (a yes whose words code found in what was shown of
    that paper). A column's grouping is g = 4 p (1 - p), p the share of the pairs of the papers whose cell in it
    counts at least one fact and names a category that have the same category (``category_key``), and 1 when fewer
    than three papers are so counted: 0 when every such paper has its own category or all have the same, 1 when half
    the pairs share. filled is the share of the table's cells that hold at least one found fact. A
    column whose checks are not answered, or a scoring with no column check in use, leaves the table unscored
    ("score" None), never counted as no; "not_answered" says what is missing. "sum" is the sum over the columns of
    grouping x the column's sum, so score = filled x sum. For each column: its sum, its grouping, the share of pairs
    that share a category, how many papers it sorts, its categories with how many papers each, and the product of
    its grouping and its sum; and for
    each paper: the facts counted, the facts not counted with where each was counted already, the facts whose words
    were not found, and the checks not shown. The answers to the table checks are kept with the table and are no
    part of its score."""
    cells = {(cell["paper_id"], cell["column"]): cell for cell in table["cells"]}
    papers = list(dict.fromkeys(cell["paper_id"] for cell in table["cells"]))
    counted_for = {paper: [] for paper in papers}  # by paper: the words of each fact counted, with where it stands
    by_column, total = [], 0.0
    for number in table["columns"]:
        name = table["names"][str(number)]
        by_check = (table["column_answers"].get(str(number)) or {}).get("by_check")
        lines, column_sum, sorted_by = [], 0.0, []
        for paper in papers:
            cell = cells[(paper, name)]
            counted, again, not_found = [], [], []
            for fact in cell["facts"]:
                if not fact["found"]:
                    not_found.append(fact["fact"])
                    continue
                words = norm(fact["words"])
                first = next((where for held, where in counted_for[paper] if same_evidence(words, held)), None)
                if first is None:
                    counted.append(fact["fact"])
                    counted_for[paper].append((words, {"column": number, "name": name, "fact": fact["fact"]}))
                else:
                    again.append({"fact": fact["fact"], "counted_in": first})
            line = {"paper_id": paper, "counted": counted, "counted_already": again, "not_found": not_found, "amount": amount(len(counted)), "filled": cell["source_found"]}
            if by_check:
                answers = [next((answer["shown"] for answer in check["papers"] if answer["paper_id"] == paper), False) for check in by_check]
                line.update(shown=sum(answers) / len(answers), not_shown=[check["check"] for check, yes in zip(by_check, answers) if not yes], counts=amount(len(counted)) * sum(answers) / len(answers))
                column_sum += line["counts"]
            if counted and (cell.get("category") or "").strip():
                sorted_by.append(cell["category"])
            lines.append(line)
        # How well the column sorts the papers it counts into groups: p the share of their pairs that have the same
        # category, g = 4 p (1 - p); with fewer than three papers the measure cannot vary, and g is 1.
        groups = {}
        for words in sorted_by:
            groups.setdefault(category_key(words), [words, 0])[1] += 1
        pairs = len(sorted_by) * (len(sorted_by) - 1) / 2
        shared = sum(count * (count - 1) / 2 for _, count in groups.values()) / pairs if len(sorted_by) >= 3 else None
        group = 4 * shared * (1 - shared) if shared is not None else 1.0
        if by_check:
            total += group * column_sum
        by_column.append({"number": number, "column": name, "filled": sum(1 for line in lines if line["filled"]), "of": len(lines), "papers": lines, "by_check": by_check,
                          "sum": column_sum if by_check else None, "grouping": group, "pairs_shared": shared, "sorted": len(sorted_by),
                          "categories": [{"category": words, "papers": count} for words, count in groups.values()],
                          "product": group * column_sum if by_check else None})
    found = sum(1 for cell in table["cells"] if cell["source_found"])
    counted = {"filled": found / len(table["cells"]) if table["cells"] else 0.0, "found": found, "of": len(table["cells"]), "by_column": by_column, "score": None,
               "sum": None, "not_answered": []}
    if table["under"] is None:
        return counted
    counted["not_answered"] = [f"the column checks of column {number}" for number in table["columns"] if str(number) not in table["column_answers"]]
    if not counted["not_answered"] and not any(line["by_check"] for line in by_column):
        counted["not_answered"] = ["no column check is in use under this scoring, so nothing is shown of any entry"]
    if counted["not_answered"]:
        return counted
    counted["sum"] = total
    counted["score"] = counted["filled"] * total
    return counted


def tables_assembled(outcomes):
    """Every table assembled, in order, numbered from 1, each kept: the held columns it is made of, by their numbers
    and names, its cells as they were held when it was assembled, the number of columns the task asked for then, the
    scoring it was made under (None when none was in use), each column's answers to the column checks, paper by
    paper, the answers to the table checks, whole, every ask of a check that came to nothing, and what code counts
    of it (``_scored``): its score, with no most. The same columns with the same entries assembled again under the same scoring are the same
    table: the answers it has stand, and what was still not answered is added."""
    tables = []
    for go, outcome in enumerate(outcomes, start=1):
        if outcome.get("choice") != "assemble" or "cells" not in outcome:
            continue
        table = next((table for table in tables if _same_table(table, outcome)), None)
        if table is None:
            table = {"number": len(tables) + 1, "go": go, "why": outcome.get("why", ""), "columns": outcome["columns"], "names": outcome["names"],
                     "count_asked": outcome.get("count_asked"), "under": outcome.get("under"), "cells": outcome["cells"],
                     "column_answers": {}, "table_answers": None, "check_failed": [], "goes": []}
            tables.append(table)
        table["goes"].append(go)
        for number, given in (outcome.get("column_answers") or {}).items():
            table["column_answers"].setdefault(number, given)
        if table["table_answers"] is None:
            table["table_answers"] = outcome.get("table_answers")
        table["check_failed"] += outcome.get("check_failed") or []
    return [{**table, **_scored(table)} for table in tables]


# -- the summary --------------------------------------------------------------------------------------------------


def internal_summary(given, outcomes):
    """The task as code read it; how the scoring stands (``scoring_course``): the starting point, the revisions with
    each change paid or not, the scoring in use and what the model proposes, the words held as found; the purpose as
    last said; every ask of say_purpose that came to nothing; each exploration of the papers' full text, the aspects
    they found together and what they gave in another form; the columns held, as ``columns_held`` and ``_weighed``
    give them, and every filling run; the tables assembled, and the place of the best (credit.best_table); the
    tables handed in; every answer of the model that was refused and every ask the model service refused, with what
    it said; and, when a view could not be shown at once, the size a part of that view is brought under and how far
    it has been read in turn, with the notes made on it."""
    refused, service_refused, limit, reading = [], [], None, {"at": 0, "notes": []}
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
    course = scoring_course(outcomes)
    columns, runs = columns_held(outcomes)
    tables = tables_assembled(outcomes)
    made = explorations(outcomes)
    said = [outcome for outcome in outcomes if outcome.get("choice") == "say_purpose" and ("purpose" in outcome or "revision" in outcome)]
    return {"best": best_table(tables),
        "settle": given["settle"], "for": given["for"], "request": given["request"], "statement": given["statement"], "caption": given["caption"],
        "how_many_columns": given["how_many_columns"], "papers": given["papers"], "answer_file": given["answer_file"], "passed": given["passed"],
        "not_read": given["not_read"],
        "start": course["start"], "unscored_purposes": course["unscored"], "revisions": course["revisions"], "scorings": course["scorings"],
        "scoring": course["scoring"], "proposed": course["proposed"],
        "held": {paper: list(words.values()) for paper, words in course["held"].items()},
        # What a table with this caption is for, as last said: one text, passed to every child.
        "purpose": (said[-1]["revision"]["purpose"] if "revision" in said[-1] else said[-1]["purpose"]) if said else None,
        "say_purpose_refused": [{"go": go, "asked": asked, **outcome[piece]} for go, outcome in enumerate(outcomes, start=1)
                                for piece, asked in (("purpose_refused", "what the table is for"), ("revision_refused", "a revision of the purpose and the scoring")) if outcome.get(piece)],
        "explorations": made, "aspects": aspects_of(made), "in_another_form": in_another_form(made),
        "columns": [_weighed(column, columns, given["papers"], course["scoring"]) for column in columns], "runs": runs,
        "set_aside": [{"go": go, **outcome["set_aside"]} for go, outcome in enumerate(outcomes, start=1) if outcome.get("set_aside")],
        "tables": tables, "hand_ins": [outcome["hand_in"] for outcome in outcomes if "hand_in" in outcome],
        "refused": refused, "service_refused": service_refused, "limit": limit, "reading": reading,
        "rejected": outcomes[-1].get("rejected") if outcomes else None,
        "last_service_refusal": outcomes[-1].get("service_refused") if outcomes else None,
    }
