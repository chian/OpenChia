LESSON = {'topic': 'When to look again at a job handed off is chosen by what a look is worth against what waiting '
          'costs, and the Episode is parked between looks with one wake reserved per look',
 'use_when': 'an Episode has handed work to a queue or a running allocation and is to be released for other '
             'work until a look at the job could change what it does next; choosing the time of that look '
             'from a forecast, and waking the same Episode to look at the same job, with no polling loop and '
             'no model call while it waits',
 'files': ('task.py', 'credit.py', 'yield_estimator.py'),
 'with': ('MonitorCronController', 'MonitorCheckpoint', 'validate_policy'),
 'says': 'The point. A look at a waiting job is worth the chance that its phase has changed by then times '
         'the credit still to come from it, less what the wait and the look cost. choose_schedule compares a '
         'few waiting times by that value and picks one, or says not to wait at all; MonitorCronController '
         'reserves that one look and parks the Episode until it is due. A good prediction is what lets the '
         'rest of the work go on between looks, so progress is made faster: the Episode is released, and the '
         'look at the original job is its only link back. Use it for work that is handed off and then waited '
         'on; a service that has no wait is not handed off and monitored, it is run and its Episode waits '
         'for it to return.\n'
         '\n'
         '1. Choosing the time: choose_schedule(forecast, candidate, commission, policy, credited, now). The '
         "credit still to come is that of the commission's obligations this candidate's units address and "
         'that are not yet credited. If nothing remains, or the job is already complete or failed, nothing '
         "is scheduled and the next action is 'results' (collect them) or 'reconsider'. Otherwise the "
         "forecast's distribution for the present phase is used (queue time while queued, work time while "
         "running; it raises if there is none). The waits compared are the policy's lower and upper bounds "
         'and the 10th, 25th, 50th, 75th and 90th percentiles of that distribution, each held between the '
         'bounds. For each wait: the chance the phase ends within it, counting the time already passed since '
         'the last real observation without pretending the job was seen to stay in that phase; the cost, '
         "which is the policy's price of one look, plus the price of elapsed time times the wait, plus, "
         'while running, the node-hour price times the nodes times the wait in hours. The value is chance '
         'times expected credit (from compare, which counts each obligation once and leaves out what is '
         'already credited) less the cost; the highest value wins, the earliest among equals. A look is '
         'scheduled only if the expected credit less the cost of the chosen wait is above zero, so pending '
         'value that is used up does not buy another timed wait. These are expectations of the model, an '
         'approximation to what a look is worth, not credit received and not calibrated certainty; the '
         'answer says earned_wait_credit 0, since scheduling and waiting earn nothing.\n'
         '\n'
         '2. The policy of looking: validate_policy(policy) takes exactly min_interval_seconds, '
         'max_interval_seconds and monitor_cost, finite, with 0 < min <= max and cost not negative, and '
         "gives back a copy; anything else raises. The commission may carry it under 'monitoring' "
         '(validate_commission checks it before any tool), and attach checks it again before storing it, so '
         'a malformed policy fails at the start and not hours into a wait. DEFAULT_POLICY (60 s, 1800 s, '
         '0.001) names the three keys and is the example policy; nothing fills it in for a missing one. The '
         'three numbers are settings of the case: how soon a look can be wanted, how long a job may be left '
         "unlooked at, and what one look costs in the same credit units as the job's result. They bound the "
         'grid; the wait inside them is chosen from the forecast, so no fixed wait is imposed.\n'
         '\n'
         "3. Parking: MonitorCronController(ledger), three calls over the run's ledger. attach(plan, job_id, "
         'policy) is made when the job is handed off: it requires that a forecast was issued for the plan '
         'before, and stores one controller record for the plan and its job, naming the one wake action '
         "'hpc.monitor' and its scheduler backend. reserve(plan, candidate, monitor, operation_key) makes "
         'the schedule of one look: it requires that exactly one stored plan equals the plan given, reads '
         'which obligations are already credited as actual results, calls choose_schedule on the conditional '
         'forecast, and stores the schedule once under a reference built from the operation key, so the same '
         'look asked for again gives the same schedule. The schedule holds the plan, job and forecast '
         'references, when it was issued, when it is due (seconds and a UTC time), the wake (the tool '
         "'hpc.monitor' for that plan with a refresh of the queue) and the valuation that chose it. "
         'wait(schedule) returns at once if the valuation says not to schedule, and otherwise sleeps until '
         'the due time. The Episode is not left in a loop that polls: it has one tool whose action is to '
         'look at the original job, the schedule is how that action is called again later, and so the '
         'Episode that launched the job is the one that looks at it and the same job is looked at each time. '
         'Suspension and wake earn and cost no credit; the look that follows is what is assessed, and a wait '
         'the model chose itself keeps its own measured result, zero when it brought nothing. '
         'MonitorCheckpoint is an exception whose only content is .schedule; nothing in this library raises '
         'or catches it. The ledger (records, put, read, once, credit_view, commission) is not in this '
         'library.\n'
         '\n'
         'Whether to keep acting, park or end is not decided here but by the yield estimator: continue while '
         'an active action is expected to bring more than it costs, park on the reserved look when active '
         'gain is below its cost and pending work is worth more, end when neither is.\n'
         '\n'
         'Fixed numbers. The five percentiles are the grid of waits compared, not the decision, which is '
         'made among them by value; the bounds and prices come from the commission; DEFAULT_POLICY is an '
         'example. No decision of an Episode turns on them.',
 'shows': 'import math\n'
          'from function_library.jobs.hpc_monitoring import choose_schedule, DEFAULT_POLICY\n'
          'from function_library.jobs.evolutionary_history_evidence_hpc_prediction import distribution\n'
          '\n'
          "candidate = {'id': 'a', 'nodes': 2, 'wall_seconds': 7200, 'features': {},\n"
          "             'units': [{'unit_id': 'u1', 'obligation_id': 'o1', 'effort': 1.0}]}\n"
          "commission = {'obligations': {'o1': {'credit': 10.0}},\n"
          "              'preferences': {'elapsed_cost_per_second': 0.0001, 'node_hour_cost': 0.01}}\n"
          "forecast = {'times': {'queue': distribution(math.log1p(1200), 0.8), 'setup': None,\n"
          "                      'work': distribution(math.log1p(1800), 0.5), 'return': None},\n"
          "            'success_probability': 0.9, 'support': {}, 'telemetry': {'state': 'queued', "
          "'observed_at': 0.0}}\n"
          'look = choose_schedule(forecast, candidate, commission, DEFAULT_POLICY, now=0.0)\n'
          "assert look['schedule'] and look['metric'] == 'queue' and look['earned_wait_credit'] == 0.0\n"
          "assert 60 <= look['delay_seconds'] <= 1800        # chosen inside the policy's bounds, by value\n"
          "nothing_left = choose_schedule(forecast, candidate, commission, DEFAULT_POLICY, credited=['o1'], "
          'now=0.0)\n'
          "assert not nothing_left['schedule'] and nothing_left['next_action'] == 'reconsider'",
 'runs': 'python',
 'seen_in': (('jobs/hpc_monitoring.py',
              'choose_schedule values the waits; validate_policy and DEFAULT_POLICY are the policy; '
              'MonitorCronController attaches, reserves and waits; MonitorCheckpoint only carries a '
              'schedule'),
             ('jobs/hpc_campaign.py',
              "validate_commission checks the monitoring policy and fixes the prices and the obligations' "
              'credit read here; telemetry gives the state and observed time in the forecast'),
             ('jobs/evolutionary_history_evidence_hpc_prediction.py',
              'compare gives the expected credit of what is pending; probability_within and quantile give '
              'the chance and the percentiles')),
 'leads_to': (('jobs/lessons/sequence_homology_evidence_hpc_prediction/compare/a_launch_is_priced_and_the_frozen_forecast_conditioned_as_the_job_runs.py',
               'how the expected credit still to come is worked out, each obligation counted once and what '
               'is already credited left out'),
              ('jobs/lessons/sequence_homology_evidence_hpc_prediction/log_score/a_job_still_waiting_is_a_lower_bound_and_a_forecast_is_of_what_remains.py',
               'the distribution conditioned on the wait so far, which gives the chance a phase ends within '
               'a wait and the percentiles compared'),
              ('jobs/lessons/hpc_campaign/build_plan/a_chosen_portfolio_is_frozen_into_one_hashed_plan_and_the_job_in_flight_is_read_back_from_the_scheduler_and_the_runner.py',
               "what a look reads when it wakes: the scheduler's fields and the runner's own status, made "
               'into one record of the job'),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/forecast_each_offered_step_against_its_seconds.py',
               "a stop rule that weighs each offered step's forecast gain against its seconds and keeps the "
               'Episode going while started work is owed'))}
