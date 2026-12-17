LESSON = {'topic': 'Inside an Episode: every step tried kept from go to go with its outcome word, never a shortened '
          'history',
 'use_when': 'an Episode makes many steps (searches, reads, commands) and must not repeat what it tried, nor '
             'lose what came of each',
 'files': ('messages/internal_summary.py', 'task.py'),
 'says': "The module says: 'What an Episode tried on the way stays with it, from go to go, so that it does "
         "not repeat itself.' What is kept is a list of what has been tried and how it came out, not a "
         'history cut short: a history cut short misses data and does not help the model see the whole, '
         "where the list is compact and keeps every step. In the library's example Episode that searches and "
         'reads pages, internal_summary keeps every step made with one of the four words: a step whose call '
         'failed is could_not_look, with what the failure said; a search is found when it found pages and '
         'nothing_there when it found none; a read is not_looked until its text has been read, found as soon '
         'as something is kept from it, and, when its last part is read with nothing kept, could_not_look if '
         'a part of it was an error, else nothing_there; a page with no text at the characters asked is '
         'nothing_there. Each go the view lists every step with its word and what it said. This list stays '
         'inside the Episode: its report sends the things found or one word; of the steps, only those that '
         'could not be made or read, or whose text was left unread, go up, under needs, each with what it '
         'said.',
 'shows': 'from function_library.outcome_words.outcome_words import COULD_NOT_LOOK, FOUND, NOT_LOOKED, '
          'NOTHING_THERE\n'
          '\n'
          'tried = [\n'
          '    {"step": "search: leukocytes by time of day", "outcome": FOUND},\n'
          '    {"step": "search: circadian neutrophil counts", "outcome": NOTHING_THERE},\n'
          '    {"step": "read https://example.org/a", "outcome": COULD_NOT_LOOK, "said": "HTTP 404"},\n'
          '    {"step": "read https://example.org/b", "outcome": NOT_LOOKED},\n'
          ']\n'
          'shown = "\\n".join(f"- {t[\'step\']}: {t[\'outcome\']}" + (f" ({t[\'said\']})" if t.get("said") '
          'else "") for t in tried)\n'
          'assert "read https://example.org/a: could_not_look (HTTP 404)" in shown and '
          'len(shown.splitlines()) == len(tried)',
 'runs': 'python',
 'leads_to': (('episodes/lessons/gene_annotation/the_deciders_view_dense_by_what_the_choice_turns_on.py',
               'the whole rule this list is one part of: what a deciding model is shown each go, which lines '
               'in full and which as counts, and why a view is never cut at a length'),
              ('episodes/lessons/answer_question/find/what_is_kept_and_what_goes_up.py',
               "everything else the searching Episode's summary keeps beside its steps (the pages, the "
               'stretches read, the findings, the refused answers) and the one report it sends'),
              ('episodes/lessons/answer_question/find/its_own_record_or_statistics_never_go_up_as_the_report.py',
               'why this list stays inside the Episode and is never sent up as its report, and what goes up '
               'in its place'))}
