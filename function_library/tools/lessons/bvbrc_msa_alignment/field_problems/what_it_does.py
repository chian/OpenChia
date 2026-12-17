LESSON = {'files': ('task.py',),
 'says': 'field_problems(request, commission) always gives the empty list: the alignment launch request restates '
         'only resource_id (REQUEST_FIELDS), and the shared machinery checks that field. It is passed to the '
         "application's binding and called by check_commission so that every application has the same hook; an "
         'application with fields of its own to check (a size, a setting) would return its problems here.',
 'topic': "the application's own checks of the request fields: none",
 'use_when': 'binding an application to the shared job machinery when the application has no request field beyond '
             'the resource to check'}
