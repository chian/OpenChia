LESSON = {'topic': 'The one check of an estimate action',
 'use_when': 'an Episode that makes its model state how long a job will take before launching it, where the figure '
             'must be the one the record of earlier jobs gives',
 'files': ('task.py',),
 'says': 'check_estimate(request, state=, learned=, query_molecule=, databases=) gives the things to fix (a field, a '
         'code and what to choose from), empty when the estimate may stand. It requires that no search is running, '
         "finished or failed, that the program takes the query's molecule and the database holds what it searches, "
         'that the seconds lie in 1 to 604800 (a week; a bound on the size of a figure, not a deadline), and that '
         "the basis and seconds are exactly the ledger's for this program and database, which the decision showed. "
         'The model commits the learned figure and does not choose a different one; where an Episode should judge '
         'its own duration, it needs a different check.'}
