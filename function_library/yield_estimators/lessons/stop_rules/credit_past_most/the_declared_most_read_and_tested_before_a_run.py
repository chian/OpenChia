LESSON = {'topic': 'A credit never passes the most its stop rule declares: where that most is set, how it is read, '
          "and the test of a folder's scripted goes against it before any run",
 'use_when': 'binding finite_target or bounded_quality and choosing its target or most; checking before a '
             'real run that a credit.py can never give more than that number, or less than 0; a test or '
             'check of a folder that must know which most its stop rule declares',
 'files': ('credit.py', 'yield_estimator.py'),
 'with': ('declared_most',),
 'says': "finite_target's target and bounded_quality's most are a promise that credit.py never gives a "
         'credit below 0 or above that number. In a real run the rule refuses a credit that breaks it, and '
         "the run fails at that go. declared_most reads which most a stop rule's settings declare, and "
         "credit_past_most tests a folder's scripted goes against it before any real run. A broken promise "
         'is then found by a test, not by a run that fails partway. The path a designer walks. (1) The most '
         "comes from credit.py's own formula, in the credit's own units, and is settled before the number is "
         "written into yield_estimator.py. In the library's example answer_question, think's credit is 0.5^n "
         'over the points left unaccounted for, which is 1 when none is left, so it binds '
         "finite_target(target=1.0). find's credit is 1 - 0.5^n over the papers, which never reaches 1, so "
         "it binds bounded_quality(most=1.0). The root's credit is half for the points handed in, which "
         "never reach 1, and half for the judge's share. Its yield_estimator.py's comment gives its most as "
         '1, and it binds bounded_quality(most=1.0) too. (2) declared_most(settings) gives back (the name, '
         'the number) of the most, or None. It tries target first, then most, and takes the first one that '
         'is a finite number above 0. A bool, an infinity, or 0 and below does not count, and the next name '
         'is tried. It reads any mapping. So a yield_estimator.py that writes its own fit around a ready '
         "rule and keeps SETTINGS = dict(RULE.SETTINGS) (the example's root) still declares its most. A "
         'SETTINGS of a stop rule of your own that holds a positive number under target or most is read as '
         'declaring one. open_search declares none. The settings read are the ones a run gives the rule, so '
         'a number that yield_estimator_settings.json replaces is the most that is then tested. A check that '
         "makes up records of credit to try a folder's rule also reads the most through declared_most: past "
         'that most, a refusal is the rule doing right, not a fault of the folder. (3) '
         'credit_past_most(goes, settings) takes scripted goes, each with go, credit_before and '
         "credit_after, their credit read by the folder's own credit.py. It gives back declared (the most, "
         'or None); share (1.0 when every credit lies within 0 to the most, 0.0 when one does not, None when '
         'no most is declared, which means the test is not made, not that it passed); first (the go, credit '
         'and when, before or after, of the first credit outside); said (the finding in words, naming both '
         'ways it can be wrong); and lines (what a designer is shown: the credit, the declared most, and '
         'that a real run fails there). It is a test made before a run. yield_estimator.py never calls it. '
         '(4) The test is stricter than the run in one way. The rule reads only the goes it observes: the '
         'credit_before of the first and the credit_after of each, and never a go whose outcome says '
         'nothing_done. The test reads both credits of every go, nothing_done goes included. So a credit '
         'outside the most on a nothing_done go fails the test even though a real run would never refuse it. '
         'A credit that is not a number is passed over by the test. (5) On a share of 0.0, one of two '
         "numbers is wrong, in the rule's own words: the credit (credit.py gives more than the most it can "
         'be) or the declared number (it must be the most the credit can be). Either change credit.py so '
         'that it cannot pass its most, or set the number to the most the credit can truly reach. Raising '
         'the number is right only when the credit can reach that high. The forecast is limited by the share '
         'of the most still left and is set to exactly 0 at the most, so a target set above anything the '
         'credit reaches leaves that share never 0. A cap on the credit is never the fix: why the credit is '
         'refused rather than held at the most, and the one rounding allowed, are in the lesson this leads '
         'to first. Fixed numbers. The two names, target and most (MOST_NAMES), are the only ones the ready '
         "rules declare a most under. 1.0 and 0.0 are the test's two answers. The rounding allowed, a "
         'billionth of the most (ROUNDING), is the same in the test and in the rule. None of these takes a '
         'decision from an Episode.',
 'shows': 'from function_library.yield_estimators.stop_rules import bounded_quality, credit_past_most, '
          'declared_most, finite_target, open_search\n'
          '\n'
          'assert declared_most(bounded_quality(most=2.0).SETTINGS) == ("most", 2.0)\n'
          'assert declared_most(open_search().SETTINGS) is None\n'
          'assert declared_most({"target": 0, "most": 2}) == ("most", 2.0)\n'
          '\n'
          'RULE = finite_target(target=1.0)\n'
          'inside = [{"go": 1, "credit_before": 0.0, "credit_after": 0.6}, {"go": 2, "credit_before": 0.6, '
          '"credit_after": 1.0}]\n'
          'assert credit_past_most(inside, RULE.SETTINGS)["share"] == 1.0\n'
          'over = inside + [{"go": 3, "credit_before": 1.0, "credit_after": 1.5}]\n'
          'found = credit_past_most(over, RULE.SETTINGS)\n'
          'assert found["share"] == 0.0 and found["first"] == {"go": 3, "credit": 1.5, "when": "after"}\n'
          'assert credit_past_most(over, open_search().SETTINGS)["share"] is None\n'
          '\n'
          '# Stricter than the run: a nothing_done go is never read by the rule, but the test reads it.\n'
          'idle = [{"go": 1, "credit_before": 0.0, "credit_after": 0.5, "seconds": 1.0, "outcome": {}},\n'
          '        {"go": 2, "credit_before": 0.5, "credit_after": 1.4, "seconds": 1.0, "outcome": '
          '{"nothing_done": True}}]\n'
          'assert RULE.fit(idle, RULE.SETTINGS)["left"] == 0.5\n'
          'assert credit_past_most(idle, RULE.SETTINGS)["first"]["go"] == 2\n',
 'runs': 'python',
 'seen_in': (('yield_estimators/stop_rules.py',
              'declared_most (target before most, a finite number above 0) and credit_past_most (both '
              'credits of every go, the first outside, said and lines); _shares, where a real run refuses '
              'the same credit with the same ROUNDING; MOST_NAMES'),
             ('episodes/answer_question/think/credit.py',
              'a credit of 0.5^n that is exactly 1 when nothing is left: its most is known and reached'),
             ('episodes/answer_question/think/yield_estimator.py',
              'finite_target(target=1.0), the most of that credit'),
             ('episodes/answer_question/find/credit.py',
              'a credit of 1 - 0.5^n that never reaches 1: its most is known and never reached'),
             ('episodes/answer_question/find/yield_estimator.py',
              "bounded_quality(most=1.0), with its comment reading the most off the credit's formula"),
             ('episodes/answer_question/credit.py',
              "half for the points handed in and half for the judge's share; its yield_estimator.py's "
              'comment gives the most as 1'),
             ('episodes/answer_question/yield_estimator.py',
              'its own fit around bounded_quality(most=1.0), with SETTINGS = dict(RULE.SETTINGS), so '
              'declared_most still reads its most'),
             ('yield_estimators/completion.py',
              'estimate_bounded_credit_yield, which the two completion rules are made of, raises for a '
              'history outside 0 to its maximum and never clamps one')),
 'leads_to': (('yield_estimators/lessons/stop_rules/credit_past_most/refused_not_held_at_the_most.py',
               'Why a credit past the most is refused rather than held at the most, and the one rounding '
               'allowed.'),
              ('yield_estimators/lessons/stop_rules/finite_target/choosing_among_the_three_ready_rules.py',
               'Which ready rule declares a most at all, chosen by what credit.py counts.'),
              ('yield_estimators/lessons/stop_rules/observations/which_goes_task_py_marks_nothing_done.py',
               'Which goes the rule reads and which task.py marks nothing_done, the reason the test, which '
               'reads every go, is stricter than a run.'),
              ('episodes/lessons/answer_question/think/credit_by_points_accounted_for.py',
               'A credit that is exactly 1 once every point is accounted for, and the finite_target stop '
               'bound to it.'),
              ('episodes/lessons/answer_question/find/credit_by_papers_with_a_bounded_stop.py',
               'A credit whose formula, 1 - 0.5^n over papers, fixes a most it never reaches, and the '
               'bounded_quality stop bound to it with its cost.'))}
