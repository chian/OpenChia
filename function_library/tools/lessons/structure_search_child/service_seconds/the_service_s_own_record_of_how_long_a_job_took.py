LESSON = {'topic': "The service's own record of how long a job took",
 'use_when': "measuring a job's true duration from the service's task record when it gives one, so the next estimate "
             'learns from it',
 'files': ('task.py',),
 'says': 'service_seconds(store, reply_ref) reads the stored reply of a job and gives the seconds from its submit_time '
         'to its completed_time, or None when either is missing (the Foldseek ticket names no completion time, so '
         'monitor_job there falls back to the observed time). Use it where a service reports its own timing, which is '
         'a better measure than the time at which an Episode first saw the job ended.'}
