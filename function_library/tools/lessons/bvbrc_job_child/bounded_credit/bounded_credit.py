LESSON = {'topic': 'Credit for a job Episode: four things, each once, counted only when new',
 'use_when': 'crediting an Episode that runs a remote job, where each of estimate held, job launched, job known '
             'ended and graded result is a step of progress worth one unit',
 'files': ('credit.py',),
 'says': 'bounded_credit(summary, records, provider) adds the information unit for an estimate held, the handoff '
         'unit for the job launched (once, however many launches a fix needed), the information unit for the job '
         'known ended (the first new status row that shows it; only when until is extracted and the end was not '
         'already known) and the graded unit for a held source of the provider. Nothing is counted for what a '
         'resumption passed back, and each term is counted where read_common put its unit into the target, so the '
         'credit can reach exactly the target and no more. This counts any held source of the provider as the graded '
         'result; an Episode whose graded result must be its own extract unit and not one the parent passed back '
         'counts its extract unit instead, as the alignment and analysis Episodes do. A status request that shows '
         'the job not done earns nothing.'}
