LESSON = {'topic': "Checking an estimate's basis and seconds against the ledger's figure",
 'use_when': 'refusing an estimate that is not the one computed from the ledger, with what to choose in its place',
 'files': ('task.py',),
 'says': 'estimate_problems(request, figure, found, field) gives a list of things to fix: the basis if it differs '
         "from the ledger's (reporting how many measured jobs were found under the name field) and the "
         "expected_seconds if they differ from the ledger's figure, each with the one value to choose. An empty list "
         'means the estimate matches. check_estimate calls it; use it directly when an Episode of another kind of '
         'job states its estimate the same way.'}
