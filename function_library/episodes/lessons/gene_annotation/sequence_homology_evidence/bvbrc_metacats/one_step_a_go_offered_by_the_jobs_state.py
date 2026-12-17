LESSON = {'topic': "Each go the model picks one of five named steps of a long outside job, and the answer's schema "
          "offers only the steps the job's state allows",
 'use_when': 'an Episode carries one long job at an outside service (launch, ask its status, fetch its '
             'result) through its steps, and the model should choose only which step comes next, never write '
             "a request, choose a wait or set the job's parameters",
 'files': ('task.py', 'goal.py', 'episode.py'),
 'says': 'The model only routes: each go it answers with one action as JSON, and code turns it into one unit '
         'that one library function runs. The five actions are estimate (the expected seconds and their '
         'basis), launch (submit the job code built), fix (after a failure: the failure code it addresses '
         'and the request field that will change; nothing runs), monitor (one status request after the least '
         "wait the service allows, with the model's revised remaining seconds) and extract (fetch the result "
         "and grade it in the same unit). The schema is built each go from the state the Episode's own unit "
         'rows give: no_estimate offers estimate; estimated offers estimate or launch; launched offers '
         'monitor; finished offers extract; failed offers fix; extracted offers nothing. So the job is '
         'controlled: a launch is on offer only once an estimate is held, and a launch clears the estimate, '
         'so a relaunch after a fix needs a new one. The model chooses no wait: code waits the spacing the '
         'service requires since the last contact, plus a margin. Until a launch or a later step has failed, '
         "the request's one field (the resource) can only be the commission's; after a failure and its fix "
         'it may be any bound resource of the service. No action says the Episode is done; only its stop '
         'rule ends it. An answer that cannot be made into a command (a monitor or extract naming a job '
         'other than the one held, a launch on a resource that is not a bound one of the service) is asked '
         'for again until it fits: a repair of the form, not a refusal of a choice. The decision shows what '
         'the next step turns on: the commission, the planned size of the job (sequences, groups, columns, '
         "each group's size), the credit units and the credit now, the state, the estimate held, the last "
         'failure and the request that failed, what the ledger of earlier jobs of this kind has learned with '
         "the estimate it gives, the service's spacings, the allowed range of seconds, the failure codes, "
         "every earlier unit, the stop rule's table and, once launched, the seconds since the launch and the "
         'least wait. Use this shape where the work is a known chain of steps at a service whose state, not '
         "the model's judgement, says which step is possible.",
 'leads_to': (('tools/lessons/bvbrc_job_child/episode_state/episode_state.py',
               'how the state is walked from the unit rows: which failures put it at failed until a fix, and '
               'why a refusal for asking too soon changes nothing'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/bvbrc_metacats/the_most_each_step_can_add_reads_the_credit_term_by_term.py',
               'the most each offered step can add, worked out by code and journaled beside the step chosen'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/bvbrc_metacats/the_estimate_is_the_ledgers_curve_on_the_jobs_size.py',
               'where the estimate that a launch waits on comes from, and the figure the model is told to '
               'state'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/one_choice_a_go_offered_from_what_is_held.py',
               'the other circumstance: a parent choosing each go among tools and children, shown each '
               "step's forecast because its choice commits long jobs"),
              ('jobs/lessons/job_wait/wait_for_job/waiting_on_a_job_one_read_by_time_or_by_its_exit_event.py',
               "how code works out the wait before each status request from the service's spacings, and the "
               'other design, where the model sizes the wait itself'),
              ('records/lessons/own_outcomes/outcome_page/what_a_deciding_episode_is_shown_of_its_own_record.py',
               'how the decision is shown every earlier unit as a row with the state those rows give, and '
               "the stop rule's table with the credit now, each read by code from the record as it stands"))}
