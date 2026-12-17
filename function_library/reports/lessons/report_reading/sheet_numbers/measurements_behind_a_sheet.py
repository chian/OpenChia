LESSON = {'topic': 'The measurements a reported sheet was filled from',
 'use_when': 'a child Episode reports a sheet row and the measurements it stands on must be found in the '
             'printed lines',
 'files': ('messages/read_from_child.py',),
 'says': "sheet_numbers(row) returns the list of numbers that the row's sheet was filled from: for a library "
         "test, the numbers under measured by the test's own measurement names, and for any other sheet, "
         'every number under measured. A row without a sheet mapping gives an empty list. shown_problem is '
         'then asked whether those numbers were printed by the command, so a sheet is taken only when each '
         'of its measurements stands shown.',
 'leads_to': (('reports/lessons/report_reading/read_report/the_child_grades_the_parent_takes_the_report.py',
               'how a child reports a sheet row so these numbers are found, with every printed line that '
               'holds them under shown_by, and how the parent then takes the sheet only when the grader '
               'gives it again'),)}
