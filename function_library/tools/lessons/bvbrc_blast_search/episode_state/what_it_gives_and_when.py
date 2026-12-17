LESSON = {'topic': "The state of one search, walked over the Episode's own units",
 'use_when': 'an Episode that does a multi-step job (estimate, launch, wait, fetch) and must offer the model only '
             'the steps its state allows, read from its own records',
 'files': ('task.py',),
 'says': 'episode_state(rows) walks the unit rows in order and gives {"state", "estimate", "request", '
         '"failed_request", "fixed_field", "last_failure_code", "estimates_made", "launches"}. The state is one of '
         'no_estimate, estimated, launched, finished, extracted, failed: extracted wins, then failed (a failed '
         'launch, a failed extract, an unretryable failed monitor, or a status of failed or unknown), then finished, '
         'then launched, then estimated (an estimate held and not used by a launch). A launch uses up the held '
         'estimate; a completed fix records the field to change. A monitor that failed with a retryable failure '
         'leaves the state alone. Offer the model, and let the checks admit, only what this state allows.'}
