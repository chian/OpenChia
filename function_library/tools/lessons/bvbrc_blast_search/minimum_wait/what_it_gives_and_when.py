LESSON = {'topic': 'The fewest seconds before the next status request',
 'use_when': 'an Episode that polls a service which refuses status requests made too soon, and that should wait '
             'exactly what the service needs',
 'files': ('task.py',),
 'says': 'minimum_wait(description, facts, now) gives 0 when a status request may be made now, otherwise the seconds '
         'seconds_until_allowed names plus a margin of 1 second, rounded up. The margin covers the difference '
         'between the clocks of the two sides, which takes no decision. The monitor action of this module waits '
         'exactly this long; check_monitor uses it as the lower end of the allowed wait.'}
