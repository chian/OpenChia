LESSON = {'topic': "How certain the stand-in judge's value is, for a stop rule",
 'use_when': "a yield estimator or stop rule needs a certainty for the stand-in judge's score, read the way "
             'the statistical tests read a range',
 'files': ('yield_estimator.py', 'credit.py'),
 'says': 'certainty_of_judging(sheet, scale) takes the sheet sheet_of made and scale, the size of the whole '
         'range a score can take (1 for a share of yes), and returns {"certainty", "certainty_how"}. The '
         'certainty is 1 less the range the mean is expected to lie in, as a share of scale, never below '
         'what one measurement gives; with one version there is no range, so it is as certain as one '
         "measurement, and certainty_how says so. Use it to say how sure the Episode is of the judge's "
         'score, and keep certainty_how with it so the reader knows how the number was made.',
 'leads_to': (('judging/lessons/judging/certainty_of_judging/one_certainty_read_as_every_test_reads_it.py',
               'its numbers and cases: the floor of one measurement, why versions that differ widely read as '
               '0.5 and versions that agree exactly as 1.0, and how a measure for a hidden judge puts it on '
               'each reading'),
              ('statistical_tests/lessons/statistical_tests/certainty/certainty_for_one_answer_and_for_a_score_to_improve.py',
               'how a credit or stop rule uses a certainty: alone for one answer to get right, times '
               'progress for a score to make better, and how the scale is chosen'),
              ('judging/lessons/judging/sheet_of/what_the_stand_in_judges_value_assumes.py',
               'what the range this certainty is read from leaves out, so the value runs high and is less '
               'certain than its range says'))}
