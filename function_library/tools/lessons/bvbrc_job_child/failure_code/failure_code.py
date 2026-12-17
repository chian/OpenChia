LESSON = {'topic': 'Turning a route failure code into the fixed vocabulary of failure codes',
 'use_when': 'returning a failure from an Episode that runs a job at a remote service, with one code from a closed '
             'list that a parent and a fixing step can name',
 'files': ('task.py',),
 'says': 'failure_code(code) gives back a code of FAILURE_CODES. A code that begins provider_http_ (the route '
         'appends the HTTP status) becomes provider_http_error; any other code that is not in the list raises '
         'ValueError, so a failure is never returned under a name the vocabulary lacks. Use it on every failure that '
         "comes after a passed check, so that the fix action and the parent see one closed set. The service's own "
         'error text is kept in the detail of the outcome, not in the code.'}
