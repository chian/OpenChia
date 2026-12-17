LESSON = {'topic': 'Reading a sheet as one certainty from 0 to 1, whichever test gave it',
 'use_when': "a measure's sheet is to be turned into a certainty that can be combined with the certainty of "
             'other measures, in credit or a stop rule',
 'files': ('credit.py', 'yield_estimator.py'),
 'with': ('certainty_of_scores_over_splits',
          'certainty_of_count_out_of',
          'certainty_of_single_measurement',
          'certainty_of_average_of_repeats',
          'certainty_of_one_more_run',
          'Test'),
 'says': 'certainty(sheet, scale) reads a sheet of one of the tests in TESTS as the test that filled it '
         'says, and returns {"certainty": a number from 0 to 1, "certainty_how": one sentence saying how it '
         'was reached}. The scale is the size of the quantity the sheet is read for, the way from the '
         "measure's value with no work to its target, and the certainty is 1 less the sheet's range as a "
         'share of that scale, never below the certainty of one measurement and never above 1; a sheet with '
         'no range gets the certainty of one measurement, which SETTINGS names as '
         'single_measurement_certainty. The same number means the same whatever test gave the sheet, so '
         "pieces from different tests can be combined by it, and only the certainty is read, never a test's "
         'range. TESTS maps each test name to a Test, a tuple of its grader, the names of the measurements '
         'the grader takes in order, and its certainty function. The five certainty_of_ functions are what '
         "TESTS holds: call certainty, which looks the sheet's own test up, and not one of them directly. A "
         'sheet whose test is not in TESTS raises KeyError. These lines run as written:',
 'shows': 'from function_library.statistical_tests.statistical_tests import SETTINGS, TESTS, certainty, '
          'count_out_of, single_measurement\n'
          '\n'
          'wide = certainty(count_out_of(6, 20), 1.0)\n'
          'assert 0.5 <= wide["certainty"] < 1.0 and wide["certainty_how"]\n'
          'assert certainty(single_measurement(0.4), 1.0)["certainty"] == '
          'SETTINGS["single_measurement_certainty"]\n'
          'assert certainty(count_out_of(6, 20), 0.1)["certainty"] == '
          'SETTINGS["single_measurement_certainty"]\n'
          'assert TESTS["count_out_of"].measures == ("count", "tried")\n',
 'runs': 'python',
 'leads_to': (('statistical_tests/lessons/statistical_tests/certainty/the_floor_of_one_measurement_and_the_numbers_of_the_reading.py',
               'the numbers of the reading: why the floor is 0.5 and is a setting of scoring, how a scale of '
               '0 or one that runs downward reads, and why a range of no size reads as 1'),
              ('statistical_tests/lessons/statistical_tests/certainty/each_test_grades_then_a_scoring_sheet_combines_certainties.py',
               'the whole path a certainty is one step of: a grader fills the sheet, the test reads it as '
               'certainty, and a scoring sheet combines certainties and reads no range'),
              ('statistical_tests/lessons/statistical_tests/certainty/certainty_for_one_answer_and_for_a_score_to_improve.py',
               'how a credit or a stop rule uses the certainty: alone for one answer to get right, times '
               'progress for a score to make better, and how the scale is set from the target'),
              ('judging/lessons/judging/certainty_of_judging/one_certainty_read_as_every_test_reads_it.py',
               "a reading outside TESTS that follows the same rule and the same floor, so a stand-in judge's "
               "score is weighed beside these tests' on one footing"))}
