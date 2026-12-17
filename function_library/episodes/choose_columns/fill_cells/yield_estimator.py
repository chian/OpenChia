from function_library.yield_estimators.stop_rules import bounded_quality

# Credit is the share of the cells filled and of the columns whose checks are answered, so its most is 1, where nothing
# is left and the run ends at once. A go is worth making while it may still add 0.01, one more cell of a commission of
# sixty; a cell not filled is not lost to the parent, which can have the column filled again. A search or a read earns
# nothing of itself: the band of a run that has gained nothing yet stays wide, so those made before the first fill do
# not end it.
RULE = bounded_quality(most=1.0, continuation_cost=0.01)
FORMULA, SETTINGS, fit, should_stop = RULE.FORMULA, RULE.SETTINGS, RULE.fit, RULE.should_stop
