LESSON = {'topic': 'A forecast stop: each offered step is forecast as its proved most possible gain times the share '
          'such steps earned before, and the run stops when no forecast pays for its expected seconds',
 'use_when': "credit has no maximum but every step's most possible gain can be computed, steps differ a lot "
             'in how long they take, and what a kind of step usually earns should be learned from this run '
             'and from past runs',
 'files': ('yield_estimator.py', 'credit.py'),
 'says': "Only the forecast controller ends the Episode: it stops when no offered step's forecast exceeds "
         "its expected seconds times exchange_rate, and never while a child's job is parked. The forecast is "
         "a formula, never the model's estimate: the step's max potential times the share of max potential "
         'that steps of its kind and situation earned before (for the UNBOUNDED step, the typical gain of '
         "its kind). The share is this run's recency-weighted mean (each earlier unit half the weight of the "
         'next) moved toward the ledger of past runs, what to fall back on while this run knows little; the '
         "ledger's part grows with its rows but never past LEDGER_MAX_SHARE (0.5), and each row pulls its "
         'average LEDGER_RECENCY_RATE (0.1) of the way, so old rows fade. These are settings tuned for the '
         'case: a higher exchange_rate (credit per second) stops sooner and refuses slow steps that earn '
         'little; a higher ledger share trusts past runs over this one; a higher recency rate forgets '
         "faster. RUN_ALONE_ACTIONS = ('bvbrc_msa',) forecasts alignments from this run alone, which learns "
         "soon enough, because other runs' alignments forecast every further alignment at a first "
         "alignment's share. UNAVAILABLE_HOURS = (1, 6, 24): services go down for set periods, so after the "
         "k-th failure in a row the service's steps are priced 0 for that many hours. Expected seconds: "
         "MUSCLE's cost c(n^2 L + n L^2), c fitted on measured jobs, for an alignment; a fitted duration "
         'curve for a MetaCATS report; else the median of measured seconds.',
 'leads_to': [('yield_estimators/lessons/yield_control/ForecastYieldController/forecast_each_offered_step_against_its_seconds.py',
               'The controller in full: how each row is priced, what an unknown forecast does, what it hands '
               'back, and when another stop fits instead.'),
              ('yield_estimators/lessons/yield_control/weighted_estimate/weighing_the_ledger_of_earlier_runs_into_this_runs_forecast.py',
               "How this run's estimate and the ledger of earlier runs are weighed together, what one empty "
               'earlier result can do to a step, and how run-alone steps answer it.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_proved_most_possible_gain_for_every_step.py',
               'How the max potential each forecast starts from is proved for every offered step.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/time_and_resources_decided_on_a_fitted_model_never_a_guess.py',
               "Where each step's expected seconds come from: a median of past steps, or a cost formula on "
               "the job's size fitted to measured jobs."),
              ('episodes/lessons/gene_annotation/organism_identification/a_steps_forecast_worked_out_by_formula.py',
               'The whole path of a forecast worked out by code across the Episodes that bind it: the '
               "failure each of its four parts answers, and the stop to use where no step's most can be "
               'worked out.')]}
