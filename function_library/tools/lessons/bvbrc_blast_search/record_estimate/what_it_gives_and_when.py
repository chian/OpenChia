LESSON = {'topic': 'Recording an estimate as the outcome of a unit',
 'use_when': 'an Episode whose estimate action should be held as a record of what the model committed, without yet '
             'writing to the estimate table',
 'files': ('task.py',),
 'says': 'record_estimate(ctx, estimate=) gives a completed outcome holding a copy of the estimate and writes '
         'nothing else. The estimate table gets one expectation per launch, written by launch_search just before the '
         'submission, so a revised estimate, or an estimate made when no launch follows, leaves no row to mislead '
         'later estimates.'}
