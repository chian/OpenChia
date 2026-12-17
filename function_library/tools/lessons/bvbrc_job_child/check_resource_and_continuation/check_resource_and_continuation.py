LESSON = {'topic': 'Checking a commission against the jobs a parent holds',
 'use_when': "a job Episode's commission check, so that an outstanding job is continued and not shadowed by a new "
             'one',
 'files': ('messages/read_from_parent.py',),
 'says': 'check_resource_and_continuation(request, resources=, jobs=, same=) gives the things to fix: the resource '
         "must be a bound BV-BRC service; a job outstanding that is not the commission's (same(job) says whether its "
         "identity and request are the commission's) blocks the commission; and a commission that continues an "
         "outstanding job must have until set to extracted. Use it in the Episode's check of its commission, with "
         'the jobs held_jobs gives.'}
