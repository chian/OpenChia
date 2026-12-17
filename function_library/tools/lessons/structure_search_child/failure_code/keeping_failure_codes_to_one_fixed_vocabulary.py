LESSON = {'topic': 'Keeping failure codes to one fixed vocabulary',
 'use_when': 'reporting why a job or a model source failed in words an Episode can choose a fix against, from a closed '
             'list of codes',
 'files': ('task.py',),
 'says': "failure_code(code) gives back a route's failure code as a member of FAILURE_CODES, the closed list of "
         'reasons a job unit can fail after its check passed. A code of the form provider_http_<n> is given back as '
         "provider_http_error, so the status number is dropped from the code (the service's own error stays in the "
         'detail of the failure). Any other code that is not in the list raises ValueError, so a new failure reason '
         'cannot slip in unnamed. Use it wherever a failed unit is built, so the codes the model is shown, the fix '
         'choice and the last failure code of the finding all draw from the same list.'}
