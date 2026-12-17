LESSON = {'topic': 'What the job child tells its parent about timing and failure',
 'use_when': 'a parent that must decide whether to wait for, continue or give up on a job launched through a child',
 'files': ('messages/final_to_parent.py',),
 'says': 'common_finding(summary) gives the values of COMMON_FINDING that apply: parked, with the seconds since launch '
         'and the expected remaining seconds when the job was launched and not extracted; the estimated seconds with '
         'their basis; the observed seconds of the latest status request and how far past the estimate they are; and '
         'the last failure code. A value that is not known is left out rather than guessed. COMMON_FINDING is the form '
         "of these fields, each optional, so a parent is told the job's timing and why it failed in fields it can "
         'read.'}
