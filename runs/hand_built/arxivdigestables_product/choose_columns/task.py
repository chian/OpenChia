import asyncio
import json

from .support.model_asking import RefusedByFirewall, Rejection, RequestRefused, form_and_check

from .credit import (CHANGE_PENALTY, COLUMNS, LEARNING, PART_LINEAGE, PART_PENALTY, REPLACEMENT_PENALTY, REVISIONS, SUSSING, TASK_SCALE,
                     best_worth, credit, handed, learned, revised, right_count, worked)
from .messages.internal_summary import category_key, cell_text, norm, table_entries

# How a table is scored, as the model is told it: the whole of it in few words, then each piece in full.
SCORED_HOW = (
    "How a table is scored: a column earns by what it establishes from the papers times how well it sorts them into "
    "groups; there is no most. score = filled x the sum over its columns of grouping x the sum over the column's "
    "cells of amount x shown. amount = log2(1 + n), n the distinct facts the cell's entry states whose "
    "words code finds in that paper's own text (one fact 1, three 2, seven 3). The same words of a paper count once "
    "in a table, however many columns restate them. shown = the share of the column checks shown for that entry: "
    "half the checks, half the amount. grouping = 4 x p x (1 - p), p the share of the pairs of the column's papers "
    "that have the same category: a column where each paper has its own category, or all have the same, earns "
    "nothing however much it quotes, and a column is worth most when about half the pairs of papers share a "
    "category. filled = the share of cells with such a fact."
)
SCORED_DETAIL = (
    "Each piece in full. A cell holds a paper's entry, the category the paper falls into on the column, and the "
    "distinct facts the entry states, each with the paper's "
    "own words it rests on; a fact's words are found when they stand in that paper's title, its abstract or what a "
    "search printed of that paper, and in no other paper's. A column's grouping counts the papers whose cell in it "
    "counts at least one fact and names a category, their categories compared with case and spacing set aside; "
    "with fewer than three such papers it is 1. Each further fact adds less than the one before, without "
    "end, so a cell that states more always counts more and does not win simply by quoting more. Facts are counted "
    "in the order of the table's columns, then in the order given, and a fact whose words are the same as, lie "
    "inside, or contain the words of a fact already counted for that paper, in whichever column, counts nothing "
    "again. Each column check in use is asked of each paper's entry, and a yes is shown, not said: it carries the "
    "paper's own words that show the check holds for that entry, and it counts only when code finds those words in "
    "what was shown of that paper (its entry, its facts' words, and what the searches for the column printed of it); "
    "a yes whose words are not found, or that gives none, counts as not shown. Through filled, the papers a column "
    "cannot be filled for cost the whole table. The table checks are answered of every assembled table and shown to "
    "you with their answers, to steer your next choice; they are not in the score, because nothing from the papers "
    "verifies an answer to them yet. Code only counts; what the checks ask is what you wrote from the purpose."
)

INSTRUCTIONS = (
    "You are making a comparison table of some papers, for a table with a given caption: one row a paper, one column "
    "a dimension, named by a short phrase, on which the papers can be compared. The task does not say what the table "
    "is for. The table handed in has a fixed number of columns, which the task statement gives; that number binds "
    "only the table handed in. On the way you hold working columns, as many as you like, each filled once from the "
    "papers, and you put tables together from them. Each go you choose one step. "
    "say_purpose: the first time, two asks are then made of you, in the same go, and their answers are the starting "
    "point. The first asks what the table is for: what kind of document holds a table with this caption and what its "
    "makers themselves build, propose or study in it; what the text around the table in that document already does "
    "for its reader; and the one thing the table itself is there to do for that reader, which that text does not do. "
    "The second, shown the task statement and the purpose you just gave, asks how a table will be scored: the checks "
    "that tell whether a table does that, as column checks (yes-or-no questions, every one asked of every column of "
    "a table, paper by paper) and table checks (yes-or-no questions asked of the table as a whole), each check with "
    "the words of the task statement it follows from, copied exactly. The starting scoring rests on the task's own "
    "words: a check is in it only when code finds its words in the statement; a check whose words do not stand there "
    "is kept and shown as not paid and is not used for scoring, and a revision can add it later like any other "
    "change. After that, say_purpose is a revision, by one ask: you give the purpose as it now stands and the "
    "changes that makes to the starting scoring, each change one of add a check, reword a check, drop a check, with "
    "why and with its evidence: for each paper it rests on, that paper's own words, from the words code holds as "
    "found (the explorations' aspects and the facts of the filled cells). You may revise as often as you like, and every "
    "revision is kept and shown, each change marked paid or not paid. Every change from the starting point carries "
    f"a penalty, {CHANGE_PENALTY}, and only evidence from the papers pays it: a change's evidence is 1 - 0.5^n, n "
    "the papers whose held words it rests on, and the change is paid when its evidence is above the penalty, so one "
    "paper's words alone do not carry a change. The scoring in use, by which tables are scored, is the starting "
    "scoring with the paid changes applied. A change not paid is kept and shown, is not used for scoring, and is "
    "paid later when words found by then carry it. Words code does not hold count for nothing, and how tables scored "
    "is never evidence for a change. The purpose as last said is passed to every child Episode you commission. A "
    "purpose whose scoring could not be written is shown so, with why, and can be said again. "
    "explore: a child Episode searches the papers' full text for what the papers themselves say on what the table's "
    "reader would compare, and reports the aspects that come up, each with, for each paper it was found in, the "
    "paper's own words on it and what that paper has on it in a few words. You may say what you want explored. Every "
    "exploration's report is shown to you at every later go, the aspects of all of them together, and those aspects "
    "are passed to every child Episode you commission after it. "
    "add_columns: you give one or more new columns, any number, each with its name and what it asks of every paper, "
    "and, when it is a part of a column you hold, the number of that column as its parent. A child Episode searches "
    "the papers' full text and fills only those columns, every paper's entry with the distinct facts it states and "
    "the words of the paper each fact rests on, once, and has the column checks of the scoring in use answered on "
    "each. Every column is held from then on, numbered, with its cells; nothing is thrown away. A column of a name you already hold is not filled again by "
    "this step. "
    "fill_again: you name held columns, by their numbers, whose cells are not all filled; a child Episode searches "
    "again for the cells not filled. Every cell already filled is kept as it is: nothing filled is ever lost. "
    "assemble: you name the held columns, by their numbers, that together make a table, any number of them. No "
    "search is made: the table is put together from the cells held. The column checks are answered again on any of "
    "its columns whose answers are not of the scoring in use or not of the column as it now stands, so every table "
    "is scored on the scoring in use, and the table checks of the scoring in use are answered on it. "
    + SCORED_HOW + " " + SCORED_DETAIL +
    " A table assembled while no column check is in use is unscored, and so is one a column of which could not have "
    "its checks answered; an unscored table counts 0. Every table assembled is kept, numbered, with its score, "
    "filled and the sum, each column's sum, grouping and their product, the scoring it was scored under, and, for each column and paper, the facts counted, the "
    "facts not counted because they were counted already and where, the facts whose words were not found, and the "
    "checks not shown, with the answers to the table checks; the best is marked: the table of the highest score among those of the number "
    "of columns the task statement asks for. A table of another number of columns is scored like any other and "
    "counts nothing for the task. A table keeps the score it was given: scores made under different scorings are not "
    "on one scale. "
    "hand_in: hand in an assembled table, by its number, as the answer: it is written whole, in the form the task "
    "asks for, as the file you name, the one the task statement names for the answer, replacing what the file held. "
    "The answer is what the file holds when the run ends. "
    "What adding a column earns is counted by code, apart from any table's score. The columns of your first "
    "add_columns are the starting columns and carry no penalty. A later column that names a parent is a part of it "
    "when, for a paper, the words a fact of its entry rests on stand in what the searches for the parent printed of "
    "that paper or in the parent's own entry for that paper; its lineage is the share of papers for which that "
    "holds, and once "
    f"its lineage is over {PART_LINEAGE} it is charged as a part, penalty {PART_PENALTY}. Any other later column is "
    f"a replacement, penalty {REPLACEMENT_PENALTY}. A column's evidence is 1 - 0.5^n, n the papers for which it "
    "holds at least one fact, its words found in the paper, that no other held column already held for that paper "
    "when the cell was filled; the same words, words inside them and words that contain them are the same evidence. "
    "Adding the column earned its evidence less its penalty, and nothing when its evidence is not above its penalty: "
    "a part earns nearly its whole evidence, by the facts it establishes that its parent's cells did not hold, and a "
    "replacement has to be carried by several papers' words and then earns less. A column that restates what "
    "another column already holds has no evidence: it earns nothing, as a part or as a replacement, and it adds "
    "nothing to a table it stands in beside the other. A column that is not paid is kept and can be put into a table "
    "like any other: the penalty only decides what adding the column earned, and the table's score alone decides "
    "which columns make the table handed in. "
    "What counts has no most. It is the sum of four shares that each have a most, 0.30 together, and a task part "
    "that has none. Only the table handed in is what the task itself scores; the shares count because they are "
    "progress toward a table that scores. "
    f"Sussing, {SUSSING:.2f}: once the starting point is in hand, the purpose said and its scoring written. "
    f"Learning, {LEARNING:.2f} times how far the explorations have established the papers' aspects: an aspect counts "
    "by the papers that have something on it and whose words on it were found, its first paper the most and each "
    "further paper less, and each further aspect adds less than the one before. "
    f"Revisions, {REVISIONS:.2f} times 1 - 0.5^R, R the sum over the paid changes of how far each one's evidence is "
    "beyond the penalty: a change to the scoring earns by the evidence from the papers beyond the penalty for moving "
    "from the starting point; a change resting on no paper's words earns nothing and is not used for scoring; the "
    "same change said again adds nothing. "
    f"Working columns, {COLUMNS:.2f} times 1 - 0.5^(P / 2), P the sum of what adding each held column earned. "
    f"Task, {TASK_SCALE} times the highest score of a table handed in that has the number of columns the task "
    "statement asks for, with no most: one cell with one fact and every check shown counts "
    f"{TASK_SCALE} in a column of grouping 1 in a table with every cell filled, and a table that establishes more in "
    "columns that sort the papers as well counts more. Handing in such "
    "a table that scores higher than every one handed in before raises the task part to its score. What counts is "
    "the best established so far and never falls: a table not handed in, a table handed "
    "in that scores no higher, an unscored table, a column not paid and a change not paid add nothing, and nothing "
    "that counts is ever taken back. "
    "An answer is one JSON object and nothing else; no tool is called in an answer: "
    '{"choice": "say_purpose"}, or {"choice": "explore"}, or {"choice": "explore", "what": "<what you want explored>"}, or '
    '{"choice": "add_columns", "columns": [{"name": "<short phrase>", "asks": "<what it asks of each paper>"}, '
    '{"name": "<another short phrase>", "asks": "<what it asks of each paper>"}], "why": "<why these columns>"}, with one '
    'or more columns, a column that is a part of a held column giving that column\'s number as "parent", as in '
    '{"name": "<short phrase>", "asks": "<what it asks of each paper>", "parent": 1}, or '
    '{"choice": "fill_again", "columns": [2, 3], "why": "<why>"}, or {"choice": "assemble", "columns": [1, 2, 4], "why": "<why this table>"}, '
    'the numbers being those of held columns, or {"choice": "hand_in", "table": 1, "file": "<the answer file>", "why": "<why>"}, '
    '"table" being the number of an assembled table.'
)

