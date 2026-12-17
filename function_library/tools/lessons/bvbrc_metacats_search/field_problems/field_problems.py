LESSON = {'topic': "The application's own checks of request fields: none",
 'use_when': 'binding an application to the shared job machinery when its only request field, the resource, is '
             'already checked there',
 'files': ('task.py',),
 'says': 'field_problems(request, commission) always returns an empty list. MetaCATS has no request field of its own '
         'beyond resource_id, which the shared checks cover (check_resource_and_continuation), so the binding has '
         'nothing to add; it exists because the shared application record takes such a function.'}
