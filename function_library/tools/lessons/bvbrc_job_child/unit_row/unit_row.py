LESSON = {'topic': 'One summary row for a completed unit of the loop',
 'use_when': 'recording what each unit of a job Episode did in the form episode_state reads',
 'files': ('messages/internal_summary.py',),
 'says': 'unit_row(position, unit) gives the position, action, status, failure code and retryable flag, and by '
         'action the estimate, the state seen by a monitor (with whether the result is available, the seconds waited '
         'and the expected remaining seconds), the fix named, or the request a launch used (kept even when the '
         "launch failed, so a fix can be compared to it). Build the summary's unit rows with it."}
