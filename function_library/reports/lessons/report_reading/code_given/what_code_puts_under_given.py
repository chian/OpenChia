LESSON = {'topic': 'What code adds under given to the message of every run of a built Episode',
 'use_when': 'a parent sends a message to a child Episode and the needs, measures, subject and conditions '
             'should reach it without the parent retyping them',
 'files': ('messages/msg_to_child.py',),
 'with': ('asked_of', 'needs_words'),
 'says': 'code_given(needs, situation, measures=(), subject=(), conditions=()) returns the dict that code '
         "puts under given in a run's message. A key appears only when its list is not empty: needs, "
         'situation, measures, subject, conditions. The parent need not write these itself and cannot leave '
         'them out by forgetting, since code adds them. Each list and each item is copied one level deep, so '
         'the message holds no link back to the lists it was made from, though a value nested inside an item '
         'is shared.',
 'shows': 'from function_library.reports.report_reading import code_given\n'
          'assert code_given([], []) == {}\n'
          'given = code_given([{"name": "a", "what": "w", "for": "f"}], [], subject=["rivers"])\n'
          'assert sorted(given) == ["needs", "subject"]',
 'runs': 'python',
 'leads_to': (('reports/lessons/report_reading/code_given/requirements_written_once_by_code.py',
               'why code writes these requirements once from what the parent holds, why the check before a '
               'run builds its trial message with the same function, and why the conditions are passed'),)}
