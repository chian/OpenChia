LESSON = {'topic': 'A long job at an outside service can be launched and left parked while other work goes on; the '
          'Episode never stops while one is parked, and the system resumes it when due or in place of a stop',
 'use_when': 'some steps are long jobs at an outside service that can be started, left running and collected '
             'later, while quick local steps go on',
 'files': ('task.py', 'credit.py', 'messages/msg_to_child.py', 'messages/final_to_parent.py'),
 'says': 'A long job at an outside service can be launched and left parked while other work goes on, and a '
         'parked job is always finished. A job child commissioned with until launched estimates, launches '
         'and returns at once with a wait notice (seconds since launch, seconds still expected); with until '
         "extracted it follows the job to its graded result. A parked commission's outcome is pending: its "
         'rise and seconds measure nothing yet, so the forecast learns from neither, and the commission that '
         'continues the job is the observation. While a job is parked the Episode does not stop: once it is '
         'due (its expected seconds have passed) its resume is the only step offered; before that the model '
         'may do other work, and when nothing else is worth its cost the system takes the resume where it '
         'would have stopped (task.resume_action). The model sees the seconds as facts, never a deadline. '
         'The final return lists the jobs still waiting. credit.service_used and service_result let the '
         'controller price an outage of the service.',
 'leads_to': (('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               'The whole path of a slow job, of which parking is one step: from the estimate before launch '
               'to the measured duration that teaches the next estimate.'),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/started_work_pending_units_refusals_and_outages.py',
               "The controller's side: how owed work holds the stop, when the runner takes the resume "
               'itself, and why a pending unit teaches its kind nothing.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/bvbrc_msa/launched_and_parked_or_followed_to_its_result.py',
               "The child's side: how until sets where a commission ends, and how a continuation reads the "
               'passed-back records and submits nothing again.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/time_and_resources_decided_on_a_fitted_model_never_a_guess.py',
               'Where the expected seconds that make a parked job due come from, and why they inform the '
               'choice and never become a deadline.'))}
