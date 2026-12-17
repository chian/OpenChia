LESSON = {'topic': "Certainty of scores over splits, which certainty calls and an Episode's own files do not",
 'use_when': 'a sheet of scores_over_splits is to be read as a certainty from 0 to 1 and the question is '
             'which function to call',
 'files': ('credit.py',),
 'says': 'certainty_of_scores_over_splits(sheet, scale) gives the range the mean of the scores is expected '
         'to lie in as a share of scale, as 1 less that share, never below the certainty of one measurement, '
         'and says how in certainty_how; a sheet that has no range gets the certainty of one measurement. It '
         "is the piece the library's TESTS holds for the test scores_over_splits, and certainty(sheet, "
         "scale) calls it through the sheet's own test. An Episode's files call certainty, which reads a "
         'sheet of any of the tests alike; the fuller lesson is of certainty.',
 'leads_to': (('statistical_tests/lessons/statistical_tests/certainty/how_sure_a_sheet_is.py',
               "the fuller lesson: certainty, which looks the sheet's test up and calls this, and what its "
               "number means beside other tests'"),
              ('statistical_tests/lessons/statistical_tests/scores_over_splits/splits_of_one_data_set_or_runs_with_fresh_randomness.py',
               'what the range this certainty is read from leaves out: hold-out splits of one data set agree '
               'more than independent scores would, so a narrow range can be sure and wrong'))}
