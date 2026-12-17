LESSON = {'topic': 'Scores over hold-out splits of one data set, told apart from runs with fresh randomness, and what '
          'its range leaves out',
 'use_when': 'a result was measured several times and the question is which test fits: parts of one data set '
             'scored in turn (cross-validation folds), or a procedure run again with new randomness (other '
             'seeds, a stochastic simulation run again)',
 'files': ('task.py', 'credit.py'),
 'with': ('average_of_repeats', 'one_more_run'),
 'says': 'scores_over_splits(scores, level=0.95) is for one model scored on several different hold-out parts '
         'of the same data, one score a part. Its value is the mean score and its range the range of that '
         "mean, from the spread of the scores times Student's t with one less than the number of scores as "
         "degrees of freedom, so that, in the code's words, 'the range holds the true mean in level of cases "
         "however few the scores are' when they are normal and independent. Choose among the tests by where "
         'the differences between the numbers come from. Hold-out parts of one data set share the cases the '
         'model was fitted on, so their scores agree more than independent ones would and the range is on '
         "the narrow side, as the sheet's assumptions say. Runs that each have randomness of their own are "
         'average_of_repeats, for a measure about the procedure, or one_more_run, for a measure about the '
         'one thing that will be handed in. The mean and the range of the mean are worked out the same way '
         'in scores_over_splits and average_of_repeats; what each takes for granted differs, and so they are '
         'two tests. What the range does not cover is also in its assumptions: a hold-out part unlike the '
         'data the judge uses gives a mean that is off by more than the range says, so a narrow range from '
         "the run's own splits can be sure and wrong. One score gives no range and missing says to score "
         'more splits; scores all the same give a range of no size and an assumption saying what that '
         'usually means. level 0.95 is a default the caller may change: the sheet keeps it under parameters, '
         'and a reader that checks a reported sheet works it out again with those parameters, so no decision '
         'is taken from the Episode by it. These lines run as written:',
 'shows': 'from function_library.statistical_tests.statistical_tests import average_of_repeats, '
          'scores_over_splits\n'
          '\n'
          'folds = [0.41, 0.38, 0.44, 0.40, 0.43]\n'
          'over_splits, repeats = scores_over_splits(folds), average_of_repeats(folds)\n'
          'assert [over_splits[key] for key in ("value", "lower", "upper")] == [repeats[key] for key in '
          '("value", "lower", "upper")]\n'
          'assert over_splits["assumptions"] != repeats["assumptions"]  # the same arithmetic, other things '
          'taken for granted\n'
          'assert any("narrow side" in said for said in over_splits["assumptions"])\n'
          'assert scores_over_splits([0.41])["lower"] is None and scores_over_splits([0.41])["missing"]\n'
          'assert scores_over_splits(folds, level=0.5)["parameters"] == {"level": 0.5}\n',
 'runs': 'python',
 'leads_to': (('statistical_tests/lessons/statistical_tests/average_of_repeats/the_average_of_independent_runs.py',
               'for runs with randomness of their own: choosing the average or one more run by whether the '
               'measure is about the procedure or the one thing handed in'),
              ('statistical_tests/lessons/statistical_tests/scores_over_splits/grading_scores_and_reporting_the_sheet.py',
               'how the task hands the test the scores its commands printed, as printed, and reports the '
               'sheet unchanged to the parent'),
              ('judging/lessons/judging/sheet_of/what_the_stand_in_judges_value_assumes.py',
               'this same range taken over the scores of versions a model wrote standing in for a judge, and '
               'why there the value runs high and is less certain than the range says'))}
