LESSON = {'topic': 'The wait notice of a job that was launched and not extracted',
 'use_when': 'telling a parent how long a parked job has run and how long to expect it to take still',
 'files': ('messages/final_to_parent.py', 'messages/internal_summary.py'),
 'says': 'job_notice(facts, revised_remaining=None) gives the seconds since the launch (as of the latest thing '
         'known), the estimated total seconds and the expected remaining seconds: the estimate minus the elapsed, '
         'not below zero, unless a status request came with a revised remaining time, which is the later fact and '
         'replaces it. Use it for the Episode that ends with the job still running at the service, so that its '
         'parent is told when to come back.'}
