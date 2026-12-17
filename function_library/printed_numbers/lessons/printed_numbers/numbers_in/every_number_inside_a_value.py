LESSON = {'topic': 'Listing every number inside a report with the path to it',
 'use_when': "a parent reads a child's report and needs every number it holds, to find those that were not "
             'given as evidence',
 'files': ('messages/read_from_child.py',),
 'says': 'numbers_in(value) walks a JSON value and returns a list of (path, number), the path a tuple of the '
         'keys and list positions that lead to the number. Numbers inside strings are text and are not '
         'found, and a boolean is not a number. It does not judge a number or look at where it came from; to '
         'know whether a command printed one, ask printed_by. It recurses, so a value nested deeper than the '
         "interpreter's recursion limit raises RecursionError, whereas row_forms does not. These lines run "
         'as written:',
 'shows': 'from function_library.printed_numbers.printed_numbers import numbers_in\n'
          '\n'
          'assert numbers_in({"a": [1, "2", True], "b": 0.5}) == [(("a", 0), 1), (("b",), 0.5)]\n'
          'assert numbers_in("7") == []\n',
 'runs': 'python',
 'leads_to': (('printed_numbers/lessons/printed_numbers/row_forms/find_the_rows_a_report_holds.py',
               'the walk to use when only the rows with a measure, a value and a go are wanted, which also '
               'never raises however deep the report is nested'),
              ('reports/lessons/report_reading/sheet_numbers/measurements_behind_a_sheet.py',
               'where the library walks a reported sheet with it: the measurements under measured, each of '
               'which must then stand shown in the printed lines'),
              ('reports/lessons/report_reading/read_report/reading_a_childs_report.py',
               "how a parent's reading of a report sorts its numbers into task scores and numbers only "
               'written, each written one with where it stood and why it was not taken'))}
