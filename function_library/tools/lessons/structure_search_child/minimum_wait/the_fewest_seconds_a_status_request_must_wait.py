LESSON = {'topic': 'The fewest seconds a status request must wait',
 'use_when': "telling an Episode the shortest wait it may choose before asking the service for a job's status",
 'files': ('task.py',),
 'says': 'minimum_wait(description, facts, now) gives 0.0 when a status request of the held job may be made now, and '
         'otherwise the seconds seconds_until_allowed gives plus CLOCK_MARGIN_SECONDS (1.0), rounded up to a whole '
         "second. The one second margin is for the difference between this clock and the service's, so a request made "
         'after the minimum is not refused for spacing; it passes as a tolerance, not as a decision of an Episode. The '
         'Episode chooses its wait between this minimum and WAIT_RANGE_MAX (1800 seconds, the most one wait unit '
         'takes).'}
