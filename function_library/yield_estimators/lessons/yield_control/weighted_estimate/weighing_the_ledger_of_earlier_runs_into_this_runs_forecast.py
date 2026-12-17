LESSON = {'topic': "Weighing the ledger of earlier runs into this run's forecast: a share that rises toward a set "
          'most and never passes it, old rows fading, only rows of the same definition counting; as the '
          'forecast controller adjusts it per step and situation, and as the accumulation, bounded-quality '
          'and completion controllers take it',
 'use_when': 'an Episode that runs again and again on like work should learn what a step or a unit tends to '
             'earn from its earlier runs, without a long history drowning what this run shows and without '
             'one empty earlier result pricing a step out for good',
 'files': ('yield_estimator.py', 'credit.py'),
 'with': ('ForecastParameters',
          'AccumulationYieldController',
          'BoundedQualityYieldController',
          'CompletionYieldController'),
 'says': "The point. A stop rule's forecast made from this run (the upper bound of the next rise its math "
         "expects) is moved toward what earlier runs of the same kind earned, kept in the runner's ledger. "
         'weighted_estimate(math_value, ledger_values, max_share, recency_rate) is the one weighting all '
         "four controllers use: the ledger is one running average that starts at this run's value and is "
         "pulled by each ledger row, oldest first, recency_rate of the way to it; the forecast is this run's "
         "value moved max_share of the way to that average. With n rows the ledger's share is max_share x (1 "
         '- (1 - recency_rate)^n): nothing with no row, rising toward max_share and never past it, whether '
         'the ledger holds one row or ten thousand; and each row fades with every row after it (about 1 / '
         'recency_rate rows are remembered). The reason is in the design: the ledger is not weighed row by '
         'row but asymptotes to a fixed share of the whole, and it is not an endless accumulation; when '
         'history is thin little is known, so the forecast stays with what this run learns as it goes, which '
         'is what it comes back to when there is no information. Only rows written under the same definition '
         'count, since a rise learned under another credit (or, for the forecast controller, another max '
         'potential of that step) is on another scale.\n'
         '\n'
         'The one thing the cap does not cover. While this run has no number of its own (no unit of that '
         "kind yet, or a math estimate whose band is still coded), the ledger's running average, started at "
         'its oldest row, is the whole forecast, at any share; with neither it is unknown, and an unknown '
         'forecast never lets the Episode stop. So max_share says how much earlier runs count once this run '
         'has evidence; before that, the ledger decides alone. That is how one empty earlier result can '
         'price a step out for good: one row of 0, a forecast of 0, the step not worth its cost, never '
         'taken, so this run never gets a number of its own for it. The forecast controller has three '
         'answers to it, below.\n'
         '\n'
         'The forecast controller (ForecastParameters, its settings): the weighting is made per offered step '
         "and per situation (_situation_value): only this run's units and the ledger's rows of that step in "
         'that same situation count. For a bounded step the values are shares of its max potential (this '
         "run's bound capped at 1, then multiplied by the offered max potential); for an UNBOUNDED step, "
         'gains. definition is one name per step (the mapping forecast_definitions derives in '
         "yield_estimator.py from the credit's definition record and each step's own max potential version "
         'in credit.py) or one name for all; the controller hands definition_of to the ledger, which writes '
         "it on every row and reads as a step's shares only rows under that step's name, so changing one "
         "step's max potential starts only that step afresh; seconds are read from every row whatever its "
         'name. The definition is derived, never declared: open_yield_controller refuses a parameters '
         'mapping that names one. ledger_max_share and ledger_recency_rate are required. Two adjustments, '
         'each off unless an Episode sets it:\n'
         "- ledger_prior_rows: that many rows of one half stand before the ledger's oldest row of a bounded "
         'step, so a step with no history is forecast at half its max potential and the first real rows move '
         'it only part of the way: one earlier row of 0 gives 0.45 at rate 0.1 instead of 0. The prior rows '
         'count as ledger rows also once this run has its own number (they pull it slightly toward one '
         'half). Want it for a quick, useful step that one empty earlier result would otherwise switch off: '
         'the ledger learns softly. The organism identification Episode sets 1.\n'
         "- run_alone_actions: the ledger's shares of these steps are not read (their seconds still are), so "
         "their forecast is this run's math alone, unknown until this run has a unit of them, and an unknown "
         "forecast counts as worth taking. Only the ledger's rows are left out: with ledger_prior_rows also "
         'set, the prior rows of one half still stand for a bounded run-alone step, which is then forecast '
         'at half its max potential before this run has a unit of it. Want it for a step this run learns '
         "about fast enough on its own, where earlier runs' shares would forecast every further such step at "
         "a first one's share. The sequence homology Episode sets its alignments run-alone. This is not the "
         'same as ledger_max_share 0: a share of 0 still leaves the ledger the whole forecast before this '
         'run has a number.\n'
         'The third answer is situations: a step that found nothing for a reason of its own case then prices '
         'only steps of the same situation. forget_old_rows is an argument of the controller, not of '
         'ForecastParameters.\n'
         '\n'
         'The accumulation, bounded-quality and completion controllers: the weighting is optional. They take '
         'ledger_max_share, ledger_recency_rate, definition (one name: these read the one stream of the '
         "Episode's units) and forget_old_rows, all four or none; with none they compute from this run alone "
         'and need no ledger. There are no prior rows, no run-alone steps and no situations. The weighted '
         "value is the upper bound of the estimator's next rise.\n"
         '- bounded-quality and completion (_weighted_decision): stop when the weighted value, capped at '
         'what is still obtainable (the distance to the declared maximum or to the target), is at or below '
         "the cost; a value of None never stops. The cap matters because an earlier run's rises were made at "
         'another distance from the end. Without the ledger they decide by predicted_gain_upper_bound. The '
         "decision record's projected_gain is still the estimator's own band: the weighted number the stop "
         'was made on is not in the record. transitioned keeps the ledger. open_yield_controller hands these '
         'four settings on for these two kinds.\n'
         "- accumulation (AccumulationYieldController._weighted): the weighted value replaces the fit's next "
         'discoveries with an exact band (at least 0), which then feeds the volume statistic and the '
         "adaptive threshold. While the fit has no number the ledger's average stands in for the next "
         "discoveries, but the stop statistic also needs the fit's expected total, so it stays insufficient: "
         'in an accumulation the ledger changes the stop only once the fit has numbers. '
         "open_yield_controller does not hand the ledger settings to the accumulation kind; the library's "
         'accumulation Episodes build AccumulationYieldController directly in their yield_estimator.py, and '
         'that is where an Episode gives it the ledger settings.\n'
         'The runner attaches its ledger (attach) to every forecast controller and to any other controller '
         'whose Episode names a share; an Episode does not attach it itself.\n'
         'Want this weighting where every unit of the Episode is one kind of work and earlier runs on like '
         'work say what a unit tends to earn; want the forecast controller where the Episode chooses among '
         "kinds of step whose records must be kept apart. None of the library's accumulation, "
         'bounded-quality or completion Episodes names a share; all four of its forecast Episodes do.\n'
         '\n'
         "Old rows: with forget_old_rows True the ledger drops rows past its table's age limit; the age "
         'weight it hands with each kept row is not read by the weighting, so within what is kept a row '
         "fades only by order, through the recency rate. The runner's ledger skips a row whose outcome was "
         'pending. All four forecast Episodes set forget_old_rows True.\n'
         '\n'
         'Numbers. ledger_max_share (0 to 1) and ledger_recency_rate (above 0, at most 1) are settings tuned '
         'per case: a higher share lets earlier runs count for more once this run has evidence; a higher '
         "rate remembers fewer rows and lets the share reach its most sooner. The library's forecast "
         'Episodes set the share at 0.3 (the root), 0.07 (organism identification), 0.1 (feature calling) '
         'and 0.5 (sequence homology), all with rate 0.1. The one half of the prior rows is the share of no '
         'history, a prior inside the formula; how much it counts is the setting ledger_prior_rows. No '
         'decision of an Episode turns on these. ForecastParameters also holds uncertainty_alpha, which it '
         'checks and records but which the controller does not hand to the math estimate: an Episode gives '
         'its math estimate its alpha where it binds it (score_yield_math(alpha)). '
         'ForecastParameters.as_record writes a defaulted setting only when it was set away from its '
         'default.',
 'shows': 'from function_library.yield_estimators.yield_control import (ForecastYieldController, '
          'CompletionYieldController,\n'
          '    expected_seconds_from_history, recent_mean_math, weighted_estimate)\n'
          '\n'
          "# The ledger's share rises toward max_share and never passes it; this run alone with no row.\n"
          'assert weighted_estimate(1.0, [], 0.3, 0.1) == 1.0\n'
          'assert abs(weighted_estimate(1.0, [0.0], 0.3, 0.1) - 0.97) < 1e-12\n'
          'assert abs(weighted_estimate(1.0, [0.0] * 1000, 0.3, 0.1) - 0.7) < 1e-9\n'
          "# With no number of this run's own, the ledger's running average is the whole forecast, at any "
          'share.\n'
          'assert abs(weighted_estimate(None, [0.2, 0.4], 0.0, 0.5) - 0.3) < 1e-12\n'
          'assert weighted_estimate(None, [], 0.3, 0.1) is None\n'
          '\n'
          'class Ledger:\n'
          '    """A stand-in for the runner\'s ledger: rows of earlier runs, the latest first."""\n'
          '    def __init__(self, rows):\n'
          '        self.rows = rows\n'
          '    def define(self, definition_of):\n'
          '        pass\n'
          '    def history(self, kind, job_prefix, forget):\n'
          "        return {'rows': self.rows.get(kind, []), 'seconds': [], 'jobs': []}\n"
          '\n'
          'def first_forecast(settings, rows):\n'
          "    controller = ForecastYieldController('head', 0.0, {'exchange_rate': 0.001, 'job_kinds': {}},\n"
          '                                         expected_seconds_from_history, True, settings, '
          'recent_mean_math())\n'
          '    controller.attach(Ledger(rows))\n'
          "    return controller.state().forecast({'classify': 1.0}, None)[0]['forecast_gain']\n"
          '\n'
          "one_empty_row = {'classify': [{'max_potential': 1.0, 'gain': 0.0, 'weight': 1.0}]}\n"
          "base = {'definition': 'v1', 'ledger_max_share': 0.07, 'ledger_recency_rate': 0.1}\n"
          'assert first_forecast(base, one_empty_row) == 0.0\n'
          "assert abs(first_forecast({**base, 'ledger_prior_rows': 1}, one_empty_row) - 0.45) < 1e-12\n"
          "assert first_forecast({**base, 'run_alone_actions': ('classify',)}, one_empty_row) is None\n"
          '\n'
          '# A completion controller: the weighted bound, capped at the distance to the target, against the '
          'cost.\n'
          'def completion(rows):\n'
          "    controller = CompletionYieldController('job', 0.0, 0.5, 4.0, ledger_max_share=1.0, "
          'ledger_recency_rate=0.5,\n'
          "                                           definition='v1', forget_old_rows=True)\n"
          "    controller.attach(Ledger({'unit': rows}))\n"
          '    return controller.state().decision\n'
          'assert completion([]).stop is False\n'
          "stopped = completion([{'gain': 0.0}] * 10)\n"
          'assert stopped.stop is True and stopped.projected_gain.upper == 4.0\n',
 'runs': 'python',
 'seen_in': (('yield_estimators/yield_control.py',
              'weighted_estimate: the one weighting; the running average, the capped share, and the ledger '
              'alone when this run has no number. The comment above accumulation_math: the math and the '
              'ledger as the two parts every yield estimator takes'),
             ('yield_estimators/yield_control.py',
              "ForecastParameters and _situation_value: the forecast controller's adjustments: a definition "
              'per step, prior rows of one half before the oldest row of a bounded step, run-alone steps '
              'whose ledger shares are not read, and only rows of the same situation; '
              'ForecastYieldController.attach hands definition_of to the ledger; the section comment above '
              'FORECAST_VERSION gives the reasons'),
             ('yield_estimators/yield_control.py',
              '_LedgerSide, _ledger_side and _weighted_decision: the same weighting for the three other '
              'controllers, one definition and the one stream of units, all four settings or none, the '
              'weighted bound capped at what is still obtainable and compared with the cost'),
             ('yield_estimators/yield_control.py',
              "AccumulationYieldController._weighted: the weighted value replaces the fit's next discoveries "
              'with an exact band; BoundedQualityYieldController and CompletionYieldController.transitioned '
              'keep the ledger side'),
             ('configuration/yield_declarations.py',
              "forecast_definitions derives the per-step definition from the credit's record and each step's "
              "max potential version; open_yield_controller takes the forecast's share and rate only inside "
              'its parameters (as separate arguments they raise), refuses a declared definition, and hands '
              'the four ledger settings to the bounded-quality and completion kinds, not to the accumulation '
              'kind'),
             ('episodes/gene_annotation/organism_identification/yield_estimator.py',
              'ledger_prior_rows 1 with share 0.07: a quick classifier with one empty earlier run is not '
              'switched off'),
             ('episodes/gene_annotation/sequence_homology_evidence/yield_estimator.py',
              "share 0.5 and alignments in run_alone_actions: an alignment's forecast is from this run "
              'alone'),
             ('episodes/gene_annotation/feature_calling/yield_estimator.py',
              'share 0.1 with score_yield_math and situations by search: about the last ten rows of a '
              "search's situation count"),
             ('episodes/gene_annotation/yield_estimator.py',
              "the root's share 0.3 over its commissions and checks")),
 'leads_to': (('yield_estimators/lessons/yield_control/ForecastYieldController/forecasting_a_step_only_from_its_own_situation.py',
               'The other way the forecast keeps unlike rows apart: a unit or row counts only in its own '
               'situation.'),
              ('configuration/lessons/yield_declarations/forecast_definitions/naming_the_scale_learned_shares_are_on.py',
               "How the definition a step's rows are read under is made from the credit's record and each "
               "step's max potential version, and when it changes."),
              ('yield_estimators/lessons/yield_control/recent_mean_math/choosing_the_math_estimate_a_forecast_binds.py',
               'The math estimate whose bound the ledger is weighed into, and how long a fresh step stays on '
               'offer by the math alone.'),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/forecast_each_offered_step_against_its_seconds.py',
               'What the weighted forecast is compared with, and when an Episode stops by the forecast '
               'controller.'),
              ('episodes/lessons/gene_annotation/organism_identification/forecast_stop_priced_by_time_with_a_soft_prior.py',
               'The prior row in use in an Episode, set beside the exchange rate and ledger share it works '
               'with.'))}
