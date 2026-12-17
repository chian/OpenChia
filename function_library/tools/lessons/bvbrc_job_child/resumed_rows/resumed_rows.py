LESSON = {'topic': 'The unit rows a passed-back job stands for',
 'use_when': 'resuming an Episode on a job an earlier commission launched, so that its state starts as launched and '
             'not as nothing done',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'resumed_rows(binding, job) gives the rows of the estimate and the launch as recorded in the handoff, both '
         'completed, and one monitor row for the latest status check when the job holds checks. episode_state walked '
         'over them gives the state the earlier visits reached. They stand in place of units this Episode did not '
         'run, so credit counts only what is new here (bounded_credit counts nothing for them).'}