# The asks a go makes beside its choice. What each asks stands after what it shows, so "above" in it is what it shows.
SAYS_PURPOSE, WRITES_SCORING, REVISES = "says what the table is for", "writes how a table will be scored", "revises the purpose and the scoring"
READS_PART = "reads a part of what an ask shows"
ANSWERS_COLUMN, ANSWERS_TABLE = "answers the column checks of one column", "answers the table checks"
YES, NO = "yes", "no"

CHECK_WORDS = (
    "A check names no particular column, paper or value: it can be asked of any table made for this purpose. Whether "
    "a cell is filled is counted by code, so no check asks that. Write each check so definitely that two people "
    "reading the same table would give the same answer."
)

PURPOSE_INSTRUCTIONS = (
    "You are shown a task statement that asks for a comparison table of some papers under a given caption; it does "
    "not say what the table is for. With it you are shown what was said of that before and what explorations of the "
    "papers' full text found, when there is any. After them you are asked what the table is for. No tool is called "
    "here, whatever tools the statement names: the answer is only the one JSON object asked for."
)
PURPOSE_ASK = (
    "Work out what the table is for. Say what kind of document holds a table with this caption and what its makers "
    "themselves build, propose or study in it; what the text around the table in that document already does for its "
    "reader; and the one thing the table itself is there to do for that reader, which that text does not do. No tool "
    'is called here: the answer is only one JSON object, {"purpose": "<what the table is for, in your own words>"}.'
)
SCORING_INSTRUCTIONS = (
    "You are shown a task statement that asks for a comparison table of some papers under a given caption, and what "
    "was worked out about what the table is for. After them you are asked to write how a table will be scored. No "
    "tool is called here, whatever tools the statement names: the answer is only the one JSON object asked for."
)
SCORING_ASK = (
    "Write how a table will be scored. A table is good as far as it helps its reader do what was worked out above, "
    "and no further. Write the checks that tell whether it does. They are written for whatever columns are tried, so "
    "a check names no particular column. Column checks: yes-or-no questions, every one of them asked of every column that is tried, "
    "whatever that column is (its name, what it asks, and every paper's entry), and answered paper by paper, a yes "
    "meaning the column helps the reader do that, and a yes for a paper having to be shown by that paper's own "
    "words. Table checks: yes-or-no questions asked of the filled table as a whole, a yes meaning its columns "
    "together help the reader do that. Give with each check the words of the task statement it follows from, copied "
    "exactly. Code looks for those words in the statement: the starting scoring is the checks whose words stand "
    "there; a check whose words do not stand there is kept and shown as not paid and is not used for scoring, until "
    "a later revision adds it, paid by papers' words like any other change. " + CHECK_WORDS + " No tool is called "
    'here: the answer is only one JSON object of this form, {"column_checks": [{"check": "<a yes-or-no question>", '
    '"from": "<the words of the task statement it follows from, copied exactly>"}, {"check": "<another yes-or-no '
    'question>", "from": "<the words of the task statement it follows from, copied exactly>"}], "table_checks": '
    '[{"check": "<a yes-or-no question>", "from": "<the words of the task statement it follows from, copied '
    'exactly>"}]}, each list holding every check of its kind: at least one, and as many as are needed.'
)
REVISION_INSTRUCTIONS = (
    "You are shown a task statement that asks for a comparison table of some papers under a given caption; the "
    "starting point, which is what was first said the table is for and the scoring written from it; every revision "
    "said since, each change counted; the scoring in use; and the words of each paper that code holds as found. "
    "After them you are asked for a revision. No tool is called here, whatever tools the statement names: the answer "
    "is only the one JSON object asked for."
)
REVISION_ASK = (
    "Say what the table is for as it now stands, and the changes that makes to the scoring. Each change is counted "
    "against the starting scoring, and is one of: add a check (a column check or a table check); reword a check of "
    "the starting scoring; drop a check of the starting scoring. Give with each change why, and its evidence: for "
    "each paper it rests on, that paper's own words, copied whole from the words listed above as held for that "
    "paper. Code counts each change: its evidence is 1 - 0.5^n, n the papers whose held words it rests on, and a "
    f"change is paid when its evidence is above the penalty of {CHANGE_PENALTY} that every change from the starting "
    "point carries, so the words of one paper alone do not carry a change. Words that are not held count for "
    "nothing, and how tables scored is never evidence for a change. A paid change is applied to the scoring that "
    "tables are scored by; a change not paid is kept and shown, is not used for scoring, and is paid when words "
    "found later carry it. Rewording a check back to its starting words is a return to the starting point: it "
    "carries no penalty and needs no evidence. " + CHECK_WORDS + " No tool is called here: the answer is only one "
    'JSON object of this form, {"purpose": "<what the table is for, as it now stands>", "changes": [{"change": "add", '
    '"kind": "column", "check": "<the check\'s words>", "why": "<why>", "evidence": [{"paper_id": "<id>", "quote": '
    '"<that paper\'s held words, copied whole>"}, {"paper_id": "<another id>", "quote": "<that paper\'s held words, '
    'copied whole>"}]}]}, "changes" holding every change, in any number, and being an empty list when only the words '
    'of the purpose change. A change that rewords is {"change": "reword", "kind": "table", "number": 1, "check": '
    '"<its new words>", "why": "<why>", "evidence": [{"paper_id": "<id>", "quote": "<that paper\'s held words, copied '
    'whole>"}]}, and one that drops is {"change": "drop", "kind": "column", "number": 1, "why": "<why>", "evidence": '
    '[{"paper_id": "<id>", "quote": "<that paper\'s held words, copied whole>"}]}; "kind" is column or table, and '
    '"number" is the check\'s number in the starting scoring.'
)
COLUMN_INSTRUCTIONS = (
    "You are shown one column of a comparison table of some papers: its name and what it asks of every paper; "
    "numbered, the column checks, each a yes-or-no question; and, for each paper, its entry in the column, the facts "
    "the entry states with the paper's own words each rests on, and what the searches for this column printed of "
    "that paper. Answer each check "
    "for each paper's entry, yes or no. A yes is shown, not said: give with it the paper's own words, copied exactly "
    "from what is shown of that paper, that show the check holds for that paper's entry. Code looks for those words "
    "in what is shown of that paper: a yes whose words are not found there, or that gives none, is kept and counts "
    "as not shown. No tool is called here: the answer is only one JSON object, "
    '{"answers": [{"check": 1, "paper_id": "<id>", "answer": "yes", "words": "<that paper\'s own words, copied '
    'exactly>"}, {"check": 1, "paper_id": "<id>", "answer": "no"}, ...]}, one entry for every check and every paper '
    "shown."
)
TABLE_INSTRUCTIONS = (
    "You are shown a filled comparison table of some papers: its caption, its columns, each with what it asks of "
    "every paper, and every paper's entry in each column; and, numbered, the table checks, each a yes-or-no question. "
    "Answer each table check yes or no for this table, reading the table alone. No tool is called here: the answer "
    f'is only one JSON object that gives, for every check, under its number, "{YES}" or "{NO}".'
)
PART_WORDS = (
    "The model service refused what this ask shows at once, so it is shown in parts, in turn, one part an ask, none "
    'left out. This is not its last part: read it and give only {"notes": "<what in this part bears on what will be '
    'asked with the last part, in your words>"}, not yet the answer to it. What will be asked with the last part: '
)

