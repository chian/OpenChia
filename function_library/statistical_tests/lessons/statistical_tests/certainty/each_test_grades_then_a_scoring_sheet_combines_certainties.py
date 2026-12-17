LESSON = {'topic': "Grader, then the test's own reading as certainty, then a scoring sheet that combines certainties",
 'use_when': 'several kinds of evidence or several statistical tests bear on the same measures and their '
             'results are to be combined into one credit, while each test measures its uncertainty in its '
             'own way',
 'files': ('credit.py', 'task.py', 'messages/final_to_parent.py'),
 'with': ('Test',
          'scores_over_splits',
          'count_out_of',
          'single_measurement',
          'average_of_repeats',
          'one_more_run'),
 'says': 'Each test of this file is kept in two steps, and a scoring sheet is a third that comes after. The '
         'grader (scores_over_splits, count_out_of, single_measurement, average_of_repeats, one_more_run) '
         "takes the numbers a command printed and fills that test's sheet: what was measured with its "
         'denominators, the value, the range as this test measures it, its level, how it was measured, what '
         'is missing and what it assumes. The sheet holds no certainty and no threshold: a grader takes out '
         'what was measured, and judging how good it is belongs to what reads the sheet. Missing '
         'measurements make a sheet partial, not skipped: a sheet with anything under missing is still a '
         "sheet and is read for certainty like any other. The test's own reading, certainty(sheet, scale), "
         "turns that sheet into one certainty from 0 to 1 in that test's way. A scoring sheet then combines "
         'certainties and reads no range, so a task score from scores over splits and one from a count out '
         'of a number tried weigh alike when they are equally certain, and a new kind of result is added as '
         'a test with its own reading without the scoring sheet changing. The reason is that uncertainty is '
         "measured in a different way by each test, so no one rule reads every test's output: one formula "
         'that weighs every result by the width of its range would read the spread of scores over splits and '
         'the range of a count as one kind of number. What a scoring sheet weighs is certainty, not '
         'narrowness. These lines run as written:',
 'shows': 'from function_library.statistical_tests.statistical_tests import certainty, count_out_of, '
          'scores_over_splits\n'
          '\n'
          'over_splits = scores_over_splits([0.29, 0.31, 0.30, 0.28, 0.32])\n'
          'counted = count_out_of(6, 20)\n'
          'assert "certainty" not in over_splits and "certainty" not in counted  # a grader\'s sheet says '
          'what was measured\n'
          'read = [certainty(sheet, 0.4) for sheet in (over_splits, counted)]  # each read by its own test\n'
          'assert all(0.0 <= piece["certainty"] <= 1.0 and piece["certainty_how"] for piece in read)\n'
          'assert read[0]["certainty"] > read[1]["certainty"]  # then compared alike, by certainty only\n',
 'runs': 'python',
 'leads_to': (('statistical_tests/lessons/statistical_tests/certainty/how_sure_a_sheet_is.py',
               "the reading step: how certainty turns each test's sheet into one number from 0 to 1, and "
               'what TESTS holds for it'),
              ('statistical_tests/lessons/statistical_tests/Test/the_tests_are_options_an_episode_chooses.py',
               'the step before: which grader an Episode binds, and a grader of its own for a kind of result '
               'no test covers, which states its certainty itself'),
              ('judging/lessons/judging/certainty_of_judging/one_certainty_read_as_every_test_reads_it.py',
               'a grader outside these tests whose certainty is read by the same rule, so its score is '
               'combined on the same footing'),
              ('episodes/lessons/gene_annotation/organism_identification/grader_subscoring_sheet_scoring_sheet.py',
               "the design for the other case, where several tools' results about the same candidates are "
               'merged into one score: each kind of sheet is put on one scale by its reader and weighted by '
               'its typical strong value, all by code on the go that made it'))}
