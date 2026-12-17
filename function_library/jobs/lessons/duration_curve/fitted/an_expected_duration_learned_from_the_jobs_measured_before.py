LESSON = {'topic': 'How long a kind of job takes, learned by code from the jobs measured before: a curve on a ledger '
          'that fades old jobs, or an exact class in a shared history that never pools unlike runs',
 'use_when': 'an Episode launches, waits for or prices slow jobs (a job at a remote service, a search, an '
             'alignment, a statistical report, a local program) and must be shown how long this one is '
             'likely to take before it commits time to it; choosing whether earlier jobs are pooled across '
             'sizes by a fitted curve or kept apart by an exact description of the run; deciding what counts '
             'as a measured duration and what the deciding model is shown of the record',
 'files': ('task.py', 'yield_estimator.py'),
 'with': ('age_weight', 'measured_jobs', 'predicted'),
 'says': 'The point. An expected duration is never a figure a model makes up: code learns it from earlier '
         'jobs of the same kind and hands the Episode a few numbers. Only a job that finished with its own '
         "measured duration is evidence, and when nothing is measured the answer is None or 'unavailable', "
         'never 0. The library builds this twice, and the two differ in three adjustments: how earlier runs '
         'are pooled, how the estimate follows a service or program that changes, and what the Episode is '
         'shown.\n'
         '\n'
         'What both builds share.\n'
         "- What is evidence. measured_jobs and duration_trend take a row only when its job ended 'finished' "
         'and holds duration_seconds; a job that failed or is still open is counted beside them '
         "(duration_trend's 'not_finished' and 'open') and enters no figure, and a finished row without a "
         "duration is counted nowhere. In the shared history a run's duration says what it is (complete, "
         'lower_bound, unmeasured); the snapshot averages complete durations only and counts the others '
         'apart, and the monitoring credit of native_timing_information pays for complete durations only. A '
         'cut-short or unmeasured time therefore never passes for a fast finished job. Leave the open jobs '
         'out like this where jobs end within minutes inside the run: the record fills quickly, few jobs are '
         'open at any time, and too short an estimate costs only one more look at the job. Where jobs run '
         'for hours on a queued machine and the estimate commits an allocation, count each job still waiting '
         'or running as lasting at least as long as it has so far (the regression of '
         'jobs/sequence_homology_evidence_hpc_prediction.py does): there the open jobs are the long ones, '
         'leaving them out learns only from the quick ones, and too short an estimate gets the job killed at '
         'the end of its allocation and the allocation wasted.\n'
         "- Unknown stays unknown. duration_trend's three figures are None with no measured job; fitted "
         "gives None when the jobs make no curve; capture_execution_scopes returns status 'unavailable' "
         "(code 'history_unavailable', no snapshots) when the history file is missing or cannot be opened, "
         "and 'invalid_statistics' when it holds what cannot be read. A missing history is information for "
         'the Episode, never a zero duration, a gate, or a reason to stop its selected work, and no history '
         'is created at a missing path. A CPU count that is not known stays null.\n'
         '- The caller chooses the evidence, not the Episode. duration_curve and duration_trend read no '
         "file: the caller hands in the ledger's rows of one kind (and the table's forgetting policy). "
         'ExecutionExpectations is plain data the caller sets before the run, naming for each type of '
         'Episode the classes whose snapshots it is given, from one shared history; it holds the classes in '
         'a read-only mapping and the selector as its own copy of plain data, so no Episode instruction, '
         'callback or writer crosses into the binding. OrdinaryExecutionStatistics is likewise made by the '
         'caller, with the resource name, the history path and the recovery directory.\n'
         '- What the decision used is kept with it. On the ledger the estimate is kept with the launch '
         '(predicted_seconds, with its basis), so a later look at the job says how many seconds past its '
         'prediction it is; in the shared history the snapshot, with its reference, is journaled with the '
         'decision, and later runs make new snapshots while the earlier ones stay as they were. Either way '
         'the estimate is information and never a deadline: no job is stopped by it.\n'
         '\n'
         'Build 1: a job at a service, learned from the estimate ledger (duration_curve, duration_trend). '
         "Every row records, before the job runs, its size facts under expected['job'] and, once it ends, "
         'actual.outcome and actual.duration_seconds. Pooling: all rows of one ledger kind (in the job tools '
         "the service and the application's settings) whatever their size, with size carried by a curve, "
         'seconds = constant + scale * product of size[key] ** power[key]. The tool declares the starting '
         "curve, {'constant', 'powers'}, keyed by the size facts its rows record (ten seconds plus a scale "
         "times the query's length for a search, times the residues for an alignment, times groups cubed "
         "times columns for a report; the scale is always fitted). measured_jobs turns rows into {'size', "
         "'seconds', 'weight'} (sizes are the int and float facts only), fitted makes the curve, predicted "
         "gives its seconds for this job's size. fitted keeps the declared shape until the rows hold at "
         'least as many distinct size combinations as there are numbers to fit (the constant, the scale and '
         'one power per key: three for one key, four for groups and columns): before that it fits only the '
         'scale, the weighted median over the rows above the constant of (seconds - constant) / product; '
         'after, all of them by weighted least squares on the logarithm of the seconds, from the declared '
         "values, the constant kept at or above 0 and each residual weighted by the square root of the row's "
         'weight. So many jobs of one size never set the powers, and once the sizes can tell the powers '
         'apart the rows rule. A row lacking a key, or with a size or seconds not above 0, is left out; with '
         'too few sizes and no row above the constant there is no curve (None), and with enough sizes and '
         'none above it the starting scale is worked out as if the constant were 0 and the full fit goes '
         'on.\n'
         "Following a change: age_weight halves a row's weight every history_half_life_seconds and gives "
         'None past history_seconds (a row dated after now weighs 1), and measured_jobs drops a row its '
         'weight function gives None. Nothing is deleted; old small tests stop holding the estimate down and '
         "a service that has become slower shows in the curve. The fading is applied to the curve's rows: "
         "job_curve weights each by its age as of the decision's time, and when forget_old_rows is set the "
         "forecast controller's one load of the ledger is weighted by the same policy, in the ledger's own "
         'code rather than through age_weight. duration_trend weighs nothing and sums up the latest rows it '
         "is handed (the job tools read 500), so the structure search job's estimate, from its line or its "
         'median, weighs no row by age either.\n'
         "What the Episode is shown: duration_trend's few numbers, not the rows. 'measured' (how far to "
         "trust the figures), 'not_finished' and 'open' (more history than measured), the 10th, 50th and "
         '90th percentiles (how wide the durations spread, so one figure is not taken as exact), '
         "'latest_seconds' (the newest first; a slower service shows there before the median moves; rows "
         'must be handed latest first), and, given a size_field and at least fit_minimum measured jobs of '
         "two or more sizes, 'size_fit': a least-squares line seconds_at_zero + seconds_per_unit * size with "
         "its points, its 'predicted_seconds' for the size asked and 'typical_distance_seconds' (the median "
         'distance of the durations from the line; as large as their spread says the size explains little). '
         'The line is not held above 0, so a caller holds its figure to a range. The job tools then state '
         "the one estimate the Episode must commit (ledger_estimate): the curve's seconds when there is a "
         'curve, else the median of the measured jobs, else the first-job figure, each with its basis; the '
         'check refuses any other figure.\n'
         'Line or curve. The line suits one size field, a time about linear in it and a short ledger: two '
         'numbers and no shape to declare (the structure search job states its estimate from it). The curve '
         'is for a time that grows as a power of a size or of several sizes, where a median prices a '
         'ten-second job like an hour-long one and the line is wrong; the tools that declare a curve call '
         'duration_trend without a size field and drop its size_fit.\n'
         'Pricing a step before it is taken. predicted is also the cost side of a forecast, kept apart from '
         "what the step may earn: the sequence homology Episode's cost estimator prices a report whose "
         "situation states its size by the report tool's fitted curve (expected_job_seconds), an alignment "
         "whose situation states its size by its own formula c * (n^2 * L + n * L^2) (n the plan's "
         'sequences, L the longest) with c fitted through zero on the measured jobs, each plus the time the '
         'deciding takes, and every other step, a step that states no size, and a report whose jobs make no '
         "curve by the plain estimate from history. The alignment's formula has no such fallback: measured "
         'jobs that do not record sequences and longest, or no measured job at all, are an error.\n'
         '\n'
         'Build 2: a local program, learned from a shared history across sessions (ordinary_execution, '
         'execution_expectations, over calculations/run_statistics). Pooling: two runs share statistics only '
         'when their ExecutionClass is the same, built before the run from what decides its cost: phase, '
         'backend, the configured resource name, a digest of the implementation (for an alignment the '
         'biopython and python versions, the native lifecycle version and a hash of the compiled aligner), a '
         "digest of the parameters, the memory and scratch limits, and the sizes (the two sequences' "
         "lengths; the input file's bytes). The parameters are bound with the same signature and defaults "
         'the native operation runs with, so no second set of settings can drift from the real one. Private '
         'inputs never cross: no sequence content or gene label, and for a spreadsheet only technical '
         'features (operation, input bytes, offset, limit, header row, the byte length of the sheet key, and '
         'for a row filter its column, match mode, case flag and the byte length of its value), never a '
         "filter's value, a source identity, a sheet name or any contents. The resource name is the caller's "
         'configured name and nothing here discovers the hardware, so runs on two different machines pool '
         'unless the caller names them apart.\n'
         'Following a change: nothing fades. A new program version, parameter or limit is another class, so '
         'a changed run never pools with older ones. The price is that a new size has no history until a run '
         'of it has finished: nothing is carried across sizes.\n'
         'Before an expectation is captured, recover_pending_statistics finishes the timing exports left '
         'pending (a receipt *.measurement.json not marked recorded in its *.export.json) through the same '
         'exporter the exit hook uses, and its summary (scan_state; pending, recorded, unavailable, invalid; '
         "failures by reason) goes back with the estimate as 'statistics_recovery'. The receipt is kept "
         'before the write to the history is tried, so an export that found the history missing, locked or '
         'invalid is finished later and its measurement is not lost; a failure to publish statistics is a '
         "separate disposition of its own and leaves the job's results, reports and credit as they were.\n"
         'What the Episode is shown: capture_execution_scopes freezes, for each class asked, the snapshot '
         "{'ref', 'data'} of what that exact class took, grouped by condition and outcome, with counts of "
         'complete, lower-bound and unmeasured attempts: descriptive figures, not a forecast of remaining '
         'time. ExecutionExpectations binds which classes each type of Episode gets: fixed classes; for a '
         'type named in planning_roles, classes of work it is only considering, before any job exists (any '
         "other type handed some raises); and for the roles of a job's life (job_launch, job_monitor, "
         "job_results) the class derived from the job's recorded assignment in the caller-bound job "
         "registry, reusing the class recorded with the job; when the registry's resources changed, the "
         'assignment does not match the job, or the history recorded with the job is another, capture '
         "returns 'unavailable' with code 'assigned_execution_class_unavailable'. Its history path must be "
         "the statistics' history path, so there is one shared history; as_record and from_record turn the "
         "binding into a plain record and back. In the example the sequence tools' estimate of a native call "
         'builds its class, runs the recovery, captures the class and returns both with the estimate.\n'
         '\n'
         'Which build, when. Take the ledger and a curve for jobs whose size varies widely and rarely '
         'repeats, at a service that can change under you: it prices a size never measured and forgets '
         'slowly, but needs a declared starting shape. Take the line when one size explains the time about '
         'linearly. Take the exact class and the shared history for runs that repeat at the same sizes and '
         'settings, whose inputs are private, whose measurements come from the infrastructure that saw the '
         'physical run, and whose decision must be replayable with what it was shown. Show any of it where '
         "the decider's choice commits a large amount of time or resources that it must decide to deploy or "
         'save; where no decision turns on how long something takes, it need not be shown.\n'
         '\n'
         "Fixed numbers. The half-life and the horizon are the ledger's forgetting policy, a setting the "
         'caller hands in and tunes per case: short follows a change quickly on fewer jobs, long is steadier '
         'and slower to notice. latest=5 and fit_minimum=5 are settings of the call (more of the recent past '
         'shown; a line sooner from fewer, noisier jobs); the 10th, 50th and 90th percentiles are what the '
         'band means. The count of distinct sizes before the powers move is the number of fitted values, not '
         "a choice; the fit's bounds (the scale's logarithm within -50 to 50, each power within -10 to 10) "
         "lie far outside any real job and only keep the arithmetic finite. Each tool's declared constant "
         'and powers are its own starting setting, replaced by the rows. In the job tools the first-job '
         'figure (120 s; 10 s by default in the structure search job) is the one number not learned, filling '
         'only the case of no measured job; the rounding to 0.1 s and the range of 1 to 604800 s make the '
         'figure shown the figure checked; 500 ledger rows are read. The exact class has none: its lists and '
         "the resource name's form are validity requirements. No decision of an Episode turns on any of "
         'these, since the estimate is shown as information and stops no job.\n'
         'What raises. predicted raises a KeyError when the size lacks a key of the curve; '
         'capture_execution_scopes raises for a scope that is not an ExecutionClass, a repeated class or an '
         'assigned class not among the scopes; ExecutionExpectations refuses a type name that is not an '
         'identifier, an empty or repeated class list, and a binding with neither fixed classes nor a '
         'homology selector; spreadsheet_class refuses selection arguments for an inventory and any '
         "operation but 'sheets' and 'rows'.",
 'shows': 'from function_library.jobs.duration_trend import duration_trend\n'
          'from function_library.jobs.execution_expectations import capture_execution_scopes\n'
          '\n'
          "rows = [{'expected': {'job': {'query_length': n}},\n"
          "         'actual': {'outcome': 'finished', 'duration_seconds': 10.0 + 0.5 * n}} for n in (600, "
          '500, 400, 300, 200, 100)]\n'
          "rows.append({'expected': {'job': {'query_length': 700}}, 'actual': {'outcome': 'failed'}})\n"
          "rows.append({'expected': {'job': {'query_length': 800}}, 'actual': None})\n"
          "trend = duration_trend(rows, size_field='query_length', size=1000)\n"
          "assert (trend['measured'], trend['not_finished'], trend['open']) == (6, 1, 1)\n"
          "assert trend['latest_seconds'][0] == 310.0\n"
          "assert round(trend['size_fit']['predicted_seconds'], 6) == 510.0\n"
          'nothing = duration_trend(rows[6:])\n'
          "assert nothing['typical_seconds'] is None and nothing['latest_seconds'] == [] and "
          "nothing['size_fit'] is None\n"
          "captured = capture_execution_scopes('/nonexistent/history.sqlite', [])\n"
          "assert captured['status'] == 'unavailable' and captured['code'] == 'history_unavailable'",
 'runs': 'python',
 'seen_in': [('jobs/duration_curve.py',
              "age_weight, measured_jobs, fitted, predicted: the curve the ledger's measured jobs make from "
              'the shape a tool declares, with old rows fading; reads no file'),
             ('jobs/duration_trend.py',
              'the few numbers an Episode is shown of a ledger kind, and the straight line on one size; '
              'counts failed and open jobs beside the measured ones, weighs no row by age'),
             ('jobs/ordinary_execution.py',
              'OrdinaryExecutionStatistics: alignment_class and spreadsheet_class, the exact class of a '
              'local call and what never crosses into it; recover_pending_statistics before a new '
              'expectation'),
             ('jobs/execution_expectations.py',
              "capture_execution_scopes freezes one snapshot per class, 'unavailable' when there is no "
              "history; ExecutionExpectations, the caller's binding of classes to types of Episode"),
             ('jobs/native_timing_information.py',
              'the same rule of evidence on the receiving side: only a complete duration is credited'),
             ('tools/bvbrc_job_child.py',
              "job_curve weights rows by age as of the decision's time and fits; learned drops size_fit; "
              'ledger_estimate states the one figure the Episode must commit, with its basis, and keeps it '
              'with the launch'),
             ('tools/bvbrc_blast_search.py',
              "DURATION_CURVE on the query's length, one curve per program and database"),
             ('tools/bvbrc_msa_alignment.py',
              'DURATION_CURVE on the residues to align; expected_job_seconds, which the sequence homology '
              "Episode's cost estimator does not call for an alignment"),
             ('tools/bvbrc_metacats_search.py',
              'DURATION_CURVE on groups cubed times columns: two keys, four distinct sizes before all is '
              'fitted; expected_job_seconds'),
             ('tools/structure_search_child.py',
              "the line variant: ledger_estimate uses size_fit's predicted_seconds, else the median, else "
              "the binding's first-job figure"),
             ('episodes/gene_annotation/sequence_homology_evidence/yield_estimator.py',
              "expected_seconds: the curve as the cost side of a forecast, and the alignment's own fitted "
              'formula'),
             ('yield_estimators/yield_control.py',
              "the cost estimator's contract and forget_old_rows: when set, the ledger load the controller "
              'hands in is weighted by the same forgetting policy'),
             ('tools/sequence_homology_evidence_tools.py',
              '_estimate_native: build the class, recover pending exports, capture, return both with the '
              'estimate'),
             ('calculations/run_statistics.py',
              'ExecutionClass, RunHistory.capture and ExpectationReader: the shared history build 2 reads'),
             ('records/sequence_homology_evidence_execution_recording.py',
              'recover_native_measurement, the exporter the recovery finishes pending exports with')],
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/time_and_resources_decided_on_a_fitted_model_never_a_guess.py',
               'how much model a commitment of time needs, from a median to a curve to a regression, and how '
               'the forecast reaches the choice and the stop'),
              ('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               'the whole path of a slow job, in which this estimate is made before the launch and resolved '
               "by the job's measured duration"),
              ('tools/lessons/bvbrc_job_child/ledger_estimate/ledger_estimate.py',
               'the one figure the deciding model is shown and must state, and the check that holds it to '
               'that figure'),
              ('yield_estimators/lessons/yield_control/expected_seconds_from_history/pricing_a_step_by_its_expected_seconds.py',
               'the plain cost estimator a forecast stop uses when a step states no size or its jobs make no '
               'curve'),
              ('calculations/lessons/run_statistics/RunHistory/a_shared_history_of_how_long_runs_take_written_by_infrastructure_and_read_as_frozen_snapshots.py',
               "the shared history the second build reads: who writes it, who reports the resource's "
               'condition, and how a snapshot is frozen at the decision'),
              ('episodes/lessons/gene_annotation/build_each_part_for_the_decision_it_serves.py',
               'step 5 of it, the care set by what a mistake costs: whether jobs still running are left out '
               'of the estimate or counted as lasting at least this long'))}
