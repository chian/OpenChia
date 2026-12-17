from function_library.yield_estimators.stop_rules import bounded_quality

# Credit is 1 - 0.5^n over n papers that show the need, so its most is 1 and a run never reaches it. A go is worth
# making while it may still add 0.02: less than a fifth paper that shows the need directly adds (0.5^5 = 0.031) and
# more than a sixth adds (0.5^6 = 0.016); goes of equal length that add nothing end a run after about
# 16. The certainty band is the rule's own (alpha 0.05).
RULE = bounded_quality(most=1.0, continuation_cost=0.02)
FORMULA, SETTINGS, fit, should_stop = RULE.FORMULA, RULE.SETTINGS, RULE.fit, RULE.should_stop
