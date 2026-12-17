LESSON = {'topic': 'Rebuilding the unit rows of a job passed back to a continuation',
 'use_when': "continuing, in a later commission, a job an earlier visit launched, so the Episode's state is the one "
             'the job already reached',
 'files': ('task.py',),
 'says': 'resumed_rows(binding, job) gives the unit rows a passed-back job stands for: a completed estimate (the '
         'estimate fields of its request, with the expected seconds and basis recorded at launch), a completed launch '
         'with its request, and, when the job holds status records, a monitor row showing the state of the latest. '
         'They are read from the handoff row and its checks, never recomputed, so episode_state on them gives the '
         'state the job is in. Use it at the start of a continuation, where no estimate or launch is possible any '
         'more.'}
