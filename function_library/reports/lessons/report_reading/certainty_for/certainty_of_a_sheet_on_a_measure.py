LESSON = {'topic': "How certain a library test's sheet is as a task score on a measure",
 'use_when': 'a sheet filled by a library statistical test is to be turned into a certainty for a measure',
 'files': ('messages/read_from_child.py',),
 'says': "certainty_for(measure, sheet) gives the certainty of a sheet of one of the library's tests, as "
         'that test reads it on the scale of the measure (scale_of). The sheet must hold test, naming a test '
         "of the library's TESTS; a name that is not there raises KeyError. read_report calls it for each "
         "sheet it takes, so a parent reads certainty from the row, and a designer's files call it only to "
         'judge a sheet before reporting it.',
 'leads_to': (('reports/lessons/report_reading/read_report/the_child_grades_the_parent_takes_the_report.py',
               "which sheets a parent takes from a child's report at all: a library test's sheet only when "
               "the grader gives it again from the printed measurements, or a sheet of the Episode's own "
               'grader with every part of OWN_SHEET'),)}
