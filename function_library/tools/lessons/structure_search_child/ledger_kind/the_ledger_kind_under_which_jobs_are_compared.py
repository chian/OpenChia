LESSON = {'topic': 'The ledger kind under which jobs are compared',
 'use_when': 'estimating the time of a job from earlier jobs of the same service and settings',
 'files': ('task.py',),
 'says': 'ledger_kind(binding, fields) is the text child:service:kind(fields) under which a launch is recorded on the '
         'estimate ledger (for this module the kind is structure_search:foldseek:<mode>:<database>). Later jobs of the '
         'same service and the same application settings read what the earlier ones measured, and jobs of other '
         'settings are not mixed in. Choose the kind function of the binding so that two jobs share a kind only when '
         'their durations should be expected to be alike.'}
