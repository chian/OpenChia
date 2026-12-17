LESSON = {'topic': 'One submission of a job, with its expectation written first',
 'use_when': 'submitting a remote job so that its predicted duration is on the ledger before it runs and is resolved '
             'when it ends',
 'files': ('task.py',),
 'says': "launch_job(ctx, binding, request=, estimate=, commission=) calls the binding's prepare (which keeps the "
         'inputs), writes one ledger expectation keyed by the job handle (the predicted seconds, the basis, the '
         "job's size facts), then submits through the job_access service with the kind, handle, prediction, request "
         "and identity recorded in the handoff's estimates. A failed submission resolves the expectation with "
         'outcome submit_failed:<code> and the elapsed seconds, and returns a failure that is not retryable; a '
         'completed one returns the handoff and reply references and any data products after_launch recorded. The '
         'expectation is recorded first, before the submission.'}
