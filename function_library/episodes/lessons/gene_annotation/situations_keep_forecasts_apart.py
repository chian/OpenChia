LESSON = {'topic': 'Situations: forecasting a first commission apart from a repeat, and a commission on one kind of '
          'item apart from another',
 'use_when': 'a parent commissions the same child again, or on items of different kinds, and what such a '
             'step earns differs by the kind of item and by whether it was done before',
 'files': ('credit.py',),
 'says': '`situations` names the situation a step is taken in, general to specific, so that steps that earn '
         'differently are forecast apart: first or further commission for feature calling and organism '
         'identification; for the sequence-homology child, on its feature record, that and the feature '
         "call's type and whether a database hit lies behind it, since a strong hit makes an easy annotation "
         'likely. Claim checks share the empty situation and one forecast. A forecast counts only earlier '
         'steps in the same situation, in this run and in the ledger: separate estimates stay separate, and '
         'a repeat with no history of repeats borrows nothing from first commissions. A step with several '
         'possible situations takes the highest forecast, unknown if any is. `outcome_pending` keeps a '
         'commission whose child left a job running out of what the forecast learns; the commission that '
         'collects the result is the observation.',
 'leads_to': (('yield_estimators/lessons/yield_control/ForecastYieldController/forecasting_a_step_only_from_its_own_situation.py',
               'how the forecast controller reads situations: a step forecast in every situation it can '
               'still be taken in, the highest taken, and what an Episode must supply'),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/started_work_pending_units_refusals_and_outages.py',
               'why a pending unit teaches its kind nothing, and how work left running holds the stop'),
              ('episodes/lessons/gene_annotation/stop_by_forecast_against_seconds.py',
               'the stop these forecasts feed, with its price per second and the share earlier runs may '
               'take'),
              ('episodes/lessons/gene_annotation/organism_identification/a_steps_forecast_worked_out_by_formula.py',
               "the whole path of a step's forecast that situations are one part of: the most the step can "
               'add, the share like steps earned, the ledger of earlier runs and the price of its seconds, '
               'each answering a failure'))}
