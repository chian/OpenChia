LESSON = {'topic': 'The one check of a launch action',
 'use_when': 'an Episode that submits a long external job and must not launch before an estimate is held, nor repeat '
             'a failed request',
 'files': ('task.py',),
 'says': 'check_launch(request, state=, fields=, query_molecule=, resources=, databases=) gives the things to fix, '
         'empty when the launch may run. A launch needs a held estimate for the same program and database (estimate '
         "first), a resource that is a bound BV-BRC service, a program that takes the query's molecule and a "
         'database that holds what it searches, and no search already launched, finished or extracted. The first '
         "request must be the commission's own program, database and resource; after a failure it needs a fix first "
         'and then a request that differs from the failed one in the field the fix named.'}
