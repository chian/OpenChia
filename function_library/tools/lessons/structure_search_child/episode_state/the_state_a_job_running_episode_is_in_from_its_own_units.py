LESSON = {'topic': 'The state a job-running Episode is in, from its own units',
 'use_when': 'running one job on a remote web service from an Episode that estimates, launches, waits and fetches, '
             'possibly across several visits: deciding which actions are offered from what has actually been done, not '
             'from what the model said',
 'files': ('task.py',),
 'says': 'episode_state(rows, model_held, ready_state=None) walks the unit rows in order and gives the state '
         '(no_model, model_held, estimated, launched, finished, extracted or failed) with the held estimate, held '
         'request, the request that failed, the field a fix named, the last failure code, how many estimates were made '
         'and how many launches. A launch clears the held estimate, so each launch needs its own estimate. A failed '
         "launch, a failed extract, a monitor that failed without being retryable, or a status showing 'failed' or "
         "'unknown' puts the state at failed until a fix is completed; a monitor that failed retryably changes "
         "nothing. Before a launch the state is 'estimated' only with an estimate and a model both held (the estimate "
         "is the job's duration, which depends on the target's size, and a launch needs a model). An application that "
         'needs no model passes model_held true and its own ready_state.'}
