LESSON = {'topic': "The stand-in judge's certainty, read by the same rule as every statistical test's, and what it "
          'gives when versions agree',
 'use_when': 'a score made by a model standing in for a judge must be weighed beside scores from other tests '
             'in one credit or stop rule, as certain as its spread says',
 'files': ('credit.py', 'yield_estimator.py'),
 'says': "certainty_of_judging turns the sheet's range into a certainty by the rule the statistical tests "
         "use for a range, so the stand-in judge's score is weighed beside any other test's on one footing: "
         'uncertainty is a concept that translates across different statistical tests, so scores can be '
         'compared like for like even though the test and the grader differ. An Episode that holds a measure '
         'for the hidden judge puts this certainty on the row each reading makes, with scale the size of '
         "that measure's scale; how far the measure is established is then the score's progress times its "
         "certainty, and while its best score is the stand-in judge's with a certainty below 1, the Episode "
         'is shown that the score lacks certainty, from how far its versions differ. Its numbers: certainty '
         'is 1 less the size of the range as a share of scale, at most 1 and never below '
         'statistical_tests.SETTINGS["single_measurement_certainty"], 0.5, the certainty that module gives '
         "one measurement taken once; it is that module's setting, shared by every test, which is what lets "
         'the certainties be compared. One version gives no range, so 0.5, and certainty_how says so. Two '
         'versions whose scores differ widely give a range larger than the scale, so 0.5 as well. Two or '
         'more versions that give exactly the same score give a range of no size, so certainty 1.0, while '
         "the sheet's assumptions say that then the true uncertainty is larger than the range says.",
 'shows': 'from function_library.judging.judging import certainty_of_judging, sheet_of\n'
          '\n'
          'versions = [{"questions": ["a?", "b?"]}, {"questions": ["c?", "d?"]}]\n'
          'assert certainty_of_judging(sheet_of(versions[:1], [[True, False]], {}), 1.0)["certainty"] == '
          '0.5\n'
          'assert certainty_of_judging(sheet_of(versions, [[True, True], [True, False]], {}), '
          '1.0)["certainty"] == 0.5\n'
          'assert certainty_of_judging(sheet_of(versions, [[True, False], [False, True]], {}), '
          '1.0)["certainty"] == 1.0',
 'runs': 'python',
 'leads_to': (('statistical_tests/lessons/statistical_tests/certainty/how_sure_a_sheet_is.py',
               'the rule this follows, as every statistical test of the library reads its sheet, and why the '
               'same certainty means the same whatever test gave it'),
              ('statistical_tests/lessons/statistical_tests/certainty/each_test_grades_then_a_scoring_sheet_combines_certainties.py',
               'how a scoring sheet combines the certainties of different tests and reads no range, which is '
               "what weighing this score beside other tests' needs"),
              ('statistical_tests/lessons/statistical_tests/certainty/certainty_for_one_answer_and_for_a_score_to_improve.py',
               'why what is established is progress times certainty for a score to make better and certainty '
               'alone for one answer to get right, and how the scale is set from the target'),
              ('statistical_tests/lessons/statistical_tests/certainty/the_floor_of_one_measurement_and_the_numbers_of_the_reading.py',
               'why the floor of 0.5 is a setting of scoring shared by every test, changed in one place, and '
               'how a range of no size reads beside its assumptions'))}
