LESSON = {'topic': 'The estimate the ledger gives for a job, and the basis it states',
 'use_when': 'giving a deciding model an estimate of how long a job will take that code computes from measured jobs, '
             'and checking that the model states that very figure',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'ledger_estimate(trend, curve, learned_basis) gives {basis, expected_seconds}: with a curve, basis '
         "duration_curve_of_earlier_jobs and the curve's seconds for this job; else with measured jobs, "
         'learned_basis and their median; with none, no_earlier_measurement and FIRST_JOB_SECONDS (120), the one '
         'figure not learned from the ledger because there is nothing yet to learn from, replaced by the first '
         'measured job of the kind. The seconds are rounded to 0.1 and held inside ESTIMATE_RANGE (1 to 604800 '
         'seconds, one week), so the figure the model is shown is the figure check_estimate requires. The estimate '
         "is code's measurement and the model commits it; the 120 passes because it only fills the case of no "
         'measurement at all.'}
