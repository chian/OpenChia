LESSON = {'topic': 'Outcome statuses and feedback categories: completed, partial, invalid, unavailable and failed each say a '
          'different thing to the next decision',
 'use_when': 'an Episode must decide what to do after a tool call that may have been refused, only half done, '
             'missing its program, or failed at the provider, and needs the outcome to tell these apart instead of '
             'one error',
 'files': ('task.py',),
 'says': 'execute_async never raises for an operation that went wrong; it returns an outcome whose status is one of '
         'five. "completed": the tool did its work and published its records. "invalid": the arguments or a '
         'reference were wrong (unknown tool, schema mismatch, a subject outside the assigned scope, a source not '
         'received, a page range reversed); feedback category is "arguments_or_reference" and code names the '
         'contract that was broken, with detail where there is some, and nothing was published. "unavailable": a '
         'provider or local program is not configured, not installed or missing (the code ends in not_configured, '
         'not_installed or missing), such as a PDF program declared None. "failed": the provider or the local run '
         'failed; feedback category is "provider", or "execution" for a local job or native program, with code, '
         'retry_after, job_ref, phase and a diagnostic_ref to the kept diagnostic. "partial": something was already '
         'written when the step stopped, or the listing came back with its own error or with advertisements that '
         'could not be read; the records kept are named in record_refs and feedback says why it stopped (category '
         '"partial_execution", "provider" or "representation"). Everything a tool published inside one call is '
         'stored in one transaction, and a partial outcome keeps what was written, so an Episode reads what it has '
         'and chooses whether to try again; the registry does not retry. The kept diagnostic holds the retained '
         'response bytes, the request and the error text, so a failure is a record an Episode can read, not a lost '
         "message. The last 4000 characters of a native program's error output are carried in the feedback itself: "
         'that is how much of a failure the outcome shows, and no decision turns on it because the whole output is '
         'kept behind diagnostic_ref.'}
