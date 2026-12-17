LESSON = {'topic': "How a batch job's time and resources are forecast: measured attempts become a model, the model "
          'gives a frozen forecast, the forecast prices a launch, is conditioned while the job runs, and is '
          'scored on cases set aside',
 'use_when': 'a decision commits a large amount of time or resources on a queued machine (a batch allocation '
             'that waits in a queue, then runs, then returns) and the deciding Episode must choose whether '
             'to deploy or save, what to launch, and when to look again',
 'files': ('task.py', 'credit.py', 'yield_estimator.py'),
 'says': 'A forecast helps a decider whose choice commits a large amount of time or resources, so a batch '
         'job on a shared machine gets one. The reason is that a job is worth launching only when it is '
         'likely to be fruitful given what is already known and what the machine can hold, and that a good '
         'prediction and monitoring loop lets other work go on while the job waits, so progress is made '
         'sooner. The pieces form one path, and the functions of this file only calculate: they make no '
         'decisions, launch nothing and award no credit; the caller supplies the priors, the value of the '
         'work and the costs of waiting, and decides.\n'
         '1. Measured attempts are kept when a job closes '
         "(records/sequence_homology_evidence_execution_memory.py, `record`): the job's features known "
         'before it ran, which phases were measured (queue, setup, work, return, cpu_seconds, memory_bytes), '
         'each marked as a finished duration or a lower bound, whether it succeeded, and provenance. '
         '`history` hands them back with a weight that halves with age: work times are matched by a profile '
         '(tool, implementation, parameters, hardware), with sizes and the allocation left to the features; '
         'queue waits are matched by the machine alone and forgotten faster (the defaults of the forgetting '
         'policy are 90 days with a 14-day half-life for work, 7 days with a 1-day half-life for the queue; '
         'they are settings).\n'
         '2. `fit` turns the rows into a model and `predict` gives the forecast: for each phase a '
         'distribution of the seconds, the cpu and memory demand, the probability of success, the features '
         'it was made from, a digest of the model, and its support (see the lesson on what a forecast '
         'carries).\n'
         '3. `compare` prices each candidate launch before anything is launched, and jobs/hpc_monitoring.py '
         '`choose_schedule` uses the same forecast, `quantile` and `probability_within` to price when to '
         'look again.\n'
         '4. While the job is queued or running, `update` conditions the frozen forecast on what was '
         "observed (jobs/hpc_campaign.py `telemetry` reads it from the scheduler's own fields and "
         "`incorporate_progress` adds progress the job's own unit wrote), recomputing from the frozen "
         'forecast each time so that repeated samples do not shrink the uncertainty again and again.\n'
         '5. `quality` scores the forecast on measured cases set aside; jobs/hpc_campaign.py '
         '`validate_commission` requires those validation cases to be among the measured rows given and the '
         'credit scale given to the model to stay below the credit scale given to the validation.\n'
         'The Episode that commissions this work is where the path is joined: it chooses among the '
         "candidates by their net expected values, sets the monitor's wake, and earns credit for work that "
         'makes progress, which includes estimating the time remaining and being right about it. This copy '
         'is the one the sequence-homology execution memory validates its measurements with (it imports '
         '`RESOURCE_UNITS` and `measured_value` from the resource file beside it); hpc_campaign.py and '
         'hpc_monitoring.py import the copy of the same code kept for evolutionary-history evidence.',
 'seen_in': (('records/sequence_homology_evidence_execution_memory.py',
              '`record` keeps one closed attempt with its provenance and censored marks; `history` returns '
              'weighted rows by profile, or by machine for queue waits'),
             ('jobs/hpc_campaign.py',
              '`validate_commission` states what a commission must hold (priors, obligations with credit, '
              'preferences, validation cases); `telemetry` turns a scheduler observation into the operands '
              '`update` reads'),
             ('jobs/hpc_monitoring.py',
              '`choose_schedule` prices each wait from `compare`, `quantile` and `probability_within`; it '
              'schedules a look only when the continuation is worth its cost'),
             ('jobs/sequence_homology_evidence_hpc_resource_prediction.py',
              'the cpu and memory side of the same forecast, and the check that a measurement is safe to '
              'train on'),
             ('readers/hpc_resource_fields.py',
              "how the scheduler's memory and time text is read into numbers")),
 'leads_to': (('records/lessons/sequence_homology_evidence_execution_memory/ExecutionMemory/a_forecast_reads_back_only_attempts_of_the_same_profile_weighted_by_age_and_a_reading_of_a_resource_is_fresh_stale_or_unknown.py',
               'step 1 read back in full: how kept attempts come back as rows weighted by age, work matched '
               'by its profile and queue waits by every attempt on the same resource'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/fit/a_job_forecast_learns_from_a_stated_prior_and_measurements_that_say_what_they_are.py',
               'step 2 in full: the prior the caller must write, how each measured job moves the model, and '
               'the support every forecast carries'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/compare/a_launch_is_priced_and_the_frozen_forecast_conditioned_as_the_job_runs.py',
               'steps 3 and 4 in full: how a launch is priced from the forecast, and how the frozen forecast '
               'is conditioned on what the job shows and priced again'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/quality/the_goodness_of_a_forecast_is_its_mean_proper_score_on_cases_set_aside.py',
               'step 5 in full: how a forecast is scored on measured cases kept out of training'),
              ('jobs/lessons/hpc_campaign/validate_commission/a_commission_fixes_before_the_work_what_counts_and_what_forecasts_are_paid_against_and_holds_no_cap.py',
               'what the commission fixes for this path before any work: the priors, the measured history '
               'and the cases set aside, the credit of each obligation, the prices, and how forecasts are '
               'paid'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/time_and_resources_decided_on_a_fitted_model_never_a_guess.py',
               'the other circumstance: where a step commits little, a median of earlier jobs or a curve on '
               'its size is enough and this whole path is not needed'),
              ('jobs/lessons/hpc_queue/observe/reading_the_queue_before_committing_to_a_job.py',
               'the path that feeds the queue phase: one read-only reading of the scheduler, reduced to '
               'queue-pressure figures the forecast takes as named features'))}
