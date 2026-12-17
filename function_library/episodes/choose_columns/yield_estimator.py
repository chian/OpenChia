from function_library.yield_estimators.stop_rules import open_search

# Credit has no most: a table that establishes more is always worth more, so no rule that needs one fits, and the run
# ends by what its goes have been bringing: (initial_expectation + gained) / (1 + goes) against score_resolution.
# score_resolution 0.25 is the smallest gain worth one more go: one cell with one fact and every check shown, in a
# column that sorts the papers evenly. So each such cell a better table adds pays for one more go, and a round of two
# goes (columns added or filled again, a table assembled) pays for itself when the new table establishes two more.
# initial_expectation 2.5 is ten of those, about a whole plain table of five papers and two columns, hoped of the run
# before any go is seen: it lets nine goes that add nothing pass, what a first table needs with some to spare.
# Handing in is done by code on the go that assembles the table, so credit holds each gain as soon as it is made and
# the rule needs nothing added for a table that waits.
RULE = open_search(initial_expectation=2.5, score_resolution=0.25)
FORMULA, SETTINGS, fit, should_stop = RULE.FORMULA, RULE.SETTINGS, RULE.fit, RULE.should_stop
