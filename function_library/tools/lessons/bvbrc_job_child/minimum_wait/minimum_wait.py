LESSON = {'topic': 'The fewest seconds a status request must wait',
 'use_when': "giving a deciding model the wait a status request needs, as a shown fact, with the clock's margin",
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'minimum_wait(description, facts, now) gives 0.0 when a status request may be made now, else the seconds '
         'seconds_until_allowed gives plus CLOCK_MARGIN_SECONDS (1.0), rounded up to a whole second. The margin is a '
         'tolerance of the clock and no decision of an Episode turns on it.'}