IN_TURN = (
    "The model service refused the view shown at once, so it is shown in parts, in turn, one part each go, none left out. "
    'While more of it follows, read the part shown and give only {"notes": "<what in this part bears on your next '
    'choice, in your words>"}; your notes on the parts before are shown with each part. With its last part you '
    "choose, as above."
)

# The pieces of answers that are lists, each item as its form gives it and its check holds it: a new column; a check
# as the scoring ask writes it; a change of a revision; a quote of a change's evidence; an answer to a column check.
COLUMN = {"requires": {"name": "text", "asks": "text"}, "may": {"parent": "whole number"}}
WRITTEN = {"requires": {"check": "text", "from": "text"}}
CHANGE = {"requires": {"kind": ["column", "table"], "why": "text", "evidence": "list"}, "choice": "change",
          "choices": {"add": {"requires": {"check": "text"}}, "reword": {"requires": {"number": "whole number", "check": "text"}},
                      "drop": {"requires": {"number": "whole number"}}}}
QUOTE = {"requires": {"paper_id": "text", "quote": "text"}}
# The pieces of a change that code reads or adds; anything else the model gave with a change is shown as it came.
CHANGE_PIECES = ("change", "kind", "number", "check", "why", "rests_on", "id", "target", "papers", "evidence", "restores", "paid", "beyond", "lacks", "applied")
# An answer to a column check is one plain object, its yes or no a piece like the others: asked live, the model
# service took the form that made yes and no the branches of a choice inside each item, and the model wrote the
# key of that choice wrong in every item ("answer yes"), so no answer could be used.
SHOWN = {"requires": {"check": "whole number", "paper_id": "text", "answer": [YES, NO]}, "may": {"words": "text"}}
KINDS = {"column": "column_checks", "table": "table_checks"}


def _norm(text):
    """Words as they are compared: case and spacing set aside."""
    return " ".join(text.lower().split())


def _paper_as_text(given):
    """An item of a list as its check reads it: a paper named by a number read as that number's text."""
    if isinstance(given, dict) and isinstance(given.get("paper_id"), int) and not isinstance(given["paper_id"], bool):
        return {**given, "paper_id": str(given["paper_id"])}
    return given


def _whole(value):
    """A whole number as it is taken, 2.0 as 2; None for anything else."""
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value if isinstance(value, int) and not isinstance(value, bool) else None


def _new_columns_right(summary, answer, column_right):
    """New columns as they are taken: one or more, each held to the description its form is made from (``COLUMN``):
    a name and what it asks, and, when it names a parent, the number of a held column. Whatever else the model gave
    with a column is kept with it, as it came. How many columns there are, and whether one is a part or a
    replacement, is the model's choice."""
    said = '"columns" is a list of one or more objects, each {"name": <short phrase>, "asks": <what it asks>}, with "parent": <the number of a held column> when it is a part of one'
    if not answer["columns"]:
        raise Rejection("malformed_part", "columns", said)
    taken = []
    for column in answer["columns"]:
        try:
            read = column_right(column)
        except Rejection as refused:
            raise Rejection("malformed_part", "columns", f"{said}; this one is not ({refused.detail}): {json.dumps(column, ensure_ascii=False)}")
        kept = {**column, "name": read["name"].strip(), "asks": read["asks"].strip()}
        if "parent" in read:
            if not 1 <= read["parent"] <= len(summary["columns"]):
                raise Rejection("malformed_part", "columns", f'"parent" is the number of a held column, from 1 to {len(summary["columns"])}; this column names another: {json.dumps(column, ensure_ascii=False)}'
                                if summary["columns"] else f'"parent" is the number of a held column, and no column is held yet; this column names one: {json.dumps(column, ensure_ascii=False)}')
            kept["parent"] = read["parent"]
        taken.append(kept)
    if len({_norm(column["name"]) for column in taken}) != len(taken):
        raise Rejection("malformed_part", "columns", "each column has a name of its own")
    answer["columns"] = taken
    return answer


def _numbers_right(summary, answer):
    """Held columns named by their numbers, as they are taken: one or more, each once. A table is put together only
    from columns that hold an entry for every paper."""
    numbers = [_whole(number) for number in answer["columns"]]
    held = summary["columns"]
    if not numbers or any(number is None or not 1 <= number <= len(held) for number in numbers) or len(set(numbers)) != len(numbers):
        raise Rejection("malformed_part", "columns", f'"columns" is a list of one or more numbers of held columns, each once, from 1 to {len(held)}' if held else
                        '"columns" is a list of numbers of held columns, and no column is held yet: add_columns brings the first')
    if answer["choice"] == "assemble":
        without = [number for number in numbers if not held[number - 1]["complete"]]
        if without:
            raise Rejection("malformed_part", "columns", f"a table is put together from columns that hold an entry for every paper; these hold none for some paper: columns {', '.join(map(str, without))}")
    answer["columns"] = numbers
    return answer


def _choice_form(summary):
    """The form of a choice of step and its check, made together from one description; a new column from a
    description of its own (``COLUMN``), which the form gives as the items of add_columns' list and the check holds
    every one to; the lists of fill_again and assemble as the numbers they are."""
    column_form, column_right = form_and_check(COLUMN)

    def check(answer):
        if answer["choice"] == "add_columns":
            return _new_columns_right(summary, answer, column_right)
        if answer["choice"] in ("fill_again", "assemble"):
            return _numbers_right(summary, answer)
        if answer["choice"] == "hand_in" and not 1 <= answer["table"] <= len(summary["tables"]):
            raise Rejection("malformed_part", "table", '"table" is the number of an assembled table' + (f", from 1 to {len(summary['tables'])}" if summary["tables"] else ", and none is assembled yet"))
        return answer

    form, admit = form_and_check({"choices": {
        "say_purpose": {},
        "explore": {"may": {"what": "text"}},
        "add_columns": {"requires": {"columns": "list", "why": "text"}},
        "fill_again": {"requires": {"columns": "list", "why": "text"}},
        "assemble": {"requires": {"columns": "list", "why": "text"}},
        "hand_in": {"requires": {"table": "whole number", "file": "text", "why": "text"}}}}, then=check)
    for branch in form["anyOf"]:
        if "columns" in branch["properties"]:
            branch["properties"]["columns"]["items"] = column_form if branch["properties"]["choice"]["enum"] == ["add_columns"] else {"type": "integer"}
    return form, admit


