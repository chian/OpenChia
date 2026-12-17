LESSON = {'topic': 'The one check of a fix action',
 'use_when': 'an Episode that must say what it will change after an environment failure before it tries again',
 'files': ('task.py',),
 'says': 'check_fix(request, state=) gives the things to fix: a fix is allowed only while a failure waits for one, '
         "its failure code must be the last failure's, and its field must be one of program, database or resource_id "
         '(the REQUEST_FIELDS). The fix runs nothing; it records the field, and check_launch then requires the next '
         'request to differ in that field.'}
