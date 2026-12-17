LESSON = {'topic': 'The seconds a MetaCATS job of a given size is expected to take, fitted from measured jobs',
 'use_when': 'forecasting how long an analysis of a set of groups over an alignment will run, from the durations of '
             'earlier runs of the same service',
 'files': ('task.py',),
 'says': 'expected_job_seconds(jobs, size) gives the seconds the duration curve predicts for a job of the given size '
         '(groups and columns), and None when the measured jobs, each {size, seconds, weight}, make no curve. The '
         'curve is a constant plus a scale times groups cubed times columns: DURATION_CURVE is where it starts, the '
         'scale is always fitted to the measured jobs, and the constant and powers are fitted too once the jobs '
         'differ enough in size, otherwise they stay as declared. Use it to show an Episode how long a launch is '
         'likely to take, so that it decides whether to wait for the job or spend the time elsewhere. The starting '
         'constant and powers are a setting and no decision of an Episode turns on them.'}
