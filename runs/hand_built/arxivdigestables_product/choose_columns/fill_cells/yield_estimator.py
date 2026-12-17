"""When another go is not worth it: the library's ready rule for a quality whose most is declared, here 1, which a
run need not reach (a cell may rightly state no fact that its paper's words show).

The credit (credit.py) is 0.6 times the share filled of the cells that were to fill when the run began, plus 0.4
times the share of the columns whose checks are answered of the column as it stands; for a run given no scoring, the
share filled alone. It is the best the run has stood at, so it only climbs and the fit sees no loss to win back. A
run that fills every cell and has every column's checks answered stands at 1, where nothing is left and the rule ends
it at once: with a listing, a search, a fill of every cell and a check, after 4 goes; a run given no scoring that
fills every cell, after 3.

continuation_cost 0.01 is set on that scale, by what one more piece of progress is worth there. One more cell
filled adds 0.6 / the cells to fill: 0.06 in a commission of 10 cells (two columns, five papers), 0.02 in one of 30,
0.01 in one of 60. One more column's checks answered adds 0.4 / the columns given: 0.13 of three. So 0.01 is one
more cell of a commission of sixty: a go is worth making while the next go may still bring that, and the run ends
when even the upper bound of the next go's gain is below it. A cell this run cannot fill is not lost to its parent,
which can have the column filled again later. A search earns nothing of itself; the band of a run that has gained
nothing yet stays wide, so searches made before the first fill do not end it. Worked out with goes of the same
length: nothing gained, the run ends after 28 goes; a fill of three cells in four and a check, then nothing, after
26; a fill of every cell whose checks are refused at every go after it, after 26; a run given no scoring that fills
three cells in four, then nothing, after 25."""


from .support.stop_rules import bounded_quality

RULE = bounded_quality(most=1.0, continuation_cost=0.01)
SETTINGS, should_stop = RULE.SETTINGS, RULE.should_stop
FORMULA = RULE.FORMULA + (" Every go counts as one go, because the task names no time limit: the record is handed "
                          "to the fit with each go's seconds taken out.")


def fit(record, settings):
    # The task names no time limit, so a go that took long is no sign that nothing more will come: each go counts
    # as one.
    return RULE.fit([{key: value for key, value in entry.items() if key != "seconds"} for entry in record], settings)
