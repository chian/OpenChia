LESSON = {'topic': 'The state of a job Episode, walked through its units in order',
 'use_when': 'telling a job Episode which step may be taken next (estimate, launch, monitor, extract or fix) from '
             'what its own units did',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'episode_state(rows) walks the unit rows and gives the state (no_estimate, estimated, launched, finished, '
         'extracted or failed), the estimate held, the request, the failed request, the field a fix named, the last '
         'failure code and the counts of estimates and launches. A launch uses up the estimate; a failed launch, a '
         'non-retryable failed status request, a status showing failed or unknown, or a failed extract each puts the '
         'state at failed until a fix is completed; a retryable failed status request (the spacing refusal) changes '
         'nothing. The state is the one source the checks and output_schema read, so the steps offered and the steps '
         'allowed agree.'}
