LESSON = {'topic': 'The settings that make a search report reusable as a data product',
 'use_when': 'an Episode that wants to tell whether the same query was already searched with the same program and '
             'database, before it launches a long search again',
 'files': ('task.py',),
 'says': 'search_settings(program, database) gives the closed settings {"application": "Homology", "program", '
         '"database"}. They are the reuse key beside the query sequence: reusable_search looks a held report up by '
         'them, and record_search_product stores them with the report, so a report is reused only for the same query '
         'sequence, program and database. Use the same function on both sides so the key cannot drift.'}
