import math
import os

# The four shares that have a most, 0.30 together, and what one unit of a handed-in table's score counts: the task
# part has no most.
SUSSING, LEARNING, REVISIONS, COLUMNS = 0.05, 0.10, 0.05, 0.10
TASK_SCALE = 0.25
# What every change from the starting scoring carries, and its evidence must be above: the pull of the starting point.
CHANGE_PENALTY = 0.5
# What adding a column carries, by what the column is: a starting column, a part of a held column, a replacement.
STARTING_PENALTY, PART_PENALTY, REPLACEMENT_PENALTY = 0.0, 0.1, 0.6
# A column that names a parent is charged as a part when its lineage is over this share of the papers.
PART_LINEAGE = 0.5


def amount(facts):
    """What a cell counts for the facts it establishes: log2(1 + n), n its facts whose words code found in the
    paper's own text and that are not counted already in the table. One fact counts 1, two 1.58, three 2, seven 3:
    more facts always count more, with no ceiling, and each adds less than the one before, so a cell does not win
    simply by quoting more."""
    return math.log2(1 + facts)


MEANING = (
    "How far the run has come, from 0 with no most. It is the sum of four shares that each have a most (0.30 "
    "together) and a task part that has none: the work is open-ended, a table whose columns establish more of what "
    "the papers say, and sort them into groups as well, is worth more, and nothing is taken off for more. The task's own score is the table handed in; what "
    "the table is for, what the papers say, the revisions of the scoring and the columns held are not part of that "
    "score, and they are paid because they are progress toward a table that scores. Two things are kept apart: a "
    "penalty bears only on what adding a column or changing the scoring earns; a table's score alone decides which "
    "columns make the table handed in. "
    "Sussing, 0.05: once the starting point is in hand, the purpose first said (what a table with this caption is "
    "for) and the scoring written from it; a purpose whose scoring could not be written earns nothing yet. The "
    "starting scoring rests on the task's own words: each check was written with the words of the task statement it "
    "follows from, and it is in the starting scoring only when code finds those words in the statement; a check "
    "whose words do not stand there is kept, is not used, and can be added later like any other change, paid by "
    "papers' words. "
    "Learning, 0.10: how far the explorations have established the papers' aspects, 0.10 times 1 - 0.5^(W / 2), W "
    "the sum over the aspects found of 1 - 0.5^n, n the papers that have something on the aspect and whose words on "
    "it an exploration found in what a search printed of that paper: each further paper and each further aspect adds "
    "less. "
    "Revisions, 0.05: the scoring may be revised as often as the model likes, and what keeps it from being fitted to "
    "the tables already made is the pull of the starting point: every change from the starting scoring (a check "
    "added, reworded or dropped) carries the same penalty, 0.5, and only evidence from the papers pays it. A "
    "change's evidence is 1 - 0.5^n, n the papers whose own words it rests on, each a quote that code holds as found "
    "for that paper (in an exploration's aspects or a fact of a filled cell); a quote code does not hold counts for "
    "nothing, and how tables scored is never evidence. A change is paid when its evidence is above the penalty. The "
    "penalty is 0.5 because one paper's words give exactly 0.5, which is not above it: a comparison table sets "
    "papers side by side, so what one paper alone says is no ground for changing what every table is scored by; two "
    "papers give 0.75, 0.25 beyond the penalty, and no number of papers gives more than 0.5 beyond it. The share is "
    "0.05 times 1 - 0.5^R, R the sum over the paid changes of evidence less penalty, each difference from the "
    "starting scoring counted once (a starting check changed again, or the same check added again, counts by the "
    "best of its paid changes); a change not paid, and one that puts a check back to its starting words, earn "
    "nothing. A change not paid when it was said is paid once words found later carry it, and a change once paid "
    "stays paid. The scoring in use, by which tables are scored, is the starting scoring with the paid changes "
    "applied. "
    "Working columns, 0.10: every column held earns by the evidence it brought beyond the penalty for adding it. A "
    "column's evidence is 1 - 0.5^n, n the papers for which it holds at least one fact, its words found in that "
    "paper's own text, whose words were not already held as a fact of another held column for that paper when the "
    "cell was filled (the same words, words inside them, or words that contain them are the same evidence). A column "
    "that restates what another column already holds therefore has no evidence and earns nothing, as a part or as a "
    "replacement, and a part earns by the facts it establishes that its parent's cells did not hold. A column's "
    "progress is its evidence less its penalty, and 0 when the evidence is not above the penalty (the column is then "
    "not paid; it is kept and can still be put into a table). The penalty is by what the column is, counted by code. "
    "A starting column, one of those of the first add_columns go, carries none: it is the starting point. A column "
    "that names a held column as its parent is a part of it when, for a paper, the words a fact of its entry rests "
    "on stand in what the searches for the parent printed of that paper or in the parent's own entry for that paper; "
    "its lineage is the share of papers for which that holds, and it is charged as a part, penalty 0.1, once its "
    "lineage has been over one half, so that it draws on what its parent drew from most of the papers: a part earns "
    "nearly its whole evidence. Any other later column is a replacement, a move away from the starting point, "
    "penalty 0.6: one paper's words (0.5) earn it nothing, two papers' (0.75) a little, and it never earns more than "
    "0.4, so a wholesale change has to be carried by several papers' words and still earns less than a part does. "
    "The share is 0.10 times 1 - 0.5^(P / 2), P the sum of the held columns' progress: every two columns' worth of "
    "full progress halves what is left. "
    "Task, with no most: 0.25 times the highest score of a table handed in as the answer file the task statement "
    "names (each file a table is handed in as, when code could not read which file is the answer), among the tables "
    "of the number of columns the task statement asks for (when code read that number); a table of another number "
    "can be assembled and scored and counts nothing here. A table's score is what its columns establish from the "
    "papers, each times how well it sorts them into groups, counted when it is assembled from held columns, by the "
    "scoring in use then: score = filled x the sum over its columns of grouping x the sum over the column's cells "
    "of amount x shown. A column earns by what it establishes from the papers times how well it sorts them into "
    "groups: a column where each paper has its own category, or all have the same, earns nothing however much it "
    "quotes, and a column is worth most when about half the pairs of papers share a category. A cell holds an "
    "entry, the category its paper falls into on the column, and the distinct facts the entry states, each with the "
    "paper's own words it rests on. grouping is 4 x p x (1 - p), p the share of the pairs of the column's papers "
    "that have the same category, the papers being those whose cell in the column counts at least one fact and "
    "names a category, their categories compared with case and spacing set aside; with fewer than three such "
    "papers it is 1. amount is log2(1 + n), n the cell's facts whose words code found in that paper's "
    "own text and that are not already counted in the table: a first fact counts 1, and each further fact adds less "
    "than the one before, without end, so stating more always counts more and a cell does not win simply by quoting "
    "more. Each piece of evidence counts once across a table: a fact whose words are the same as, lie inside, or "
    "contain the words of a fact already counted for that paper in that table, in whichever column, counts nothing "
    "again; facts are counted in the table's column order, then in the order given. shown is the share of the column "
    "checks in use that are shown for that paper's entry: a check is asked of the entry, and a yes counts only when "
    "it carries the paper's own words and code finds them in what was shown of that paper (its entry, its facts' "
    "words, and what the searches for the column printed of it); a yes whose words are not found, or that gives "
    "none, counts as not shown. filled is the share of the table's cells that hold at least one fact whose words "
    "were found: the papers a column cannot be filled for cost the whole table. The table checks are answered of "
    "every assembled table and kept whole with it, and they steer the next choice; they are not in the score, "
    "because an answer to one is a reading of the table that nothing from the papers verifies yet. Code only counts; "
    "what a check asks was written from the purpose. A table that is unscored (no column check was in use, or a "
    "column's checks could not be answered) counts 0. A table keeps the score it was given, and scores made under "
    "different scorings are not on one scale. The scale is 0.25 so that one cell with one fact and every check "
    "shown, in a column of grouping 1 in a table with every cell filled, counts 0.25: the smallest table a task can "
    "ask for, two papers and two columns, is then worth 1.0 when it is plain (every cell one fact, every check "
    "shown; with two papers a column's grouping is 1), over three times the four shares together, and a plain table "
    "of five papers and four columns 4.8 when each column sorts the papers three and two (four of the ten pairs "
    "share a category, grouping 0.96), and 0 when each column gives every paper its own category; the task part is "
    "by far the most because it is what the task counts. "
    "Learning and working columns are each paid enough that an exploration that finds aspects in the papers' own "
    "words, and a column filled from them, are worth a go; revisions and sussing are small shares for single steps. "
    "The credit is the best established so far and never falls, whatever is said or tried later: a purpose said "
    "again, an aspect found again, a change said again, a column that restates another, a table assembled and not "
    "handed in, and a table handed in that scores no higher than the best handed in add nothing and take nothing "
    "back."
)


