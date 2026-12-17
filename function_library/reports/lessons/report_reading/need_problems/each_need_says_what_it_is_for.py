LESSON = {'topic': 'Asking a child for named pieces, each saying what it is and what the parent will do with it',
 'use_when': 'a parent decides what to ask back from an Episode it builds or runs, and should ask for what '
             'would move its next decision and nothing it would not use',
 'files': ('messages/msg_to_child.py', 'messages/read_from_child.py', 'goal.py'),
 'says': 'A need is the unit a parent asks back in: a name the piece comes back under, what the piece is, '
         'and for, what the parent will do with it; and measure when the piece is a task score for one of '
         "the parent's measures. need_problems refuses a list whose needs lack any of the three texts, so a "
         'parent cannot ask for a piece without saying what it is for. This carries the rule for asking: '
         "asking for what would move the parent's decision (the solution, a model) is just as important as "
         'not taking in what it would not use, and what passes between Episodes is broken into precisely '
         'named pieces, each saying who takes it in and what purpose it serves. A need with no measure fits '
         'a piece in words, such as a paper or a chosen option; a need with a measure fits a number the '
         'parent counts toward that measure, and is answered only by a number a command printed '
         '(needs_answered, read_report).\n'
         '\n'
         'Its fixed forms are validity, not decisions: a name is a letter followed by letters, digits and '
         'underscores so it can be a key of found; no two needs share a name; and settle, for, asked and '
         'given are refused as names because every message carries them as its own parts. What to ask for '
         "stays the parent's choice. These lines run as written:",
 'shows': 'from function_library.reports.report_reading import need_problems\n'
          '\n'
          'asked = [{"name": "best_model", "what": "the model that scored best and its file", "for": "to '
          'hand in its predictions"}]\n'
          'assert need_problems(asked, []) == []\n'
          'assert need_problems([{"name": "best_model", "what": "the model that scored best"}], [])  # says '
          'nothing of what it is for\n',
 'runs': 'python',
 'leads_to': (('reports/lessons/report_reading/needs_answered/answered_means_it_came_back.py',
               'how each kind of need is answered once the report comes back: a piece in words by coming '
               'back at all, a need of a measure only by a number a command printed'),
              ('reports/lessons/report_reading/read_report/the_child_grades_the_parent_takes_the_report.py',
               'the forms in which a number for a measure must come back to count as a task score, a single '
               'row or a sheet the child graded, and why the child that measured is the one that grades'))}
