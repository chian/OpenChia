LESSON = {'topic': "Naming the scale a forecast's learned shares are on, as a digest of the credit definition plus "
          "each action's own max potential version, so that a changed definition never reads old shares",
 'use_when': 'an Episode forecasts each offered step from what earlier runs earned and keeps those earnings '
             'in a ledger across runs, and what its credit counts, or the bound on what one step can add, '
             'may be changed later; also when a completion or bounded-quality stop weighs in a ledger and '
             'needs the one name its rows are read under',
 'files': ('yield_estimator.py', 'credit.py'),
 'with': ('forecast_definition',),
 'says': 'A forecast learns, per kind of step, what share of its most possible gain such steps realized. '
         "That share is a number on a scale set by two things: what the credit counts, and what the step's "
         'max potential means (the code that says the most one more step can add). When either changes, a '
         'share written down earlier is on another scale and must not be read as if it were on this one. '
         "forecast_definition(credit_definition, max_potential_version) names that scale: 'credit_sha256:' "
         "plus the sha256 digest of the canonical text of the credit's definition record (key order does not "
         "matter), then '|max_potential:' and the version name of the max potential. "
         'forecast_definitions(credit_definition, versions) gives one name per action type from a mapping '
         'action type -> version, and that mapping is what the Episode hands to the forecast controller as '
         "its definition. The ledger writes the name on every row of an action and reads as that action's "
         'learned shares only the rows under the same name, so a changed definition starts that action '
         'afresh: with no row under its name the ledger has no part in its forecast (for a bounded action '
         'with ledger_prior_rows above 0 the prior rows of one half still stand). The seconds a step took '
         'are read from every resolved row of the action whatever its name, because how long a tool takes '
         'does not depend on what the credit counts.\n'
         '\n'
         "Where the two sides come from. The credit side is the credit's own definition record: the "
         "projector's as_record() in the sequence-homology head, organism identification and feature "
         'calling, or a constant record kept in credit.py in the root (CREDIT_DEFINITION, which writes out '
         'the formula, its weights, scale and units). Because the name is a digest of the whole record, any '
         'change written into the record changes the name with no one remembering to bump anything; the '
         'record must therefore hold everything that changes what credit means. The max-potential side is a '
         'version name the Episode keeps in credit.py beside the max potential code (MAX_POTENTIALS), one '
         'entry per action. Several actions may share one version name (in the sequence-homology head five '
         "actions share 'a101_max_potential' while the alignment and the position test each have their own); "
         "their rows stay apart anyway, since each action's ledger kind carries its action type. Change one "
         "action's max potential and rename only that action's version: only its learned shares start "
         'afresh, and every other action keeps its history. Every action the Episode offers must be in the '
         'mapping; an offered action it does not name is refused when its forecast is made '
         '(forecast_definition_missing_for_action).\n'
         '\n'
         'The one-name form. forecast_definition gives one name for everything, which is what a completion '
         'or bounded-quality controller takes as the definition of its ledger side (those kinds forecast one '
         'stream of credit), and what the forecast kind accepts for every action of an Episode whose max '
         "potentials have one version together. The library's forecast Episodes all use the per-action "
         'form.\n'
         '\n'
         'The name is derived, never declared: open_yield_controller refuses a forecast whose declared '
         'parameters name a definition, so the name always follows the credit record it is a digest of. The '
         'forecast kind always requires a definition; the completion and bounded-quality kinds need one only '
         'when they are given a ledger share. Both functions refuse an empty or non-mapping credit record, '
         'an empty version and an empty or unnamed action map with a named ValueError; they hold no fixed '
         'number.',
 'shows': 'from function_library.configuration.yield_declarations import forecast_definition, '
          'forecast_definitions\n'
          '\n'
          "record = {'kind': 'differential', 'weights': {'a': 1, 'b': 2}}\n"
          "same_record = {'weights': {'b': 2, 'a': 1}, 'kind': 'differential'}\n"
          "assert forecast_definition(record, 'v1') == forecast_definition(same_record, 'v1')\n"
          "assert forecast_definition(record, 'v1') != forecast_definition({**record, 'kind': 'other'}, "
          "'v1')\n"
          "before = forecast_definitions(record, {'search': 'search_v1', 'scan': 'search_v1', 'align': "
          "'align_v1'})\n"
          "after = forecast_definitions(record, {'search': 'search_v1', 'scan': 'search_v1', 'align': "
          "'align_v2'})\n"
          "assert before['search'] == after['search'] == before['scan'] and before['align'] != "
          "after['align']\n",
 'runs': 'python',
 'seen_in': (('configuration/yield_declarations.py',
              'forecast_definition (the digest and the version joined) and forecast_definitions (one name '
              'per action)'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'MAX_POTENTIALS: several actions sharing one version name and two with their own, and '
              'A101DifferentialCredit.as_record, the definition record'),
             ('episodes/gene_annotation/sequence_homology_evidence/yield_estimator.py',
              'forecast_definitions(projector.as_record(), MAX_POTENTIALS) handed to the controller as its '
              'definition'),
             ('episodes/gene_annotation/organism_identification/yield_estimator.py',
              "the same derivation over the taxon credit's record"),
             ('episodes/gene_annotation/feature_calling/yield_estimator.py',
              "the same derivation over the feature credit's record"),
             ('episodes/gene_annotation/yield_estimator.py',
              'the root derives it from the constant CREDIT_DEFINITION kept in credit.py instead of a '
              "projector's record"),
             ('episodes/gene_annotation/credit.py',
              'CREDIT_DEFINITION and MAX_POTENTIALS: the constant record and one version per action the root '
              'offers'),
             ('yield_estimators/yield_control.py',
              "ForecastParameters.definition_of and the ledger: rows written and read under the action's "
              'name, seconds read from every row; _LedgerSide: the one name of a completion or '
              'bounded-quality ledger')),
 'leads_to': (('configuration/lessons/yield_declarations/open_yield_controller/opening_a_stop_rule_from_a_declaration_bound_to_its_credit.py',
               'how the controller is opened from a declaration that must hold the same credit record these '
               'names are a digest of, and the other operands each kind of stop takes beside its definition'),
              ('episodes/lessons/gene_annotation/organism_identification/a_steps_forecast_worked_out_by_formula.py',
               'the whole forecast of a step these names are one part of: the most the step can add, its '
               'situation, the ledger of earlier runs and the price of its seconds'),
              ('yield_estimators/lessons/yield_control/weighted_estimate/weighing_the_ledger_of_earlier_runs_into_this_runs_forecast.py',
               "how the ledger rows read under these names are weighed into this run's forecast, and how far "
               'earlier runs can move it'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_proved_most_possible_gain_for_every_step.py',
               'the max potential of each step, whose version is the second half of these names'),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/forecasting_a_step_only_from_its_own_situation.py',
               'the other way a forecast keeps unlike records apart: by the situation a step is taken in, '
               'under one name'))}
