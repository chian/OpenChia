LESSON = {'topic': 'The latest job of this binding that the Episode holds',
 'use_when': 'finding which job an Episode is following from the job rows it holds, when a fix may have launched it '
             'more than once',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'job_view(reader, binding) gives {handoff, checks, closure} for the latest handoff row whose estimate kind '
         "begins with the binding's child, or None while there is none. A launch after a fix is a second handoff, "
         'and the latest is the job, so the earlier failed submission is not followed. The checks and closure are '
         'read for that handoff alone.'}
