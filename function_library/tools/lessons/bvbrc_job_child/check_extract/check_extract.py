LESSON = {'topic': "Checking the model's extract action",
 'use_when': 'allowing the fetch and grading of a result only on the job whose latest status shows it finished',
 'files': ('task.py',),
 'says': 'check_extract(request, state=, job=) gives the things to fix: the handoff named must be the held job and '
         'the state must be finished (every other state names why not). The fetch and the grading are done in the '
         'same unit.'}
