LESSON = {'topic': 'An accumulation stop rule at the shortest window, because a go here is a whole search strategy '
          'with its searches and pages below it',
 'use_when': "an Episode's credit only accumulates, most of its goes send a child that runs for tens of "
             'minutes and often brings nothing, and it should stop at the first sign that another go will '
             'add nothing; choosing which levels of a chain get short windows',
 'files': ('yield_estimator.py',),
 'says': "Its only stop is the library's AccumulationYieldController with no list of items and no cost, set "
         "to this Episode's own LITERATURE_CONTROL: streak 1, window 2, subsample 2, with the shared "
         "adaptive threshold and alpha 0.05. After every go it takes the rise of credit as that go's gain; "
         'from the second go on it fits a yield model to the gains and forecasts what the next go would add '
         'to the share of the expected total found so far, and the first go whose forecast, even at its '
         'upper bound, is at or below the threshold ends the Episode. The threshold is the larger of what '
         'one more result would add to that share and 0.1 times the median of the recent positive additions '
         'within the window. So two goes that bring nothing end it at the second, a gain followed by a go '
         'that brings nothing ends it at that go, and steady gains keep it going. A read of a held record is '
         'a go like a round and counts. A credit that falls is no observation of this model and raises. A go '
         'here is mostly one strategy, which writes and runs searches whose pages are opened and graded '
         'below, tens of minutes and tens of model calls. A longer window or streak keeps sending strategies '
         'after ones that brought nothing; the shortest one stops a claim that earns nothing after its '
         'second strategy, and may stop before a late gain, which at these levels has come as late as the '
         'eighth to tenth go. The window and streak are settings tuned to the cost and benefit of a go in '
         'the case, here set to stop sooner; no choice of the model turns on them. The strategy and the '
         'Episode above are set the same way, while the search and the page below keep the shared longer '
         "window (streak 4, window 8, subsample 4). The stop rule is the Episode's own: the yield settings a "
         "commission's task form admits are not read by it. max_potential (0 for a read, unbounded for a "
         'round) is only recorded with this controller and changes neither what the model is shown nor when '
         'it stops.',
 'shows': 'from itertools import accumulate\n'
          'from '
          'function_library.episodes.gene_annotation.experimental_activity_evidence.literature.yield_estimator '
          'import yield_controller, LITERATURE_CONTROL\n'
          'from function_library.yield_estimators.yield_control import ADAPTIVE_CONTROL\n'
          '\n'
          'def goes_until_stop(gains):\n'
          '    controller = yield_controller(0.0, {}, {})\n'
          '    for go, credit in enumerate(accumulate(gains), start=1):\n'
          '        if controller.observe("go %d" % go, credit).stop:\n'
          '            return go\n'
          '    return None\n'
          '\n'
          "# This Episode's window against the shared one its search and page keep.\n"
          'assert (LITERATURE_CONTROL.streak_length, LITERATURE_CONTROL.window_size, '
          'LITERATURE_CONTROL.subsample_size) == (1, 2, 2)\n'
          'assert (ADAPTIVE_CONTROL.streak_length, ADAPTIVE_CONTROL.window_size, '
          'ADAPTIVE_CONTROL.subsample_size) == (4, 8, 4)\n'
          'print(goes_until_stop([0.0, 0.0, 0.0]))           # two goes that bring nothing: stops at go 2\n'
          'print(goes_until_stop([0.25, 0.0, 0.0]))          # a gain, then a go that brings nothing: stops '
          'at go 3\n'
          'print(goes_until_stop([0.25, 0.25, 0.0, 0.0]))    # stops at the first go that brings nothing: go '
          '4\n'
          'print(goes_until_stop([0.25] * 5))                # steady gains: no stop, None\n'
          'controller = yield_controller(0.0, {}, {})\n'
          'controller.observe("go 1", 0.3)\n'
          'try:\n'
          '    controller.observe("go 2", 0.2)\n'
          'except ValueError as error:\n'
          '    print(error)                                  # a credit that falls raises\n',
 'runs': 'python',
 'leads_to': [('yield_estimators/lessons/accumulation/accumulation_yield/stopping_an_open_ended_search.py',
               'How the accumulation controller forecasts, when a go is flat, how its adaptive bar is set '
               'and how a list can end it, beside the other open-ended stops a designer may take instead.'),
              ('yield_estimators/lessons/stop_rules/open_search/setting_the_numbers_of_an_open_ended_stop.py',
               'How to set a window, streak and bar for another Episode, and how many goes that bring '
               'nothing each value allows.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/stop_after_a_flat_streak_or_when_no_part_is_left.py',
               'The same controller with the shared longer window and a stop when no part is left to read, '
               'for an Episode whose go hands one part of a paper to a reading child.'),
              ('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'How to tell from what the credit counts and what one go is whether an accumulation stop fits '
               'at all, or a completion, a bounded-quality or a forecast stop.')]}
