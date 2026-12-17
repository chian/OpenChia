LESSON = {'topic': 'How long until the service allows the next status request',
 'use_when': "spacing status requests of a remote job so that the service's spacing rules are met without the "
             'Episode choosing a wait',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'seconds_until_allowed(description, facts, now) gives the seconds still to wait (0.0 when none) before a '
         "status request may be sent. It takes the longer of two spacings from the resource's description: the "
         'spacing between any two contacts, counted from the launch or the latest check, and the spacing between two '
         'status requests of one job, counted from the latest check. Use it in the summary so that the wait is a '
         "fact the Episode is shown; the service's refusal of a request that came too early is the one retryable "
         'failure (provider_spacing_required).'}
