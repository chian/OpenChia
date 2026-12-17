LESSON = {'topic': "Checking the model's estimate action",
 'use_when': "refusing an estimate that does not state the ledger's figure, or that comes while a job is running or "
             'waiting for its fix',
 'files': ('task.py',),
 'says': 'check_estimate(binding, request, state=, learned_trend=, commission=) gives the things to fix, empty when '
         "the estimate can run: the application's own field checks pass, no job is launched, finished or failed, the "
         "seconds are within ESTIMATE_RANGE, and the basis and seconds are those of learned_trend's ledger_estimate. "
         "The model commits the ledger's figure; it does not invent one. The range is the span a job can be recorded "
         'in and holds no decision of the Episode.'}
