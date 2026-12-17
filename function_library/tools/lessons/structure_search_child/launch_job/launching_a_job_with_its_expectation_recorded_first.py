LESSON = {'topic': 'Launching a job with its expectation recorded first',
 'use_when': 'running one job on a remote web service from an Episode that estimates, launches, waits and fetches, '
             'possibly across several visits: submitting the job after its duration has been predicted, so that the '
             'prediction can later be compared with what happened',
 'files': ('task.py',),
 'says': 'launch_job(ctx, binding, request=, estimate=, commission=) has the binding prepare the job (its inputs kept '
         'through custody), writes the expectation on the estimate ledger (one row per launch, keyed by the job '
         "handle, with the job's service, application and the job facts the binding gives, among them the size field), "
         'and only then submits the job through the job access service, with the kind, estimate key, predicted '
         "seconds, basis, request and identity kept in the handoff row's estimates. A submission that does not "
         "complete resolves the ledger row with the outcome 'submit_failed:<code>' and the seconds it took, and the "
         'unit is a failure that is not retryable; a completed one gives the handoff and reply references, the '
         'prediction and the submission time. Because the identity and request are kept with the handoff row, a '
         'continuation reads what the job was given from there and never recomputes it.'}
