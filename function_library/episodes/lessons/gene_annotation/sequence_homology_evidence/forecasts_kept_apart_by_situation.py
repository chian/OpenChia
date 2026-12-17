LESSON = {'topic': "A step's forecast is learned only from steps taken in the same situation: a search by the kind of "
          "organism, an alignment as first or further, a job's cost by its size",
 'use_when': 'the same kind of step earns very differently in different circumstances, so what it earned '
             'before should count only where the circumstance was alike',
 'files': ('credit.py', 'yield_estimator.py'),
 'says': 'credit.situations names the situation of a step, and the forecast learns only from steps of the '
         'same situation; a row of another counts for nothing, never at a discount, since estimates kept '
         "apart must stay apart. A database search is kept apart by the kind of organism the query's DNA is "
         "from (viral, bacterial, archaeal or eukaryotic, from the leading candidate organism's lineage; "
         'none when none was passed), which lets the forecast judge the likely outcome better. An alignment '
         'is first_alignment until a graded alignment of that protein is held, then further_alignment, since '
         "the two earn differently. Alignments and MetaCATS reports also state their job's size, which only "
         'the cost estimator reads. The taxon ids only name the kinds.',
 'leads_to': [('yield_estimators/lessons/yield_control/ForecastYieldController/forecasting_a_step_only_from_its_own_situation.py',
               'How the forecast controller reads situations: a step forecast in every situation it can '
               'still be taken in, the highest taken, and what credit.situations must supply.'),
              ('yield_estimators/lessons/yield_control/expected_seconds_from_history/pricing_a_step_by_its_expected_seconds.py',
               "How a job's size stated in its situation is read back by this Episode's own cost estimator, "
               'without splitting the record of what the step earned.'),
              ('episodes/lessons/gene_annotation/organism_identification/a_steps_forecast_worked_out_by_formula.py',
               "The whole path situations are one part of: a step's forecast worked out by code from its "
               'most, its share in its own situation, the ledger of earlier runs and the price of its '
               'seconds.')]}
