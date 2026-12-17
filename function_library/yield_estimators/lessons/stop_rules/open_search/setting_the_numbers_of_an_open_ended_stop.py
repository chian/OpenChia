LESSON = {'topic': 'Setting the numbers of an open-ended stop: the starting expectation and the bar, read off the '
          "credit's smallest step, fix how many goes that add nothing a run allows and how many more each "
          "gain buys; the controller's window, streak and bar",
 'use_when': 'tuning how long an open-ended search or improvement keeps going: setting initial_expectation '
             'and score_resolution for open_search or accumulation_yield, choosing the window, streak and '
             'bar of the accumulation controller, or deciding how long a run that keeps finding nothing '
             'should be let go on',
 'files': ('yield_estimator.py', 'credit.py'),
 'says': 'How long an open search goes is its numbers, and they are read off the credit. initial_expectation '
         'is what one go is expected to add before any is seen; it counts as one go of the record, an '
         'expectation set beforehand that every go corrects, a gain up by its size and a dry go down. '
         "score_resolution is the smallest gain worth one more go. Both are in credit.py's own units. Since "
         'the forecast is (initial_expectation + gained) / (1 + goes counted), for open_search and for '
         'accumulation_yield when it is given no outstanding_history, and the stop comes when it is below '
         'score_resolution, a run that gains nothing ends once the goes counted pass initial_expectation / '
         'score_resolution - 1, and every unit of credit gained buys 1 / score_resolution more goes. That '
         'ratio is the dial: a larger start or a smaller bar means a longer run; to have a run go longer, '
         'set it to go longer.\n'
         '\n'
         'Setting the bar. Set score_resolution at or under one of the smallest steps the credit can take, '
         'never as a number of its own: 1.0 where the credit counts things or criteria one each (with '
         'max_score their count when there is one); the weight of the lightest criterion where criteria '
         'weigh differently; just under half of what one new distinct thing adds, 1 / (2 x fields x capacity '
         'x groups), where the credit is the share of distinct things found for each field up to a capacity, '
         'lower still when a reviewed quality the credit holds can move by less; the resolution the credit '
         'declares, where it declares one. A credit that is rescaled or reweighted takes a new bar. Set '
         'initial_expectation from what a single find is worth there: a credit counting finds one at a time '
         'makes 1 the natural start.\n'
         '\n'
         "The defaults, and what they allow. accumulation_yield's score_resolution defaults to 1.0, the step "
         'of a credit counted in whole things; it must be given initial_expectation unless max_score is '
         'given, which then stands in for it (an Episode with a ceiling and no stated start expects its '
         'whole ceiling from its first go), and an Episode with neither raises ValueError: an Episode with '
         'no ceiling states its start. open_search defaults to initial_expectation 1.0 and score_resolution '
         '0.035, which end a run at the 28th go that finds nothing; they stand in its SETTINGS beside '
         'time_limit_seconds (None by default), and yield_estimator_settings.json may replace any of them. '
         'With time_limit_seconds None every go is one go; given it, which is when the task names a time '
         'limit, goes are counted in typical goes of real time, so a long dry go uses up as many of them as '
         'its time would hold.\n'
         '\n'
         "The controller's numbers (AccumulationControl). threshold says adaptive or fixed; gamma is the "
         "fixed bar or the adaptive bar's start; streak_length flat units in a row stop it; window_size "
         'units attempted and subsample_size observed come before the first fit, so no unit is flat before '
         "them; alpha is the band's level; rho only labels a stop as convergence or saturation. "
         'ADAPTIVE_CONTROL is adaptive with gamma 0, streak 4, window 8, subsample 4, alpha 0.05, so its '
         'Episode can stop at its 11th unit at the earliest; FIXED_CONTROL is the same with a fixed gamma of '
         '0.06. The window and the streak are settings tuned to the cost and benefit of a go seen in the '
         "Episode's own runs, not a rule of so many empty units: a longer one keeps looking after looking "
         'has stopped paying, which costs goes; a shorter one stops sooner and may stop before a late gain. '
         'An Episode that wants other values declares its own AccumulationControl in its yield_estimator.py '
         'and leaves the two shared declarations as they are. In the examples the web search and the page '
         'keep ADAPTIVE_CONTROL, while the literature round, its strategy and the experimental-evidence head '
         'above them, whose goes are larger pieces of work (at the head a whole literature round, which can '
         'take hours; in the round a whole search strategy), declare streak 1, window 2, subsample 2 and can '
         'stop after their 2nd unit.\n'
         '\n'
         "The adaptive bar is the code's own form of reading the bar off the credit: its floor, "
         'one_result_resolution, is the exact rise of progress one more credit unit would bring on the '
         'expected total (0 when nothing more is expected), since a forecast under the worth of one more '
         'result is no forecast of anything the search could add. It takes one credit unit as one result: a '
         'credit counting results one each gets the arithmetic of a count of distinct results, and a credit '
         'in other units is read as real-numbered discoveries on the same scale. Above that floor it is a '
         "tenth of the median of what productive units lately realized, so the bar follows the search's own "
         'grain.\n'
         '\n'
         'The fixed numbers inside take no decision from an Episode. The + 1 is the stated start counted as '
         'a go. No stop comes before the first go (accumulation_yield, open_search) or the window (the '
         "controller), so a stop always rests on evidence. In the controller's scoring code: the 0.1 "
         "(DEFAULT_EFFICIENCY_FRACTION) is a weight inside the bar's formula; MIN_DISCOVERABLE_COUNT 1 keeps "
         'the expected total at least 1 and, while more can be found, at least one above what is held, so '
         'progress never reads complete while something is expected; VOLUME_RELAXATION_FACTOR 2 sets a '
         'relaxation 1 / (2C) over C channels, which cancels with the one channel here; alpha 0.05 is the '
         "band's level. Each is automatic scoring or a tuned setting, and an Episode tunes its stop through "
         'the start and the bar, or the window and the streak.',
 'seen_in': (('yield_estimators/stop_rules.py',
              'open_search: its SETTINGS, initial_expectation and score_resolution with their defaults 1.0 '
              "and 0.035, and time_limit_seconds, None unless the task names a time limit; the docstring's "
              'initial_expectation / score_resolution - 1'),
             ('yield_estimators/accumulation.py',
              'accumulation_yield: score_resolution defaulting to 1.0, initial_expectation defaulting to '
              'max_score and required without it, and the + 1 of the stated start'),
             ('yield_estimators/yield_control.py',
              'AccumulationControl, ADAPTIVE_CONTROL and FIXED_CONTROL; adaptive_marginal_credit_threshold '
              'and one_result_resolution, the adaptive bar and its floor; DEFAULT_EFFICIENCY_FRACTION, '
              'MIN_DISCOVERABLE_COUNT and VOLUME_RELAXATION_FACTOR in the scoring code'),
             ('episodes/gene_annotation/experimental_activity_evidence/yield_estimator.py',
              'HEAD_CONTROL: the shared adaptive control with streak 1, window 2, subsample 2, where a go is '
              'a whole literature round'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/yield_estimator.py',
              'LITERATURE_CONTROL: the same shortest window, where a go is one search strategy'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/yield_estimator.py',
              'STRATEGY_CONTROL: the same shortest window'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/yield_estimator.py',
              'keeps ADAPTIVE_CONTROL'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/yield_estimator.py',
              'keeps ADAPTIVE_CONTROL')),
 'leads_to': (('yield_estimators/lessons/accumulation/accumulation_yield/stopping_an_open_ended_search.py',
               'The stop these numbers set, its outcomes, and how its forms differ.'),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               'The counterpart for credit toward a declared most: the cost of going on, also read off the '
               "credit's smallest step."),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/a_short_window_stop_for_hour_long_rounds.py',
               'An Episode that declares the shortest window and streak because each go is a round of hours, '
               'and what a longer one would cost it.'),
              ('yield_estimators/lessons/stop_rules/spans/a_go_counts_for_its_real_time.py',
               'What open_search counts as a go when the task names a time limit: real time in typical '
               'goes.')),
 'shows': 'from function_library.yield_estimators.accumulation import accumulation_yield\n'
          'from function_library.yield_estimators.stop_rules import open_search\n'
          'from function_library.yield_estimators.yield_control import ADAPTIVE_CONTROL, '
          'AccumulationControl, AccumulationYieldController\n'
          '\n'
          '# 1.0 / 0.25 - 1 = 3: a run that gains nothing goes on through go 3 and stops at go 4.\n'
          'assert accumulation_yield([0.0] * 4, initial_expectation=1.0, score_resolution=0.25).outcome == '
          '"continue"\n'
          'assert accumulation_yield([0.0] * 5, initial_expectation=1.0, score_resolution=0.25).outcome == '
          '"saturated"\n'
          '# A gain of 1.0 at the first go buys 1 / 0.25 = 4 more goes: it stops at go 8, not go 4.\n'
          'assert accumulation_yield([0.0, 1.0] + [1.0] * 6, initial_expectation=1.0, '
          'score_resolution=0.25).outcome == "continue"\n'
          'assert accumulation_yield([0.0, 1.0] + [1.0] * 7, initial_expectation=1.0, '
          'score_resolution=0.25).outcome == "saturated"\n'
          '# Four criteria, one credit each: on a bar of one criterion five dry goes stop it; on half a '
          'criterion it goes on.\n'
          'counted = [0.0, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0]\n'
          'assert accumulation_yield(counted, max_score=4.0, score_resolution=1.0).outcome == "saturated"\n'
          'assert accumulation_yield(counted, max_score=4.0, score_resolution=0.5).outcome == "continue"\n'
          '\n'
          '# open_search at its defaults: 27 dry goes go on, the 28th stops.\n'
          'RULE = open_search()\n'
          'dry = [{"credit_before": 0.0, "credit_after": 0.0, "seconds": 10.0, "outcome": {}}]\n'
          'assert RULE.should_stop(RULE.fit(dry * 27, RULE.SETTINGS), RULE.SETTINGS) is False\n'
          'assert RULE.should_stop(RULE.fit(dry * 28, RULE.SETTINGS), RULE.SETTINGS) is True\n'
          '\n'
          '# The controller: the shared window stops at the 11th unit at the earliest; the shortest at the '
          '2nd.\n'
          'short = AccumulationControl(ADAPTIVE_CONTROL.threshold, ADAPTIVE_CONTROL.gamma, '
          'ADAPTIVE_CONTROL.rho,\n'
          '                            streak_length=1, window_size=2, subsample_size=2, '
          'alpha=ADAPTIVE_CONTROL.alpha)\n'
          'def units_to_stop(control, gains):\n'
          "    controller, credit = AccumulationYieldController('search', 0.0, control), 0.0\n"
          '    for count, gain in enumerate(gains, start=1):\n'
          '        credit += gain\n'
          "        if controller.observe(str(count), {'credit': credit}).stop:\n"
          '            return count\n'
          'assert units_to_stop(ADAPTIVE_CONTROL, [0] * 15) == 11\n'
          'assert units_to_stop(short, [0] * 5) == 2\n',
 'runs': 'python'}
