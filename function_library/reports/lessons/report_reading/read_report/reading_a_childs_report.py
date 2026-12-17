LESSON = {'topic': "Reading a child's report into task scores and numbers only written",
 'use_when': 'a parent reads the report of a run of a built Episode and needs which numbers count as task '
             'scores for its measures',
 'files': ('messages/read_from_child.py',),
 'says': 'read_report(child, report, measures, run) returns {rows, written}. It reads report found piece by '
         'piece, from what the report holds alone, and raises nothing whatever the report holds. A number is '
         'a row, a task score for a measure, only when it stands as the value of an object with measure, '
         'value and go (a whole number from 1), the measure is one the parent named, and shown_by shows that '
         "the command worked it out. A sheet row counts when its sheet is what the library's grader gives "
         "for the measurements shown, or for a grader of the Episode's own when the sheet holds every part "
         'of OWN_SHEET. Everything else is listed under written, with where it stood and why it was not '
         'taken. A single measurement and a sheet of the same measure, go and command with the same value '
         'are counted once, keeping the more certain. So a child that wants its numbers counted reports each '
         'with measure, value, go and shown_by, and one that only writes a number gets it listed, not '
         'counted.',
 'shows': 'from function_library.reports.report_reading import read_report\n'
          'measures = [{"name": "count"}]\n'
          'row = {"measure": "count", "value": 7, "go": 2, "shown_by": {"command": "python3 count.py", '
          '"line": "rows above 2.0: 7"}}\n'
          'read = read_report("child", {"found": {"n": row, "other": 9}}, measures, 1)\n'
          'assert [r["value"] for r in read["rows"]] == [7]\n'
          'assert read["written"][0]["value"] == 9',
 'runs': 'python',
 'leads_to': (('reports/lessons/report_reading/read_report/the_child_grades_the_parent_takes_the_report.py',
               'why the reading is built so: the child grades its measurements with a library test and '
               'reports the sheet unchanged, a row keeps whether it was simulated or calculated, and when '
               'the reading does not fit an answer in words'),)}
