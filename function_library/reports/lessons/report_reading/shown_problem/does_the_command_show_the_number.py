LESSON = {'topic': 'Why a reported number does not stand shown by the command that printed it',
 'use_when': 'a child Episode reports a number for a measure and its report must show that a command printed '
             'it',
 'files': ('messages/final_to_parent.py', 'messages/read_from_child.py'),
 'says': 'shown_problem(reported, numbers) returns None when the row stands shown, and otherwise a sentence '
         'saying why not. A row stands shown when it holds shown_by with command, the command as text, and '
         'line, the printed line that holds the number (a list of lines for a sheet), and when each of the '
         "numbers is in those lines worked out by the command and not only written in the command's own "
         'text. A row with no shown_by, or a malformed one, or a reported that is not a mapping, comes back '
         'with its reason. Check a report you build with the same function the parent reads it with, so the '
         'two do not differ.',
 'shows': 'from function_library.reports.report_reading import shown_problem\n'
          'assert shown_problem({"value": 7}, [7])\n'
          'row = {"value": 7, "shown_by": {"command": "python3 count.py", "line": "rows above 2.0: 7"}}\n'
          'assert shown_problem(row, [7]) is None',
 'runs': 'python',
 'leads_to': (('reports/lessons/report_reading/read_report/the_child_grades_the_parent_takes_the_report.py',
               'the forms a report gives a number in so the parent counts it, a single row or a sheet the '
               'child graded with a test, and why a number only written is listed and not counted'),)}
