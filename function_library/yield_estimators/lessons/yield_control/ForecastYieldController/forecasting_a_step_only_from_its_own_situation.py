LESSON = {'topic': 'Forecasting a step only from steps taken in the same situation, so one record never speaks for an '
          'unlike case',
 'use_when': 'an Episode with a forecast stop whose same step is worth much in one case and nothing in '
             'another (a protein search on a protein and on DNA, a first commission and a repeat, an item '
             'with strong support and one with none), so that one step that rightly found nothing must not '
             'price out every like step',
 'files': ('credit.py', 'yield_estimator.py'),
 'says': 'Keep the record of a step apart by the situation it was taken in, and forecast a step in a '
         'situation only from units and ledger rows of that same situation. Without this, one step that '
         'found nothing for a reason of its own case makes every like step forecast 0, and the Episode stops '
         'with steps untried that would have earned. The point of separating the estimates is to keep them '
         'separate: a unit counts for a situation only when its own situation is that one, never at a '
         'discount, and never glued back together.\n'
         '\n'
         'How it is done. The Episode supplies credit.py situations(summary, records, action_type, '
         'arguments, ctx), asked whenever max_potential is. A situation is a list of names from general to '
         'specific (for a database search: the letters searched, the database, the program). With arguments '
         'it returns a list holding the one situation of that step; with arguments None, the situations the '
         "step could still be taken in now. Each unit's facts then carry its situation and, for every step "
         "the next decision offers, next_situations; the unit's ledger row records its situation; a row that "
         'records none has the empty one. An offered step is forecast in every situation it can still be '
         'taken in, and each situation is priced as its own step, with the cost estimator handed that '
         'situation: a situation is worth taking when its gain exceeds its own threshold, the step when any '
         "of its situations is. The step's forecast is the highest of its situations', unknown if any is "
         "unknown, and the decider sees each situation's forecast and worth in action_forecasts. The row's "
         "seconds, basis and threshold are those of the first situation whose forecast is the step's, a pick "
         'of which seconds the row shows that changes no stop.\n'
         '\n'
         'A situation may also state the size of its step, as levels written by size_levels. Shares are '
         'matched on the names alone, so stating a size does not split the record; the cost estimator reads '
         'the size (situation_size), so a job is priced at its own size. A step refused for good is priced '
         'out only in the exact situation it was refused in, size levels included.\n'
         '\n'
         'What it asks of the Episode. Situations go with every unit or with none: a record that mixes the '
         'two raises (forecast_units_and_offered_actions_carry_situations_together_or_not_at_all). An '
         'offered step whose max potential is above 0 or UNBOUNDED must be given at least one situation, or '
         "the forecast raises forecast_offered_action_has_no_situation; the root's situations returns the "
         'empty situation when nothing more specific is left. An Episode that supplies no situations has the '
         'empty situation everywhere and nothing changes for it.\n'
         '\n'
         'In the library: feature calling separates searches by letters, database and program, and a gene '
         'finding run under the genetic code expected from one under another code; the root separates a '
         'first commission of feature calling, organism identification or the annotation head from a further '
         'one (a claim check has the empty situation), and an annotation commission also by the feature '
         "call's type and whether a database hit lies behind it; sequence homology separates its searches by "
         "the kind of organism and a first alignment of a protein from a further one, and states each job's "
         'size for its price.',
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
          "offered = {'search': 1.0}\n"
          "unit = facts('search', 1.0, 60.0, offered)\n"
          "unit['forecast'].update(situation=['protein', 'db_a', 'blastp'],\n"
          "                        next_situations={'search': [['protein', 'db_a', 'blastp'], ['protein', "
          "'db_b', 'blastp']]})\n"
          "row = controller.observe('u0', {'credit': 0.0, 'estimation_context': unit}).decision.rows[0]\n"
          "assert [entry['forecast_gain'] for entry in row['situations']] == [0.0, None]\n"
          "assert row['forecast_gain'] is None and row['worth']\n",
 'runs': 'python',
 'seen_in': (('yield_estimators/yield_control.py',
              'the situations paragraph of the section comment above FORECAST_VERSION; _situation_value (the '
              'units and rows of the one situation, matched on _names); ForecastYieldEstimate.expected_gains '
              '(the highest of the situations, unknown if any is; the mix that raises; the step with no '
              'situation that raises); ForecastYieldController._rows (each situation priced as its own step, '
              "the row's seconds from the first situation that gives the forecast); size_levels and "
              'situation_size'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              'situations: the letters searched, the database and the program; for a gene finding the '
              'expected genetic code or another'),
             ('episodes/gene_annotation/credit.py',
              'situations: first or further commission of a head; for an annotation commission also the '
              "feature call's type and whether a database hit lies behind it; the empty situation when none "
              'is left'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'situations: the kind of organism for a database search, first or further alignment, and the '
              'size levels of a job that only the price reads'),
             ('episodes/gene_annotation/sequence_homology_evidence/yield_estimator.py',
              'expected_seconds: reads the size the situation states (situation_size) and prices the job at '
              'it'),
             ('episodes/gene_annotation/task.py',
              "INSTRUCTIONS: action_forecasts' situations shown by the feature call's type, the database hit "
              'and first or further commission')),
 'leads_to': (('yield_estimators/lessons/yield_control/ForecastYieldController/forecast_each_offered_step_against_its_seconds.py',
               'How the controller forecasts, prices and stops on each offered step, which these situations '
               'keep apart.'),
              ('episodes/lessons/gene_annotation/situations_keep_forecasts_apart.py',
               "How the root names its situations, first or further commission, the feature call's type and "
               'a database hit behind it, and why.'),
              ('yield_estimators/lessons/yield_control/expected_seconds_from_history/pricing_a_step_by_its_expected_seconds.py',
               'How a cost estimator reads the size a situation states back with situation_size to price the '
               'job at it.'))}