def _scoring_form(statement):
    """The form of a scoring and its check, made together from one description; each check from a description of its
    own (``WRITTEN``), which the form gives as the items of each list and the check holds every one to. Every check
    given is kept, with whether code finds the words it is said to follow from in the task statement, case and
    spacing set aside: the starting scoring rests on the task's own words."""
    written_form, written_right = form_and_check(WRITTEN)
    held = _norm(statement)

    def check(answer):
        for kind in KINDS.values():
            if not answer[kind]:
                raise Rejection("malformed_part", kind, f'"{kind}" is a list of one or more checks, each {{"check": <a yes-or-no question>, "from": <the words of the task statement it follows from, copied exactly>}}')
            checks = []
            for given in answer[kind]:
                try:
                    written = written_right(given)
                except Rejection as refused:
                    raise Rejection("malformed_part", kind, f'each of "{kind}" is {{"check": <a yes-or-no question>, "from": <the words of the task statement it follows from, copied exactly>}}; '
                                    f"this one is not ({refused.detail}): " + json.dumps(given, ensure_ascii=False))
                # Whatever else was given with a check is kept with it, as it came.
                checks.append({**given, **written, "stands": bool(_norm(written["from"])) and _norm(written["from"]) in held})
            answer[kind] = checks
        return answer

    form, admit = form_and_check({"requires": {kind: "list" for kind in KINDS.values()}}, then=check)
    for kind in KINDS.values():
        form["properties"][kind]["items"] = written_form
    return form, admit


def _revision_form(summary):
    """The form of a revision and its check, made together from one description; each change from a description of
    its own (``CHANGE``) and each quote of its evidence from one of its own (``QUOTE``), which the form gives as the
    items of their lists and the check holds every one to. A change that rewords or drops names a check of the
    starting scoring by its number. Every change given is kept, whatever its evidence."""
    change_form, change_right = form_and_check(CHANGE)
    quote_form, quote_right = form_and_check(QUOTE)
    start = summary["start"]["scoring"]

    def check(answer):
        changes = []
        for given in answer["changes"]:
            try:
                change = change_right(given)
                quotes = [{**quote, **quote_right(_paper_as_text(quote))} if isinstance(quote, dict) else quote_right(quote) for quote in change["evidence"]]
            except Rejection as refused:
                raise Rejection("malformed_part", "changes", (
                    'each change is {"change": "add", "kind": "column" or "table", "check": <its words>, "why": <why>, "evidence": [{"paper_id": <the paper>, "quote": <its held words>}, ...]}, or '
                    '{"change": "reword", "kind", "number": <the check\'s number in the starting scoring>, "check": <its new words>, "why", "evidence"}, or {"change": "drop", "kind", "number", "why", "evidence"}; '
                    f"this one is not ({refused.detail}): ") + json.dumps(given, ensure_ascii=False))
            if change["change"] != "add" and not 1 <= change["number"] <= len(start[KINDS[change["kind"]]]):
                raise Rejection("malformed_part", "changes", f'"number" is the number of a {change["kind"]} check of the starting scoring, of which there are {len(start[KINDS[change["kind"]]])}; this change names another: ' + json.dumps(given, ensure_ascii=False))
            # Whatever else was given with a change is kept with it, as it came.
            changes.append({**given, **change, "evidence": quotes})
        answer["changes"] = changes
        return answer

    form, admit = form_and_check({"requires": {"purpose": "text", "changes": "list"}}, then=check)
    change_form["properties"]["evidence"]["items"] = quote_form
    form["properties"]["changes"]["items"] = change_form
    return form, admit


def _written(value):
    """A value as it is shown: text as it stands, anything else as JSON."""
    return value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)


def _share(value):
    return f"{value:.2f}" if isinstance(value, (int, float)) and not isinstance(value, bool) else _written(value)


def _quoted(checks):
    return "; ".join(json.dumps(check, ensure_ascii=False) for check in checks or []) or "none"


def _also(given, own):
    """Whatever the model gave with a thing beside the pieces named ``own``, as it came; nothing when it gave none."""
    also = {piece: value for piece, value in given.items() if piece not in own}
    return f" Also given with it: {json.dumps(also, ensure_ascii=False)}." if also else ""


def _refusal(refused, **what):
    """An ask a go made beside its choice that came to nothing, kept whole: the service's words, or why the answer
    could not be used and the answer as the model gave it."""
    if isinstance(refused, RequestRefused):
        return {**what, "service": True, "firewall": isinstance(refused, RefusedByFirewall), "why": str(refused), "gave": ""}
    return {**what, "service": False, "firewall": False, "why": refused.detail, "gave": refused.rejected}


def _refusal_said(refusal):
    if refusal["service"]:
        return ("refused by a firewall in front of the model service: " if refusal["firewall"] else "the model service refused the ask: ") + refusal["why"]
    return f"the answer could not be used: {refusal['why']}. It was: {refusal['gave']}"


def _numbered(checks, indent=""):
    return [f"{indent}{number}. {check}" for number, check in enumerate(checks, start=1)]


def _check_lines(scoring, indent):
    return [f"{indent}Column checks, each asked of every column of a table, paper by paper:", *(_numbered(scoring["column_checks"], indent + "  ") or [f"{indent}  (none)"]),
            f"{indent}Table checks, asked of the table as a whole:", *(_numbered(scoring["table_checks"], indent + "  ") or [f"{indent}  (none)"])]


def _scoring_named(summary, number):
    """A scoring by its number, as a score is marked with it: the starting scoring, or it with the changes applied."""
    version = next((v for v in summary["scorings"] if v["number"] == number), None)
    if version is None:
        return f"scoring {_written(number)}"
    return f"scoring {number} (the starting scoring" + (f" with the changes {', '.join(version['applied'])} applied)" if version["applied"] else ")")


def _change_lines(summary, change):
    """One change of a revision: what it does, why, each quote of its evidence with whether code holds it, the
    papers counted, and whether it is paid, with what it lacks when it is not."""
    start = summary["start"]["scoring"]
    of_start = f"{change['kind']} check {change.get('number')} of the starting scoring ({json.dumps(start[KINDS[change['kind']]][change['number'] - 1], ensure_ascii=False)})" if change["change"] != "add" else ""
    does = {"add": f"add a {change['kind']} check: {json.dumps(change.get('check'), ensure_ascii=False)}",
            "reword": f"reword {of_start} to: {json.dumps(change.get('check'), ensure_ascii=False)}",
            "drop": f"drop {of_start}"}[change["change"]]
    said = [f"  Change {change['id']}: {does}. Why: {change['why']}{_also(change, CHANGE_PIECES)}"]
    said += [f"    Evidence, Paper {given['paper_id']}: {json.dumps(given['quote'], ensure_ascii=False)}: "
             + ("held as found for this paper" if given["held"] else "NOT HELD: code holds no such words as found for this paper, so they count for nothing")
             + _also(given, ("paper_id", "quote", "held")) for given in change["rests_on"]]
    if not change["rests_on"]:
        said.append("    Evidence: none given.")
    if change["restores"]:
        said.append("    It puts the check back to its starting words: a return to the starting point, with no penalty, nothing to pay and nothing earned; it is applied.")
        return said
    counted = f"    Papers counted: {', '.join(change['papers']) or 'none'}; evidence {change['evidence']:.2f}; the penalty is {CHANGE_PENALTY}: "
    if change["paid"]:
        counted += f"PAID, {change['beyond']:.2f} beyond the penalty; applied to the scoring in use"
    else:
        counted += f"NOT PAID; it lacks {change['lacks']}. It is kept, is not used for scoring, and is paid when words found later carry it"
    return said + [counted + "."]


def _start_lines(summary):
    """The starting point: the purpose first said; the starting scoring, the checks whose words code found in the
    task statement, numbered as a revision names them; and the checks written whose words do not stand there, kept
    and not used."""
    start = summary["start"]
    said = [f"The starting point, set on go {start['go']}. What the table is for, as first said: {start['purpose']}",
            "  The starting scoring, scoring 1: the checks written then whose words code found in the task statement.", *_check_lines(start["scoring"], "  ")]
    for kind, piece in KINDS.items():
        said += [f"  Written then as a {kind} check and NOT PAID: {json.dumps(check['check'], ensure_ascii=False)}; the words it was said to follow from do not stand in the task statement "
                 f"({json.dumps(check['from'], ensure_ascii=False)}). It is kept and is not used for scoring; a revision can add it, paid by papers' words like any other change."
                 + _also(check, ("check", "from", "stands")) for check in start["written"][piece] if not check["stands"]]
        said += [f"  The {kind} check {json.dumps(check['check'], ensure_ascii=False)} rests on these words of the task statement: {json.dumps(check['from'], ensure_ascii=False)}."
                 + _also(check, ("check", "from", "stands")) for check in start["written"][piece] if check["stands"]]
    return said


