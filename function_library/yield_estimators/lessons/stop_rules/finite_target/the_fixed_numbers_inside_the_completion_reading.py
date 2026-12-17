LESSON = {'topic': 'The fixed numbers inside finite_target and bounded_quality, and why none of them takes a decision '
          'from an Episode',
 'use_when': "reading a completion stop rule's fit to see what it does with each go before the estimator "
             'sees it, or judging whether a fixed number in a stop rule is a setting someone should tune',
 'files': ('yield_estimator.py',),
 'with': ('bounded_quality',),
 'says': "Both completion rules hand the library's completion estimator the record in a form it reads, and "
         'the numbers that do so are fixed; the numbers a designer tunes are only target or most, '
         'continuation_cost and uncertainty_alpha. The fixed ones: each credit is taken as an exact share of '
         'the most, so the estimator is given a most of 1 and the forecast is turned back into credit by '
         'multiplying by the most. Every go is one mark when the rule is given no time limit, which is its '
         'default and right for a task that names none. Given time_limit_seconds, a go counts as k marks, k '
         "its seconds over the typical go's rounded half up and at least 1 (a go of 1.5 typical goes is 2 "
         'marks, of 2.4 is 2, of 0.4 is 1), its own change of credit on the last mark and 0 on the k - 1 '
         'before, spread evenly over its real time; a go shorter than the typical go is one mark at its real '
         "time. Each mark's time is given in whole nanoseconds, at least 1 and never before the one before "
         'it. Each mark is a float whose running sum stays within 0 and 1 and is exactly 1 where the share '
         'is 1; a rounding that would leave that range is put right one float step at a time, at most 64 '
         'steps, a guard on a loop. The estimator reads time in the mean span of one mark (MEAN_SPAN), not '
         'the span of the first; the completion estimator says why: an Episode whose first go took a few '
         "seconds and whose later goes included a child's run of an hour was stopped after the second flat "
         'hour when its first go took 10 seconds and not after the fifth when it took 600, so the unit '
         'should not rest on the first go. None of these is a decision an Episode with knowledge of its '
         'situation would make: they are how the record is read, as automatic as scoring. A forecast the '
         'estimator cannot make is left unknown, never read as zero: fit then says fitted False with '
         'why_not_known, and stop False. The fit also gives left (the credit still short of the most), marks '
         '(how many marks the estimator was handed) and typical_go_seconds.',
 'shows': 'from function_library.yield_estimators.stop_rules import finite_target\n'
          '\n'
          'def go(before, after, seconds):\n'
          '    return {"credit_before": before, "credit_after": after, "seconds": seconds, "outcome": {}}\n'
          '\n'
          '\n'
          'start = [go(0.0, 0.2, 10.0), go(0.2, 0.4, 10.0)]\n'
          '# With no time limit, the default, every go is one mark however long it took.\n'
          'PLAIN = finite_target(target=2.0)\n'
          'assert PLAIN.fit(start + [go(0.4, 0.6, 24.0)], PLAIN.SETTINGS)["marks"] == 3\n'
          "# Given the task's time limit, a go counts for the typical goes its time would have held.\n"
          'RULE = finite_target(target=2.0, time_limit_seconds=3600.0)\n'
          'assert RULE.fit(start + [go(0.4, 0.6, 15.0)], RULE.SETTINGS)["marks"] == 4\n'
          'assert RULE.fit(start + [go(0.4, 0.6, 24.0)], RULE.SETTINGS)["marks"] == 4\n'
          'assert RULE.fit(start + [go(0.4, 0.6, 4.0)], RULE.SETTINGS)["marks"] == 3\n'
          'fitted = RULE.fit(start, RULE.SETTINGS)\n'
          'assert fitted["fitted"] and abs(fitted["left"] - 1.6) < 1e-12 and fitted["upper"] <= '
          'fitted["left"]\n',
 'runs': 'python',
 'leads_to': (('yield_estimators/lessons/stop_rules/spans/a_go_counts_for_its_real_time.py',
               'How the typical go is worked out from the record, and why seconds are read only when the '
               'task names a time limit.'),
              ('yield_estimators/lessons/completion/estimate_bounded_credit_yield/the_real_time_completion_forecast.py',
               'The estimator the marks are handed to, how it fits them against real time, and the two '
               'settings it lets a designer tune.'),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               'How to set continuation_cost, one of the numbers this lesson leaves to the designer, with '
               'what each cost buys.'),
              ('episodes/lessons/answer_question/find/whose_decision_a_fixed_number_takes.py',
               'The general test of whose decision a fixed number takes, with the kinds of number that stay '
               'fixed and those that must be a choice.'))}
