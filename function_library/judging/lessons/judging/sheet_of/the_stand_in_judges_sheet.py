LESSON = {'topic': "The stand-in judge's sheet: mean score, its range, and the answers behind it",
 'use_when': 'the answers of the stand-in judge are in and a number with its range, and what lies behind it, '
             'is needed for a report or for credit',
 'files': ('task.py', 'credit.py'),
 'says': 'sheet_of(versions, answers, read, reading) takes the versions, the answers_to booleans, what '
         "read_whole said of the file, and optionally the reading answers_to gave. A version's score is its "
         'share of yes. The sheet has test, value (the mean of the scores), lower and upper (the range the '
         'mean is expected to lie in, from how far the scores differ), level, measured, measured_by, '
         'parameters, assumptions, missing, answered (every question with yes or no) and answered_no. With '
         'one version the range cannot be worked out: lower is None and missing says so, so test for None '
         'before using the range. Versions all giving the same score are said in the assumptions, since then '
         'the true uncertainty is larger than the range. judge_file builds this sheet for you; call sheet_of '
         'directly only when you already hold the answers.',
 'shows': 'from function_library.judging.judging import sheet_of\n'
          '\n'
          'versions = [{"questions": ["a?", "b?"]}, {"questions": ["c?", "d?"]}]\n'
          'sheet = sheet_of(versions, [[True, False], [True, True]], {"text": "x"})\n'
          'assert sheet["test"] == "stand_in_judge"\n'
          'assert sheet["value"] == 0.75\n'
          'assert sheet["answered_no"] == [{"question": "b?", "versions": 1}]\n'
          'one = sheet_of(versions[:1], [[True, False]], {"text": "x"})\n'
          'assert one["lower"] is None and one["missing"]',
 'runs': 'python',
 'leads_to': (('judging/lessons/judging/sheet_of/what_the_stand_in_judges_value_assumes.py',
               'what each assumption on the sheet means for trusting the value, and how the range is '
               'computed, so that it can reach outside 0 and 1'),
              ('judging/lessons/judging/certainty_of_judging/how_certain_the_judges_value_is.py',
               'how the sheet is turned into one certainty for credit or a stop rule'),
              ('judging/lessons/judging/answered_no/every_no_given_the_episode_shows_them.py',
               'how the questions answered no on the sheet reach the Episode or the child that can mend the '
               'file, every one of them'),
              ('statistical_tests/lessons/statistical_tests/certainty/each_test_grades_then_a_scoring_sheet_combines_certainties.py',
               'why a sheet holds no certainty and no threshold, and how sheets of different tests are '
               'combined afterwards through their certainties'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'where this sheet stands among the steps from a raw result to a score: one handed-in file '
               'read by one stand-in judge needs no subscoring sheet, and its share of yes is added into '
               'credit so a file not yet judged takes nothing away'))}
