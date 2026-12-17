LESSON = {'topic': 'The things to fix in a commission of a MetaCATS analysis',
 'use_when': 'checking, before anything runs, that a commission names a held alignment with enough groups, its own '
             'target and a bound BV-BRC resource, and that a job outstanding for it is continued',
 'files': ('task.py',),
 'says': 'check_commission(request, reader=, options=, resources=, jobs=) returns the things to fix in a commission, '
         'empty when it can run. It checks the alignment is a held product of the right kind and one of the offered '
         "(at least two groups of two sequences), that the query is the alignment's target, and then, through the "
         'shared check, that the resource is a bound BV-BRC service and that an outstanding job of this commission '
         'is continued (until extracted) while another job blocks it. A later check is made only when the earlier '
         'ones pass, so the Episode is shown the first thing to repair. It refuses by returning problems and never '
         'by raising.'}
