LESSON = {'topic': "The ledger's figure for how long a job takes",
 'use_when': "giving an Episode an estimate of a job's seconds that comes from measured earlier jobs, with the basis "
             'stated',
 'files': ('task.py',),
 'says': "ledger_estimate(trend, learned_basis, first_job_seconds) gives {'basis', 'expected_seconds'} from the trend "
         'of a kind of job (duration_trend). With measured jobs the basis is learned_basis and the seconds are what '
         'the fitted line of duration against size gives for this job, or, if no line is fitted, the median of the '
         "measured jobs. With none measured the basis is 'no_earlier_measurement' and the seconds are "
         'first_job_seconds (FIRST_JOB_SECONDS, 10): the one figure not learned, because there is nothing to learn '
         'from yet, and the first measured job replaces it. The seconds are rounded to 0.1 and held inside '
         'ESTIMATE_RANGE (1 to 604800, a week), a bound on what a stated estimate can be, not a decision of the '
         "Episode. Use it so that the figure the model is shown and the figure it states are the ledger's own."}
