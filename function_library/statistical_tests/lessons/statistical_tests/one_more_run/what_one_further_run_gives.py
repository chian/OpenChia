LESSON = {'topic': 'The range of what one further run is expected to give, for a result made once',
 'use_when': 'the measure is about one thing made once, such as the single model that will be handed in, and '
             'several independent runs of the procedure are available',
 'files': ('task.py', 'episode.py'),
 'says': 'one_more_run(values, level=0.95) takes one value for each independent run, each with randomness of '
         'its own, and returns a sheet whose value is the mean and whose lower and upper are the range one '
         'more run is expected to fall in at level. That range is wider than the range of the average and '
         'does not close in as runs are added; it settles at the spread of the runs, so it is the honest one '
         'for a measure about a single thing made once. It is the sister of average_of_repeats, which gives '
         "the range of the procedure's average from the same values; the fuller lesson is of "
         'average_of_repeats. With fewer than two values lower, upper and level are None and missing says '
         'why. A value that is not a finite number raises ValueError.',
 'leads_to': (('statistical_tests/lessons/statistical_tests/average_of_repeats/the_average_of_independent_runs.py',
               "the fuller lesson: choosing between this range and the average's by whether the measure is "
               'about the one thing made or about the procedure, with lines that run'),
              ('statistical_tests/lessons/statistical_tests/one_more_run/why_its_range_settles_and_the_average_closes_in.py',
               'why this range settles at the spread however many runs are made, and so how many runs are '
               'worth making'),
              ('statistical_tests/lessons/statistical_tests/scores_over_splits/splits_of_one_data_set_or_runs_with_fresh_randomness.py',
               'the test that fits instead when the numbers are scores over hold-out splits of one data set, '
               'not runs with randomness of their own'))}
