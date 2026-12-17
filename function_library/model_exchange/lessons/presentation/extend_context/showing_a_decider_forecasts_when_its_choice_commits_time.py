LESSON = {'topic': 'showing a deciding model what each offered action is forecast to earn for its cost, and when that '
          'helps',
 'use_when': "deciding whether the model that chooses an Episode's next step should see a forecast of what "
             'each action would earn against the time or resources it takes',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'A forecast helps a decider whose choice commits a large amount of time or resources that it must '
         'decide to deploy or save: a job on a cluster, a slow search, a run that takes minutes where others '
         'take seconds. Where no such commitment is at stake, the decider can be shown its results, its '
         'history and its choices without one. Which of the two is right is decided case by case, from what '
         'the Episode is doing.\n'
         '\n'
         'In the Episodes of this library that call extend_context, the internal summary gives '
         "'action_yields', the yield estimator's table of what each offered action is forecast to earn "
         'against its cost in time, and decide adds it to the context with extend_context; before the '
         'estimator has a state it is None and is not shown. The organism identification and feature calling '
         'Episodes tell their model that it does not set these numbers and does not end the Episode, which '
         'ends when nothing left is worth its cost; it uses them to choose. The organism identification '
         'Episode also lets its model set aside runs still on offer that what is held already shows cannot '
         'change the answer: nothing is forecast for a run set aside, and when every remaining run is set '
         'aside the stop rule ends the Episode without spending their time.',
 'leads_to': (('episodes/lessons/gene_annotation/showing_the_decider_the_forecast_when_its_choice_commits_much.py',
               'the fuller account: the rows per offered step added beside the yield table as '
               "'action_forecasts', how the instructions word what each choice costs, and the set_aside "
               'choice'),
              ('records/lessons/own_outcomes/outcome_page/what_a_deciding_episode_is_shown_of_its_own_record.py',
               "what the yield table shown as 'action_yields' holds for each kind of stop, and why it is "
               'None before a controller exists'),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/forecast_each_offered_step_against_its_seconds.py',
               "how each offered action's forecast is made against its seconds, and the stop that ends the "
               'Episode when nothing left is worth its cost'))}
