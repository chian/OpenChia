LESSON = {'topic': 'Credit for a job: each established step counted once',
 'use_when': 'running one job on a remote web service from an Episode that estimates, launches, waits and fetches, '
             'possibly across several visits: crediting progress on a job, which is bounded and counted only for what '
             'is new in this commission',
 'files': ('credit.py',),
 'says': 'bounded_credit(summary, records, provider) adds the credit units of what the commission established and '
         'nothing twice: a model obtained by a get_model unit that found one (not when one was passed), an estimate '
         'held, the job launched (once, however many launches a fix needed), the job known ended (the first new status '
         "row, not one passed back, that shows finished, failed or unknown; for until 'extracted' and not already "
         'known) and the graded result (a held source of the provider). Each term is counted exactly where read_common '
         'put its unit in the target, so credit reaches the target only when everything obtainable has been obtained. '
         'A resumed commission earns nothing for the estimate, launch or model of the earlier visit. A not_found '
         'answer from a model source is a completed unit that earns nothing, because it is a discovered fact that '
         'holds no model.'}
