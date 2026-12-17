LESSON = {'topic': "Checking the model's monitor action",
 'use_when': 'allowing a status request only on a launched job that is not known to have ended, with a revised '
             'remaining time',
 'files': ('task.py',),
 'says': 'check_monitor(request, state=, job=) gives the things to fix: the handoff named must be the held job, the '
         'state must be launched (every other state names why not: nothing launched, already shows finished, result '
         'held, or failed and a fix is required), and the revised expected_remaining_seconds must be from 0 to '
         "ESTIMATE_RANGE's top. The model chooses no wait; code asks only after the spacing the service requires."}
