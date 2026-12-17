LESSON = {'topic': 'The one check of a monitor action',
 'use_when': "an Episode that polls a long external job and must keep each poll within the service's spacing",
 'files': ('task.py',),
 'says': 'check_monitor(request, state=, search=, minimum=) gives the things to fix: a search must be launched and '
         'not known to have ended, the handoff must be the held search, the wait must be between minimum (what the '
         "service's spacing needs) and 1800 seconds, and the expected remaining seconds must lie in 0 to 604800. The "
         "upper end of the wait is the size of one poll's sleep; it is no deadline on the search, and a search that "
         'runs far past its estimate may still finish.'}
