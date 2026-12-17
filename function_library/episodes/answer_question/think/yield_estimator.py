from function_library.yield_estimators.stop_rules import finite_target

RULE = finite_target(target=1.0)
FORMULA, SETTINGS, fit, should_stop = RULE.FORMULA, RULE.SETTINGS, RULE.fit, RULE.should_stop
