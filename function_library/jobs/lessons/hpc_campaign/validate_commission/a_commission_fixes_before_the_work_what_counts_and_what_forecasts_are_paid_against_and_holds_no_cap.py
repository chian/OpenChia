LESSON = {'topic': 'A commission for a large batch commitment fixes, before any tool is offered, what a useful result '
          'is, what forecasts are paid against and what time and node-hours cost, and holds no deadline, '
          'timer or budget',
 'use_when': 'giving an Episode a large commitment of time or compute (a batch allocation on a shared '
             'cluster, a long paid job) to decide whether to deploy it, how, and whether it paid; deciding '
             'what the caller fixes beforehand, how a result is judged useful, how forecasting is credited, '
             'and whether the run should carry a cap',
 'files': ('goal.py', 'task.py', 'credit.py', 'yield_estimator.py'),
 'with': ('accepts',),
 'says': 'The point. One record, the commission, holds everything the Episodes of a batch commitment work '
         'from, and validate_commission(value, resources) checks it whole and raises ValueError naming the '
         'missing or wrong piece before the Episode is given any tool; it returns a copy. Three things are '
         'fixed in it by the caller and never by the Episode: what a useful result is, what forecasts are '
         'scored against, and what elapsed time and node-hours cost. A fourth thing is fixed by being '
         'absent: there is no run deadline, no timer on a unit and no usage budget. A job is worth launching '
         'only if it is likely to be fruitful, and that is judged from the resource limits and the state of '
         'the work before anything is launched; so the accomplishment, the permitted alternatives and the '
         'valuation are set before the loop begins, and there are no invented rewards and no automatically '
         "chosen expensive jobs. Use it where the Episode's choice commits a large amount of time or "
         'resources that it must decide to deploy or save, which is where a forecast helps the decider.\n'
         '\n'
         '1. What a useful result is: obligations, judged by accepts. Each obligation has a stable id, a '
         'credit (finite, not negative) and a non-empty list of acceptance predicates, each a key path into '
         'the compact result a unit leaves, an operator (eq, ge, le) and a value; ge and le need a finite '
         'number. accepts(document, obligation) is True only if every predicate holds: eq needs the same '
         'type and value (True is not 1), ge and le need a finite int or float, and a path that is missing '
         'or cannot be followed makes the result not accepted (False, no raise). It reads no claim: an '
         "obligation's credit rests on the result the unit left, checked by code against predicates fixed "
         'before the work, and on nothing the Episode says of its own work. Exit status zero, a result that '
         "parsed and a file that exists do not show useful work, so the predicates encode the caller's own "
         'criterion (a required output identity and a quality threshold); stable input or version checks '
         'that the accomplishment depends on belong inside the command and its result. The runner keeps a '
         "unit's compact result.json, its bytes and its hash, also when the unit failed: that custody is "
         'evidence, but a failed unit still cannot be accepted, and what it measured (CPU, memory) may go '
         'into the history of later forecasts without its result counting as done. Use predicates where '
         'usefulness can be stated as a few tests on a small result file.\n'
         '\n'
         '2. The alternatives: candidates. Each portfolio has a unique id, a queue name, whole-number nodes '
         'and wall_seconds, optional resource_capacity, files with paths relative to the allocation (never '
         'runner.py or manifest.json, which the plan writes), preparation text, and a non-empty list of work '
         'units (id, the obligation it addresses, an exact argv, environment text, a positive effort, '
         "whether it reports progress). A unit's obligation must be one the commission has, and within one "
         'portfolio no obligation is addressed twice, so one result is never counted twice. Effort is the '
         "caller's estimate of a unit's share of the work: it turns units done into a completed fraction and "
         'decides which units fit the allocation, and it is not a reward. The check accepts an empty list of '
         'candidates; the Episode then designs portfolios itself, and the obligations and their worth stay '
         "the caller's.\n"
         '\n'
         '3. What forecasts are paid against: model, history, validation_ids and credit. The history is '
         'measured cases with unique ids, an observed time and an original provenance, each metric checked '
         'by measured_value; validation_ids must be among them and are kept out of fitting, so a model is '
         'scored on cases it did not learn from. credit holds model_scale (not negative) below '
         'validation_scale, both finite, and validation_slots, each with a unique id, a phase (planned, '
         "queued, running: when in the job's life the forecast is made), a metric (queue, work, or a "
         'resource measure), a weight and a minimum elapsed time, neither negative. The credit these feed, '
         "that of the Episode the commission is given to: accepted work, plus the scaled rise of the model's "
         'mean proper log score on the held-out cases over the model it started from, plus the slots, each '
         'paying its scaled weight times the log score of the forecast frozen before the outcome less that '
         'of a reference forecast. The first eligible forecast takes a slot; the number of slots, their '
         'weights, metrics and phases are fixed beforehand, so more jobs, polls, files or revisions cannot '
         'add any. A job not yet finished is scored as censored and its later finish replaces that score '
         'rather than adding to it; a negative score is kept, so a bad forecast costs credit; fitting earns '
         'nothing by itself. The ledger that pays these is not in this library: log_score and quality are '
         "the scores it uses. Pay forecasting so where the Episode's value lies partly in predicting what "
         'happens to work it launched, since that lets it choose, wait and release the rest of the work '
         'well.\n'
         '\n'
         '4. What waiting and running cost, and no cap. preferences holds exactly elapsed_cost_per_second '
         'and node_hour_cost (not negative): they price a portfolio and a wait (see the lesson on when to '
         'look again). limits holds exactly result_limit_bytes and queue_max_age_seconds. Any other key '
         'there, or in a unit, is refused, and the error names say why: '
         "'hpc_execution_caps_are_not_configuration', 'hpc_runtime_deadline_is_not_configuration', "
         "'work_unit_runtime_caps_or_unknown_settings_are_not_configuration'. wall_seconds is the length "
         'asked of the scheduler and an input to the forecast of whether a unit fits; it is not installed as '
         'a second timer, the runner waits for each command to return, and no work is killed because a '
         'forecast was exceeded. What ends the Episodes is their own yield estimators, whose settings the '
         'commission may carry as yield_bindings (a cutoff and accumulation settings for each of the three '
         'roles hpc, hpc_prediction, hpc_execution, checked by building the accumulation controller from '
         "them; as the code stands that call passes a cutoff and YieldParameters where the library's "
         'accumulation controller takes an AccumulationControl and no cutoff, so it raises TypeError and '
         'every commission that carries yield_bindings is refused): continue while an action is expected to '
         'bring more than it costs, park when pending work is worth more, end when neither. A cap would take '
         'from the Episode the decision of how long to run, which turns on what the work turns out to be '
         '(how long the queue takes, how many units are worth running).\n'
         '\n'
         '5. The rest: monitoring (the three numbers of validate_policy) and execution_profile (an earlier '
         'profile, which must be for the hpc backend and for this same resource), each checked if present; '
         'and the resource named, always checked (a scheduler reached over ssh, kind pbs_ssh, with an '
         'absolute workspace).\n'
         '\n'
         'Fixed numbers. 512 KiB is the most a compact result may be, so results are collected without '
         'memory trouble; 2000 is how many measured cases the forecast model takes (fit raises past it, and '
         'the check refuses a longer history); queue_max_age_seconds is how old a queue reading may be and '
         'still count as fresh, a setting of the case. All three are sizes and freshness of what is read; no '
         'decision of an Episode turns on them.',
 'shows': 'from function_library.jobs.hpc_campaign import accepts\n'
          '\n'
          "obligation = {'credit': 5.0, 'acceptance': [\n"
          "    {'field': ['identity'], 'operator': 'eq', 'value': 'P12345'},\n"
          "    {'field': ['quality'], 'operator': 'ge', 'value': 0.9}]}\n"
          "assert accepts({'identity': 'P12345', 'quality': 0.95}, obligation)\n"
          "assert not accepts({'identity': 'P12345', 'quality': 0.5}, obligation)   # below the threshold\n"
          "assert not accepts({'quality': 1.0}, obligation)                         # a missing field is not "
          'accepted, and does not raise\n'
          "assert not accepts({'identity': 'P12345', 'quality': True}, obligation)  # a boolean is no number",
 'runs': 'python',
 'seen_in': (('jobs/hpc_campaign.py',
              "validate_commission checks the whole record before any tool; accepts judges a unit's result "
              "against the obligation's predicates"),
             ('jobs/hpc/hpc_allocation.py',
              "the runner keeps each unit's result.json bytes and hash under result_limit_bytes, also for a "
              'failed unit, and waits for each command with no timer'),
             ('jobs/hpc_monitoring.py', 'validate_policy is the check of the optional monitoring entry'),
             ('jobs/evolutionary_history_evidence_hpc_prediction.py',
              'prior_model checks the model; quality and log_score are the held-out score and the score each '
              'slot pays by'),
             ('jobs/evolutionary_history_evidence_hpc_resource_prediction.py',
              'measured_value checks each history metric; RESOURCE_UNITS are the resource metrics a slot may '
              'name'),
             ('yield_estimators/yield_control.py',
              'AccumulationYieldController and YieldParameters: yield_bindings are checked by building one '
              'from them, a call that raises TypeError as the code stands'),
             ('records/evolutionary_history_evidence_execution_memory.py',
              'validate_profile checks an execution_profile'),
             ('instructions/evolutionary_history_evidence_execution_guidance.py',
              'resource_identity names the resource an execution_profile must be for')),
 'leads_to': (('jobs/lessons/hpc_campaign/build_plan/a_chosen_portfolio_is_frozen_into_one_hashed_plan_and_the_job_in_flight_is_read_back_from_the_scheduler_and_the_runner.py',
               'what is made of the candidate the Episode chooses: one hashed plan launched once, and the '
               'runner that leaves the result the predicates judge'),
              ('jobs/lessons/hpc_monitoring/choose_schedule/when_to_look_again_is_chosen_by_what_a_look_is_worth_and_the_episode_is_parked_between_looks.py',
               "where the monitoring policy, the two prices and the obligations' credit are used while the "
               'job waits'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/quality/the_goodness_of_a_forecast_is_its_mean_proper_score_on_cases_set_aside.py',
               'how the held-out cases named by validation_ids score a model with a proper score, so that '
               'being right about time and resources can earn'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/predict/a_job_is_forecast_before_launch_priced_then_conditioned_as_it_runs.py',
               'the whole path of the forecast whose priors and history the commission carries, from '
               'measured jobs to a priced launch'),
              ('yield_estimators/lessons/accumulation/accumulation_yield/stopping_an_open_ended_search.py',
               'the stop that ends these Episodes in place of a cap, of the kind whose settings '
               'yield_bindings carry'))}
