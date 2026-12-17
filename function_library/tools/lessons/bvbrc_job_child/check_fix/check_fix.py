LESSON = {'topic': "Checking the model's fix action",
 'use_when': 'making a failure to be answered by naming the failure and the request field to change before another '
             'launch',
 'files': ('task.py',),
 'says': 'check_fix(binding, request, state=) gives the things to fix: a fix is allowed only while the state is '
         "failed, its failure_code must be the last failure's, and its field must be one of the binding's request "
         'fields. The fix does not itself change the request; it names the field, and the next launch is refused '
         'unless it differs from the failed request in that field.'}
