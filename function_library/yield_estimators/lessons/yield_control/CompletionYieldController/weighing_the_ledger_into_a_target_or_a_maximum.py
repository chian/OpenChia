LESSON = {'topic': 'A completion or bounded-quality forecast that also learns from the ledger of earlier runs',
 'use_when': 'a target or bounded Episode that runs again and again on like work, whose earlier runs say '
             'what its units tend to earn',
 'files': ('yield_estimator.py',),
 'with': ('BoundedQualityYieldController',),
 'says': 'Given ledger_max_share, ledger_recency_rate, definition and forget_old_rows together, either '
         "controller decides by the upper bound of its estimator's next rise weighted with the ledger's past "
         "rises of the Episode's units (weighted_estimate), capped at what is still obtainable (the distance "
         'to the target or the maximum), against its cost; without them it decides by '
         "predicted_gain_upper_bound. With no ledger row the decision is the estimator's alone; with no "
         "number from the estimator the ledger's running average stands in, and with neither the Episode "
         'does not stop. transitioned keeps the ledger. The runner attaches the ledger to a controller whose '
         'Episode names a share.',
 'shows': 'from function_library.yield_estimators.yield_control import CompletionYieldController\n'
          '\n'
          'class Ledger:\n'
          '    def define(self, definition_of):\n'
          '        pass\n'
          '    def history(self, stream, job_prefix, forget):\n'
          "        return {'rows': [{'gain': 0.0}], 'seconds': [], 'jobs': []}\n"
          '\n'
          "controller = CompletionYieldController('job', 0.0, 0.5, 4.0, ledger_max_share=0.3, "
          'ledger_recency_rate=0.5,\n'
          "                                       definition='v1', forget_old_rows=True)\n"
          'controller.attach(Ledger())\n'
          'assert controller.state().stop is False\n',
 'runs': 'python',
 'leads_to': (('yield_estimators/lessons/yield_control/weighted_estimate/weighing_the_ledger_of_earlier_runs_into_this_runs_forecast.py',
               "The weighting in full: how the ledger's share rises toward its most, which rows count, and "
               "that the decision's record still holds the estimator's own band."),
              ('yield_estimators/lessons/completion/predicted_gain_upper_bound/stopping_toward_a_declared_most.py',
               'The two controllers this weighting is added to, and the test they decide by without a '
               'ledger.'),
              ('configuration/lessons/yield_declarations/open_yield_controller/opening_a_stop_rule_from_a_declaration_bound_to_its_credit.py',
               'How the four ledger settings are handed to a completion or bounded-quality controller opened '
               'from a declaration.'),
              ('configuration/lessons/yield_declarations/forecast_definitions/naming_the_scale_learned_shares_are_on.py',
               "How the one name the ledger's rows are read under is made from the credit's definition "
               'record.'))}