def same_file(one, other):
    return os.path.normpath(one) == os.path.normpath(other)


def right_count(table):
    """Whether a table has as many columns as the task statement asks for; True when code read no number."""
    return table.get("count_asked") is None or len(table["columns"]) == table["count_asked"]


def worth(table):
    """What a table counts for the task part: its score, which has no most; 0 when it is unscored or is not of the
    number of columns the task statement asks for."""
    return (table.get("score") or 0.0) if right_count(table) else 0.0


def best_table(tables):
    """The place (from 0) of the best table: of the assembled tables of the number of columns asked for, the one of
    the highest score, an unscored one counting 0, the first of the highest; None when there is no such table. The
    one reading of which table is the best: the summary, the view, the report, the credit and the stop rule all take
    it from here."""
    counted = [index for index, table in enumerate(tables) if right_count(table)]
    return max(counted, key=lambda index: (worth(tables[index]), -index)) if counted else None


def best_worth(tables):
    """The highest that handing in a table could count, and the place of that table; (0.0, None) when there is none."""
    index = best_table(tables)
    return (0.0, None) if index is None else (worth(tables[index]), index)


def learned(aspects):
    """1 - 0.5^(W / 2), W the sum over aspects of 1 - 0.5^n, n the papers an aspect counts (``papers_with_words``)."""
    held = sum(1.0 - 0.5 ** len(aspect["papers_with_words"]) for aspect in aspects)
    return 1.0 - 0.5 ** (held / 2.0)


