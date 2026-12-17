LESSON = {'topic': 'An accumulation stop rule at the shortest window, in an Episode where writing a query is a go '
          'like a search',
 'use_when': "an Episode's goes alternate between a planning step that adds nothing and a costly child "
             'round, its credit only accumulates, and it should stop after very few goes that bring nothing',
 'files': ('yield_estimator.py',),
 'says': "Its only stop is the library's AccumulationYieldController with the Episode's own "
         "STRATEGY_CONTROL: the shared adaptive control's threshold policy, starting gamma 0, rho 0 and "
         'alpha 0.05, with streak 1, window 2 and subsample 2. After two goes it fits a yield model to the '
         'gains of its credit, one gain per go by rank; a go is flat when the upper bound of the expected '
         "next marginal hypervolume credit is at or below gamma, the larger of one result's resolution and "
         '0.1 times the median recent productive gain, and one flat go stops it. It has no cost and no item '
         'count. Every go is one observation, the writing of a query too, and a written query always adds 0, '
         'so the fit sees a zero for every query written; the resolution counts one unit of credit as one '
         'result. On made-up credits (the lines below): a query written and a search that adds nothing stop '
         'it at its second go, and so do two queries written before any search; a search that adds 0.05 '
         'stops it on its own go; after a search that adds 0.3, the writing of the next query adds nothing '
         'and that go stops it; searches that add 1 each keep it going. The windows are set to the shortest '
         'so that the chain testing a claim stops sooner, a search round being costly. They are settings '
         'tuned to the cost and benefit of a go in the case: a longer window or streak keeps it writing and '
         'searching after searches that brought nothing, which costs those searches; a shorter one may stop '
         'it before a later query would have gained. No decision of its model turns on them; the model is '
         'told the rule in its goal and sees its state in the yield table.',
 'shows': 'from '
          'function_library.episodes.gene_annotation.experimental_activity_evidence.literature.strategy.yield_estimator '
          'import STRATEGY_CONTROL, yield_controller\n'
          'from function_library.yield_estimators.yield_control import ADAPTIVE_CONTROL\n'
          '\n'
          'assert (STRATEGY_CONTROL.streak_length, STRATEGY_CONTROL.window_size, '
          'STRATEGY_CONTROL.subsample_size) == (1, 2, 2)\n'
          'assert (STRATEGY_CONTROL.threshold, STRATEGY_CONTROL.gamma, STRATEGY_CONTROL.rho, '
          'STRATEGY_CONTROL.alpha) == (\n'
          '    ADAPTIVE_CONTROL.threshold, ADAPTIVE_CONTROL.gamma, ADAPTIVE_CONTROL.rho, '
          'ADAPTIVE_CONTROL.alpha)\n'
          '\n'
          '\n'
          'def stops_at(credits):\n'
          '    # The go (1, 2, ...) at which the rule stops, given the credit after each go; None while it '
          'goes on.\n'
          '    controller = yield_controller(0.0, None, None)\n'
          '    for go, credit in enumerate(credits, 1):\n'
          '        if controller.observe(str(go), {"credit": credit, "estimation_context": None}).stop:\n'
          '            return go\n'
          '    return None\n'
          '\n'
          '\n'
          'assert stops_at([0.0, 0.0]) == 2                      # a query written, then a search (or a '
          'second query) adding nothing\n'
          "assert stops_at([0.0, 0.05]) == 2                     # a small gain stops it on the search's own "
          'go\n'
          "assert stops_at([0.0, 0.3, 0.3]) == 3                 # the next query's writing adds 0 and stops "
          'it\n'
          'assert stops_at([0.0, 1.0, 1.0, 2.0, 2.0]) is None    # searches adding 1 each keep it going\n',
 'runs': 'python',
 'leads_to': (('yield_estimators/lessons/accumulation/accumulation_yield/stopping_an_open_ended_search.py',
               'how the accumulation controller works in full (its fit by rank, its adaptive bar, its flat '
               'streak and its end by a list) beside the other forms of an open-ended stop'),
              ('yield_estimators/lessons/stop_rules/open_search/setting_the_numbers_of_an_open_ended_stop.py',
               'how the window, streak and bar are set for another Episode, and how many goes that add '
               'nothing each setting allows a run'),
              ('yield_estimators/lessons/stop_rules/observations/a_go_that_could_not_try_is_no_evidence.py',
               'the other way to treat a go that cannot earn: the ready rules leave it out of the fit so '
               'that it does not pull the forecast down, where this rule counts every written query as a '
               'zero'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/an_accumulation_stop_told_after_each_go_how_many_results_are_left.py',
               'the same controller one level down on the shared longer window, where every step of the '
               'search, each fetch and each page is a go, and the count of results not yet picked is a '
               'second stop'),
              ('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'how the kind of stop rule is chosen from what credit counts and what a go costs, and why a '
               'search strategy gets the shortest window while one pick of a result keeps the shared longer '
               'one'))}
