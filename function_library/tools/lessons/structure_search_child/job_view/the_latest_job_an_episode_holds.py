LESSON = {'topic': 'The latest job an Episode holds',
 'use_when': 'finding the job an Episode launched, with its status checks and closure, among the ledger rows it holds',
 'files': ('task.py',),
 'says': "job_view(reader, binding) gives {'handoff', 'checks', 'closure'} for the latest handoff row of this binding "
         '(a launch after a fix is a second handoff, and the latest is the job), or None while the Episode holds no '
         "handoff. A handoff belongs to the binding when its estimate kind starts with the binding's child name. Use "
         'it to read the job the Episode itself launched; held_jobs is for the jobs a parent has been passed.'}