def _scoring_lines(summary):
    """How the scoring stands: the starting point; every revision with its changes, paid or not; the purpose as last
    said; the scoring in use; and what the model proposes, when that is another scoring. Before a starting point:
    every purpose said whose scoring could not be written, and every ask of say_purpose that came to nothing."""
    start, said = summary["start"], []
    for purpose in summary["unscored_purposes"]:
        said.append(f"On go {purpose['go']} you said what the table is for: {purpose['purpose']}\n  Its scoring could not be written: {_refusal_said(purpose['scoring_refused'])}")
    said += [f"On go {refusal['go']} you chose say_purpose, and the ask for {refusal['asked']} came to nothing: {_refusal_said(refusal)}" for refusal in summary["say_purpose_refused"]]
    if start is None:
        said.append(("No purpose has its scoring yet: " if summary["unscored_purposes"] else "You have not said what a table with this caption is for: ")
                    + "there is no starting point and no scoring is in use, so a table assembled now is unscored and the column checks are not answered. say_purpose sets the starting point.")
        return said
    said += _start_lines(summary)
    for revision in summary["revisions"]:
        said.append(f"Revision {revision['number']}, said on go {revision['go']}. What the table is for, as it then stood: {revision['purpose']}")
        said += [line for change in revision["changes"] for line in _change_lines(summary, change)] or ["  It changes nothing in the scoring."]
    in_use = summary["scoring"]
    if summary["revisions"]:
        said.append(f"What the table is for, as last said, which every child Episode is given: {summary['purpose']}")
    if in_use["number"] == 1:
        said.append("The scoring in use is scoring 1, the starting scoring.")
    else:
        said += [f"The scoring in use is {_scoring_named(summary, in_use['number'])}:", *_check_lines(in_use, "  ")]
    if not in_use["column_checks"]:
        said.append("No column check is in use: a table assembled now is unscored, until a revision adds a column check that is paid.")
    if summary["proposed"] is not None:
        said += ["What you propose, the starting scoring with every change you said, paid or not; it is never used for a score:", *_check_lines(summary["proposed"], "  ")]
    return said


def _held_lines(summary):
    """The words code holds as found, by paper, each with where it stands: what a change's evidence is copied from."""
    if not summary["held"]:
        return ["Code holds no paper's words as found yet: a change said now rests on no held words, and is not paid until words found later carry it."]
    said = ["The words code holds as found, by paper; the evidence of a change is copied whole from these:"]
    for paper, held in summary["held"].items():
        said.append(f"Paper {paper}:")
        said += [f"  - {json.dumps(words['quote'], ensure_ascii=False)} ({'; '.join(words['from'])})" for words in held]
    return said


def _aspect_lines(summary):
    """The aspects the explorations found, together, each paper's words with whether its exploration found them."""
    said = []
    if summary["aspects"]:
        said.append("The aspects the explorations found, together, each paper's words with whether its exploration found them in what a search printed of that paper and of no other:")
    for aspect in summary["aspects"]:
        counted = aspect["papers_with_words"]
        said.append(f"- {aspect['aspect']}: " + (f"counted for Papers {', '.join(counted)}, which have something on it in words that were found" if counted else "counted for no paper"))
        said += [f"  Paper {e['paper_id']}: {e['has']} (words: {json.dumps(e['quote'], ensure_ascii=False)}; found: {'yes' if e['words_found'] else 'no'})" for e in aspect["papers"]]
    return said


def _explorations(summary):
    """Each exploration, with what was asked of it and how its report came back, what it gave in another form than an
    aspect with its papers shown as it came; then the aspects all of them found, together."""
    made = summary["explorations"]
    if not made:
        return ["No exploration of the papers' full text was made yet."]
    said = []
    for number, exploration in enumerate(made, start=1):
        said.append(f"Exploration {number}, " + (f"asked to explore: {exploration['what']}" if exploration["what"] else "asked nothing in particular") + ".")
        if exploration["failed"]:
            said.append(f"  It came back unsettled: {exploration['failed']}")
        said += [f"  It gave {other['what']}, kept as it came: {_written(other['gave'])}" for other in summary["in_another_form"] if other["exploration"] == number]
        if exploration["not_settled"]:
            said.append(f"  What it could not settle: {json.dumps(exploration['not_settled'], ensure_ascii=False)}")
        if exploration["needs"]:
            said.append(f"  What its run says it could not do: {json.dumps(exploration['needs'], ensure_ascii=False)}")
    return said + _aspect_lines(summary)


def _shown_lines(by_check, pad):
    """How far each column check is shown for one column: for each check, the papers it is shown for, the papers a
    yes was said for and not shown (its words not found in what was shown of the paper, or none given), the papers
    answered no, and the papers whose cell is not filled."""
    said = []
    for number, check in enumerate(by_check, start=1):
        papers = check["papers"]
        parts = [f"shown for {sum(1 for p in papers if p['shown'])} of {len(papers)} papers"]
        shown = [p["paper_id"] for p in papers if p["shown"]]
        not_found = [f"{p['paper_id']} ({json.dumps(p['words'], ensure_ascii=False)})" for p in papers if p.get("answer") == YES and not p["shown"] and p.get("words")]
        no_words = [p["paper_id"] for p in papers if p.get("answer") == YES and not p["shown"] and not p.get("words")]
        parts += [f"shown by the paper's own words: Papers {', '.join(shown)}"] if shown else []
        parts += [f"yes said and NOT SHOWN, its words not being in what was shown of the paper: Papers {', '.join(not_found)}"] if not_found else []
        parts += [f"yes said with no words, so NOT SHOWN: Papers {', '.join(no_words)}"] if no_words else []
        parts += [f"no: Papers {', '.join(p['paper_id'] for p in papers if p.get('answer') == NO)}"] if any(p.get("answer") == NO for p in papers) else []
        parts += [f"cell not filled, so nothing to show: Papers {', '.join(p['paper_id'] for p in papers if p.get('answer') is None)}"] if any(p.get("answer") is None for p in papers) else []
        said.append(f"{pad}{number}. {check['check']}: " + "; ".join(parts) + ".")
    return said


def _column_lines(summary, column, depth):
    """One held column and, under it, its parts: its number, name and what it asks; what it is charged as, with its
    lineage when it names a parent; whether adding it is paid; its filled count and its evidence; how far each
    column check is shown for it; and every paper's entry with the facts it states, each with the words it rests on,
    whether code found them, and whether another held column held that evidence already."""
    pad = "  " * depth
    also = {piece: value for piece, value in column["given"].items() if piece not in ("name", "asks", "parent")}
    head = f"{pad}Column {column['number']} \"{column['name']}\" ({column['asks']})" + (f", also given with it: {json.dumps(also, ensure_ascii=False)}" if also else "")
    if column["kind"] == "starting":
        head += ": a starting column, which carries no penalty"
    elif column["parent"] is not None:
        lineage = ("its lineage is not counted yet, as it has no cell" if column["lineage"] is None else
                   f"lineage {column['lineage']:.2f}, the share of papers for which the words a fact of its entry rests on stand in what the searches for column {column['parent']} printed of that paper or in that column's own entry")
        head += f": named as a part of column {column['parent']}; {lineage}; " + (
            f"charged as a part, penalty {column['penalty']}" if column["kind"] == "part" else f"its lineage has not been over {PART_LINEAGE}, so it is charged as a replacement, penalty {column['penalty']}")
    else:
        head += f": it names no parent, so it is charged as a replacement, penalty {column['penalty']}"
    said = [head + "."]
    paid = (f"PAID: adding it earned {column['progress']:.2f}" if column["paid"] else
            f"NOT PAID: its evidence is not above its penalty (it takes a fact no other held column held for {column['papers_to_pay']} {'paper' if column['papers_to_pay'] == 1 else 'papers'}), so adding it earned nothing; "
            "it is kept and can be put into a table like any other")
    said.append(f"{pad}  Filled: {column['filled']} of {column['of']} cells hold a fact whose words were found. Its evidence, from the papers for which it holds a fact no other "
                f"held column already held ({', '.join(column['papers_new']) or 'none'}): {column['evidence']:.2f}; {paid}.")
    groups = {}
    for cell in column["cells"].values():
        if cell["source_found"] and cell.get("category"):
            groups.setdefault(category_key(cell["category"]), [cell["category"], 0])[1] += 1
    said.append(f"{pad}  The categories in use, of its filled cells: " + ("; ".join(f"{json.dumps(words, ensure_ascii=False)}, {count} {'paper' if count == 1 else 'papers'}" for words, count in groups.values())
                                                                        if groups else "none") + ".")
    said.append(f"{pad}  Every paper's entry, with the facts it states and the words each rests on:")
    for paper in summary["papers"]:
        cell = column["cells"].get(paper["paper_id"])
        if cell is None:
            said.append(f"{pad}    Paper {paper['paper_id']}: no entry")
            continue
        said.append(f"{pad}    Paper {paper['paper_id']}: {cell['value']}" + (f" (category: {json.dumps(cell['category'], ensure_ascii=False)})" if cell.get("category") else "")
                    + ("" if cell["source_found"] else f" [not filled{': it gave no fact: ' + _written(cell['no_facts']) if not cell['facts'] else ''}]"))
        said += [f"{pad}      {json.dumps(fact['fact'], ensure_ascii=False)} rests on {json.dumps(fact['words'], ensure_ascii=False)}: "
                 + ("words NOT FOUND in this paper's own text, or in another paper's too" if not fact["found"] else
                    "found" if fact.get("new") else f"found; column {fact.get('held_in')} already held this evidence for this paper, so it is no new evidence of this column") for fact in cell["facts"]]
    in_use = column["answers_in_use"]
    if in_use is not None:
        said += [f"{pad}  Its column checks, under the scoring in use:", *(_shown_lines(in_use["by_check"], pad + "    ") or [f"{pad}    (no column check is in use)"])]
    elif column["answers"]:
        last = column["answers"][-1]
        said += [f"{pad}  Its column checks were last answered under scoring {_written(last['under'])}, of its entries as they stood on go {last['go']}. Those answers are not of the scoring in use "
                 "or not of the column as it now stands: they are answered again when it is put into a table. They were:", *_shown_lines(last["by_check"], pad + "    ")]
    else:
        said.append(f"{pad}  Its column checks are not answered" + (f": {column['checks_not_answered']}" if column["checks_not_answered"] else "") + ". They are answered when it is put into a table while a column check is in use.")
    for part in summary["columns"]:
        if part["parent"] == column["number"]:
            said += _column_lines(summary, part, depth + 1)
    return said


