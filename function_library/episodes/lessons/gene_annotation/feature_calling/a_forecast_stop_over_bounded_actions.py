LESSON = {'topic': 'A forecast stop over actions that each have a computed most they can earn, learned by the '
          'situation of each action and priced by its time',
 'use_when': "an Episode's credit has no maximum but each action's gain is bounded by what the tool can "
             "state on an input of that size, and the stop should weigh each action's expected gain against "
             'the time it takes, learning from this run first and from past runs only a little',
 'files': ('yield_estimator.py', 'credit.py'),
 'says': "The Episode stops when no offered action's forecast exceeds its expected seconds times "
         "exchange_rate, and never while a search is left running. A forecast is a formula, not the model's "
         "estimate: the action's max potential times the share of it that actions of the same situation "
         "realized (a search's situation is the letters searched, the database and the program; a gene "
         "finding's includes whether its code is the expected one). The share is this run's own estimate, "
         "moved toward past runs' average for that situation by at most ledger_max_share; while unknown it "
         'never lets the Episode stop. Keeping situations apart stops one search that found nothing from '
         "bringing every other search's forecast to 0 and ending the Episode with databases untried; with "
         'thin history the Episode learns from this run, as it would with no ledger. The settings are tuned '
         'for the case: exchange_rate 0.0005 credit per second trades databases left untried (higher) '
         'against searching on after searches earn little (lower); at it a search of a few minutes to a '
         'quarter of an hour costs 0.1 to 0.45, against about 1 for a firm claim at a new place. '
         'ledger_max_share 0.1 is how far past runs may move a forecast; ledger_recency_rate 0.1 how fast '
         'old rows fade (about the last ten of a situation count). The model is shown the forecasts and none '
         'of its choices is refused.',
 'leads_to': (('yield_estimators/lessons/yield_control/ForecastYieldController/forecast_each_offered_step_against_its_seconds.py',
               'The forecast controller this stop binds: how each offered step becomes a row of forecast, '
               'expected seconds and worth, why an unknown forecast never stops, and what the model is shown '
               'of the rows.'),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/forecasting_a_step_only_from_its_own_situation.py',
               'How credit.py names the situations a step can be taken in and how a step with several '
               'situations is priced, which this lesson only names for searches and gene findings.'),
              ('grading/lessons/differential_credit/test_max_potential/the_most_one_more_test_can_add_from_where_the_candidates_stand.py',
               'How the max potential this forecast multiplies by a learned share is bounded for each kind '
               'of test: proved from where the candidates stand for searches, clusterings, alignments and '
               'taxa, and for feature calls taken from how the program works on a stretch of a given '
               'length.'),
              ('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               'Why the stop is held while a search is left running, and how the continuation is priced and '
               'taken once it is due.'))}
