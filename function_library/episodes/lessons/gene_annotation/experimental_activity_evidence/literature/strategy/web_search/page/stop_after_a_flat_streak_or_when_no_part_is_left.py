LESSON = {'topic': 'An accumulation stop rule with the shared windows, plus a stop as soon as no part of the document '
          'is left unread',
 'use_when': 'an Episode works through a list of parts whose length is known only after its first step, '
             'cannot know beforehand how much the input holds, has a credit that only rises, and should end '
             'both when reading stops paying and when nothing is left to read',
 'files': ('yield_estimator.py',),
 'says': "Its only stop is the library's AccumulationYieldController with the shared adaptive control and no "
         'item count at the start, and it has no cost. After each go the page reports how many parts no '
         'child has used up, and 0 stops it at once. While the paper is not yet measured, or records wait '
         'for the sheet update, it reports nothing, which stops nothing, so the list cannot end the page '
         'before its parts are known or before what came back is graded. The forecast: every go is one '
         'observation, its gain the rise of credit, and credit rises only on a sheet-update go, so the '
         'measuring go and every child go observe 0. There is no fit before 8 goes attempted and 4 observed; '
         'then a go is flat when the upper bound, at alpha 0.05, of the expected next gain in the share of '
         'the expected total is at or below the threshold, and 4 flat goes in a row stop it. The threshold '
         'starts at 0 and after every go is the larger of what one more result would add to that share and '
         '0.1 times the median of the positive realized gains in that share over the last 8 goes; rho 0 only '
         'labels a stop as convergence or saturation. Accumulation fits because nothing tells the page '
         'beforehand how much a paper holds; the credit is built never to fall, which this rule requires; '
         "and the list stop is one more condition in the Episode's own stop rule, so a paper with nothing "
         'left to hand out ends. The window and streak are settings tuned to how much looking is worth: '
         'longer ones keep reading after reading has stopped paying, shorter ones stop sooner and may leave '
         'a part that would have added. The claim tester above sets its own to the shortest because each of '
         "its goes is a round of hours; the page keeps the shared one. The commission's form admits yield "
         'settings; this rule reads none.',
 'shows': 'from function_library.yield_estimators.yield_control import ADAPTIVE_CONTROL, '
          'AccumulationYieldController\n'
          '\n'
          'print(ADAPTIVE_CONTROL.window_size, ADAPTIVE_CONTROL.subsample_size, '
          'ADAPTIVE_CONTROL.streak_length)   # 8 4 4\n'
          "rule = AccumulationYieldController('page', 0.0, ADAPTIVE_CONTROL, items=None)\n"
          'def go(name, credit, unread):\n'
          "    return rule.observe(name, {'credit': credit, 'estimation_context': {'items_remaining': "
          'unread}}).decision\n'
          "print(go('assess_content', 0.0, 5).stop)   # five parts unread: goes on\n"
          "print(go('chunk', 0.0, None).stop)          # records wait for grading: the list is not settled, "
          'nothing stops\n'
          "print(go('update_sheet', 0.3, 4).stop)      # graded: four parts left\n"
          "print(go('report', 0.3, None).stop)\n"
          "last = go('update_sheet', 0.3, 0)            # the report used up the rest\n"
          "print(last.stop, last.stopped_by)            # True ('items',)\n"
          '\n'
          "falling = AccumulationYieldController('page', 0.0, ADAPTIVE_CONTROL, items=None)\n"
          "falling.observe('update_sheet', {'credit': 0.3})\n"
          'try:\n'
          "    falling.observe('update_sheet', {'credit': 0.2})\n"
          'except ValueError as refused:\n'
          '    print(refused)   # a credit that falls is refused, so the page holds its credit at the most '
          'reached\n',
 'runs': 'python',
 'leads_to': (('yield_estimators/lessons/accumulation/accumulation_yield/stopping_an_open_ended_search.py',
               'the controller in full beside the other open-ended stops: its fit by rank, the adaptive bar, '
               'its outcomes, and the list end told after each unit'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/a_short_window_stop_for_hour_long_rounds.py',
               'the same controller tuned to the shortest window by the claim tester above, where each go is '
               'a round of an hour or more'),
              ('literature/lessons/literature_leaf_list_stop/ListBoundCompletionYieldController/a_completion_stop_with_one_more_condition_the_list_the_episode_keeps_is_empty.py',
               'the other circumstance, used by the reading children below: a completion stop with a list '
               'known at the start, for work with a finite target'),
              ('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'how to choose among completion, bounded quality, accumulation and a forecast of each step, '
               'from what the credit counts and what one go is'))}
