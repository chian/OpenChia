LESSON = {'topic': 'An open-ended search that also learns from the ledger of its earlier runs',
 'use_when': 'an open-ended Episode that runs again and again on like work, whose earlier runs say what a '
             'unit tends to add',
 'files': ('yield_estimator.py',),
 'says': 'Given ledger_max_share with ledger_recency_rate, definition (the name of the credit definition the '
         "ledger's rows are read under) and forget_old_rows, all four together (one without the share "
         "raises), the controller weights the fit's next discoveries with the ledger's history of the "
         "Episode's units before it makes its statistic: weighted_estimate of the upper bound of the fit's "
         "next discoveries and the ledger's past rises, the ledger counting for at most ledger_max_share. "
         "With no ledger row it is the fit alone, and while the fit has no number the ledger's running "
         'average stands in. The runner attaches its ledger (attach) to any controller whose Episode names a '
         'share. An unknown quantity is forecast this way: the accumulation math, weighted with the ledger '
         "as far as the ledger has history, and the math alone when there is none. None of the library's "
         'accumulation Episodes names a share; the forecast controller uses the same weighting.',
 'shows': 'from function_library.yield_estimators.yield_control import ADAPTIVE_CONTROL, '
          'AccumulationYieldController\n'
          '\n'
          'class Ledger:\n'
          '    def define(self, definition_of):\n'
          '        pass\n'
          '    def history(self, stream, job_prefix, forget):\n'
          "        return {'rows': [{'gain': 2.0}, {'gain': 3.0}], 'seconds': [], 'jobs': []}\n"
          '\n'
          "controller = AccumulationYieldController('search', 0.0, ADAPTIVE_CONTROL, ledger_max_share=0.5,\n"
          "                                         ledger_recency_rate=0.1, definition='v1', "
          'forget_old_rows=True)\n'
          'controller.attach(Ledger())\n'
          'next_discoveries = controller.state().estimate.incidence.expected_next_discoveries\n'
          'assert next_discoveries.status_code == 0 and next_discoveries.value > 0.0\n',
 'runs': 'python',
 'leads_to': (('yield_estimators/lessons/yield_control/weighted_estimate/weighing_the_ledger_of_earlier_runs_into_this_runs_forecast.py',
               "The weighting in full: how the ledger's share rises toward its most, which rows count, and "
               'why in an accumulation the ledger changes the stop only once the fit has numbers.'),
              ('yield_estimators/lessons/accumulation/accumulation_yield/stopping_an_open_ended_search.py',
               'The accumulation controller this weighting is added to: its incidence fit, flat streak, bar '
               'and end by its list.'))}
