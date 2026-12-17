LESSON = {'topic': 'The clock text the job records use',
 'use_when': 'stamping a launch, a status check or a ledger resolution with one agreed time format',
 'files': ('task.py',),
 'says': 'now_text() gives the present moment in UTC as an ISO 8601 text. Every launch, resolution and check time of '
         'the job machinery is written in this form so that seconds_between can subtract any two of them. Use it, not '
         'a local clock, when a record must be compared with the records of an earlier visit.'}
