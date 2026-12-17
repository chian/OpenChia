LESSON = {'topic': "Why one more run's range settles at the spread while the average's closes in, and the numbers "
          'both use',
 'use_when': 'deciding how many runs with fresh randomness to make, and which of the two repeat tests a '
             'measure is read through',
 'files': ('task.py', 'credit.py'),
 'with': ('average_of_repeats',),
 'says': 'average_of_repeats and one_more_run take the same values, one a run, and work out the same things '
         "from them; each sheet keeps both ranges under measured. The average's reach is Student's t, with "
         'one less than the number of runs as degrees of freedom, times the spread over the square root of '
         "the number of runs, so it closes in as runs are added. One more run's reach is the same t times "
         "the spread times the square root of 1 plus 1 over the number of runs, and the code says why: 'One "
         'further run differs from the mean of these by its own draw and by how far this mean is off: the '
         "two add.' The 1 is the further run's own draw, which no number of runs removes, so its reach "
         'settles near 1.96 times the spread at level 0.95 and its certainty levels off however many runs '
         'are made. So more runs buy certainty for a measure about the procedure, and little for a measure '
         'about one thing made once. level is 0.95 unless the caller gives another, kept under parameters. '
         'The t quantile is found by bisection down to the last bit a double holds, from the incomplete beta '
         'function by its continued fraction, which stops when a step changes the fraction by less than '
         '1e-15 and raises ArithmeticError if it has not settled within a million steps; quantiles are '
         'cached for 1024 pairs of degrees of freedom and level. These are tolerances and guards of '
         'arithmetic, shared with scores_over_splits, and no decision of an Episode turns on them. Fewer '
         'than two values give no range, and missing says to run the procedure again with other randomness; '
         'values all the same give a range of no size and the assumption ALL_THE_SAME says what that usually '
         'means. These lines run as written:',
 'shows': 'import statistics\n'
          '\n'
          'from function_library.statistical_tests.statistical_tests import average_of_repeats, certainty, '
          'one_more_run\n'
          '\n'
          'runs = [round(0.19 + 0.04 * ((i * 17) % 40) / 40, 4) for i in range(40)]  # 40 different values\n'
          'few = runs[:5]\n'
          'def width(sheet):\n'
          '    return sheet["upper"] - sheet["lower"]\n'
          'assert width(average_of_repeats(runs)) < width(average_of_repeats(few)) / 4  # the average closes '
          'in\n'
          'assert (one_more_run(runs)["upper"] - one_more_run(runs)["value"]) / statistics.stdev(runs) > '
          '1.96  # one run does not\n'
          'assert certainty(one_more_run(runs), 0.1)["certainty"] < certainty(average_of_repeats(runs), '
          '0.1)["certainty"]\n',
 'runs': 'python',
 'leads_to': (('statistical_tests/lessons/statistical_tests/scores_over_splits/splits_of_one_data_set_or_runs_with_fresh_randomness.py',
               "the test that works out the mean's range by the same t arithmetic for hold-out splits of one "
               'data set, and why taking other things for granted makes it a test of its own'),
              ('statistical_tests/lessons/statistical_tests/certainty/the_floor_of_one_measurement_and_the_numbers_of_the_reading.py',
               'how a range is read as a certainty: why fewer than two runs read at the floor and runs all '
               'the same read as 1 though their assumptions say otherwise'))}
