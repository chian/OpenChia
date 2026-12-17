LESSON = {'topic': 'One status request of a held job, resolving the ledger when it shows the end',
 'use_when': 'following a remote job with one wait and one status request per unit, and recording its measured '
             'duration once it has ended',
 'files': ('task.py',),
 'says': 'monitor_job(ctx, binding, handoff_ref=, wait_seconds=, expected_remaining_seconds=) waits, makes one '
         'status request, and keeps what it shows as a check row. The first request that shows the job finished, '
         "failed or unknown resolves the launch's ledger row with the service's own duration (else the time to the "
         'first status showing the end) and says which it was. A failed request resolves nothing, since the job goes '
         'on at the service: it is returned as a failure that is retryable only when it is the spacing refusal. It '
         'writes the row that bounded_credit counts as the job known ended.'}
