LESSON = {'topic': 'One status request of a launched job, learning its duration',
 'use_when': 'running one job on a remote web service from an Episode that estimates, launches, waits and fetches, '
             'possibly across several visits: waiting and asking for the status of a job, and writing down how long a '
             'job of this kind took',
 'files': ('task.py',),
 'says': 'monitor_job(ctx, binding, handoff_ref=, wait_seconds=, expected_remaining_seconds=) waits the stated '
         'seconds, makes one status request and keeps its answer as a check row. The first request that shows the job '
         "ended (finished, failed or unknown) resolves the launch's ledger row with the measured duration: the "
         "service's own (service_seconds) when its reply has one, otherwise the seconds from the launch to this first "
         "status that showed the end, and 'duration_source' says which. This is the figure the next estimate of this "
         'kind learns from, so a job observed late is recorded as longer than it ran. A failed request resolves '
         "nothing: the job goes on at the service, and a later request shows its end. Only the service's spacing "
         'refusal (provider_spacing_required) is retryable.'}
