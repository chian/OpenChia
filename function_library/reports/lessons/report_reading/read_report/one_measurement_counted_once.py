LESSON = {'topic': 'One measurement reported twice, alone and inside a sheet, is counted once, keeping the more '
          'certain',
 'use_when': 'a child reports both a summary number and the sheet of the test it came from (the mean of its '
             "fold scores and the fold scores' sheet), and the parent must not count the same result twice "
             'in its credit',
 'files': ('messages/read_from_child.py', 'credit.py'),
 'says': 'After read_report has taken every row of a report, it looks for a single measurement that stands '
         'beside a sheet of a test of several measurements for the same measure, run, go and command '
         '("printed_by"), whose value is the sheet\'s value to the digits the single one was written with. '
         'Such a pair is one task score: the more certain row is kept, and the other is listed under written '
         'with "counted_once": True and the reason. For example, the mean of five folds written as 0.428155, '
         'beside the scores_over_splits sheet of the same folds, whose value is 0.42815440000000005, is one '
         'task score: the sheet is taken and the single is not. The pair is chosen between by certainty and '
         'not by which test filled it; certainty is what puts the two on one footing, since uncertainty '
         'carries across different statistical tests and lets results be scored like for like even though '
         'the test and the grader differ. A row given twice, identical, in one report is taken once too, the '
         'second listed as "this report already gave the same row".\n'
         '\n'
         'Its fixed numbers, each a tolerance or a tie rule inside scoring code, where no choice of an '
         'Episode turns on it: "to the digits it was written with" is within one unit of the single '
         "number's last written digit (a single 0.4233 matches a sheet of 0.42333..., a single 0.6 does not "
         'match it), the bound widened by a billionth of itself (1 + 1e-9); a whole number has a unit of 1, '
         'and a number that Python writes with an exponent (1e-05) is read as having no digits after the '
         'point, so its unit is 1 as well; on equal certainty the sheet is kept; a row with no certainty '
         'reads as 0 in the comparison. Only a single measurement and a sheet are ever paired, never two '
         'single measurements, so five split scores reported one by one, with no sheet beside them, stay '
         'five rows. These lines run as written:',
 'shows': 'from function_library.reports.report_reading import read_report\n'
          'from function_library.statistical_tests.statistical_tests import scores_over_splits\n'
          '\n'
          'measures = [{"name": "accuracy", "without_work": 0.0, "target": 1.0}]\n'
          'command = "python3 cv.py"\n'
          'folds = {"measure": "accuracy", "sheet": scores_over_splits([0.4, 0.45, 0.42]), "go": 3,\n'
          '         "shown_by": {"command": command, "line": ["fold scores: 0.4 0.45 0.42"]}}\n'
          'mean = {"measure": "accuracy", "value": 0.4233, "go": 3, "shown_by": {"command": command, "line": '
          '"mean: 0.4233"}}\n'
          'other = {"measure": "accuracy", "value": 0.6, "go": 3, "shown_by": {"command": command, "line": '
          '"last: 0.6"}}\n'
          'read = read_report("child", {"found": {"folds": folds, "mean": mean, "other": other}}, measures, '
          '1)\n'
          'assert [(r["test"], r["value"]) for r in read["rows"]] == [("scores_over_splits", '
          '0.42333333333333334), ("single_measurement", 0.6)]\n'
          'assert read["written"][0]["counted_once"] is True and read["written"][0]["value"] == 0.4233\n',
 'runs': 'python',
 'leads_to': (('reports/lessons/report_reading/read_report/the_child_grades_the_parent_takes_the_report.py',
               'the two forms that are paired here, a single row and a sheet the child graded with a test, '
               'and how a parent takes each from the report alone'),)}
