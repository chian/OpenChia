LESSON = {'topic': "The values of COMMON_FINDING from a job Episode's summary",
 'use_when': 'returning to a parent how a job stands: parked with a wait notice, the estimate and the seconds past '
             'it, and the last failure code',
 'files': ('messages/final_to_parent.py',),
 'says': 'common_finding(summary) gives parked and the seconds since launch and expected remaining when the summary '
         'has a notice; the estimated seconds and basis when the job has a prediction; the observed seconds (and the '
         'seconds past the estimate) when it has a status check; and the last failure code when there is one. A '
         'field is left out when its fact is not held. COMMON_FINDING is the form of these fields, which an Episode '
         'joins to its own result fields.'}
