LESSON = {'topic': 'The kind under which a job is recorded on the estimate ledger',
 'use_when': 'letting later jobs of the same service and settings learn their duration from what earlier ones '
             'measured',
 'files': ('task.py',),
 'says': 'ledger_kind(binding, fields) gives child:service:application-part, the application part being what the '
         "binding's kind callable makes from the request. Jobs with the same kind share one history, so put into the "
         'application part the settings that change how long a job takes (a different program or database is a '
         'different kind) and leave out what does not. launch_job and learned both use it, so an estimate is read '
         'from the same history the launch will be written to.'}
