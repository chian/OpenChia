LESSON = {'topic': 'The fixed numbers of reading a sheet as certainty: the floor of one measurement, the top of 1, '
          'and the scale',
 'use_when': 'tuning how much one bare number weighs beside a measured range in a credit, or reading why a '
             'wide range comes out exactly as sure as a single number',
 'files': ('credit.py',),
 'with': ('certainty_of_scores_over_splits',
          'certainty_of_count_out_of',
          'certainty_of_single_measurement',
          'certainty_of_average_of_repeats',
          'certainty_of_one_more_run'),
 'says': "SETTINGS['single_measurement_certainty'], 0.5, is the certainty of one number measured once and "
         'the floor of every other reading: each other test gives 1 less its range as a share of the scale, '
         'raised to 0.5 when that is lower and held at 1 at the top. The code says why there is a floor: one '
         "measurement 'has nothing to measure its uncertainty from', and 'no test that measured more is less "
         "certain than this', so measuring again never costs a result certainty. So a range wider than half "
         'the scale reads exactly as sure as one number, and only a narrower range earns more. The value is '
         'a setting of scoring: no Episode makes a choice it takes away; it sets how much one bare number '
         'weighs beside a measured range wherever certainties are combined, and it is changed in SETTINGS, '
         'for every test at once. The other numbers are arithmetic of the reading, and certainty_how names '
         'the scale to six significant figures. The scale is taken by its size, so a measure that runs '
         'downward reads the same as one that runs upward. A scale of 0 gives certainty 1 to a range of no '
         'size and the floor to any other. A sheet with no range (one score or run, nothing tried, or '
         'single_measurement) reads at the floor. A sheet whose range has no size because every score or run '
         'was the same reads as certainty 1, though its assumptions then say the true uncertainty is larger '
         'than its range: the reading looks at the range and not at the assumptions. These lines run as '
         'written:',
 'shows': 'from function_library.statistical_tests.statistical_tests import SETTINGS, certainty, '
          'count_out_of, one_more_run, scores_over_splits, single_measurement\n'
          '\n'
          'floor = SETTINGS["single_measurement_certainty"]\n'
          'assert certainty(single_measurement(0.4), 1.0)["certainty"] == floor\n'
          'assert certainty(one_more_run([0.2]), 1.0)["certainty"] == floor  # no range yet\n'
          'assert certainty(count_out_of(0, 2), 1.0)["certainty"] == floor  # a range wider than half the '
          'scale\n'
          'sheet = scores_over_splits([0.29, 0.31, 0.30, 0.28, 0.32])\n'
          'assert certainty(sheet, -0.4) == certainty(sheet, 0.4)  # a measure that runs downward reads the '
          'same\n'
          'assert certainty(scores_over_splits([0.3, 0.3, 0.3]), 0.4)["certainty"] == 1.0  # a range of no '
          'size\n',
 'runs': 'python',
 'leads_to': (('statistical_tests/lessons/statistical_tests/certainty/each_test_grades_then_a_scoring_sheet_combines_certainties.py',
               "the path where this floor takes effect: each test's sheet read as certainty, and the "
               'certainties of different tests combined in one scoring sheet that reads no range'),
              ('judging/lessons/judging/certainty_of_judging/one_certainty_read_as_every_test_reads_it.py',
               "the stand-in judge's reading, which uses this same floor from SETTINGS, which is what lets "
               "its score be compared with the tests'"))}
