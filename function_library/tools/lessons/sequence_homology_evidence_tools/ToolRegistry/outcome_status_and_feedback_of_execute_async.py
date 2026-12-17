LESSON = {'topic': 'The five outcome statuses of a tool call: completed, partial, invalid, unavailable and failed',
 'use_when': 'an Episode must decide what to do after a tool call that was refused, only half done, missing its local '
             'program or failed at a provider, and needs those told apart instead of one error',
 'files': ('task.py',),
 'says': 'execute_async does not raise for an operation that went wrong; it returns an outcome whose status is one of '
         'five. completed: the tool did its work and published its records. invalid: the arguments or a reference '
         'were wrong (an unknown tool, a schema mismatch, a subject outside the assigned scope, a source not received, '
         'a wrong kind of operand); feedback has category arguments_or_reference and a code naming the broken '
         'contract, with detail where there is some. unavailable: a provider or local program is not configured, '
         'not installed or missing (the code ends in not_configured, not_installed or missing). failed: the provider '
         'or the local job failed; feedback carries category provider (or execution for a local job or native '
         'program), code, retry_after, job_ref, phase and a diagnostic_ref to what was kept. partial: something was '
         'already published when the step stopped, or a read tool returned some rows it could not project, or a '
         'native run was cut off after reporting some placements, or a grading input was rejected; the records kept '
         'are named in record_refs and feedback says why. The registry does not retry: the Episode reads what it has '
         'and chooses whether to call again, and a new attempt needs a new operation_key, because a key identifies '
         'one attempt. The last 4000 characters of a native PDF program\'s error '
         'output are carried in the feedback itself: that is a size cap on what the outcome shows, and no decision '
         'turns on it because the whole output is kept behind diagnostic_ref.'}
