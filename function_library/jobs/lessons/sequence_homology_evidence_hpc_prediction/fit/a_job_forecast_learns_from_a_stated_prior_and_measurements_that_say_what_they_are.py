LESSON = {'topic': "A forecast of a batch job's time and resources that answers from the first call, because the "
          'caller states its prior in full, is moved by every measured job, learns only from measurements '
          'that say what they are and counts one physical job once, and hands back with each forecast how '
          'much it rests on',
 'use_when': 'building an estimate of how long a queued job will wait, set up, run and return, and how much '
             'processor time and memory it will use, that must work before any job has been measured, '
             'improve with each one, accept rows with fields missing, let old rows fade, learn from failed '
             'and unfinished jobs without taking them for finished ones, and tell the decider whether it '
             'rests on measured cases or on the prior alone',
 'files': ('yield_estimator.py', 'task.py', 'messages/internal_summary.py'),
 'says': 'The point. Each metric (queue, setup, work, return, and cpu_seconds and memory_bytes when the '
         "caller gives resource priors) is a Bayesian linear regression of log(1 + value) on the job's "
         'features, keeping both the measurement noise and the uncertainty of its coefficients, so a '
         'forecast has two spreads and the second shrinks as measured jobs arrive. It starts from a prior '
         'the caller writes in full and is moved by each measured job; what it learns from must say what it '
         'is; and every forecast says what it rests on. Nothing here launches, decides or awards credit: the '
         "module's own words are that the caller supplies the priors and the value of the work.\n"
         'The prior (`prior_model`). For each phase the caller states a median in seconds (zero or more), a '
         'log_sigma and a coefficient_variance (both above zero); for a resource the same with an explicit '
         'unit, which must be the unit that resource is measured in; and two positive Beta parameters for '
         'the chance of a useful result. A missing or invalid prior is refused and no default is supplied, '
         "so a prior is visibly the caller's. The intercept starts at log(1 + median) and every other "
         'coefficient at zero, so a feature has no effect until measured jobs give it one. The prior '
         "forecast's spread is log_sigma squared plus coefficient_variance times (1 + the sum of the squares "
         "of the row's feature operands): give each feature a centre and scale that put a typical job near "
         "zero, and with no measured job the forecast is the caller's median with the caller's spread. A "
         'feature left far from its centre widens the prior forecast, and because log(1 + seconds) is cut at '
         "zero seconds a wide forecast's median sits above the stated one (the lines below give 600 seconds "
         'for a centred feature; the same prior with the feature left uncentred gives about 1670).\n'
         "The features (`vector`). Each has a name, a transform ('identity', or 'log1p' to bring sizes and "
         'counts to one scale), a positive scale and an optional centre. The row is a constant, then for '
         'each feature its value and a flag that it was missing: a missing value enters as zero with its '
         'flag set, never a guessed value, so a row that lacks a field still teaches the rest and the model '
         "learns what absence goes with. A value present but not a finite number is refused. A feature's "
         'name must mean the same in the history and in later requests.\n'
         'Learning (`fit`). Rows are taken in order of observed_at and id; each row updates every metric it '
         'measured and no other; a metric the model has no prior for is checked and passed over (a '
         "timing-only model makes no resource forecast). A row's weight, between 0 and 1, and a weight a "
         'single metric may carry of its own, enter as extra noise, noise times (1/weight - 1), so an aged '
         "measurement counts fractionally: the shared record's `history` gives each metric a weight that "
         'halves with its age, queue waits on a shorter half-life than work. A measurement marked censored '
         'is a lower bound and updates by the moments of a truncated normal, so a job still waiting after a '
         'long time raises the forecast without being given an end. The weighted successes and failures and '
         "each feature's measured range are kept. A row with no provenance, a repeated id, a weight outside "
         '0 to 1 or an unknown metric is refused rather than skipped, so a bad row is heard of.\n'
         'Measurements that say what they are (the resource file beside it). `measured_value` is the one '
         'check a measurement passes wherever it is used, when it is kept (`record` of the execution '
         'memory), when a commission is checked (`validate_commission`), when the model trains (`fit`) and '
         'when it is scored (`quality`): a resource must carry exactly its unit (`RESOURCE_UNITS`: '
         "cpu_seconds in 'cpu_seconds', memory_bytes in 'bytes'), a duration its seconds, and the number "
         'must be finite and not negative (a bool is not a number here); a figure in another unit is '
         "refused, never converted or trained on. `pbs_resource_metrics` reads the scheduler's own "
         'accounting (resources_used cput and mem) into such measurements: each with its value, unit, '
         '`censored` true unless the job is completed or failed (what a running job has used so far is a '
         "lower bound on what it will use), the time observed (the scheduler's end time for a finished job, "
         "else the time of the look), the scope 'pbs_job_accounting' and the field it came from. A figure "
         'the scheduler did not report, or that could not be read, is left out, never set to zero. The file '
         "says what these numbers are not: not allocated core counts, not a process's peak, not GPU use. No "
         'file of the library calls `pbs_resource_metrics` yet; its measurements have the shape `record` '
         'keeps.\n'
         "One physical job, one case. `physical_attempt_key` finds the scheduler's job identifier among a "
         "row's provenance (a number, '.aurora-pbs-' and a host name) and `fit` refuses a second row with "
         'the same key; two different identifiers in one row are refused, since a row is one job. The '
         "caller's own record of a job and the shared record's row of it (id 'shared:' plus the attempt) "
         'carry different ids, so without this key one measurement would train the model twice and make it '
         'surer than its evidence. The shared record itself writes an attempt once, at its close and not at '
         'each look, and refuses a different content under the same attempt. A row with no such identifier '
         "is kept unique by its id alone; the pattern names one scheduler's identifiers, and a design for "
         'another machine writes its own.\n'
         'What a forecast carries (`predict`). The distribution of each phase and resource, the chance of a '
         'useful result, (alpha + successes) / (alpha + beta + successes + failures) with the weighted '
         'counts, a copy of the features asked about, the digest of the model that made it (model_sha256, so '
         'a later score names exactly this model), and `support`: the number of training rows, the count for '
         'each metric, `prior_only` when there is none, and `extrapolated_features`, those of this request '
         'outside the range measured. A forecast with no measured job is still a forecast and says it is the '
         "prior; `compare` and the monitor's schedule pass the support on beside their values, so the "
         'decider sees a number and how much it rests on.\n'
         'Circumstance. Build this much model where a launch commits a large amount of time or resources on '
         'a queued machine that the work may not fit; where a step is short, or priced well enough by its '
         'size, a median of earlier jobs or a fitted curve on the size is enough (see where this leads). The '
         'two kinds of evidence keep the same code: the evolutionary-history copy and the sequence-homology '
         'copy differ only in where they import from (the evolutionary-history resource file reads memory '
         "and time text through hpc_campaign's `memory_bytes` and `timestamp`, the sequence-homology one "
         'through readers/hpc_resource_fields, which hold the same code), so there is no variation to choose '
         'between.\n'
         'Fixed numbers. At most 24 features (and at least one) and 2000 rows: they bound a calculation the '
         "module calls small and serial, match the 2000 rows the shared record's `history` and the "
         'commission allow, and leave the caller to choose which rows and features, so no decision of an '
         "Episode turns on them. A forecast's variance is floored at 1e-9 so a distribution is always valid; "
         'a numerical guard.',
 'with': ('prior_model', 'vector', 'predict'),
 'shows': 'from function_library.jobs.sequence_homology_evidence_hpc_prediction import fit, predict, '
          'summary\n'
          "prior = {'median_seconds': 600.0, 'log_sigma': 1.0, 'coefficient_variance': 1.0}\n"
          "specification = {'features': [{'name': 'residues', 'transform': 'log1p', 'center': 5.7, 'scale': "
          '1.0}],\n'
          "                 'priors': {phase: dict(prior) for phase in ('queue', 'setup', 'work', "
          "'return')},\n"
          "                 'resource_priors': {'memory_bytes': {'median': 2e9, 'unit': 'bytes', "
          "'log_sigma': 1.0, 'coefficient_variance': 1.0}},\n"
          "                 'success_prior': (1, 1)}\n"
          "first = predict(fit(specification, []), {'residues': 300})\n"
          "print(first['support']['prior_only'], round(summary(first['times']['work'])['p50_seconds']))\n"
          'rows = [\n'
          "    {'id': 'a', 'observed_at': 1.0, 'provenance': ['123.aurora-pbs-x'], 'features': {'residues': "
          '300},\n'
          "     'metrics': {'work': {'seconds': 3000.0, 'censored': False}, 'memory_bytes': {'value': 4e9, "
          "'unit': 'bytes', 'censored': False}}, 'success': True},\n"
          "    {'id': 'b', 'observed_at': 2.0, 'provenance': ['124.aurora-pbs-x'], 'features': {'residues': "
          '400},\n'
          "     'metrics': {'work': {'seconds': 5000.0, 'censored': True}}, 'success': None, 'weight': "
          '0.5},\n'
          ']\n'
          "forecast = predict(fit(specification, rows), {'residues': 900})\n"
          "print(forecast['support'], round(summary(forecast['times']['work'])['p50_seconds']), "
          "round(forecast['success_probability'], 3))\n"
          "for refused in ({**rows[1], 'id': 'shared:b'}, {**rows[0], 'id': 'd', 'provenance': ['note'], "
          "'metrics': {'memory_bytes': {'value': 4.0, 'unit': 'gb', 'censored': False}}}):\n"
          '    try:\n'
          '        fit(specification, [rows[1], refused])\n'
          '    except ValueError as error:\n'
          '        print(error)\n',
 'runs': 'python',
 'seen_in': (('jobs/sequence_homology_evidence_hpc_prediction.py',
              '`prior_model`, `vector`, `fit` and `predict`: the prior written in full, the missing flags, '
              'the weight as extra noise, the truncated-normal update of a lower bound, and the support '
              'block'),
             ('jobs/evolutionary_history_evidence_hpc_prediction.py',
              'the same code; this is the copy hpc_campaign and hpc_monitoring import'),
             ('jobs/sequence_homology_evidence_hpc_resource_prediction.py',
              '`RESOURCE_UNITS`, `measured_value`, `pbs_resource_metrics` and `physical_attempt_key`: a '
              'measurement with its unit, scope, source and lower-bound mark, and one physical job as one '
              "case; `forecast_metric` finds a metric's distribution under 'resources' or 'times' of a "
              'forecast, so `quality` scores phases and resources by the same names `fit` trains on'),
             ('jobs/evolutionary_history_evidence_hpc_resource_prediction.py',
              "the same code; `pbs_resource_metrics` reads the scheduler's text through hpc_campaign's "
              '`memory_bytes` and `timestamp` instead of readers/hpc_resource_fields'),
             ('records/sequence_homology_evidence_execution_memory.py',
              '`record` checks each measurement with `measured_value` and keeps an attempt once; `history` '
              "returns rows with ids 'shared:' plus the attempt and a weight for each metric that halves "
              'with age'),
             ('records/evolutionary_history_evidence_execution_memory.py',
              'the same `record` and `history`, checking with the evolutionary-history resource file'),
             ('jobs/hpc_campaign.py',
              "`validate_commission` calls `prior_model` on the commission's model and `measured_value` on "
              'every row of its history, and allows at most 2000 rows'),
             ('readers/hpc_resource_fields.py',
              "`memory_bytes` and `timestamp`: the scheduler's text read into bytes and times, nothing for "
              'what cannot be read')),
 'leads_to': (('jobs/lessons/sequence_homology_evidence_hpc_prediction/predict/a_job_is_forecast_before_launch_priced_then_conditioned_as_it_runs.py',
               'the whole path this model is one step of, from the attempts kept when a job closes to a '
               'launch priced, conditioned and scored'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/compare/a_launch_is_priced_and_the_frozen_forecast_conditioned_as_the_job_runs.py',
               'what the forecast is for once made: pricing a launch, and being conditioned on what the '
               'running job shows'),
              ('records/lessons/sequence_homology_evidence_execution_memory/ExecutionMemory/a_forecast_reads_back_only_attempts_of_the_same_profile_weighted_by_age_and_a_reading_of_a_resource_is_fresh_stale_or_unknown.py',
               'where the weighted rows this model learns from come from, and what makes two attempts '
               'comparable enough to pool'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/quality/the_goodness_of_a_forecast_is_its_mean_proper_score_on_cases_set_aside.py',
               'how the learned model is judged on measured cases kept out of training'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/time_and_resources_decided_on_a_fitted_model_never_a_guess.py',
               'how much model a commitment needs: where a median of earlier jobs or a curve on the size is '
               'enough instead of this one'))}
