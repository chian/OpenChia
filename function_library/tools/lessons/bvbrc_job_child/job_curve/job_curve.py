LESSON = {'topic': "The duration curve the ledger's measured jobs make, for a job of a given size",
 'use_when': 'estimating how long a job will take from its size when earlier jobs of its kind have been measured',
 'files': ('task.py',),
 'says': 'job_curve(table, kind, curve, size, now) reads up to LEDGER_ROWS (500) rows of the kind, weights each '
         "measured job by its age as of now under the ledger's forgetting policy, fits the tool's declared curve to "
         'them, and gives the fitted curve with the seconds it gives for this size; it gives None when the jobs make '
         'no curve. The 500 is how many ledger rows one decision reads, a size of read and not a choice of any '
         'Episode; the weighting by age makes older jobs count less. Use it only through learned, which supplies the '
         "kind and the decision's time."}
