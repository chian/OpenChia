LESSON = {'topic': 'The one check of an extract action',
 'use_when': "an Episode that must fetch and grade a job's result only once the job is known to have finished",
 'files': ('task.py',),
 'says': 'check_extract(request, state=, search=) gives the things to fix: the handoff must be the held search, and '
         'the state must be finished (the latest monitor showed the search finished); in any other state it names '
         'why not (nothing launched, not yet known finished, result already held, failure needs a fix). An extract '
         'is the one unit that fetches and grades, so it is refused until the monitor has shown the end.'}
