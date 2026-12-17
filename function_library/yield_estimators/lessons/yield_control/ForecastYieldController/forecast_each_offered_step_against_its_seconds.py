LESSON = {'topic': 'The forecast controller: an Episode that chooses each go among steps of very different cost and '
          'worth stops when no offered step is forecast to earn more than its seconds are worth',
 'use_when': 'an Episode chooses each go among kinds of step that differ greatly in what they cost and what '
             'they can earn (a quick lookup beside a run of many minutes, a local tool beside a job at a '
             'service, a commission of a child that takes hours), each kind is taken again and again, and it '
             'should stop when no step on offer is worth its time; or reading why such an Episode stopped, '
             'what its decider was shown, or what its forecast is made of',
 'files': ('yield_estimator.py', 'credit.py', 'task.py'),
 'with': ('ForecastDecision',
          'ForecastStep',
          'ForecastYieldEstimate',
          'ForecastYieldEstimator',
          'ForecastYieldState',
          'forecast_provenance'),
 'says': "Where an Episode's every go is a choice among kinds of step that differ greatly in cost and worth, "
         'and each kind recurs, its yield_estimator.py binds ForecastYieldController. After every unit it '
         'forecasts each step the next decision offers, a gain against a time, and the Episode stops when no '
         'offered step is worth its seconds and no started work is owed. The forecast is a formula and the '
         'model estimates nothing (forecast_provenance() says model_estimates False): an Episode is stopped '
         'by its own estimator, and what steps of a kind earned before is a strong prior for the next one of '
         'that kind.\n'
         '\n'
         "How a step is forecast. credit.py's max_potential gives, for each offered step, the most the "
         'credit can rise if that step is the next unit, or UNBOUNDED where nothing held bounds it. That is '
         'the only way the credit formula enters, so the controller works under any credit. A bounded step '
         'is forecast at its max potential times the share of their max potential that steps of its kind '
         'earned before; an UNBOUNDED step at the typical gain of its kind; a step whose max potential is 0 '
         'at 0 (a repeat that would give the same result, a step that multiplies a factor still at 0). The '
         "share, or the typical gain, is this run's own estimate moved toward the ledger of earlier runs by "
         "weighted_estimate, the ledger counting at most a set share. This run's own estimate is the upper "
         "bound of the band that the math estimate the Episode binds gives over this run's units of the kind "
         'that are not pending, capped at 1 for a share. A share is held within 0 and 1, so a rise above the '
         'max potential counts as the whole of it, and units or ledger rows whose max potential was 0 give '
         'no share; a fall raises forecast_cannot_learn_a_negative_rise, since a share of a most cannot be '
         'below 0 (the 1e-9 tolerance only keeps rounding from reading as a loss). With no unit of the kind '
         "in this run the forecast is the ledger's alone; with neither it is unknown.\n"
         '\n'
         "How it is priced and when it stops. The Episode's cost estimator gives each step's expected "
         "seconds, and the threshold is those seconds times ForecastCost's exchange_rate. A row is worth "
         'taking when its forecast exceeds its threshold, or when its forecast is unknown: an unknown '
         'forecast never lets the Episode stop, since nothing is yet known of that kind. Unknown seconds are '
         'priced at 0, so a step forecast at 0 is still not worth taking. The decision (ForecastDecision: '
         'stop, rows, must_continue) stops only when no row is worth taking and must_continue is False. A '
         'decision that offers no step has no row worth taking, so it stops, which gives a pattern to copy: '
         "offer a step of max potential 0 that sets runs aside (organism identification's set_aside), let "
         'credit.py leave the runs set aside out of what is offered, and once every run still on offer is '
         'set aside nothing is left to forecast and the stop ends the Episode, with no choice that ends it.\n'
         '\n'
         "What it hands back. observe(unit_label, {'credit', 'estimation_context'}) takes the cumulative "
         "credit and the unit's forecast facts, which the runner writes into the estimation context (the "
         'step and its max potential, its unit and decision seconds, pending, refused, must_continue and '
         'next_offered, and situations and services when the Episode supplies them), and returns a '
         'ForecastStep (unit_label, credit, marginal_credit, decision, is_root, requests_transition; its '
         "stop is the decision's). Unlike the other controllers' YieldStep it carries no single estimate of "
         "the next gain: a gain is of one step's max potential and kind, so the estimate "
         '(ForecastYieldEstimate, which ForecastYieldEstimator returns after each unit it observes) is asked '
         "per offered step by expected_gains, and the decision's rows are the forecasts, each with "
         'action_type, max_potential, forecast_gain, expected_seconds, seconds_basis, threshold and worth. '
         'state() returns a ForecastYieldState whose forecast(offered, situations, services) prices any set '
         'of offered steps between units. The runner calls it before each decision: it adds the rows to the '
         "model's request as action_forecasts (the facts alone: max potential, forecast gain, expected "
         'seconds and worth, the situations, the best arguments where credit.py gives best_arguments, and '
         "the time a service is down until), and it records the chosen step's forecast in the ledger before "
         "the unit runs. The state's as_record() writes forecast_provenance() beside the settings, so a "
         'journaled state says what its forecast is made of.\n'
         '\n'
         'Showing the rows to the decider is decided case by case. A forecast helps a decider whose choice '
         'commits a large amount of time or resources that it must decide to deploy or save, such as a long '
         'job on a computing cluster or a commission of hours; where the choices are cheap and alike it adds '
         'little. The rows are facts that inform the choice: nothing checks the choice against them, and the '
         'stop is the same whether or not the model sees them. A forecast does not know what this input has '
         'turned out to be; the model does, which is what a choice like set_aside lets it act on.\n'
         '\n'
         'What varies between the Episodes that bind it. The controller is the same; each Episode hands it '
         "its own math estimate, cost estimator and settings (open_yield_controller('forecast', ...)). "
         'recent_mean_math, in which the latest unit weighs 1 and each earlier one half the one after, so a '
         'kind that brings nothing new a second time is forecast very low, is bound by the root, organism '
         'identification and sequence homology. score_yield_math, the fit of each gain against its real '
         'receipt time that the bounded-quality and completion controllers make, is bound by feature '
         "calling; it needs each unit's progress receipt, which is why the estimator keeps each unit's whole "
         "estimation context; without receipts this run's estimate has no number and the forecast is the "
         "ledger's or unknown. The plain cost estimator (expected_seconds_from_history) prices from measured "
         'seconds; sequence homology writes its own for jobs whose time grows with their size. Which math to '
         'bind is a lesson of its own (leads_to).\n'
         '\n'
         'When another stop fits. An Episode whose goes are all one kind of work, or where one kind of step '
         'does the earning and nothing bounds what it can add, stops by the accumulation controller over its '
         'own run of gains (the experimental-activity head and the literature, strategy, web search and page '
         'Episodes below it); credit that runs to a finite target stops by the completion controller (the '
         'report, chunk and table Episodes below a page, each with a target of 1).\n'
         '\n'
         'Fixed numbers. exchange_rate, ledger_max_share, ledger_recency_rate and ledger_prior_rows are each '
         "Episode's settings, tuned per case by its resources and its willingness to spend or wait; their "
         'lessons say what each trades. Inside this code, the 1e-9 tolerance, the cap of a share at 1 and '
         'the halving inside recent_mean_math are part of the estimating formula and take no decision from '
         'an Episode.',
 'shows': 'from function_library.yield_estimators.yield_control import ForecastYieldController, '
          'expected_seconds_from_history, forecast_provenance, recent_mean_math\n'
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
          'def facts(action, max_potential, seconds, offered, must_continue=False, refused=False):\n'
          "    return {'forecast': {'action_type': action, 'max_potential': max_potential, 'unit_seconds': "
          'seconds,\n'
          "                         'decision_seconds': 5.0, 'pending': False, 'refused': refused,\n"
          "                         'must_continue': must_continue, 'next_offered': offered}}\n"
          '\n'
          "controller = ForecastYieldController('head', 0.0, {'exchange_rate': 0.001, 'job_kinds': {}}, "
          'expected_seconds_from_history,\n'
          "                                     True, {'definition': 'v1', 'ledger_max_share': 0.5, "
          "'ledger_recency_rate': 0.1},\n"
          '                                     recent_mean_math())\n'
          'controller.attach(Ledger())\n'
          "offered = {'quick': 1.0, 'slow': 2.0}\n"
          "step = controller.observe('u0', {'credit': 0.6, 'estimation_context': facts('quick', 1.0, 30.0, "
          'offered)})\n'
          "rows = {row['action_type']: row for row in step.decision.rows}\n"
          "assert rows['quick']['forecast_gain'] == 0.6 and rows['quick']['worth']\n"
          "assert rows['slow']['forecast_gain'] is None and rows['slow']['worth']\n"
          "step = controller.observe('u1', {'credit': 0.6, 'estimation_context': facts('slow', 2.0, 600.0, "
          'offered)})\n'
          "assert {row['action_type']: row['worth'] for row in step.decision.rows} == {'quick': True, "
          "'slow': False}\n"
          "stops = [controller.observe(str(n), {'credit': 0.6, 'estimation_context': facts('quick', 1.0, "
          '30.0, offered)}).stop for n in range(5)]\n'
          'assert stops[-1] is True\n'
          "assert controller.state().forecast({'set_aside': 0}, None)[0]['forecast_gain'] == 0.0\n"
          "assert controller.observe('u7', {'credit': 0.6, 'estimation_context': facts('quick', 1.0, 30.0, "
          '{})}).stop\n'
          "assert step.as_record()['decision']['must_continue'] is False and "
          "forecast_provenance()['model_estimates'] is False\n",
 'runs': 'python',
 'seen_in': (('yield_estimators/yield_control.py',
              "the section comment above FORECAST_VERSION (the forecast, the ledger's share, pending units, "
              'UNBOUNDED steps, the cost, the stop); ForecastYieldEstimate.expected_gains (share times the '
              'most, the typical gain when UNBOUNDED, 0 at a most of 0); _fraction and _run_estimate (a '
              "share held within 0 and 1, the upper bound of the math's band); "
              "ForecastYieldEstimator.observe (keeps each unit's whole context); "
              'ForecastYieldController._rows and observe (worth when the forecast exceeds seconds times the '
              'rate or is unknown; stop when nothing is worth it and nothing is owed); ForecastDecision, '
              'ForecastStep, ForecastYieldState.forecast and forecast_provenance'),
             ('configuration/yield_declarations.py',
              "open_yield_controller('forecast', ...): the parts an Episode hands the controller (cost, cost "
              'estimator, math estimate, forget_old_rows, settings); forecast_definitions: the definition '
              "each step's learned shares are on"),
             ('episodes/gene_annotation/yield_estimator.py',
              'the root: recent_mean_math and the plain cost estimator; a commission of a head is UNBOUNDED '
              "once the factors it multiplies are above 0 (the organism head's always) and is then forecast "
              'at the typical gain of its kind, unknown until one is seen; exchange_rate 0.001, set so that '
              'one empty check of a claim, which takes about two hours, does not price out the claims still '
              'unchecked'),
             ('episodes/gene_annotation/credit.py',
              "max_potential: a head's commission is 0 while a factor it multiplies is 0, else UNBOUNDED"),
             ('episodes/gene_annotation/task.py',
              'INSTRUCTIONS: the action_forecasts paragraph, the rows as facts, a check of a claim taking '
              'hours, and that the model cannot end the Episode'),
             ('episodes/gene_annotation/organism_identification/yield_estimator.py',
              'recent_mean_math over tools of seconds to minutes; exchange_rate 0.0005, at which the slow '
              'tools are taken while they can still earn a good part of a strong result'),
             ('episodes/gene_annotation/organism_identification/credit.py',
              'max_potential: one new test of one sheet, 0 for a run held; max_potentials leaves the runs '
              'set aside out; SET_ASIDE_TOOL has a most of 0'),
             ('episodes/gene_annotation/organism_identification/task.py',
              'set_aside: the choice that acts on what the forecasts cannot know, earns nothing, and lets '
              'the stop end the Episode once every run left is set aside'),
             ('episodes/gene_annotation/feature_calling/yield_estimator.py',
              'the variation of the math: score_yield_math, each gain fitted against its real receipt time, '
              "with a small ledger share so this run's own searches decide"),
             ('episodes/gene_annotation/feature_calling/credit.py',
              'max_potential: what a program can state at most on a stretch of that length; 0 for a run '
              'already made'),
             ('episodes/gene_annotation/feature_calling/task.py',
              'INSTRUCTIONS: action_forecasts and action_yields only inform the choice; nothing refuses it'),
             ('episodes/gene_annotation/sequence_homology_evidence/yield_estimator.py',
              'the variation of the cost: its own cost estimator (expected_seconds, muscle_cost_seconds) for '
              'jobs whose time grows with their size, falling back to the plain one; run-alone alignments; '
              'outage hours'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'max_potential: a proved most for every step, 0 for a repeat, UNBOUNDED for a selected tool '
              'whose report can be of any size'),
             ('records/progress_views.py',
              'yield_table: for a forecast state the per-step rows are left to action_forecasts'),
             ('episodes/gene_annotation/experimental_activity_evidence/yield_estimator.py',
              'the other design: one kind of step does the earning with nothing bounding it, so an '
              'accumulation stop over its own run of gains and no forecast per step')),
 'leads_to': (('yield_estimators/lessons/yield_control/ForecastYieldController/forecasting_a_step_only_from_its_own_situation.py',
               "How to keep a step's records apart by the situation it was taken in, so one step that "
               'rightly found nothing does not price out every like step.'),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/started_work_pending_units_refusals_and_outages.py',
               'What work started and owed, a pending unit, a step refused for good and a service that is '
               'down each do to this forecast and this stop.'),
              ('yield_estimators/lessons/yield_control/weighted_estimate/weighing_the_ledger_of_earlier_runs_into_this_runs_forecast.py',
               "How this run's estimate and the ledger of earlier runs are weighed together, and the prior "
               'rows and run-alone steps that keep one empty earlier result from pricing a step out.'),
              ('yield_estimators/lessons/yield_control/expected_seconds_from_history/pricing_a_step_by_its_expected_seconds.py',
               "Where a step's expected seconds come from, the plain cost estimator and one priced by size, "
               'and what the exchange rate trades.'),
              ('yield_estimators/lessons/yield_control/recent_mean_math/choosing_the_math_estimate_a_forecast_binds.py',
               'Which math estimate to bind: how fast a step that stops paying is priced out and how long a '
               'fresh step stays on offer.'),
              ('episodes/lessons/gene_annotation/organism_identification/a_steps_forecast_worked_out_by_formula.py',
               'The four parts of the forecast as the example Episodes write them in credit.py and '
               'yield_estimator.py, and the failure each part answers.'),
              ('episodes/lessons/gene_annotation/showing_the_decider_the_forecast_when_its_choice_commits_much.py',
               'How the example Episodes show these rows to the deciding model as facts that decide nothing, '
               'and the set_aside choice that acts on what a forecast cannot know of this input.'))}
