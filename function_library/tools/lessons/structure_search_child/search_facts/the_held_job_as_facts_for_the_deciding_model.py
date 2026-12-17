LESSON = {'topic': 'The held job as facts for the deciding model',
 'use_when': 'running one job on a remote web service from an Episode that estimates, launches, waits and fetches, '
             'possibly across several visits: showing a model what is known of the job it launched, without letting it '
             'recompute anything',
 'files': ('task.py',),
 'says': 'search_facts(binding, search) turns the view of a held job (job_view: its handoff, its status checks and its '
         'closure) into one dict of controlled facts: the record references, when it was submitted, the seconds '
         "predicted at launch and their basis, the service's own estimate (read through binding.service_estimate), and "
         'the latest check with its state, whether the result is available, and the seconds from launch to that check. '
         'It gives None while no job is held. The facts are read from the rows the Episode holds, so a continuation '
         'after a visit that ended sees the same figures. The timing, job_notice and common_finding functions are all '
         'read from this dict.'}
