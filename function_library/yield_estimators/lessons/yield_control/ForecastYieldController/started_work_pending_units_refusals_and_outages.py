LESSON = {'topic': 'Work started is finished before any stop; a pending unit teaches nothing; a step refused for good '
          'and a service that is down are priced out without being forgotten',
 'use_when': 'an Episode with a forecast stop that launches jobs or children it must collect later, calls '
             'steps that can fail for good, or depends on an outside service that goes down for hours',
 'files': ('yield_estimator.py', 'task.py', 'credit.py'),
 'says': 'Four events of slow and fallible work each change the forecast stop in one way, and none of them '
         "by a rule on the model's choice.\n"
         '\n'
         "Work started is finished. While a unit's facts say must_continue the controller does not stop, "
         'whatever the forecasts: ForecastDecision.stop is False and its must_continue is True. The runner '
         "sets must_continue while task.py's resume_action names a unit owed (a return to a child that left "
         'a job running) or while a child launched in flight has not been collected. The runner also keeps '
         'the owed work moving: an owed resume must be among the offered steps, it is the only step offered '
         'once it is due (feature calling and sequence homology call a resume due once the seconds estimated '
         'at the launch have passed), and the runner takes it itself, without asking the model, when it is '
         'due or when no offered step is worth its cost, where the Episode would otherwise have stopped; it '
         'collects children in flight the same way. Before that the resume is an ordinary choice beside '
         'steps that are worth their cost.\n'
         '\n'
         "A pending unit teaches its kind nothing. A unit whose outcome is pending (credit.py's "
         'outcome_pending: a launch whose result a later unit of the same step collects) gives its kind no '
         'share, no gain and no unit seconds, in this run or in the ledger: its rise measures nothing yet '
         'and its seconds cover only the start. The later unit that finishes the work is the observation.\n'
         '\n'
         "A step refused for good cannot be done. A unit is refused when its tool's outcome failed and said "
         "it is not retryable. If a step's last attempt in a situation was refused, its forecast in that "
         'exact situation is 0, and the plain cost estimator prices it at infinite seconds (basis '
         'refused_not_retryable), so it is never worth taking there again; it stays offered and other '
         "situations of it are priced as before. An Episode's own cost estimator that returns its own "
         'seconds for a step does not carry the infinite seconds; the forecast of 0 alone then keeps the '
         'step from being worth taking.\n'
         '\n'
         'A service that is down is priced out for a period of real clock time. An Episode whose steps use a '
         'service supplies credit.py service_used (which service a step uses) and service_result (what a '
         'unit says of the service). After the k-th failure of a service in a row, every step that uses it '
         'is priced at forecast 0 and unbounded seconds for ForecastCost.unavailable_hours[k - 1] hours from '
         "the failure (the last value for every later failure), its row's seconds_basis says "
         'service_unavailable_until:<time>, and a success resets the count. Services go down for set '
         'periods, and the question this answers is whether to try again in an hour, in six or in a day. The '
         'step stays offered and is priced normally once the period is over. The times are the recorded '
         'clock readings of the units and decisions, so a resumed run prices as the first run did, and a '
         'period that ran out while the run was stopped is over at the first decision after the resume. An '
         'Episode that reports service failures must set unavailable_hours: with none set, the first failure '
         "raises IndexError. The decider is shown the time in its rows, and sequence homology's summary also "
         "shows each service's failures and the time it is down until.\n"
         '\n'
         'Fixed numbers. unavailable_hours is a setting tuned per case (sequence homology sets 1, 6 and 24 '
         'hours): how long a service is left alone trades time lost waiting against goes spent on a service '
         'still down.',
 'shows': 'from function_library.yield_estimators.yield_control import ForecastYieldController, '
          'expected_seconds_from_history, recent_mean_math\n'
          '\n'
          'class Ledger:\n'
          '    """A stand-in for the runner\'s estimate ledger, holding the rows given."""\n'
          '    def __init__(self, rows=None):\n'
          '        self.rows = rows or {}\n'
          '    def define(self, definition_of):\n'
          '        self.definition_of = definition_of\n'
          '    def history(self, action_type, job_prefix, forget):\n'
          "        return {'rows': self.rows.get(action_type, []), 'seconds': [], 'jobs': []}\n"
          '\n'
          'def facts(action, max_potential, seconds, offered, must_continue=False, refused=False, '
          'pending=False):\n'
          "    return {'forecast': {'action_type': action, 'max_potential': max_potential, 'unit_seconds': "
          'seconds,\n'
          "                         'decision_seconds': 5.0, 'pending': pending, 'refused': refused,\n"
          "                         'must_continue': must_continue, 'next_offered': offered}}\n"
          '\n'
          "controller = ForecastYieldController('head', 0.0, {'exchange_rate': 0.001, 'job_kinds': {}, "
          "'unavailable_hours': (1, 6, 24)},\n"
          '                                     expected_seconds_from_history, True,\n'
          "                                     {'definition': 'v1', 'ledger_max_share': 0.5, "
          "'ledger_recency_rate': 0.1}, recent_mean_math())\n"
          'controller.attach(Ledger())\n'
          "offered = {'job': 1.0, 'local': 1.0}\n"
          "launched = controller.observe('u0', {'credit': 0.4, 'estimation_context': facts('job', 1.0, 3.0, "
          'offered, pending=True)})\n'
          "assert {row['action_type']: row['forecast_gain'] for row in launched.decision.rows}['job'] is "
          'None\n'
          "unit = facts('job', 1.0, 60.0, offered)\n"
          "unit['forecast']['services'] = {'event': {'service': 'svc', 'failed': True, 'at': "
          "'2026-01-01T10:00:00'},\n"
          "                                'uses': {'job': 'svc', 'local': None}, 'now': "
          "'2026-01-01T10:00:00'}\n"
          "rows = {row['action_type']: row for row in controller.observe('u1', {'credit': 0.4, "
          "'estimation_context': unit}).decision.rows}\n"
          "assert rows['job']['seconds_basis'] == 'service_unavailable_until:2026-01-01T11:00:00' and not "
          "rows['job']['worth']\n"
          "later = controller.state().forecast(offered, None, {'uses': {'job': 'svc', 'local': None}, 'now': "
          "'2026-01-01T11:30:00'})\n"
          "assert not any(row['seconds_basis'].startswith('service_unavailable') for row in later)\n"
          "owed = controller.observe('u2', {'credit': 0.4, 'estimation_context': facts('local', 1.0, 9999.0, "
          "{'local': 1.0}, must_continue=True)})\n"
          'assert owed.stop is False and owed.decision.must_continue\n'
          "refused = controller.observe('u3', {'credit': 0.4, 'estimation_context': facts('local', 1.0, "
          "10.0, {'local': 1.0}, refused=True)})\n"
          "assert refused.decision.rows[0]['seconds_basis'] == 'refused_not_retryable' and refused.stop\n",
 'runs': 'python',
 'seen_in': (('yield_estimators/yield_control.py',
              'the pending and stop paragraphs of the section comment above FORECAST_VERSION; '
              'ForecastYieldController.observe (must_continue holds the stop) and _after (the outage after '
              'the k-th failure in a row, reset by a success); _rows (a step priced out while its service is '
              'down); ForecastYieldEstimate.expected_gains (pending units left out, a refused situation '
              'forecast 0); expected_seconds_from_history (infinite seconds after a refusal); '
              'ForecastCost.unavailable_hours'),
             ('episodes/gene_annotation/task.py',
              'resume_action: the return owed to a head that left a job running, not due; IN_FLIGHT_SLOTS: '
              'the sequence homology head launched in flight'),
             ('episodes/gene_annotation/credit.py',
              'outcome_pending: a commission of a head that left a job running teaches nothing until its '
              'return'),
             ('episodes/gene_annotation/feature_calling/task.py',
              'resume_action: a search of its own left running is owed'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              'outcome_pending: a launched search teaches nothing until it is extracted'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'resume_action: the return owed to a job child that left its job running'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'outcome_pending; service_used (the job service for the three job children) and service_result '
              "(a job extracted is a success, a failure of the service's own kind a failure)"),
             ('episodes/gene_annotation/sequence_homology_evidence/yield_estimator.py',
              'UNAVAILABLE_HOURS (1, 6, 24); its own cost estimator, which falls back to the plain one'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/internal_summary.py',
              "service_outages: each service's failures and the time it is down until, shown beside "
              'action_yields')),
 'leads_to': (('yield_estimators/lessons/yield_control/ForecastYieldController/forecast_each_offered_step_against_its_seconds.py',
               'The forecast and the stop these four events change.'),
              ('episodes/lessons/gene_annotation/children_in_flight_and_owed_returns.py',
               'How a parent launches a child on one item and goes on, and how the runner collects every '
               'return before the stop.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/long_jobs_launched_parked_and_always_finished.py',
               'A long job at an outside service launched, left parked and always finished, as one Episode '
               'does it.'),
              ('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               'The whole path of slow work in order, from the estimate made before the launch to the '
               'measured duration that teaches the next estimate.'))}
