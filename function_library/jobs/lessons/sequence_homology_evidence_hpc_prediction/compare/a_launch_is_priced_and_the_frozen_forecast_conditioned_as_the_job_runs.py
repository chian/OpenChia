LESSON = {'topic': 'A launch on a queued machine is priced before it happens, as the credit each piece of work can '
          'earn times the chance it ends inside the allocation and fits its memory, less the cost of waiting '
          'and of the nodes; once the job is queued or running the frozen forecast is conditioned on what is '
          'seen and priced again by the same function',
 'use_when': 'choosing whether to deploy or save a large commitment of time or resources (a batch allocation '
             'that waits in a queue, sets up, runs several pieces of work in sequence and returns), choosing '
             'among candidate launches, and keeping that valuation current while the job waits or runs, from '
             'what the scheduler and the job itself report',
 'files': ('task.py', 'credit.py', 'yield_estimator.py'),
 'says': 'The point. `compare(candidate, forecast, obligations, preferences, already_credited)` gives, for '
         'one candidate, the expected credit of the work, the median elapsed seconds, the node-hours '
         'requested, a net expected value, and for each piece of work still to run its chance of completing '
         'and its expected credit. `update(forecast, telemetry, refreshed_queue)` conditions a frozen '
         'forecast on what has been seen of the job, and the conditioned forecast goes back into `compare`, '
         'so each look prices only what remains. Nothing is launched, stopped or credited by either; the '
         'caller states what each obligation is worth and the two prices, and the deciding Episode chooses.\n'
         'Pricing. Pieces of work run in sequence, so piece k is done when its share of the effort still to '
         'do is done: the efforts of the pieces up to and including k over the effort of the pieces not yet '
         "complete (the efforts are the caller's estimates). Its chance is the chance the work forecast ends "
         'that fraction of the work inside the budget after setup, times the forecast chance of a useful '
         'result, times the chance its memory fits the capacity the candidate declares when both are known. '
         'The budget is the requested wall time, shortened to the allocation time left when the telemetry '
         'says it. Setup is integrated, not taken at its median: 64 midpoint samples of the setup durations '
         'that fit the budget, the rest of the probability counting as zero, so a broad prior whose median '
         "exceeds the walltime does not make success impossible. A piece earns its obligation's credit once: "
         'nothing when the obligation is in `already_credited` (the monitor passes the obligations its '
         'ledger has already paid) or an earlier piece of the candidate has it. Net value = expected credit '
         '- elapsed_cost_per_second x median elapsed (queue, setup, return and work, each once) - '
         'node_hour_cost x nodes x requested wall hours: the allocation requested is what is paid, used or '
         'not. The two prices are an exchange rate between credit and time or nodes, a setting tuned for the '
         'case by what it is willing to spend or wait; command count and node occupancy never turn into '
         'reward. The result says its method and that the time phases and success are treated as independent '
         'though they may be correlated, to be validated against later measurements.\n'
         'Demand against declared capacity (`resource_summary`, the resource file beside it). From the '
         "forecast's resource distributions it gives the 10th, 50th and 90th percentile of the total demand "
         '(what was already used plus the quantile of what remains) with each unit, the chance memory fits '
         '(the remaining memory within the declared capacity less what is in use; None when either is '
         'missing), and average busy cores as median cpu seconds over median work seconds. It reads capacity '
         'only from what the candidate declares and never looks at the machine; requested nodes, declared '
         'capacity and the thread count the candidate states among its features are reported as they are and '
         'never taken for measured use. The result labels itself: scheduler accounting demand, a cores '
         'figure that is a ratio of medians and not peak concurrency, a missing figure unknown, an '
         'allocation not a measured utilisation. `compare` multiplies the memory-fit chance into each '
         "piece's chance and returns the whole summary.\n"
         'Conditioning (`update`). It returns a changed copy and is given the frozen forecast each time, '
         'never its own earlier output, so the same job seen twice does not shrink the uncertainty twice. '
         "The telemetry comes from the scheduler's or the job's own observation (hpc_campaign `telemetry`, "
         "with progress the job writes added by `incorporate_progress`), never from a model's claim. Queued: "
         'the queue forecast (or a refreshed one the caller passes when queue pressure was read again) is '
         'conditioned on the seconds already waited. Running, complete or failed: queue and setup are set to '
         'None and work is conditioned on the seconds worked. cpu and memory used so far are lower bounds on '
         'their distributions. Running with a completed fraction between 0 and 1: the total that progress '
         'implies, elapsed / fraction (averaged in log seconds with the total a recent rate implies, when '
         'given), is blended with the frozen work forecast by weight prior_sigma^2 / (prior_sigma^2 + '
         'noise), and the spread shrinks to that of the blend. A completed or failed job has no work left, '
         'failure probability 0 or 1, and overrun 0 or None; before that the failure probability is one less '
         "the frozen forecast's chance of a useful result, which update does not move. It adds the chance of "
         'overrunning the allocation time left, the memory pressure (peak over limit) and `resource_alarm` '
         'at pressure 0.9 or more, which is evidence to reconsider and not a calibrated risk: nothing is '
         'stopped or changed by it.\n'
         'Priced again. Given the conditioned forecast, `compare` pays only return as overhead once the job '
         'runs (queue and setup are over), counts setup as certain, skips the pieces the telemetry lists as '
         'complete and takes each remaining fraction over the effort left, and prices memory fit from what '
         'is already in use; with no work forecast left every chance is 0. Its probabilities and the score '
         'the forecast later earns come from the same conditional distribution, so what a monitor reads and '
         'how the forecast is judged cannot disagree. The net value still charges the whole requested '
         "allocation; the monitor's `choose_schedule` reads only the expected credit from `compare` and "
         'prices each wait itself.\n'
         'Circumstance. A decider is given this pricing where its choice commits a large amount of time or '
         'resources that it must decide to deploy or save; a quick local step has nothing to price. A job is '
         'worth launching only when it is likely to be fruitful given what is known and what the machine can '
         'hold, and a good prediction and monitoring loop lets other work go on while the job waits.\n'
         'Fixed numbers. The 64 setup samples are a numerical integration. In `update` the noise of a '
         'progress-implied total is (0.25 + 1.5 x (1 - fraction)) squared, so early progress counts for '
         'less, multiplied by 1 + the age of the progress marker over the seconds worked (at least 1), so a '
         'marker written long ago gains no precision, and by 4 when the job changed phase; these set how '
         "fast the forecast follows the job's own progress over the prior and sit inside the calculation. "
         '0.9 is the level of memory pressure at which to look again; 1e-12 guards a division in the cores '
         "ratio. The efforts and the two prices are the caller's settings. None takes a choice from the "
         'Episode, which sees the values, the support and the alarm and chooses. The two kinds of evidence '
         'keep the same code (only import lines differ).',
 'with': ('update',),
 'shows': 'from function_library.jobs.sequence_homology_evidence_hpc_prediction import fit, predict, '
          'compare, update\n'
          "prior = {'median_seconds': 600.0, 'log_sigma': 0.5, 'coefficient_variance': 0.1}\n"
          "specification = {'features': [{'name': 'residues', 'transform': 'log1p', 'center': 5.7, 'scale': "
          '1.0}],\n'
          "                 'priors': {phase: dict(prior) for phase in ('queue', 'setup', 'work', "
          "'return')},\n"
          "                 'resource_priors': {'memory_bytes': {'median': 2e9, 'unit': 'bytes', "
          "'log_sigma': 0.5, 'coefficient_variance': 0.1}},\n"
          "                 'success_prior': (9, 1)}\n"
          "frozen = predict(fit(specification, []), {'residues': 300})\n"
          "candidate = {'id': 'c1', 'wall_seconds': 3600, 'nodes': 2, 'features': {}, 'resource_capacity': "
          "{'memory_bytes': 8e9},\n"
          "             'units': [{'unit_id': 'u1', 'obligation_id': 'o1', 'effort': 1.0}, {'unit_id': 'u2', "
          "'obligation_id': 'o2', 'effort': 3.0}]}\n"
          "obligations = {'o1': {'credit': 1.0}, 'o2': {'credit': 2.0}}\n"
          "preferences = {'elapsed_cost_per_second': 1e-5, 'node_hour_cost': 0.01}\n"
          'def show(priced):\n'
          "    print(round(priced['net_expected_value'], 3), [(u['unit_id'], "
          "round(u['completion_probability'], 3)) for u in priced['attainable_units']])\n"
          'show(compare(candidate, frozen, obligations, preferences))\n'
          "show(compare(candidate, frozen, obligations, preferences, already_credited=('o1',)))\n"
          "seen = {'state': 'running', 'work_elapsed_seconds': 2400.0, 'completed_fraction': 0.25, "
          "'completed_unit_ids': ['u1'],\n"
          "        'allocation_remaining_seconds': 1200.0, 'peak_memory_bytes': 7.5e9, 'memory_limit_bytes': "
          '8e9}\n'
          'now = update(frozen, seen)\n'
          "print(now['times']['queue'], round(now['overrun_probability'], 3), now['resource_alarm'])\n"
          'show(compare(candidate, now, obligations, preferences))\n',
 'runs': 'python',
 'seen_in': (('jobs/sequence_homology_evidence_hpc_prediction.py',
              '`compare` and `update`: the effort fractions, the setup integration, credit paid once, the '
              'net value; the frozen forecast conditioned by state and blended with progress'),
             ('jobs/evolutionary_history_evidence_hpc_prediction.py',
              'the same code; this is the copy hpc_monitoring calls'),
             ('jobs/sequence_homology_evidence_hpc_resource_prediction.py',
              '`resource_summary`: demand from the forecast against the capacity the candidate declares, '
              'each number labelled with what it is not'),
             ('jobs/evolutionary_history_evidence_hpc_resource_prediction.py',
              "the same `resource_summary`, reading the evolutionary-history copy's `quantile` and "
              '`probability_within`'),
             ('jobs/hpc_monitoring.py',
              '`choose_schedule` calls `compare` on the conditioned forecast for the credit still expected, '
              'then prices each wait against it'),
             ('jobs/hpc_campaign.py',
              '`telemetry` and `incorporate_progress` build what `update` reads; `validate_commission` holds '
              "the candidates, the obligations' credit and the two prices")),
 'leads_to': (('jobs/lessons/sequence_homology_evidence_hpc_prediction/predict/a_job_is_forecast_before_launch_priced_then_conditioned_as_it_runs.py',
               'the whole path these two steps belong to, from the attempts kept to the forecast scored on '
               'cases set aside'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/log_score/a_job_still_waiting_is_a_lower_bound_and_a_forecast_is_of_what_remains.py',
               'the conditional distribution every chance here is read from: the time remaining given the '
               'time already lasted'),
              ('jobs/lessons/hpc_monitoring/choose_schedule/when_to_look_again_is_chosen_by_what_a_look_is_worth_and_the_episode_is_parked_between_looks.py',
               'how the expected credit still to come, worked out here, sets when to look at the job again'),
              ('jobs/lessons/hpc_campaign/build_plan/a_chosen_portfolio_is_frozen_into_one_hashed_plan_and_the_job_in_flight_is_read_back_from_the_scheduler_and_the_runner.py',
               'where the observation that conditions the forecast comes from, and how progress the job '
               'writes enters it'),
              ('jobs/lessons/hpc_campaign/validate_commission/a_commission_fixes_before_the_work_what_counts_and_what_forecasts_are_paid_against_and_holds_no_cap.py',
               'what the caller fixes before the work that these two read: the candidates with their units '
               'and efforts, the credit of each obligation, and the two prices'))}
