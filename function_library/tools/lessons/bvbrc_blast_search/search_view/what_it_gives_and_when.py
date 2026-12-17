LESSON = {'topic': 'The latest search an Episode holds, from its job rows',
 'use_when': 'an Episode that submits a job to a service and must find, from the records alone, the job it is '
             'waiting on',
 'files': ('task.py',),
 'says': 'search_view(reader) gives {"handoff", "checks", "closure"}: the latest handoff row of the job ledger with '
         'the status-check rows and the closure row of that job, or None while no handoff is held. A launch after a '
         'fix makes a second handoff, and the latest handoff is the search. Use it in a decision, a check or a unit '
         'that must act on the search now; because it reads records, it gives the same answer after the Episode is '
         'resumed.'}
