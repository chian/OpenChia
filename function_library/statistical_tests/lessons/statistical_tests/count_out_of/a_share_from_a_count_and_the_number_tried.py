LESSON = {'topic': 'Grading a count out of a number tried (files that pass among files run) as a share with its range',
 'use_when': 'a measure is how many of a number of tries came out one way, such as tests passed out of tests '
             'run, and the Episode reports its certainty',
 'files': ('task.py', 'episode.py'),
 'says': 'count_out_of(count, tried, level=0.95) is the test for a result that is a count out of a number '
         'tried. It returns a sheet whose value is count / tried and whose lower and upper are the Wilson '
         'score range of that share at level, which always lies within 0 and 1. Give it the two numbers a '
         'command printed, as printed: a float that is a whole number (6.0) is taken as that number, but a '
         'negative, a boolean, a fraction or a count above the number tried raises ValueError. When nothing '
         'was tried the sheet has no value and no range, and its missing says so. In episode.py it is bound '
         'by name beside run_command, and the task calls it as await tools["count_out_of"](count, tried) and '
         'reports the sheet unchanged. When the measure is itself a count, not a share, this test does not '
         'fit. These lines run as written:',
 'shows': 'from function_library.statistical_tests.statistical_tests import count_out_of\n'
          '\n'
          'sheet = count_out_of(6, 20)\n'
          'assert sheet["test"] == "count_out_of" and sheet["value"] == 0.3\n'
          'assert 0.0 <= sheet["lower"] < 0.3 < sheet["upper"] <= 1.0\n'
          'assert count_out_of(6.0, 20.0) == sheet\n'
          'assert count_out_of(0, 0)["value"] is None and count_out_of(0, 0)["missing"]\n'
          'try:\n'
          '    count_out_of(7, 6)\n'
          'except ValueError:\n'
          '    pass\n'
          'else:\n'
          '    raise AssertionError("a count over the number tried is refused")\n',
 'runs': 'python',
 'leads_to': (('statistical_tests/lessons/statistical_tests/count_out_of/the_numbers_inside_it_and_few_tries.py',
               'how sure a share from few tries reads and how its certainty firms up as more is tried, with '
               'the guards inside the Wilson range'),
              ('statistical_tests/lessons/statistical_tests/scores_over_splits/grading_scores_and_reporting_the_sheet.py',
               "how the task's report carries the sheet unchanged to the parent, with the go, the command "
               'and the printed lines under shown_by'),
              ('statistical_tests/lessons/statistical_tests/certainty/how_sure_a_sheet_is.py',
               'how the sheet is read as one certainty from 0 to 1 that combines with the certainty of other '
               'measures'))}
