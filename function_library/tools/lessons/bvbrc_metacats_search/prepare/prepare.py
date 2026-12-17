LESSON = {'topic': 'The job of one launch: groups and a derived alignment built by code, kept and given as inputs',
 'use_when': 'launching a MetaCATS job with the inputs the service needs, made by code from a held alignment',
 'files': ('task.py',),
 'says': 'prepare(ctx, request, commission) plans from the held alignment, writes the derived alignment (the held '
         "one without the target's row, every column kept) and the group file as artifacts, and returns the job "
         '(application, p-value, the two file names), the inputs by artifact reference, the job facts (sequences, '
         'groups, columns) and an identity (the group file and the alignment it came from). The target is left out '
         'of the derived alignment because a sequence of no group would become a group of its own in the service. '
         "The p-value is the module's fixed one: it is not offered to the model as a choice."}
