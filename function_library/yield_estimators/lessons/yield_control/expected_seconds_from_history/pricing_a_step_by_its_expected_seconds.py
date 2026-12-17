LESSON = {'topic': 'Pricing a step in seconds: its expected seconds, from the measured history of like steps or from '
          'a formula of its size, times an exchange rate that is a setting of the case',
 'use_when': 'giving an Episode that chooses among steps of very different length a cost for each step it '
             'may take next, so that its stop rule weighs what a step may earn against the time it takes; '
             'pricing a slow job whose time grows with a size known before it is launched; deciding whether '
             "a step's cost comes from the median of like steps or from a fitted formula",
 'files': ('yield_estimator.py', 'credit.py'),
 'with': ('ForecastCost', 'deciding_seconds', 'situation_size', 'size_levels'),
 'says': "A step's cost is the seconds it is expected to take times exchange_rate, credit per second. The "
         "forecast controller asks the Episode's cost estimator for those seconds for each step on offer, "
         'multiplies them by the rate, and a step is worth taking while its forecast gain exceeds that '
         'threshold; the cost side and the gain side are separate functions, and ForecastCost holds the cost '
         "side's settings only. A cost estimator is a function of the Episode's own, called (action_type, "
         'situation, ledger_seconds, jobs, timings, cost) and returning (seconds, basis): seconds None for '
         "unknown, math.inf for never, and a basis that says what the seconds rest on, kept in the step's "
         "row and in the ledger's record of the step; the deciding model is shown the basis only when it "
         'says a service is unavailable.\n'
         'The plain estimator, expected_seconds_from_history, takes the first of these that exists: infinite '
         "seconds if the step's last attempt in this run, in exactly this situation, was refused as not "
         "retryable; the median duration of the step's measured jobs plus the seconds a decision takes, when "
         'cost.job_kinds names the ledger kinds of the jobs the step launches and the ledger holds them; the '
         "median measured seconds of the step's units, from the ledger and from this run's units that are "
         'not pending; the median seconds of every unit of this run, whatever its kind and pending or not; '
         "else None. A unit's measured seconds run from the moment the Episode began choosing it, so its "
         "decision is in them; a job's measured duration is the job's alone, so deciding_seconds is added to "
         "it: the median decision seconds of every unit of this run, else of the ledger's rows of the step, "
         'else nothing. A pending unit (a launch whose result a later unit collects) gives its step no '
         "seconds of its own, because its seconds cover only the launch; naming the step's job kinds is how "
         'a step that launches and leaves a job is priced by what the job really takes. Unknown seconds (no '
         'unit measured yet, in this run or the ledger) are priced at 0, so such a step is worth taking '
         "whenever its forecast is above 0 or unknown. The ledger's seconds of a step are every resolved row "
         'of its kind whatever the credit definition, so a changed credit definition starts the learned '
         'gains afresh but keeps what the steps cost.\n'
         "When to use the plain estimator: where a step's time does not hang on a size the Episode knows "
         "before it takes it, or no size is stated. The library's root (exchange_rate 0.001, no job kinds, "
         "so a step's cost is its measured unit seconds; a commission of a head that left a job running is "
         'pending and gives its step no seconds), its organism identification Episode and its feature '
         'calling Episode (0.0005 each, no job kinds) name it as their cost estimator.\n'
         "The variation: pricing by size. Where a job's time grows steeply with a size known before it is "
         'launched (how many sequences to align and how long the longest is, how many groups and columns a '
         'report tests), a median prices a large job like a small one. Then the Episode writes the size into '
         "the step's situation, in credit.py's situations: size_levels({name: number}) gives levels "
         "'size:<name>=<number>', sorted by name, added beside the situation's names. The gain side matches "
         'a situation on its names alone, leaving the size levels out, so stating a size does not split a '
         "step's record of gains into one record per size. The Episode then writes a cost estimator of its "
         'own in yield_estimator.py with the same call: situation_size(situation) reads the size back '
         '({name: number}, an int where the level writes the number with no decimal point, else a float; '
         'empty when none is stated); with a size, it prices the step by a formula or curve fitted on the '
         "measured jobs the controller hands it (each job's row records its size), adds deciding_seconds as "
         "the plain estimator does, and otherwise returns expected_seconds_from_history. The library's "
         'sequence homology Episode does this: an alignment is priced at c * (n^2 L + n L^2), n the '
         'sequences and L the longest, c fitted by least squares through zero on the measured alignments; a '
         'statistical report by the duration curve of its tool fitted on the measured reports, falling back '
         'to the plain estimator when the jobs make no curve; every other step by the plain estimator. The '
         "measured jobs reach it when the declaration's cost names job_kinds for those two steps. Two things "
         'the adjustment changes. Its alignment branch has no fallback: with a size stated and no measured '
         'alignment, the formula cannot be fitted and raises, as its docstring says it does, while the '
         "report branch falls back to the plain estimator when its jobs make no curve: an Episode of one's "
         'own picks which of the two it wants. And the refusal check lives in the plain estimator, so a step '
         'priced by the formula shows finite seconds even after a refusal; it is still never worth taking, '
         'because the gain side forecasts 0 for a step whose last attempt in the same situation was refused. '
         'A refusal, on both sides, is matched on the whole situation, size levels included, so the same '
         'step at another size is not taken as refused.\n'
         'The other two settings of ForecastCost. job_kinds maps a step to the prefix of the ledger kinds of '
         'the jobs it launches; empty, every step is priced by measured unit seconds. unavailable_hours, for '
         'an Episode whose steps use an outside service: after the k-th failure in a row the steps that use '
         'it are priced at forecast 0 and unbounded seconds for unavailable_hours[k - 1] hours of real clock '
         'time (the last value for every later failure), a success resets the count, and the step stays '
         'offered; the sequence homology Episode sets (1, 6, 24), so the question whether to try again in an '
         'hour, in six or in a day is answered by the price.\n'
         'Fixed numbers. exchange_rate is a setting tuned for the case, by the resources there and the '
         'willingness to spend or wait; it is not negative. A higher rate makes slow steps dear and stops '
         "sooner; a lower one lets the Episode spend longer. It is set by setting a step's seconds against "
         'what a good result of it earns: in the organism identification Episode a strong result of any of '
         'its programs counts about 1, and at 0.0005 a run of about 500 seconds costs about 0.25, so it is '
         'taken while it is forecast to earn a good part of a strong result and a run of a few seconds is '
         'nearly free. The hours a service is priced out are settings of the same kind. The medians and the '
         "order of the plain estimator's fallbacks are automatic pricing code; no decision of an Episode "
         'turns on them.',
 'shows': 'from function_library.yield_estimators.yield_control import ForecastCost, deciding_seconds, '
          'expected_seconds_from_history, situation_size, size_levels\n'
          '\n'
          "cost = ForecastCost(0.0005, {'align': 'align:'}, (1, 6, 24))\n"
          "timings = [{'action_type': 'scan', 'unit_seconds': 40.0, 'decision_seconds': 4.0, 'pending': "
          "False, 'refused': False, 'situation': ()},\n"
          "           {'action_type': 'align', 'unit_seconds': 300.0, 'decision_seconds': 6.0, 'pending': "
          "True, 'refused': False, 'situation': ()}]\n"
          "jobs = [{'seconds': 100.0, 'size': {'n': 10}, 'weight': 1.0}]\n"
          'assert deciding_seconds([], timings) == 5.0\n'
          "assert expected_seconds_from_history('align', (), [], jobs, timings, cost) == (105.0, "
          "'ledger_job_duration_plus_decision')\n"
          "assert expected_seconds_from_history('align', (), [], [], timings, cost) == (170.0, "
          "'episode_median_unit')\n"
          "assert expected_seconds_from_history('scan', (), [], [], timings, cost) == (40.0, "
          "'action_unit_history')\n"
          "assert expected_seconds_from_history('scan', (), [], [], [{**timings[0], 'refused': True}], "
          "cost)[0] == float('inf')\n"
          "assert expected_seconds_from_history('new', (), [], [], [], cost) == (None, 'unknown')\n"
          '\n'
          'def by_size(action_type, situation, ledger_seconds, jobs, timings, cost):\n'
          '    """A cost estimator of one\'s own: a fitted formula of the stated size, else the plain '
          'estimator."""\n'
          '    size = situation_size(situation)\n'
          "    if action_type == 'align' and size and jobs:\n"
          "        c = sum(job['seconds'] * job['size']['n'] ** 2 for job in jobs) / sum(job['size']['n'] ** "
          '4 for job in jobs)\n'
          '        decision = deciding_seconds(ledger_seconds, timings)\n'
          "        return c * size['n'] ** 2 + (0.0 if decision is None else decision), "
          "'fitted_formula_plus_decision'\n"
          '    return expected_seconds_from_history(action_type, situation, ledger_seconds, jobs, timings, '
          'cost)\n'
          '\n'
          "situation = ['first_alignment', *size_levels({'n': 20})]\n"
          "assert situation == ['first_alignment', 'size:n=20'] and situation_size(situation) == {'n': 20}\n"
          "assert by_size('align', situation, [], jobs, timings, cost) == (405.0, "
          "'fitted_formula_plus_decision')\n"
          "assert by_size('align', ['first_alignment'], [], jobs, timings, cost) == (105.0, "
          "'ledger_job_duration_plus_decision')\n"
          'assert abs(405.0 * cost.exchange_rate - 0.2025) < 1e-12\n',
 'runs': 'python',
 'seen_in': (('yield_estimators/yield_control.py',
              "ForecastCost: the rate, job_kinds and unavailable_hours, the cost side's settings alone; the "
              'comment above deciding_seconds: the contract of a cost estimator, what it is handed and what '
              'it returns; expected_seconds_from_history: the plain estimator and its order of fallbacks; '
              "deciding_seconds: added to a job's duration; size_levels, situation_size and _names: a size "
              'rides in the situation, the gain side reads the names only; _continuation_cost: seconds times '
              'the rate, unknown priced 0, infinite seconds an infinite price; '
              'ForecastYieldController._rows: the threshold beside the forecast gain, per situation'),
             ('episodes/gene_annotation/sequence_homology_evidence/yield_estimator.py',
              'the variation: expected_seconds prices an alignment by muscle_cost_seconds and a report by '
              "its tool's curve at the size the situation states, adds deciding_seconds, and falls back to "
              "the plain estimator; UNAVAILABLE_HOURS (1, 6, 24) laid under the declaration's cost"),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              "situations: an alignment states the size of the commission's job with size_levels beside the "
              'name first_alignment or further_alignment, a report states its size alone; outcome_pending '
              'marks a parked commission, whose seconds cover only the launch'),
             ('tools/bvbrc_metacats_search.py',
              'expected_job_seconds: the duration curve fitted on the jobs the controller hands in, None '
              'when they make no curve, which sends the step to the plain estimator'),
             ('episodes/gene_annotation/yield_estimator.py',
              "the root names the plain estimator, exchange_rate 0.001 and no job kinds: a step's cost is "
              'its measured unit seconds; the docstring says why no job kind is named'),
             ('episodes/gene_annotation/organism_identification/yield_estimator.py',
              "the plain estimator at 0.0005, and the docstring's reckoning of the rate against what a "
              'strong result of each program earns'),
             ('episodes/gene_annotation/feature_calling/yield_estimator.py',
              'the plain estimator at 0.0005 and no job kinds: its searches are priced by the median of '
              'their kind'),
             ('configuration/yield_declarations.py',
              "open_yield_controller: a forecast stop requires the cost's settings, the Episode's cost "
              'estimator and forget_old_rows, and builds ForecastCost from the declared cost')),
 'leads_to': (('yield_estimators/lessons/yield_control/ForecastYieldController/forecast_each_offered_step_against_its_seconds.py',
               'The controller this price is compared in, and the circumstance where it is the right stop.'),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/forecasting_a_step_only_from_its_own_situation.py',
               "Situations, which the size levels ride beside and which keep a step's gains apart."),
              ('jobs/lessons/duration_curve/fitted/an_expected_duration_learned_from_the_jobs_measured_before.py',
               "The curve on a job's size, fitted by code from measured jobs, that a cost estimator of one's "
               'own reads.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/time_and_resources_decided_on_a_fitted_model_never_a_guess.py',
               'How much time model a commitment needs, from the median to a full model of a queued machine, '
               'and the path from a measured job to its price.'))}