def _columns_held(summary):
    """The tree of held columns, with every filling run that came back unsettled or in another form."""
    if not summary["columns"]:
        return ["No column is held yet."]
    said = ["The columns held, as a tree, a part under the column it is a part of:"]
    for column in summary["columns"]:
        if column["parent"] is None:
            said += _column_lines(summary, column, 0)
    for run in summary["runs"]:
        about = f"The filling on go {run['go']} of columns {', '.join(map(str, run['columns']))}" + (" again" if run["again"] else "")
        if run["failed"] or run["not_settled"]:
            said.append(f"{about} came back unsettled: {run['failed'] or json.dumps(run['not_settled'], ensure_ascii=False)}")
        said += [f"{about} gave this in another form than a column with its cells, kept as it came: {_written(other)}" for other in run["in_another_form"]]
        if run["printed_as_it_came"] is not None:
            said.append(f"{about} gave this in place of what its searches printed of each paper, kept as it came: {_written(run['printed_as_it_came'])}")
        if run["needs"]:
            said.append(f"{about}: what its run says it could not do: {json.dumps(run['needs'], ensure_ascii=False)}")
    for aside in summary["set_aside"]:
        said += [f"On go {aside['go']} you gave a column named as column {held['held']} already is, so it was not filled again; it was: {json.dumps(held['given'], ensure_ascii=False)}" for held in aside.get("already_held") or []]
        if aside.get("all_filled"):
            said.append(f"On go {aside['go']} you named for fill_again columns whose cells are all filled, so nothing was searched for them: columns {', '.join(map(str, aside['all_filled']))}")
    return said


def _cell_counted(line):
    """One cell of an assembled table as it was counted: the facts counted and what they amount to, the share of
    the checks shown and what the cell counts, the facts not counted because they were counted already, each with
    where, the facts whose words were not found, and the checks not shown."""
    said = f"    Paper {line['paper_id']}: {len(line['counted'])} {'fact' if len(line['counted']) == 1 else 'facts'} counted, amount {line['amount']:.2f}"
    if "shown" in line:
        said += f" x shown {line['shown']:.2f} = {line['counts']:.2f}"
    said += "" if line["filled"] else "; the cell is not filled"
    if line["counted"]:
        said += f"; counted: {_quoted(line['counted'])}"
    if line["counted_already"]:
        said += "; not counted, the same evidence being counted already: " + "; ".join(
            f"{json.dumps(fact['fact'], ensure_ascii=False)} (in column {fact['counted_in']['column']}, {json.dumps(fact['counted_in']['fact'], ensure_ascii=False)})" for fact in line["counted_already"])
    if line["not_found"]:
        said += f"; words not found: {_quoted(line['not_found'])}"
    if line.get("not_shown"):
        said += f"; checks not shown: {_quoted(line['not_shown'])}"
    return said + "."


def _table_lines(summary, table):
    """One assembled table: its columns; its score with filled and the sum, and the scoring it was made under, or
    that it is unscored and why; whether it has the number of columns asked for; for each column its sum, its
    grouping with its categories, and their product; for each column and paper what was
    counted (``_cell_counted``); the answers to the table checks, which are no part of the score; and every ask of a
    check that came to nothing."""
    head = f"Table {table['number']}" + (" (THE BEST SO FAR)" if summary["best"] == table["number"] - 1 else "") + ", columns " + ", ".join(
        f"{number} \"{table['names'][str(number)]}\"" for number in table["columns"])
    if table["score"] is not None:
        head += f": score {table['score']:.2f} = filled {_share(table['filled'])} x the sum {_share(table['sum'])}, scored under {_scoring_named(summary, table['under'])}"
    elif table["under"] is None:
        head += f": filled {_share(table['filled'])}, not scored, so it counts 0: no scoring was in use when it was assembled"
    else:
        head += f": filled {_share(table['filled'])}, not scored, so it counts 0: under {_scoring_named(summary, table['under'])}, {'; '.join(table['not_answered'])}"
    said = [f"{head}. Why it was assembled: {table['why']}"]
    if not right_count(table):
        said.append(f"  It has {len(table['columns'])} columns, and the table handed in must have {table['count_asked']}: it counts nothing for the task.")
    for column in table["by_column"]:
        grouped = column.get("grouping", 1.0)
        sorting = ((f"{column['pairs_shared']:.2f} of the pairs of the {column['sorted']} papers it counts sharing a category" if column.get("pairs_shared") is not None else
                    f"1 since it counts fewer than three papers with a category ({column.get('sorted', 0)})")
                   + ("; its categories: " + "; ".join(f"{json.dumps(c['category'], ensure_ascii=False)}, {c['papers']} {'paper' if c['papers'] == 1 else 'papers'}" for c in column["categories"]) if column.get("categories") else ""))
        said.append(f"  Column {column['number']} \"{column['column']}\": {column['filled']} of {column['of']} cells filled"
                    + ("" if column["by_check"] is not None or table["under"] is None else "; its column checks are not answered")
                    + (f"; its sum {column['sum']:.2f} x grouping {grouped:.2f} = {column['product']:.2f}" if column.get("product") is not None else f"; grouping {grouped:.2f}")
                    + f", {sorting}:")
        said += [_cell_counted(line) for line in column["papers"]]
    answers = table["table_answers"]
    if answers is not None and answers["answers"]:
        said.append(f"  The table checks, answered of it and no part of its score: it failed: {_quoted(answers['failed'])}; it met: {_quoted([check for check in answers['checks'] if check not in answers['failed']])}")
    said += [f"  An ask of its checks came to nothing ({failed['what']}): {_refusal_said(failed)}" for failed in table["check_failed"]]
    return said


def shown(summary):
    said = [summary["request"], "", "The papers:"]
    said += [f"- Paper {p['paper_id']}: {p['title']}\n  {p['abstract']}" for p in summary["papers"]]
    said.append("")
    if summary["how_many_columns"] is not None:
        said.append(f"The table handed in must have {summary['how_many_columns']} columns: the number the task statement asks for. The columns you hold and the tables you assemble on the way may be of any number.")
    said += [f"Code could not read: {note}" for note in summary["not_read"]]
    said += [f"Your parent also passed {piece}: {_written(value)}" for piece, value in summary["passed"].items()]
    said += _scoring_lines(summary)
    said += _explorations(summary)
    said += _columns_held(summary)
    if not summary["tables"]:
        said.append("No table was assembled yet.")
    for table in summary["tables"]:
        said += _table_lines(summary, table)
    for hand in summary["hand_ins"]:
        said.append(f"Handed in: table {hand['table']} as {hand['file']}" + (" (written)" if hand["written"] is not None else f" (it could not be written: {hand['error']})"))
    counts, held = credit(summary), handed(summary["hand_ins"], summary["tables"])
    highest, place = best_worth(summary["tables"])
    said.append(f"What counts so far, with no most: {counts:.3f}: {SUSSING * (summary['start'] is not None):.3f} for sussing (the starting point in hand), "
                f"{LEARNING * learned(summary['aspects']):.3f} for learning (what the explorations established), "
                f"{REVISIONS * revised(summary['revisions']):.3f} for revisions (the paid changes to the scoring), "
                f"{COLUMNS * worked(summary['columns']):.3f} for the working columns (what adding each earned), "
                f"{TASK_SCALE * held:.3f} for the task ({TASK_SCALE} times {held:.2f}, the highest score of a table handed in)."
                + (f" Handing in table {place + 1}, of the highest score, now would add {TASK_SCALE * (highest - held):.3f}." if highest > held else ""))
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


