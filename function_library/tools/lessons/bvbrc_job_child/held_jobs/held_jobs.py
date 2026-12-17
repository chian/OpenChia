LESSON = {'topic': 'The jobs a parent holds of one application, and which are still outstanding',
 'use_when': 'letting a parent that holds job rows tell a new commission from the continuation of a job an earlier '
             'one launched',
 'files': ('messages/read_from_parent.py', 'messages/internal_summary.py'),
 'says': 'held_jobs(reader, binding) gives one row per BV-BRC handoff of the binding: its references, resource, '
         'request, the identity the binding describes from the row alone, the latest state shown by a held check '
         '(submitted before any), whether it is closed, whether it is outstanding (no closure held and not shown '
         'failed or unknown), whether it is known to have ended, when it was launched, and its estimate and basis. '
         'An outstanding job is continued by a later commission with until set to extracted; so a parent that passes '
         'these rows back lets the next Episode resume it instead of launching again. It reads only rows the parent '
         "holds, not the job's input files."}
