LESSON = {'topic': 'Entering one number measured once, which states no range and the least certainty',
 'use_when': 'a measure has one number from one command and no repeat of it, so there is nothing to measure '
             'its uncertainty from',
 'files': ('task.py', 'episode.py'),
 'says': 'single_measurement(value) is the test for one number measured once. Its sheet holds the number as '
         'value and always has lower, upper and level as None, with missing saying that a repeat, or a test '
         'built to give a range, would state the uncertainty. It states the lowest certainty the library '
         'gives, the single_measurement_certainty in SETTINGS, and no other test is ever less certain. When '
         'the same thing can be measured again (several splits, several runs, a count out of a number '
         'tried), use the test that fits that instead, since it can say how sure the result is. A value that '
         'is not a finite number, or a boolean, raises ValueError. These lines run as written:',
 'shows': 'from function_library.statistical_tests.statistical_tests import single_measurement\n'
          '\n'
          'sheet = single_measurement(0.4)\n'
          'assert sheet["value"] == 0.4\n'
          'assert sheet["lower"] is None and sheet["upper"] is None and sheet["level"] is None\n'
          'assert sheet["missing"]\n'
          'try:\n'
          '    single_measurement(float("nan"))\n'
          'except ValueError:\n'
          '    pass\n'
          'else:\n'
          '    raise AssertionError("a number that is not finite is refused")\n',
 'runs': 'python',
 'leads_to': (('statistical_tests/lessons/statistical_tests/scores_over_splits/splits_of_one_data_set_or_runs_with_fresh_randomness.py',
               'which test to use instead when the same thing was measured several times: scores over '
               'hold-out splits of one data set, or runs with randomness of their own'),
              ('statistical_tests/lessons/statistical_tests/count_out_of/a_share_from_a_count_and_the_number_tried.py',
               'the test to use instead when the measure is how many of a number of tries came out one way'),
              ('statistical_tests/lessons/statistical_tests/certainty/the_floor_of_one_measurement_and_the_numbers_of_the_reading.py',
               'why one number reads at a certainty of 0.5, the floor every other test is held to, and how '
               'that setting weighs a bare number beside a measured range'),
              ('printed_numbers/lessons/printed_numbers/where_printed/a_row_with_what_shows_it.py',
               'how one number a command printed is reported up as a row with the command and the line that '
               'show it worked out'))}
