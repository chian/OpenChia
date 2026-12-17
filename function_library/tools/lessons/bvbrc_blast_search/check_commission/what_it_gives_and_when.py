LESSON = {'topic': "The check of a parent's commission of this Episode",
 'use_when': 'a parent Episode that commissions a database search of one of its sequences and must have its '
             'commission refused before any child exists if it cannot run',
 'files': ('task.py', 'messages/msg_to_child.py'),
 'says': 'check_commission(request, programs=, sequences=, scope_subjects=, resources=, searches=, databases=) gives '
         'the things to fix in a commission (query_ref, program, database, resource_id, until). The query must be a '
         "sequence of the scope, the program must be one the commissioner offers and must take the query's molecule, "
         'the database must hold what the program searches, and the resource must be a bound BV-BRC service. If a '
         'search of that query is outstanding (held_searches), the commission must continue it with the same '
         'program, database and resource and with until "extracted", since a continuation submits nothing.'}