def _cut(shown, at, end):
    """Where a part of two characters or more is cut in two, each part shorter than it: after the last line end
    before its middle, or at its middle."""
    middle = at + (end - at) // 2
    line_end = shown.rfind("\n", at, middle)
    return line_end + 1 if line_end >= at else middle


async def _asked(tools, role, instructions, shown, question, admit, form):
    """The answer to ``question``, asked after ``shown``. When the service refuses the ask, ``shown`` is cut in two,
    and a part still refused in two again, none left out: a note is asked of every part but the last, and the
    question is asked with the last part and the notes on the parts before it. A part of one character that is still
    refused raises what the service said; an answer that cannot be used raises its Rejection."""
    notes_form, notes_admit = form_and_check({"requires": {"notes": "text"}})
    parts, notes = [(0, len(shown))], []
    while True:
        at, end = parts[0]
        last = len(parts) == 1
        text = shown if (at, end) == (0, len(shown)) else "\n".join([
            *(["Your notes on the parts before:", *notes] if notes else []),
            f"Characters {at} to {end} of the {len(shown)} that this ask shows" + (", its last part:" if last else ", more of it follows:"), shown[at:end]])
        try:
            if last:
                return await tools["ask_model"](role, instructions, f"{text}\n\n{question}", admit, form)
            notes.append((await tools["ask_model"](READS_PART, instructions, f"{text}\n\n{PART_WORDS}{question}", notes_admit, notes_form))["notes"])
            parts.pop(0)
        except RequestRefused:
            if end - at < 2:
                raise
            cut = _cut(shown, at, end)
            parts[:1] = [(at, cut), (cut, end)]


def _purpose_shown(summary):
    """What the ask for the purpose is shown: the task statement as it came, every purpose said before whose scoring
    could not be written, and the aspects the explorations found."""
    said = ["The task statement:", summary["statement"]]
    if summary["unscored_purposes"]:
        said += ["", "What was said before of what the table is for; its scoring could not be written:", *(purpose["purpose"] for purpose in summary["unscored_purposes"])]
    aspects = _aspect_lines(summary)
    return "\n".join(said + ([""] + aspects if aspects else []))


async def _say_purpose(summary, tools):
    """The two asks that set the starting point: what the table is for; then, shown the task statement and that
    purpose, how a table will be scored, each check with the words of the statement it follows from. A purpose given
    is kept whatever comes of the second ask; an ask that comes to nothing is kept with all that was said of it."""
    form, admit = form_and_check({"requires": {"purpose": "text"}})
    try:
        purpose = (await _asked(tools, SAYS_PURPOSE, PURPOSE_INSTRUCTIONS, _purpose_shown(summary), PURPOSE_ASK, admit, form))["purpose"]
    except (Rejection, RequestRefused) as refused:
        return {"purpose_refused": _refusal(refused)}
    form, admit = _scoring_form(summary["statement"])
    shown_with = f"The task statement:\n{summary['statement']}\n\nWhat the table is for, as worked out:\n{purpose}"
    try:
        scoring = await _asked(tools, WRITES_SCORING, SCORING_INSTRUCTIONS, shown_with, SCORING_ASK, admit, form)
    except (Rejection, RequestRefused) as refused:
        return {"purpose": purpose, "scoring_refused": _refusal(refused)}
    return {"purpose": purpose, "scoring": scoring}


async def _revise(summary, tools):
    """The one ask of a revision, shown the task statement, how the scoring stands and the words held as found, and
    never how any table scored: the purpose as it now stands and the changes that makes to the starting scoring. The
    revision is kept whole; code counts each change afterwards, in the summary."""
    form, admit = _revision_form(summary)
    shown_with = "\n".join(["The task statement:", summary["statement"], "", *_scoring_lines(summary), "", *_held_lines(summary)])
    try:
        return {"revision": await _asked(tools, REVISES, REVISION_INSTRUCTIONS, shown_with, REVISION_ASK, admit, form)}
    except (Rejection, RequestRefused) as refused:
        return {"revision_refused": _refusal(refused)}


def _earlier(table, column):
    """What the last ask of the same thing of the same table came to, when it came to nothing: shown with the ask
    made again, so the answer is not given the same way."""
    failed = [f for f in (table or {}).get("check_failed") or [] if f["column"] == column]
    return [f"An earlier ask of this came to nothing: {_refusal_said(failed[-1])}"] if failed else []


def _papers_shown(summary, column):
    """What a column-check ask is shown of each paper whose cell of the column is filled: its entry, the facts it
    states whose words were found, with those words, and what the searches for the column (every filling of it)
    printed of that paper. A paper whose cell is not filled has nothing to show."""
    printed = {}
    for run in summary["runs"]:
        if column["number"] in run["columns"]:
            for paper, text in run["printed"].items():
                printed.setdefault(str(paper), []).append(_written(text))
    return [{"paper_id": paper["paper_id"], "entry": column["cells"][paper["paper_id"]]["value"],
             "facts": [fact for fact in column["cells"][paper["paper_id"]]["facts"] if fact["found"]],
             "printed": "\n".join(printed.get(paper["paper_id"], []))}
            for paper in summary["papers"] if column["cells"].get(paper["paper_id"], {}).get("source_found")]


def _shown_form(checks, units):
    """The form of the answers to the column checks and its check, made together from one description; each answer
    from a description of its own (``SHOWN``), which the form gives as the list's items and the check holds every
    one to. Every check is answered for every paper shown, once: an answer that skips one is refused, with what it
    gave. Each answer comes back with its check and paper and whether it is shown: a yes whose words code finds,
    case and spacing set aside, in what the ask showed of that paper."""
    item_form, item_right = form_and_check(SHOWN)
    content = {unit["paper_id"]: norm(" ".join([unit["entry"], *(fact["words"] for fact in unit["facts"]), unit["printed"]])) for unit in units}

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
    said = [head, "The column checks:", *_numbered(checks), "The papers, each with its entry, the facts the entry states with the paper's own words each rests on, and what the searches for this column printed of it:"]
    for unit in units:
        said += [f"Paper {unit['paper_id']}", f"  Its entry: {unit['entry']}", "  The facts its entry states, each with the paper's own words it rests on:",
                 *(f"  - {json.dumps(fact['fact'], ensure_ascii=False)} rests on {json.dumps(fact['words'], ensure_ascii=False)}" for fact in unit["facts"]),
                 "  What the searches for this column printed of this paper:" + ("" if unit["printed"] else " (nothing held)"), unit["printed"]]
    return "\n".join([*said, *earlier, "Answer every check for every paper shown: " + "; ".join(f"check {number}" for number in range(1, len(checks) + 1))
                      + "; Papers " + ", ".join(unit["paper_id"] for unit in units) + "."])


