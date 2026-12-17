LESSON = {'topic': 'What a reading of the clock is for: a choice a go makes about time, not how long a go took',
 'use_when': 'deciding whether an Episode needs to read the time at all, or how its stop rule learns how '
             'long each go took',
 'files': ('task.py', 'episode.py', 'yield_estimator.py'),
 'says': 'now() is time.time(): the seconds since the epoch by the wall clock, which can be set back, so the '
         "difference of two readings is not sure to be zero or more. Binding it is not how an Episode's goes "
         'get timed. The library\'s ready stop rules (stop_rules) take each go\'s time from the "seconds" of '
         "its record entry, which the runner measures around every go itself, so that, in the stop rules' "
         "own words, nothing is read that a task must remember to write into its outcome, and any task's "
         'goes give a known fit. A folder whose yield_estimator.py binds one of those rules has its goes '
         'timed with no reading of the clock. Bind now when a choice inside a go turns on the time, such as '
         'how much of a time the task allows is left; it is then read through tools so the reading is a '
         'recorded call, as the lesson on reading the time through a tool says. now() holds no fixed number.',
 'leads_to': (('yield_estimators/lessons/stop_rules/spans/a_go_counts_for_its_real_time.py',
               'how the seconds the runner puts on each go enter a ready stop rule: counted in typical goes '
               'only when the task names a time limit, and every go counting as one go otherwise'),
              ('clock/lessons/clock/now/reading_the_time_through_a_tool.py',
               'how now is bound in TOOLS and called through tools, so the reading is a recorded call and a '
               'go made again after a cut sees the same time'),
              ('records/lessons/own_outcomes/outcome_page/what_a_deciding_episode_is_shown_of_its_own_record.py',
               'when the choice turns on the time already spent: the deciding model is shown the real time '
               'passed as recorded for the last completed go (time_accounting), with no clock read while the '
               'decision is built'))}
