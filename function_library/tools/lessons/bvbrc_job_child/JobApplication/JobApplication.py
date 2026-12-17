LESSON = {'topic': 'Binding one BV-BRC application service to the shared five-action job machinery',
 'use_when': 'making an Episode that runs one job of a remote application service (estimate, launch, fix, monitor, '
             "extract) where only the application's request, preparation and result reading differ from the others",
 'files': ('task.py',),
 'says': "JobApplication is a frozen record that a job Episode's task.py creates once and passes to every function "
         'of this module. It names the application, the Episode (child) and service under which the ledger keeps its '
         'jobs, the provider of the graded result, the kind of data product the extract records, the request fields '
         'a launch restates and the fields an estimate restates (a subset), the schema of each field, the duration '
         "curve the ledger fits from, and the application's own callables: kind (the application part of the ledger "
         'kind), field_problems, prepare (runs in the launch and gives the job, its inputs, the facts of its size '
         'and optionally an identity), extract (runs in the extract and returns status, failure code, retryable, '
         'closure, graded and record references), describe_identity (must read only the handoff row) and, '
         "optionally, after_launch (records the inputs' data products). Use it when a new service has the same five "
         'steps; an Episode whose steps differ keeps its own and shares only the facts, vocabulary and outcome '
         'functions.'}
