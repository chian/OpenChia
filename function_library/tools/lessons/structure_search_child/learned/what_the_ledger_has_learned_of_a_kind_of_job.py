LESSON = {'topic': 'What the ledger has learned of a kind of job',
 'use_when': 'running one job on a remote web service from an Episode that estimates, launches, waits and fetches, '
             'possibly across several visits: showing the model the measured durations of earlier jobs of this kind '
             'and the estimate they give',
 'files': ('task.py',),
 'says': "learned(table, binding, fields, size) reads the most recent LEDGER_ROWS (500) rows of this job's kind from "
         'the estimate table and gives duration_trend of them (how many jobs were measured, their low, typical and '
         "high seconds, the latest measured seconds newest first, and a line of seconds against the binding's size "
         'field once enough different sizes are measured) together with ledger_estimate under the basis '
         "'learned_from_earlier_jobs'. The row count is only how much of the ledger is read, so no decision of an "
         'Episode turns on it. Use it to prepare what an estimate action is shown.'}
