LESSON = {'topic': 'Submitting the search the estimate was made for',
 'use_when': 'an Episode that submits one external job and must have its expected duration on the estimate table '
             'before the job starts, so the outcome can later resolve it',
 'files': ('task.py',),
 'says': 'launch_search(ctx, request=, estimate=, sequence_ref=, databases=) writes the expectation (kind, seconds, '
         "basis, program, database and query length) on the estimate table, keyed by the launch's job handle, and "
         'then submits the Homology search. A completed launch gives the handoff and reply refs and the predicted '
         'seconds and basis. A submission that fails resolves the expectation at once with "submit_failed:<code>" '
         "and gives back a failure that is not retryable, with the service's own detail kept. Use it for the launch "
         'action; pass the database set the Episode searches.'}
