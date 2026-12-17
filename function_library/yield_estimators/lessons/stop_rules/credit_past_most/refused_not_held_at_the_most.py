LESSON = {'topic': 'Why a credit past the declared most is refused rather than held at the most, the check that finds '
          'it first, and the one rounding allowed',
 'use_when': 'a credit can come out a hair above its most from adding floats, or a designer is tempted to '
             'cap credit at the target so the stop rule does not fail',
 'files': ('credit.py', 'yield_estimator.py'),
 'says': 'finite_target and bounded_quality never change a credit to fit their most: a credit past the '
         'declared most is a violation and the run stops there, and a check finds it before a run. So the '
         'rule refuses it, in its own words: either the credit is wrong (credit.py gives more than the most '
         "it can be) or the declared most is wrong. The library's completion estimator they are made of says "
         'the same of itself: credits are never bounded, clamped or rescaled, and a history outside the '
         'declared range raises. The fix is in credit.py or in the number given to the rule, never a cap. '
         "credit_past_most is that check: it reads a folder's scripted goes, their credit read by its own "
         'credit.py, before any real run, and answers share 1.0 when every credit is within the most, 0.0 '
         'when one is not (with the first such go and lines in words), and None when the settings declare no '
         "most. It reads each go's credit_before and credit_after in order and stops at the first credit "
         'outside; a credit that is not a number is passed over, and it does not leave out a go whose '
         'outcome says nothing_done, which the rule itself never reads. The one allowance is ROUNDING, a '
         'billionth of the most: twenty parts of 0.05 added one at a time make 1.0000000000000002, which is '
         'rounding and no credit above the most, so a credit within a billionth outside 0 to the most is '
         'read as the edge it was meant to reach, by the rule and by the check alike. It is a tolerance '
         "inside the rule's own checking, the same the library's forecast estimator (FRACTION_TOLERANCE in "
         'yield_control) gives a share of its max potential, and takes no decision from an Episode.',
 'shows': 'from function_library.yield_estimators.stop_rules import ROUNDING, credit_past_most, '
          'finite_target\n'
          '\n'
          'RULE = finite_target(target=1.0)\n'
          'summed = 0.0\n'
          'for _ in range(20):\n'
          '    summed += 0.05\n'
          'assert summed > 1.0 and summed - 1.0 < ROUNDING\n'
          'fitted = RULE.fit([{"credit_before": 0.0, "credit_after": summed, "seconds": 1.0, "outcome": '
          '{}}], RULE.SETTINGS)\n'
          'assert fitted["left"] == 0.0 and RULE.should_stop(fitted, RULE.SETTINGS) is True\n'
          'assert credit_past_most([{"go": 1, "credit_before": 0.0, "credit_after": summed}], '
          'RULE.SETTINGS)["share"] == 1.0\n'
          'below = credit_past_most([{"go": 1, "credit_before": -0.5, "credit_after": 0.2}], RULE.SETTINGS)\n'
          'assert below["share"] == 0.0 and below["first"] == {"go": 1, "credit": -0.5, "when": "before"}\n',
 'runs': 'python',
 'leads_to': (('yield_estimators/lessons/stop_rules/credit_past_most/the_declared_most_read_and_tested_before_a_run.py',
               'Where the most is read off credit.py, how credit_past_most reports a credit outside it, and '
               'which of the two numbers to change.'),
              ('yield_estimators/lessons/completion/estimate_bounded_credit_yield/the_real_time_completion_forecast.py',
               'How the estimator under both rules limits the forecast and never the credit, and which '
               'credits it checks against the most.'))}
