LESSON = {'topic': "Opening an Episode's stop rule from a declaration: check that the declaration names the exact "
          "credit it forecasts, then open the one kind it names with only that kind's operands",
 'use_when': "an Episode's yield_estimator.py opens its stop rule from values held in settings or beside the "
             'Episode rather than from code, the same Episode may be commissioned for several tasks each '
             'with its own declared stop, or the same opening code must serve credits that stop in different '
             "ways (a quality below a declared best, a finish toward a commission's target, a choice among "
             'kinds of step priced in seconds), and a stale or mistyped declaration must fail before the '
             'first go instead of midway through a run',
 'files': ('yield_estimator.py', 'credit.py', 'messages/read_from_parent.py'),
 'with': ('checked_yield_declaration',),
 'says': "An Episode's stop rule can be opened from a declaration instead of from code, and two calls make "
         'that safe. checked_yield_declaration(declarations, task, credit_definition=..., yield_method=..., '
         'code_prefix=...) returns the declaration the settings hold for the commissioned task only if it '
         'was written for exactly the credit the Episode projects, since its cutoff and parameters are those '
         'of a forecast fitted to that one credit definition: a declaration exists for the task key, the '
         "credit definition record stored in it equals the credit's own definition record (compared as "
         'canonical text, so key order does not matter), and its kind equals the kind that credit calls for '
         "(the projector's yield_method). open_yield_controller(kind, epoch=..., initial_credit=..., "
         "parameters=..., ...) then opens that kind's controller from values alone, taking exactly the "
         'operands that kind has and refusing every other, and returns the controller unchanged, so '
         'yield_estimator.py returns it as its controller. Together they move every failure of a declaration '
         'to the moment the controller is opened: a declaration written for another credit, an older version '
         'of this one, another kind, or with an operand its kind does not take, stops the Episode before it '
         'works. Nothing is repaired or defaulted. checked_yield_declaration returns the declaration as it '
         'stands and does not look inside its parameters or cost; those are checked when they are opened, '
         'where the settings records (YieldParameters, ForecastParameters, ForecastCost) refuse a key they '
         'do not have with a TypeError. A wrong operand of the opener is refused with a ValueError whose '
         "text names it; the declaration check's refusals carry the code prefix the Episode gives, so a "
         'failure says whose settings were wrong.\n'
         '\n'
         'When the check is used. Use it where one Episode is commissioned for several credit tasks and its '
         'settings hold one declaration per task key, so that a declaration could be read against a credit '
         'it was not written for. In the library this is the sequence-homology head: read_from_parent makes '
         "the task key from the commission's named task (with a fixed task when the commission names none), "
         "the declarations are settings['yield_bindings'], and the credit's projector gives both the record "
         '(as_record) and the kind (yield_method). Tuning that stop is then a change of settings, not of '
         'code. Where an Episode has one credit and the credit fixes the kind, there is nothing to compare: '
         "the root, organism identification and feature calling call open_yield_controller('forecast', ...) "
         'directly with values held in a constant of their own yield_estimator.py, and the '
         'experimental-evidence head builds its accumulation controller itself.\n'
         '\n'
         'Choose the kind from the credit, not from taste: credit toward a finite target the commission '
         'states is a completion; a quality credit whose definition declares its maximum is bounded quality; '
         "a credit for which every offered action declares a max potential (credit.py's max_potential), in "
         'an Episode that chooses among kinds of step of very different cost, each forecast on its own '
         'against its seconds at an exchange rate, is the forecast. What each kind takes:\n'
         '- bounded_quality: the cutoff (the continuation cost: how small a gain is still worth a go) and '
         'the declared maximum_credit, and no target.\n'
         "- completion: the cutoff and the commission's target, and no maximum; the controller refuses a "
         'cutoff that is not below the target.\n'
         '- both of these: parameters as a mapping of YieldParameters (the certainty of the band), and the '
         'ledger operands ledger_max_share, ledger_recency_rate, definition and forget_old_rows, all four or '
         'none. With none the forecast is from this run alone; with them the ledger of earlier runs is '
         'weighted in. Their definition is one name, since these kinds forecast one stream of credit '
         '(forecast_definition gives it). They take no cost, cost estimator or math estimate.\n'
         '- forecast: no cutoff, maximum or target, because its cost of one more unit is each offered '
         "action's expected seconds times an exchange rate. It requires the cost settings (exchange_rate and "
         "job_kinds, with unavailable_hours where a service can be down), the Episode's cost estimator "
         "(expected_seconds_from_history is the plain one), forget_old_rows, the Episode's math estimate "
         '(the controller refuses to open without one) and a definition: a mapping of one name per action '
         'from forecast_definitions, or one name for every action. Its parameters are ForecastParameters, '
         "and the ledger share and recency rate belong inside them, never beside them as the opener's own "
         'arguments. The definition is derived from the credit by the Episode and never declared: a '
         'parameters mapping that names one is refused, so the name always follows the credit record it is a '
         'digest of.\n'
         '- accumulation: the kind is listed in KINDS, but its branch calls '
         'AccumulationYieldController(epoch, initial_credit, cutoff, settings), and that controller takes an '
         "AccumulationControl as its third argument and no fourth positional one, so opening 'accumulation' "
         'here raises a TypeError (the branch also passes none of the ledger operands that controller '
         "takes). In the library an accumulation stop is built directly with the Episode's own "
         'AccumulationControl, whose window and streak the Episode tunes, as the experimental-evidence head '
         'does.\n'
         '\n'
         "How the declared values meet the Episode's own. The sequence-homology head writes its own values "
         "first and lets the declaration's replace them: its parameters are its ledger share 0.5 and recency "
         "rate 0.1, then the declaration's parameters, then its run-alone actions, so a declaration can "
         'retune the ledger share but not which actions are forecast from this run alone; its cost is its '
         "unavailable hours (1, 6, 24), then the declaration's cost, which may state its own. It adds what a "
         'declaration cannot hold: its own cost estimator (a formula for an alignment, a fitted duration '
         'curve for a position test) and the definition derived from its credit.\n'
         '\n'
         'Fixed numbers: the module holds none. The cutoff, the exchange rate, the ledger share and recency '
         'rate and the certainty are settings of the Episode that opens the controller, tuned for the case '
         "by what one is willing to spend or wait; none of them decides anything an Episode's model chooses.",
 'shows': 'from function_library.configuration.yield_declarations import checked_yield_declaration, '
          'forecast_definitions, open_yield_controller\n'
          'from function_library.yield_estimators.yield_control import expected_seconds_from_history, '
          'recent_mean_math\n'
          '\n'
          "credit = {'kind': 'differential', 'version': 'v2'}\n"
          "declarations = {'AXIS:main': {'kind': 'forecast', 'credit_definition': {'version': 'v2', 'kind': "
          "'differential'},\n"
          "                              'parameters': {'ledger_max_share': 0.3, 'ledger_recency_rate': "
          '0.1},\n'
          "                              'cost': {'exchange_rate': 0.001, 'job_kinds': {}}, "
          "'forget_old_rows': True}}\n"
          "found = checked_yield_declaration(declarations, 'AXIS:main', credit_definition=credit, "
          "yield_method='forecast', code_prefix='demo')\n"
          "controller = open_yield_controller(found['kind'], epoch='head', initial_credit=0.0, "
          "parameters=found['parameters'],\n"
          "                                   cost=found['cost'], "
          'cost_estimator=expected_seconds_from_history,\n'
          '                                   math_estimate=recent_mean_math(), '
          "forget_old_rows=found['forget_old_rows'],\n"
          "                                   definition=forecast_definitions(credit, {'scan': 'scan_v1'}))\n"
          "assert type(controller).__name__ == 'ForecastYieldController'\n"
          "for task, definition, method, text in [('AXIS:other', credit, 'forecast', "
          "'demo_yield_binding_missing_for_task:AXIS:other'),\n"
          "                                       ('AXIS:main', {**credit, 'version': 'v3'}, 'forecast', "
          "'demo_yield_credit_definition_mismatch:AXIS:main'),\n"
          "                                       ('AXIS:main', credit, 'completion', "
          "'demo_yield_method_credit_mismatch:AXIS:main')]:\n"
          '    try:\n'
          '        checked_yield_declaration(declarations, task, credit_definition=definition, '
          "yield_method=method, code_prefix='demo')\n"
          '    except ValueError as error:\n'
          '        assert str(error) == text\n'
          '    else:\n'
          '        raise AssertionError(text)\n'
          "completion = open_yield_controller('completion', epoch='job', initial_credit=0.0, "
          "parameters={'uncertainty_alpha': 0.05},\n"
          '                                   cutoff=0.5, target=4.0)\n'
          "assert type(completion).__name__ == 'CompletionYieldController'\n"
          'try:\n'
          "    open_yield_controller('bounded_quality', epoch='answer', initial_credit=0.0, parameters={}, "
          'cutoff=0.02,\n'
          '                          maximum_credit=1.0, target=4.0)\n'
          'except ValueError as error:\n'
          "    assert str(error) == 'bounded_quality_yield_requires_its_declared_maximum_only'\n"
          'else:\n'
          "    raise AssertionError('a target refused')\n",
 'runs': 'python',
 'seen_in': (('configuration/yield_declarations.py',
              'checked_yield_declaration (the three comparisons) and open_yield_controller (one branch per '
              'kind, each refusing the operands its kind does not have)'),
             ('episodes/gene_annotation/sequence_homology_evidence/yield_estimator.py',
              "the one Episode that opens its stop from a checked declaration: the task key, the projector's "
              'record and kind, then open_yield_controller with its own ledger share, recency rate and '
              "unavailable hours first, the declaration's values over them, its run-alone actions last, its "
              'own cost estimator and the derived definition'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/read_from_parent.py',
              "yield_task: the task key made from the commission's named task, or a fixed task when it names "
              'none'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'A101DifferentialCredit: yield_method and as_record, the kind and the definition record the '
              'declaration must name'),
             ('episodes/gene_annotation/yield_estimator.py',
              'the forecast kind with no declaration: values in the constant ROOT_FORECAST, the plain cost '
              'estimator, recent_mean_math, the definition derived from the constant credit record'),
             ('episodes/gene_annotation/organism_identification/yield_estimator.py',
              'the forecast kind with no declaration: its constant FORECAST names ledger_prior_rows 1 in its '
              'parameters'),
             ('episodes/gene_annotation/feature_calling/yield_estimator.py',
              'the forecast kind with no declaration: score_yield_math in place of recent_mean_math; only '
              'the math estimate and the values differ'),
             ('episodes/gene_annotation/experimental_activity_evidence/yield_estimator.py',
              'an Episode whose credit fixes the kind: AccumulationYieldController built directly with its '
              'own AccumulationControl, nothing to check and no opener'),
             ('yield_estimators/yield_control.py',
              'the controllers opened: BoundedQualityYieldController and CompletionYieldController (cutoff '
              'below target, the four ledger operands together), ForecastYieldController (math estimate '
              'required), AccumulationYieldController (an AccumulationControl third)'),
             ('literature/literature_task_credit.py',
              'validate_yield_bindings: another check of declarations before work, of shape only: each task '
              "key's declaration has exactly its fields and the kind its key calls for, and is tried by "
              'building the controller; for a key that calls for accumulation it builds '
              "AccumulationYieldController with the same four positional arguments as the opener's "
              'accumulation branch, so such a declaration always fails with a TypeError and is refused as '
              'literature_yield_settings_invalid'),
             ('jobs/hpc_campaign.py',
              'validate_commission: a declaration for each role, of shape only, tried by building an '
              "accumulation controller with the same four positional arguments as the opener's accumulation "
              'branch, so a commission that holds yield_bindings always fails there with an uncaught '
              'TypeError')),
 'leads_to': (('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               "which kind of stop the credit calls for, and what each kind's numbers trade"),
              ('configuration/lessons/yield_declarations/forecast_definitions/naming_the_scale_learned_shares_are_on.py',
               "the definition the forecast kind requires and the one name the other kinds' ledger takes, "
               'and how each is derived from the credit'),
              ('yield_estimators/lessons/yield_control/weighted_estimate/weighing_the_ledger_of_earlier_runs_into_this_runs_forecast.py',
               'what the ledger share, recency rate, prior rows and run-alone actions do, inside the '
               "forecast kind's parameters and as the four ledger operands of a completion or "
               'bounded-quality stop'),
              ('yield_estimators/lessons/yield_control/expected_seconds_from_history/pricing_a_step_by_its_expected_seconds.py',
               'the cost settings and the cost estimator the forecast kind requires, and how a step whose '
               'time grows with its size is priced'),
              ('yield_estimators/lessons/accumulation/accumulation_yield/stopping_an_open_ended_search.py',
               'the accumulation stop, which an Episode builds directly with its own control of window, '
               'streak and bar'),
              ('literature/lessons/literature_task_credit/validate_yield_bindings/the_stop_follows_from_what_the_commissioned_answers_are.py',
               'the design in which the kind of stop is read off the commissioned task rather than the '
               'credit, with a maximum worked out from how many answers the commission can hold'),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/forecast_each_offered_step_against_its_seconds.py',
               'what the controller the forecast kind opens does with what it is handed: how each offered '
               'step is forecast from its max potential and priced by its seconds, and when no step is worth '
               'its price so the Episode stops'),
              ('yield_estimators/lessons/completion/predicted_gain_upper_bound/stopping_toward_a_declared_most.py',
               'what the completion and bounded-quality controllers this opens do with the cutoff and the '
               'target or maximum: stop on the go that reaches the most, or once the upper bound of the next '
               'gain is at or below the cutoff'))}
