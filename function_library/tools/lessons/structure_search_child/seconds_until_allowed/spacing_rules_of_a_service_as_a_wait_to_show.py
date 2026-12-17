LESSON = {'topic': 'Spacing rules of a service as a wait to show',
 'use_when': 'a remote service that refuses requests made too close together, where the Episode must be told how long '
             'to wait before its next status request',
 'files': ('task.py',),
 'says': 'seconds_until_allowed(description, facts, now) gives the seconds until the service allows the next status '
         'request of the held job, 0.0 when it may be made now. It is the longer of two waits: the spacing between any '
         'two contacts, counted from the latest contact (the launch, or the latest check), and the spacing between two '
         "status requests of one job, counted from the latest check. The two spacings come from the resource's "
         "description (request_spacing_seconds, poll_spacing_seconds). Use it so the Episode is shown the service's "
         'own rule as a number; minimum_wait is built on it.'}
