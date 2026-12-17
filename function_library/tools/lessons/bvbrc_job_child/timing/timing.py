LESSON = {'topic': "Where a running job stands against its prediction and the service's estimate",
 'use_when': 'telling an Episode how long a remote job has run and how far past what was predicted for it it is',
 'files': ('messages/internal_summary.py',),
 'says': 'timing(facts, now) gives the seconds since the launch, the seconds predicted and their basis, the '
         "service's own estimate, and how far past each the job is (negative while before it, None when there is no "
         'figure to compare). Use it to show a deciding model whether a job is late, as numbers code measured.'}
