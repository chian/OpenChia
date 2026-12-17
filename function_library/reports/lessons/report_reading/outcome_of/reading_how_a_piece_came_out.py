LESSON = {'topic': 'Reading the outcome word of a piece of a report',
 'use_when': "a parent reads a child's report and must tell something found from nothing there, not looked "
             'at, and could not look',
 'files': ('messages/read_from_child.py',),
 'says': 'outcome_of(value) returns a pair, the outcome word and what stands with it, or (None, value) when '
         'the piece holds no outcome word, which in found means the piece is the found thing itself. The '
         'word is read in three places: a text that begins with it (a word followed by the end or by '
         'anything but a letter, digit or _, so found_it is not found), the whole value as text, or the '
         'outcome of an entry with what, outcome and holds, whose holds is returned. Words are the four of '
         'OUTCOME_WORDS. Steer by the word: nothing_there says to try another way, while not_looked and '
         'could_not_look are not that result.',
 'shows': 'from function_library.reports.report_reading import outcome_of\n'
          'assert outcome_of("nothing_there") == ("nothing_there", None)\n'
          'assert outcome_of("could_not_look: timeout") == ("could_not_look", "timeout")\n'
          'assert outcome_of({"what": "w", "outcome": "found", "holds": 3}) == ("found", 3)\n'
          'assert outcome_of("found_it") == (None, "found_it")',
 'runs': 'python',
 'leads_to': (('reports/lessons/report_reading/outcome_of/a_find_told_from_a_word_for_nothing.py',
               'how a credit uses the word it reads: a piece is paid as a find only when it has no word or '
               'the word found, while a piece that says nothing_there still answers its need'),)}