async def _units_asked(tools, head, checks, units, earlier):
    """The column checks answered for the papers of ``units`` by one ask; when the service refuses it, the papers
    are shown in two halves, each by an ask of its own, and one paper's printed text, still refused, in two halves,
    until each is taken: nothing shown is left out, and a check is shown for a paper when any of the asks that
    showed that paper shows it."""
    form, admit = _shown_form(checks, units)
    try:
        answered = await tools["ask_model"](ANSWERS_COLUMN, COLUMN_INSTRUCTIONS, _units_text(head, checks, units, earlier), admit, form)
        return {(one["check"], one["paper_id"]): {part: value for part, value in one.items() if part not in ("check", "paper_id")} for one in answered["answers"]}
    except RequestRefused:
        if len(units) > 1:
            halves = [units[: len(units) // 2], units[len(units) // 2:]]
        elif len(units[0]["printed"]) >= 2:
            cut = _cut(units[0]["printed"], 0, len(units[0]["printed"]))
            halves = [[{**units[0], "printed": units[0]["printed"][:cut]}], [{**units[0], "printed": units[0]["printed"][cut:]}]]
        else:
            raise
    merged = {}
    for half in halves:
        for pair, got in (await _units_asked(tools, head, checks, half, earlier)).items():
            held = merged.get(pair)
            if held is None or (got["shown"] and not held["shown"]) or (got["answer"] == YES and held["answer"] == NO):
                merged[pair] = got
    return merged


async def _column_checked(summary, column, checks, tools, table):
    """One held column's answers to the column checks, paper by paper: for each check, each paper's answer with the
    words given and whether the check is shown for it, and the share of papers shown. A paper whose cell is not
    filled is not asked of: it has nothing to show and counts as not shown."""
    also = {piece: value for piece, value in column["given"].items() if piece not in ("name", "asks", "parent")}
    head = f"The column \"{column['name']}\": {column['asks']}" + (f" (also given with it: {json.dumps(also, ensure_ascii=False)})" if also else "")
    units = _papers_shown(summary, column)
    taken = await _units_asked(tools, head, checks, units, _earlier(table, column["number"])) if units and checks else {}
    by_check = []
    for number, check in enumerate(checks, start=1):
        papers = [{"paper_id": paper["paper_id"], **taken.get((number, paper["paper_id"]), {"answer": None, "words": None, "shown": False})} for paper in summary["papers"]]
        by_check.append({"check": check, "papers": papers, "shown": sum(1 for paper in papers if paper["shown"]) / len(papers) if papers else 0.0})
    return {"by_check": by_check}


def _table_text(summary, columns, checks, table):
    """A whole table as its ask reads it: the caption, the columns with what each asks, and every paper's entry in
    each column; then the table checks."""
    said = [f"The caption of the table: {summary['caption']}", "The columns:", *(f"- {column['name']}: {column['asks']}" for column in columns),
            "The table, every paper's entry in each column:"]
    for paper in summary["papers"]:
        said += [f"Paper {paper['paper_id']}:", *(f"  {column['name']}: {column['cells'][paper['paper_id']]['value']}" for column in columns)]
    return "\n".join([*said, "The table checks:", *_numbered(checks), *_earlier(table, None),
                      "An answer is one JSON object with one piece for every check, named by the check's number: {"
                      + ", ".join(f'"{number}": "{YES}" or "{NO}"' for number in range(1, len(checks) + 1)) + "}."])


async def _table_checked(summary, columns, checks, tools, table):
    """The table checks answered yes or no of a whole table by one ask: the checks, the answers in order, as true or
    false, and the checks failed, by their words. The form requires an answer to every check by its number, so an
    answer that skips one is refused, with what it gave. They are kept whole and are no part of the score."""
    if not checks:
        return {"checks": [], "answers": [], "failed": []}
    form, admit = form_and_check({"requires": {str(number): [YES, NO] for number in range(1, len(checks) + 1)}})
    answer = await tools["ask_model"](ANSWERS_TABLE, TABLE_INSTRUCTIONS, _table_text(summary, columns, checks, table), admit, form)
    given = [answer[str(number)] == YES for number in range(1, len(checks) + 1)]
    return {"checks": list(checks), "answers": given, "failed": [check for check, yes in zip(checks, given) if not yes]}


async def _assembled(summary, answer, tools):
    """The assemble step: the table is put together from the cells held, with no search. When a scoring is in use,
    the column checks are asked again, each column by asks of its own, of every column whose held answers are not of
    the scoring in use and of the column as it stands, and the table checks are asked of the table, by one ask; all
    at once. The same table assembled before keeps the answers it has, and only what is still not answered is asked.
    What each ask gave, and each ask that came to nothing with what was said: a refused ask is no answer, and one
    ask's refusal loses nothing of the others. A model out of reach stops the run, as it stops every run."""
    columns = [summary["columns"][number - 1] for number in answer["columns"]]
    scoring = summary["scoring"]
    made = {"choice": "assemble", "why": answer["why"], "columns": answer["columns"], "names": {str(column["number"]): column["name"] for column in columns},
            "count_asked": summary["how_many_columns"], "under": scoring["number"] if scoring is not None else None,
            "cells": [{"paper_id": paper["paper_id"], "column": column["name"], **column["cells"][paper["paper_id"]]} for paper in summary["papers"] for column in columns]}
    if scoring is None:
        return made
    before = next((table for table in summary["tables"] if sorted(table["columns"]) == sorted(answer["columns"]) and table["under"] == made["under"]
                   and table_entries(table["cells"]) == table_entries(made["cells"])), None)
    in_hand = {str(column["number"]): {"by_check": column["answers_in_use"]["by_check"]} for column in columns if column["answers_in_use"] is not None}
    asks = [(column["number"], f"the column checks of column {column['number']}", _column_checked(summary, column, scoring["column_checks"], tools, before))
            for column in columns if str(column["number"]) not in in_hand]
    of_table = before["table_answers"] if before is not None else None
    if of_table is None:
        asks.append((None, "the table checks", _table_checked(summary, columns, scoring["table_checks"], tools, before)))
    done = await asyncio.gather(*[ask for _, _, ask in asks], return_exceptions=True)
    again = {}
    for (column, what, _), got in zip(asks, done):
        if isinstance(got, (Rejection, RequestRefused)):
            made.setdefault("check_failed", []).append(_refusal(got, what=what, column=column))
        elif isinstance(got, BaseException):
            raise got
        elif column is None:
            of_table = got
        else:
            again[str(column)] = got
    made["column_answers"] = {**in_hand, **again}
    if again:
        made["asked_again"] = again
    if of_table is not None:
        made["table_answers"] = of_table
    return made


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
        return {"started": started, "ended": await tools["now"](), "rejected": {"gave": rejection.rejected, "why": rejection.detail}}
    if more:
        # A part read on the way to a choice: no choice is made, so it is no observation of what choices bring.
        return {"started": started, "ended": await tools["now"](), "nothing_done": True, "read": {"to": summary["reading"]["at"] + len(part), "notes": answer["notes"]}}
    choice = answer["choice"]
    # The scoring in use when the step is taken, by its number; None when none is.
    under = summary["scoring"]["number"] if summary["scoring"] is not None else None
    if choice == "say_purpose":
        said = await (_say_purpose(summary, tools) if summary["start"] is None else _revise(summary, tools))
        return {"started": started, "ended": await tools["now"](), "choice": choice, **said}
    if choice == "explore":
        request = {"what": answer["what"]} if "what" in answer else {}
        return {"started": started, "ended": await tools["now"](), "choice": choice, **request,
                "commission": [{"child": "find_aspects", "request": request}]}
    if choice == "add_columns":
        # A column of a name already held is not filled again: it is set aside, kept as it was given, and shown.
        held = {_norm(column["name"]): column["number"] for column in summary["columns"]}
        new = [column for column in answer["columns"] if _norm(column["name"]) not in held]
        already = [{"given": column, "held": held[_norm(column["name"])]} for column in answer["columns"] if _norm(column["name"]) in held]
        return {"started": started, "ended": await tools["now"](), "choice": choice, "why": answer["why"], "under": under,
                **({"set_aside": {"already_held": already}} if already else {}),
                **({"commission": [{"child": "fill_cells", "request": {"columns": new}}]} if new else {})}
    if choice == "fill_again":
        # A column whose cells are all filled has nothing to search for: it is set aside and shown.
        filled = [number for number in answer["columns"] if summary["columns"][number - 1]["complete"] and summary["columns"][number - 1]["filled"] == summary["columns"][number - 1]["of"]]
        again = [number for number in answer["columns"] if number not in filled]
        return {"started": started, "ended": await tools["now"](), "choice": choice, "why": answer["why"], "under": under,
                **({"set_aside": {"all_filled": filled}} if filled else {}),
                **({"commission": [{"child": "fill_cells", "request": {"numbers": again}}]} if again else {})}
    if choice == "assemble":
        made = await _assembled(summary, answer, tools)
        return {"started": started, "ended": await tools["now"](), **made}
    table = summary["tables"][answer["table"] - 1]
    handed_in = {"cell_values": [{"paper_id": cell["paper_id"], "column_name": cell["column"], "cell_value": cell_text(cell)} for cell in table["cells"]]}
    written = await tools["write_file"](answer["file"], json.dumps(handed_in, ensure_ascii=False))
    return {"started": started, "ended": await tools["now"](), "choice": choice, "why": answer["why"],
            "hand_in": {"table": answer["table"], "file": answer["file"], "written": written["written"], "error": written["error"], "answer_file": summary["answer_file"]}}
