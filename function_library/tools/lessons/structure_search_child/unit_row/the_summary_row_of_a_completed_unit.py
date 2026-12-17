LESSON = {'topic': 'The summary row of a completed unit',
 'use_when': 'recording each action of a job-running Episode as a row that later units and the credit read',
 'files': ('task.py', 'credit.py', 'messages/internal_summary.py'),
 'says': "unit_row(position, unit) gives one row of the loop's unit summary: its position, the action (the tool), its "
         'status, failure code and whether it is retryable. A get_model row also carries its source, and when '
         'completed what the source answered (found or not_found), the residues and the mean pLDDT of the model; an '
         'estimate row carries the estimate; a monitor row the state, whether the result is available, the seconds '
         'waited and the expected remaining seconds; a fix row the fix; a launch row the request. These rows are what '
         'episode_state, sources_offered and bounded_credit read.'}
