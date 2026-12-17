LESSON = {'topic': "The service's own duration of a finished job",
 'use_when': "measuring how long a job took from the service's record and not from when it was first seen to have "
             'ended',
 'files': ('task.py',),
 'says': 'service_seconds(store, reply_ref) reads the task record kept with the job and gives the seconds from its '
         "submit_time to its completed_time, or None when either is missing. The service's figure is what a later "
         'estimate learns from; monitor_job falls back to the first status that showed the end only when this is '
         'None.'}
