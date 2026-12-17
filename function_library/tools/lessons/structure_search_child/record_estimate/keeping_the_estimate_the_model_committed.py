LESSON = {'topic': 'Keeping the estimate the model committed',
 'use_when': 'an Episode whose model states how long a job will take before it is launched',
 'files': ('task.py',),
 'says': 'record_estimate(ctx, estimate=) gives a completed unit holding the estimate the model stated, and writes '
         'nothing else. The estimate ledger gets its one expectation per launch from launch_job, just before the '
         'submission, so that however many estimates were made, a job has one expected duration on the ledger and it '
         'is the one it was launched under. Credit for an estimate held is counted by bounded_credit.'}
