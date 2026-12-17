LESSON = {'topic': "Which needs a child's report answers",
 'use_when': "a parent reads a child's report and must know which of the pieces it asked for came back and "
             'counts',
 'files': ('messages/read_from_child.py',),
 'says': "needs_answered(needs, found) returns the names of the needs that the report's found answers. A "
         'need is answered when its name is in found. A need that is for a measure is answered only when its '
         'piece holds a row of that measure, or a sheet row of that measure, that stands shown by the '
         'command that printed it, by the same test of its shown_by that read_report applies. A piece that '
         'only writes a number for the measure answers nothing. When found is not a mapping the answer is an '
         'empty list. The needs it leaves out are the ones to ask for again or to note as not settled.',
 'leads_to': (('reports/lessons/report_reading/needs_answered/answered_means_it_came_back.py',
               'why the two kinds of need are answered so differently, that a piece holding nothing_there '
               'still answers its need, and that the check before a folder runs judges it by this same '
               'function'),)}
