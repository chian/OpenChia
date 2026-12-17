from function_library.yield_estimators.stop_rules import bounded_quality

# Credit nears 1 as aspects and the papers they are found in are added, and a run never reaches it. A go is worth
# making while it may still add 0.02, about what a new aspect found in one paper adds with seven aspects held in every
# paper. A search or a read that comes to nothing adds 0 and narrows the band a little, so a run whose searches keep
# coming to nothing ends by this rule.
RULE = bounded_quality(most=1.0, continuation_cost=0.02)
FORMULA, SETTINGS, fit, should_stop = RULE.FORMULA, RULE.SETTINGS, RULE.fit, RULE.should_stop
