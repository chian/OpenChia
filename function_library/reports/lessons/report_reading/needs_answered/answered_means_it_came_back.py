LESSON = {'topic': 'A need with no measure is answered by its piece coming back; only a need of a measure asks for a '
          'shown number',
 'use_when': 'a parent asks a child for pieces that are words (a paper, a quote, a chosen option) as well as '
             'numbers for its measures, and its credit or its check of a folder must say which asked pieces '
             'came back',
 'files': ('messages/read_from_child.py', 'credit.py', 'messages/final_to_parent.py'),
 'says': 'needs_answered(needs, found) asks two different things of two kinds of need. A need with no '
         'measure is answered when a piece of its name stands in found, whatever it holds: no check form is '
         'applied to it. A need with a measure is answered only when its piece holds a row or a sheet row of '
         'that measure whose shown_by lines hold its numbers worked out (shown_problem). So the circumstance '
         'for a check is a number counted toward a measure, not every answer. An answer in words needs no '
         "check form: where it is checked at all, a relevance check or a model's check is enough, and a "
         "model is used sparingly; and what goes up is reported by the child's own grading form, not dug out "
         "of the child's work by the parent.\n"
         '\n'
         'Answered means the piece came back, not that something was found: a piece under found that holds '
         'the word nothing_there answers its need. Where credit pays for what was brought back, read the '
         'piece with outcome_of as well, which tells the found thing from the words for nothing found, so a '
         'piece that says nothing_there is not taken as a find.\n'
         '\n'
         'The check that tries a folder before it is ever run uses this same function, so a folder is judged '
         'before its run as its parent reads it after; one such check hands the folder pairs of summaries, '
         "the second answering one more need, and asks that the folder's credit give the second more, since "
         'an Episode whose credit does not follow its needs is pulled away from what its parent asked for. '
         'These lines run as written:',
 'shows': 'from function_library.reports.report_reading import needs_answered, outcome_of\n'
          '\n'
          'needs = [{"name": "paper", "what": "the study that reports it", "for": "to answer the '
          'question"},\n'
          '         {"name": "accuracy", "what": "held-out accuracy", "for": "to choose a model", "measure": '
          '"accuracy"}]\n'
          'found = {"paper": "nothing_there: no study names it", "accuracy": 0.81}\n'
          'assert needs_answered(needs, found) == ["paper"]  # the number stands without what shows it\n'
          'assert outcome_of(found["paper"])[0] == "nothing_there"\n'
          'shown = {"measure": "accuracy", "value": 0.81, "go": 2, "shown_by": {"command": "python3 fit.py", '
          '"line": "held-out accuracy 0.81"}}\n'
          'assert needs_answered(needs, dict(found, accuracy=shown)) == ["paper", "accuracy"]\n',
 'runs': 'python',
 'leads_to': (('reports/lessons/report_reading/outcome_of/a_find_told_from_a_word_for_nothing.py',
               'how a credit that pays for finds reads an answered piece: which shapes count as a find, and '
               'that nothing_there, not_looked, could_not_look and an empty piece earn nothing'),)}
