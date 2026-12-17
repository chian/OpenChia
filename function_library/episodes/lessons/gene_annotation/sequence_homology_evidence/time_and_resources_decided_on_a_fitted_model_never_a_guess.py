LESSON = {'topic': 'A choice that spends time or resources rests on a model fitted by code to measured jobs, as much '
          'model as the commitment needs, and the forecast informs the choice and the stop without becoming '
          'a deadline or a control',
 'use_when': 'deciding how an Episode should know how long a slow job, a launch on a shared machine or a '
             'commission of a child will take, or how much memory and processor time it will use, before it '
             'chooses whether, how large and when; choosing between a median of past jobs, a curve on the '
             "job's size, and a regression with its uncertainty that counts jobs still running; showing such "
             'forecasts to the deciding model and to the stop rule without turning them into limits',
 'files': ('task.py',
           'yield_estimator.py',
           'credit.py',
           'messages/internal_summary.py',
           'messages/final_to_parent.py'),
 'says': 'Base every choice that spends time or resources (whether to launch a job, how large a job to '
         'commission, whether a step is worth its seconds, when to collect a parked job or look at a running '
         'one) on a model that code fits to measured jobs and states with what it rests on, never on a '
         'figure the deciding model makes up. Fit as much model as the commitment needs. And let the '
         'forecast inform the choice and the stop, never become a deadline, a cancel or a limit on the job. '
         'The reason is that the system is to learn how long things take rather than be told, growing more '
         'accurate as more jobs are measured, and that a parent told how long a job is expected to take can '
         'choose what to do meanwhile: wait, do other work, or carry the notice up.\n'
         'How much model, by circumstance. (1) A step that states no size is priced by the median measured '
         'seconds of its kind, from this run and the ledger of earlier runs '
         '(yield_control.expected_seconds_from_history, the plain cost estimator): the root prices its '
         'commissions of heads so, and the feature head its database searches. (2) A job whose time grows '
         'steeply with a size known before it is launched, above all a size the commission itself chooses '
         '(how many sequences to align, how many groups and columns to test), is priced by a curve or a cost '
         'formula on that size fitted to the measured jobs, because a median prices a large job like a small '
         'one. The BV-BRC job children estimate each launch by the duration curve of their kind (the tool '
         'declares a starting shape; the jobs, weighted by age, refit its scale, then its constant and '
         "powers once they cover enough sizes); the sequence-homology head prices an alignment by MUSCLE's "
         'cost c(n^2 L + n L^2) with c fitted through zero on the measured alignments, and a MetaCATS report '
         "by that tool's curve, at the size credit.situations states for the step. Cost and yield are "
         'different functions: the size is read by the cost estimator alone, and the gain side never sees '
         'it. (3) A launch that commits an allocation on a queued machine, which the work may not fit, needs '
         'the full model: per phase (queue, setup, work, return) a regression of log(1 + seconds) on the '
         "job's features with its parameter and noise uncertainty; processor seconds and memory forecast the "
         "same way from the scheduler's own accounting; a job still waiting or running kept as a lower bound "
         'and never given a made-up end; and the support it rests on (how many observations, which features '
         'lie outside those measured, whether it is the prior alone). Where jobs end within minutes inside '
         'the run and a wrong estimate only moves the next look, learn from finished jobs alone, as the '
         'curve of (2) does; where jobs run for hours and the forecast commits an allocation, count each job '
         'still waiting or running as lasting at least as long as it has so far. There the open jobs are the '
         'long ones, a fit to the finished ones alone learns only the quick ones, and too short a forecast '
         'gets the job killed at the end of its allocation and the allocation wasted. Here a single figure '
         'is not enough because the decision is a chance: a launch is priced by the chance each piece of '
         'work ends inside the allocation, times the chance of success, times the chance its memory fits, '
         'with setup integrated over its distribution rather than taken at its median, so a broad prior does '
         'not make success impossible merely because its median exceeds the walltime. Resource limits are '
         'weighed before anything is launched, since a job is worth launching only when it is likely to be '
         'fruitful, and a good prediction and monitoring loop lets other work go on while the job waits. No '
         'example Episode binds this model yet; it is in the jobs part of the library. (4) Where every go is '
         'short and no choice commits much, no time model is built: the answer-question stop counts each go '
         'for its own measured seconds against the median go, and its decider is shown no forecast.\n'
         'The path in the examples, in order. Measured: each launch writes one row on the estimate ledger '
         "with the job's size facts known before it runs, and the first status that shows the job ended "
         "resolves the row with the service's own duration. Fitted: learned gives the count of measured "
         'jobs, their 10th, 50th and 90th percentile and the latest, the curve with its seconds for this '
         "job, and ledger_estimate's figure with its basis (the curve, else the median, else a first figure "
         "the first measured job replaces). Shown: the child's model sees this as learned_durations and is "
         "told to state the ledger's figure and basis as given; the estimate is kept with the launch. "
         'Carried up: the child returns estimated_seconds, estimate_basis, seconds_past_estimate and, for a '
         'parked job, a wait notice of seconds since launch and seconds still expected (the estimate less '
         "the seconds since launch, or the child's model's revised figure from its latest status request), "
         "as controlled numbers; the parent's summary reads the estimate from the launch record the child "
         "returned. Read: the parent's view of each outstanding job shows seconds since launch and seconds "
         'still expected, worked out from that recorded estimate, as facts, and resume_action makes a parked '
         "job due once that estimate has passed, whatever revised figure the child's model gave. Priced: the "
         "parent's forecast stop takes a step while its forecast gain exceeds its expected seconds times "
         'exchange_rate, and the rows the stop reads are the rows the deciding model is shown.\n'
         'Informing, never controlling. Timing is shown as seconds past the prediction, facts and not a '
         "deadline; there is no cancel, and a job far past its estimate may still finish. A parked job's "
         'estimate decides when it is collected, never that it is dropped, and the Episode does not stop '
         'while one is parked. A service that failed is priced unavailable for a time and its steps stay '
         'offered. A unit whose job is still parked gives its kind no seconds and no share, so a launch '
         "alone is never read as the job's cost. The full model's functions make no decision, launch nothing "
         'and award no credit; its forecasts inform choices and install no runtime controls, and a memory '
         "alarm is evidence to reconsider, not a calibrated risk. What the forecast feeds is the Episode's "
         'own choice and its stop rule.\n'
         "Fixed numbers on the path. Each tool's starting curve, the first figure of 120 seconds and the "
         'exchange rate are settings: the first two only start a ledger that replaces them, and the rate is '
         "tuned per case by the willingness to spend or wait. The full model's priors and the costs of time "
         "and node-hours are the caller's, stated in the commission; how fast the memory of measured "
         'attempts forgets is a setting with defaults its caller may replace. The numbers inside each piece '
         'are taught in the lessons this one leads to.',
 'seen_in': (('tools/bvbrc_blast_search.py',
              "launch_search writes one expectation per launch with the query's length as the job's size; "
              "monitor_search resolves it with the service's own duration at the first status that shows the "
              'end, keeping the observed seconds apart; learned_statistics gives each kind of search its '
              'trend, curve and ledger estimate'),
             ('tools/bvbrc_job_child.py',
              'learned, job_curve and ledger_estimate: the fitted curve, else the median, else '
              'FIRST_JOB_SECONDS, with its basis; timing: seconds past the prediction as facts; job_notice, '
              'COMMON_FINDING and common_finding: the estimate, its basis, the seconds past it and the wait '
              "notice that go up, the seconds still expected taken from the model's revised figure when a "
              'status request gave one; held_jobs: the parent reads the estimate from the launch record'),
             ('jobs/duration_trend.py',
              'the count, the 10th/50th/90th band and the latest durations of a kind, newest first, so a '
              'service that has become slower shows before the median moves; open and failed jobs are '
              'counted beside and enter no figure'),
             ('jobs/duration_curve.py',
              'measured_jobs keeps only finished jobs with a duration; age_weight fades old jobs; fitted '
              'refits the declared curve from the jobs, the scale alone until enough sizes are measured; '
              "predicted gives the seconds for this job's size"),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/task.py',
              'decide shows learned_durations for every kind and, once launched, timing; INSTRUCTIONS: state '
              "the ledger's seconds and basis as given, there is no deadline and no cancel, and the monitor "
              "carries the model's revised remaining seconds"),
             ('episodes/gene_annotation/sequence_homology_evidence/bvbrc_metacats/task.py',
              'the decision shows the planned size of the job, and learned is asked at that size; the wait '
              "of a status request is set by code to the service's spacing"),
             ('episodes/gene_annotation/sequence_homology_evidence/bvbrc_metacats/messages/final_to_parent.py',
              'what goes up of time is a few controlled numbers of COMMON_FINDING beside the planned size, '
              'never the ledger'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/internal_summary.py',
              "bvbrc_searches, bvbrc_msa_jobs and bvbrc_metacats_jobs read each job's estimate from its "
              "launch record; action_yields and service_outages come from the forecast controller's state"),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'bvbrc_searches_view: seconds since launch and still expected, facts never a deadline; '
              'resume_action: a parked job is due once its estimated seconds have passed, and the Episode '
              'does not stop while one is parked; decide adds action_yields and service_outages'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'situations states the size of an alignment or a MetaCATS commission as size levels, which '
              'only the cost estimator reads; outcome_pending marks a parked commission so its seconds teach '
              'nothing'),
             ('episodes/gene_annotation/sequence_homology_evidence/yield_estimator.py',
              "expected_seconds: MUSCLE's cost formula with c fitted on measured alignments, the MetaCATS "
              'curve, else the plain estimator; UNAVAILABLE_HOURS prices a failed service as unavailable '
              'while its steps stay offered'),
             ('tools/bvbrc_metacats_search.py',
              'expected_job_seconds: the curve fitted on the jobs the controller hands in, read at the '
              "step's size"),
             ('tools/bvbrc_msa_alignment.py',
              'commission_size and planned_size: the sequences, residues and longest sequence of a planned '
              "alignment, the size the parent's MUSCLE formula reads; prepare records the same facts on the "
              "job's ledger row, and the child's own curve is on the residues"),
             ('yield_estimators/yield_control.py',
              "size_levels and situation_size; ForecastCost.job_kinds: the ledger kinds of a child's jobs "
              "whose measured durations a step's cost is read from; expected_seconds_from_history, the "
              'median of a kind; _continuation_cost and ForecastYieldController._rows: the threshold is '
              'expected seconds times exchange_rate, and the same rows are the stop and what the decider is '
              'shown; a pending unit gives its kind no seconds'),
             ('episodes/gene_annotation/feature_calling/yield_estimator.py',
              'the plain cost estimator with no job kinds: its searches are priced by the median of their '
              'kind, while its child estimates each launch by the curve'),
             ('episodes/gene_annotation/yield_estimator.py',
              "the root prices each head's commission by the plain cost estimator at its exchange rate"),
             ('records/sequence_homology_evidence_execution_memory.py',
              'record keeps one closed attempt with each phase marked finished or a lower bound; history '
              'returns rows weighted by age, work matched by profile and queue waits by machine'),
             ('jobs/sequence_homology_evidence_hpc_prediction.py',
              'fit: a regression of log(1 + seconds) with its uncertainty, a censored row moving it as a '
              'lower bound; predict: distributions per phase, resources, the chance of success and the '
              'support; compare: a launch priced by the chance each unit ends inside the allocation, setup '
              "integrated; update: a running job's forecast recomputed from the frozen one and the "
              "scheduler's telemetry, never a model's claims"),
             ('jobs/sequence_homology_evidence_hpc_resource_prediction.py',
              "pbs_resource_metrics: processor seconds and memory from the scheduler's accounting, a lower "
              'bound while the job runs; resource_summary: the chance memory fits the declared capacity, '
              'missing demand left unknown; the module says forecasts inform choices and install no runtime '
              'controls'),
             ('jobs/hpc_campaign.py',
              'validate_commission: the priors, the costs of waiting and node-hours and the cases set aside '
              "are the caller's, and a deadline or a runtime cap of a job or a unit is refused as "
              "configuration; telemetry: what update reads, taken from the scheduler's own fields"),
             ('jobs/hpc_monitoring.py',
              'choose_schedule: when to look again, priced from the chance the phase ends by then against '
              'the cost of waiting; scheduling earns no credit'),
             ('yield_estimators/stop_rules.py',
              'spans: where no time model is built, each go counts for its own measured seconds against the '
              'median go'),
             ('episodes/answer_question/yield_estimator.py',
              "a ready stop over credit with no time model of its own: time enters only as each go's "
              'measured seconds')),
 'leads_to': [('jobs/lessons/duration_curve/fitted/an_expected_duration_learned_from_the_jobs_measured_before.py',
               "The curve on a job's size in full, and when a median or a straight line is enough instead."),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/durations_learned_by_kind_and_waits_set_by_the_model.py',
               "The child's estimate step by step: the ledger's figure and its basis, the row written at "
               'launch, its resolution, and the wait the model sets before a status request.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/long_jobs_launched_parked_and_always_finished.py',
               "What the parent does while a parked job runs: it does not stop, and the job's resume is the "
               'only step offered once its estimated seconds have passed.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/stop_when_no_step_is_worth_its_seconds.py',
               'The forecast stop the expected seconds are priced in, with what each of its settings '
               'trades.'),
              ('episodes/lessons/gene_annotation/showing_the_decider_the_forecast_when_its_choice_commits_much.py',
               'When the deciding model is shown the forecast rows, and how they are worded so that they '
               'decide nothing.'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/predict/a_job_is_forecast_before_launch_priced_then_conditioned_as_it_runs.py',
               "The full model's path, from measured attempts to a priced launch whose forecast is "
               'conditioned as the job runs.'),
              ('yield_estimators/lessons/stop_rules/spans/a_go_counts_for_its_real_time.py',
               'The case with no time model: how a ready stop rule counts a go, by its real time only when '
               'the task names a time limit and otherwise as one go.'),
              ('episodes/lessons/gene_annotation/build_each_part_for_the_decision_it_serves.py',
               'Step 5 of it, the care set by what a mistake costs: why the full model counts jobs still '
               'running as lower bounds while the curve learns from finished jobs alone.')]}
