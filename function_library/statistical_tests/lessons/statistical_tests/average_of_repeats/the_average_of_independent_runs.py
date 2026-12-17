LESSON = {'topic': 'The average of several independent runs with randomness, when the measure is about the procedure',
 'use_when': 'the same quantity was measured from fresh runs with randomness of their own (different seeds, '
             'a stochastic simulation run again) and the measure is about the procedure, not one result',
 'files': ('task.py', 'episode.py'),
 'with': ('one_more_run',),
 'says': 'average_of_repeats(values, level=0.95) takes one value for each independent run and returns a '
         "sheet whose value is their mean and whose lower and upper are the range the procedure's true "
         'average lies in at level; that range closes in as runs are added. one_more_run(values, level=0.95) '
         'takes the same values and gives the same value, but its range is where one further run is expected '
         'to fall, which does not close in and settles at the spread of the runs. Choose by what the measure '
         'is about: the average for a measure about the procedure, one_more_run for a measure about one '
         'thing made once, such as the single model that will be handed in; read through the average, that '
         'measure looks surer than it is. Both sheets hold both ranges in measured (range_of_average and '
         'range_of_one_run). With fewer than two values there is no range and missing says why; a run must '
         'have randomness of its own and be none chosen or dropped for what it gave. These lines run as '
         'written:',
 'shows': 'from function_library.statistical_tests.statistical_tests import average_of_repeats, '
          'one_more_run\n'
          '\n'
          'runs = [0.21, 0.19, 0.22, 0.20, 0.23]\n'
          'average, one = average_of_repeats(runs), one_more_run(runs)\n'
          'assert abs(average["value"] - 0.21) < 1e-9 and average["value"] == one["value"]\n'
          'assert one["upper"] - one["lower"] > average["upper"] - average["lower"]\n'
          'assert average["measured"]["range_of_one_run"] == [one["lower"], one["upper"]]\n'
          'assert average_of_repeats([0.2])["lower"] is None\n',
 'runs': 'python',
 'leads_to': (('statistical_tests/lessons/statistical_tests/one_more_run/why_its_range_settles_and_the_average_closes_in.py',
               "why the average's range closes in as runs are added while one more run's settles at the "
               'spread, the numbers both use, and what that means for how many runs to make'),
              ('statistical_tests/lessons/statistical_tests/scores_over_splits/splits_of_one_data_set_or_runs_with_fresh_randomness.py',
               'the test for scores over hold-out splits of one data set, which works out the same mean and '
               'range but takes other things for granted'),
              ('statistical_tests/lessons/statistical_tests/scores_over_splits/grading_scores_and_reporting_the_sheet.py',
               'how the task hands the test the values its commands printed and reports the sheet unchanged '
               'to the parent'))}
