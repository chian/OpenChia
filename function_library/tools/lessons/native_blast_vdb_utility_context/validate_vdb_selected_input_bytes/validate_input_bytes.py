LESSON = {'topic': 'Checking, before a search is set up, that the bytes of the selected list inputs are the ones the '
          'operation expects',
 'use_when': 'an Episode holds the bytes of the entry-list and database-list inputs of a job and must '
             'confirm that they are the exact files and mean exactly the entries the operation names',
 'files': ('task.py',),
 'says': 'validate_vdb_selected_input_bytes(job, contents_by_input) requires, for every input of the job, '
         'bytes whose length and sha-256 equal the recorded size and digest (input_identity_mismatch '
         'otherwise; input_population_unavailable when the bytes are absent). It reads them as the native '
         'tools do, an entry batch one entry per line and a database list as whitespace-separated tokens, '
         "and requires the entries to equal, in order, the operation's selector values or the database "
         "selection's input values. Line ends may be LF or CRLF; a lone carriage return, a zero byte or text "
         'that is not UTF-8 is refused because the native line reading would be ambiguous there. It opens no '
         'file and discovers nothing: the bytes are handed in.'}
