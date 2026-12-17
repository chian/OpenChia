LESSON = {'topic': 'Finding a search report already held for the same query, program and database',
 'use_when': 'an Episode or commissioner that should not submit a long search whose result it already holds',
 'files': ('task.py',),
 'says': 'reusable_search(reader, sequence_ref, program, database) gives the held data product of kind '
         '"sequence_search_results" made from exactly that query sequence with exactly those settings, or None. Ask '
         'it before a launch where a held report would serve; it reads the records and submits nothing. It matches '
         'on the sequence artifact, the program and the database only, so a report of another database or program is '
         'never returned for this one.'}