def evidence(papers):
    """The evidence of the words of ``papers`` distinct papers: 1 - 0.5^n. Of a change to the scoring, the papers
    whose held words it rests on; of a column, the papers for which it holds a fact no other held column held."""
    return 1.0 - 0.5 ** papers


def papers_to_pay(penalty):
    """The fewest papers whose words carry something that has ``penalty``: the least n whose evidence is above it."""
    return math.floor(math.log(1.0 - penalty) / math.log(0.5)) + 1


def penalty_of(kind):
    """The penalty for adding a column, by what code counted it as: starting, part or replacement."""
    return {"starting": STARTING_PENALTY, "part": PART_PENALTY, "replacement": REPLACEMENT_PENALTY}[kind]


def revised(revisions):
    """1 - 0.5^R, R the sum over the paid changes of evidence less penalty, each difference from the starting scoring
    (a change's "target") counted once, by the best of the paid changes that make it."""
    beyond = {}
    for revision in revisions:
        for change in revision["changes"]:
            if change["paid"]:
                beyond[change["target"]] = max(beyond.get(change["target"], 0.0), change["evidence"] - CHANGE_PENALTY)
    return 1.0 - 0.5 ** sum(beyond.values())


def worked(columns):
    """1 - 0.5^(P / 2), P the sum of the held columns' progress (each its evidence less its penalty, and not below 0)."""
    return 1.0 - 0.5 ** (sum(column["progress"] for column in columns) / 2.0)


def handed(hand_ins, tables):
    """The highest score of a table handed in as the answer, as the task part counts it (before its scale). A
    hand-in says, as code read it then, which file is the answer; when code read none, each file counts."""
    counted = [h for h in hand_ins if h["written"] is not None and (h.get("answer_file") is None or same_file(h["file"], h["answer_file"]))]
    return max((worth(tables[h["table"] - 1]) for h in counted), default=0.0)


def shares(start, aspects, revisions, columns):
    """The sussing, learning, revisions and working-columns shares, as they count in the credit."""
    return SUSSING * (start is not None) + LEARNING * learned(aspects) + REVISIONS * revised(revisions) + COLUMNS * worked(columns)


def credit(summary):
    return shares(summary["start"], summary["aspects"], summary["revisions"], summary["columns"]) + TASK_SCALE * handed(summary["hand_ins"], summary["tables"])
