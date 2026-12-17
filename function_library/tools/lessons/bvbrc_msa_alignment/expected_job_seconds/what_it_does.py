LESSON = {'files': ('yield_estimator.py', 'task.py'),
 'says': 'expected_job_seconds(jobs, size) fits the duration curve DURATION_CURVE starts from to the measured jobs '
         '(a list of {size, seconds, weight}) and gives the seconds the fitted curve predicts for size (a dict with '
         'residues), or None when the jobs make no curve. Use it where the cost of a job to be launched is forecast. '
         'Its starting numbers (a constant of 10 seconds and seconds growing in step with the residues to align) '
         'only begin the fit and are replaced by what the measured jobs show; they take no decision from an Episode. '
         'With no measured job it gives None and the caller must say what it does then.',
 'topic': 'the seconds an alignment job of a given size is expected to take, from the jobs already measured',
 'use_when': 'forecasting how long an alignment job on a remote service will run, from the durations of earlier jobs '
             'and the size of this one'}
