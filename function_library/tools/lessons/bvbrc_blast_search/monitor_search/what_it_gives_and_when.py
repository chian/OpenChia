LESSON = {'topic': 'One status request of a launched search, resolving the estimate when it ends',
 'use_when': "an Episode that polls a long job, and must learn the job's true duration for later estimates without "
             "the model's polling times distorting it",
 'files': ('task.py',),
 'says': 'monitor_search(ctx, handoff_ref=, wait_seconds=, expected_remaining_seconds=) waits, makes one status '
         'request and keeps it as a check row. The first request that shows the search ended (finished, failed or '
         "unknown) resolves the launch's row on the estimate table with the service's own duration, its completion "
         'time minus its submission time, or, when the service names none, the seconds to this observation; the '
         'seconds to the observation are always kept beside it as observed_seconds, since they depend on when this '
         "unit asked. The model's revised remaining seconds are carried in the unit's outcome and not on the table, "
         'which holds one row per launch. A refused request resolves nothing; a spacing refusal is the only failure '
         'marked retryable.'}
