LESSON = {'topic': 'Telling a found thing from a word for nothing found, when credit pays for what a report brought '
          'back',
 'use_when': "a parent's credit pays for the pieces its children bring back, and a piece may hold the thing "
             'found, the thing with the word found beside it, or a single word saying the work came to '
             'nothing',
 'files': ('credit.py', 'messages/read_from_child.py', 'messages/internal_summary.py'),
 'says': 'outcome_of(value) gives (word, what stands with it). For credit that pays for a find, a piece '
         'counts as brought back when the word is None (the piece is the found thing itself) or found (then '
         'what stands with it is the thing, as in {"what", "outcome": "found", "holds": the thing}); a piece '
         'whose word is nothing_there, not_looked or could_not_look is no find, and an empty piece is none '
         'either. Work that came to nothing is summed up as one simple no-information signal: one word '
         'stands for many goes, the parent reads it in one line, and its credit is not paid for it as if it '
         'were a find. The same piece still answers its need (needs_answered): it came back, and its word '
         'tells the parent which next choice it calls for. These lines run as written:',
 'shows': 'from function_library.reports.report_reading import outcome_of\n'
          '\n'
          '\n'
          'def a_find(piece):\n'
          '    word, held = outcome_of(piece)\n'
          '    thing = held if word == "found" else piece\n'
          '    return word in (None, "found") and thing not in (None, "", [], {})\n'
          '\n'
          '\n'
          'assert a_find("Smith 2019, table 2")\n'
          'assert a_find({"what": "search the full text", "outcome": "found", "holds": "Smith 2019"})\n'
          'assert not a_find("nothing_there: ten searches, no study names it")\n'
          'assert not a_find("could_not_look: the search tool timed out")\n',
 'runs': 'python',
 'leads_to': (('reports/lessons/report_reading/needs_answered/answered_means_it_came_back.py',
               'the other half of reading such a piece: a need with no measure is answered once its piece '
               'comes back, whatever word it holds, while a need of a measure asks for a shown number'),)}
