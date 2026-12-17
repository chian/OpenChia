"""When another go is not worth making: the library's ready rule for an open search (the accumulation kind, for a
credit with no most), with what a hand-in waiting to be made would add.

Credit has no most (credit.py). It is four shares that each have one, 0.30 together (sussing 0.05, learning 0.10,
revisions 0.05, working columns 0.10), and a task part that has none: 0.25 times the highest score of a table handed
in that has the number of columns asked for. A score is what a table's columns establish from the papers, each times
how well it sorts them into groups: filled x the sum over its columns of grouping x the sum over the column's cells
of amount x shown, amount log2(1 + the cell's facts whose words were found and are not counted already in the
table), shown the share of the column checks shown for that paper's entry, grouping 4 p (1 - p), p the share of the
pairs of the column's papers that have the same category. One score point is one cell with one fact and every check
shown, in a column of grouping 1 in a table with every cell filled, and counts 0.25. A rule that needs a
most (finite_target, bounded_quality) cannot be used: no table is the most there is, and a table that establishes
more always counts more. open_search needs none: it stops by what goes have been bringing, expected_next_gain =
(initial_expectation + gained) / (1 + goes counted), and not by how near the credit is to anything.

score_resolution 0.25 is the smallest gain worth one more go: one score point, the unit of the scale, which is the
most a single cell's first fact can add. The run goes on while its goes have brought that on average, so every score
point a handed-in table adds pays for one more go: a round of three goes (columns added or filled again, a table
assembled, the table handed in) pays for itself when the new table establishes three points more than the best
handed in, which is three more facts shown in columns of grouping 1, and a run whose new tables go on adding that does not end. The goes that
earn only a small share (the starting point, 0.05; an exploration, about 0.04 to 0.08; a column added, about 0.01 to
0.03; a paid change, about 0.01) pay for a fifth of a go or less each, so none of them by itself keeps the run going.

initial_expectation 2.5 is ten score points, about the whole plain table of the smallest tasks (ten cells, each one
fact with every check shown: 9.6 points when each column sorts the five papers three and two), hoped of a first
table before any go is seen. It stands for one go, so it sets how many
goes that add nothing the run stands: 2.5 / 0.25 - 1 = 9, and the tenth ends it. Nine is what a run needs to reach
its first table handed in (a purpose, one or two explorations, the starting columns, a filling again or two, an
assembly, a hand-in) with some to spare. After that the run has made as many goes as its gains pay for, plus those
nine: when the tables stop adding facts, the goes that add nothing use them up and the run ends. A run that has
gained more has more goes paid for when it stops gaining, which is the accumulation formula: what the goes brought
so far is what the next is expected to bring.

A hand-in waiting, of a table of the number of columns asked for that scores higher than any handed in, is a gain an
available step would bring for sure: 0.25 times the difference. It is added to what the next go is expected to
bring, weighed by how readily the model has taken a hand-in when one was waiting: (hand_in_hope + taken) / (1 +
offered), where offered counts the goes made while a hand-in would have added credit and taken those of them that
handed a table in and added credit; hand_in_hope, standing for one such go, is 1.0, so a hand-in waiting is first
counted whole, and the run does not stop while a hand-in would add what a go is worth. A model that passes one over
again and again weighs it less each go, so it does not keep the run going without end.

Every go counts as one go, since the task names no time limit: a go that took long is no sign that nothing more
will come, so the record is handed to the fit with each go's seconds taken out, and a long child run counts as one go
like a table assembled or a hand-in. Worked out by this file's own fit: with nothing gained at all the run ends after
10 goes; a purpose and an exploration and then no column ever filled, after 10; a purpose, an exploration, starting
columns, a first table of 6 points handed in on go 5, then goes that add nothing, after 16 (of 3 points, after 13; of
12, after 22; of 20, after 30); after a first table of 6, rounds of three goes that each hand in a table 1 point
better, after 21; rounds that each add 3 points or more, not while they do; three rounds that each add 3 and then
none, after 25."""


from .credit import TASK_SCALE, best_worth, handed
from .messages.internal_summary import tables_assembled
from .support.stop_rules import ROUNDING, observations, open_search

SEARCH = open_search(initial_expectation=2.5, score_resolution=0.25)
SETTINGS = {**SEARCH.SETTINGS, "hand_in_hope": 1.0}
FORMULA = (
    SEARCH.FORMULA
    + " Added to expected_next_gain (and upper) is what a hand-in waiting would add: waiting = 0.25 (credit.TASK_SCALE) "
    "times the highest score of an assembled table of the number of columns asked for, as credit counts a table "
    "handed in (credit.best_worth, from the record's outcomes: a score is filled x the sum over the columns of "
    "grouping x the sum over the column's cells of amount x shown, it has no most, and an unscored table counts 0), less the highest score of such a table handed in so far "
    "as the answer (credit.handed, from the record's outcomes), and 0 when that is not above 0; "
    "weighed by take = (hand_in_hope + taken) / (1 + offered), offered the observations at whose start waiting was "
    "above 0 and taken those of them that handed a table in and whose credit_after is above their credit_before (a step of another kind made then is no hand-in taken). Stop when expected_next_gain, "
    "with it, is below score_resolution; initial_expectation and score_resolution are in the credit's units, which "
    "have no most: one cell with one fact and every check shown, in a column of grouping 1, counts 0.25 (hand_in_hope a share, standing for one "
    "offer). Every go counts as one go, because the task names no time limit: the record is handed to the fit "
    "with each go's seconds taken out."
)


def _waiting(outcomes):
    tables = tables_assembled(outcomes)
    waiting = TASK_SCALE * (best_worth(tables)[0] - handed([outcome["hand_in"] for outcome in outcomes if "hand_in" in outcome], tables))
    return waiting if waiting > ROUNDING else 0.0


def fit(record, settings):
    # The task names no time limit, so a go that took long is no sign that nothing more will come: each go counts
    # as one.
    fitted = SEARCH.fit([{key: value for key, value in entry.items() if key != "seconds"} for entry in record], settings)
    if not fitted["fitted"]:
        return {**fitted, "waiting": None, "take": None}
    outcomes = [entry["outcome"] for entry in record]
    observed = {id(entry) for entry in observations(record)}
    offered = taken = 0
    for place, entry in enumerate(record):
        if id(entry) in observed and _waiting(outcomes[:place]) > 0:
            offered += 1
            taken += entry["outcome"].get("choice") == "hand_in" and float(entry["credit_after"]) > float(entry["credit_before"])
    waiting = _waiting(outcomes)
    take = (settings["hand_in_hope"] + taken) / (1 + offered)
    expected = fitted["expected_next_gain"] + take * waiting
    return {**fitted, "expected_next_gain": expected, "upper": expected, "search_part": fitted["expected_next_gain"],
            "waiting": waiting, "take": take, "offered": offered, "taken": taken}


def should_stop(fit_result, settings):
    return bool(fit_result["expected_next_gain"] < settings["score_resolution"])
