LESSON = {'topic': 'The tests are options an Episode chooses, and a kind of result none of them fits gets a grader of '
          "the Episode's own",
 'use_when': 'designing how an Episode grades its own measured results: whether to bind a library test and '
             'which one, or to write a grader of its own for a kind of result no library test covers',
 'files': ('episode.py', 'task.py', 'messages/final_to_parent.py'),
 'with': ('certainty',),
 'says': 'TESTS holds tests an Episode may bind; none of them runs unless an Episode calls it, and which '
         'test fits, on what and when is the choice of the Episode that knows the situation. A statistic '
         'that code chose and ran unasked would take that choice away; the tests are general tools of '
         'thought, kept as options for a design, such as an Episode that builds a model. A stop rule is '
         'apart: it fits a formula of its own, and the statistic of that fit belongs in it. So a design '
         'binds in episode.py the grader it needs under its name in TESTS, and its task hands it the numbers '
         "its commands printed in the order the Test's measures name. For a kind of result no test here "
         'covers, the Episode writes a grader of its own, which fills a sheet that holds test, measured, '
         'value, certainty (a number from 0 to 1), certainty_how and assumptions, stating its certainty '
         'itself since TESTS has no reading for it. A parent reading reports takes such a sheet when every '
         'part is there and the numbers under measured were printed by the command it names; a sheet whose '
         'test is in TESTS it works out again from its measurements and takes only when it is what the '
         'library grader gives. These lines run as written:',
 'shows': 'from function_library.statistical_tests.statistical_tests import TESTS\n'
          '\n'
          'chosen = TESTS["count_out_of"]  # bound by name in episode.py: only the test this Episode uses\n'
          'printed = {"tried": 20, "count": 6}\n'
          'sheet = chosen.grader(*(printed[name] for name in chosen.measures))\n'
          'assert sheet["value"] == 0.3 and "certainty" not in sheet  # a library sheet is read for '
          'certainty by its test\n'
          'assert 0.5 <= chosen.certainty(sheet, 1.0)["certainty"] <= 1.0\n',
 'runs': 'python',
 'leads_to': (('statistical_tests/lessons/statistical_tests/scores_over_splits/splits_of_one_data_set_or_runs_with_fresh_randomness.py',
               'which of the tests fits a result measured several times, by where the differences between '
               'the numbers come from'),
              ('statistical_tests/lessons/statistical_tests/scores_over_splits/grading_scores_and_reporting_the_sheet.py',
               'the binding, the call from the task and the report of the sheet, as lines that run'),
              ('reports/lessons/report_reading/read_report/the_child_grades_the_parent_takes_the_report.py',
               'how the parent takes the sheet: a library sheet only when it is what the grader gives for '
               "the printed measurements, a sheet of the Episode's own only when it holds every part of "
               'OWN_SHEET'))}
