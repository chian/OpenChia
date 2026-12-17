LESSON = {'topic': 'A statistical test by name: its grader, the measurements it takes and its certainty',
 'use_when': 'an Episode binds a test by the name a report or an entry gives, or needs to know which numbers '
             "a test's grader takes and in what order",
 'files': ('episode.py', 'task.py'),
 'says': "Test is a named tuple of three parts: grader, the function that fills the test's sheet; measures, "
         'the names of the measurements the grader takes, in the order it takes them ("count", "tried" for '
         'count_out_of; "scores" for scores_over_splits; "value" for single_measurement; "values" for '
         "average_of_repeats and one_more_run); and certainty, the function that reads that test's sheet as "
         "a certainty. TESTS holds one Test for each test by its name, and the same name is a sheet's "
         '"test". An Episode does not build a Test: it binds the grader it needs by name in episode.py and '
         'calls it from task.py with the numbers a command printed, in the order measures names. The fuller '
         'lesson is of certainty.',
 'leads_to': (('statistical_tests/lessons/statistical_tests/Test/the_tests_are_options_an_episode_chooses.py',
               'how a design chooses which test to bind, and the grader of its own it writes for a kind of '
               'result no test covers'),
              ('statistical_tests/lessons/statistical_tests/certainty/how_sure_a_sheet_is.py',
               "the fuller lesson: how certainty reads a sheet through its Test's certainty function, and "
               "what the number means beside other tests'"),
              ('statistical_tests/lessons/statistical_tests/scores_over_splits/grading_scores_and_reporting_the_sheet.py',
               'how the task hands the bound grader the numbers its commands printed and reports the sheet '
               'unchanged to the parent'))}
