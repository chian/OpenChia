LESSON = {'topic': 'The wait notice of a job launched and not yet extracted',
 'use_when': 'telling a parent how long a parked job has run and how long it is still expected to take',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'job_notice(facts, revised_remaining=None) gives the seconds since the launch (as of the latest check; 0 '
         'before any), the estimated total, and the expected remaining seconds: the estimate minus the elapsed, not '
         'below zero, unless a status request came with a revised remaining time, which is the later fact and is used '
         "instead. Use it for the child that ends at the launch (until 'launched') so its parent is told how long to "
         'expect before commissioning a continuation.'}
