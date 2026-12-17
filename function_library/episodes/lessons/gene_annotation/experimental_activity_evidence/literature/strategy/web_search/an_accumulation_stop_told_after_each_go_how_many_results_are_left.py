LESSON = {'topic': 'An accumulation stop on the shared adaptive settings, told after each go how many results are '
          'left, for a list that is not known when the Episode starts',
 'use_when': 'an Episode works through a list that exists only after its first steps (a search still to '
             'run), its credit only accumulates, and it should stop when its picks stop adding or when the '
             'list runs out',
 'files': ('yield_estimator.py', 'episode.py'),
 'says': "Its only stop is the library's AccumulationYieldController on the shared ADAPTIVE_CONTROL, with no "
         "cost. Every go is a unit of the fit: the search, the listing, Jev's assessment, each fetch and "
         'each page. After 8 units attempted and 4 observed, it fits the yield model to the rises of its '
         'credit. A unit is flat when the upper bound of the expected next gain, as a share of all the fit '
         "expects can be found, is at or below gamma. Gamma is the larger of one more result's share and a "
         'tenth of the median of the recent gains, counting only units that gained. Four flat units in a row '
         'stop it, and a unit that is not flat starts the count again. It also stops when no hit is left. '
         'The list is not known when the Episode starts, so the controller is given no count at the start. '
         'Instead, items_remaining reports after each go how many hits are not yet picked, and reports '
         "nothing (None) while the list is unsettled: while the search, the listing or Jev's assessment is "
         'still to run, or while the page of a fetched hit is still owed. So the list never runs out between '
         'a fetch and its page, and a query that finds nothing, with nothing listed either, ends the Episode '
         'as soon as its search (and listing) has run. The stop on an empty list is a condition the '
         "Episode's own yield estimator adds, a count it reports; the runner only passes the count on. On a "
         'credit that never rises the shared settings stop the Episode after its 11th unit, about four '
         'picks. The flat count is not held while a page is owed, and a fetch always earns 0, so the stop '
         'can come on the go after a fetch, and then that paper is not examined. The window, subsample and '
         'streak are settings, tuned to the cost and benefit of a go in the case. A longer window or streak '
         'lets more picks run after a dry spell, at the price of more pages that bring nothing; a shorter '
         'one saves those pages and may stop before a later pick would have gained. This Episode keeps the '
         'shared declaration, as the page below it does. Its parent strategy, whose goes are the writing of '
         'a query and a whole search through this Episode, is tuned to the shortest window instead: 2 units '
         'attempted, 2 observed and a streak of 1.',
 'shows': 'from function_library.yield_estimators.yield_control import ADAPTIVE_CONTROL, '
          'AccumulationYieldController\n'
          '\n'
          'assert (ADAPTIVE_CONTROL.window_size, ADAPTIVE_CONTROL.subsample_size, '
          'ADAPTIVE_CONTROL.streak_length) == (8, 4, 4)\n'
          '# search, listing and assessment (list unsettled), then fetch/page pairs; a fetch leaves its page '
          'owed (unsettled).\n'
          'control = AccumulationYieldController("web_search", 0.0, ADAPTIVE_CONTROL, items=None)\n'
          'gone = [(0.0, None), (0.0, None), (0.0, 3), (0.0, None), (0.4, 2), (0.4, None), (0.4, 1), (0.4, '
          'None), (1.1, 0)]\n'
          'for k, (credit, left) in enumerate(gone):\n'
          '    step = control.observe(f"u{k}", {"credit": credit, "estimation_context": {} if left is None '
          'else {"items_remaining": left}})\n'
          'assert step.stop and step.decision.as_record()["stopped_by"] == ["items"]\n'
          '\n'
          '# A credit that never rises: the flat streak stops it after the 11th unit.\n'
          'control = AccumulationYieldController("web_search", 0.0, ADAPTIVE_CONTROL, items=None)\n'
          'for k in range(30):\n'
          '    step = control.observe(f"u{k}", {"credit": 0.0, "estimation_context": {"items_remaining": '
          '20}})\n'
          '    if step.stop:\n'
          '        break\n'
          'assert k + 1 == 11 and step.decision.as_record()["stopped_by"] == ["estimator"]\n',
 'runs': 'python',
 'leads_to': (('yield_estimators/lessons/accumulation/accumulation_yield/stopping_an_open_ended_search.py',
               'The controller this Episode binds, in full: the fit of new results by rank, the upper bound '
               'read against the adaptive bar, the end by items_remaining and the outcomes its decision '
               'records, beside the plainer forms of an open-ended stop.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/a_list_it_fills_itself_keeps_repeats_out_and_stops_nothing.py',
               'The other circumstance: a list the Episode fills itself, where an empty list means only that '
               'nothing new is written yet, so the stop is told no count.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/stop_after_a_flat_streak_or_when_no_part_is_left.py',
               'The same controller one level down over the parts of a paper, where the count is also '
               'withheld while returned records wait to be graded.'),
              ('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'Which stop rule fits which Episode, and why a go that is one pick keeps the shared window '
               'while a go that is a whole round or strategy takes the shortest.'),
              ('literature/lessons/literature_task_credit/validate_yield_bindings/the_stop_follows_from_what_the_commissioned_answers_are.py',
               'Why the kind of stop follows from what the commissioned answers are: a leads task with no '
               'known number of answers takes this accumulation stop, while a reading leaf commissioned for '
               'one finite result, its list of windows known when it opens, stops by completion toward '
               '1.0.'))}
