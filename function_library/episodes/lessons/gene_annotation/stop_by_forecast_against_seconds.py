LESSON = {'topic': 'Stopping a parent whose steps differ greatly in cost: a forecast gain per kind of step against '
          'its expected seconds at a price per second',
 'use_when': 'a parent chooses between children that take seconds or hours, and it should stop when no kind '
             'of step is forecast to earn more than its time is worth, priced from this run and from earlier '
             'runs',
 'files': ('yield_estimator.py', 'credit.py'),
 'says': 'The parent stops by the forecast controller, because its steps take seconds or hours and each kind '
         "must be forecast on its own. A kind's forecast gain is 0 when its max potential is 0, else a "
         "weighting of this run's gains of that kind (the latest weighing most) and the ledger of earlier "
         'runs; its cost is its median measured seconds times `exchange_rate`. It stops when no offered '
         "step's forecast exceeds its cost and no work is owed; an unknown forecast never lets it stop, and "
         "the model cannot end it. Thin history means little is known, so the ledger's share rises with its "
         'rows toward ledger_max_share, older rows fade, and repeated empty steps in this run bring their '
         "kind's forecast low. The model is shown every forecast row: a forecast helps a decider whose "
         'choice commits a large amount of time or resources that it must decide to deploy or save, as here, '
         'where a claim check takes hours. A changed credit definition starts the learned shares afresh. '
         'Settings, tuned per case by the willingness to spend or wait: exchange_rate 0.001 credit per '
         'second (higher stops sooner and prices long steps out; a stop that needs a finely split rate calls '
         'for another technique), ledger_max_share 0.3 and ledger_recency_rate 0.1 (how far earlier runs '
         'move a forecast, and about the last 10 rows counting), no job kinds since no step of this parent '
         'launches a job, and old ledger rows forgotten.',
 'leads_to': (('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'how to tell whether a forecast stop is the right one, and which rule fits an Episode whose '
               'goes are of one kind or whose credit runs to a target'),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/forecast_each_offered_step_against_its_seconds.py',
               "the controller itself: how a step's forecast is made from its most possible gain, what it "
               'hands back, and how the rows reach the model'),
              ('yield_estimators/lessons/yield_control/weighted_estimate/weighing_the_ledger_of_earlier_runs_into_this_runs_forecast.py',
               'how ledger_max_share and ledger_recency_rate move a forecast toward earlier runs, and what '
               'one empty earlier result can do to a step'),
              ('yield_estimators/lessons/yield_control/expected_seconds_from_history/pricing_a_step_by_its_expected_seconds.py',
               "how a step's expected seconds are worked out, and how to set the exchange rate against what "
               'a good result earns'),
              ('episodes/lessons/gene_annotation/organism_identification/a_steps_forecast_worked_out_by_formula.py',
               "the whole path of how each step's forecast is worked out by code in this tree, part by part, "
               'and where an accumulation stop or a ready rule fits instead'))}
