LESSON = {'topic': 'What goes into score_history: one score after each go that tried to earn, and none for a go that '
          'could not',
 'use_when': 'building the record an accumulation estimate is fitted to, when some goes only prepare, look '
             'around or could do nothing, and must not count as tries that earned nothing',
 'files': ('yield_estimator.py', 'task.py'),
 'says': 'Every score after the first in score_history is an observation: it adds one to the goes the gain '
         'is spread over (or what was on offer before it to the exposure), so an entry with no gain pulls '
         'the expectation down as evidence that little is left to earn. accumulation_yield cannot tell a go '
         "that tried and earned nothing from a go that could not earn; it has no mark for 'no observation', "
         "so a yield_estimator.py of one's own that calls it leaves such goes out of score_history. The "
         'library\'s ready rules do it by a word: a go whose outcome holds "nothing_done" with a true value '
         'is left out of everything, its seconds too, so task.py writes that word on a go that did nothing. '
         'Goes of reading and looking around before the first earning go, written in as goes that earned '
         'nothing, sink the fitted rate for good: the expectation can fall under the bar while the one '
         'product that finishes the goal is still to be made, and the Episode is stopped one step short of '
         'it. So before fitting, be strict about which goes are attempts: a go that was never trying to earn '
         'is not a failure to earn.',
 'shows': 'from function_library.yield_estimators.accumulation import accumulation_yield\n'
          '\n'
          '# Three goes of preparation written in as goes that earned nothing stop the run ...\n'
          'padded = accumulation_yield([0.0, 0.0, 0.0, 0.0, 1.0, 1.0], initial_expectation=1.0, '
          'score_resolution=0.4)\n'
          'assert padded.outcome == "saturated"\n'
          '# ... where the same record with only the goes that tried to earn goes on.\n'
          'tried = accumulation_yield([0.0, 1.0, 1.0], initial_expectation=1.0, score_resolution=0.4)\n'
          'assert tried.outcome == "continue"\n',
 'runs': 'python',
 'leads_to': (('yield_estimators/lessons/stop_rules/observations/which_goes_task_py_marks_nothing_done.py',
               'Which goes task.py marks nothing_done and which it must leave unmarked, as the example '
               "Episodes do, and how observations(record) gives a fit of one's own only the goes that "
               'tried.'),
              ('yield_estimators/lessons/accumulation/accumulation_yield/stopping_an_open_ended_search.py',
               'The forecast this record is fitted to, when it says saturated or complete, and the ready '
               'rule open_search, which leaves marked goes out by itself.'))}
