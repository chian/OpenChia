LESSON = {'topic': 'Finding every row a report holds, the objects with a measure, a value and a go',
 'use_when': "a parent reads a child's report and must find the rows that give a number for a measure, "
             'wherever they stand in it',
 'files': ('messages/read_from_child.py',),
 'says': 'row_forms(value) walks a report and returns every object that holds the keys "measure", "value" '
         'and "go", in the order found, each as {"measure", "value", "go", "command" (as given, or None), '
         '"at": the tuple of keys and list positions leading to it}, () when value itself is one. Other keys '
         'do not matter and nothing here judges what the row holds: whether its number was printed is for '
         'printed_by. A row inside another is found too, after it. The walk keeps its own stack, so no depth '
         'or shape of the report makes it raise. The parent that counts rows and the check that tells a '
         "designer whether a report holds any both use it, so a reader of a child's report finds the same "
         'rows. These lines run as written:',
 'shows': 'from function_library.printed_numbers.printed_numbers import row_forms\n'
          '\n'
          'report = {"found": {"error": {"measure": "held-out error", "value": 0.142, "go": 2}}, "needs": '
          '[]}\n'
          'rows = row_forms(report)\n'
          'assert rows == [{"measure": "held-out error", "value": 0.142, "go": 2, "command": None, "at": '
          '("found", "error")}]\n'
          'assert row_forms({"measure": "m", "value": 1}) == []\n',
 'runs': 'python',
 'leads_to': (('reports/lessons/report_reading/read_report/reading_a_childs_report.py',
               "what a parent's reading does with the rows found: which become task scores for the measures "
               'it named, and why each other number is listed as only written'),
              ('printed_numbers/lessons/printed_numbers/printed_in/a_reported_row_checked_from_its_own_shown_by.py',
               'how the number of each row found is checked from the command and line under its own '
               'shown_by, without reading any go of the child'),
              ('printed_numbers/lessons/printed_numbers/where_printed/a_row_with_what_shows_it.py',
               'how a child builds such a row in its report, with the go and the command and line that show '
               'the number'))}
