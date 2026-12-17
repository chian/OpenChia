LESSON = {'topic': "Checking the model's launch action",
 'use_when': 'refusing a launch that has no held estimate, repeats a failed request, or differs from what the '
             'commission asked',
 'files': ('task.py',),
 'says': 'check_launch(binding, request, state=, fields=, resources=, commission=, reusable=None) gives the things '
         "to fix. A launch needs an estimate held that it restates in the estimate fields; the application's own "
         'checks pass; the resource is a bound BV-BRC service; no job is already launched, finished or extracted; '
         "the first request is the commission's; after a failure a fix must come first and the new request must "
         'differ from the failed one in the field the fix named; and the product this job would make must not be '
         'already held (reusable, the held product row). Estimating before launching is what the checks ask of the '
         'Episode so that every launch has a prediction on the ledger.'}
