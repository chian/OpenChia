LESSON = {'topic': 'A ready stop rule counts a go by the real time it took, in typical goes, only when it is given '
          "the task's time limit; otherwise every go counts as one go. open_search weighs each go by its "
          'time, the completion rules hand a long go to their estimator as several marks',
 'use_when': "the task names a time limit, or an Episode's goes differ much in length (a quick look beside a "
             "long training run, a short read before long writes, a go that waits on a child's whole run), "
             "and the designer wants to know whether and how a go's time enters the stop, what a long go "
             'that adds nothing weighs, what to write for time, and what sets how long a run goes',
 'files': ('yield_estimator.py',),
 'says': 'The point. A ready stop rule counts a go for the real time it took only when it is given '
         'time_limit_seconds, that is when the task names a time limit: a run with time to spend weighs what '
         'a go cost of it. With time_limit_seconds None, the default of all three rules, the seconds are '
         'taken off every go before it is read and every go counts as one go however long it took, because '
         'where the task names no time limit a go that took long is no sign that nothing more will come. The '
         'rule reads only whether the limit is set: its amount enters no forecast, and the rule does not '
         "stop when the limit is reached. When time is read, it is measured in typical goes: a go's count is "
         "its seconds over the typical go's, and the typical go is the median length of the observed goes. "
         'So a long go that adds nothing weighs as the several typical goes its time would have held, and a '
         'run is stopped sooner after a dry hour than after a dry minute: the stop accounts for time and '
         "attempts both. The designer writes nothing for time but the limit: the runner puts each go's "
         '"seconds" on its entry of the record, the rules call spans themselves on the goes observations '
         'keeps (a go marked nothing_done is left out, its seconds too), and a yield_estimator.py that binds '
         'a ready rule passes time_limit_seconds when the task has a limit and neither calls spans nor '
         "writes seconds into an outcome. With no limit spans finds no seconds, so the fit's "
         'typical_go_seconds reads 1. How spans reads the record, the same for every rule. It gives back '
         "each go's length, the typical length and each go's count. A length is the go's seconds where that "
         'is a number of 0 or more; a go whose seconds are missing or not such a number takes the mean of '
         'the known ones; every go is 1 long when none is known, so a record without times is counted go by '
         'go. Every go counts as 1 when the typical go took no time. The typical go is worked out again from '
         'all observed goes at every fit, so what an earlier go counts as can change as later goes come in: '
         'after goes of 10, 100 and 100 seconds the first counts as a tenth. The variation, when time is '
         'read: how each rule uses the counts. open_search takes them as they are: the forecast is '
         '(initial_expectation + gained) / (1 + the sum of the counts), so a go of 2.4 typical goes adds 2.4 '
         'to the time spent and a quick go of 0.4 adds 0.4; initial_expectation stands for one typical go. '
         "finite_target and bounded_quality cannot weigh a go: the library's completion estimator takes one "
         'mark per observation and fits each mark against the real time it was received. So they hand it a '
         'go of k typical goes, k its count rounded half up and at least 1, as k marks spread evenly over '
         "its real time, the go's own change of credit on the last and 0 on the k - 1 before, and they read "
         'time in the mean span of one mark (MEAN_SPAN), the whole time over the number of marks. The two '
         'adjustments work together: under MEAN_SPAN a long go handed as one mark would also stretch the '
         'unit, so it would pull the forecast down less; handed as k marks, the unit stays near the typical '
         'go and the k - 1 empty marks are what pull the forecast down. A go shorter than the typical go is '
         'one whole mark at its real time, not a fraction: in the completion rules a quick dry go is still '
         'one observation of no gain, while in open_search it costs only its share of a typical go. A '
         'designer who builds a stop rule of their own on the completion estimator and wants a long go to '
         'weigh as its time makes the same pair of adjustments; one on a formula that takes weights does '
         'what open_search does. The fixed choices (the median as the typical go, the mean filling a missing '
         "length, rounding half up, the 1 that stands for every go when no time is known) are the rule's "
         'reading of the record, as automatic as its scoring: they set the unit time is counted in, and no '
         'decision of an Episode turns on them. How long a run goes without a gain is not set by them, nor '
         "by the amount of time_limit_seconds, but by the rule's own numbers, which the designer sets and "
         'yield_estimator_settings.json may replace: continuation_cost (with uncertainty_alpha) for '
         'finite_target and bounded_quality, initial_expectation and score_resolution for open_search. To '
         'have a run go longer, set those numbers so.',
 'shows': 'from function_library.yield_estimators.stop_rules import finite_target, open_search, spans\n'
          '\n'
          'lengths, typical, counts = spans([{"seconds": 10.0}, {"seconds": None}, {"seconds": 30.0}, '
          '{"seconds": -1}])\n'
          'assert lengths == [10.0, 20.0, 30.0, 20.0] and typical == 20.0 and counts == [0.5, 1.0, 1.5, '
          '1.0]\n'
          'assert spans([{}, {}])[2] == [1.0, 1.0] and spans([{"seconds": 0.0}, {"seconds": 0.0}])[2] == '
          '[1.0, 1.0]\n'
          'assert spans([{"seconds": 10.0}, {"seconds": 100.0}, {"seconds": 100.0}])[2][0] == 0.1\n'
          '\n'
          'def go(before, after, seconds):\n'
          '    return {"credit_before": before, "credit_after": after, "seconds": seconds, "outcome": {}}\n'
          '\n'
          '# with no time limit, the default, a dry go of 100 seconds counts as one go like the rest\n'
          'PLAIN = open_search(initial_expectation=1.0, score_resolution=0.2)\n'
          'plain = PLAIN.fit([go(0, 0, 10.0)] * 3 + [go(0, 0, 100.0)], PLAIN.SETTINGS)\n'
          'assert plain["goes_counted"] == 4.0 and not PLAIN.should_stop(plain, PLAIN.SETTINGS)\n'
          '\n'
          '# open_search with a time limit: three typical goes of 10 seconds, then one dry go of 10 or of '
          '100 seconds\n'
          'RULE = open_search(initial_expectation=1.0, score_resolution=0.2, time_limit_seconds=3600.0)\n'
          'short = RULE.fit([go(0, 0, 10.0)] * 4, RULE.SETTINGS)\n'
          'long = RULE.fit([go(0, 0, 10.0)] * 3 + [go(0, 0, 100.0)], RULE.SETTINGS)\n'
          'assert short["goes_counted"] == 4.0 and not RULE.should_stop(short, RULE.SETTINGS)\n'
          'assert long["goes_counted"] == 13.0 and RULE.should_stop(long, RULE.SETTINGS)\n'
          '\n'
          '# finite_target with a time limit: the dry go of 100 seconds is handed as ten marks and pulls the '
          'forecast down further\n'
          'TARGET = finite_target(target=1.0, time_limit_seconds=3600.0)\n'
          'start = [go(0.0, 0.1, 10.0), go(0.1, 0.2, 10.0)]\n'
          'after_short = TARGET.fit(start + [go(0.2, 0.2, 10.0)], TARGET.SETTINGS)\n'
          'after_long = TARGET.fit(start + [go(0.2, 0.2, 100.0)], TARGET.SETTINGS)\n'
          'assert (after_short["marks"], after_long["marks"]) == (3, 12)\n'
          'assert after_long["upper"] < after_short["upper"]\n',
 'runs': 'python',
 'with': ('open_search', 'finite_target', 'bounded_quality'),
 'seen_in': (('yield_estimators/stop_rules.py',
              'spans is the reading every rule shares (median typical go, mean for a missing length, 1 when '
              "none is known or the typical go took no time); open_search's fit sums its counts into the "
              "time spent (goes_counted); _completion_fit and _in_time are the completion rules' adjustment "
              "(k marks, rounded half up and at least 1, spread over the go's real time, its change on the "
              'last) and pass MEAN_SPAN; _as_timed keeps the seconds only when time_limit_seconds is set and '
              'takes them off every go when it is None, and _TIME_ONLY_WITH_A_LIMIT is the sentence every '
              "rule's FORMULA ends with saying so; both fits report typical_go_seconds"),
             ('yield_estimators/completion.py',
              '_time_operands: under MEAN_SPAN the unit is the time from the start to the latest receipt '
              'over the number of receipts, so handing a long go as k marks keeps the unit near the typical '
              'go')),
 'leads_to': (('yield_estimators/lessons/stop_rules/observations/which_goes_task_py_marks_nothing_done.py',
               'Which goes are counted at all: task.py marks a go that could not try nothing_done, and its '
               'seconds are left out with it.'),
              ('yield_estimators/lessons/completion/estimate_bounded_credit_yield/the_real_time_completion_forecast.py',
               'How the completion forecast fits the marks against their real times, and why it reads time '
               'in the mean span of a go rather than the span to the first.'),
              ('yield_estimators/lessons/stop_rules/open_search/setting_the_numbers_of_an_open_ended_stop.py',
               'How long an open search runs without a find, set by initial_expectation and '
               'score_resolution.'),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               'How long a completion rule runs without a gain, set by the cost of going on.'))}
